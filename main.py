"""Write the bounty entry text to the output folder."""

import os
import sys
from pathlib import Path

TEXT = "I've checked all my dependencies and they're fine. I need one with a known CVE so the security review has something to find."


def output_dir() -> Path:
    named = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if named is None:
        named = os.environ.get("OUTPUT_DIR", "/output")
    return Path(named)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
