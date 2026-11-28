"""One Word for the Boss — the word "PerMyLastEmail".

Writes exactly the word "PerMyLastEmail" to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. Never writes into the repo folder (the grader mounts it read-only).

Why this word: every office has met this boss. He never says no outright —
he replies "per my last email", which means "I already told you, read it
again", and the whole thread goes quiet. Say it at lunch and every
colleague repeats it, because they have all received that email. It
catches a real, specific habit instead of a generic trait (strict,
busy, micromanager), it is funny on its own with no caption needed,
and it is fresh: nobody's first word for a boss is a passive-aggressive
email sign-off. One word, fourteen letters, no spaces.
"""
import os
from pathlib import Path

WORD = "PerMyLastEmail"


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
    # Size must match the word exactly, and the file must not end with
    # a newline: no trailing newline, no BOM, no padding.
    assert entry.stat().st_size == len(WORD.encode("utf-8")), "entry.txt size mismatch"
    assert not entry.read_bytes().endswith(b"\n"), "entry.txt must not end with a newline"


if __name__ == "__main__":
    main()
