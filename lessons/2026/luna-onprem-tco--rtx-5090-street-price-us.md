+++
id = "luna-onprem-tco--rtx-5090-street-price-us"
kind = "anchor"
title = "RTX 5090 street price, US"
source = "2026:luna-onprem-tco"
origin = "oaustegard/experiments@4625759a147e:ANCHORS.md:55"
section = "Published constants"
tags = []
supersedes = []
value = "median **$4,699.99** (Aug 2026); in-stock range $3,900–5,000; MSRP $1,999 unobtainable, AIB floor $2,900"
citation = "videocardprices.com / bestvaluegpu, via secondary summary"
covered_range = "one month, US retail, new cards"
gap = "**A spot price in a shortage, not a trend.** It is also the input with the largest leverage on `hourly.py`'s conclusion — the street-vs-MSRP gap roughly **doubles** the break-even duty cycle — so a stale value moves the answer more than any physical constant here does. No used-market or depreciation coverage."
+++
- **anchor**: RTX 5090 street price, US
- **value**: median **$4,699.99** (Aug 2026); in-stock range $3,900–5,000; MSRP $1,999 unobtainable, AIB floor $2,900
- **source**: videocardprices.com / bestvaluegpu, via secondary summary
- **covered range**: one month, US retail, new cards
- **gap**: **A spot price in a shortage, not a trend.** It is also the input with the largest leverage on `hourly.py`'s conclusion — the street-vs-MSRP gap roughly **doubles** the break-even duty cycle — so a stale value moves the answer more than any physical constant here does. No used-market or depreciation coverage.
- **used in**: `luna-onprem-tco/params.json:hardware`, `recheck.py` phase 5
