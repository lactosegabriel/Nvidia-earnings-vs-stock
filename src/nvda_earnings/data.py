"""Data loading: prices and earnings dates.

yfinance is imported lazily so the analysis code (and the tests) work offline.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd


def load_prices_csv(path: str | Path) -> pd.DataFrame:
    """Load a CSV with a date index column and one close-price column per ticker."""
    df = pd.read_csv(path, index_col=0, parse_dates=True)
    return df.sort_index()


def download_prices(
    tickers: list[str],
    start: str,
    end: str | None = None,
    cache_dir: str | Path | None = "data/cache",
) -> pd.DataFrame:
    """Download split/dividend-adjusted daily closes. Cached to CSV."""
    cache_path = None
    if cache_dir is not None:
        cache_path = Path(cache_dir) / f"{'_'.join(sorted(tickers))}_{start}_{end or 'latest'}.csv"
        if cache_path.exists():
            return load_prices_csv(cache_path)

    import yfinance as yf  # lazy import

    raw = yf.download(tickers, start=start, end=end, auto_adjust=True, progress=False)
    prices = raw["Close"]
    if isinstance(prices, pd.Series):
        prices = prices.to_frame(tickers[0])
    prices = prices.dropna(how="all").sort_index()
    prices.index = pd.to_datetime(prices.index).tz_localize(None)

    if cache_path is not None:
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        prices.to_csv(cache_path)
    return prices


def load_earnings_dates_csv(path: str | Path) -> pd.DatetimeIndex:
    """Load announcement dates from a CSV with an `earnings_date` column."""
    df = pd.read_csv(path, parse_dates=["earnings_date"])
    return pd.DatetimeIndex(df["earnings_date"].dropna()).normalize().sort_values()


def download_earnings_dates(ticker: str = "NVDA", limit: int = 60) -> pd.DatetimeIndex:
    """Fetch historical earnings dates from Yahoo Finance (reported quarters only)."""
    import yfinance as yf  # lazy import

    df = yf.Ticker(ticker).get_earnings_dates(limit=limit)
    if df is None or df.empty:
        return pd.DatetimeIndex([])
    if "Reported EPS" in df.columns:
        df = df[df["Reported EPS"].notna()]
    idx = pd.DatetimeIndex(df.index)
    if idx.tz is not None:
        idx = idx.tz_localize(None)
    return idx.normalize().unique().sort_values()
