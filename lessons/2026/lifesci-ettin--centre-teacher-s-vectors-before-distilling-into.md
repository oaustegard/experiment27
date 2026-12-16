+++
id = "lifesci-ettin--centre-teacher-s-vectors-before-distilling-into"
kind = "gotcha"
title = "Centre a teacher's vectors before distilling into them with a cosine loss, and fit the student's head first"
source = "2026:lifesci-ettin"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2157"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Centre a teacher's vectors before distilling into them with a cosine loss, and fit the student's head first.** MedCPT's 768-d vectors share a mean component of norm 7.08 against an average length of 9.45, so a student that outputs the mean scores cosine about 0.5 and the run collapses there. Targets of T minus the training-set mean, plus a ridge-fitted output head before step 0, trained normally. The ridge head alone reaches cosine 0.61 to the teacher and still ranks badly (SciFact nDCG@10 0.17), so the layers have to move. (`lifesci-ettin/RESULTS.md` Round 1)
