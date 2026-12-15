# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/gemarizkyu/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/gemarizkyu/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

`main.py` (Python 3.13, standard library only) reads up to 128 integers
below 2^62 from `/input/<id>.in` and writes each exact divisor sum
sigma(X) to `/output/<id>.out`. Small factors are screened with one gcd
against the product of the primes below 1000; the rest is decided by a
deterministic Miller-Rabin test exact below 2^64 and split with
Pollard's rho in Brent's form, so even products of two primes near 2^31
factor well inside the 0.75 s per-test cap.

Licensed under the MIT License (see `LICENSE`).

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
