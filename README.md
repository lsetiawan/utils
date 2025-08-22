# utils

Don's utility scripts

## pixi-clean

`pixi-clean.py` is a small CLI tool that searches for directories named `.pixi` under a given root and optionally removes them.

Usage examples:

- Show help:

```bash
python3 pixi-clean.py --help
```

- Dry-run (lists targets, makes no changes):

```bash
python3 pixi-clean.py /path/to/project --dry-run
```

- Interactive delete (prompts before deleting):

```bash
python3 pixi-clean.py /path/to/project
```

- Force delete without prompt:

```bash
python3 pixi-clean.py /path/to/project -y
```

Notes:

- The script uses only the Python standard library (pathlib, shutil, argparse).
- Use `--dry-run` first to confirm which `.pixi` directories will be removed.
