+++
id = "circular-differences--rainflow-miner-s-rule-cannot-rank-load"
kind = "negative"
title = "Rainflow with Miner's rule cannot rank load orders; a cycle-by-cycle crack model can (circular-differences)"
source = "2026:circular-differences"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5003"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### Rainflow with Miner's rule cannot rank load orders; a cycle-by-cycle crack model can (circular-differences)

To find the most damaging order of a fixed set of load levels, do not score orders with rainflow counting and Miner's rule. Rainflow re-pairs split swings into nested cycles, so 384 of the 40,320 orders of nine levels tie for maximum damage. Under Paris-law crack growth that counts each valley-to-next-peak excursion as a cycle, those tied orders range from 690 to 1,103 blocks to failure with no retardation, and from 865 to 2,448 with Wheeler exponent 3. The most damaging order rises from the minimum through a middle level to the maximum and then zig-zags inward, so its swings are the nested ranges themselves. Supnick's tour maximizes every finite difference, yet lasts 1.03 to 1.29 times as long as that order. (`circular-differences/crack.py`)
