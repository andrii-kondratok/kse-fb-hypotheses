# RES-1. Починати з головного числа і наслідку, не з назви звіту

## Verdict

directional support — not confirmed after normalization

## Short answer

Research posts opening with a key number outperform institution-name-first posts in raw likes (P_sup = 0.630, p = 0.023 at full sample). However, this signal does not survive rolling-average normalization (P_sup = 0.566, p = 0.245): the raw-likes advantage is largely a time-trend artifact driven by high-engagement 2022 posts with dramatic war-damage numbers. The direction is consistent across all six tests, but causal attribution to hook style is not supported.

## Classification

| class | n | included in main test | definition |
|---|---:|:---:|---|
| number_and_consequence | 63 | yes | Post opens with a specific number as the primary hook, before naming any institution or study. Includes: rhetorical question answered with a number within 3 sentences; any number as hook (findings, damage totals, citation counts). |
| report_name_first | 44 | yes | Post opens with institution name, study name, report title, or institutional action — before any number. A number in sentence 2 does not override a report/institution opener in sentence 1. |
| other | 72 | no | Not a research/findings post: personal commentary, operational posts referencing data incidentally, general observations. |

Source: `data/res.csv` derived from `data/classified_posts_V3.csv` (179 Research posts, all with valid likes).  
Classification method: OpenAI `gpt-4o-mini`, temperature 0, first 3 sentences.

## Mann-Whitney U (raw likes): number_and_consequence vs report_name_first

P_superiority = U_number / (n1 x n2) = P(number_and_consequence > report_name_first)

| cut | n number | n report | rank sum (number) | U (number) | U (report) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no cut | 63 | 44 | 3,762 | 1,746 | 1,026 | 0.630 | 0.0227 |
| top 5% removed | 61 | 44 | 3,550 | 1,658 | 1,026 | 0.618 | 0.0401 |
| top 10% removed | 54 | 44 | 2,852 | 1,366 | 1,010 | 0.575 | 0.2036 |

## Kruskal-Wallis (raw likes)

| cut | chi2 | df | p-value |
|---|---:|---:|---:|
| no cut | 5.210 | 1 | 0.0225 |
| top 5% removed | 4.226 | 1 | 0.0398 |
| top 10% removed | 1.626 | 1 | 0.2023 |

## Mann-Whitney U (likes_norm = likes / rolling_avg_180d): number_and_consequence vs report_name_first

Rolling average computed as mean likes of all posts within +/-90 days of each post (180-day window).  
Outlier cuts still defined on raw likes.

| cut | n number | n report | rank sum (number) | U (number) | U (report) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no cut | 63 | 44 | 3,586 | 1,570 | 1,202 | 0.566 | 0.2453 |
| top 5% removed | 61 | 44 | 3,373 | 1,482 | 1,202 | 0.552 | 0.3649 |
| top 10% removed | 54 | 44 | 2,687 | 1,202 | 1,174 | 0.506 | 0.9232 |

## Kruskal-Wallis (likes_norm)

| cut | chi2 | df | p-value |
|---|---:|---:|---:|
| no cut | 1.357 | 1 | 0.2440 |
| top 5% removed | 0.827 | 1 | 0.3632 |
| top 10% removed | 0.010 | 1 | 0.9203 |

## All groups (descriptive)

| class | n | median likes | IQR likes | median norm | IQR norm |
|---|---:|---:|---:|---:|---:|
| number_and_consequence | 63 | 194 | 289 | 0.573 | 0.840 |
| other | 72 | 171 | 222 | 0.524 | 0.629 |
| report_name_first | 44 | 149 | 165 | 0.533 | 0.680 |

## Interpretation

Raw likes suggest a meaningful advantage for number-first posts: P_sup = 0.630 (no cut), p = 0.023, with the direction holding at top-5% removal (p = 0.040). A randomly chosen number-first post beats a randomly chosen report-name-first post 63% of the time on raw engagement.

However, rolling-average normalization eliminates this signal entirely (P_sup = 0.566, p = 0.245 at no cut; P_sup = 0.506, p = 0.923 at top-10% removal). The 180-day rolling average controls for the audience-growth trend without discarding rank information. The near-zero normalized effect at top-10% removal (P_sup = 0.506) indicates that once temporal audience trends are removed, number-first and report-name-first posts perform almost identically.

The most likely explanation: high-engagement number-first posts are concentrated in 2022, when the audience was at peak size and war-damage estimate posts ("88 млрд доларів", "93 млрд євро") generated exceptional raw likes regardless of hook style. The raw-likes advantage reflects when these posts were published, not what their hook does.

Direction is consistently correct across all six tests, so the hypothesis is not disproved — but it is also not demonstrated.

## Caveats

- **Time-trend confound.** Number-first posts cluster in 2022 (high-engagement period). The rolling-avg normalization isolates this confound and substantially reduces the P_sup from 0.630 to 0.566.
- **report_name_first group is smaller.** n = 44 vs n = 63 — the test is somewhat underpowered, especially at top-10% cuts.
- **Rolling average boundary effects.** Posts near the start or end of the date range have fewer neighbors in the 90-day window, making their rolling average less stable.
- **`other` group is large.** 72 of 179 posts (40%) excluded — mainly personal commentary and analytical posts.

## Files

- classified CSV: `outputs/classified/RES1_classified.csv`
- R script: `outputs/scripts/RES1_tests.R`
- results CSV: `outputs/results/RES1_mw_raw_results.csv`, `outputs/results/RES1_kw_raw_results.csv`, `outputs/results/RES1_mw_norm_results.csv`, `outputs/results/RES1_kw_norm_results.csv`, `outputs/results/RES1_class_summary.csv`
