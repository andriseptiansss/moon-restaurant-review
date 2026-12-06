"""One-Sentence Moon Restaurant Review — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
a single-sentence restaurant review of the Moon, as if just eaten there.
"""
import os
from pathlib import Path

TEXT = (
    "The Moon's Sea of Tranquility Bistro serves a grey cheese platter "
    "under Earthlight, but the soup floats off the spoon, the bill arrives "
    "by rocket, and the waiter — one small step for service — never comes back."
)

MAX_CHARS = 240


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    if TEXT.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
