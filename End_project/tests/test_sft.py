"""SFT protocol/data regressions. All trajectories are synthetic test fixtures, no models/APIs."""
import contextlib
import copy
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'scripts'))
from agent_runtime import Budget, run_agent
from business_tools import ToolSession
from model_backends import ScriptedBackend, tool_message
from sft_data import (AssistantCollator, decision_records, digest, encode_record,
                      load_records, source_hashes, verify_trajectory)
from sft_training import adapter_signature, checked_records, load_config
import train_sft
import prepare_sft_data


class FixtureOnlyBackend(ScriptedBackend):
    # Exercise the real-backend protocol in temporary fixtures only; never exported.
    kind = 'real_api'


def fixture(directory):
    scope = {'mode': 'single_order', 'order_id': 'o1', 'cutoff': '2020-01-10T12:00:00-03:00'}
    environment = {'orders': [{'order_id': 'o1', 'expected_cents': 1000, 'currency': 'BRL',
                               'merchant_reference': 'm1', 'created_at': '2020-01-01T00:00:00-03:00'}],
                   'events': [{'event_id': 'e1', 'transaction_id': 'p1', 'kind': 'receipt',
                               'amount_cents': 1000, 'currency': 'BRL', 'status': 'success',
                               'effective_at': scope['cutoff'], 'observed_at': scope['cutoff'],
                               'order_id': 'o1', 'merchant_reference': 'm1', 'original_transaction_id': None}]}
    visible = Path(directory) / 'agent_visible'
    (visible / 'train/environments').mkdir(parents=True)
    hidden = visible.parent / 'hidden/train'
    hidden.mkdir(parents=True)
    task = {'task_id': 't1', 'request': '测试夹具核查o1', 'query': scope,
            'environment_file': 'environments/env.json'}
    rules = {'version': 'fixture-v1'}
    plan = {'orders': [{'order_id': 'o1', 'receipt_ids': ['p1'], 'refund_ids': [],
                        'review': False, 'review_reason': '', 'missing_fields': []}],
            'unallocated_transaction_ids': []}
    reference = {'rule_version': 'fixture-v1', 'unallocated_transaction_ids': [], 'orders': [{
        'order_id': 'o1', 'expected_cents': 1000, 'received_cents': 1000, 'refunded_cents': 0,
        'pending_refund_cents': 0, 'net_cents': 1000, 'collection_gap_cents': 0,
        'net_vs_original_cents': 0, 'receipt_ids': ['p1'], 'refund_ids': [],
        'pending_refund_ids': [], 'review': False}]}
    for path, value in ((visible / 'train/tasks.jsonl', task),
                        (visible / 'rules.json', rules), (visible / 'train/environments/env.json', environment),
                        (hidden / 'ground_truth.jsonl', {'task_id': 't1', 'category': 'fixture', 'reference': reference})):
        path.write_text(json.dumps(value, ensure_ascii=False), encoding='utf-8')
    backend = FixtureOnlyBackend([
        tool_message(('query_orders', {})), tool_message(('search_receipts', {})),
        tool_message(('validate_reconciliation', {'plan': plan})),
        {'role': 'assistant', 'content': '测试夹具：订单o1已收齐，引用e1/p1，无退款。'}])
    result = run_agent(ToolSession(environment, scope), task['request'], scope, rules, backend, Budget(), 't1')
    return visible, result


class ReplayTests(unittest.TestCase):
    def test_conversion_writes_loadable_manifest_and_deduplicates_tasks(self):
        with tempfile.TemporaryDirectory() as directory:
            visible, row = fixture(directory)
            path, output = Path(directory) / 'traces.json', Path(directory) / 'output/train.jsonl'
            path.write_text(json.dumps([row, row], ensure_ascii=False), encoding='utf-8')
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(prepare_sft_data.main([
                    '--split', 'train', '--visible-root', str(visible),
                    '--traces', str(path), '--output', str(output)]), 0)
            self.assertEqual(len(load_records(output, 'train')), 4)
            report = json.loads(output.with_suffix('.manifest.json').read_text(encoding='utf-8'))
            self.assertEqual(report['accepted_tasks'], 1)
            self.assertEqual(len(report['rejected']), 1)

    def test_reexecute_and_independently_grade(self):
        with tempfile.TemporaryDirectory() as directory:
            visible, row = fixture(directory)
            verified = verify_trajectory(row, visible, 'train')
            self.assertEqual(verified['accuracy'], 1)
            records = list(decision_records(verified, 'train', 'fixture'))
            self.assertEqual(len(records), 4)
            self.assertEqual(records[-1]['messages'][:-1],
                             [e for e in row['trace'] if e['event'] == 'model_input'][-1]['messages'])

    def test_tampered_receipt_is_rejected_even_with_saved_accuracy(self):
        with tempfile.TemporaryDirectory() as directory:
            visible, row = fixture(directory)
            row['accuracy'] = 1.0
            next(e for e in row['trace'] if e['event'] == 'tool_result')['result']['data']['orders'][0]['expected_cents'] = 1
            with self.assertRaisesRegex(ValueError, '不一致'):
                verify_trajectory(row, visible, 'train')

    def test_stale_schema_and_prompt_are_rejected(self):
        for mutate in ('schema', 'prompt'):
            with self.subTest(mutate=mutate), tempfile.TemporaryDirectory() as directory:
                visible, row = fixture(directory)
                if mutate == 'schema':
                    row['config']['tool_schemas'][0]['function']['description'] = 'outdated'
                else:
                    row['trace'][0]['messages'][0]['content'] = 'outdated prompt'
                with self.assertRaisesRegex(ValueError, '不一致'):
                    verify_trajectory(row, visible, 'train')

    def test_mock_incomplete_wrong_split_and_failed_tool_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            visible, original = fixture(directory)
            changes = ({'kind': 'scripted_mock'}, {'stop_reason': 'timeout'})
            for changeset in changes:
                with self.subTest(changeset=changeset), self.assertRaises(ValueError):
                    verify_trajectory({**original, **changeset}, visible, 'train')
            with self.assertRaisesRegex(ValueError, '禁止test'):
                verify_trajectory(original, visible, 'test')
            row = copy.deepcopy(original)
            next(e for e in row['trace'] if e['event'] == 'tool_result')['result']['ok'] = False
            with self.assertRaisesRegex(ValueError, '失败'):
                verify_trajectory(row, visible, 'train')

    def test_saved_accuracy_cannot_override_hidden_reference(self):
        with tempfile.TemporaryDirectory() as directory:
            visible, row = fixture(directory)
            gold = visible.parent / 'hidden/train/ground_truth.jsonl'
            value = json.loads(gold.read_text(encoding='utf-8'))
            value['reference']['orders'][0]['received_cents'] = 999
            gold.write_text(json.dumps(value), encoding='utf-8')
            row['accuracy'] = 1.0
            with self.assertRaisesRegex(ValueError, '参考答案'):
                verify_trajectory(row, visible, 'train')


class CharacterTokenizer:
    def apply_chat_template(self, messages, tools, tokenize, add_generation_prompt):
        text = json.dumps(tools) + ''.join(m['role'] + ':' + (m.get('content') or '') + '|'
                                            for m in messages)
        if add_generation_prompt:
            text += 'assistant:'
        return [ord(c) for c in text]


class MaskTests(unittest.TestCase):
    def record(self):
        return {'task_id': 'mask', 'decision': 3, 'tools': [], 'messages': [
            {'role': 'system', 'content': 'rules'}, {'role': 'user', 'content': 'question'},
            {'role': 'assistant', 'content': 'previous call'}, {'role': 'tool', 'content': 'receipt'},
            {'role': 'assistant', 'content': 'final'}]}

    def test_only_target_assistant_including_end_is_supervised(self):
        row = encode_record(CharacterTokenizer(), self.record(), 1024)
        self.assertEqual(''.join(chr(v) for v in row['labels'] if v != -100), 'final|')
        self.assertTrue(all(v == -100 for v in row['labels'][:-6]))
        self.assertIn('previous call', ''.join(chr(v) for v in row['input_ids']))

    def test_overlength_is_rejected_without_truncation(self):
        with self.assertRaisesRegex(ValueError, '不截断'):
            encode_record(CharacterTokenizer(), self.record(), 10)

    def test_template_boundary_mismatch_is_rejected(self):
        tokenizer = CharacterTokenizer()
        original = tokenizer.apply_chat_template
        tokenizer.apply_chat_template = lambda *a, **kw: original(*a, **kw) + ([999] if kw['add_generation_prompt'] else [])
        with self.assertRaisesRegex(ValueError, '边界'):
            encode_record(tokenizer, self.record(), 1024)

    def test_padding_never_trains_on_pad_or_tool_messages(self):
        try:
            import torch
        except ImportError:
            self.skipTest('torch needed for collator tensor check')
        first = encode_record(CharacterTokenizer(), self.record(), 1024)
        second = {'input_ids': [7], 'attention_mask': [1], 'labels': [7]}
        batch = AssistantCollator(0)([first, second])
        self.assertTrue(torch.all(batch['labels'][1, 1:] == -100))
        self.assertTrue(torch.all(batch['attention_mask'][1, 1:] == 0))


class IntegrityTests(unittest.TestCase):
    def test_adapter_configuration_changes_also_change_signature(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ('adapter_model.safetensors', 'adapter_config.json', 'training_manifest.json'):
                (root / name).write_bytes(b'fixture')
            original = adapter_signature(root)
            (root / 'adapter_config.json').write_text('{"lora_alpha":32}', encoding='utf-8')
            self.assertNotEqual(original, adapter_signature(root))

    def write_data(self, path, split='train'):
        import hashlib
        record = {'format': 'verified-assistant-decision-v1', 'split': split, 'task_id': 't1',
                  'decision': 1, 'tools': [], 'messages': [{'role': 'assistant', 'content': 'fixture'}],
                  'verification': {'tool_replay': True, 'plan_exact_match': True}}
        record['record_sha256'] = digest(record)
        raw = (json.dumps(record) + '\n').encode('utf-8')
        path.write_bytes(raw)
        manifest = {'split': split, 'source_hashes': source_hashes(), 'task_ids': ['t1'],
                    'data_sha256': hashlib.sha256(raw).hexdigest()}
        path.with_suffix('.manifest.json').write_text(json.dumps(manifest), encoding='utf-8')

    def test_tampered_data_and_wrong_split_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'train.jsonl'
            self.write_data(path)
            self.assertEqual(len(load_records(path, 'train')), 1)
            with self.assertRaisesRegex(ValueError, '切分'):
                load_records(path, 'val')
            path.write_text(path.read_text().replace('fixture', 'edited'), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, '哈希'):
                load_records(path, 'train')

    def test_task_count_and_split_overlap_checked_before_model_loading(self):
        with patch('sft_training.load_records', side_effect=[[{'task_id': 't1'}], [{'task_id': 't1'}]]):
            with self.assertRaisesRegex(ValueError, '重叠'):
                checked_records({'train_file': 'a', 'val_file': 'b', 'min_train_tasks': 150})
        with patch('sft_training.load_records', side_effect=[[{'task_id': 't1'}] * 200, [{'task_id': 'v1'}]]):
            with self.assertRaisesRegex(ValueError, '只有1个训练任务'):
                checked_records({'train_file': 'a', 'val_file': 'b', 'min_train_tasks': 150})

    def test_inspect_config_does_not_import_transformers_or_start_training(self):
        with patch.dict(sys.modules, {'transformers': None}), contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(train_sft.main(['--inspect-config']), 0)
        self.assertEqual(json.loads(out.getvalue())['lora_r'], 8)


if __name__ == '__main__':
    unittest.main()
