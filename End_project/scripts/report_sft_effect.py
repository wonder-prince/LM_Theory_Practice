"""Compare independently rescored SFT val traces with a frozen base run; supports progress reports."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from evaluation import evaluate_results, tool_metrics
from run_local_qwen import write_json


def aggregate(rows):
    tools = [tool_metrics(row) for row in rows]
    calls = sum(t['executed_calls'] for t in tools)
    matched = sum(r['evaluation']['scores']['matched_fields'] for r in rows)
    fields = sum(r['evaluation']['scores']['total_fields'] for r in rows)
    return {'tasks': len(rows), 'correct': sum(r['accuracy'] == 1 for r in rows),
            'accuracy': sum(r['accuracy'] == 1 for r in rows) / len(rows) if rows else None,
            'matched_fields': matched, 'total_fields': fields,
            'field_accuracy': matched / fields if fields else None,
            'tool_calls': calls, 'successful_tool_calls': sum(t['successful_calls'] for t in tools),
            'tool_success_rate': sum(t['successful_calls'] for t in tools) / calls if calls else None,
            'tool_error_codes': dict(sum((Counter(t['tool_error_codes']) for t in tools), Counter())),
            'stop_reasons': dict(Counter(r['stop_reason'] for r in rows)),
            'elapsed_seconds': sum(r['elapsed_seconds'] for r in rows)}


def compare(base, tuned):
    baseline = {r['task_id']: r for r in base}
    if len(baseline) != len(base) or len({r['task_id'] for r in tuned}) != len(tuned):
        raise ValueError('重复任务ID')
    paired = []
    metadata_keys = ('model', 'quantization', 'compute_dtype', 'temperature', 'torch_version',
                     'cuda_version', 'cpu_threads', 'max_context', 'max_new_tokens')
    for row in tuned:
        other = baseline[row['task_id']]
        if row['input'] != other['input'] or row['config']['tool_schemas'] != other['config']['tool_schemas']:
            raise ValueError('同题输入、规则或工具schema不一致')
        if row['config']['budget'] != other['config']['budget']:
            raise ValueError('推理预算不一致')
        if any(row['config']['backend'].get(k) != other['config']['backend'].get(k) for k in metadata_keys):
            raise ValueError('模型、量化或推理参数不一致')
        paired.append({'task_id': row['task_id'], 'mode': row['input']['scope']['mode'],
                       'base_correct': other['accuracy'] == 1, 'sft_correct': row['accuracy'] == 1,
                       'base_stop_reason': other['stop_reason'], 'sft_stop_reason': row['stop_reason'],
                       'base_seconds': other['elapsed_seconds'], 'sft_seconds': row['elapsed_seconds'],
                       'base_plan_exact_match': other['evaluation']['scores']['plan_exact_match'],
                       'sft_plan_exact_match': row['evaluation']['scores']['plan_exact_match'],
                       'sft_validation_passed': tool_metrics(row)['validation_passed'],
                       'sft_tool_errors': tool_metrics(row)['tool_errors'],
                       'sft_failure_reasons': row['evaluation']['failure_reasons']})
    common_base = [baseline[r['task_id']] for r in tuned]
    modes = sorted({r['input']['scope']['mode'] for r in tuned})
    return {'processed_tasks': len(tuned), 'expected_tasks': len(base),
            'complete': len(tuned) == len(base), 'base_same_tasks': aggregate(common_base),
            'sft': aggregate(tuned), 'full_baseline': aggregate(base),
            'delta_percentage_points': round((aggregate(tuned)['accuracy'] - aggregate(common_base)['accuracy']) * 100, 6)
            if tuned else None,
            'gained': [r['task_id'] for r in paired if not r['base_correct'] and r['sft_correct']],
            'regressed': [r['task_id'] for r in paired if r['base_correct'] and not r['sft_correct']],
            'by_mode': {mode: {'base': aggregate([r for r in common_base if r['input']['scope']['mode'] == mode]),
                               'sft': aggregate([r for r in tuned if r['input']['scope']['mode'] == mode])}
                        for mode in modes}, 'tasks': paired,
            'limits': ['同题历史基模对照，核心源码、任务和环境哈希已另行核对；不是同期重复实验。',
                       '验证集参与了checkpoint选择；不是独立留出测试成绩。',
                       '评分覆盖结构化方案和工具调用；不完整评分中文报告、证据表述和复核理由。']}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base-dir', type=Path, required=True)
    parser.add_argument('--sft-dir', type=Path, required=True)
    parser.add_argument('--first-n', type=int, help='Freeze a report for a preselected prefix, separately from full progress')
    args = parser.parse_args(argv)
    base = json.loads((args.base_dir / 'traces.json').read_text(encoding='utf-8'))
    tuned = json.loads((args.sft_dir / 'traces.json').read_text(encoding='utf-8'))
    visible = ROOT / 'datasets/prepared/agent_visible'
    base, tuned = evaluate_results(base, visible, 'val'), evaluate_results(tuned, visible, 'val')
    full_count = len(base)
    if args.first_n is not None:
        if not 1 <= args.first_n <= full_count:
            parser.error('first-n超出任务范围')
        base, tuned = base[:args.first_n], tuned[:args.first_n]
    report = compare(base, tuned)
    report['full_validation_tasks'] = full_count
    report['prefix_only'] = args.first_n is not None
    stem = f'comparison_first{args.first_n}' if args.first_n is not None else 'comparison'
    write_json(args.sft_dir / (stem + '.json'), report)
    pct = lambda v: f'{v:.2%}' if v is not None else '—'
    left, right = report['base_same_tasks'], report['sft']
    title = f'# SFT验证集前{args.first_n}题快速对照（完整验证集{full_count}题）' if args.first_n else '# SFT验证集对照'
    lines = [title, '',
             f"已评分 {len(tuned)}/{len(base)} 题。状态：{'全部完成' if report['complete'] else '进行中，仅为已完成题的阶段性结果'}。", '',
             '| 指标 | 基模（相同题目） | SFT |', '| --- | ---: | ---: |',
             f"| 整题正确 | {left['correct']}/{left['tasks']}（{pct(left['accuracy'])}） | {right['correct']}/{right['tasks']}（{pct(right['accuracy'])}） |",
             f"| 字段匹配率 | {pct(left['field_accuracy'])} | {pct(right['field_accuracy'])} |",
             f"| 工具调用成功率 | {pct(left['tool_success_rate'])} | {pct(right['tool_success_rate'])} |", '',
             f"新增正确 {len(report['gained'])} 题，退化 {len(report['regressed'])} 题。", '',
             '| 请求类型 | 基模正确 | SFT正确 |', '| --- | ---: | ---: |']
    for mode, groups in report['by_mode'].items():
        lines.append(f"| {mode} | {groups['base']['correct']}/{groups['base']['tasks']} | {groups['sft']['correct']}/{groups['sft']['tasks']} |")
    lines.extend(['', '## 逐题结果', '', '| 任务ID前缀 | 类型 | 基模 | SFT | SFT停止原因 | SFT秒数 |',
                  '| --- | --- | ---: | ---: | --- | ---: |'])
    for row in report['tasks']:
        mode = {'single_order': '单订单', 'period_batch': '批量'}.get(row['mode'], row['mode'])
        lines.append(f"| {row['task_id'][:8]} | {mode} | {'正确' if row['base_correct'] else '失败'} | "
                     f"{'正确' if row['sft_correct'] else '失败'} | {row['sft_stop_reason']} | {row['sft_seconds']:.1f} |")
    lines.extend(['', '## 指标口径与失败诊断', '',
                  '工具接口成功率按已执行调用的回执ok=true统计；业务核验valid=false仍是接口执行成功，不代表方案正确。'])
    ids = {r['task_id'] for r in report['tasks']}
    diagnoses = (
        ('timeout_plan_diagnostic.json', '超时题的规范化方案与独立参考一致，但后续生成耗尽1000秒，主成绩仍计失败。'),
        ('fifth_task_diagnostic.json', '最后一道单订单题的最终JSON新增了不允许的pending_refund_ids字段，反复修正后仍不合规范，耗尽12轮决策。'),
        ('narrative_review.json', '中文报告抽查发现无对应工具调用的查询描述，未计入上方结构化自动指标。'),
    )
    for filename, description in diagnoses:
        path = args.sft_dir / filename
        if path.exists() and json.loads(path.read_text(encoding='utf-8'))['task_id'] in ids:
            lines.append(f'\n{description} [查看诊断]({filename})')
    lines.extend(['', '## 解释范围', ''] + ['- ' + s for s in report['limits']])
    (args.sft_dir / (stem + '.md')).write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(json.dumps({k: report[k] for k in ('processed_tasks', 'expected_tasks', 'complete',
                                             'base_same_tasks', 'sft', 'delta_percentage_points')},
                     ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
