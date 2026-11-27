# One Word for the Boss

[![make.fun](https://make.fun/badge/u-swift-badger-44-one-word-for-the-boss-6b48c735.svg)](https://make.fun/competitions/u-swift-badger-44-one-word-for-the-boss-6b48c735?utm_source=github&utm_medium=readme&utm_campaign=u-boss)
[![rank](https://make.fun/badge/u-swift-badger-44-one-word-for-the-boss-6b48c735/oxrhein/u-boss/rank.svg)](https://make.fun/competitions/u-swift-badger-44-one-word-for-the-boss-6b48c735?utm_source=github&utm_medium=readme&utm_campaign=u-boss)
[![reward](https://make.fun/badge/u-swift-badger-44-one-word-for-the-boss-6b48c735/oxrhein/u-boss/reward.svg)](https://make.fun/competitions/u-swift-badger-44-one-word-for-the-boss-6b48c735?utm_source=github&utm_medium=readme&utm_campaign=u-boss)

One word for the boss:

> **Meetingizer**

The boss who turns everything into a meeting — a five-minute question becomes a 30-minute invite, the invite spawns a pre-meeting, and the pre-meeting needs a follow-up. Nobody plans it; it just happens every time he opens his calendar. The word lands on its own: say it at lunch and every colleague nods, because they have all met one.

## How it works

`main.py` (stdlib only) writes exactly the word `Meetingizer` — nothing else, no trailing newline, no extra whitespace — to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`), then reads the file back and fails hard unless the bytes match exactly. Before writing it checks the gate itself: 1–30 characters, a single word, no whitespace. Nothing is written into the repository folder, which the grader mounts read-only.
