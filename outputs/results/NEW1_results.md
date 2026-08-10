# NEW-1. Consequence or contradiction in the first two sentences

## Verdict

confirmed

## Short answer

Posts whose first two sentences explicitly answer "so what?" beat a random bare-fact post 55% of the time (P_superiority = 0.55, p = 0.0029 no cut; strengthens to p = 0.0001 after removing the top 5% of outliers). The effect is consistent across all three cuts and both outcomes, ruling out a viral-outlier artefact.

## Classification

| class | n | included in main test | definition |
|---|---:|:---:|---|
| consequence_or_contradiction | 392 | yes | First two sentences make the significance EXPLICIT — the "so what" is written in the text, not inferred. Includes: short explicit evaluation as s2, stated implication ("означає"), explicit risk ("може залишитися без"), escalation stats ("рекордні", "у N разів"), stated evaluation + beneficiary ("небезпечне для нас"), explicit reframe ("Справжній конфлікт не X, а Y") |
| bare_fact_or_attribution | 869 | yes | First two sentences only report what happened or what someone said. Reader must figure out significance themselves. Includes all attribution formats, event announcements, uncontextualised statistics, rhetorical questions without answers |
| excluded_wrong_category | 7 | no | Posts not belonging to the News category (speeches, fundraising, personal updates) |

Source: existing `data/news.csv` (1,268 posts with valid likes).  
Classification method: OpenAI `gpt-4o-mini`, temperature 0, with explicit prompt and "so-what quote" output field.

## Main comparison

`consequence_or_contradiction` vs `bare_fact_or_attribution` — Mann-Whitney U  
P_superiority = P(consequence > bare_fact); 0.50 = no effect, 1.0 = consequence always higher

### Primary outcome: pct_likes_year

| cut | n consequence | n bare_fact | rank sum (consequence) | U (consequence) | U (bare_fact) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no cut | 392 | 869 | 265,196 | 188,168 | 152,480 | 0.552 | 0.0029 |
| top 5% removed | 378 | 819 | 247,957 | 176,326 | 133,256 | 0.570 | 0.0001 |
| top 10% removed | 351 | 785 | 216,371 | 154,595 | 120,940 | 0.561 | 0.0010 |

### Secondary outcome: raw likes

| cut | n consequence | n bare_fact | rank sum (consequence) | U (consequence) | U (bare_fact) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no cut | 392 | 869 | 265,748 | 188,720 | 151,928 | 0.554 | 0.0021 |
| top 5% removed | 378 | 819 | 247,779 | 176,148 | 133,434 | 0.569 | 0.0001 |
| top 10% removed | 351 | 785 | 215,693 | 153,917 | 121,618 | 0.559 | 0.0016 |

## All groups (descriptive)

| class | n | median likes | median pct_likes_year | IQR pct_likes_year |
|---|---:|---:|---:|---:|
| consequence_or_contradiction | 392 | 339 | 56.6 | 45.7 |
| bare_fact_or_attribution | 869 | 247 | 46.8 | 50.7 |
| excluded_wrong_category | 7 | 322 | 48.5 | 45.5 |

## Interpretation

A consequence opener is stochastically dominant over a bare-fact opener: P(consequence > bare_fact) = 0.55 on year-adjusted percentile rank, p = 0.0029. The effect strengthens after outlier removal (P_sup = 0.57, p = 0.0001 at top-5% cut), confirming the gap is not driven by a few viral posts in the consequence group.

Both outcomes tell the same story — pct_likes_year and raw likes give nearly identical U statistics — which rules out a year-composition confound.

The ~31% share of posts using a consequence opener (392/1,261) suggests this is a common but not dominant style on this page, and there is room to increase it.

## Caveats

- **Observational.** The gap may partly reflect topic salience: posts about dramatic developments (which naturally lend themselves to consequence framing) may attract more engagement independent of the hook. A randomised experiment would be needed to establish causality.
- **Single page.** Results apply to this author's Facebook audience and may not generalise.
- **Classifier.** GPT-4o-mini classification at temperature 0 is consistent but not perfect. Borderline cases (e.g. evaluative second sentences that identify context rather than consequence) may be misclassified in either direction.
- **Year 2026.** A small number of 2026 posts are included; their yearly percentiles are computed from few observations.

## Files

- classified CSV: `outputs/classified/NEW1_classified.csv`
- R script: `outputs/scripts/NEW1_tests.R`
- results CSV: `outputs/results/NEW1_results.csv`
- classification notebook: `outputs/scripts/classify_NEW1_openai.ipynb`
