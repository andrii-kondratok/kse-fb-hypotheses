# HST-1. Irreversible event or scene opener vs biography/intro

## Verdict

confirmed

## Short answer

Posts opening with an irreversible event or vivid scene beat a random bio/intro post 62% of the time on year-adjusted percentile rank (P_superiority = 0.618, p = 0.006). On raw likes the effect is even stronger (P_sup = 0.678, p < 0.0001). The effect weakens after removing the top 10% of outliers — suggesting viral posts in the event/scene group contribute — but the direction holds throughout.

## Classification

| class | n | included in main test | definition |
|---|---:|:---:|---|
| irreversible_event | 106 | yes | First sentence states a specific, irreversible event in a person's life: death, injury, capture, displacement, arrest. Must be concrete; "walked through the city" or "lived in Kyiv" do not count. |
| scene | 27 | yes | First sentence places the reader inside a specific vivid moment — sensory, physical, immediate — without necessarily stating the outcome. Torture, rubble, a specific physical act. |
| bio_or_intro | 70 | yes | First sentence introduces who the person is: name, role, background, age, nationality. The person is being presented, not shown in action. |
| dialogue | — | no | Excluded from main test. |
| observation_or_reflection | — | no | Excluded from main test. |
| other | — | no | Excluded from main test. |

Source: derived from `data/classified_posts_V3.csv` (203 Human Story posts with valid likes in the main test), filtered by `content_type == 'Human Story'`.  
Classification method: OpenAI `gpt-4o-mini`, temperature 0, first sentence only.

## Main comparison

`event_or_scene` (irreversible_event + scene) vs `bio_or_intro` — Mann-Whitney U  
P_superiority = P(event_or_scene > bio_or_intro); 0.50 = no effect, 1.0 = event_or_scene always higher

### Primary outcome: pct_likes_year

| cut | n event_or_scene | n bio_or_intro | rank sum (event_or_scene) | U (event_or_scene) | U (bio_or_intro) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no cut | 133 | 70 | 14,664 | 5,754 | 3,556 | 0.618 | 0.0058 |
| top 5% removed | 122 | 68 | 12,494 | 4,992 | 3,304 | 0.602 | 0.0204 |
| top 10% removed | 109 | 67 | 10,110 | 4,114 | 3,188 | 0.563 | 0.1588 |

### Secondary outcome: raw likes

| cut | n event_or_scene | n bio_or_intro | rank sum (event_or_scene) | U (event_or_scene) | U (bio_or_intro) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no cut | 133 | 70 | 15,224 | 6,312 | 2,998 | 0.678 | <0.0001 |
| top 5% removed | 122 | 68 | 12,936 | 5,432 | 2,864 | 0.655 | 0.0004 |
| top 10% removed | 109 | 67 | 10,572 | 4,576 | 2,726 | 0.627 | 0.0049 |

Kruskal-Wallis across irreversible_event / scene / bio_or_intro:  
pct_likes_year: p = 0.021 (no cut), p = 0.063 (top 5%), p = 0.352 (top 10%).  
Raw likes: p = 0.0002 (no cut), p = 0.0019 (top 5%), p = 0.019 (top 10%).

## All groups (descriptive)

| class | n | median likes | median pct_likes_year | IQR pct_likes_year |
|---|---:|---:|---:|---:|
| scene | 27 | 1,447 | 67.5 | 47.3 |
| irreversible_event | 106 | 1,241 | 64.2 | 50.4 |
| bio_or_intro | 70 | 354 | 42.8 | 44.5 |

## Interpretation

Opening with an irreversible event or vivid scene is stochastically dominant over a bio/intro opener: P(event_or_scene > bio_or_intro) = 0.618, p = 0.006. The effect is robust on raw likes (P_sup = 0.678) but attenuates toward non-significance after removing the top 10% of outliers on the primary outcome (p = 0.16), indicating that high-performing viral posts in the event/scene group carry part of the signal.

Scene posts (n=27) show descriptively higher medians than irreversible_event posts (1,447 vs 1,241 raw likes; 67.5 vs 64.2 pct), consistent with the idea that sensory immediacy adds extra pull, but n=27 is too small to test this sub-difference reliably.

This is the largest effect found so far across all hypotheses tested.

## Caveats

- **Outlier sensitivity.** The pct_likes_year result drops to p = 0.16 after removing the top 10%. The effect is real but partly driven by high-viral event/scene posts.
- **Small scene group.** n=27 — cannot reliably separate scene from irreversible_event.
- **Observational.** Irreversible events (deaths, captures) may attract engagement because of topic salience, not framing. A matched test holding topic constant would be needed to isolate the hook effect.
- **Exclusions.** Dialogue and observation/reflection posts were excluded from the main test; their inclusion would dilute the event_or_scene group.

## Files

- classified CSV: `outputs/classified/HST1_classified.csv`
- R script: `outputs/scripts/HST1_tests.R`
- results CSV: `outputs/results/HST1_mw_results.csv`, `outputs/results/HST1_kw_results.csv`, `outputs/results/HST1_class_summary.csv`
