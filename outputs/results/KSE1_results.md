# KSE-1. KSE як відповідь на суспільну проблему vs внутрішній credential

## Verdict

not supported — reversed

## Short answer

Contrary to the hypothesis, credential-first posts significantly outperform societal-response posts: P(credential_first > societal_response) = 0.598, p = 0.006. The effect is consistent across all three outlier cuts and confirmed by Kruskal-Wallis (χ² = 7.53, p = 0.006). Societal-response framing does not produce higher engagement on this dataset — institutional achievement posts do.

## Classification

| class | n | included in main test | definition |
|---|---:|:---:|---|
| societal_response | 131 | yes | Post is primarily about a real-world problem KSE is addressing. Remove KSE and a story about a real problem remains. |
| credential_first | 133 | yes | Post is primarily about KSE's institutional achievement, partnership, ranking, or status. Without KSE, there is no content. |
| other | 300 | no | Event listings, thank-yous, student life, recruitment, operational updates — neither framing dominates. |

Source: existing `data/kse.csv` (565 posts, all with valid likes).  
Classification method: OpenAI `gpt-4o-mini`, temperature 0, first 5 sentences (whole-post intent).

## Mann-Whitney U: societal_response vs credential_first

P_superiority = U_societal_response / (n1 × n2) = P(societal_response > credential_first)

| cut | n societal | n credential | rank sum (societal) | U (societal) | U (credential) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no cut | 131 | 133 | 15,656 | 7,010 | 10,413 | 0.402 | 0.0061 |
| top 5% removed | 128 | 126 | 14,870 | 6,614 | 9,514 | 0.410 | 0.0133 |
| top 10% removed | 122 | 119 | 13,392 | 5,889 | 8,629 | 0.406 | 0.0114 |

## Kruskal-Wallis: societal_response vs credential_first

| cut | χ² | df | p-value |
|---|---:|---:|---:|
| no cut | 7.525 | 1 | 0.0061 |
| top 5% removed | 6.135 | 1 | 0.0133 |
| top 10% removed | 6.411 | 1 | 0.0114 |

## All groups (descriptive)

| class | n | median likes | IQR likes |
|---|---:|---:|---:|
| credential_first | 133 | 208 | 238 |
| other | 300 | 168 | 192 |
| societal_response | 131 | 143 | 179 |

## Interpretation

The hypothesis predicted that societal-response framing would outperform credential framing. The data show the opposite: P(credential_first > societal_response) = 0.598, p = 0.006. Credential-first posts have a median of 208 likes vs 143 for societal-response — a 46% higher median. The result is significant and stable across all outlier cuts.

One possible explanation: KSE's Facebook audience is disproportionately composed of donors, partners, alumni, and institutional stakeholders — a community that rewards visible institutional achievement. Societal-response posts, which tend to be more abstract and analytical in framing, may resonate less with this specific audience even if they would perform better with a broader public.

The `other` class (event listings, student life, operational updates) sits in between at median 168 — not significantly different from either main class.

## Caveats

- **Audience effect.** KSE's Facebook page is a niche institutional audience. The reversal may not generalize to other organizations communicating with broader publics.
- **Classification ambiguity.** The boundary between societal_response and credential_first required whole-post judgment calls. Some posts that announce institutional achievements also embed strong societal framing — these borderline posts were classified by overall intent, not opener.
- **Year imbalance.** 565 posts span multiple years with different audience sizes. Raw likes may be confounded by growth over time; the outlier cuts partially address this.
- **`other` group is large.** 300 of 565 posts (53%) were excluded as `other`, mostly event listings and student life posts. The main test runs on only 264 posts.

## Files

- classified CSV: `outputs/classified/KSE1_classified.csv`
- R script: `outputs/scripts/KSE1_tests.R`
- results CSV: `outputs/results/KSE1_mw_results.csv`, `outputs/results/KSE1_kw_results.csv`, `outputs/results/KSE1_class_summary.csv`
