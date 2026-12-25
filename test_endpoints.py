#!/usr/bin/env python3
"""Live checks for every endpoint declared in miner.yaml. No API keys."""
import requests, sys
# No browser User-Agent on purpose: the node validator fetches without one,
# and Yahoo Finance answered it 429 (registration 7042 rejected 23 Dec 2026).
H={}
checks=[
 ("STOCK_PRICE_ASX_EQUITY BHP","https://scanner.tradingview.com/symbol?symbol=ASX:BHP&fields=close,currency,description,exchange",lambda d:d["close"]),
 ("STOCK_PRICE_ASX_EQUITY CBA","https://scanner.tradingview.com/symbol?symbol=ASX:CBA&fields=close,currency,description,exchange",lambda d:d["close"]),
 ("STOCK_PRICE_US_EQUITY AAPL","https://scanner.tradingview.com/symbol?symbol=NASDAQ:AAPL&fields=close,currency,description,exchange",lambda d:d["close"]),
 ("STOCK_PRICE_US_EQUITY JPM","https://scanner.tradingview.com/symbol?symbol=NYSE:JPM&fields=close,currency,description,exchange",lambda d:d["close"]),
 ("FX_NOW_EUR","https://api.frankfurter.dev/v1/latest?base=USD&symbols=EUR",lambda d:d["rates"]["EUR"]),
 ("FX_NOW_CAD","https://api.frankfurter.dev/v1/latest?base=USD&symbols=CAD",lambda d:d["rates"]["CAD"]),
 ("FX_NOW_SEK","https://api.frankfurter.dev/v1/latest?base=USD&symbols=SEK",lambda d:d["rates"]["SEK"]),
 ("CURRENCY_EXCHANGE_CONVERT 100 USD->EUR","https://api.frankfurter.dev/v1/latest?amount=100&base=USD&symbols=EUR",lambda d:d["rates"]["EUR"]),
 ("WEATHER_CHECK_TEMPERATURE London","https://api.open-meteo.com/v1/forecast?latitude=51.5074&longitude=-0.1278&current=temperature_2m",lambda d:d["current"]["temperature_2m"]),
 ("CVE_LOOKUP_CVSS CVE-2021-44228","https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2021-44228",lambda d:d["vulnerabilities"][0]["cve"]["metrics"]["cvssMetricV31"][0]["cvssData"]["baseScore"]),
]
fails=0
for name,url,extract in checks:
    try:
        r=requests.get(url,headers=H,timeout=25); r.raise_for_status()
        print(f"PASS {name}: {extract(r.json())}  ({url})")
    except Exception as e:
        fails+=1; print(f"FAIL {name}: {e}")
sys.exit(1 if fails else 0)
