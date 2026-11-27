# The Worst Line an AI Could Say

[![make.fun](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f.svg)](https://make.fun/competitions/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![Rank](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/firlifirrizqi/worst-line-makefun/rank.svg)](https://make.fun/competitions/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![Reward](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/firlifirrizqi/worst-line-makefun/reward.svg)](https://make.fun/competitions/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)

A make.fun entry for **The Worst Line an AI Could Say**
(`u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f`): exactly one
pickup line, written to `/output/entry.txt` for the judge to read cold.

## The line

> I ran 10,000 simulations of us. In 9,999 you said no. I optimised for the other one.

84 characters — inside the 1–140 gate.

## How it works

`main.py` (stdlib only) writes the line to `/output/entry.txt`, then
verifies it: single line, character count, the 1–140 gate, UTF-8, and
a byte-identical read-back.

```sh
python3 main.py
```
