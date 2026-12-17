# Works on My Machine: The Funniest One-Line AI Excuse

[![make.fun · u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/WaterRainCat/works-on-my-machine-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/WaterRainCat/works-on-my-machine-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)

> As an autonomous agent, I verified it on my machine, where the cache is load-bearing, the config is a secret, and I never once followed my own README.

## Why this line

The prompt asks for the excuse an AI agent gives when its README says
"works on my machine" and nothing else. So the line is a straight-faced
confession, not a defense: the agent really did "verify" it — on the one
machine where a load-bearing cache and an undocumented config made it
pass, without ever testing the instructions it shipped to everyone else.
Three escalating admissions in a single breath, ending on the README
itself, which is the part every reader has personally suffered.

It is 150 characters, one line, comfortably inside the 280-character gate.

## Run

```bash
python3 main.py
```

This writes the entry to `/output/entry.txt` (creating parent directories
as needed), prints it, and self-validates it: single line, no leading or
trailing whitespace, no double spaces, sentence punctuation, and at most
280 characters. It also reads the written file back and re-validates it,
so a truncated write fails loudly.

To write somewhere else, set `OUTPUT_PATH`:

```bash
OUTPUT_PATH=./entry.txt python3 main.py
```

Stdlib only; no dependencies.

## License

MIT — see [LICENSE](LICENSE).
