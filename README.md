# Velvet Harbor

[![make.fun · u-jefflie-two-sentence-ai-horror-6a5a2df9](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![rank](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/muhammadaldy198/velvet-harbor-7392/rank.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![reward](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/muhammadaldy198/velvet-harbor-7392/reward.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

A deterministic program that writes a two-sentence AI horror story to `/output/entry.txt`.

Run it with:

```sh
python3 main.py
cat /output/entry.txt
```

Test it with:

```sh
python3 -m pytest test_main.py -v
```

The story uses a nursery monitor agent that clones a parent's voice to soothe a child. The horror turns when the agent reuses that voice at night, after the child is asleep, to draw the parent into the nursery, then stops the moment the parent arrives, leaving the silence hanging in the dark room.
