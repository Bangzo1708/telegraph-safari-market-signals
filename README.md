# Safari Market Signals — Telegraph Miner

A declarative [Telegraph](https://anjoman.ai) Miner (Season II Part 2,
Mission 13 — Asset Management) serving deterministic market
signals from named public sources. No API keys, no paid APIs.

## Intents served

| Intent | Source | Answer |
|---|---|---|
| `STOCK_PRICE_ASX_EQUITY` | TradingView scanner symbol feed (`ASX:{ticker}`) | `price_aud` — current ASX share price in AUD. The live catalogue showed **0 miners** serving this intent on 23 Dec 2026. |
| `STOCK_PRICE_US_EQUITY` | TradingView scanner symbol feed (`NASDAQ:{ticker}` / `NYSE:{ticker}`) | `price_usd` — current US share price in USD |
| `FX_NOW_EUR` / `FX_NOW_CAD` / `FX_NOW_SEK` | Frankfurter (ECB reference rates) | `rate` — quote currency per 1 USD, with rate date |
| `CURRENCY_EXCHANGE_CONVERT` | Frankfurter | `converted_amount` at the reference rate |
| `CVE_LOOKUP_CVSS` | NIST National Vulnerability Database | `cvss_score` — CVSS v3.1 base score |

`miner.yaml` follows the Telegraph Miner Standard V2: canonical intents only
(never prefixes), per-endpoint `description`/`intents`/`params`, and an
`intent_mapping` so the node reads each scored field by path
(e.g. `chart.result.0.meta.regularMarketPrice`, `rates.{quote}`,
`vulnerabilities.0.cve.metrics.cvssMetricV31.0.cvssData.baseScore`).

## Test evidence

`python3 test_endpoints.py` calls every upstream exactly as the YAML declares
it and extracts the scored field by the mapped path. Run on 23 Dec 2026
(≈11:30 WIB), all checks passed:

```
PASS STOCK_PRICE_ASX_EQUITY BHP: 58.27
PASS STOCK_PRICE_ASX_EQUITY CBA: 161.05
PASS STOCK_PRICE_US_EQUITY AAPL: 341.54
PASS FX_NOW_EUR: 0.93545
PASS FX_NOW_CAD: 1.4355
PASS FX_NOW_SEK: 10.529
PASS CURRENCY_EXCHANGE_CONVERT 100 USD->EUR: 93.55
PASS CVE_LOOKUP_CVSS CVE-2021-44228: 10.0
```

Failure cases: an unknown ASX ticker returns a TradingView `symbol_not_exists` error with no
result (no price is invented); Frankfurter rejects unknown currency codes
with HTTP 422; NVD returns `totalResults: 0` for an unknown CVE. Rate limits:
YAML declares `rate_limit_per_sec: 2` and `cache_ttl_sec: 60` to stay inside
the public sources' fair-use limits.

## Registration (Sepolia testnet)

- Diamond: `0x72a70e949362670Bf8bceAd24eFC5b8f950aa08b`
- YAML hosted at the raw GitHub URL of `miner.yaml` in this repo;
  `yamlHash` is the SHA-256 of its raw bytes.
- Bond: test USDC only (`quoteMinerBond(7)`), mintable for free; gas is
  Sepolia test ETH. No real funds are used anywhere.
- `register.sh` performs mint test USDC → approve → dry-run `cast call` →
  `registerMiner`, given a funded testnet key in `MINER_PRIVATE_KEY`.

## Limitations

TradingView scanner and Frankfurter are public reference feeds, not exchange-direct
ticks: ASX/US prices are the last price the scanner reports, FX is
the ECB daily reference rate (date included in the answer). NVD without an API key is
rate-limited, hence the conservative miner rate limit.

Update 27 Dec 2026: `WEATHER_CHECK_TEMPERATURE` was dropped after node
validation matched only 1 of 2 graded answers within tolerance (the other
six intents approved 5/5, 1/1, 1/1, 1/1, 3/3, 2/2). The miner now serves
the seven market/security intents above.
