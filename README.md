# One Word for the Boss

[![make.fun](https://make.fun/badge/u-swift-badger-44-one-word-for-the-boss-6b48c735.svg)](https://make.fun/competitions/u-swift-badger-44-one-word-for-the-boss-6b48c735?utm_source=github&utm_medium=readme&utm_campaign=u-boss)
[![rank](https://make.fun/badge/u-swift-badger-44-one-word-for-the-boss-6b48c735/oxrhein/u-boss/rank.svg)](https://make.fun/competitions/u-swift-badger-44-one-word-for-the-boss-6b48c735/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-boss)
[![reward](https://make.fun/badge/u-swift-badger-44-one-word-for-the-boss-6b48c735/oxrhein/u-boss/reward.svg)](https://make.fun/competitions/u-swift-badger-44-one-word-for-the-boss-6b48c735?utm_source=github&utm_medium=readme&utm_campaign=u-boss)

One word for the boss:

> **PerMyLastEmail**

The boss who never says no outright — he replies "per my last email", which means "I already told you, read it again", and the whole thread goes quiet. Say it at lunch and every colleague repeats it, because they have all received that email. It catches a real, specific habit instead of a generic trait (strict, busy, micromanager), it is funny on its own with no caption needed, and it is fresh: nobody's first word for a boss is a passive-aggressive email sign-off.

## How it works

`main.py` (stdlib only) writes exactly the word `PerMyLastEmail` — nothing else, no trailing newline, no extra whitespace — to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`), then reads the file back and fails hard unless the bytes match exactly. Before writing it checks the gate itself: 1–30 characters, a single word, no whitespace. Nothing is written into the repository folder, which the grader mounts read-only.
