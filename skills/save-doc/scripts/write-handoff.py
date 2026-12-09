#!/usr/bin/env python3
"""Publish a handoff with the next daily sequence in its folder."""

import argparse
import json
import os
import re
import sys
from datetime import date
from pathlib import Path
from tempfile import gettempdir

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from shared_utils import handoff_sequence, parse_frontmatter  # noqa: E402


def lock_publication(lock_file):
    if os.name == 'nt':
        import msvcrt

        msvcrt.locking(lock_file.fileno(), msvcrt.LK_LOCK, 1)
    else:
        import fcntl

        fcntl.flock(lock_file, fcntl.LOCK_EX)


def publish(docs_dir: Path, folder: Path, draft: str) -> Path:
    folder = (docs_dir / folder).resolve()
    if not folder.is_relative_to(docs_dir) or folder.name != '_session-handoff':
        raise ValueError('choose an _session-handoff folder under the verified DOCS_DIR')

    frontmatter = parse_frontmatter(draft)
    day = frontmatter.get('date', '')
    topic = frontmatter.get('topic', '')
    if not isinstance(day, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', day):
        raise ValueError('the draft needs a date in YYYY-MM-DD format')
    date.fromisoformat(day)
    if not isinstance(topic, str) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', topic):
        raise ValueError('the draft needs a lowercase kebab-case topic')
    if '{{HANDOFF_PATH}}' not in draft:
        raise ValueError('include {{HANDOFF_PATH}} in the draft resume prompt')

    folder.mkdir(parents=True, exist_ok=True)
    with (Path(gettempdir()) / 'my-agent-skills-handoff.lock').open('ab+') as lock_file:
        lock_file.seek(0)
        lock_publication(lock_file)
        same_day = folder.glob(f'{day}-*-handoff.md')
        sequence = 1 + max((handoff_sequence(file.name) for file in same_day), default=0)
        if sequence > 999:
            raise ValueError(f'daily handoff sequence exhausted in {folder} for {day}')
        target = folder / f'{day}-{sequence:03d}-{topic}-handoff.md'
        relative_path = target.relative_to(docs_dir).as_posix()
        content = draft.replace('{{HANDOFF_PATH}}', relative_path)
        with target.open('x', encoding='utf-8', newline='\n') as output:
            try:
                output.write(content)
                output.flush()
            except BaseException:
                output.close()
                target.unlink()
                raise
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--docs-dir', type=Path, default=os.environ.get('DOCS_DIR'))
    parser.add_argument('--folder', type=Path, required=True, help='handoff folder relative to DOCS_DIR')
    parser.add_argument('draft', type=Path, help='UTF-8 Markdown draft outside the vault')
    args = parser.parse_args()
    if args.docs_dir is None or not args.docs_dir.is_dir():
        parser.error('set DOCS_DIR or pass --docs-dir for an existing directory')
    try:
        path = publish(args.docs_dir.resolve(), args.folder, args.draft.read_text(encoding='utf-8-sig'))
    except (OSError, ValueError) as error:
        parser.exit(1, f'Error: {error}\n')
    print(json.dumps({'path': str(path)}, ensure_ascii=True))


if __name__ == '__main__':
    main()
