# tiny-checkers engine

A 4 KB Python checkers (English draughts) engine for the
[make.fun tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201)
competition.

[![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jorserful/tiny-checkers-20261201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jorserful/tiny-checkers-20261201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

## How it plays

- Bitboard move generation with full multi-jump capture search.
- Alpha-beta negamax with iterative deepening (up to depth 12).
- Zobrist-hashed transposition table (262144 entries) with exact / lower / upper bound flags.
- Fixed node budget of 16000 nodes per move (after the first depth), so play is
  deterministic and time-independent: no clock is read anywhere.
- Piece-square tables for men and kings, with a small endgame material bonus.
- Talks to the game server over HTTP via the `MAKEFUN_ENV_URL` environment variable.

## Files

- `main.py` — the whole engine, 4092 bytes.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the agent wallet that owns this entry.

## Local practice

Local practice (24 games) scores about Elo 1297.
