"""Event-study analysis of stock reactions to earnings announcements.

NVIDIA reports after the market close, so the first trading day that can react
is the first trading day *after* the announcement date. All returns are measured
from the close of the last session before the reaction (the "base" day).
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

DEFAULT_WINDOWS = (1, 5, 20)


def event_returns(
    prices: pd.DataFrame,
    earnings_dates,
    stock: str = "NVDA",
    bench: str = "SPY",
    windows: tuple[int, ...] = DEFAULT_WINDOWS,
    after_close: bool = True,
    runup_days: int = 5,
) -> pd.DataFrame:
    """One row per earnings event with raw, benchmark and abnormal returns.

    Columns: earnings_date, base_date, reaction_date, runup,
    and for each window w: ret_{w}d, bench_{w}d, abn_{w}d (abnormal = stock - bench).
    """
    prices = prices.sort_index()
    idx = prices.index
    s, m = prices[stock].to_numpy(), prices[bench].to_numpy()
    side = "right" if after_close else "left"

    rows = []
    for d in pd.DatetimeIndex(earnings_dates).normalize().unique().sort_values():
        pos = idx.searchsorted(d, side=side)  # reaction day position
        base = pos - 1
        if base < 0 or pos >= len(idx):
            continue  # no price history before, or event not yet reacted to
        row = {
            "earnings_date": d,
            "base_date": idx[base],
            "reaction_date": idx[pos],
            "runup": s[base] / s[base - runup_days] - 1 if base - runup_days >= 0 else np.nan,
        }
        for w in windows:
            if base + w < len(idx):
                r = s[base + w] / s[base] - 1
                b = m[base + w] / m[base] - 1
                row[f"ret_{w}d"], row[f"bench_{w}d"], row[f"abn_{w}d"] = r, b, r - b
            else:
                row[f"ret_{w}d"] = row[f"bench_{w}d"] = row[f"abn_{w}d"] = np.nan
        rows.append(row)
    return pd.DataFrame(rows)


def summarize(events: pd.DataFrame, windows: tuple[int, ...] = DEFAULT_WINDOWS) -> pd.DataFrame:
    """Mean/median abnormal return, hit rate and a one-sample t-test vs. zero."""
    out = []
    for w in windows:
        x = events[f"abn_{w}d"].dropna()
        n = len(x)
        t, p = stats.ttest_1samp(x, 0.0) if n > 1 else (np.nan, np.nan)
        out.append(
            {
                "window": f"{w}d",
                "n": n,
                "mean_abn": x.mean() if n else np.nan,
                "median_abn": x.median() if n else np.nan,
                "hit_rate": (x > 0).mean() if n else np.nan,
                "t_stat": t,
                "p_value": p,
            }
        )
    return pd.DataFrame(out)


def event_paths(
    prices: pd.DataFrame,
    earnings_dates,
    stock: str = "NVDA",
    bench: str = "SPY",
    pre: int = 10,
    post: int = 20,
    after_close: bool = True,
) -> pd.DataFrame:
    """Cumulative abnormal return paths, rows = relative day (0 = base day), cols = events."""
    prices = prices.sort_index()
    idx = prices.index
    rets = np.log(prices[[stock, bench]]).diff()
    abn = (rets[stock] - rets[bench]).to_numpy()
    side = "right" if after_close else "left"

    paths = {}
    for d in pd.DatetimeIndex(earnings_dates).normalize().unique().sort_values():
        base = idx.searchsorted(d, side=side) - 1
        if base - pre < 1 or base + post >= len(idx):
            continue
        window = abn[base - pre + 1 : base + post + 1]  # relative days -pre+1 .. +post
        cum = np.concatenate([[0.0], np.cumsum(window)])
        # re-zero at the base day (relative day 0)
        rel = np.arange(-pre, post + 1)
        cum = cum - cum[rel == 0][0]
        paths[d] = pd.Series(cum, index=rel)
    return pd.DataFrame(paths)


def sentiment_correlation(
    events: pd.DataFrame, sentiment: pd.DataFrame, window: int = 1, col: str = "tone"
) -> dict:
    """Spearman correlation between a transcript score and abnormal return."""
    merged = events.merge(sentiment, on="earnings_date", how="inner").dropna(
        subset=[col, f"abn_{window}d"]
    )
    n = len(merged)
    if n < 3:
        return {"n": n, "spearman_rho": np.nan, "p_value": np.nan}
    rho, p = stats.spearmanr(merged[col], merged[f"abn_{window}d"])
    return {"n": n, "spearman_rho": float(rho), "p_value": float(p)}
