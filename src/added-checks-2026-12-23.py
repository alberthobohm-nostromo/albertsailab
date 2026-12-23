"""Two checks added on 23 December 2026, after the results were known. Not part of the analysis plan.
Needs: numpy, wordfreq 3.1.1, and letter-probabilities-and-ranks.json from the same downloads folder.
1. What the scores look like as probabilities, on the disputed slot and on the slot where nearly everyone reads WORTH.
2. How WRECK ranks when W, R and E, the letters the decoder is known to under-read, are left out."""
import json, sys
import numpy as np
from wordfreq import top_n_list
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
d = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "letter-probabilities-and-ranks.json"))
words = [w.upper() for w in top_n_list("en", 60000) if w.isalpha() and w.isascii() and len(w) == 5]
idx = np.array([[A.index(c) for c in w] for w in words])

def letter_scores(P):
    lp = np.log(np.maximum(np.array(P), 1e-6))
    return lp[np.arange(5)[None, :], idx]

def as_probability(P):
    s = letter_scores(P).sum(1); e = np.exp(s - s.max()); return e / e.sum()

S = d["line2_word_slots"]
worth = next(w for w in d["line3_known_words"] if w["word"] == "WORTH")
for name, P, show in (("disputed slot, primary", S["primary_p6"]["P"], "MAJOR"),
                      ("disputed slot, secondary", S["secondary_p6"]["P"], "MAJOR"),
                      ("known slot WORTH, primary", worth["P"], "WORTH")):
    p = as_probability(P); top = int(p.argmax())
    print(f"{name}: {show} {p[words.index(show)]:.2%}, first place {words[top]} {p[top]:.0%}")

for view in ("primary", "secondary"):
    L = letter_scores(S[view + "_p6"]["P"]); i = words.index("WRECK")
    for label, keep in (("all five letters", [0, 1, 2, 3, 4]), ("C and K only", [3, 4])):
        s = L[:, keep].sum(1)
        print(f"WRECK, {view}, {label}: {(s > s[i] + 1e-9).mean():.0%} of {len(words)} words fit better")
