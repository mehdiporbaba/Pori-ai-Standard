"""Read an explicitly selected single-invocation Codex exec --json capture."""
from pathlib import Path
import hashlib
import sys
sys.dont_write_bytecode = True
from pori_local import require, strict_json
from pori_efficiency_common import MIB, Parser, cli, lines, stream_file

FIELDS = ('input_tokens', 'cached_input_tokens', 'cache_write_input_tokens', 'output_tokens', 'reasoning_output_tokens')
ITEMS = ('command_execution', 'mcp_tool_call', 'web_search', 'file_change')


def report(path, include_hash=False):
    usage = dict.fromkeys(FIELDS)
    counts = dict.fromkeys(ITEMS, 0)
    terminal = None
    seen = set()
    started = failed_commands = events = 0
    hasher = hashlib.sha256() if include_hash else None
    with stream_file(path, 256 * MIB) as (f, size):
        for number, line in lines(f, size, 8 * MIB, 200000):
            if hasher is not None:
                hasher.update(line)
            if number == 1:
                line = line.removeprefix(b'\xef\xbb\xbf')
            if not line.strip():
                continue
            ev = strict_json(line)
            require(isinstance(ev, dict) and isinstance(ev.get('type'), str), 'Invalid JSONL event')
            events += 1
            typ = ev['type']
            if typ == 'turn.started':
                started += 1
                require(started == 1 and terminal is None, 'Multiple invocations are ambiguous')
            elif typ in ('turn.completed', 'turn.failed'):
                require(terminal is None, 'Multiple terminal turns are ambiguous')
                terminal = typ
                if typ == 'turn.completed':
                    raw = ev.get('usage')
                    require(isinstance(raw, dict), 'Missing usage object')
                    for key in FIELDS:
                        val = raw.get(key)
                        require(val is None or (type(val) is int and 0 <= val <= 10**15), 'Invalid token counter')
                        usage[key] = val
            elif typ == 'item.completed':
                require(terminal is None, 'Item after terminal turn')
                item = ev.get('item')
                require(isinstance(item, dict) and isinstance(item.get('type'), str), 'Invalid completed item')
                if item['type'] in ITEMS:
                    ident = item.get('id')
                    require(isinstance(ident, str) and 0 < len(ident) <= 256, 'Invalid item ID')
                    require(ident not in seen, 'Duplicate completed item')
                    seen.add(ident)
                    counts[item['type']] += 1
                    if item['type'] == 'command_execution' and (item.get('status') == 'failed' or (type(item.get('exit_code')) is int and item['exit_code'] != 0)):
                        failed_commands += 1
    require(terminal != 'turn.completed' or started == 1, 'Completed capture lacks turn start')
    inp, cache, written, out, reason = (usage[k] for k in FIELDS)
    require(inp is None or cache is None or cache <= inp, 'Cached input exceeds input')
    require(inp is None or written is None or written <= inp, 'Cache write exceeds input')
    require(out is None or reason is None or reason <= out, 'Reasoning exceeds output')
    total = inp + out if inp is not None and out is not None else None
    result = {'status': 'completed_capture' if terminal == 'turn.completed' else 'failed_or_incomplete_capture',
            'events': events, 'terminal': terminal, 'usage': usage,
            'uncached_input_tokens': inp - cache if inp is not None and cache is not None else None,
            'observed_input_plus_output': total, 'completed_item_counts': counts,
            'failed_command_items': failed_commands, 'build_count': None, 'retry_count': None,
            'compaction_count': None, 'acceptance': 'not established', 'billing_or_quota': None}
    if hasher is not None:
        result['capture_sha256'] = hasher.hexdigest()
    return result


def compare(before, after, reviewed, accepted):
    require(reviewed, 'Confirm comparable tasks, model, effort, context and measurement scope')
    a, b = report(before), report(after)
    x, y = a['observed_input_plus_output'], b['observed_input_plus_output']
    valid = a['status'] == b['status'] == 'completed_capture' and x is not None and y is not None
    return {'status': 'observed_comparison' if valid else 'insufficient_usage', 'before': a, 'after': b,
            'difference_tokens': x-y if valid else None,
            'reduction_percent': round((x-y)*100/x, 3) if valid and x else None,
            'acceptance': 'operator_attested_both' if accepted else 'not established',
            'comparable_and_acceptance_attested': bool(valid and accepted), 'billing_or_quota': None}


def main():
    p = Parser(description=__doc__)
    sub = p.add_subparsers(dest='mode', required=True)
    r = sub.add_parser('report'); r.add_argument('capture', type=Path)
    c = sub.add_parser('compare'); c.add_argument('before', type=Path); c.add_argument('after', type=Path)
    c.add_argument('--comparable-reviewed', action='store_true'); c.add_argument('--both-acceptance-passed', action='store_true')
    a = p.parse_args()
    return report(a.capture) if a.mode == 'report' else compare(a.before, a.after, a.comparable_reviewed, a.both_acceptance_passed)


if __name__ == '__main__':
    raise SystemExit(cli(main))
