+++
id = "luna-onprem-tco--eia-state-average-retail-price-maryland-commercial"
kind = "anchor"
title = "EIA state average retail price, Maryland commercial"
source = "2026:luna-onprem-tco"
origin = "oaustegard/experiments@4625759a147e:ANCHORS.md:51"
section = "Published constants"
tags = []
supersedes = []
value = "16.4 ¢/kWh (Aug 2026); 15.86 ¢ (Dec 2025 report); industrial 13.59 ¢"
citation = "EIA state electricity data, **via search-result summary — the primary table was egress-blocked**"
covered_range = "Maryland statewide, commercial *class average*, monthly"
gap = "**Not a tariff and not Montgomery County.** A class average blends every rate schedule and load factor in the state; it cannot tell you what Pepco's GS/GT schedule charges a 14 kW demand-metered 100%-load-factor customer, which is the only rate that matters here. EIA also published a **wrong** MD residential figure in Mar 2026 (35 ¢, corrected to 22.2 ¢), so the series itself has a demonstrated defect rate. Anchors the *order of magnitude only* — which is enough, because `luna-onprem-tco`'s negative control shows **free electricity does not change the conclusion**."
+++
- **anchor**: EIA state average retail price, Maryland **commercial**
- **value**: 16.4 ¢/kWh (Aug 2026); 15.86 ¢ (Dec 2025 report); industrial 13.59 ¢
- **source**: EIA state electricity data, **via search-result summary — the primary table was egress-blocked**
- **covered range**: Maryland statewide, commercial *class average*, monthly
- **gap**: **Not a tariff and not Montgomery County.** A class average blends every rate schedule and load factor in the state; it cannot tell you what Pepco's GS/GT schedule charges a 14 kW demand-metered 100%-load-factor customer, which is the only rate that matters here. EIA also published a **wrong** MD residential figure in Mar 2026 (35 ¢, corrected to 22.2 ¢), so the series itself has a demonstrated defect rate. Anchors the *order of magnitude only* — which is enough, because `luna-onprem-tco`'s negative control shows **free electricity does not change the conclusion**.
- **used in**: `luna-onprem-tco/params.json:electricity`, `recheck.py` phase 5
