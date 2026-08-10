# KSE-2. Освітній/product post із доказами vs голе оголошення

## Verdict

confirmed

## Short answer

Educational and product posts that provide concrete evidence of quality or demand (outcome numbers, comparative benchmarks, rankings) significantly outperform bare program announcements: P(with_evidence > announcement_only) = 0.649, p = 0.0009 (no cut). The effect holds at top 5% outlier removal (P_sup = 0.620, p = 0.011) and is borderline at top 10% (P_sup = 0.595, p = 0.051). Median likes are 222 vs 132 — a 68% gap. The direction is strong and consistent.

## Classification

| class | n | included in main test | definition |
|---|---:|:---:|---|
| with_evidence | 59 | yes | Educational/product post providing at least one: concrete outcome number, comparative benchmark, ranking, or proof of demand. Named partner or speaker alone does NOT count — evidence requires numbers or ratings. |
| announcement_only | 139 | yes | Educational/product post with no concrete evidence: bare program listing, admission reminder, guest lecture without outcome data. Named prestigious partner/speaker alone → announcement_only. |
| other | 366 | no | Not an educational/product post: fundraising, student life, research, humanitarian, general ops, recruitment, event galas. |

Source: existing `data/kse.csv` (565 posts, all with valid likes).  
Classification method: OpenAI `gpt-4o-mini`, temperature 0, first 5 sentences.

## Mann-Whitney U: with_evidence vs announcement_only

P_superiority = U_with_evidence / (n1 × n2) = P(with_evidence > announcement_only)

| cut | n with_evidence | n announcement_only | rank sum (evidence) | U (evidence) | U (announcement) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no cut | 59 | 139 | 7,092 | 5,322 | 2,880 | 0.649 | 0.0009 |
| top 5% removed | 53 | 136 | 5,898 | 4,466 | 2,742 | 0.620 | 0.0107 |
| top 10% removed | 48 | 132 | 4,948 | 3,772 | 2,564 | 0.595 | 0.0511 |

## Kruskal-Wallis: with_evidence vs announcement_only

| cut | χ² | df | p-value |
|---|---:|---:|---:|
| no cut | 10.963 | 1 | 0.0009 |
| top 5% removed | 6.519 | 1 | 0.0107 |
| top 10% removed | 3.811 | 1 | 0.0509 |

## All groups (descriptive)

| class | n | median likes | IQR likes |
|---|---:|---:|---:|
| with_evidence | 59 | 222 | 410 |
| other | 366 | 180 | 196 |
| announcement_only | 139 | 132 | 158 |

## Interpretation

The hypothesis is confirmed. Posts providing concrete evidence of quality or demand beat bare announcements: P_sup = 0.649 without outlier removal, stable at 0.620 with top 5% removed. Median likes are 222 vs 132 — a 68% gap. Kruskal-Wallis agrees (χ² = 10.96, p = 0.0009).

The effect weakens somewhat with top 10% outlier removal (p = 0.051), suggesting a portion of the signal comes from high-engagement posts — likely milestone announcements with strong numbers (rankings, partnership outcomes, attendance benchmarks). Even so, the direction holds across all three cuts and the IQR for `with_evidence` (410) is much wider than for `announcement_only` (158), consistent with evidence posts spanning a broader engagement range including viral outliers.

The `other` class (fundraising, student life, research) sits in the middle at median 180 — higher than bare announcements but lower than evidence posts.

## Caveats

- **Outlier sensitivity.** The full-sample result (p = 0.0009) weakens to borderline (p = 0.051) at top 10% removal. The effect is real but partly driven by high-engagement evidence posts. More data would clarify whether the core effect persists at full outlier control.
- **with_evidence group is smaller.** n=59 evidence posts vs n=139 announcements. Most KSE educational posts (70%) are bare announcements — evidence-based framing is the exception.
- **Year confound possible.** Evidence posts may cluster in different years from announcement posts. The outlier cuts (by year) partially address this but do not fully control for it.
- **`other` group is large.** 366 of 565 posts (65%) were excluded as non-educational. The main test runs on 198 posts.

## Files

- classified CSV: `outputs/classified/KSE2_classified.csv`
- R script: `outputs/scripts/KSE2_tests.R`
- results CSV: `outputs/results/KSE2_mw_results.csv`, `outputs/results/KSE2_kw_results.csv`, `outputs/results/KSE2_class_summary.csv`
