# 🧠 Bakome Trinity EA – Multi-Asset Trading System

## XAUUSD · GBPUSD · BTCUSD | No Grid / No Martingale | Economic News Filter | Open Source MIT

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![MQL5](https://img.shields.io/badge/MQL5-Expert%20Advisor-005F99)](https://www.mql5.com)

---

## 🔥 Key Features

| Feature | Description |
|---------|-------------|
| **Multi-Asset** | Optimized for **XAUUSD (Gold), GBPUSD, BTCUSD** – auto‑detects symbol |
| **Economic News Filter** | Blocks new trades before/after high‑impact news (NFP, FOMC, CPI) – customisable calendar |
| **No Grid / No Martingale** | Single active position, no averaging, no risky recovery strategies |
| **Adaptive Risk** | ATR‑based stop loss, take profit, trailing stop, break‑even |
| **Session Filters** | London (07‑11) & New York (13‑17) – Asian optional |
| **Daily Limits** | Max daily loss (%) and profit target – protects your account |
| **MT4 / MT5 Ready** | Same code works on both platforms |
| **Transparent & Open** | Fully commented, MIT license – audit, modify, improve |

---

## 📊 Minimum Requirements

| Parameter | Value |
|-----------|-------|
| **Symbol** | XAUUSD, GBPUSD, BTCUSD (M5 timeframe recommended) |
| **Platform** | MetaTrader 4 or MetaTrader 5 |
| **Minimum Deposit** | $500 (1:500 leverage) |
| **Account Type** | ECN / RAW / Low spread |

---

## 🛠️ Installation

1. **Download** `BakomeTrinityEA.mq5` from this repository.
2. **Place** the file in `MQL5/Experts/` (MT5) or `MQL4/Experts/` (MT4).
3. **Compile** (F7) in MetaEditor.
4. **Attach** to an **M5 chart** of XAUUSD, GBPUSD or BTCUSD.
5. **Adjust** input parameters (RiskPercent, news filter, etc.) according to your risk tolerance.
6. **Test** on a demo account before live trading.

---

## ⚙️ Input Parameters (key ones)

| Parameter | Default | Description |
|-----------|---------|-------------|
| `RiskPercent` | 1.0 | % of balance per trade |
| `ATR_SL_Multiplier` | 2.0 | Stop Loss distance (x ATR) |
| `ATR_TP_Multiplier` | 3.0 | Take Profit distance (x ATR) |
| `UseEconomicNewsFilter` | true | Block trades around news |
| `NewsBlockMinutesBefore` | 30 | minutes before news to block |
| `NewsBlockMinutesAfter` | 20 | minutes after news to block |

---

## 💰 Support Open Source (Crypto Donations)

If Bakome Trinity EA helps you trade, consider supporting its development:

| Network | Address |
|---------|---------|
| **Bitcoin (BTC)** | `bc1qhtjp3qpqru4vuqd355dfcn46mqjrlpdfmngk6u0` |
| **Ethereum (ETH)** | `0x2fD73626714d9e37EA464109F8eCeA2CA5401062` |
| **Solana (SOL)** | `3CfhghA7hSNPBbd1RME5rRDm5UUeesTq9NKTcyzZdkz4` |
| **USDT (TRC20)** | `THkLdiKsmscJFwBPA4tpWeAn1xVw7DTKxq` |

👉 [Sponsor via Drips](https://app.drips.network/projects/BAKOME-Hub/BakomeTrinityEA)

---

## ⚠️ Risk Disclaimer

Trading foreign exchange, commodities, and cryptocurrencies carries a high level of risk. Past performance does not guarantee future results. **Always test on a demo account first** and never risk more than you can afford to lose.

---

## 👑 Author

**Bakome Fabrice Kitoko** – Goma,
[GitHub](https://github.com/BAKOME-Hub) | [Email](mailto:fabienbakome@gmail.com)

---

## 📜 License

**MIT** – free for personal and commercial use. No hidden fees, no paywalls, no fake promises.
