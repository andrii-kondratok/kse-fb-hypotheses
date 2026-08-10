# INV-1. Лід має назвати виконавця, жертву і дію

## Verdict

directional support — not confirmed after normalization (raw P_sup=0.69-0.72, p=0.048-0.086; likes_norm P_sup=0.36-0.42, p=0.225-0.467 — signal reverses direction after adjusting for the time trend)

## Short answer

Posts naming a specific perpetrator (`named_face`) get modestly higher raw likes than posts making only a broad, generic claim (`broad_or_generic`): median 273 vs 175, P_sup=0.72, and this crosses conventional significance at the no-cut level (p=0.048) though not at the 5%/10% outlier cuts (p=0.058-0.086). But after adjusting for the time-trend confound, the effect not only loses significance but reverses direction (P_sup drops to 0.36-0.42, meaning broad_or_generic slightly outperforms named_face in normalized terms, p=0.23-0.47). With only n=9 posts in `broad_or_generic`, this is a small and underpowered comparison — the raw-likes signal looks like a time-trend artefact rather than a real content effect, per the project's standing rule that the normalized result is more reliable when it contradicts raw.

## Classification

Category CSV derived from `data/classified_posts_V3.csv` (filtered on `content_type == "Investigation article"`, 46 rows, matching the master dataset's count exactly) and saved to `data/investigation.csv`.

| class | n | included in main test | definition |
|---|---:|---|---|
| named_face | 35 | TRUE | Post identifies a specific perpetrator: a named individual, named company/organization, or a specific state/country name (e.g. "Росія") used as the actor — evaluated over the FULL POST, not just the lead. |
| broad_or_generic | 9 | TRUE | Perpetrator is referred to only via a generic collective-people noun ("росіяни", "окупанти", "вони") or is absent entirely, even with vivid concrete scene details or a named victim. |
| other | 2 | FALSE | Not a perpetrator/victim investigation claim at all. |

## Mann-Whitney U: named_face vs broad_or_generic

P_superiority = U_positive / (n1 × n2) = P(named_face > broad_or_generic)

### Raw likes

| cut | n positive | n negative | rank sum (positive) | U (positive) | U (negative) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no_cut | 35 | 9 | 856 | 226 | 89 | 0.7175 | 0.0479 |
| top5_removed | 34 | 9 | 812 | 217 | 89 | 0.7092 | 0.0580 |
| top10_removed | 32 | 9 | 727 | 199 | 89 | 0.6910 | 0.0860 |

### likes_norm (time-trend adjusted, more reliable outcome)

| cut | n positive | n negative | rank sum (positive) | U (positive) | U (negative) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no_cut | 35 | 9 | 762 | 132 | 183 | 0.4190 | 0.4669 |
| top5_removed | 34 | 9 | 718 | 123 | 183 | 0.4020 | 0.3784 |
| top10_removed | 32 | 9 | 633 | 105 | 183 | 0.3646 | 0.2252 |

## Kruskal-Wallis: named_face vs broad_or_generic (2 groups — equivalent to MW here)

### Raw likes

| cut | χ² | df | p-value |
|---|---:|---:|---:|
| no_cut | 3.973 | 1 | 0.0463 |
| top5_removed | 3.651 | 1 | 0.0560 |
| top10_removed | 3.001 | 1 | 0.0832 |

### likes_norm

| cut | χ² | df | p-value |
|---|---:|---:|---:|
| no_cut | 0.551 | 1 | 0.4581 |
| top5_removed | 0.802 | 1 | 0.3704 |
| top10_removed | 1.509 | 1 | 0.2192 |

## All groups (descriptive)

| class | n | median likes | IQR likes |
|---|---:|---:|---:|
| named_face | 35 | 273 | 862 |
| broad_or_generic | 9 | 175 | 142 |

## Interpretation

At face value, raw likes look like a partial confirmation: posts naming a specific perpetrator (an individual, a company, or a state like "Росія") get noticeably more engagement, and the no-cut comparison just crosses p<0.05. But this is one of several hypotheses in this project where the raw-likes signal turns out to be a time-trend artefact — once likes are normalized against the local 180-day rolling average, the effect doesn't just weaken, it reverses (broad_or_generic scores modestly higher, though not significantly). This suggests `named_face` posts in this dataset happen to cluster in periods of generally higher engagement (e.g., major investigative pieces like Bucha, Nord Stream, or the NABU corruption scandal, which landed during high-attention news cycles), rather than the specificity of naming a perpetrator itself driving the extra likes.

The `broad_or_generic` group is very small (n=9), so neither the raw "positive" result nor the normalized "reversed" result should be treated as strong evidence in either direction — this comparison is simply underpowered to settle the question.

## Caveats

- `broad_or_generic` has only 9 posts — this is the main limitation on power for both outcomes.
- Per project rule, the normalized outcome is treated as more reliable for causal attribution when it contradicts raw likes; here it does, and it points away from the hypothesis rather than confirming it.
- Scope was whole-post, not strictly the lead/first sentence as the hypothesis text literally says ("лід") — this was a deliberate scope decision (see `CLASSIFICATION_LESSONS.md`), because several posts have a broad opening sentence but name specific perpetrators later in the body (e.g. the Bucha massacre post, whose lead is broad but whose body names 13 specific commanders from a Times investigation). Scoring strictly by the lead alone would likely shift several `named_face` posts (including some high-likes ones like the Bucha post) into `broad_or_generic`, which could change the result — this is a substantive interpretive choice, not just a technicality.
- The distinction between "Росія" (counted as a specific/named state actor) and "росіяни" (not counted, treated as a generic people-collective) was a specific, non-obvious user ruling — see `CLASSIFICATION_LESSONS.md` for the exact rule and examples.
- `other` (2 posts) excluded from the main test.

## Files

- classified CSV: outputs/classified/INV1_classified.csv
- notebook: outputs/scripts/classify_INV1_openai.ipynb
- R script: outputs/scripts/INV1_tests.R
- results CSV: outputs/results/INV1_mw_raw_results.csv, INV1_kw_raw_results.csv, INV1_mw_norm_results.csv, INV1_kw_norm_results.csv, INV1_class_summary.csv
