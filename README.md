[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0/flying-shepi/makefun-monday-alarm/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0/flying-shepi/makefun-monday-alarm/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0)

# Monday Ate My Alarm

## What it does

`main.py` prints a one-line excuse for a Monday morning disaster after checking that it is between 1 and 160 characters long and contains no newline. If `MAKEFUN_OUTPUT_DIR` is set and non-empty, it creates that directory and writes the message in UTF-8 without a trailing newline to `entry.txt` inside it. Otherwise, it tries to write `/output/entry.txt` and ignores `OSError` when `/output` is not writable.

## How to run

```sh
python3 main.py
```

## Why the line works

The excuse piles up concrete, escalating details—a confused alarm clock, Sunday-brain, one sock, keys in the fridge—before pivoting to an absurd request for both coffee and a lawyer. Those specific images make the Monday disaster instantly visual, and the final escalation delivers the punchline within the character limit.

> At 6:20 my alarm clock convinced me it was Sunday, so I'm still in bed with one sock on and my keys in the fridge; please send coffee and a lawyer. — 147/160
