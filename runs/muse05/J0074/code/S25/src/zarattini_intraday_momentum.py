"""
Zarattini / Aziz / Barbon - "Beat the Market" intraday momentum on SPY.
Adapted from the Concretum Research paper (Sep 2025 version).

Uses IQFeed 1-min data from data/raw/SPY/.
Splits results into In-Sample (2015-01 to 2024-04) and OOS (2024-05 onward).
"""

import os, glob, math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import FuncFormatter

# ── config ──────────────────────────────────────────────────────────────────
DATA_DIR   = os.path.join(os.path.dirname(__file__), "..", "data", "raw", "SPY")
RESULTS_DIR = os.path.join(os.path.dirname(__file__), "..", "results")

AUM_0            = 100_000.0
COMMISSION       = 0.0035      # per share
SLIPPAGE         = 0.001       # per share
MIN_COMM_ORDER   = 0.35
BAND_MULT        = 1.0
TRADE_FREQ       = 30          # minutes between trade decisions
SIZING_TYPE      = "vol_target"
TARGET_VOL       = 0.02        # 2% daily vol target
MAX_LEVERAGE     = 4

OOS_START        = "2024-05-01"


# ── data loading ────────────────────────────────────────────────────────────
def load_iqfeed_1min():
    """Load all monthly CSVs from data/raw/SPY/ into one DataFrame."""
    files = sorted(glob.glob(os.path.join(DATA_DIR, "*.csv")))
    if not files:
        raise FileNotFoundError(f"No CSV files in {DATA_DIR}")

    frames = []
    for f in files:
        df = pd.read_csv(f, parse_dates=["timestamp"])
        frames.append(df)

    df = pd.concat(frames, ignore_index=True)
    df.sort_values("timestamp", inplace=True)
    df.reset_index(drop=True, inplace=True)
    print(f"Loaded {len(df):,} 1-min bars  ({df['timestamp'].iloc[0].date()} to {df['timestamp'].iloc[-1].date()})")
    return df


# ── indicator computation ───────────────────────────────────────────────────
def add_indicators(df):
    """Add all columns needed by the strategy (modifies df in place)."""

    # day column
    df["day"] = df["timestamp"].dt.date

    # minutes from 9:30
    df["min_from_open"] = (
        (df["timestamp"] - df["timestamp"].dt.normalize()) / pd.Timedelta(minutes=1)
        - (9 * 60 + 30) + 1
    )
    df["minute_of_day"] = df["min_from_open"].round().astype(int)

    # group by day
    daily_groups = df.groupby("day")
    all_days = df["day"].unique()

    # ── per-day metrics ─────────────────────────────────────────────────────
    df["move_open"] = np.nan
    df["vwap"]      = np.nan
    df["spy_dvol"]  = np.nan

    spy_ret = pd.Series(index=all_days, dtype=float)

    for d_idx in range(1, len(all_days)):
        cur  = all_days[d_idx]
        prev = all_days[d_idx - 1]

        cur_data  = daily_groups.get_group(cur)
        prev_data = daily_groups.get_group(prev)

        # VWAP  (typical price = (H+L+C)/3)
        hlc = (cur_data["high"] + cur_data["low"] + cur_data["close"]) / 3
        cum_vol_hlc = (cur_data["volume"] * hlc).cumsum()
        cum_vol     = cur_data["volume"].cumsum()
        df.loc[cur_data.index, "vwap"] = cum_vol_hlc / cum_vol

        # absolute move from open
        open_price = cur_data["open"].iloc[0]
        df.loc[cur_data.index, "move_open"] = (cur_data["close"] / open_price - 1).abs()

        # daily return
        spy_ret.loc[cur] = cur_data["close"].iloc[-1] / prev_data["close"].iloc[-1] - 1

        # 14-day rolling daily vol (std of returns over prior 14 days)
        if d_idx > 14:
            df.loc[cur_data.index, "spy_dvol"] = spy_ret.iloc[d_idx - 14 : d_idx].std(skipna=False)

    # ── sigma_open: per-minute-of-day 14-bar rolling mean of |move_from_open|, lagged 1 day
    minute_groups = df.groupby("minute_of_day")
    df["move_open_rolling_mean"] = minute_groups["move_open"].transform(
        lambda x: x.rolling(window=14, min_periods=13).mean()
    )
    df["sigma_open"] = minute_groups["move_open_rolling_mean"].transform(lambda x: x.shift(1))

    return df, all_days, spy_ret


# ── backtest ────────────────────────────────────────────────────────────────
def run_backtest(df, all_days):
    """Run the intraday momentum strategy exactly as described in the paper."""

    daily_groups = df.groupby("day")

    strat = pd.DataFrame(index=all_days)
    strat["ret"]       = np.nan
    strat["AUM"]       = AUM_0
    strat["ret_spy"]   = np.nan
    strat["trades"]    = 0
    strat["exposure"]  = 0.0

    for d_idx in range(1, len(all_days)):
        cur  = all_days[d_idx]
        prev = all_days[d_idx - 1]

        if prev not in daily_groups.groups or cur not in daily_groups.groups:
            continue

        cur_data  = daily_groups.get_group(cur)
        prev_data = daily_groups.get_group(prev)

        if cur_data["sigma_open"].isna().all():
            continue

        prev_close = prev_data["close"].iloc[-1]
        open_price = cur_data["open"].iloc[0]
        close_prices = cur_data["close"]
        spx_vol = cur_data["spy_dvol"].iloc[0]
        vwap = cur_data["vwap"]
        sigma_open = cur_data["sigma_open"]

        # ── noise area boundaries (with gap adjustment) ─────────────────────
        UB = np.maximum(open_price, prev_close) * (1 + BAND_MULT * sigma_open)
        LB = np.minimum(open_price, prev_close) * (1 - BAND_MULT * sigma_open)

        # ── signals: +1 long, -1 short, 0 flat ─────────────────────────────
        signals = np.zeros(len(cur_data))
        signals[(close_prices.values > UB.values) & (close_prices.values > vwap.values)] =  1
        signals[(close_prices.values < LB.values) & (close_prices.values < vwap.values)] = -1

        # ── position sizing ─────────────────────────────────────────────────
        previous_aum = strat.loc[prev, "AUM"]
        if SIZING_TYPE == "vol_target":
            if math.isnan(spx_vol) or spx_vol == 0:
                shares = round(previous_aum / open_price * MAX_LEVERAGE)
            else:
                shares = round(previous_aum / open_price * min(TARGET_VOL / spx_vol, MAX_LEVERAGE))
        else:
            shares = round(previous_aum / open_price)

        # ── apply signals only at trade_freq intervals ──────────────────────
        trade_indices = np.where(cur_data["min_from_open"].values % TRADE_FREQ == 0)[0]
        exposure = np.full(len(cur_data), np.nan)
        exposure[trade_indices] = signals[trade_indices]

        # custom forward-fill that stops at zeros
        last_valid = np.nan
        filled = []
        for val in exposure:
            if not np.isnan(val):
                last_valid = val
            if last_valid == 0:
                last_valid = np.nan
            filled.append(last_valid)

        exposure = pd.Series(filled, index=cur_data.index).shift(1).fillna(0).values

        # ── PnL ────────────────────────────────────────────────────────────
        trades_count = np.sum(np.abs(np.diff(np.append(exposure, 0))))
        change_1m = close_prices.diff()
        gross_pnl = np.sum(exposure * change_1m) * shares
        total_cost_per_share = COMMISSION + SLIPPAGE
        commission_paid = trades_count * max(MIN_COMM_ORDER, total_cost_per_share * shares)
        net_pnl = gross_pnl - commission_paid

        strat.loc[cur, "AUM"]    = previous_aum + net_pnl
        strat.loc[cur, "ret"]    = net_pnl / previous_aum
        strat.loc[cur, "trades"] = trades_count

        # buy & hold return
        strat.loc[cur, "ret_spy"] = cur_data["close"].iloc[-1] / prev_close - 1

    return strat


# ── performance stats ───────────────────────────────────────────────────────
def calc_stats(strat, label=""):
    """Compute and print strategy performance stats."""
    returns     = strat["ret"].dropna()
    spy_returns = strat["ret_spy"].dropna()

    if len(returns) < 20:
        print(f"\n  [{label}] Not enough data ({len(returns)} days)")
        return {}

    total_ret   = (np.prod(1 + returns) - 1) * 100
    n_years     = len(returns) / 252
    ann_ret     = ((1 + total_ret / 100) ** (1 / n_years) - 1) * 100
    ann_vol     = returns.std() * np.sqrt(252) * 100
    sharpe      = returns.mean() / returns.std() * np.sqrt(252) if returns.std() > 0 else 0
    hit_ratio   = (returns > 0).sum() / (returns.abs() > 0).sum() * 100 if (returns.abs() > 0).sum() > 0 else 0

    cum = strat["AUM"] / strat["AUM"].dropna().iloc[0]
    roll_max = cum.expanding().max()
    dd = (cum - roll_max) / roll_max
    max_dd = dd.min() * -100

    # SPY buy & hold stats
    spy_total = (np.prod(1 + spy_returns) - 1) * 100
    spy_ann   = ((1 + spy_total / 100) ** (1 / n_years) - 1) * 100
    spy_vol   = spy_returns.std() * np.sqrt(252) * 100
    spy_sharpe = spy_returns.mean() / spy_returns.std() * np.sqrt(252) if spy_returns.std() > 0 else 0

    # best / worst trade
    best_day  = returns.max() * 100
    worst_day = returns.min() * 100

    stats = {
        "Period":               label,
        "Days":                 len(returns),
        "Total Return (%)":     round(total_ret, 1),
        "Annualized Return (%)": round(ann_ret, 1),
        "Annualized Vol (%)":   round(ann_vol, 1),
        "Sharpe Ratio":         round(sharpe, 2),
        "Hit Ratio (%)":        round(hit_ratio, 1),
        "Max Drawdown (%)":     round(max_dd, 1),
        "Best Day (%)":         round(best_day, 2),
        "Worst Day (%)":        round(worst_day, 2),
        "SPY B&H Total (%)":    round(spy_total, 1),
        "SPY B&H Ann (%)":      round(spy_ann, 1),
        "SPY Sharpe":           round(spy_sharpe, 2),
    }

    print(f"\n{'='*55}")
    print(f"  {label}")
    print(f"{'='*55}")
    print(f"  {'Metric':<30} {'Strategy':>10} {'SPY B&H':>10}")
    print(f"  {'-'*30} {'-'*10} {'-'*10}")
    print(f"  {'Total Return (%)':<30} {stats['Total Return (%)']:>10} {stats['SPY B&H Total (%)']:>10}")
    print(f"  {'Annualized Return (%)':<30} {stats['Annualized Return (%)']:>10} {stats['SPY B&H Ann (%)']:>10}")
    print(f"  {'Annualized Vol (%)':<30} {stats['Annualized Vol (%)']:>10} {round(spy_vol,1):>10}")
    print(f"  {'Sharpe Ratio':<30} {stats['Sharpe Ratio']:>10} {stats['SPY Sharpe']:>10}")
    print(f"  {'Hit Ratio (%)':<30} {stats['Hit Ratio (%)']:>10} {'':>10}")
    print(f"  {'Max Drawdown (%)':<30} {stats['Max Drawdown (%)']:>10} {'':>10}")
    print(f"  {'Best Day (%)':<30} {stats['Best Day (%)']:>10} {'':>10}")
    print(f"  {'Worst Day (%)':<30} {stats['Worst Day (%)']:>10} {'':>10}")
    print(f"  {'Trading Days':<30} {stats['Days']:>10} {'':>10}")
    print(f"{'='*55}")

    return stats


# ── main ────────────────────────────────────────────────────────────────────
def main():
    print("Loading SPY 1-min data from IQFeed...")
    df = load_iqfeed_1min()

    # filter to market hours 09:30 - 15:59
    df["time"] = df["timestamp"].dt.time
    from datetime import time as dtime
    df = df[(df["time"] >= dtime(9, 30)) & (df["time"] <= dtime(15, 59))].copy()
    df.drop(columns=["time"], inplace=True)
    df.reset_index(drop=True, inplace=True)
    print(f"After market-hours filter: {len(df):,} bars")

    print("Computing indicators (VWAP, sigma, volatility)...")
    df, all_days, spy_ret = add_indicators(df)

    print(f"Running backtest on {len(all_days)} trading days...")
    strat = run_backtest(df, all_days)

    # ── split in-sample / out-of-sample ─────────────────────────────────────
    oos_date = pd.Timestamp(OOS_START).date()

    is_mask  = strat.index < oos_date
    oos_mask = strat.index >= oos_date

    strat_is  = strat[is_mask].copy()
    strat_oos = strat[oos_mask].copy()

    # reset OOS AUM to start from first valid value
    first_oos_aum = strat_oos["AUM"].dropna().iloc[0] if len(strat_oos["AUM"].dropna()) > 0 else AUM_0
    strat_oos["AUM_rebased"] = strat_oos["AUM"] / first_oos_aum * AUM_0

    # ── print results ───────────────────────────────────────────────────────
    print("\n" + "▓" * 55)
    print("  ZARATTINI INTRADAY MOMENTUM — SPY")
    print("  Curr.Band + VWAP trailing stop, vol-target sizing")
    print("▓" * 55)

    all_stats = calc_stats(strat, "FULL PERIOD")
    is_stats  = calc_stats(strat_is,  f"IN-SAMPLE (2015 – {oos_date})")
    oos_stats = calc_stats(strat_oos, f"OUT-OF-SAMPLE ({oos_date} – {all_days[-1]})")

    # ── yearly breakdown ────────────────────────────────────────────────────
    print(f"\n{'='*65}")
    print("  YEARLY BREAKDOWN")
    print(f"{'='*65}")
    print(f"  {'Year':<6} {'Strat %':>9} {'SPY %':>9} {'Sharpe':>8} {'Hit%':>7} {'Trades':>8} {'Sample':>8}")
    print(f"  {'-'*6} {'-'*9} {'-'*9} {'-'*8} {'-'*7} {'-'*8} {'-'*8}")

    strat["year"] = [d.year for d in strat.index]
    for year, grp in strat.groupby("year"):
        rets = grp["ret"].dropna()
        spy_rets = grp["ret_spy"].dropna()
        if len(rets) < 10:
            continue
        yr_ret = (np.prod(1 + rets) - 1) * 100
        spy_yr = (np.prod(1 + spy_rets) - 1) * 100
        yr_sharpe = rets.mean() / rets.std() * np.sqrt(252) if rets.std() > 0 else 0
        yr_hit = (rets > 0).sum() / (rets.abs() > 0).sum() * 100 if (rets.abs() > 0).sum() > 0 else 0
        yr_trades = grp["trades"].sum()
        sample = "IS" if year < oos_date.year else ("OOS" if year > oos_date.year else "SPLIT")
        print(f"  {year:<6} {yr_ret:>8.1f}% {spy_yr:>8.1f}% {yr_sharpe:>8.2f} {yr_hit:>6.1f}% {int(yr_trades):>8} {sample:>8}")

    print(f"{'='*65}")

    # ── equity curve chart ──────────────────────────────────────────────────
    fig, ax = plt.subplots(figsize=(14, 7))

    dates = pd.to_datetime(strat.index)
    ax.plot(dates, strat["AUM"], label="Intraday Momentum", linewidth=2.5, color="#2C3E50")

    # SPY buy & hold
    spy_bh = AUM_0 * (1 + strat["ret_spy"]).cumprod(skipna=True)
    ax.plot(dates, spy_bh, label="SPY Buy & Hold", linewidth=2, color="#E74C3C")

    # OOS boundary
    ax.axvline(x=pd.Timestamp(OOS_START), color="green", linestyle="--", alpha=0.7, label=f"OOS start ({OOS_START})")

    ax.set_title("Zarattini Intraday Momentum Strategy — SPY", fontsize=14, fontweight="bold")
    ax.set_ylabel("Portfolio Value ($)")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax.legend(loc="upper left", frameon=True)
    ax.grid(True, linestyle="--", alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()

    chart_path = os.path.join(RESULTS_DIR, "zarattini_momentum_spy.png")
    os.makedirs(RESULTS_DIR, exist_ok=True)
    plt.savefig(chart_path, dpi=150)
    plt.close()
    print(f"\nChart saved to {chart_path}")

    # ── save results text ───────────────────────────────────────────────────
    results_path = os.path.join(RESULTS_DIR, "zarattini_momentum_results.txt")
    with open(results_path, "w") as f:
        f.write("ZARATTINI INTRADAY MOMENTUM — SPY\n")
        f.write("Curr.Band + VWAP trailing stop, vol-target sizing\n")
        f.write(f"Data: {all_days[0]} to {all_days[-1]}\n")
        f.write(f"OOS start: {OOS_START}\n\n")
        for label, s in [("FULL", all_stats), ("IN-SAMPLE", is_stats), ("OOS", oos_stats)]:
            f.write(f"--- {label} ---\n")
            for k, v in s.items():
                f.write(f"  {k}: {v}\n")
            f.write("\n")
    print(f"Results saved to {results_path}")


if __name__ == "__main__":
    main()
