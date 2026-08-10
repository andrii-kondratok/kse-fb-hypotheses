# RES-2. Порівняльні числа мають вести до політичного або управлінського вибору

## Verdict

not supported

## Short answer

Posts with comparative/quantitative figures that explicitly lead to a policy or management recommendation (n=13) performed no differently from informational number posts without a decision point (n=106). P_superiority = 0.495 (raw) and 0.472 (norm) — both are essentially coin flips. The n=13 comparative_with_decision group is severely underpowered, so this test cannot distinguish a true null from a small real effect.

## Classification

| class | n | included in main test | definition |
|---|---:|---|---|
| comparative_with_decision | 13 | yes | Post contains a quantitative figure AND an explicit policy or management recommendation by the author or study |
| numbers_no_decision | 106 | yes | Post contains numbers as findings only — no author recommendation or decision implication |
| no_numbers | 49 | no | Research/analytical post with qualitative argument, no figures quoted |
| other | 11 | no | Non-research post (operational, student life, event recap) |

## Mann-Whitney U: comparative_with_decision vs numbers_no_decision

P_superiority = U_comparative / (n1 × n2) = P(comparative > numbers_no_decision)

### Raw likes

| cut | n comparative | n numbers_no_decision | rank sum (comparative) | U (comparative) | U (numbers_no_decision) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no_cut | 13 | 106 | 774 | 682 | 696 | 0.495 | 0.959 |
| top5_removed | 13 | 103 | 774 | 682 | 656 | 0.510 | 0.913 |
| top10_removed | 11 | 98 | 562 | 496 | 582 | 0.460 | 0.669 |

### Normalized likes (likes / rolling_avg_180d)

| cut | n comparative | n numbers_no_decision | rank sum (comparative) | U (comparative) | U (numbers_no_decision) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no_cut | 13 | 106 | 742 | 651 | 727 | 0.472 | 0.749 |
| top5_removed | 13 | 103 | 742 | 651 | 688 | 0.486 | 0.875 |
| top10_removed | 11 | 98 | 535 | 469 | 609 | 0.435 | 0.485 |

## Kruskal-Wallis: all main-test classes

### Raw likes

| cut | χ² | df | p-value |
|---|---:|---:|---:|
| no_cut | 0.003 | 1 | 0.956 |
| top5_removed | 0.013 | 1 | 0.909 |
| top10_removed | 0.187 | 1 | 0.665 |

### Normalized likes

| cut | χ² | df | p-value |
|---|---:|---:|---:|
| no_cut | 0.105 | 1 | 0.746 |
| top5_removed | 0.026 | 1 | 0.871 |
| top10_removed | 0.496 | 1 | 0.481 |

## All groups (descriptive)

| class | n | median likes | IQR likes | median norm | IQR norm |
|---|---:|---:|---:|---:|---:|
| other | 11 | 223 | 435 | 0.659 | 1.420 |
| numbers_no_decision | 106 | 176 | 248 | 0.539 | 0.817 |
| comparative_with_decision | 13 | 168 | 264 | 0.533 | 0.718 |
| no_numbers | 49 | 155 | 155 | 0.418 | 0.670 |

## Interpretation

The hypothesis — that adding an explicit policy recommendation to a numbers post boosts engagement — is not supported. Comparative_with_decision posts have marginally lower median likes (168 vs 176) and marginally lower normalized likes (0.533 vs 0.539) than informational number posts, neither difference approaching significance. The raw and normalized tests agree completely, so there is no temporal confound to explain the result away. The data suggest that KSE's audience engages with findings regardless of whether an explicit recommendation follows; the recommendation itself does not appear to add engagement value above the numbers alone. An alternative reading: posts with explicit recommendations may be perceived as more advocacy-oriented and therefore engage a narrower audience in this dataset.

## Caveats

- comparative_with_decision n=13 is severely underpowered — minimum detectable effect at 80% power requires roughly 3–4× more cases. The true effect could be moderate and still invisible here.
- The very small comparative_with_decision group may reflect genuine rarity (KSE posts are cautious with prescriptive language) rather than classification error.
- The `other` group (n=11, median 223) has the highest raw median of all classes, likely driven by a few high-performing operational posts that slipped through; this does not affect the main test.
- Analysis used `data/res.csv` derived from the master dataset (179 Research posts). Rolling-avg normalization window = ±90 days around each post.

## Files

- classified CSV: `outputs/classified/RES2_classified.csv`
- R script: `outputs/scripts/RES2_tests.R`
- results CSVs: `outputs/results/RES2_mw_raw_results.csv`, `outputs/results/RES2_mw_norm_results.csv`, `outputs/results/RES2_kw_raw_results.csv`, `outputs/results/RES2_kw_norm_results.csv`, `outputs/results/RES2_class_summary.csv`
