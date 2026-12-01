# tiny-checkers engine

A 4 KB Python checkers engine for the make.fun competition
`tiny-checkers-01-run-20261201`: bitboard move generation with compulsory
multi-jumps, alpha-beta negamax with iterative deepening to depth 12, a
262144-entry Zobrist transposition table, and a fixed 16000-node budget per
move. A man is worth 100, a king 200, plus piece-square terms. Fully
deterministic: no clock, no unseeded randomness.

[![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jorserful/tiny-checkers-20261201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jorserful/tiny-checkers-20261201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

Run with `MAKEFUN_ENV_URL` set to the trial env: `python3 main.py`.
