# Post brief: Hardin census

## Thesis

When a small AI model only translates and an exact program does the deciding, thousands of unproved formulas in the OEIS can be settled; nearly all of them are true, and each wrong one already disagrees with a number printed in its own entry.

## Stance

I had expected to find formulas that fit every listed term and then break at some large n, and there are none among the ones I could decide. Hardin's word "Empirical" now reads to me as modesty. I trust the total more than any single proof, because each proof is about a program that a small model wrote from a title, and for some sequences only the listed terms check that reading. In my earlier swarm projects a test suite was the judge, and a worker could pass it with code that was wrong elsewhere; I prefer a judge that covers every n. The one time the swarm and a formula disagreed far beyond the data, the formula was right and the worker was wrong, and I would bet that way again.

## Reader

People who like mathematics or who build with language models. They may have looked up a sequence in the OEIS, and they do not know what a finite automaton is or who R. H. Hardin is.

## Findings

1. 18,436 formulas in R. H. Hardin's OEIS entries could be decided, and about 18,400 of them are true for every n; 35 are wrong as printed. Measured on all 13,985 entries. Evidence: README.md, Answer.
2. Every one of the 35 wrong formulas gives a wrong value for a term that its own entry lists, so a simple script that compares formulas with listed terms would find them all. Measured on all 35. Evidence: results/errata.json.
3. The workers' reading of the titles agrees with facts they never saw: Hardin often printed the first n at which a recurrence starts to work, and the programs give the same n in all except 2 of about 7,600 cases, one of which is an error in the entry. Evidence: results/checks.json.
4. A program can match every listed term and still be wrong: ten true formulas seemed to fail at n = 63 or 64, because one worker had limited a value to 60. Evidence: README.md, finding 5.
5. One short call to Claude Haiku 5.5 was enough for about 1,500 of the 2,007 families of titles; the whole swarm took about 5,300 calls, worth $23 at list price, and $4 of cloud computing for the checks. Evidence: results/swarm.json.

## Design

R. H. Hardin has added about 14,000 sequences to the OEIS. Most count small arrays of numbers that obey a rule, such as how many grids of 0s, 1s and 2s with 5 columns and n rows have no cell equal to a certain sum of its neighbors. Hardin computed the first terms and fitted a formula, and marked it "Empirical" because nobody had proved it. Each Haiku worker saw a title and the first nine terms, and never a formula. It wrote a small program that reads an array cell by cell, keeps one of a fixed number of states in memory, and says at the end whether the array obeys the rule. A program was used only if it gave every term in the entry. One checking program, the same for all sequences, then compared the formula with the worker's program.

Why a finite check covers every n: if the worker's program has N states and the two sides of a recurrence agree for N values of n in a row, a theorem of linear algebra (Cayley-Hamilton) says that they agree for ever. This is a standard tool, called the transfer-matrix method. The calculation uses exact whole numbers and no rounding.

Example for the opening or the explanation: A202117, "Number of -1..1 arrays of n elements with first, second and third differences also in -1..1", has the formula "Empirical: a(n) = 2*a(n-1) - a(n-2) + a(n-3) - a(n-4) for n>8". It is now proved.

## Limits

The proof is about the worker's program. If the worker misread the title, the proof is about the wrong thing. Of the 12,448 sequences with every formula proved, 11,710 passed at least one check against something the worker never saw: a fact printed in the entry, a longer list of terms, or a second program by another worker. The other 738 rest on the listed terms alone. About 1,000 sequences have no program that works or is fast enough, so about 1,450 formulas are undecided. For about 2,150 of the sequences other people had published or noted proofs earlier; I found no earlier proof for about 10,700, and may have missed some.

## Surprises

No formula that gives all the listed terms is false, among those that could be decided. Errors are more common in formulas that other people added later (27 of about 5,500) than in Hardin's own (8 of about 13,000), and most of them are recurrences said to start too early.

## Ruled out

none

## Use it

Give the small model the part that needs reading, give the decision to a program that can be exactly right, and compare the model's work with facts that you did not show it. When its program disagrees with well-tested data only far outside the data, suspect the program first.

## Terms

OEIS: the On-Line Encyclopedia of Integer Sequences, a public reference with about 400,000 number sequences, each with an A-number.
term: one number in a sequence; a(n) is the term at position n.
recurrence: a formula that computes each term from the terms before it.
Claude Haiku 5.5: a small, cheap language model by Anthropic.
worker: one short, separate call to Claude Haiku.
swarm: thousands of such calls, run many at a time.
family: titles that differ only in their numbers, so that one program serves them all.

## Links

https://experiment27.austegard.com/hardin-census/ : a page to look up any sequence, its result and the program behind it.
https://github.com/oaustegard/experiment27/tree/main/2027-01/hardin-census : the write-up, code and results.
https://github.com/oaustegard/experiment27/blob/main/2027-01/hardin-census/results/errata.json : the 35 wrong formulas.
https://oeis.org/A202117 : the example sequence.
https://isitsolved.com/journal : an earlier project that proved formulas for about 1,600 of these sequences with the same method.
https://experiment27.austegard.com/hardin-census/og.jpg : a picture of the census with one colored square for each sequence.

## Credits

R. H. Hardin: computed the sequences and fitted the formulas that the post is about.
The journal at isitsolved.com: proved formulas for about 1,600 of the sequences earlier and had already reported two of the 35 errors.
Rafał Wiktorowicz: a paper that proves the formulas of 364 of these entries.

## Answers

Q: Did the job take a day? A: Leave the time out. The $27 is right: $23 at list price for the Haiku calls, which ran on a subscription, plus $4 that was paid for cloud computing.

Q: Why do most early-start errors not appear among the 7,600 comparisons? A: The comparison uses the starting points that Hardin printed. Most early-start errors are in recurrences that other people added. Hardin's own six have no printed start at all: the entry gives the formula without a range, and it is true only from a later n.

Q: What do 2,150 and 10,700 count? A: 10,700 counts sequences for which every formula was decided and no earlier proof was found. 2,150 counts all sequences in the census with an earlier proof, and about 400 of those were not decided here.

Q: What are the remaining 500 entries? A: 515 entries have no formula that the program could read, and 34 have a wrong formula.

Q: Is the number of true formulas 18,401? A: Yes.

Q: Were the formulas by other people also marked as unproved? A: Nearly all stand under "Conjectures from ..." or "Empirical".

Q: What do the colors in the figure mean? A: Use the figure /images/blog/SLUG/census.png. It has one small square for each of the 13,985 sequences, in order of their number in the OEIS. Dark blue: every formula proved (12,448). Red dots: a wrong formula (34). Gray: not settled, or no formula that the program could read (1,503). The legend is in the image.

Q: How many states does the A202117 program have? A: 10, after states that behave alike are merged. So agreement for 10 values of n in a row, starting at n = 9, proves that formula for every n > 8.

Q: An example of a wrong formula? A: A189808, "Number of right triangles on a (n+1) X 4 grid", has the line "a(n) = 3*a(n-1) - 3*a(n-2) + a(n-3) for n>8", added by someone other than Hardin. At n = 10 it gives 1,836, and the entry lists 1,840. It is true from n = 12 on. https://oeis.org/A189808

Q: How was the limit of 60 found, and could another exist? A: It was one program in one family, used for all ten sequences. The disagreement far beyond the listed terms pointed to it. I then listed every fixed number in all the programs, read the list, and found no other limit that changes a count. Another kind of misreading could still be there.

Q: Have the errors been reported to the OEIS? A: No. Nothing has been submitted.

Q: The Wiktorowicz paper? A: "Proofs of the conjectured recurrences and generating functions for the adjacent-digits family", 2026, https://oeis.org/A126371/a126371_1.pdf

Q: What does a family's worker see? A: A few titles from the family, with the first nine terms of each.

Q: Did the calls cost $23? A: That is what they would have cost at list price. They ran on a subscription.

Corrections to the first draft:
- "all 13,985 entries by one contributor": these are the entries by Hardin that contain the word "empirical" or "conjecture", not all of his entries.
- "One checking program applied it to every sequence": it applied the method to about 12,400 sequences. For about 600 others, n limits the size of the numbers in the array and the length is fixed. The checking program counted those exactly with a library called barvinok.
- Use the example A189808 in the section on errors.
