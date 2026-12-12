import numpy as np
import pandas as pd
import pytest

from nvda_earnings import analysis, sentiment


@pytest.fixture
def prices():
    idx = pd.bdate_range("2024-01-01", periods=120)
    spy = pd.Series(100.0, index=idx)  # flat benchmark
    nvda = pd.Series(100.0, index=idx)
    # announcement Wed 2024-02-21 after close; stock jumps +10% on Thu 2024-02-22
    nvda.loc["2024-02-22":] = 110.0
    return pd.DataFrame({"NVDA": nvda, "SPY": spy})


def test_after_close_reaction_is_next_trading_day(prices):
    ev = analysis.event_returns(prices, ["2024-02-21"], bench="SPY")
    assert len(ev) == 1
    row = ev.iloc[0]
    assert row["base_date"] == pd.Timestamp("2024-02-21")
    assert row["reaction_date"] == pd.Timestamp("2024-02-22")
    assert row["ret_1d"] == pytest.approx(0.10)
    assert row["abn_1d"] == pytest.approx(0.10)
    # price stays flat after the jump, so longer windows keep the +10%
    assert row["abn_20d"] == pytest.approx(0.10)


def test_pre_market_uses_same_day(prices):
    ev = analysis.event_returns(prices, ["2024-02-22"], after_close=False)
    assert ev.iloc[0]["reaction_date"] == pd.Timestamp("2024-02-22")
    assert ev.iloc[0]["ret_1d"] == pytest.approx(0.10)


def test_weekend_announcement_maps_to_prior_close(prices):
    ev = analysis.event_returns(prices, ["2024-02-24"])  # Saturday
    assert ev.iloc[0]["base_date"] == pd.Timestamp("2024-02-23")


def test_future_event_skipped(prices):
    assert analysis.event_returns(prices, ["2030-01-01"]).empty


def test_summary_hit_rate(prices):
    ev = analysis.event_returns(prices, ["2024-02-21", "2024-03-20"])
    s = analysis.summarize(ev)
    one_day = s[s["window"] == "1d"].iloc[0]
    assert one_day["n"] == 2
    assert one_day["hit_rate"] == pytest.approx(0.5)  # second event has 0 abnormal return


def test_event_paths_zero_at_base(prices):
    paths = analysis.event_paths(prices, ["2024-02-21"], pre=5, post=10)
    assert paths.loc[0].iloc[0] == pytest.approx(0.0)
    assert paths.loc[1].iloc[0] == pytest.approx(np.log(1.10))


def test_sentiment_scoring():
    pos = sentiment.score_text("Record growth and strong demand")
    neg = sentiment.score_text("Weak demand, supply constraints and risk")
    assert pos["tone"] > 0 > neg["tone"]
    assert sentiment.score_text("hello world")["tone"] == 0.0


def test_sentiment_correlation_perfect():
    events = pd.DataFrame(
        {"earnings_date": pd.to_datetime(["2024-01-01", "2024-02-01", "2024-03-01", "2024-04-01"]),
         "abn_1d": [-0.05, 0.0, 0.03, 0.08]}
    )
    sent = pd.DataFrame({"earnings_date": events["earnings_date"], "tone": [-0.5, -0.1, 0.2, 0.6]})
    out = analysis.sentiment_correlation(events, sent)
    assert out["spearman_rho"] == pytest.approx(1.0)
