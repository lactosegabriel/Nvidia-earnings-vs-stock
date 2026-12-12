"""Matplotlib charts saved as PNGs."""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

GREEN, RED, BLUE, GREY = "#2a9d62", "#d1495b", "#2f6fb0", "#8a8f98"


def _style(ax):
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.grid(axis="y", alpha=0.25)


def plot_reactions(events: pd.DataFrame, path: str | Path, window: int = 1) -> None:
    col = f"abn_{window}d"
    df = events.dropna(subset=[col])
    fig, ax = plt.subplots(figsize=(11, 4.5))
    ax.bar(
        df["earnings_date"].dt.strftime("%Y-%m"),
        df[col] * 100,
        color=[GREEN if v > 0 else RED for v in df[col]],
    )
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set_ylabel(f"{window}-day abnormal return (%)")
    ax.set_title(f"NVDA reaction to earnings vs. benchmark ({window}d)")
    plt.setp(ax.get_xticklabels(), rotation=60, ha="right", fontsize=8)
    _style(ax)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_avg_path(paths: pd.DataFrame, path: str | Path) -> None:
    if paths.empty:
        return
    mean = paths.mean(axis=1) * 100
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(paths.index, paths * 100, color=GREY, alpha=0.15, lw=1)
    ax.plot(mean.index, mean, color=BLUE, lw=2.5, label=f"Average (n={paths.shape[1]})")
    ax.axvline(0, color=GREY, ls="--", lw=0.8)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set_xlabel("Trading days from announcement (0 = last close before reaction)")
    ax.set_ylabel("Cumulative abnormal return (%)")
    ax.set_title("NVDA abnormal return around earnings")
    ax.legend(frameon=False)
    _style(ax)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_sentiment_scatter(
    events: pd.DataFrame, sentiment: pd.DataFrame, path: str | Path, window: int = 1, rho: float = np.nan
) -> None:
    m = events.merge(sentiment, on="earnings_date").dropna(subset=["tone", f"abn_{window}d"])
    if m.empty:
        return
    fig, ax = plt.subplots(figsize=(6.5, 5))
    ax.scatter(m["tone"], m[f"abn_{window}d"] * 100, color=BLUE, s=40)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set_xlabel("Transcript tone score (-1 to +1)")
    ax.set_ylabel(f"{window}-day abnormal return (%)")
    title = "Call tone vs. stock reaction"
    if not np.isnan(rho):
        title += f" (Spearman ρ = {rho:.2f})"
    ax.set_title(title)
    _style(ax)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
