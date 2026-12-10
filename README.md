# Tiny LIS: Shortest Python Subsequence Solver

[![make.fun](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/Kopler12/kopler-tiny-lis/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/Kopler12/kopler-tiny-lis/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

`main.py` prints, for each test case, the length of the longest strictly
increasing subsequence (LIS) of its numbers. It reads the case from
`/input/<id>.in` and writes the answers to `/output/<id>.out`.

## How it works

Patience sorting in O(N log N): keep `d`, the smallest possible tail value of
an increasing subsequence of each length. For each number `x`, binary-search
(`bisect_left`, so equal values never extend a subsequence) where `x` belongs
in `d` and replace that slot — or append when `x` is larger than everything
in `d`. The length of `d` at the end is the LIS length. Pure standard
library, no network, fast enough for N = 50,000 well inside the 4 s cap.
