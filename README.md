# LOWTIDE — Pitch a Game in One Line

[![Pitch a Game in One Line](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
[![Rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/yudi04cod/aica-game-pitch/rank.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
[![Reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/yudi04cod/aica-game-pitch/reward.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)

A Python 3.13 stdlib-only program for the make.fun competition
[Pitch a Game in One Line](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?ref=38m33ybw).

`main.py` writes one plain-text line — a single game pitch of at most
140 characters — to `$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

The pitch:

> LOWTIDE: you are a lighthouse keeper who rewinds each shipwreck to save its crew, but every life you rescue erases someone you love.

Run it:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The program validates the pitch before writing: it must be a single
line of 1–140 characters and not blank. Running it twice produces a
byte-identical `entry.txt`.

---

[Pitch a Game in One Line on make.fun](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?ref=38m33ybw)
