+++
id = "sparseup-static-query--known-item-test-written-multi-word-queries"
kind = "negative"
title = "A known-item test with written, multi-word queries hides a ranking that fails on one-word queries"
source = "2026:sparseup-static-query"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4400"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
- **A known-item test with written, multi-word queries hides a ranking that fails on one-word queries.** The
  tokens ranking on Post Search (the query through SparseUp's tokenizer, scored against each post's SparseUp
  terms) found the wanted post in the top 10 for 0.960 of 1,000 written keyword queries. For the one-word
  query "musk" none of its top 10 posts contained the word: the tokenizer splits lowercase "musk" into "mus"
  and "k", and the posts carry the term for "Musk". For a random string it returned 745 posts on average. The other words of a
  written query hide both failures. Before a ranking ships, also run one-word queries for words the
  corpus uses (share of the top 10 that contain the word: 0.265 for the 142 words split this way, 0.653
  once such a word is looked up whole in the list of terms the posts carry) and strings no document contains
  (share that return anything: 100%, and 0.5% once the pieces of an unknown word can no longer bring a post
  into the results on their own).
  `sparseup-static-query/RESULTS.md`, follow-up 3.
