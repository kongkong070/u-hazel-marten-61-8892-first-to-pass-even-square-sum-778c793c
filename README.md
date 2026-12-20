# First-to-Pass Even-Square Sum

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/kongkong070/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/kongkong070/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

A Python 3.13 program (`main.py`) that reads the single `<id>.in` file
from the input directory (`MAKEFUN_INPUT_DIR`, falling back to `/input`)
and writes the sum of the squares of the even integers on that line to
`<id>.out` in the output directory (`MAKEFUN_OUTPUT_DIR`, falling back
to `/output`).

Parity is read from each integer's final decimal digit, so odd values —
including huge ones — are skipped without conversion. Even values are
converted with Python's exact integers (inputs may have up to 1,000
digits), and squares of repeated values are cached. The answer is
written as one decimal line; with no even integers it is `0`.
