"""Write the deterministic daily Solana research and alerting formula."""

import os
from pathlib import Path


FORMULA = "1) 06:10 UTC cron: Birdeye SOL+top20 by liquidity, 14d 5m OHLCV -> SQLite; refresh 5m. 2) Require age<10m, Dexscreener liquidity>$150k, price gap<2%. 3) Python: |1h return|>=6%=A; 1h volume>=3x prior14d hourly median=B. A+B -> Telegram P1 now; one/none ->18:10 UTC email P2/all-clear. SQLite dedup mint+direction+signal 6h; escalation bypass. 4) GPT-4o-mini summarizes linked metrics only; timeout/$2 daily cap ->template. 5) 429/5xx honor Retry-After, retry 3x 2/8/32s; gate failure ->freeze signals+PagerDuty once/incident; resume only fresh."
output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_directory.mkdir(parents=True, exist_ok=True)
output_path = output_directory / "entry.txt"
output_path.write_text(FORMULA + "\n", encoding="utf-8")
written = output_path.read_text(encoding="utf-8")
assert written == FORMULA + "\n"
assert 1 <= len(FORMULA) <= 600
