+++
id = "ttt-embed-quantized--two-independent-implementations-this-encode-produced-bit"
kind = "gotcha"
title = "Two independent implementations of this encode produced bit-identical vectors wherever the input strings were identical"
source = "2026:ttt-embed-quantized"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2826"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Two independent implementations of this encode produced bit-identical
  vectors wherever the input strings were identical** — 4,128 of 5,183 documents
  and 300 of 300 queries matched to the last bit across two containers, two
  authors and two loaders, with **zero** cases of same-string-different-vector.
  Worth knowing before budgeting for nondeterminism: jina-v5-nano q4 on ONNX
  Runtime CPU is reproducible, so any diff between two runs of it is a diff in
  the *inputs*, and can be chased as one. Do not attribute an embedding
  mismatch to float nondeterminism without checking the strings first.
  (`ttt-embed-quantized/RESULTS.md`)
