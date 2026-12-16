+++
id = "proteomics-llm-pipeline--llm-reading-biomarker-results-table-does-not"
kind = "negative"
title = "An LLM reading a biomarker results table does not fall for textbook confounders; test it for calibration on null data instead (proteomics-llm-pipeline)"
source = "2026:proteomics-llm-pipeline"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4414"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### An LLM reading a biomarker results table does not fall for textbook confounders; test it for calibration on null data instead (proteomics-llm-pipeline)

Compare an LLM interpreter with a fixed rule over the same deterministic output before crediting
the LLM. Here a rule calling every biology module at adjusted q < 0.05 disease matched or beat
Claude reading the evidence packet on every detection measure, so the differences between
Claude arms were differences in what the pipeline handed it. On real Olink data with held-out samples as
truth, a rule taking the top K proteins by adjusted p beat Claude's K disease calls on precision
in 15 of 16 cells (1 tie), so score an LLM's protein choices against a same-count rule, not only
against chance. When an LLM explains results, test its discounting separately from its
description: here Gemini graded Claude's rationales accurate, while two thirds of the proteins it set aside
as confounding or artifact still differed in held-out samples under the same adjustment.

Asked to say what is meaningful in a simulated 124-protein case/control table with kidney-function
and platelet-handling confounding, Sonnet 5.5 and Haiku 5.5 never called a mostly kidney or
platelet finding disease biology (0 of 48 confounded runs across four input formats). Both models
inferred lower eGFR from co-rising filtered proteins even with no cohort data. So a "does it
misattribute confounders" test needs confounders the model cannot name. The failure that did show
up was calibration: Haiku given the bare table claimed a disease signal on 3 of 3 null datasets,
and given a careful instruction found none in 3 of 3 real ones. A deterministic evidence packet
(adjusted statistics, module scores, annotated PCA) fixed both. Any LLM interpretation layer
should be scored on a null and a shuffled-label dataset next to the real one, with a probability
of signal, not only on what it finds. The packet also carries the priors of its module file, the
curated list of which proteins belong to which process. When the simulated disease itself injured
the kidney, a module file that listed KIM-1 as a kidney-filtration nuisance led both models to
explain the injury away: 1 of 18 runs that saw the packet or the cohort's eGFR detected it
(3 arms x 3 seeds x 2 models), against 6 of 6 from the bare table. A module file listing KIM-1 and
NGAL as tubular injury, with each protein's effect also adjusted for eGFR alone, gave 5 of 6 per
model, but its note stated the simulator's rule, so that shows deference, not curation. An
ablation showed the module label did the work and an eGFR-only statistic alone did nothing. Over
20 seeds the packet's P(signal) separated signal from null perfectly (AUROC 1.0) where the bare
table claimed a signal on 16 of 20 nulls, so the bare table's kidney-injury detections were
overcalling. And a disease that is itself kidney failure cannot be scored as disease while the
instructions define eGFR as a confounder; rewording to let disease act through eGFR found it
(17 of 24) but called kidney proteins disease on null data in 12 of 24, since only the study design
says which it is. One line stating the case definition fixed it: 24 of 24 found, and no
detailed-instruction run mislabelled null data. Give the interpreter the case definition. Test the module file on a scenario where its nuisance
labels are wrong, and include one where a usual confounder is the disease.
