# HST-3. One hero, one arc vs anthology of multiple people

## Verdict

not supported

## Short answer

Posts with a single main character and one arc show no advantage over anthology posts that introduce multiple distinct people. P(single_arc > anthology) = 0.525 on year-adjusted percentile rank — essentially a coin flip — with p=0.71. The anthology group is very small (n=20), but the point estimate gives no directional signal.

## Classification

| class | n | included in main test | definition |
|---|---:|:---:|---|
| single_arc | 223 | yes | One main character whose story is the focus. Secondary characters allowed; a representative person standing for a group counts as single_arc. |
| anthology | 20 | yes | Multiple distinct people presented as parallel actors or parallel stories, even within the same event type. |
| no_arc | 69 | no | No specific person or protagonist; situation, place, or institution is the subject. |

Source: derived from `data/classified_posts_V3.csv` (312 Human Story posts), filtered by `content_type == 'Human Story'`.  
Classification method: OpenAI `gpt-4o-mini`, temperature 0, first 3 sentences.

## Main comparison

`single_arc` vs `anthology` — Mann-Whitney U  
P_superiority = P(single_arc > anthology); 0.50 = no effect, 1.0 = single_arc always higher

### Primary outcome: pct_likes_year

| cut | n single_arc | n anthology | rank sum (single_arc) | U (single_arc) | U (anthology) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no cut | 222 | 20 | 27,084 | 2,331 | 2,109 | 0.525 | 0.7125 |
| top 5% removed | 211 | 20 | 24,477 | 2,111 | 2,109 | 0.500 | 0.9986 |
| top 10% removed | 199 | 18 | 21,776 | 1,876 | 1,706 | 0.524 | 0.7405 |

### Secondary outcome: raw likes

| cut | n single_arc | n anthology | rank sum (single_arc) | U (single_arc) | U (anthology) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no cut | 222 | 20 | 27,272 | 2,519 | 1,921 | 0.567 | 0.3195 |
| top 5% removed | 211 | 20 | 24,686 | 2,320 | 1,900 | 0.550 | 0.4633 |
| top 10% removed | 199 | 18 | 21,992 | 2,092 | 1,490 | 0.584 | 0.2388 |

## All groups (descriptive)

| class | n | median likes | median pct_likes_year | IQR pct_likes_year |
|---|---:|---:|---:|---:|
| anthology | 20 | 470 | 55.6 | 45.5 |
| single_arc | 222 | 657 | 54.8 | 46.9 |
| no_arc | 69 | 255 | 31.2 | 47.3 |

## Interpretation

The stochastic dominance test shows no effect: P(single_arc > anthology) = 0.525 on year-adjusted percentile rank, indistinguishable from chance (0.50). None of the three cuts move the p-value below 0.71 on the primary outcome.

The raw likes outcome shows a slightly larger stochastic advantage for single_arc (P=0.567), but this is not significant (p=0.32) and may reflect that single_arc posts are more common in recent years when raw like counts are higher.

The much larger effect in HST-1 (+22 pct points for event/scene vs bio opener) suggests that the type of opening moment drives engagement — not how many people appear in the post.

## Caveats

- **Very small anthology group.** n=20 gives low statistical power. Effects smaller than ~10 pct points in P(superiority) would not be detectable.
- **Classification boundary.** The line between single_arc (one main character with secondary actors) and anthology (multiple parallel actors) is inherently fuzzy. A representative individual standing for a group was classified single_arc, which may compress the real distinction.
- **Overlap with HST-1.** Both single_arc and anthology posts may open with irreversible events; HST-1's signal would be present in both groups and suppress any HST-3 difference.

## Files

- classified CSV: `outputs/classified/HST3_classified.csv`
- R script: `outputs/scripts/HST3_tests.R`
- results CSV: `outputs/results/HST3_mw_results.csv`, `outputs/results/HST3_class_summary.csv`
