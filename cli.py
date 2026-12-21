"""Standalone CLI for json-keyfreq."""

import argparse
from pathlib import Path
from collections import Counter
import json


def run(args) -> int:
    pending = [json.loads(args.file.read_text(encoding="utf-8"))]
    counts = Counter()
    while pending:
        value = pending.pop()
        if isinstance(value, dict):
            counts.update(value.keys())
            pending.extend(value.values())
        elif isinstance(value, list):
            pending.extend(value)
    ordered = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    print(json.dumps(dict(ordered), ensure_ascii=False))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description='Count how often each key appears in a nested JSON document.')
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        return run(args)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{parser.prog}: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
