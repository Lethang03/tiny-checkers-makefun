# Tiny checkers engine — 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Lethang03/tiny-checkers-makefun/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Lethang03/tiny-checkers-makefun/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel rules) in a single
`main.py` of at most 4,096 bytes, pure Python 3.13 standard library, no
dependencies. It plays the house ladder through the env at
`MAKEFUN_ENV_URL`: `POST /game` serves the game in play, `POST /move`
plays a move, `POST /resign` gives a game up.

## How it works

- **Bitboards.** The 32 dark squares are one 32-bit integer per side
  plus a king mask; move generation is table-driven jumps/steps with
  compulsory captures and multi-jumps, verified against an independent
  array-board reference on 3,000 random positions.
- **Search.** Negamax alpha-beta with iterative deepening, a
  transposition table, killer moves, capture-first move ordering
  and capture quiescence. The search counts nodes, never the clock,
  so a replayed trial plays the same moves.
- **Budget.** 7,000 nodes a move (depth up to 12, deeper in the
  endgame: 16 with 10 or fewer pieces, 20 with 6 or fewer), a single
  legal move is played at once, and a position that is a forced mate
  or 6 men down is resigned to save the trial clock.
- **Evaluation.** Material (man 100, king 130) plus piece-square
  tables (advancement, centre, back-rank guards, king
  centralisation) and a trade bonus that favours swapping pieces
  when ahead.

## Practice-set results

Graded locally with the kit (`grade-local --driver process`):

| | this engine | house starter |
|---|---|---|
| Trial-0 Elo | **1,170** | 168 |
| Trial-0 | 4W / 12D / 8L | 1W / 0D / 4L |
| Trial-1 Elo | 1,079 | — |
| Mean Elo (2 trials) | **1,124.5** | — |
| Replay | matched byte-for-byte, both trials | matched |

## Run it

```sh
# as the grader runs it (the env serves the games):
MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3 main.py
```

No build step, no dependencies: `main.py` runs as-is on Python 3.13.

## Layout

- `main.py` — the whole engine: HTTP loop, bitboard move generation,
  search, evaluation
- `LICENSE` — MIT (the kit starter's, byte-identical)

---

<sub>Entered on [make.fun](https://make.fun/?ref=15dh68ty&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
