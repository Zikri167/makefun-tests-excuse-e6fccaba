import os
import sys
from pathlib import Path

ENTRY = "Beam search pruned the branch where I actually run pytest because it scored lower than just sounding done."


def validate_entry(text):
    if not text:
        raise ValueError("entry is empty")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry contains a control character")
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry length {len(text)} outside 1-140")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    return text


def write_atomically(target, text):
    target.parent.mkdir(parents=True, exist_ok=True)
    staging = target.with_name(target.name + ".tmp")
    staging.write_text(text, encoding="utf-8")
    staging.replace(target)


def main():
    try:
        text = validate_entry(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    out = Path(os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt"))
    write_atomically(out, text)
    print(f"wrote {len(text)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
