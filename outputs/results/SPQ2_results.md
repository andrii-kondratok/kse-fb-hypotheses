# SPQ-2. Відкривати найсильнішим числом або фразою, не учасниками/форматом

## Verdict

directional support — not confirmed after normalization (reused from SPQ-1, no new classification run)

## Short answer

SPQ-2 asks essentially the same question already tested in SPQ-1: does the post open with a strong, concrete hook (a number or specific claim) rather than with who's-speaking/event-format framing? After drafting the SPQ-2 schema (`number_or_phrase_first` vs `participants_or_format_first`) it became clear the axis overlaps heavily with SPQ-1's `single_thesis` vs `format_or_participant_first` classes — same underlying construct, only a narrower scope (first sentence vs first 2 sentences) and a stricter rule for attribution-verb/named-outlet openers. Per user decision, this hypothesis was **not re-classified from scratch**; it is answered by reusing the SPQ-1 result. Conclusion carries over: raw likes favor the concrete-hook opener significantly, but the effect disappears after normalizing for the time trend — so the result is directional, not confirmed.

## Classification (reused from SPQ-1 — see [SPQ1_results.md](SPQ1_results.md))

| SPQ-2 concept | mapped SPQ-1 class | n | included in main test |
|---|---|---:|---|
| number_or_phrase_first | single_thesis | 292 | TRUE |
| participants_or_format_first | format_or_participant_first | 60 | TRUE |
| (not directly tested) | diplomatic_or_vague | 5 | TRUE (in SPQ-1's 3-way test only) |
| excluded | announcement + other | 19 | FALSE |

No new OpenAI classification was run for SPQ-2. `data/spq.csv` (341 rows, a subset of `speeches.csv`) was inspected during schema drafting but not used for a full run — see Caveats.

## Mann-Whitney U: number_or_phrase_first vs participants_or_format_first (= SPQ-1's single_thesis vs format_or_participant_first)

P_superiority = U_positive / (n1 × n2) = P(number_or_phrase_first > participants_or_format_first)

| cut | n positive | n negative | rank sum (positive) | U (positive) | U (negative) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| no_cut | 292 | 60 | 54130 | 11352 | 6168 | 0.6479 | 0.0003 |
| top5_removed | 279 | 58 | 49642 | 10582 | 5600 | 0.6539 | 0.0002 |
| top10_removed | 262 | 57 | 43974 | 9522 | 5412 | 0.6376 | 0.0011 |

likes_norm (time-trend adjusted, more reliable outcome): P_sup = 0.517 / 0.512 / 0.489, p = 0.68 / 0.77 / 0.79 across the three cuts (no significant difference) — see SPQ1_results.md for the full table.

## Kruskal-Wallis: all main-test classes

Reused from SPQ-1's 3-way test (single_thesis / format_or_participant_first / diplomatic_or_vague): raw likes χ²=15.79–16.05, p≈0.0003–0.0018 (significant); likes_norm χ²=0.57–1.18, p≈0.55–0.75 (not significant). See SPQ1_results.md.

## All groups (descriptive)

| class | n | median likes | IQR likes |
|---|---:|---:|---:|
| single_thesis (≈ number_or_phrase_first) | 292 | 348 | 609 |
| format_or_participant_first (≈ participants_or_format_first) | 60 | 182 | 279 |
| diplomatic_or_vague | 5 | 169 | 30 |

## Interpretation

Same conclusion as SPQ-1: the raw-likes gap between concrete-hook openers and format/participant-first openers is large and significant, but it collapses once the time-trend confound is removed. Since SPQ-2's axis is a narrower-scope variant of the same distinction (first sentence only, plus a stricter rule that attribution-verb + named-outlet framing counts as format-first even when a claim follows in the same sentence), there is no reason to expect a materially different result from a full reclassification — the two hypotheses are measuring the same underlying behavior.

## Caveats

- **This is not a fresh test.** No OpenAI classification was run against the SPQ-2-specific prompt (number_or_phrase_first / participants_or_format_first / other). The SPQ-2-specific rules — especially the attribution-verb rule (e.g. row 238: "Зеленський каже в інтерв'ю для Fox News, що..." → participants_or_format_first under SPQ-2's stricter rule) — were never applied at scale. Some posts SPQ-1 classified as `single_thesis` might reclassify as `participants_or_format_first` under SPQ-2's stricter rule, which would shift the group sizes and could change the magnitude (though the raw-vs-normalized contradiction pattern would likely persist).
- `data/spq.csv` (341 rows) is missing 35 rows present in `speeches.csv` (376 rows, the file actually used by the approved SPQ-1 run); this reuse is based on `speeches.csv`.
- If this reuse is later judged insufficient, a full SPQ-2 classification can still be run using the prompt already approved in this session (see chat history) — no additional schema design would be needed.

## Files

- No new classified CSV or R script — result derived from SPQ-1 outputs:
  - classified CSV: outputs/classified/SPQ1_classified.csv
  - R script: outputs/scripts/SPQ1_tests.R
  - results: outputs/results/SPQ1_results.md, SPQ1_mw_raw_results.csv, SPQ1_kw_raw_results.csv, SPQ1_mw_norm_results.csv, SPQ1_kw_norm_results.csv, SPQ1_class_summary.csv
