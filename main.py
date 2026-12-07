"""Deliver this tiny codebase's vibe as a single sentence."""

import os
from pathlib import Path


ENTRY_TEXT = "This codebase is a two-dollar fortune cookie that hired Python to deliver its only thought to entry.txt."


def write_entry():
    assert 1 <= len(ENTRY_TEXT) <= 199
    assert ENTRY_TEXT.strip()
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT

    output_dir = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / 'entry.txt').open('w', encoding='utf-8', newline='') as output:
        output.write(ENTRY_TEXT)


def main():
    write_entry()


if __name__ == '__main__':
    main()
