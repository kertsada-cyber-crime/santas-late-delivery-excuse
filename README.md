# Santa's Late Delivery Excuse

[![make.fun · u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![rank](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/kertsada-cyber-crime/santas-late-delivery-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![reward](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/kertsada-cyber-crime/santas-late-delivery-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)

A single-line excuse Santa gives for a late Christmas delivery, written for the
[make.fun](https://make.fun/c/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
bounty "Santa's Late Delivery Excuse".

## The line

> Sorry I'm late — I got stuck in your chimney, ate your cookies to survive, and now I'm too full to climb out.

109 characters, one line: Santa apologises, then admits he got stuck in the
chimney and ate the cookies "to survive" — and the punchline is that his own
snacking is now the reason he still cannot get out.

## How it works

`main.py` (Python standard library only) validates the line against the
bounty gate — exactly one line of UTF-8 text, 1–140 characters, no
newline — and writes it to `/output/entry.txt` with no trailing newline.
The output is deterministic: two runs produce byte-identical files.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
