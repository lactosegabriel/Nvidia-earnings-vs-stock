"""Command line entry point: `python -m nvda_earnings run ...`"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from . import analysis, data, plots, sentiment


def run(args: argparse.Namespace) -> int:
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    # --- prices
    if args.prices_csv:
        prices = data.load_prices_csv(args.prices_csv)
    else:
        prices = data.download_prices([args.ticker, args.bench], args.start, args.end)

    # --- earnings dates
    dates_csv = Path(args.dates_csv)
    if dates_csv.exists() and not pd.read_csv(dates_csv).empty:
        dates = data.load_earnings_dates_csv(dates_csv)
    else:
        dates = data.download_earnings_dates(args.ticker)
    if len(dates) == 0:
        print("No earnings dates found. Fill data/earnings_dates.csv and retry.")
        return 1

    # --- event study
    events = analysis.event_returns(prices, dates, args.ticker, args.bench)
    summary = analysis.summarize(events)
    paths = analysis.event_paths(prices, dates, args.ticker, args.bench)

    events.to_csv(out / "events.csv", index=False)
    summary.to_csv(out / "summary.csv", index=False)
    plots.plot_reactions(events, out / "reactions_1d.png")
    plots.plot_avg_path(paths, out / "avg_abnormal_path.png")

    print(f"{len(events)} events analysed\n")
    print(summary.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

    # --- optional transcript sentiment
    tdir = Path(args.transcripts)
    if tdir.exists():
        sent = sentiment.score_transcripts(tdir)
        if not sent.empty:
            sent.to_csv(out / "sentiment.csv", index=False)
            corr = analysis.sentiment_correlation(events, sent)
            plots.plot_sentiment_scatter(events, sent, out / "tone_vs_reaction.png", rho=corr["spearman_rho"])
            print(f"\nTone vs 1d abnormal return: {corr}")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="nvda_earnings", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="Run the full earnings event study")
    r.add_argument("--ticker", default="NVDA")
    r.add_argument("--bench", default="SPY", help="Benchmark ticker (e.g. SPY, QQQ, SMH)")
    r.add_argument("--start", default="2015-01-01")
    r.add_argument("--end", default=None)
    r.add_argument("--prices-csv", default=None, help="Offline prices CSV (date index, one column per ticker)")
    r.add_argument("--dates-csv", default="data/earnings_dates.csv")
    r.add_argument("--transcripts", default="data/transcripts")
    r.add_argument("--out", default="results")
    r.set_defaults(func=run)
    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
