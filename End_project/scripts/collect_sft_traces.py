"""Explicit teacher API collection in real tools; train/val only, never test."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from agent_cli import load_tasks
from agent_runtime import Budget, run_agent
from business_tools import ToolSession
from evaluation import evaluate_results
from model_backends import OpenAIBackend
from run_local_qwen import write_json


def load_api_env(path):
    """Read only the three explicit API settings; never echo secret values."""
    allowed = {'OPENAI_API_KEY', 'OPENAI_BASE_URL', 'MODEL_NAME'}
    for line in Path(path).read_text(encoding='utf-8-sig').splitlines():
        line = line.strip()
        if not line or line.startswith('#') or '=' not in line:
            continue
        key, value = line.split('=', 1)
        key, value = key.strip(), value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ('\"', "'"):
            value = value[1:-1]
        if key in allowed and not os.environ.get(key):
            os.environ[key] = value


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--split', choices=['train', 'val'], required=True)
    parser.add_argument('--limit', type=int, help='Defaults to all 200 train / 50 val tasks')
    parser.add_argument('--offset', type=int, default=0, help='Skip a prefix already collected in another directory')
    parser.add_argument('--env-file', type=Path, help='Explicit local API config file; values are not logged')
    parser.add_argument('--workers', type=int, default=1, help='Independent teacher task workers, 1 to 4')
    parser.add_argument('--max-decisions', type=int, default=24)
    parser.add_argument('--max-tools', type=int, default=96)
    parser.add_argument('--timeout', type=float, default=300)
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args(argv)
    limit = args.limit if args.limit is not None else (200 if args.split == 'train' else 50)
    if limit < 1 or args.offset < 0 or not 1 <= args.workers <= 4 or args.output_dir.exists():
        parser.error('limit必须为正整数，输出目录必须不存在')
    try:
        if args.env_file:
            load_api_env(args.env_file)
        budget = Budget(max_decisions=args.max_decisions, max_tools=args.max_tools,
                        max_steps=args.max_decisions + args.max_tools, timeout_seconds=args.timeout)
        # Requires explicit process environment; never prints keys or reads .env.
        backend = OpenAIBackend.from_env('base')
    except ValueError as exc:
        parser.error(str(exc))
    visible = ROOT / 'datasets/prepared/agent_visible'
    tasks, rules = load_tasks(visible, args.split, limit=limit + args.offset)
    tasks = tasks[args.offset:]
    if not tasks:
        parser.error('offset之后没有任务')
    args.output_dir.mkdir(parents=True, exist_ok=False)
    write_json(args.output_dir / 'collection_manifest.json',
               {'split': args.split, 'task_ids': [t['task_id'] for t in tasks],
                'teacher': backend.metadata(), 'note': 'API collection is billable; results are not yet SFT data'})
    results = []
    status = {'phase': 'collecting', 'processed_tasks': 0, 'requested_tasks': len(tasks)}
    write_json(args.output_dir / 'collection_status.json', status)

    def execute(task):
        session = ToolSession.from_visible(visible, args.split, task['environment_file'], task['query'])
        row = run_agent(session, task['request'], task['query'], rules, backend, budget, task['task_id'])
        return evaluate_results([row], visible, args.split)[0]

    try:
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            # map preserves task order and the durable prefix even with parallel API calls.
            for row in pool.map(execute, tasks):
                results.append(row)
                write_json(args.output_dir / 'traces.json', results)
                status['processed_tasks'] = len(results)
                write_json(args.output_dir / 'collection_status.json', status)
                print(json.dumps({'task_id': row['task_id'], 'stop_reason': row['stop_reason'],
                                  'accuracy': row['accuracy']}, ensure_ascii=False), flush=True)
        status['phase'] = 'finished'
    except BaseException as exc:
        status.update(phase='failed', error_type=type(exc).__name__)
        raise
    finally:
        write_json(args.output_dir / 'collection_status.json', status)
    return 0 if all(r['accuracy'] == 1 for r in results) else 1


if __name__ == '__main__':
    raise SystemExit(main())
