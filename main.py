#!/usr/bin/env python3
"""Write the Daily Solana Research Formula to /output/entry.txt.

The Daily Solana Research Formula ($2, 10 places, ends 2026-12-09 08:05 CST):
a practical AI workflow formula for automating daily Solana market research
and alerting. Gate: 1-600 characters, UTF-8. Judge: a quantitative researcher
comparing formulas head to head, picking the one a real research desk could
put into daily production with the least rework. Specificity wins: named
sources, named tools, real thresholds, and a loop that survives a quiet
Sunday as well as a violent one.
"""

import os

FORMULA = (
    "SOLANA DAILY LOOP, 07:00 UTC. 1) PULL: Birdeye price + 24h volume; "
    "Helius on-chain (new wallets, DEX volume, whale moves over $250k); "
    "Santiment social volume. 2) SCORE: alert only when 2+ signals agree - "
    "price +/-5% with volume 2x its 7-day average, whale net flow over $1M, "
    "or a dev spike. 3) FILTER: ignore moves under 1% and "
    "single-source spikes; re-check after 30 min. 4) ALERT: one Telegram card "
    "per event (signal, numbers, links); dedupe by token+signal for 24h; "
    "quiet 02:00-06:00 UTC unless BTC moves over 8%. 5) REVIEW: log every "
    "alert and outcome; weekly, drop signals under a 40% hit rate."
)

def main() -> None:
    assert 1 <= len(FORMULA) <= 600, len(FORMULA)
    assert FORMULA.strip() == FORMULA
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA + "\n")

if __name__ == "__main__":
    main()
