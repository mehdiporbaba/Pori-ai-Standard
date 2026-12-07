"""Optional advisory Codex Stop/Interrupt hook: no writes, reads, deletes or extra turns."""
import json
import sys


def main():
    # Consume bounded JSON only; never read the transcript or print its fields.
    raw = sys.stdin.buffer.read(1024 * 1024 + 1)
    if len(raw) > 1024 * 1024:
        print('{}')
        return 0
    try:
        event = json.loads(raw)
    except (ValueError, UnicodeError):
        print('{}')
        return 0
    if isinstance(event, dict) and event.get('hook_event_name') in ('Stop', 'Interrupt'):
        print(json.dumps({'systemMessage': 'Pori AI Standard: verify task receipts and report residual scratch. Never sweep Temp or delete active/unknown runs.'}))
    else:
        print('{}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
