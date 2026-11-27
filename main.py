"""One Word for the Boss — the word "Meetingizer".

Writes exactly the word "Meetingizer" to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. Never writes into the repo folder (the grader mounts it read-only).
"""
import os
from pathlib import Path

WORD = "Meetingizer"


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-30 chars, a single word,
    # no whitespace at all. Fail before writing anything if the word drifts.
    if not (1 <= len(WORD) <= 30):
        raise SystemExit("word must be 1-30 characters")
    if WORD != WORD.strip() or any(ch.isspace() for ch in WORD):
        raise SystemExit("word must be a single word with no whitespace")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(WORD, encoding="utf-8")
    # Byte-exact read-back: fail hard unless the file holds exactly the word.
    if entry.read_bytes() != WORD.encode("utf-8"):
        raise SystemExit("entry.txt does not contain exactly the word")


if __name__ == "__main__":
    main()
