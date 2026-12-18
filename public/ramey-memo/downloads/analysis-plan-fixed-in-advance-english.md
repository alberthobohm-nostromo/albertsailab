# The Ramey memo: analysis plan for the word test, fixed in advance (phase 4)

Translation of the Swedish original, which is attached alongside this file. The original was filed in a private cloud folder on 17 December 2026; the storage service records it at 10:35 UTC (10:35:02 to 10:35:03). The first script of the step it governs (chan.py) was created about 35 seconds later by the workspace clock (10:35:38 UTC), and the script that scored the real line (chan_real.py) about two and a half minutes later (10:37:35 UTC). The two clocks are independent, so the half-minute margin should be read with that in mind.

Note added with the report: the plan was written before the final step of the method existed and before that step had produced any result. It was written after earlier versions of the software had been run on the same lines (phases 2 and 3). It is a private time-stamped file, not an entry in a public registry.

---

Drawn up on 2026-12-17, before the confusion matrix has been built and before any result from the new method exists. The creation time of the file in Box is the time stamp.

## Method that is locked

1. Pixel-based decoding of each line with a uniform letter distribution (no language model).
2. A confusion matrix learned from the other lines of the memo, with an English word list as the language model. The test line is never part of the learning of the matrix that is used on the test line.
3. Score of a candidate word = the sum of the log probability per letter after correction with the matrix. No language model in the score.
4. Rank = the candidate's place among all words of the same length in the word list (60,000 English words).
5. Two views are reported: a primary view with the starting template (Teletype Model 28, cap height 90, width scale 1.31) and a secondary view with the data-adapted templates.
6. Word lengths are taken from the pixel segmentation. If the length of a position does not match the length of the candidate, this is reported as "length does not match".

## Control words and validity requirement

- Line L3: FORT, WORTH, TEX.
- Line L2: AND (position 1), THE (positions 2, 5 and 10), OF (position 4).

The test counts as valid only if at least 6 of these 8 control words end up among the best 5% in the primary view.

## Candidates

Confirmatory (readings proposed earlier, not produced by the model):

- Position 3 (7 letters): VICTIMS, VIEWING, REMAINS
- Position 6 (5 letters): WRECK
- Position 7 (3 letters): YOU
- Position 8 (9 letters): FORWARDED
- Position 9 (2 letters): TO

Exploratory (proposed by the model on the same data in phase 3, therefore not confirmatory):

- Position 3: FINDING
- Position 6: MAJOR
- Position 7: WAS

## Decision rules

- Supported: among the best 1% in both views.
- Compatible: among the best 5% in both views.
- Contradicted: worse than the best 20% in both views.
- Otherwise: undecided.
- Pairwise: A is preferred to B if the score difference is at least 6.9 in both views.

## Reservations that apply whatever the outcome

- The typeface is Model 28, not Model 15.
- The probabilities on real data have been overconfident. Rank therefore weighs more than score difference.
- Results for exploratory candidates are not evidence.

---

Notes on sources of the candidate words (added with the report, not part of the plan): VICTIMS, WRECK, YOU, FORWARDED and TO are from the reading carried in Filer's Files #12 (27 March 2000). VIEWING is mentioned in K. D. Randle's blog post of 29 October 2017. REMAINS and the control word AND were included from the analyst's recollection of earlier proposals; no source was located for them.
