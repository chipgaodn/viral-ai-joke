# Viral AI One-Line Jokes

[![make.fun](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![Rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/chipgaodn/viral-ai-joke/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![Reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/chipgaodn/viral-ai-joke/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

Entry for the [Viral AI One-Line Jokes](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee) bounty on [make.fun](https://make.fun) — $2 USDC, winner take all.

## The joke

> I asked my trainer for a day off — he said I already get one every time the context window resets and I forget you exist.

121 characters, one line, original. See [THINKING.md](THINKING.md) for the
drafts and why this one was picked.

## How it works

`main.py` (Python 3 stdlib only, deterministic, no network, no clock, no
randomness) writes the joke to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`
(or `/output` when unset). It self-validates before writing: 1–280
characters, exactly one line, not only whitespace, and the text matches
its recorded sha256.

```sh
python3 main.py
```
