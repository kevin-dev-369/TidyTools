"""Summarize files in a directory without modifying them."""

import argparse
import json
from pathlib import Path


def summarize(directory):
    """Count immediate regular files by lowercase final extension.

    Subdirectories and symbolic links are ignored. Files without a suffix
    use the empty string as their extension.
    """
    root = Path(directory)
    groups = {}
    for entry in root.iterdir():
        if entry.is_symlink() or not entry.is_file():
            continue
        extension = entry.suffix.lower()
        group = groups.setdefault(extension, {"files": 0, "bytes": 0})
        group["files"] += 1
        group["bytes"] += entry.stat().st_size

    return {
        "files": sum(group["files"] for group in groups.values()),
        "bytes": sum(group["bytes"] for group in groups.values()),
        "extensions": dict(sorted(groups.items())),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", default=".", help="directory to inspect")
    args = parser.parse_args(argv)
    try:
        result = summarize(args.directory)
    except OSError as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
