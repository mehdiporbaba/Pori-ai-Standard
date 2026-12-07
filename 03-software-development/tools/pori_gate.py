"""Run an explicitly reviewed project gate through pori_run; never deploy or approve."""
import argparse
import json
from pathlib import Path
import sys
from pori_run import require, read_json, run

GATES = ('FAST', 'MODULE', 'INTEGRATION', 'PACKAGE', 'FINAL')


def load_gate(config, name):
    require(isinstance(config, dict) and config.get('schema') == 1 and config.get('reviewed') is True,
            'Review and adapt the example; set reviewed=true only after inspecting every command')
    gates = config.get('gates')
    require(isinstance(gates, dict) and set(gates) == set(GATES), 'Define all five gates')
    gate = gates[name]
    require(isinstance(gate, dict) and isinstance(gate.get('joined'), bool), 'Explicit joined contract required')
    commands = gate.get('commands')
    require(isinstance(commands, list) and commands, 'Gate has no configured commands')
    preserve = gate.get('preserve', [])
    require(isinstance(preserve, list) and all(isinstance(s, str) and s for s in preserve), 'Invalid preserve list')
    return commands, gate['joined'], preserve


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog="Official website: https://baranai.ir | Telegram: @porbaba (https://t.me/porbaba)")
    parser.add_argument('gate', choices=GATES)
    parser.add_argument('--config', type=Path, required=True)
    parser.add_argument('--project', type=Path, default=Path.cwd())
    parser.add_argument('--scratch-root', type=Path)
    parser.add_argument('--approved', action='store_true', help='Reviewed local commands and scope')
    parser.add_argument('--milestone', action='store_true', help='Explicitly requested package or final gate')
    parser.add_argument('--keep', action='store_true')
    args = parser.parse_args()
    try:
        require(args.approved, 'Explicit --approved is required')
        require(args.gate not in ('PACKAGE', 'FINAL') or args.milestone, 'Milestone approval is required')
        commands, joined, preserve = load_gate(read_json(args.config), args.gate)
        result = run(commands, project=args.project, scratch_root=args.scratch_root, joined=joined,
                     keep=args.keep, preserve=preserve)
        print(json.dumps({'gate': args.gate, 'exit_code': result['exit_code'], 'steps': len(result['steps']),
                          'cleanup': result['cleanup'], 'evidence': result['evidence'],
                          'logical_bytes_removed': result['logical_bytes_removed'], 'seconds': result['seconds'],
                          'acceptance': 'not established by this runner'}, ensure_ascii=False))
        return result['exit_code']
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(f'Refused: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
