# FND-1. Value or precise deficit first vs institution first

## Verdict

directional support

## Short answer

Posts opening with already-created value or a precise deficit beat a random institution-first post 58% of the time (U = 654, P_superiority = 0.576, p = 0.29). Kruskal-Wallis across all three main-test classes is not significant (χ² = 1.15, p = 0.56). The direction is consistent — value_first and deficit_first both descriptively outperform institution_first — but the groups are too small (n=42 vs n=27) to reach significance with the full 131-post dataset.

## Classification

| class | n | included in main test | definition |
|---|---:|:---:|---|
| value_first | 24 | yes | First sentence states a concrete already-achieved result: amount raised with number, items delivered with count, something built/completed. |
| deficit_first | 18 | yes | First sentence states a specific unmet need: exact amount, exact item count, or a clearly described bounded problem/gap even without a dollar figure. |
| institution_first | 27 | yes | KSE / KSE Foundation / Київська Школа Економіки is the grammatical subject performing any institutional action (launching, collecting, building a program). |
| other | 62 | no | Thank-you notes, event reports, context openers, generic requests without specifics. |

Source: existing `data/fund.csv` (131 posts, all with valid likes).  
Classification method: OpenAI `gpt-4o-mini`, temperature 0, first 1–2 sentences.

## Mann-Whitney U: value_or_deficit vs institution_first

P_superiority = U_value_or_deficit / (n1 × n2) = P(value_or_deficit > institution_first)

| cut | n value_or_deficit | n institution_first | rank sum (value_or_deficit) | U (value_or_deficit) | U (institution_first) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no cut | 42 | 27 | 1,556 | 654 | 480 | 0.576 | 0.2903 |
| top 5% removed | 41 | 27 | 1,490 | 628 | 478 | 0.568 | 0.3504 |
| top 10% removed | 37 | 26 | 1,230 | 526 | 436 | 0.547 | 0.5298 |

## Kruskal-Wallis: value_first vs deficit_first vs institution_first

| cut | χ² | df | p-value |
|---|---:|---:|---:|
| no cut | 1.145 | 2 | 0.5641 |
| top 5% removed | 0.889 | 2 | 0.6411 |
| top 10% removed | 0.409 | 2 | 0.8149 |

## All groups (descriptive)

| class | n | median likes | IQR likes |
|---|---:|---:|---:|
| deficit_first | 18 | 266 | 296 |
| value_first | 24 | 260 | 204 |
| institution_first | 27 | 197 | 180 |
| other | 62 | 180 | 195 |

## Interpretation

Both Mann-Whitney U and Kruskal-Wallis are not significant. The U statistic (654 out of a maximum of 42×27=1,134 possible pairs) translates to P(value_or_deficit > institution_first) = 0.576 — above the 0.50 chance level, but p = 0.29. The three-way KW test (χ² = 1.15, p = 0.56) confirms no detectable difference among the three classes individually.

The direction is consistent and interpretable: value_first (median 260) and deficit_first (median 266) both exceed institution_first (median 197). The `other` class (event reports, thank-you posts) sits lowest at 180 — suggesting focused fundraising openers of any type outperform unfocused ones.

The main limitation is power: with n=42 vs n=27, only large effects (P_sup ≥ ~0.65) would be detectable at p < 0.05. The observed P_sup = 0.576 is a moderate effect that requires a much larger sample to confirm.

## Caveats

- **Underpowered.** fund.csv has 131 posts total — the full available fundraising dataset. No additional data to draw from.
- **Year imbalance.** 57/131 posts are from 2022 (peak donation engagement). Without year adjustment, raw likes may be confounded by audience size growth over time.
- **Small subgroups.** deficit_first n=18 and value_first n=24 are individually too small for separate Mann-Whitney tests.

## Files

- classified CSV: `outputs/classified/FND1_classified.csv`
- R script: `outputs/scripts/FND1_tests.R`
- results CSV: `outputs/results/FND1_mw_results.csv`, `outputs/results/FND1_kw_results.csv`, `outputs/results/FND1_class_summary.csv`
