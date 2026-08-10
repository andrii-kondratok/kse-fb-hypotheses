# FND-3. Один матеріальний або людський фокус vs загальна категорія

## Verdict

not supported

## Short answer

Posts anchored to one specific named beneficiary (person or place) show virtually no stochastic advantage over posts appealing to generic categories: P(concrete_focus > category_focus) = 0.513, p = 0.88. The direction is marginally correct — concrete_focus median (184) exceeds category_focus (162) — but the effect is negligible and the concrete_focus group is small (n=19). The hypothesis cannot be confirmed or meaningfully tested on this dataset.

## Classification

| class | n | included in main test | definition |
|---|---:|:---:|---|
| concrete_focus | 19 | yes | Appeal anchored to ONE specific named person OR named/uniquely identifiable location, building, or project. Named person as opener counts even if ask widens to "others like him." |
| category_focus | 52 | yes | Beneficiary is a generic group: "ветерани", "студенти", "ЗСУ", "школи", "мешканці звільнених територій". Named donors or specific donated items do NOT make a post concrete if the beneficiary remains generic. |
| other | 60 | no | No new fundraising ask: thank-you notes, milestone announcements, event recaps, purely organizational posts. |

Source: existing `data/fund.csv` (131 posts, all with valid likes).  
Classification method: OpenAI `gpt-4o-mini`, temperature 0, first 3 sentences.

## Mann-Whitney U: concrete_focus vs category_focus

P_superiority = U_concrete_focus / (n1 × n2) = P(concrete_focus > category_focus)

| cut | n concrete_focus | n category_focus | rank sum (concrete) | U (concrete) | U (category) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no cut | 19 | 52 | 696 | 506 | 482 | 0.513 | 0.8761 |
| top 5% removed | 19 | 51 | 694 | 504 | 464 | 0.521 | 0.7968 |
| top 10% removed | 18 | 48 | 624 | 454 | 410 | 0.525 | 0.7624 |

## Kruskal-Wallis: concrete_focus vs category_focus

| cut | χ² | df | p-value |
|---|---:|---:|---:|
| no cut | 0.026 | 1 | 0.8710 |
| top 5% removed | 0.070 | 1 | 0.7917 |
| top 10% removed | 0.096 | 1 | 0.7569 |

## All groups (descriptive)

| class | n | median likes | IQR likes |
|---|---:|---:|---:|
| other | 60 | 228 | 208 |
| concrete_focus | 19 | 184 | 188 |
| category_focus | 52 | 162 | 217 |

## Interpretation

The hypothesis is not supported. P(superiority) = 0.513 — essentially at the 0.50 chance level — with p = 0.88. Kruskal-Wallis confirms no detectable difference (χ² = 0.026, p = 0.87).

The descriptive direction is marginally correct (concrete median 184 vs category 162), and the gap is slightly more visible than in FND-2, but with n=19 in the concrete group this could easily be noise. The concrete_focus group is simply too small.

The `other` class (thank-yous, milestone posts) again has the highest median at 228 — consistent with FND-2 and likely reflecting the high engagement of milestone announcements ("$11.8M raised!").

## Caveats

- **Underpowered.** n=19 concrete vs n=52 category. Detecting P_sup of 0.60 with 80% power requires ~60 per group. The positive group is 3× too small.
- **Skew toward category posts.** Only 19 of 131 fundraising posts (15%) used a concrete named beneficiary. KSE's style predominantly appeals to broad categories of need.
- **`other` class dominance.** 60 of 131 posts (46%) have no new ask — milestone and thank-you posts are a major share of the dataset.
- **Consistent pattern across FND-1, FND-2, FND-3:** all three fundraising hypotheses are directionally consistent but underpowered. The fund.csv dataset (131 posts) is simply too small to reach significance for these structural effects.

## Files

- classified CSV: `outputs/classified/FND3_classified.csv`
- R script: `outputs/scripts/FND3_tests.R`
- results CSV: `outputs/results/FND3_mw_results.csv`, `outputs/results/FND3_kw_results.csv`, `outputs/results/FND3_class_summary.csv`
