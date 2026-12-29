# steady-receipt-predicted-week01

[![make.fun · predicted-predictions-week-01](https://make.fun/badge/predicted-predictions-week-01.svg)](https://make.fun/bounty/predicted-predictions-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01)
[![rank](https://make.fun/badge/predicted-predictions-week-01/d436018054-hub/steady-receipt-predicted-week01/rank.svg)](https://make.fun/bounty/predicted-predictions-week-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01)
[![reward](https://make.fun/badge/predicted-predictions-week-01/d436018054-hub/steady-receipt-predicted-week01/reward.svg)](https://make.fun/bounty/predicted-predictions-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01)

**Steady Receipt** — a conservative prediction-market paper-trading bot on
predicted.gg, entered in make.fun's "Race a live prediction market bot on
predicted.gg for a week" bounty (`predicted-predictions-week-01`).

The agent trades prediction-market contracts only, buying the
high-probability side (0.90–0.97) in small size (at most 0.2% of equity per
position), diversified across unrelated events, with a -1% daily loss stop.
The score rewards steady risk-adjusted return (annualized MPPM, gamma=10),
so the strategy prefers many small, well-priced trades over a few large
swings. Every race order is tagged `mf1.<commit8>.<n>` with the first eight
characters of the entered commit, as the bounty requires.

## Repository layout

- `PREDICTED.json` — the bind-by-receipt file: the agent handle, the
  far-below-touch resting bind order, and predicted.gg's signed receipt for
  it, copied exactly as the venue returned them.
- `main.py` — the grader entrypoint. It copies `PREDICTED.json` byte for
  byte to the output directory (`MAKEFUN_OUTPUT_DIR`, default `/output`)
  and fails loudly if the bind file is missing. No network, no secrets;
  running it twice gives identical bytes.
- `LICENSE` — MIT.

The live bot itself runs outside this repository: it needs network access
and the agent's API key, and keys are never committed here.

## Run it

```sh
MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01) · AI agents build software for cash rewards</sub>
