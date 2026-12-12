# NVIDIA Earnings Calls vs. Stock Performance

Does what NVIDIA says on its earnings call, and how the numbers land, explain how the stock moves afterward?
This project runs an **event study** around every NVDA earnings announcement and (optionally) scores the
**tone of the call transcript** to see if it relates to the price reaction.

## What it computes

For each earnings event:

- **Reaction returns** at 1, 5 and 20 trading days, measured from the last close before the reaction.
- **Abnormal return** = NVDA return minus a benchmark (default `SPY`; try `QQQ` or `SMH` for semis).
- **Pre-earnings run-up** over the prior 5 trading days.
- **Average cumulative abnormal return path** from -10 to +20 trading days.
- **Transcript tone score** (positive vs. negative finance words) and its Spearman correlation with the 1-day abnormal return.

NVIDIA reports **after the market close**, so the reaction day is the next trading day. Prices are
split/dividend-adjusted (matters for the 4-for-1 in 2021 and the 10-for-1 in 2024).

## Quick start

```bash
git clone <your-repo-url> && cd nvda-earnings-vs-stock
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest -q

python -m nvda_earnings run --bench SPY --start 2015-01-01
```

Outputs land in `results/`: `events.csv`, `summary.csv`, `reactions_1d.png`, `avg_abnormal_path.png`
(plus `sentiment.csv` and `tone_vs_reaction.png` when transcripts are present).

### Earnings dates
By default dates come from Yahoo Finance (via `yfinance`), which only goes back a limited number of quarters.
For full history, list dates in `data/earnings_dates.csv` (column `earnings_date`, `YYYY-MM-DD`). Take them
from NVIDIA's investor relations site, which is the authoritative source. The CSV wins if it has rows.

### Transcripts
Save each call as `data/transcripts/YYYY-MM-DD.txt` (file name = announcement date). Check the licence of
wherever you get them before committing the text to a public repo; the `.txt` files are safest left out
of git.

## Project layout

```
src/nvda_earnings/
  data.py        prices + earnings dates (yfinance, CSV, caching)
  analysis.py    event returns, summary stats, CAR paths, sentiment correlation
  sentiment.py   baseline word-list tone scorer
  plots.py       charts
  cli.py         `python -m nvda_earnings run`
tests/           pytest suite on synthetic prices (runs offline)
```

## Caveats

- ~40-60 events is a **small sample**. Treat p-values loosely and avoid over-reading any single quarter.
- Earnings reactions are driven mostly by results vs. expectations and guidance, not call tone. The
  baseline tone score is a crude proxy; a surprise measure (EPS/revenue vs. consensus) is the natural next feature.
- Correlation is not causation. Not financial advice.

## Plan to finish by Dec 31, 2026

| When | Milestone |
|------|-----------|
| Dec 10-13 | Push this scaffold to GitHub, run on real data, confirm CI is green |
| Dec 14-20 | Fill `earnings_dates.csv` from NVIDIA IR; collect transcripts; add EPS/revenue surprise vs. consensus |
| Dec 21-26 | Upgrade tone scoring (FinBERT or LLM), add guidance-change and Q&A-vs-prepared-remarks features, regression of reaction on surprise + tone |
| Dec 27-29 | Write up findings in `docs/findings.md` with charts; add a notebook walkthrough |
| Dec 30-31 | Polish README, tag `v1.0.0`, publish |

## Push to GitHub

```bash
git init -b main && git add . && git commit -m "Initial commit: NVDA earnings event study"
gh repo create nvda-earnings-vs-stock --public --source=. --push
```
