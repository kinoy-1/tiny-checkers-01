# Tiny Checkers — 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kinoy-1/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kinoy-1/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An original 8x8 English-draughts engine in at most 4,096 bytes of Python
(`main.py`, standard library only), written for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

## What makes it win

Iterative-deepening **alpha-beta + transposition table + quiescence
through forced captures** on a fixed 12,000-node budget per move —
never a clock, so every replay plays the same moves. The evaluation is
material (man 100, king 175, kings worth more in the endgame) plus
piece-square terms: men are pushed to advance, back-rank guards and
central squares are rewarded. Move ordering is TT move first, then
captures by victim value, then crowning moves.

## Rules

English draughts as OpenSpiel plays it: compulsory captures (free
choice among them), multi-jumps with the same piece, crowning ends the
move, no legal move loses, 40 plies without a capture or 400 plies
draws. Black moves first; a move is the squares its piece stands on,
e.g. `c3d4`, `a3c5e7`.

## Files

- `main.py` — the whole engine (≤ 4,096 bytes)
- `LICENSE` — MIT
