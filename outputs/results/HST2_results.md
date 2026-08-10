# HST-2. Stake/role/action before name vs name first

## Verdict

not supported

## Short answer

Posts where the person's name is preceded by a role, action, or event show a stochastic advantage of P(stake_first > name_first) = 0.521 on year-adjusted percentile rank — barely above the 0.50 chance level — with p = 0.72. The raw likes outcome shows a larger apparent advantage (P_sup = 0.627, p = 0.026), but this disappears when controlling for year via the percentile rank, indicating it is a year-effect artefact. The name_first group is also very small (n=30), which limits power.

## Classification

| class | n | included in main test | definition |
|---|---:|:---:|---|
| stake_first | 178 | yes | A role (profession, rank), verb, event, or contextual sentence 1 appears before the person's name in the first two sentences. Age + role = stake_first; age alone = name_first. |
| name_first | 30 | yes | Person's proper name (or "Це [Name]") is the first element — before any role, action, or event. Age alone before name also counts as name_first. |
| no_name | 103 | no | No personal proper name in either of the first two sentences (group story, anonymous, situation focus). |

Source: derived from `data/classified_posts_V3.csv` (311 Human Story posts with valid likes), filtered by `content_type == 'Human Story'`.  
Classification method: OpenAI `gpt-4o-mini`, temperature 0, first two sentences. One manual correction: "Ми з Наталею в Брюсселі" reclassified from stake_first to name_first.

## Main comparison

`stake_first` vs `name_first` — Mann-Whitney U  
P_superiority = P(stake_first > name_first); 0.50 = no effect, 1.0 = stake_first always higher

### Primary outcome: pct_likes_year

| cut | n stake_first | n name_first | rank sum (stake_first) | U (stake_first) | U (name_first) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no cut | 178 | 30 | 18,710 | 2,780 | 2,560 | 0.521 | 0.7208 |
| top 5% removed | 172 | 27 | 17,490 | 2,612 | 2,032 | 0.562 | 0.2989 |
| top 10% removed | 160 | 27 | 15,168 | 2,288 | 2,032 | 0.530 | 0.6254 |

### Secondary outcome: raw likes

| cut | n stake_first | n name_first | rank sum (stake_first) | U (stake_first) | U (name_first) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no cut | 178 | 30 | 19,282 | 3,350 | 1,990 | 0.627 | 0.0258 |
| top 5% removed | 172 | 27 | 17,910 | 3,032 | 1,612 | 0.653 | 0.0107 |
| top 10% removed | 160 | 27 | 15,588 | 2,708 | 1,612 | 0.627 | 0.0352 |

## All groups (descriptive)

| class | n | median likes | median pct_likes_year | IQR pct_likes_year |
|---|---:|---:|---:|---:|
| stake_first | 178 | 724 | 54.8 | 49.8 |
| name_first | 30 | 391 | 54.0 | 47.8 |

## Interpretation

The year-adjusted percentile test shows no meaningful stochastic difference: P(stake_first > name_first) = 0.521 on pct_likes_year, indistinguishable from chance (0.50), p = 0.72. This is the primary outcome and it does not support the hypothesis.

The raw likes outcome appears to show an advantage for stake_first (P_sup = 0.627, p = 0.026), but this does not survive year adjustment. The pct_likes_year test controls for year composition exactly, and it gives P_sup = 0.521. The raw likes gap therefore reflects when the posts were published — not name placement.

The strong effect found in HST-1 (P_sup = 0.618 for event/scene vs bio) does not replicate here when the axis shifts from WHAT the opener contains to WHERE the name appears. Given that 85% of Human Story posts already use stake_first openers, the practical variation on this axis is limited.

## Caveats

- **Outcome conflict.** Raw likes gives P_sup = 0.627, p = 0.026 (significant across all three cuts); pct_likes_year gives P_sup = 0.521, p = 0.72 (no effect). These two outcomes directly contradict each other. The year-adjusted test is the more credible measure because raw likes conflates content quality with audience growth over time. Under the project's current methodology (raw likes only, no year adjustment), this hypothesis would read as confirmed — which is noted here for transparency.
- **Small name_first group.** n=30 gives limited statistical power. A real stochastic advantage of ~0.55 or smaller could be missed.
- **Overlap with HST-1.** Many stake_first posts also opened with irreversible events (HST-1's positive class). The HST-1 effect may be absorbing what HST-2 was trying to measure.
- **Classification difficulty.** "Ми з Наталею в Брюсселі" (name as part of "we with X") required manual correction — the boundary between subject-initial and name-initial is ambiguous for this sentence type.

## Files

- classified CSV: `outputs/classified/HST2_classified.csv`
- R script: `outputs/scripts/HST2_tests.R`
- results CSV: `outputs/results/HST2_mw_results.csv`, `outputs/results/HST2_class_summary.csv`
