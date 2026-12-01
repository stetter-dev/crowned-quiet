# tiny-checkers-01: 4KB checkers engine

A bitboard alpha-beta checkers engine in a single 4,096-byte Python file
(standard library only). Negamax with iterative deepening on a fixed node
budget, transposition table, history ordering, capture extension, and a
piece-square evaluation (man 100 / king 175, advance/centre/back-rank
terms, endgame trade term). Deterministic: no clock, no randomness; every
move is a pure function of the position, so live and replay agree.

Plays the house gauntlet through the env at MAKEFUN_ENV_URL.

## Design notes

Search is negamax alpha-beta with iterative deepening on a fixed node
budget (14M nodes total), so strength does not depend on wall-clock
speed: the same position always yields the same move. A transposition
table and history ordering keep the budget focused on the sharpest
lines; captures are extended so tactics are not cut short by the
horizon. The evaluation is piece-square (man 100, king 175) with
advance, centre and back-rank terms plus an endgame trade term that
rewards winning simplifications.

## Validation

20-game head-to-head against the house baseline checkers-lite (fixed
depth 7, both colours): 18 wins, 2 draws, 0 losses. On the house
adaptive practice ladder the engine scored around Elo 1000 in trial 0.
Search correctness was cross-checked move-for-move against the house
depth-8 engine on 154 positions.
