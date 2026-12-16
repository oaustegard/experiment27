+++
id = "tc-interference-weights--two-metrics-that-share-algebraic-term-will"
kind = "method"
title = "Two metrics that share an algebraic term will correlate — derive before you report"
source = "2026:tc-interference-weights"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5171"
section = "Not done"
tags = []
supersedes = []
+++
### Two metrics that share an algebraic term will correlate — derive before you report

Principle 1 above says two implementations agree falsely when they share a
*modelling assumption*. The metric-level version is sharper and easier to miss:
two scores agree trivially when they share a **term in their definitions**, and
the agreement then says nothing about the system under study.

`tc-interference-weights/RESULTS.md` (a review of external work, not our own
measurement) — Anthropic's interference-weights note scores each virtual weight
by *Fisher effectiveness* (a second-order KL estimate) and by *helpfulness*
(mean loss change under ablation), then reports that the two track each other on
the effective tail as a finding about the trained model: "a model trained to
minimize loss has every reason to get its most consequential weights pointing in
a good direction." Expanding their own helpfulness formula to second order in
`u = sw` gives `helpfulness(w) = -w*dL/dw + fisher(w) + O(u^3)` — the Optimal
Brain Damage saliency they cite in related work. `fisher` is a positive-definite
quadratic form, always >= 0 and growing as `w^2` while the gradient term grows as
`w`, so weights above a crossover in `|sw|` are *forced* to measure as helpful.
Measured on their published figure data: log-log slope 0.89-1.06, r 0.956-0.990,
median ratio 0.58-1.22 in all six weight families over six or more orders of
magnitude. The correlation is largely an identity.

The check is fifteen minutes with a pencil, and it runs **before** the compute:
write both metrics as expressions in the same primitives and see whether one
reduces to the other plus a residual. If it does, the residual is the finding —
here, the first-order term is exactly what separates helpful from harmful, which
also inverts their claim that "a sharper metric has little room to improve."

We are exposed to this wherever a cheap score is validated against an expensive
one: ERA/TWERA against Fisher, `xr` dense score against RRF rank, `utility_ok`
against `funceq`, routing against gold-in-sources. A high correlation between a
proxy and its ground truth is the *expected* reading when the proxy was derived
from the same expansion — not evidence the proxy works.

**Use when:** reporting that metric A predicts metric B, or that a cheap proxy
tracks an expensive ground truth.
