# SPQ-3. Один спікер краще за парад прізвищ

## Verdict

not supported (raw P_sup=0.576-0.593, p=0.058-0.103 — borderline, does not cross p<0.05 even before adjusting for time; norm P_sup=0.54-0.55, p=0.31-0.36 — clearly not significant)

## Short answer

Posts built around a single quoted speaker (`single_speaker`) show a small directional edge over posts featuring multiple distinct quoted voices (`multiple_speakers`) in raw likes (median 342 vs 227), but the difference does not reach conventional significance at any outlier cut (p = 0.058-0.103), and the effect shrinks further and loses all significance after adjusting for the time-trend confound (likes_norm, p = 0.31-0.36). The hypothesis is not supported by this data — any advantage for single-speaker framing is too weak and too confounded with time to call it real.

## Classification

Classification required an unusually heavy manual QA pass — see Caveats for full detail.

| class | n | included in main test | definition |
|---|---:|---|---|
| single_speaker | 288 | TRUE | Post is built around ONE person whose quotes/statements are given, even with several separate remarks; other people may be named as topic/context without being quoted themselves. |
| multiple_speakers | 44 | TRUE | Post gives quotes/statements from 2+ distinct people as parallel voices (exchange, or separate quotes placed together), or announces 2+ named co-panelists together even before any quote exists. |
| other | 44 | FALSE | Journalist/interviewer asks the PAGE AUTHOR a question and the author answers in first person (author Q&A/column format); or no specific quoted speaker content at all. |

Main test: single_speaker vs multiple_speakers. Scope: full post text (not just the opening).

## Mann-Whitney U: single_speaker vs multiple_speakers

P_superiority = U_positive / (n1 × n2) = P(single_speaker > multiple_speakers)

### Raw likes

| cut | n positive | n negative | rank sum (positive) | U (positive) | U (negative) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no_cut | 288 | 44 | 48919 | 7303 | 5369 | 0.5763 | 0.1031 |
| top5_removed | 276 | 42 | 45011 | 6785 | 4807 | 0.5853 | 0.0750 |
| top10_removed | 261 | 40 | 40383 | 6192 | 4248 | 0.5931 | 0.0581 |

### likes_norm (time-trend adjusted, more reliable outcome)

| cut | n positive | n negative | rank sum (positive) | U (positive) | U (negative) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no_cut | 288 | 44 | 48490 | 6874 | 5798 | 0.5425 | 0.3647 |
| top5_removed | 276 | 42 | 44578 | 6352 | 5240 | 0.5480 | 0.3170 |
| top10_removed | 261 | 40 | 39934 | 5743 | 4697 | 0.5501 | 0.3076 |

## Kruskal-Wallis: single_speaker vs multiple_speakers (2 groups — equivalent to MW here)

### Raw likes

| cut | χ² | df | p-value |
|---|---:|---:|---:|
| no_cut | 2.659 | 1 | 0.1030 |
| top5_removed | 3.174 | 1 | 0.0748 |
| top10_removed | 3.596 | 1 | 0.0579 |

### likes_norm

| cut | χ² | df | p-value |
|---|---:|---:|---:|
| no_cut | 0.823 | 1 | 0.3643 |
| top5_removed | 1.003 | 1 | 0.3165 |
| top10_removed | 1.041 | 1 | 0.3076 |

## All groups (descriptive)

| class | n | median likes | IQR likes |
|---|---:|---:|---:|
| single_speaker | 288 | 342 | 587 |
| multiple_speakers | 44 | 227 | 454 |

## Interpretation

There is a consistent directional pattern (single-speaker posts have higher median raw likes at every outlier cut), but it never crosses the p<0.05 threshold even on raw likes, and the small p-values that do appear (0.058-0.075) are being pushed by the same kind of time-trend confound seen throughout this project: once likes are normalized by the local 180-day rolling average, the gap nearly vanishes (P_sup drops from ~0.58-0.59 to ~0.54-0.55, p rises to 0.31-0.36). This is a clear "not supported" result, not just an underpowered one — n=44 for multiple_speakers is a reasonable sample size for this kind of comparison, and the effect simply isn't there once time is accounted for.

## Caveats

- **This classification required an unusually heavy QA pass.** The first classification run (gpt-4o-mini, full-post scope) produced 87 `multiple_speakers` posts. Spot-checks found the model was systematically conflating "a person mentioned/discussed within someone else's quote or the author's own analysis" with "an independent quoted speaker" — e.g. a post entirely consisting of one person's interview would get flagged as multi-speaker just because that person's remarks mentioned Trump, Putin, or other political figures by name. The prompt was strengthened once (explicit rules + 4 new examples targeting exactly this failure), which fixed some but not all cases (dropped to 83 `multiple_speakers`, then a targeted 10-row sample still showed a 50% error rate). At the user's request, ALL 77 remaining `multiple_speakers` rows were then manually read in full and re-classified by hand where the automatic classification was wrong. This moved 33 more rows out of `multiple_speakers` (27 to `single_speaker`, 6 to `other`), landing at a final 44 `multiple_speakers` / 288 `single_speaker` / 44 `other`. This is a much heavier manual-correction footprint than any other hypothesis in this project — the underlying OpenAI classification for this specific axis (full-post speaker counting) proved unreliable enough that hand review was necessary to trust the result.
- A recurring judgment call during manual review: a NAMED interviewer (e.g. Bill Whitaker, Tucker Carlson, Sean Hannity, Simon Shuster) asking/stating something in their own labeled turn was counted as a second speaker (kept `multiple_speakers`), while an UNNAMED/generic interview-format label ("Журналіст:", "Репортер:", "Q:", "BBC:", "CNN:", an institution name) was NOT counted as an independent speaker (reclassified to `single_speaker` or `other`). This line is a reasonable reading of "parade of names" but is itself a judgment call, not a hard rule from the original hypothesis text.
- Nested reported speech (one speaker narrating what they told/heard from someone else within their own interview, e.g. Trump recounting a conversation with Putin, or Zelensky recounting what Trump told him) was treated as still belonging to the ONE interviewed speaker, not a second independent voice — except where the "other" person is given their own explicit quotation-marked rebuttal in the text (kept as multi in that one case, row with Trump/Putin WSJ interview).
- `other` (44 posts, mostly page-author Q&A with an outlet, pure event announcements, or non-interview analytical posts) was excluded from the main test.
- Data source: same population as SPQ-1/SPQ-2 (`speeches.csv`, 376 rows, not the smaller `data/spq.csv` subset), for consistency across the Speech/Interview/Q&A hypothesis series.

## Files

- classified CSV: outputs/classified/SPQ3_classified.csv (includes original OpenAI classification + hand corrections, both logged in `classification_note`)
- notebook: outputs/scripts/classify_SPQ3_openai.ipynb
- R script: outputs/scripts/SPQ3_tests.R
- results CSV: outputs/results/SPQ3_mw_raw_results.csv, SPQ3_kw_raw_results.csv, SPQ3_mw_norm_results.csv, SPQ3_kw_norm_results.csv, SPQ3_class_summary.csv
