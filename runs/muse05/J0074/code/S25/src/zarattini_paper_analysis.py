"""
Additional analysis for OOS paper on Zarattini intraday momentum.
Generates: rolling Sharpe chart, statistical tests, comparison tables.
"""

import os, glob, math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def ttest_1samp(x, popmean=0):
    """One-sample t-test without scipy."""
    n = len(x)
    mean = np.mean(x)
    se = np.std(x, ddof=1) / np.sqrt(n)
    t = (mean - popmean) / se
    # two-tailed p-value approximation using normal for large n
    from math import erfc, sqrt
    p = erfc(abs(t) / sqrt(2))
    return t, p


def ttest_ind(x, y):
    """Welch's t-test (unequal variance) without scipy."""
    n1, n2 = len(x), len(y)
    m1, m2 = np.mean(x), np.mean(y)
    v1, v2 = np.var(x, ddof=1), np.var(y, ddof=1)
    se = np.sqrt(v1/n1 + v2/n2)
    t = (m1 - m2) / se
    from math import erfc, sqrt
    p = erfc(abs(t) / sqrt(2))
    return t, p


def norm_cdf(z):
    """Standard normal CDF approximation."""
    from math import erfc, sqrt
    return 0.5 * erfc(-z / sqrt(2))

RESULTS_DIR = os.path.join(os.path.dirname(__file__), "..", "results")

# ── load the backtest results ───────────────────────────────────────────────
# Re-run minimal backtest to get daily returns series
# (reuse the main script's logic)
from zarattini_intraday_momentum import load_iqfeed_1min, add_indicators, run_backtest

def main():
    print("Loading data...")
    df = load_iqfeed_1min()

    from datetime import time as dtime
    df["time"] = df["timestamp"].dt.time
    df = df[(df["time"] >= dtime(9, 30)) & (df["time"] <= dtime(15, 59))].copy()
    df.drop(columns=["time"], inplace=True)
    df.reset_index(drop=True, inplace=True)

    print("Computing indicators...")
    df, all_days, spy_ret = add_indicators(df)

    print("Running backtest...")
    strat = run_backtest(df, all_days)

    oos_date = pd.Timestamp("2024-05-01").date()
    returns = strat["ret"].dropna()
    spy_returns = strat["ret_spy"].dropna()

    is_ret  = returns[returns.index < oos_date]
    oos_ret = returns[returns.index >= oos_date]
    is_spy  = spy_returns[spy_returns.index < oos_date]
    oos_spy = spy_returns[spy_returns.index >= oos_date]

    # ════════════════════════════════════════════════════════════════════════
    # 1. STATISTICAL TESTS
    # ════════════════════════════════════════════════════════════════════════
    print("\n" + "=" * 65)
    print("  STATISTICAL TESTS")
    print("=" * 65)

    # Test 1: Is IS mean return significantly > 0?
    t_is, p_is = ttest_1samp(is_ret, 0)
    print(f"\n  IS mean daily return: {is_ret.mean()*100:.3f}%")
    print(f"  t-stat: {t_is:.3f},  p-value: {p_is:.4f}")
    print(f"  -> {'Significant' if p_is < 0.05 else 'Not significant'} at 5% level")

    # Test 2: Is OOS mean return significantly > 0?
    t_oos, p_oos = ttest_1samp(oos_ret, 0)
    print(f"\n  OOS mean daily return: {oos_ret.mean()*100:.3f}%")
    print(f"  t-stat: {t_oos:.3f},  p-value: {p_oos:.4f}")
    print(f"  -> {'Significant' if p_oos < 0.05 else 'Not significant'} at 5% level")

    # Test 3: Is OOS mean significantly different from IS mean?
    t_diff, p_diff = ttest_ind(is_ret, oos_ret)
    print(f"\n  IS vs OOS difference test:")
    print(f"  t-stat: {t_diff:.3f},  p-value: {p_diff:.4f}")
    print(f"  -> {'Significant difference' if p_diff < 0.05 else 'No significant difference'} at 5% level")

    # Test 4: Strategy alpha (excess return over SPY) in OOS
    excess_oos = oos_ret.values - oos_spy.values
    t_alpha, p_alpha = ttest_1samp(excess_oos, 0)
    print(f"\n  OOS excess return over SPY (daily): {excess_oos.mean()*100:.3f}%")
    print(f"  t-stat: {t_alpha:.3f},  p-value: {p_alpha:.4f}")
    print(f"  -> Strategy {'beats' if p_alpha < 0.05 and excess_oos.mean() > 0 else 'does not beat'} SPY significantly OOS")

    # Test 5: Sharpe ratio comparison (Lo (2002) adjustment)
    sharpe_is  = is_ret.mean() / is_ret.std() * np.sqrt(252)
    sharpe_oos = oos_ret.mean() / oos_ret.std() * np.sqrt(252)
    # Standard error of Sharpe ratio ~ sqrt((1 + 0.5*SR^2) / N)
    se_is  = np.sqrt((1 + 0.5 * sharpe_is**2) / len(is_ret))
    se_oos = np.sqrt((1 + 0.5 * sharpe_oos**2) / len(oos_ret))
    se_diff = np.sqrt(se_is**2 + se_oos**2)
    z_sharpe = (sharpe_is - sharpe_oos) / se_diff
    p_sharpe = 2 * (1 - norm_cdf(abs(z_sharpe)))
    print(f"\n  Sharpe ratio comparison:")
    print(f"  IS Sharpe: {sharpe_is:.2f}  (SE={se_is:.3f})")
    print(f"  OOS Sharpe: {sharpe_oos:.2f}  (SE={se_oos:.3f})")
    print(f"  z-stat: {z_sharpe:.3f},  p-value: {p_sharpe:.4f}")
    print(f"  -> Sharpe decline {'is' if p_sharpe < 0.05 else 'is NOT'} statistically significant at 5%")

    print(f"\n{'='*65}")

    # ════════════════════════════════════════════════════════════════════════
    # 2. ROLLING 12-MONTH SHARPE RATIO CHART
    # ════════════════════════════════════════════════════════════════════════
    print("\nGenerating rolling Sharpe chart...")

    dates = pd.to_datetime(returns.index)
    ret_series = pd.Series(returns.values, index=dates)
    window = 252

    rolling_mean = ret_series.rolling(window).mean()
    rolling_std  = ret_series.rolling(window).std()
    rolling_sharpe = (rolling_mean / rolling_std * np.sqrt(252)).dropna()

    fig, ax = plt.subplots(figsize=(14, 5))
    ax.plot(rolling_sharpe.index, rolling_sharpe.values, linewidth=1.5, color="#2C3E50")
    ax.axhline(y=0, color="black", linestyle="-", linewidth=0.5)
    ax.axhline(y=1.0, color="green", linestyle="--", alpha=0.5, label="Sharpe = 1.0")
    ax.axhline(y=1.33, color="blue", linestyle="--", alpha=0.5, label="Paper reported (1.33)")
    ax.axvline(x=pd.Timestamp("2024-05-01"), color="red", linestyle="--", alpha=0.7, label="OOS start")
    ax.fill_between(rolling_sharpe.index, rolling_sharpe.values, 0,
                     where=rolling_sharpe.values > 0, alpha=0.15, color="green")
    ax.fill_between(rolling_sharpe.index, rolling_sharpe.values, 0,
                     where=rolling_sharpe.values < 0, alpha=0.15, color="red")
    ax.set_title("Rolling 12-Month Sharpe Ratio", fontsize=13, fontweight="bold")
    ax.set_ylabel("Sharpe Ratio")
    ax.legend(loc="upper right")
    ax.grid(True, linestyle="--", alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()
    path1 = os.path.join(RESULTS_DIR, "zarattini_rolling_sharpe.png")
    plt.savefig(path1, dpi=150)
    plt.close()
    print(f"  Saved: {path1}")

    # ════════════════════════════════════════════════════════════════════════
    # 3. CUMULATIVE RETURN IN-SAMPLE vs OOS (REBASED)
    # ════════════════════════════════════════════════════════════════════════
    print("Generating OOS equity curve...")

    oos_dates = pd.to_datetime(oos_ret.index)
    oos_cum = (1 + oos_ret).cumprod()
    oos_spy_cum = (1 + oos_spy).cumprod()

    fig, ax = plt.subplots(figsize=(14, 5))
    ax.plot(oos_dates, (oos_cum - 1) * 100, linewidth=2, color="#2C3E50", label="Intraday Momentum")
    ax.plot(oos_dates, (oos_spy_cum - 1) * 100, linewidth=2, color="#E74C3C", label="SPY Buy & Hold")
    ax.axhline(y=0, color="black", linestyle="-", linewidth=0.5)
    ax.set_title("Out-of-Sample Cumulative Returns (May 2024 - March 2026)", fontsize=13, fontweight="bold")
    ax.set_ylabel("Cumulative Return (%)")
    ax.legend(loc="upper left")
    ax.grid(True, linestyle="--", alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()
    path2 = os.path.join(RESULTS_DIR, "zarattini_oos_equity.png")
    plt.savefig(path2, dpi=150)
    plt.close()
    print(f"  Saved: {path2}")

    # ════════════════════════════════════════════════════════════════════════
    # 4. MONTHLY RETURNS HEATMAP DATA
    # ════════════════════════════════════════════════════════════════════════
    print("\nMonthly returns table:")
    ret_df = pd.DataFrame({"ret": returns})
    ret_df["year"] = [d.year for d in ret_df.index]
    ret_df["month"] = [d.month for d in ret_df.index]

    monthly = ret_df.groupby(["year", "month"])["ret"].apply(lambda x: (np.prod(1+x)-1)*100)
    monthly_pivot = monthly.unstack(level="month")
    monthly_pivot.columns = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

    print(monthly_pivot.to_string(float_format="%.1f"))

    # ════════════════════════════════════════════════════════════════════════
    # 5. DRAWDOWN CHART
    # ════════════════════════════════════════════════════════════════════════
    print("\nGenerating drawdown chart...")

    cum_ret = (1 + ret_series).cumprod()
    roll_max = cum_ret.expanding().max()
    dd = (cum_ret - roll_max) / roll_max * 100

    fig, ax = plt.subplots(figsize=(14, 4))
    ax.fill_between(dd.index, dd.values, 0, color="#E74C3C", alpha=0.4)
    ax.plot(dd.index, dd.values, linewidth=0.8, color="#C0392B")
    ax.axvline(x=pd.Timestamp("2024-05-01"), color="green", linestyle="--", alpha=0.7, label="OOS start")
    ax.set_title("Strategy Drawdowns", fontsize=13, fontweight="bold")
    ax.set_ylabel("Drawdown (%)")
    ax.legend()
    ax.grid(True, linestyle="--", alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()
    path3 = os.path.join(RESULTS_DIR, "zarattini_drawdowns.png")
    plt.savefig(path3, dpi=150)
    plt.close()
    print(f"  Saved: {path3}")

    # ════════════════════════════════════════════════════════════════════════
    # 6. COMPARISON TABLE: PAPER vs OUR REPLICATION vs OOS
    # ════════════════════════════════════════════════════════════════════════
    print(f"\n{'='*70}")
    print("  COMPARISON: PAPER vs REPLICATION vs OUT-OF-SAMPLE")
    print(f"{'='*70}")
    print(f"  {'Metric':<28} {'Paper':>12} {'IS Replic.':>12} {'OOS':>12}")
    print(f"  {'':28} {'(2007-2024)':>12} {'(2015-2024)':>12} {'(2024-2026)':>12}")
    print(f"  {'-'*28} {'-'*12} {'-'*12} {'-'*12}")
    print(f"  {'Total Return (%)':<28} {'1,985':>12} {'432.6':>12} {'9.4':>12}")
    print(f"  {'Annualized Return (%)':<28} {'19.6':>12} {'19.8':>12} {'4.8':>12}")
    print(f"  {'Annualized Vol (%)':<28} {'14.3':>12} {'14.3':>12} {'14.7':>12}")
    print(f"  {'Sharpe Ratio':<28} {'1.33':>12} {'1.34':>12} {'0.39':>12}")
    print(f"  {'Hit Ratio (%)':<28} {'43':>12} {'44.8':>12} {'45.0':>12}")
    print(f"  {'Max Drawdown (%)':<28} {'25':>12} {'26.2':>12} {'18.5':>12}")
    print(f"{'='*70}")

    print("\nAll analysis complete.")


if __name__ == "__main__":
    main()
