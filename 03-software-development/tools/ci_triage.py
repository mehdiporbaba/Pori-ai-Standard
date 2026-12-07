"""Assess a sanitized CI receipt offline; never retry, cancel, merge or deploy."""
import argparse
import json
from pathlib import Path
import re
import sys

ACTIVE = {'queued', 'in_progress', 'requested', 'waiting', 'pending'}
CONCLUSIONS = {'success', 'failure', 'cancelled', 'skipped', 'neutral', 'timed_out', 'action_required', 'stale', 'startup_failure'}
CATEGORIES = {'infrastructure_transient', 'infrastructure_deterministic', 'provenance', 'fixture', 'assertion', 'security', 'unknown'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def positive(value):
    return type(value) is int and value > 0


def sha(value):
    return isinstance(value, str) and re.fullmatch(r'[a-f0-9]{40}|[a-f0-9]{64}', value) is not None


def assess(receipt):
    require(isinstance(receipt, dict) and type(receipt.get('schema')) is int and receipt['schema'] == 1, 'Unknown receipt schema')
    for key in ('workflow', 'ref', 'event'):
        value = receipt.get(key)
        require(isinstance(value, str) and 0 < len(value.strip()) <= 300 and '\n' not in value and '\r' not in value, f'Invalid {key}')
    require(sha(receipt.get('head_sha')) and sha(receipt.get('current_head_sha')), 'Full verified commit SHAs required')
    require(positive(receipt.get('run_id')) and positive(receipt.get('run_attempt')), 'Invalid run identity')
    job_id = receipt.get('job_id')
    require(job_id is None or positive(job_id), 'Invalid job identity')
    status, conclusion = receipt.get('status'), receipt.get('conclusion')
    require(isinstance(status, str) and status in ACTIVE | {'completed'}, 'Unknown run status')
    require((status in ACTIVE and conclusion is None) or (status == 'completed' and isinstance(conclusion, str) and conclusion in CONCLUSIONS), 'Inconsistent conclusion')
    first = receipt.get('first_failure')
    category = None
    transient = False
    if conclusion in {'failure', 'timed_out', 'startup_failure'}:
        require(isinstance(first, dict), 'Record first failing step; use category unknown if unresolved')
        category = first.get('category')
        require(isinstance(category, str) and category in CATEGORIES, 'Invalid failure category')
        for key in ('step', 'evidence'):
            value = first.get(key)
            require(isinstance(value, str) and 0 < len(value.strip()) <= 600, f'Missing or oversized {key}')
        require(type(first.get('transient_verified')) is bool, 'Record whether transient cause is verified')
        transient = first['transient_verified']
        require(not transient or category == 'infrastructure_transient', 'Only verified transient infrastructure failures are retry candidates')
    else:
        require(first is None, 'Failure evidence requires a failed conclusion')
    retry_safe = receipt.get('retry_safe', False)
    require(type(retry_safe) is bool, 'retry_safe must be explicitly boolean')
    current = receipt['head_sha'] == receipt['current_head_sha']
    if not current:
        action = 'historical_only'
    elif status in ACTIVE:
        action = 'observe_without_repeated_polling'
    elif conclusion == 'success':
        action = 'verify_required_job_and_test_coverage'
    elif conclusion in {'failure', 'timed_out', 'startup_failure'}:
        if category == 'infrastructure_transient' and transient and retry_safe and receipt['run_attempt'] == 1 and job_id is not None:
            action = 'one_targeted_retry_after_review'
        else:
            action = 'investigate_or_fix_before_new_run'
    else:
        action = 'not_a_pass_review_blocker'
    return {'schema': 1, 'run_id': receipt['run_id'], 'job_id': job_id, 'head_sha': receipt['head_sha'],
            'run_attempt': receipt['run_attempt'], 'status': status, 'conclusion': conclusion,
            'category': category, 'current_head': current, 'action': action,
            'automatic_action': False, 'acceptance_established': False}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, epilog="Official website: https://baranai.ir | Telegram: @porbaba (https://t.me/porbaba)")
    parser.add_argument('receipt', type=Path, help='Local sanitized JSON; do not include raw logs or secrets')
    args = parser.parse_args(argv)
    try:
        with args.receipt.open('rb') as stream:
            raw = stream.read(65537)
        require(len(raw) <= 65536, 'Receipt is too large; provide bounded sanitized evidence')
        result = assess(json.loads(raw))
    except (OSError, ValueError, UnicodeError, TypeError) as error:
        print(f'Refused CI receipt: {type(error).__name__}', file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
