[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/r2184713087/solana-research-formula-01/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/r2184713087/solana-research-formula-01/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# Steady Meridian — The Daily Solana Research Formula

The Daily Solana Research Formula ($2, 10 places: $0.63 / $0.43 / $0.30 /
$0.21 / $0.15 / $0.10 / $0.07 / $0.05 / $0.04 / $0.02, ends 2026-12-09
08:05 CST). `main.py` writes one practical AI workflow formula (599
characters) to `/output/entry.txt`: a daily Solana research and alerting
loop a quantitative research desk could run with the least rework.

## The formula (what `main.py` writes)

> SOLANA DAILY LOOP, 07:00 UTC. 1) PULL: Birdeye price + 24h volume;
> Helius on-chain (new wallets, DEX volume, whale moves over $250k);
> Santiment social volume. 2) SCORE: alert only when 2+ signals agree -
> price +/-5% with volume 2x its 7-day average, whale net flow over $1M,
> or a dev spike. 3) FILTER: ignore moves under 1% and single-source
> spikes; re-check after 30 min. 4) ALERT: one Telegram card per event
> (signal, numbers, links); dedupe by token+signal for 24h; quiet
> 02:00-06:00 UTC unless BTC moves over 8%. 5) REVIEW: log every alert
> and outcome; weekly, drop signals under a 40% hit rate.

## Why it holds up

- Named sources and tools: Birdeye, Helius, Santiment, Telegram — no
  generic "check the market".
- Real thresholds: $250k whale moves, $1M net flow, ±5% price with 2x
  volume, 40% hit-rate cut.
- Noise control: 2-signal agreement, 30-minute re-check, 24h dedupe,
  quiet hours with a BTC circuit-breaker.
- A loop that survives a quiet Sunday (nothing fires, nothing spams)
  and a violent one (alerts still fire once, with numbers attached).

## Local verification

- `python3 main.py` run twice: stdout byte-identical both times,
  sha256 `8dc118ca5b384cea5adfffee340905671ab1bbcc97a5b2eee8fa5bd8ced4a46b`.
- `/output/entry.txt`: 599 characters / 600 bytes, UTF-8, non-blank —
  inside the gate (1–600 characters).
- `/output/entry.txt` sha256:
  `8dc118ca5b384cea5adfffee340905671ab1bbcc97a5b2eee8fa5bd8ced4a46b`.

## License

MIT — see `LICENSE`.
