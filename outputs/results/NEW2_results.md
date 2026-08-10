# NEW-2. Active verb opener vs passive/other opener

## Verdict

not supported

## Short answer

Grouping all active verb forms together (completed + ongoing + future) versus passive/other produces no significant difference: P(active > not_active) = 0.516 on year-adjusted percentile rank, p = 0.38. The signal is masked by `active_ongoing`: present-tense verbs like "планує", "розглядає", "готується" perform no better than non-active openers and pull the active group's stochastic advantage down. The only class that consistently leads is `active_completed` at median pct 53.6.

## Classification

| class | n | included in main test | definition |
|---|---:|:---:|---|
| active_completed | 393 | yes | Past tense active verb + identifiable actor. Action is done: знищили, передала, підписав. |
| active_ongoing | 415 | yes | Present tense active verb + identifiable actor. Includes both high-energy (руйнує) and tentative (планує, розглядає). |
| active_future | 76 | yes | Future tense active verb + identifiable actor: зробить, робитиме. |
| passive | 15 | yes | Passive form, no acting subject: підписано, знищено, відбувається. |
| other_opener | 318 | yes | No clear action: existence negation, modal obligation, noun phrase, question. |
| excluded_wrong_category | 51 | no | Post is not a news post (speeches, fundraising). |

Source: existing `data/news.csv` (1,217 posts after exclusions).  
Classification method: OpenAI `gpt-4o-mini`, temperature 0, grammatical form classification.

## Main comparison

`active` (completed + ongoing + future) vs `not_active` (passive + other_opener) — Mann-Whitney U  
P_superiority = P(active > not_active); 0.50 = no effect, 1.0 = active always higher

### Primary outcome: pct_likes_year

| cut | n active | n not_active | rank sum (active) | U (active) | U (not_active) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no cut | 884 | 333 | 543,184 | 152,014 | 142,358 | 0.516 | 0.3772 |
| top 5% removed | 835 | 320 | 484,957 | 135,927 | 131,273 | 0.509 | 0.6465 |
| top 10% removed | 796 | 302 | 440,960 | 123,754 | 116,638 | 0.515 | 0.4483 |

### Secondary outcome: raw likes

| cut | n active | n not_active | rank sum (active) | U (active) | U (not_active) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no cut | 884 | 333 | 547,141 | 155,971 | 138,401 | 0.530 | 0.1080 |
| top 5% removed | 835 | 320 | 488,628 | 139,598 | 127,602 | 0.522 | 0.2372 |
| top 10% removed | 796 | 302 | 444,002 | 126,796 | 113,596 | 0.528 | 0.1596 |

Kruskal-Wallis across all 5 classes: p = 0.33 (no cut), p = 0.33 (top 5%), p = 0.14 (top 10%). Not significant.

## All groups (descriptive)

| class | n | median likes | median pct_likes_year | IQR pct_likes_year |
|---|---:|---:|---:|---:|
| active_completed | 393 | 303 | 53.6 | 48.0 |
| active_future | 76 | 275 | 49.9 | 54.2 |
| other_opener | 318 | 262 | 49.4 | 47.2 |
| active_ongoing | 415 | 271 | 47.3 | 50.7 |
| passive | 15 | 146 | 31.8 | 43.9 |

## Interpretation

The hypothesis that "active verb opener → more likes" is not supported when active is defined to include all three tenses. P(active > not_active) = 0.516 — barely above the chance level of 0.50 — and the result is not significant in any cut.

The reason: `active_ongoing` (n=415, the largest single class) scores at the 47th pct percentile — below `other_opener` (49th pct). Present-tense tentative verbs like "планує", "розглядає", "готується" contribute most posts to `active_ongoing` and they perform no better than no-action openers, pulling the aggregate active stochastic advantage to near zero.

The real pattern is narrower: `active_completed` — past-tense verbs describing a finished action — is the only class meaningfully above the sample median (53.6 pct). This aligns with the hypothesis as originally written ("передала, вдарили, знищили") but those specific examples are all past-tense. A refined hypothesis — "completed past action > everything else" — would be worth testing separately.

`passive` trails at 31.8 pct but n=15 is too small to conclude anything.

## Caveats

- **active_ongoing conflates two verb types.** High-energy present verbs (руйнує, знищує) may perform differently from tentative ones (планує, розглядає). The current classification does not distinguish them.
- **Small passive group.** n=15 passive posts — the low median is suggestive but not reliable.
- **Hypothesis requires refinement.** The practical finding is that `active_completed` leads. A direct test of past-perfective vs everything else was not the stated hypothesis but may be the actionable one.

## Files

- classified CSV: `outputs/classified/NEW2_classified.csv`
- R script: `outputs/scripts/NEW2_tests.R`
- results CSV: `outputs/results/NEW2_mw_results.csv`, `outputs/results/NEW2_kw_results.csv`, `outputs/results/NEW2_class_summary.csv`
