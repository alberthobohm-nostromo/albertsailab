# The Ramey memo: results of the word test (phase 4)

Date: 17 December 2026. Rules and candidates were fixed in the attached analysis plan before the method's last step was built. All figures are this analysis's own measurements on the UTA file "All-70B 1000 dpi.tif". This file is an English rendering of the result note filed in Swedish the same day, with two score differences restated to one more digit (see the note under the confirmatory table).

## Validation of the method on synthetic memos

Two test memos (409 letters each, telegram-like text written for the purpose) were set in typefaces other than the decoder's templates: Courier and DejaVu Sans Mono Bold. The decoder used Teletype Model 28 templates.

| Measure | Courier | DejaVu Bold |
|---|---|---|
| Correct letter as first choice, pixels only | 34.5% | 39.6% |
| Same, with confusion matrix | 33.7% | 39.6% |
| Same, with matrix and word list | 59.4% | 65.8% |
| Rank of the true word, median (words of at least 3 letters) | 0.06% | 0.05% |
| True word within the top 1% | 89% | 90% |
| True word within the top 5% | 100% | 98% |
| True word outside the top 20% | 0% | 0% |
| Number of words | 45 | 48 |

- The word test tolerates the wrong typeface well on synthetic data. None of 93 true words fell outside the top 20%.
- The confusion matrix improves calibration (mean log probability of the true letter from -2.32 to -2.03 and from -2.46 to -1.90) but not first-choice accuracy. It does not cure the blind spots.

## Validity check (primary view, with matrix)

| Control word | Rank | Share | Within 5% |
|---|---|---|---|
| L3 FORT | 4 / 4,693 | 0.09% | yes |
| L3 WORTH | 199 / 6,647 | 2.99% | yes |
| L3 TEX | 254 / 3,553 | 7.15% | no |
| L2 AND | 315 / 3,553 | 8.87% | no |
| L2 THE (position 2) | 30 / 3,553 | 0.84% | yes |
| L2 OF | 1 / 614 | 0.16% | yes |
| L2 THE (position 5) | 49 / 3,553 | 1.38% | yes |
| L2 THE (position 10) | 43 / 3,553 | 1.21% | yes |

6 of 8 within the top 5%. The requirement (at least 6 of 8) is met with the smallest possible margin.

Secondary view, for reference: FORT 9 (0.19%), WORTH 33 (0.50%), TEX 475 (13.37%), AND 25 (0.70%), THE 31 (0.87%), OF 3 (0.49%), THE 80 (2.25%), THE 18 (0.51%). AT on line 3 was not named in advance: 91 / 614 (14.82%) and 118 / 614 (19.22%).

## Confirmatory candidates

| Position | Candidate | Primary view | Secondary view | Outcome under the rules |
|---|---|---|---|---|
| 3 | VICTIMS | 94 / 8,762 (1.07%) | 38 / 8,762 (0.43%) | Compatible |
| 3 | VIEWING | 132 / 8,762 (1.51%) | 112 / 8,762 (1.28%) | Compatible |
| 3 | REMAINS | 1,066 / 8,762 (12.17%) | 248 / 8,762 (2.83%) | Undecided |
| 6 | WRECK | 6,228 / 6,647 (93.70%) | 5,203 / 6,647 (78.28%) | Contradicted |
| 7 | YOU | 1,904 / 3,553 (53.59%) | 1,261 / 3,553 (35.49%) | Contradicted |
| 8 | FORWARDED | length does not match (12) | 33 / 6,260 (0.53%) | Undecided |
| 9 | TO | no word run | 168 / 614 (27.36%) | Undecided |

Pairwise rule (score difference of at least 6.9 in both views): none of the seven-letter candidates is preferred to another. VICTIMS against VIEWING differ by 0.45 and 2.45 (the Swedish note gave these as 0.4 and 2.5, computed from scores already rounded to one decimal).

Scores (sum of log letter probabilities). Primary: VICTIMS -19.59, VIEWING -20.04, REMAINS -24.47, WRECK -25.23. Secondary: VICTIMS -17.42, VIEWING -19.86, REMAINS -21.57, WRECK -27.02.

## Exploratory candidates (proposed by the model on the same data: not evidence)

| Position | Candidate | Primary view | Secondary view |
|---|---|---|---|
| 3 | FINDING | 5 / 8,762 (0.06%) | 33 / 8,762 (0.38%) |
| 6 | MAJOR | 1 / 6,647 (0.02%) | 1 / 6,647 (0.02%) |
| 7 | WAS | 8 / 3,553 (0.23%) | 9 / 3,553 (0.25%) |

MAJOR against WRECK differ by 17.9 and 18.1 in score. WAS against YOU differ by 6.4 in both views, just under the threshold.

Letter pattern after correction, three best guesses per slot (primary view). Position 3: F/P/O, I/H/K, H/Q/G, U/I/N, I/M/T, M/Y/A, A/G/O. Position 6: M/H/J, A/X/C, J/U/M, P/O/M, R/N/E.

## Interpretation

1. The seven-letter word cannot be decided. VICTIMS and VIEWING are both compatible with the pixels and cannot be told apart.
2. WRECK and YOU are contradicted under the fixed rules. WRECK ranks worse than any control word and worse than any true word in the synthetic tests.
3. The reservation stands: the decoder uses a Model 28 typeface, and the confusion matrix did not cure the blind spots for W, E and R. The result for WRECK is strong by the test but not final.
4. MAJOR, WAS and FINDING are the model's own proposals. They are not established readings.

## Other notes

- UTA record 35498 describes General Ramey "holding letter". The record does not say whether the text is legible. It is probably the negative from which the memo scans were made, so an independent second negative is not established.
- The Teletype Model 15 was the dominant military teleprinter of the Second World War; the Model 28 was first delivered in 1951. No ready-made Model 15 typeface was found.
