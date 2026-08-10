# CLAUDE.md

## Purpose

Run one hypothesis at a time from `hypothesis.md` on Facebook post CSVs.

The workflow is single-agent. Do not split work across subagents unless the user explicitly asks.

Core statistical rule: **do not use t-tests**. Likes are skewed. Use **Kruskal-Wallis** and **Mann-Whitney / Wilcoxon rank-sum**.

---

## Required files

Expected project files:

```text
hypothesis.md
CLASSIFICATION_LESSONS.md
data/
outputs/classified/
outputs/scripts/
outputs/results/
```

If `CLASSIFICATION_LESSONS.md` does not exist, create it before starting.

---

## Data folder rule

The `data/` folder may contain both:

1. a large master dataset, usually `classified_posts_V3.csv`;
2. smaller category CSVs, for example:
   - `fund.csv`
   - `human_story_posts.csv`
   - `kse.csv`
   - `news.csv`
   - `pff.csv`

Not every category will have its own CSV.

If the needed category CSV exists, use it.

If it does not exist, create it from the master dataset:

1. open `data/classified_posts_V3.csv`;
2. inspect available category columns, usually `content_type`, `category`, or similar;
3. filter rows matching the category needed for the current hypothesis;
4. write the extracted category file to:

```text
data/<category_slug>.csv
```

5. use that new category CSV for classification and testing.

Do not stop only because a category CSV is missing. First try to derive it from `classified_posts_V3.csv`.

Always mention in the result Markdown whether the analysis used an existing category CSV or a category CSV derived from the master dataset.


---

## Start workflow

1. Open `hypothesis.md`.
2. Open this file, `CLAUDE.md`.
3. Open `CLASSIFICATION_LESSONS.md`.
4. Find the first hypothesis in `hypothesis.md` that is not marked done in the Progress Tracker below.
5. Work only on that hypothesis.
6. Do not move to the next hypothesis without user approval.

---

## Read lessons first

Before designing a classification schema:

1. Read relevant lessons in `CLASSIFICATION_LESSONS.md`.
2. Apply lessons only when they match the same category or the same classification problem.
3. Do not overgeneralize lessons across categories.
4. If a lesson conflicts with the current user instruction, the current user instruction wins.
5. After the user resolves ambiguous cases, write the new rule into `CLASSIFICATION_LESSONS.md`.

Lesson format:

```markdown
## <category> / <hypothesis_id>

- rule:
- applies when:
- does not apply when:
- example:
- source: user correction / user approval
```

---

## Classification workflow

### 1. Understand the hypothesis

Identify:

- category: News, Fundraising, KSE, Human Story, Speech / Interview, etc.
- input CSV;
- text column;
- likes column;
- year/date column;
- classification axis;
- positive class;
- negative class;
- likely exclusions.

If columns are unclear, inspect the CSV and state what you inferred.

### 2. Draft schema before full classification

Create a short schema with:

- `classification`;
- definition;
- examples;
- exclusions;
- ambiguous cases.

Do not force a binary if the data needs more classes.

Good labels:

```text
single_concrete_focus
broad_category_focus
multiple_or_diffuse_focus
report_first
event_report_or_meta_focus
unclear_or_no_clear_focus
```

Bad labels:

```text
good
bad
other
```

### 3. Draft the classification prompt and ask the user questions

**Do not use rule-based Python classifiers. Always use the OpenAI API.**

Before writing the final prompt:

1. Show the user the proposed schema (classes, definitions, examples, exclusions).
2. Show all major ambiguous case types you found in the data.
3. Show exactly **5 low-confidence examples** from the dataset:

```text
row_id
first_sentence
suggested_class
why_unclear
options
```

4. Ask the user focused questions about the ambiguous cases to nail down the prompt rules.

Do not continue until the user answers.

### 4. Learn from the user answer and write the prompt

After the user answers:

1. Convert the answers into explicit rules.
2. Add those rules to `CLASSIFICATION_LESSONS.md`.
3. Write the OpenAI classification prompt incorporating all rules and examples.
4. **Show the full prompt to the user and ask for approval before running anything.**

Do not run the notebook until the user explicitly approves the prompt.

### 5. Full classification via OpenAI API

Create a Jupyter notebook at:

```text
outputs/scripts/<hypothesis_id>_openai.ipynb
```

The notebook must follow the structure of `outputs/scripts/classify_NEW1_openai.ipynb`:

- Setup cell (API key, paths, model)
- Prompt cell (editable `SYSTEM_PROMPT` variable)
- Load data cell
- Classify cell (loops through rows, calls OpenAI, retries on error)
- Save cell (writes classified CSV)
- Spot-check cell (samples from each class for review)

The output CSV must go to:

```text
outputs/classified/<hypothesis_id>_classified.csv
```

Required columns:

```text
hypothesis_id
classification
classification_detail      ← the exact "so what" quote from the text, or empty
classification_confidence  ← high / medium / low
classification_note        ← one sentence explanation
first_sentence
first_two_sentences
include_in_main_test
```

Keep all original columns.

Rules:

- `classification_confidence` must be `high`, `medium`, or `low`.
- `include_in_main_test = TRUE` only for rows that directly test the hypothesis.
- Keep exclusions in the file. Do not delete rows.
- Excluded rows should have a clear classification, not vague `other`, whenever possible.

---

## Testing workflow

Create:

```text
outputs/scripts/<hypothesis_id>_tests.R
outputs/results/<hypothesis_id>_results.csv
outputs/results/<hypothesis_id>_results.md
```

The R script must:

1. Load the classified CSV.
2. Clean `likes`.
3. Ensure `year` exists. If only date exists, extract year.
4. Run:
   - no cut;
   - cut top 5% by year;
   - cut top 10% by year.
5. Use:
   - Kruskal-Wallis for 3+ groups;
   - Mann-Whitney / Wilcoxon rank-sum for planned two-group comparisons.
6. Do not use t-tests.
7. Primary outcome is raw `likes`. Do NOT transform to percentiles. Mann-Whitney already handles skewed distributions natively — pre-transformation is redundant.
8. For Mann-Whitney, report: rank sum of the positive group, U for each group, P(superiority) = U_positive / (n1 * n2), and p-value. Do NOT report medians as the main comparison statistic — the test is stochastic dominance, not a median test. Medians belong only in the descriptive "All groups" table.
9. Secondary outcome (when time-trend confound is a concern): compute `likes_norm = likes / rolling_avg_180d` where rolling_avg_180d = mean likes of all posts within +/-90 days of each post. Run the same MW/KW block on likes_norm with the same outlier cuts (cuts defined on raw likes). Report both outcome tables in the results Markdown. If the normalized test contradicts the raw test, the normalized result is more reliable for causal attribution.
10. Save results to CSV and Markdown.

---

## Result Markdown format

Create:

```text
outputs/results/<hypothesis_id>_results.md
```

Use this structure:

```markdown
# <HYPOTHESIS_ID>. <Hypothesis title>

## Verdict

confirmed / mostly confirmed / directional support / not supported / inconclusive

## Short answer

2-4 sentences.

## Classification

| class | n | included in main test | definition |
|---|---:|---|---|

## Mann-Whitney U: positive_class vs negative_class

P_superiority = U_positive / (n1 × n2) = P(positive > negative)

| cut | n positive | n negative | rank sum (positive) | U (positive) | U (negative) | P(superiority) | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|

## Kruskal-Wallis: all main-test classes

| cut | χ² | df | p-value |
|---|---:|---:|---:|

## All groups (descriptive)

| class | n | median likes | IQR likes |
|---|---:|---:|---:|

## Interpretation

Concrete interpretation. No padding.

## Caveats

Sample size, ambiguous classification, exclusions, and outliers.

## Files

- classified CSV:
- R script:
- results CSV:
```

---

## Approval gate

After classification, testing, and result writing, ask:

```text
Approve this classification and result?
If yes, I will mark the hypothesis done in CLAUDE.md.
Then I will ask before moving to the next hypothesis.
```

Do not mark done before approval.

Do not move to the next hypothesis before approval.

---

## Marking done

After explicit approval, add:

```markdown
- [x] <HYPOTHESIS_ID>. <title>
  - verdict:
  - result file:
  - approved by user: yes
```

Then ask whether to continue.

---

## Progress Tracker

- [x] NEW-1. Перші два речення мають дати наслідок або суперечність, не голий факт і не attribution.
  - verdict: confirmed
  - result file: outputs/results/NEW1_results.md
  - approved by user: yes

- [x] NEW-2. Хук краще починати з активного дієслова: передала, вдарили, знищили.
  - verdict: not supported (active_completed leads at 53.6 pct, but active_ongoing drags the group down; active vs not_active p=0.38)
  - result file: outputs/results/NEW2_results.md
  - approved by user: yes

- [x] HST-1. Починати з незворотної події в житті людини, не з біографії.
  - verdict: confirmed (event_or_scene +22 pct points vs bio_or_intro, p=0.006; raw likes 3.6× higher)
  - result file: outputs/results/HST1_results.md
  - approved by user: yes

- [x] HST-2. Не ім'я першим. Спочатку stake/роль/дія, потім ім'я.
  - verdict: not supported (54.8 vs 54.0 pct, p=0.72; raw likes gap is year-effect artefact; n=30 name_first is small)
  - result file: outputs/results/HST2_results.md
  - approved by user: yes
  - note: outcome conflict documented — raw likes gives p=0.026 (sig) but pct gives p=0.72 (n.s.); verdict based on year-adjusted test

- [x] HST-3. Одна історія — один герой і одна дуга.
  - verdict: not supported (P_sup=0.525, p=0.71; anthology n=20 very small)
  - result file: outputs/results/HST3_results.md
  - approved by user: yes

- [x] FND-1. Перший рядок має показати вже створену цінність або точний дефіцит.
  - verdict: directional support (P_sup=0.576, p=0.29; underpowered, n=42 vs 27)
  - result file: outputs/results/FND1_results.md
  - approved by user: yes

- [x] FND-2. Чому це важливо має бути до CTA.
  - verdict: not supported (P_sup=0.527, p=0.78; why_first n=11 only — severely underpowered)
  - result file: outputs/results/FND2_results.md
  - approved by user: yes

- [x] FND-3. Один матеріальний або людський фокус кращий за загальну категорію.
  - verdict: not supported (P_sup=0.513, p=0.88; concrete_focus n=19 only — underpowered)
  - result file: outputs/results/FND3_results.md
  - approved by user: yes

- [x] KSE-1. KSE має бути відповіддю на суспільну проблему, не внутрішнім credential.
  - verdict: not supported — reversed (P_sup=0.402, p=0.006; credential_first significantly wins)
  - result file: outputs/results/KSE1_results.md
  - approved by user: yes

- [x] KSE-2. Освітній/product post має давати result, benchmark і next step.
  - verdict: confirmed (P_sup=0.649, p=0.0009; with_evidence median 222 vs announcement_only 132)
  - result file: outputs/results/KSE2_results.md
  - approved by user: yes

- [x] RES-1. Починати з головного числа і наслідку, не з назви звіту.
  - verdict: directional support — not confirmed after normalization (raw P_sup=0.630 p=0.023; norm P_sup=0.566 p=0.245 — signal is temporal confound)
  - result file: outputs/results/RES1_results.md
  - approved by user: yes

- [x] RES-2. Порівняльні числа мають вести до політичного або управлінського вибору.
  - verdict: not supported (P_sup=0.495 raw / 0.472 norm, p≈0.96 / 0.75; comparative_with_decision n=13 severely underpowered)
  - result file: outputs/results/RES2_results.md
  - approved by user: yes

- [x] SPQ-1. Витягнути одну головну тезу і зробити її headline.
  - verdict: directional support — not confirmed after normalization (raw P_sup=0.648 p=0.0003; norm P_sup=0.517 p=0.68 — signal is temporal confound)
  - result file: outputs/results/SPQ1_results.md
  - approved by user: yes

- [x] SPQ-2. Відкривати найсильнішим числом або фразою, не учасниками/форматом.
  - verdict: directional support — not confirmed after normalization (reused SPQ-1 result, no new classification run — axis overlapped heavily with SPQ-1)
  - result file: outputs/results/SPQ2_results.md
  - approved by user: yes

- [x] SPQ-3. Один спікер краще за парад прізвищ.
  - verdict: not supported (raw P_sup=0.58-0.59, p=0.058-0.103; norm P_sup=0.54-0.55, p=0.31-0.36; required heavy manual QA — 39/87 multiple_speakers rows hand-corrected)
  - result file: outputs/results/SPQ3_results.md
  - approved by user: yes

- [x] PRF-1. "Крутий/геніальний" замінити доказом і сценою.
  - verdict: not supported (raw P_sup=0.51-0.54, p=0.66-0.90 — no effect; norm P_sup=0.31-0.33, p=0.052-0.083 — marginal, reversed direction, n=13 bare_evaluation underpowered)
  - result file: outputs/results/PRF1_results.md
  - approved by user: yes

- [x] INV-1. Лід має назвати виконавця, жертву і дію.
  - verdict: directional support — not confirmed after normalization (raw P_sup=0.72 p=0.048-0.086; norm P_sup=0.36-0.42 p=0.23-0.47 — reversed direction, n=9 broad_or_generic underpowered)
  - result file: outputs/results/INV1_results.md
  - approved by user: yes