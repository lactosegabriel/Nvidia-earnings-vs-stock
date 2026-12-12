"""Baseline transcript tone scoring.

Transcripts live in a folder as `YYYY-MM-DD.txt` (file name = announcement date).
This is a deliberately simple word-list baseline. Swap in FinBERT or an LLM
scorer later (see README roadmap) and keep the same output columns.
"""
from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

POSITIVE = {
    "record", "strong", "stronger", "growth", "growing", "accelerate", "accelerating",
    "demand", "exceeded", "outperform", "momentum", "robust", "increase", "increased",
    "expansion", "leadership", "improve", "improved", "surge", "healthy", "confident",
    "opportunity", "successful", "ramp", "ramping", "breakthrough", "strength", "exceptional",
}
NEGATIVE = {
    "decline", "declined", "decrease", "decreased", "weak", "weaker", "softness",
    "headwind", "headwinds", "constraint", "constraints", "shortage", "uncertainty",
    "uncertain", "risk", "risks", "challenge", "challenges", "challenging", "restrictions",
    "charge", "charges", "loss", "slowdown", "pressure", "volatile", "disruption",
}

_WORD = re.compile(r"[a-z']+")


def score_text(text: str) -> dict:
    words = _WORD.findall(text.lower())
    pos = sum(w in POSITIVE for w in words)
    neg = sum(w in NEGATIVE for w in words)
    tone = (pos - neg) / (pos + neg) if (pos + neg) else 0.0
    return {"pos": pos, "neg": neg, "tone": tone, "n_words": len(words)}


def score_transcripts(folder: str | Path) -> pd.DataFrame:
    """Score every `YYYY-MM-DD.txt` file in `folder`. Returns an empty frame if none."""
    rows = []
    for path in sorted(Path(folder).glob("*.txt")):
        try:
            date = pd.Timestamp(path.stem)
        except ValueError:
            continue  # ignore files not named by date
        rows.append({"earnings_date": date.normalize(), **score_text(path.read_text(errors="ignore"))})
    return pd.DataFrame(rows, columns=["earnings_date", "pos", "neg", "tone", "n_words"])
