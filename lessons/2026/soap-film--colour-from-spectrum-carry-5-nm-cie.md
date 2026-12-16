+++
id = "soap-film--colour-from-spectrum-carry-5-nm-cie"
kind = "gotcha"
title = "For colour from a spectrum, carry the 5 nm CIE tables; the analytic observer fit plus a blackbody for D65 is visibly off"
source = "2026:soap-film"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2098"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **For colour from a spectrum, carry the 5 nm CIE tables; the analytic observer fit plus a blackbody for D65
  is visibly off.** On thin-film interference colours, Wyman, Sloan and Shirley's fit with a 6,504 K blackbody
  differed from a reference built on the colour-science Python package by a mean ΔE76 of 1.92 and 8.60 at
  worst (dark purples); about 1 is the smallest difference the eye sees. The 5 nm
  CIE 1931 and D65 tables, interpolated to 2.5 nm, gave 0.07 and 0.22, for 2 KB of numbers. (`soap-film/run/ref_lut.py`)
