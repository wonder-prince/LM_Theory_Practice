"""Offline replay/grade recorded train or val trajectories into assistant SFT decisions."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from sft_data import decision_records, source_hashes, verify_trajectory


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--traces', type=Path, nargs='+', required=True)
    parser.add_argument('--visible-root', type=Path, default=ROOT / 'datasets/prepared/agent_visible')
    parser.add_argument('--split', choices=['train', 'val'], required=True)
    parser.add_argument('--output', type=Path, required=True, help='New .jsonl file; never overwritten')
    args = parser.parse_args(argv)
    manifest_path = args.output.with_suffix('.manifest.json')
    if args.output.exists() or manifest_path.exists():
        parser.error('输出或manifest已存在，请使用新路径')
    accepted, rejected, records, seen = [], [], [], set()
    sources = {}
    for path in args.traces:
        raw = path.read_bytes()
        checksum = hashlib.sha256(raw).hexdigest()
        sources[str(path.resolve())] = checksum
        values = json.loads(raw)
        if not isinstance(values, list):
            parser.error('traces.json必须为完整轨迹数组')
        for result in values:
            task_id = result.get('task_id')
            if task_id in seen:
                rejected.append({'task_id': task_id, 'reason': '重复任务，不重复计数'})
                continue
            try:
                verified = verify_trajectory(result, args.visible_root, args.split)
                decisions = list(decision_records(verified, args.split, checksum))
            except (ValueError, KeyError, TypeError, OSError, RuntimeError) as exc:
                rejected.append({'task_id': task_id, 'reason': str(exc)})
                continue
            seen.add(task_id)
            records.extend(decisions)
            accepted.append(task_id)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    report = {'split': args.split, 'accepted_tasks': len(accepted), 'decisions': len(records),
              'task_ids': sorted(accepted), 'rejected': rejected, 'sources': sources,
              'source_hashes': source_hashes(),
              'supervision': 'last assistant only; full history; no truncation',
              'limits': '自动核验结构化方案和工具回执；中文叙述与证据表述仍需人工审阅'}
    # Keep rejection evidence even when none qualify, but do not create empty training data.
    if records:
        payload = ''.join(json.dumps(row, ensure_ascii=False) + '\n' for row in records).encode('utf-8')
        report['data_sha256'] = hashlib.sha256(payload).hexdigest()
        with args.output.open('xb') as stream:
            stream.write(payload)
    with manifest_path.open('x', encoding='utf-8') as stream:
        json.dump(report, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
    print(json.dumps({'accepted_tasks': len(accepted), 'decisions': len(records),
                      'rejected_tasks': len(rejected),
                      'reasons': dict(Counter(r['reason'] for r in rejected))}, ensure_ascii=False))
    return 0 if records else 1


if __name__ == '__main__':
    raise SystemExit(main())
