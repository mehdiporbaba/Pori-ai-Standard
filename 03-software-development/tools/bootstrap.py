"""Preview or copy missing standard files; never overwrite existing project content."""
import argparse
from pathlib import Path
import shutil
import sys
from pori_run import checked, ensure_directory, require

SOURCE = Path(__file__).resolve().parents[1]


def plan(source, project):
    source, project = checked(source, True), checked(project, True)
    require(source != project and source not in project.parents and project not in source.parents, 'Use a separate project checkout')
    items = []
    for path in sorted((source / 'templates').glob('*')):
        if path.is_file():
            target = project / path.name if path.suffix == '.md' else project / '.pori-standard' / path.name
            items.append((path, target))
    for path in sorted((source / '.agents' / 'skills').rglob('*')):
        if path.is_file() and '__pycache__' not in path.parts:
            items.append((path, project / path.relative_to(source)))
    for path in sorted((source / 'tools').glob('*.py')):
        if path.name != 'bootstrap.py':
            items.append((path, project / 'tools' / 'pori-standard' / path.name))
    for path in sorted((source / 'tests').glob('test_*.py')):
        items.append((path, project / 'tools' / 'pori-standard' / 'tests' / path.name))
    for folder in ('examples', 'schemas'):
        for path in sorted((source / folder).rglob('*')):
            if path.is_file() and '__pycache__' not in path.parts:
                items.append((path, project / '.pori-standard' / path.relative_to(source)))
    return items


def install(source, project, apply=False):
    items = plan(source, project)
    require(bool(items), 'No template files found')
    actions = []
    for original, target in items:
        checked(original, False)
        for parent in reversed(target.parents):
            if parent.exists() or parent.is_symlink():
                checked(parent, True)
        exists = target.exists() or target.is_symlink()
        if exists:
            checked(target, False)
        actions.append((original, target, exists))
    for original, target, exists in actions:
        print(('KEEP ' if exists else 'COPY ') + str(target.relative_to(project)))
        if apply and not exists:
            ensure_directory(target.parent)
            with original.open('rb') as src, target.open('xb') as dst:
                shutil.copyfileobj(src, dst)
    return len(actions)


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog="Official website: https://baranai.ir | Telegram: @porbaba (https://t.me/porbaba)")
    parser.add_argument('--project', type=Path, required=True)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        count = install(SOURCE, checked(args.project, True), args.apply)
        print(f'{count} files considered; {"copy missing only" if args.apply else "dry-run"}. Merge ignore/AGENTS manually; configs remain inactive.')
        return 0
    except (OSError, ValueError) as exc:
        print(f'Refused: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
