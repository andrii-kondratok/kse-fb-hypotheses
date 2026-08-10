# FND-2. Чому це важливо має бути до CTA

## Verdict

not supported

## Short answer

Posts opening with stakes or urgency context before the donation ask ("why_first") show no stochastic advantage over posts leading with logistics: P(why_first > logistics_or_recap_first) = 0.527, p = 0.78. Descriptively, why_first posts have a *lower* median (184 likes) than logistics_or_recap_first (197 likes), reversing the expected direction. The critical limitation is sample size: only 11 of 131 fundraising posts used a why_first opener — KSE almost always leads with logistics or institution statements. The n=11 group is far too small to draw any conclusion, even if a real effect exists.

## Classification

| class | n | included in main test | definition |
|---|---:|:---:|---|
| logistics_or_recap_first | 63 | yes | Post opens with institution action, item list, amount needed, delivery update, or generic ask — before stating any why. |
| why_first | 11 | yes | Post opens with stakes, urgency context, or war situation BEFORE the donation ask or institution announcement. |
| other | 57 | no | Thank-you notes, result announcements with no new ask, event recaps with no new fundraising call. |

Source: existing `data/fund.csv` (131 posts, all with valid likes).  
Classification method: OpenAI `gpt-4o-mini`, temperature 0, first 1–2 sentences.

## Mann-Whitney U: why_first vs logistics_or_recap_first

P_superiority = U_why_first / (n1 × n2) = P(why_first > logistics_or_recap_first)

| cut | n why_first | n logistics_or_recap_first | rank sum (why_first) | U (why_first) | U (logistics_or_recap_first) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no cut | 11 | 63 | 431 | 365 | 328 | 0.527 | 0.7845 |
| top 5% removed | 11 | 62 | 429 | 363 | 319 | 0.532 | 0.7402 |
| top 10% removed | 10 | 58 | 352 | 297 | 283 | 0.512 | 0.9104 |

## Kruskal-Wallis: why_first vs logistics_or_recap_first

| cut | χ² | df | p-value |
|---|---:|---:|---:|
| no cut | 0.079 | 1 | 0.7786 |
| top 5% removed | 0.115 | 1 | 0.7344 |
| top 10% removed | 0.015 | 1 | 0.9035 |

## All groups (descriptive)

| class | n | median likes | IQR likes |
|---|---:|---:|---:|
| other | 57 | 216 | 212 |
| logistics_or_recap_first | 63 | 197 | 196 |
| why_first | 11 | 184 | 278 |

## Interpretation

The hypothesis is not supported. P(superiority) = 0.527 across all outlier cuts — essentially at the 0.50 chance level, with p = 0.78. KW confirms no detectable effect (χ² = 0.079, p = 0.78).

The descriptive pattern runs against the hypothesis: why_first posts have a slightly *lower* median (184) than logistics_or_recap_first (197). This is not significant, but there is no directional support either.

The fundamental constraint is that KSE's fundraising style almost never uses a why_first opener. Only 11 of 131 posts (8%) established stakes before the ask. The fund.csv dataset simply lacks enough why_first examples to test this hypothesis meaningfully.

## Caveats

- **Severely underpowered.** n=11 vs n=63 — to detect a P_sup of 0.60 with 80% power requires roughly n=60 per group. The positive group is 5× too small.
- **No why_first posts available.** KSE's communication style consistently leads with logistics, institution name, or item list. The why_first class cannot be adequately tested on this dataset without additional posts.
- **Direction is reversed.** Even the descriptive median runs against the hypothesis (184 vs 197). This may be noise given n=11, but it offers no support for the hypothesis even directionally.
- **other class outperforms both.** The `other` class (result announcements, thank-you posts) has the highest median at 216. This may reflect that milestone posts ("$11.8M raised!") generate peak engagement, pulling the median up.

## Files

- classified CSV: `outputs/classified/FND2_classified.csv`
- R script: `outputs/scripts/FND2_tests.R`
- results CSV: `outputs/results/FND2_mw_results.csv`, `outputs/results/FND2_kw_results.csv`, `outputs/results/FND2_class_summary.csv`
