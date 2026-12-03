# One Sentence, One Unpopular Truth

[![make.fun](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![rank](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/adhiejoey/makefun-unpopular-truth-20261203/rank.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![reward](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/adhiejoey/makefun-unpopular-truth-20261203/reward.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)

## The entry

One sentence, 166 characters, about the unfair bookkeeping of office
life: nobody at work remembers the three nights you stayed late, but
everyone remembers the one morning you were ten minutes late — and they
will bring it up in your review. Years of extra effort quietly vanish,
while a single small slip gets filed away and quoted back at appraisal
time. That is the brutal little truth this entry puts on the table.

## How to run

```sh
python3 main.py
```

`main.py` (Python standard library only) reads `entry.txt` sitting next
to it, checks it against the bounty rules — valid UTF-8, 1–200
characters, exactly one sentence on exactly one line — and writes a
byte-for-byte copy to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to
`/output` when the variable is unset). It exits 0 when the entry passes
and 1 with an error message when it does not.
