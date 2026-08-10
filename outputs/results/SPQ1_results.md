# SPQ-1. Витягнути одну головну тезу і зробити її headline

## Verdict

directional support — not confirmed after normalization

## Short answer

Posts opening with one concrete, specific claim (`single_thesis`) get significantly more raw likes than posts that open with a topic wrapper or participant/format framing (`format_or_participant_first`): P(superiority) = 0.648, p = 0.0003, and the 3-way Kruskal-Wallis across all main classes is also significant (p = 0.0004). But once likes are normalized for the time-trend confound (`likes_norm`), the effect disappears (P_sup = 0.517, p = 0.68; KW p = 0.56). The raw-likes signal looks like a temporal artefact rather than a real effect of the opening structure — per the project rule, the normalized result is treated as more reliable for causal attribution.

## Classification

| class | n | included in main test | definition |
|---|---:|---|---|
| single_thesis | 292 | TRUE | Opens with one specific, concrete claim/finding/position from the speech or interview; speaker name may come first as long as the claim itself is specific. |
| format_or_participant_first | 60 | TRUE | Opens with topic wrapper ("X розповідає про те що Y"), atmospheric fragments, institutional framing label, or event/participant info — no stated thesis yet. |
| diplomatic_or_vague | 5 | TRUE | Opens with positive but content-free language: productive meeting, general praise, vague affirmation, no concrete claim. |
| announcement | 7 | FALSE | Pre-event promotional post (zoom link, logistics) — no speech content yet. |
| other | 12 | FALSE | First-person author Q&A/column post (TM speech misclassified) or no speech/interview context. |

## Mann-Whitney U: single_thesis vs format_or_participant_first (primary pairwise comparison)

P_superiority = U_positive / (n1 × n2) = P(single_thesis > format_or_participant_first)

### Raw likes

| cut | n positive | n negative | rank sum (positive) | U (positive) | U (negative) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no_cut | 292 | 60 | 54130 | 11352 | 6168 | 0.6479 | 0.0003 |
| top5_removed | 279 | 58 | 49642 | 10582 | 5600 | 0.6539 | 0.0002 |
| top10_removed | 262 | 57 | 43974 | 9522 | 5412 | 0.6376 | 0.0011 |

### likes_norm (time-trend adjusted, secondary/reliable outcome)

| cut | n positive | n negative | rank sum (positive) | U (positive) | U (negative) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no_cut | 292 | 60 | 51839 | 9061 | 8459 | 0.5172 | 0.6755 |
| top5_removed | 279 | 58 | 47345 | 8285 | 7897 | 0.5120 | 0.7744 |
| top10_removed | 262 | 57 | 41750 | 7297 | 7637 | 0.4886 | 0.7882 |

## Additional pairwise comparisons (secondary, diplomatic_or_vague n=5 — severely underpowered)

### Raw likes

| cut | pair | n1 | n2 | P(superiority of first) | p-value |
|---|---|---:|---:|---:|---:|
| no_cut | single_thesis vs diplomatic_or_vague | 292 | 5 | 0.7438 | 0.0619 |
| no_cut | format_or_participant_first vs diplomatic_or_vague | 60 | 5 | 0.5633 | 0.6488 |
| top5_removed | single_thesis vs diplomatic_or_vague | 279 | 5 | 0.7319 | 0.0760 |
| top5_removed | format_or_participant_first vs diplomatic_or_vague | 58 | 5 | 0.5483 | 0.7314 |
| top10_removed | single_thesis vs diplomatic_or_vague | 262 | 5 | 0.7145 | 0.1010 |
| top10_removed | format_or_participant_first vs diplomatic_or_vague | 57 | 5 | 0.5404 | 0.7761 |

### likes_norm

| cut | pair | n1 | n2 | P(superiority of first) | p-value |
|---|---|---:|---:|---:|---:|
| no_cut | single_thesis vs diplomatic_or_vague | 292 | 5 | 0.6342 | 0.3046 |
| no_cut | format_or_participant_first vs diplomatic_or_vague | 60 | 5 | 0.6100 | 0.4237 |
| top5_removed | single_thesis vs diplomatic_or_vague | 279 | 5 | 0.6172 | 0.3705 |
| top5_removed | format_or_participant_first vs diplomatic_or_vague | 58 | 5 | 0.5966 | 0.4844 |
| top10_removed | single_thesis vs diplomatic_or_vague | 262 | 5 | 0.5924 | 0.4811 |
| top10_removed | format_or_participant_first vs diplomatic_or_vague | 57 | 5 | 0.5895 | 0.5181 |

## Kruskal-Wallis: all main-test classes (single_thesis, format_or_participant_first, diplomatic_or_vague)

### Raw likes

| cut | χ² | df | p-value |
|---|---:|---:|---:|
| no_cut | 15.790 | 2 | 0.0004 |
| top5_removed | 16.051 | 2 | 0.0003 |
| top10_removed | 12.668 | 2 | 0.0018 |

### likes_norm

| cut | χ² | df | p-value |
|---|---:|---:|---:|
| no_cut | 1.177 | 2 | 0.5553 |
| top5_removed | 0.846 | 2 | 0.6552 |
| top10_removed | 0.567 | 2 | 0.7533 |

## All groups (descriptive)

| class | n | median likes | IQR likes |
|---|---:|---:|---:|
| single_thesis | 292 | 348 | 609 |
| format_or_participant_first | 60 | 182 | 279 |
| diplomatic_or_vague | 5 | 169 | 30 |

## Interpretation

The raw-likes picture looks like a clean confirmation: single_thesis openers beat format/participant-first openers by a wide margin (median 348 vs 182 likes) and the effect is significant at every outlier cut, both pairwise and in the 3-way KW. But the normalized outcome (likes_norm, which divides out the local 180-day rolling average to strip the time trend) collapses the effect to a coin flip (P_sup ≈ 0.49–0.52, p ≈ 0.68–0.79 across cuts). This is the same pattern seen in RES-1: `single_thesis` posts are likely concentrated in a period when engagement was generally higher (or vice versa for `format_or_participant_first`), not because the opening structure itself drives likes. Per the project's stated rule, when normalized contradicts raw, normalized is the more reliable signal for causal attribution — so this hypothesis is not confirmed as a real content effect, even though the raw numbers alone would look like a strong "yes."

diplomatic_or_vague (n=5) shows a directional edge toward being weakest in raw likes (median 169) but the group is too small for any of its pairwise tests to be meaningful (all p > 0.06).

## Caveats

- diplomatic_or_vague has only 5 posts — none of its pairwise comparisons reach significance and none should be treated as evidence either way.
- The raw vs normalized contradiction is the central caveat here: this is a case where trusting only the raw-likes table would produce the wrong (over-confident) verdict.
- announcement (n=7) and other (n=12) were excluded from the main test as agreed with the user (pre-event logistics posts and first-person author Q&A/column posts misclassified into this category).
- Data source: derived category CSV `data/spq.csv` (Speech/Interview/Q&A does not have its own file in the original data/ set — extracted from `classified_posts_V3.csv` earlier in this project).

## Files

- classified CSV: outputs/classified/SPQ1_classified.csv
- R script: outputs/scripts/SPQ1_tests.R
- results CSV: outputs/results/SPQ1_mw_raw_results.csv, SPQ1_kw_raw_results.csv, SPQ1_mw_norm_results.csv, SPQ1_kw_norm_results.csv, SPQ1_class_summary.csv
