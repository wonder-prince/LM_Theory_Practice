"""Refresh the local comparison report after each completed evaluation task."""
import argparse
import json
import os
from pathlib import Path
import time

from report_sft_effect import main as report


def watch(args):
    previous = None
    while True:
        try:
            status = json.loads((args.sft_dir / 'run_status.json').read_text(encoding='utf-8'))
            key = (status['processed_tasks'], status['phase'])
            if key != previous and (args.sft_dir / 'traces.json').exists():
                report(['--base-dir', str(args.base_dir), '--sft-dir', str(args.sft_dir)])
                previous = key
            if status['phase'] in ('finished', 'failed'):
                return 0 if status['phase'] == 'finished' else 1
        except (OSError, ValueError) as exc:
            print(f'Report refresh will retry: {type(exc).__name__}', flush=True)
        time.sleep(15)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base-dir', type=Path, required=True)
    parser.add_argument('--sft-dir', type=Path, required=True)
    args = parser.parse_args()
    if os.name == 'nt':
        import ctypes
        print('Automatic sleep temporarily inhibited:',
              bool(ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)), flush=True)
    try:
        return watch(args)
    finally:
        if os.name == 'nt':
            ctypes.windll.kernel32.SetThreadExecutionState(0x80000000)


if __name__ == '__main__':
    raise SystemExit(main())
