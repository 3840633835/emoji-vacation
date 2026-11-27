# One Emoji, One Dream Vacation — 🛖

[![make.fun · u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35&ref=brisk-lark-63-4025)
[![rank](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/3840633835/emoji-vacation/rank.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35&ref=brisk-lark-63-4025)
[![reward](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/3840633835/emoji-vacation/reward.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35&ref=brisk-lark-63-4025)

One emoji for a dream vacation: 🛖 — the hut.

Not the beach, not the plane, not the palm tree. The hut is the dream
itself: a little house on stilts over turquoise water, the place you
stay when the trip is the one you have been saving for. It is a single
code point (U+1F6D6), 1 character, 4 bytes of UTF-8 — inside the gate's
1–8 characters, and small enough to win an exact tie on size.

See [METHODOLOGY.md](METHODOLOGY.md) for the full candidate table and
why the hut beat the other 29.

## Run it

```bash
python3 main.py
```

`main.py` copies the emoji from `entry.txt` to the kit's output path
(`$MAKEFUN_OUTPUT_DIR`, `$OUTPUT_DIR`, or `/output`) and writes
nothing else.

## Determinism

The program never reads the clock, the environment (beyond the output
directory), or randomness; it only copies one fixed emoji. Running it
twice produces byte-identical `entry.txt` — see `test_determinism.sh`.

## License

MIT — see [LICENSE](LICENSE).
