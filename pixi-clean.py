#!/usr/bin/env python3
"""pixi-clean: find and remove all `.pixi` directories under a given root.

Usage:
  python pixi-clean.py /path/to/root [--dry-run] [--yes]

Features:
- Uses pathlib and shutil
- Dry-run mode lists targets without deleting
- Interactive confirmation before deletion
- --yes / -y to override prompt and delete immediately
"""
from __future__ import annotations

import argparse
from pathlib import Path
import shutil
from typing import List


def find_pixi_dirs(root: Path) -> List[Path]:
    """Return a list of directories named '.pixi' under root.

    The returned paths are absolute and sorted for stable output.
    """
    root = root.expanduser().resolve()
    if not root.exists():
        raise FileNotFoundError(f"Root path does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"Root path is not a directory: {root}")

    results: List[Path] = []
    # rglob with pattern '.pixi' finds entries named .pixi at any depth
    for p in root.rglob('.pixi'):
        try:
            # include only directories (skip files named .pixi if any)
            if p.is_dir():
                results.append(p.resolve())
        except OSError:
            # ignore paths we can't stat
            continue

    # Sort paths to make output deterministic
    results.sort()
    return results


def delete_dirs(dirs: List[Path]) -> int:
    """Delete directories in the list. Returns number of successfully deleted dirs."""
    deleted = 0
    for d in dirs:
        try:
            shutil.rmtree(d)
            print(f"Deleted: {d}")
            deleted += 1
        except Exception as exc:
            print(f"Failed to delete {d}: {exc}")
    return deleted


def prompt_yes_no(prompt: str) -> bool:
    resp = input(f"{prompt} [y/N]: ").strip().lower()
    return resp == 'y' or resp == 'yes'


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog='pixi-clean',
        description="Find and remove all directories named '.pixi' under a root path",
    )
    parser.add_argument('root', help='Top-most directory to search', nargs='?', default='.')
    parser.add_argument('-n', '--dry-run', action='store_true', help="Don't delete; only list targets")
    parser.add_argument('-y', '--yes', action='store_true', help="Don't prompt; delete immediately")
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose output')

    args = parser.parse_args(argv)

    try:
        root = Path(args.root)
        pixi_dirs = find_pixi_dirs(root)
    except (FileNotFoundError, NotADirectoryError) as e:
        print(f"Error: {e}")
        return 2

    if not pixi_dirs:
        print(f"No '.pixi' directories found under: {root.resolve()}")
        return 0

    print(f"Found {len(pixi_dirs)} '.pixi' director{'y' if len(pixi_dirs)==1 else 'ies'}:")
    for p in pixi_dirs:
        print(f"  {p}")

    if args.dry_run:
        print("\nDry-run mode: no changes made.")
        return 0

    if not args.yes:
        proceed = prompt_yes_no(f"Proceed to delete the {len(pixi_dirs)} entries listed above?")
        if not proceed:
            print("Aborted by user. No directories were deleted.")
            return 0

    # Perform deletion
    print("\nDeleting...")
    deleted_count = delete_dirs(pixi_dirs)
    print(f"\nSummary: attempted={len(pixi_dirs)} deleted={deleted_count}")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
