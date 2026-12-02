"""Verified decision-level SFT data. No model inference or network access here."""
import copy
import hashlib
import json
from pathlib import Path

from agent_cli import load_tasks
from agent_runtime import Budget, ModelError, normalize_message, run_agent
from business_tools import ToolSession
from evaluation import REAL_KINDS, evaluate_results

ROOT = Path(__file__).resolve().parent
FORMAT_VERSION = 'verified-assistant-decision-v1'
FROZEN_FILES = ('agent_runtime.py', 'business_tools.py', 'evaluation.py', 'sft_data.py')


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(',', ':')).encode('utf-8')).hexdigest()


def source_hashes():
    return {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in FROZEN_FILES}


class ReplayBackend:
    """Replay recorded assistant messages, checking each actual input and schema."""
    def __init__(self, result):
        self.kind = result['kind']
        self.result = result
        self.inputs = [e for e in result['trace'] if e['event'] == 'model_input']
        self.outputs = [e for e in result['trace'] if e['event'] == 'model_output']
        self.index = 0
        if not self.inputs or len(self.inputs) != len(self.outputs):
            raise ValueError('模型输入/输出不完整')

    def metadata(self):
        return copy.deepcopy(self.result['config']['backend'])

    def sanitize(self, value):
        return value

    def complete(self, messages, schemas, deadline):
        if self.index >= len(self.outputs):
            raise ModelError('REPLAY_EXHAUSTED')
        expected, output = self.inputs[self.index], self.outputs[self.index]
        if (messages != expected['messages'] or schemas != self.result['config']['tool_schemas']
                or expected['decision'] != output['decision']):
            raise ValueError('历史提示、上下文或工具schema与当前环境不一致，需重新采集')
        self.index += 1
        return {'message': copy.deepcopy(output['message']), 'usage': output.get('usage'),
                'attempts': output.get('attempts', 1)}


def verify_trajectory(result, visible_root, split):
    """Re-execute tools and grading; do not trust saved accuracy or receipts."""
    if split not in ('train', 'val'):
        raise ValueError('SFT只允许train/val，禁止test')
    if result.get('kind') not in REAL_KINDS or result.get('model_connected') is not True:
        raise ValueError('只接受真实模型/教师轨迹；规则演示和mock不能作为SFT数据')
    if result.get('stop_reason') != 'completed':
        raise ValueError('轨迹未正常完成')
    tasks, rules = load_tasks(visible_root, split, result['task_id'])
    task = tasks[0]
    if result['input'] != {'request': task['request'], 'scope': task['query'], 'rules': rules}:
        raise ValueError('轨迹输入与指定切分任务不一致')
    events = result['trace']
    receipts = [e for e in events if e['event'] == 'tool_result']
    if not receipts or any(not e.get('executed') or not e['result']['ok'] for e in receipts):
        raise ValueError('存在未执行或失败的工具动作，整条轨迹不纳入正例')
    if any(e['tool'] == 'validate_reconciliation' and not e['result']['data'].get('valid') for e in receipts):
        raise ValueError('存在业务核验失败的助手动作，需纠正后重新采集')
    if any(e['event'] == 'submission_check' and
           (not e['result']['ok'] or not e['result']['data'].get('valid')) for e in events):
        raise ValueError('存在失败的最终提交，需纠正后重新采集')
    if any(e['event'] in ('runner_error', 'model_error') for e in events):
        raise ValueError('轨迹存在模型或运行错误')
    backend = ReplayBackend(result)
    budget = Budget(**{**result['config']['budget'], 'timeout_seconds': 3600})
    session = ToolSession.from_visible(visible_root, split, task['environment_file'], task['query'])
    replay = run_agent(session, task['request'], task['query'], rules, backend, budget, task['task_id'])
    if (backend.index != len(backend.outputs) or replay['trace'] != events
            or replay['messages'] != result['messages'] or replay['final_text'] != result['final_text']
            or replay['stop_reason'] != result['stop_reason']):
        raise ValueError('重新执行结果与保存轨迹不一致，可能含虚构/过期回执')
    scored = evaluate_results([replay], visible_root, split)[0]
    if scored['accuracy'] != 1.0:
        raise ValueError('独立参考答案核验失败')
    # Grading covers allocations/amounts/review flags. It does not verify every
    # natural-language claim; teacher reports still need human review.
    return scored


def decision_records(result, split, source_sha256):
    inputs = {e['decision']: e['messages'] for e in result['trace'] if e['event'] == 'model_input'}
    for event in result['trace']:
        if event['event'] != 'model_output':
            continue
        decision = event['decision']
        target = normalize_message(event['message'])
        record = {'format': FORMAT_VERSION, 'split': split, 'task_id': result['task_id'],
                  'decision': decision, 'messages': copy.deepcopy(inputs[decision]) + [target],
                  'tools': copy.deepcopy(result['config']['tool_schemas']),
                  'verification': {'tool_replay': True, 'plan_exact_match': True,
                                   'natural_language_report_scored': False,
                                   'source_sha256': source_sha256}}
        record['record_sha256'] = digest(record)
        yield record


def load_records(path, split):
    path = Path(path)
    manifest = json.loads(path.with_suffix('.manifest.json').read_text(encoding='utf-8'))
    if split not in ('train', 'val') or manifest.get('split') != split:
        raise ValueError('SFT数据切分错误；禁止test及train/val混用')
    if manifest.get('source_hashes') != source_hashes():
        raise ValueError('工具、提示、评分器或数据转换源码已改变，需重新验证轨迹')
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != manifest['data_sha256']:
        raise ValueError('SFT数据文件哈希不一致')
    records, seen = [], set()
    for line in raw.decode('utf-8').splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        checksum = row.pop('record_sha256')
        if digest(row) != checksum:
            raise ValueError('SFT样本被修改')
        row['record_sha256'] = checksum
        proof = row.get('verification', {})
        key = (row['task_id'], row['decision'])
        if (row.get('format') != FORMAT_VERSION or row.get('split') != split or key in seen
                or proof.get('tool_replay') is not True or proof.get('plan_exact_match') is not True
                or row['messages'][-1].get('role') != 'assistant'):
            raise ValueError('SFT样本格式、核验标记或唯一性检查失败')
        seen.add(key)
        records.append(row)
    if not records or sorted({r['task_id'] for r in records}) != manifest['task_ids']:
        raise ValueError('SFT数据为空或任务清单不一致')
    return records


def encode_record(tokenizer, record, max_length):
    """Keep all dependencies; supervise only the last assistant turn, including EOS."""
    messages = record['messages']
    prompt = tokenizer.apply_chat_template(messages[:-1], tools=record['tools'], tokenize=True,
                                            add_generation_prompt=True)
    full = tokenizer.apply_chat_template(messages, tools=record['tools'], tokenize=True,
                                          add_generation_prompt=False)
    if full[:len(prompt)] != prompt or len(full) <= len(prompt):
        raise ValueError('chat template助手边界不匹配或目标为空，拒绝错误loss mask')
    if len(full) > max_length:
        raise ValueError(f"任务{record['task_id']}第{record['decision']}步需要{len(full)} tokens，"
                         f'超过max_length={max_length}；不截断，请评估更长上下文/更大显存')
    return {'input_ids': full, 'attention_mask': [1] * len(full),
            'labels': [-100] * len(prompt) + full[len(prompt):]}


class AssistantCollator:
    def __init__(self, pad_token_id):
        self.pad_token_id = pad_token_id

    def __call__(self, rows):
        import torch
        length = max(len(row['input_ids']) for row in rows)
        padding = {'input_ids': self.pad_token_id, 'attention_mask': 0, 'labels': -100}
        return {key: torch.tensor([row[key] + [pad] * (length - len(row[key])) for row in rows],
                                  dtype=torch.long) for key, pad in padding.items()}
