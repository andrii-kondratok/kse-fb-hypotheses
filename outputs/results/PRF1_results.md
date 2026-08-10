# PRF-1. "Крутий/геніальний" замінити доказом і сценою

## Verdict

not supported (raw P_sup=0.51-0.54, p=0.66-0.90 — no effect; likes_norm P_sup=0.31-0.33, p=0.052-0.083 — marginal, and REVERSED direction: bare_evaluation slightly outperforms evidence_or_scene)

## Short answer

Posts backing an evaluative claim with concrete evidence or a vivid scene show essentially no advantage over posts using bare, unsupported praise/critique in raw likes (median 527 vs 497, p = 0.66-0.90). After adjusting for the time-trend confound, the pattern actually reverses — bare_evaluation posts get marginally higher normalized engagement (p = 0.052-0.083, borderline) — the opposite of what the hypothesis predicts. With only n=13 bare_evaluation posts, this reversal is not strong enough to call "confirmed reversed," but the data gives no support for the hypothesis as stated.

## Classification

Existing category CSV used: `data/pff.csv` (56 rows) — matches the master dataset's "Person Profile" `content_type` count exactly (56), so no derivation was needed.

| class | n | included in main test | definition |
|---|---:|---|---|
| evidence_or_scene | 33 | TRUE | Evaluative claim (positive or negative) about the person is anchored in a concrete achievement, fact, number, or vivid scene that specifically demonstrates the claimed quality. Does not require a bare-adjective opener. |
| bare_evaluation | 13 | TRUE | Evaluative claim/label about the person where the surrounding text does not specifically back that exact claim (generic nearby biography or vague abstraction doesn't count as evidence). |
| other | 10 | FALSE | No personal evaluative claim about a KSE-connected individual at all — pure historical/explainer or straight news posts. |

## Mann-Whitney U: evidence_or_scene vs bare_evaluation

P_superiority = U_positive / (n1 × n2) = P(evidence_or_scene > bare_evaluation)

### Raw likes

| cut | n positive | n negative | rank sum (positive) | U (positive) | U (negative) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no_cut | 33 | 13 | 788 | 226 | 202 | 0.5280 | 0.7790 |
| top5_removed | 32 | 13 | 742 | 214 | 202 | 0.5132 | 0.9004 |
| top10_removed | 31 | 12 | 698 | 202 | 170 | 0.5444 | 0.6648 |

### likes_norm (time-trend adjusted, more reliable outcome)

| cut | n positive | n negative | rank sum (positive) | U (positive) | U (negative) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no_cut | 33 | 13 | 704 | 143 | 286 | 0.3333 | 0.0833 |
| top5_removed | 32 | 13 | 658 | 130 | 286 | 0.3125 | 0.0523 |
| top10_removed | 31 | 12 | 614 | 118 | 254 | 0.3172 | 0.0656 |

## Kruskal-Wallis: evidence_or_scene vs bare_evaluation (2 groups — equivalent to MW here)

### Raw likes

| cut | χ² | df | p-value |
|---|---:|---:|---:|
| no_cut | 0.086 | 1 | 0.7697 |
| top5_removed | 0.019 | 1 | 0.8905 |
| top10_removed | 0.200 | 1 | 0.6550 |

### likes_norm

| cut | χ² | df | p-value |
|---|---:|---:|---:|
| no_cut | 3.043 | 1 | 0.0811 |
| top5_removed | 3.815 | 1 | 0.0508 |
| top10_removed | 3.390 | 1 | 0.0656 |

## All groups (descriptive)

| class | n | median likes | IQR likes |
|---|---:|---:|---:|
| evidence_or_scene | 33 | 527 | 1289 |
| bare_evaluation | 13 | 497 | 190 |

## Interpretation

Raw likes show essentially a coin flip between the two groups — no meaningful difference in engagement regardless of whether the profile backs its praise with evidence. What's notable is what happens after normalizing for the time trend: the direction flips, with bare_evaluation posts scoring modestly higher (P_sup drops to ~0.31-0.33, meaning evidence_or_scene beats bare_evaluation only about a third of the time in normalized terms), and the p-value drops into marginal territory (0.05-0.08). This is the opposite of what PRF-1 predicts. A plausible read: bare evaluative posts in this dataset ("суперлюдина", "найкращий посол") tend to be short, punchy, and often about widely-known or well-liked figures (Markarova, Matviichuk's birthday post, Denysenko), which may carry their own engagement pull independent of evidentiary depth — while evidence-heavy posts are often longer biographical write-ups (new minister appointments) that read more like press-release recaps than emotionally engaging content.

Given n=13 for bare_evaluation and p-values hovering at the 0.05-0.08 boundary, this reversal should be treated as a suggestive signal, not a confirmed finding — but it clearly does not support the hypothesis that evidence/scene beats bare evaluation.

## Caveats

- Sample size is the main limitation: only 13 posts classified `bare_evaluation` and 33 `evidence_or_scene`, out of 56 total Person Profile posts (10 excluded as `other`). The marginal p-values (0.05-0.08) could shift with a handful of different classifications.
- Classification required a small manual QA correction: 3 of 56 posts were hand-corrected after review — 2 classification errors (a post where a concrete recurring teaching scene was missed, and a post where specific concrete career facts backing a "3 reasons to respect him" list were missed) and 1 outright OpenAI API failure (a JSON parse error caused one post to silently default to `other` instead of being classified; manually reclassified to `evidence_or_scene` per the already-established example for that exact post in `CLASSIFICATION_LESSONS.md`).
- The evidence_or_scene group has very high variance (IQR 1289 vs 190 for bare_evaluation) — it includes both viral posts (Zelensky's birthday post, 10,946 likes) and modest ones, which is expected since it's the larger and more heterogeneous group (spans everything from new-minister biographical write-ups to viral tributes).
- "Evidence backing the claim" vs "unrelated nearby biography" was a genuine judgment call in several cases (e.g., is a person's general career timeline evidence for a specific claim like "she's wonderful," or not) — see `CLASSIFICATION_LESSONS.md` for the specific rules applied.

## Files

- classified CSV: outputs/classified/PRF1_classified.csv
- notebook: outputs/scripts/classify_PRF1_openai.ipynb
- R script: outputs/scripts/PRF1_tests.R
- results CSV: outputs/results/PRF1_mw_raw_results.csv, PRF1_kw_raw_results.csv, PRF1_mw_norm_results.csv, PRF1_kw_norm_results.csv, PRF1_class_summary.csv
