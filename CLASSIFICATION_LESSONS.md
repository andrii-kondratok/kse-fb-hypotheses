# CLASSIFICATION_LESSONS.md

Purpose: store user-approved classification rules so the agent does not repeat the same mistakes.

Rules:

- Add only lessons based on explicit user corrections or approvals.
- Keep lessons concrete.
- Do not overgeneralize across categories.
- Current user instruction always overrides older lessons.
- Prefer examples from actual posts.
- Keep this file short. If it grows, move old detailed examples into `outputs/lessons/archive.md`.

Template:

```markdown
## <category> / <hypothesis_id>

- rule:
- applies when:
- does not apply when:
- example:
- source: user correction / user approval
```

## Global lessons

No global lessons yet.

---

## Investigation article / INV-1

### Schema — named perpetrator vs broad/generic claim (full post, not just the lead)

- `named_face` — Post identifies a SPECIFIC perpetrator: a named individual, a named company/organization, or a specific state/country name used as the actor (e.g. "Росія", "ГРУ", "Кремль") — NOT a generic collective-people noun (see below). This is the primary/deciding criterion. A specifically named/individuated victim (a named person) strengthens the case but is not required on its own if the perpetrator is already specific.
- `broad_or_generic` — Perpetrator is referred to only via a generic collective-people noun ("росіяни", "окупанти", "вони", "російські військові" as an undifferentiated mass) or is absent entirely (e.g. a weapon/object is the grammatical subject with no named actor behind it), even if the post has vivid concrete scene details or a specifically named victim.
- `other` — Doesn't fit (not an investigation/exposé claim at all).
- Main test: named_face vs broad_or_generic. `other` excluded.
- **Scope: FULL POST TEXT, not just the lead/first sentence** — even though the hypothesis text says "лід", the user decided to score by the whole post (case 3: Bucha lead is broad, but the full post names 13 perpetrators from the Times investigation → named_face for the whole post).
- source: user approval

### "Росія" (the country/state) counts as a specific named perpetrator; "росіяни" (the people) does NOT

- rule: "Росія" is a specific proper-noun state name — there is only one Russia, so naming it as the actor counts as specific/named. "росіяни" refers to an unspecified, uncountable mass of people and does NOT count as specific, even though both terms superficially "name" the same country.
- example 5: "Росія запустила онлайн-каталог, де 'продає' викрадених українських дітей. На сайті 294 анкети..." → named_face (Росія = specific state actor), even though the victims (children) are a generic, unnamed group.
- contrast (case 2): "Росіяни вже понад два роки тримають українську журналістку Анастасію Глуховську в полоні." → broad_or_generic (перпетратор "росіяни" is generic), DESPITE the victim being individually named (Hlukhovska). A named victim does not rescue a generic-collective perpetrator.
- source: user answer (cases 2, 5)

### A named/individuated victim alone, without a specific perpetrator, is NOT enough

- rule: If the perpetrator stays a generic collective noun or is absent (e.g. a weapon is the subject, not a named actor), the post is broad_or_generic even if the victim is a specifically named or individuated person.
- example 1: "15-річна Яна прокинулася під завалами в Києві. Балістична ракета КН-23 влучила в її будинок..." → broad_or_generic (victim Yana is named/specific, but no named perpetrator/actor is stated — the missile itself is generic, not an actor)
- source: user answer (case 1)

### Vivid concrete scene details do NOT substitute for a named perpetrator

- rule: Specific, vivid scene details (golden bathroom, bags of cash, wiretap transcripts) do not by themselves make a post named_face if no specific perpetrator (named individual/company/state) is identified.
- example 4: "FT пише про найбільший корупційний скандал в Україні... Обшуки в елітних квартирах із золотою вбиральнею, сумки з готівкою..." → broad_or_generic (vivid scene, but no specific individual/company named as the perpetrator in what's shown)
- source: user answer (case 4)

### Scope is the full post, not just the lead

- rule: Even though the hypothesis wording emphasizes "лід" (the lead), classify using the FULL POST TEXT — a broad opening sentence followed by specific named perpetrators later in the post still counts as named_face.
- example 3: "У березні 2022-го російські війська за 29 днів вбили в Бучі понад 500 цивільних... На Times вийшло розслідування... 13 російських виродків, які віддавали накази. Вперше ми дізнались імена всіх ко[мандирів]" → named_face (scored on the whole post, which names 13 specific perpetrators from the Times investigation, even though the opening sentence alone is broad)
- source: user answer (case 3)

---

## Person Profile / PRF-1

### Schema — evidence/scene vs bare evaluation (full post)

- `evidence_or_scene` — Post's evaluative claim about the person (positive or negative) is anchored in a concrete achievement, specific fact, number, or vivid scene/moment that specifically demonstrates the claimed quality. Evidence does NOT need to be introduced only after a bare adjective — a post can lead straight with the concrete achievement/fact with no evaluative adjective at all and still count here.
- `bare_evaluation` — Post makes an evaluative claim/label about the person (“геніальний”, “крутий”, “суперлюдина”, “бабушка корупції”, “всі її люблять”) where the surrounding text does NOT specifically back that exact claim. Generic biographical facts (dates, job titles, institutional description, “ми пишаємось”) placed nearby do NOT count as evidence unless they specifically demonstrate the claimed quality. Vague abstract description (“йде проти системи, яка покрилась метастазами”) without a concrete specific fact/action also stays bare.
- `other` — Post makes no personal evaluative claim about a KSE-connected individual's character/quality at all: historical/explainer posts about unaffiliated figures, or straight news reporting with no praise/critique framing.
- Main test: evidence_or_scene vs bare_evaluation. `other` excluded (include_in_main_test = FALSE).
- Scope: full post text.
- source: user approval

### Bare adjective + specific evidence anywhere in text = evidence_or_scene

- rule: If a bare evaluative adjective opens the post but a SPECIFIC, concrete achievement/fact follows anywhere in the text that backs the claim, classify as evidence_or_scene. The adjective opener does not disqualify it.
- example 1: "Dmytro Kashchuk – крутий і геніальний. Він сам придумав і впровадив в KSE супермодну програму з менеджменту надрокористування, яка вже змінює галузь." → evidence_or_scene (specific program he created and its impact)
- source: user answer (case 1)

### Generic nearby biography does NOT count as evidence for an unrelated personal-quality claim

- rule: Career facts (dates, job titles, institutional description) placed near an evaluative claim do NOT automatically back that specific claim unless they demonstrate the claimed quality itself. “She's wonderful, everyone loves her” followed by a factual timeline of her appointment does not provide evidence FOR the “wonderful” claim.
- example 2: "Вона прекрасна і її всі дуже люблять... Я її знаю особисто..." + generic ambassador appointment timeline → bare_evaluation (the timeline doesn't demonstrate why she's “prekrasna”)
- source: user answer (case 2)

### Vague abstract struggle description without a concrete fact = bare_evaluation

- example 3: "Вона лідер, геній, і дуже хоробра людина. Ксенія іде проти системи, яка покрилась метастазами, приречена померти..." → bare_evaluation (abstract metaphor, no specific action/fact given)
- source: user answer (case 3)

### Concrete achievement with NO evaluative adjective at all still counts as evidence_or_scene

- rule: A post does not need a bare-evaluation opener to qualify for evidence_or_scene — leading straight with a concrete number/achievement (no praise adjective at all) still counts, since the underlying test is whether concrete evidence of quality is present, not whether an adjective preceded it.
- example 4: "Під її керівництвом фонд Київської Школи Економіки зібрав більше 55 мільйонів доларів для армії та гуманітарної допомоги." (no adjective at all) → evidence_or_scene
- source: user answer (case 4)

### Evaluative exclamation about the EVENT (not the person's specific quality) + generic institutional facts = bare_evaluation

- rule: An exclamation like “Супер антизрада!” evaluates the news/event (person joining KSE), not a specific demonstrated quality of the person. Generic institutional description that follows (what the institute does in general) does not count as evidence for that specific exclamation — classify as bare_evaluation.
- example 5: "Супер антизрада! Антон Дробович відтепер в KSE." + generic description of the institute he heads → bare_evaluation
- source: user answer (case 5)

---

## Speech / Interview / Q&A / SPQ-3

### Schema — speaker count: single vs parade of names (full post)

- `single_speaker` — The post is built around ONE person whose QUOTES/statements are given, even if that person makes multiple separate remarks, and even if other people are named as topic/context/addressee without being quoted themselves.
- `multiple_speakers` — The post gives quotes/statements from 2+ distinct people as parallel voices (a back-and-forth exchange, or separate quotes from different people placed together), OR announces 2+ named co-panelists together even before any quote is given (the "parade of names" itself is the pattern, not just quoted content).
- `other` — Different format entirely: journalist asks the PAGE AUTHOR a question and the author answers in first person (author Q&A/column, same pattern as SPQ-1's `other`). Also covers posts with no specific quoted speaker content.
- Main test: single_speaker vs multiple_speakers. `other` excluded (include_in_main_test = FALSE).
- Scope: FULL POST, not just the opening sentence(s) — speaker count must be judged across the whole text.
- source: user approval

### Classify by whose quotes appear, not who is discussed

- rule: The test is WHOSE WORDS are quoted/reported, not who is mentioned as a topic or addressee. A post can name several political figures as subject matter while still being single_speaker if only one of them is actually quoted.
- example 1: "...каже Зеленський в інтерв'ю Guardian. Якщо Трамп зможе посадити Україну та Росію за стіл переговорів, Зеленський планує запропонувати Путіну..." → single_speaker (only Zelensky is quoted; Trump/Putin are topic actors, not quoted voices)
- source: user answer (case 1)

### Back-and-forth exchange between two named people = multiple_speakers

- example 2: "Трамп: Ви б сказали, що Україна не може виграти цю війну? Орбан: Знаєте, диво може статися. Трамп: Так, це правда." → multiple_speakers (both quoted in exchange)
- source: user answer (case 2)

### Journalist question → page-author first-person answer = other (different format, not a speaker count)

- rule: When a journalist/interviewer's question is quoted and then the PAGE AUTHOR answers in first person ("Я:"), this is NOT a speaker-count case at all — it's a different format (author Q&A/column), same as SPQ-1's `other` rule. Classify as `other`, not multiple_speakers.
- example 3: "Репортер: Зеленський і Трамп кажуть, що мир можливий уже цього року... Я: Є розбіжності, багато слів, мало конкретики." → other (author Q&A format)
- source: user answer (case 3)

### Two named co-panelists announced together = multiple_speakers, even before any quote

- rule: If a post announces 2+ named people as co-participants of an upcoming talk/panel, that is already `multiple_speakers` — the parade of names is the pattern itself, it does not require quoted content to already exist.
- example 4: "«Пол Кругман і Тимофій Милованов: російське вторгнення та глобальна економіка: що далі?» Завтра в 16:00 за Києвом." → multiple_speakers (two named co-panelists, even as pre-event announcement)
- source: user answer (case 4)

### One person, multiple separate quotes = single_speaker (not multiple_speakers)

- rule: Several separate quotes/statements from the SAME one person, even presented as a list ("Інші заяви X:"), stay single_speaker. Repetition of one person's voice is not a parade of names.
- example 5: "НАТО залишатиметься з Україною... — адмірал Джузеппе Каво Драґоне у інтерв'ю для BBC. Інші заяви Драґоне: ..." → single_speaker (one person, multiple remarks)
- source: user answer (case 5)

---

## Speech / Interview / Q&A / SPQ-2

### Schema — opening hook type: number/phrase vs participants/format (first sentence)

- `number_or_phrase_first` — First sentence leads with a concrete number/statistic, OR is a direct "Speaker: [claim]" construction (colon, no attribution verb, no named outlet/event/format in the frame) where the claim itself is specific and concrete.
- `participants_or_format_first` — First sentence's opening frame names who is speaking (with an attribution verb like "каже", "розповідає", "описує", "дав інтерв'ю") and/or names the interview outlet, event, or format ("інтерв'ю для X", "розмова з Y", event/panel name, Zoom/webinar mechanics) — counts even if a concrete claim follows later in the SAME sentence, because the attribution/format wrapper is what's foregrounded first. Also covers multiple named participants together ("X і Y", "X разом з Y") with no concrete claim.
- `other` — Vague/diplomatic praise with no real hook and no clear participants/format frame (short evaluative statements like "X та Y великі молодці"), or author reflections unrelated to a specific interview's content.
- Main test: number_or_phrase_first vs participants_or_format_first. `other` excluded (include_in_main_test = FALSE).
- Scope: first sentence.
- source: user approval

### Attribution verb + named outlet before claim = participants_or_format_first, even if claim follows in the same sentence

- rule: A construction of the form "[Speaker] каже в інтерв'ю для [outlet], що [claim]" is `participants_or_format_first`, NOT `number_or_phrase_first` — even though the claim appears in the same sentence. The presence of an attribution verb ("каже", "описує", "розповідає") plus a named outlet/format is what foregrounds format over content. This differs from the SPQ-1 rule ("speaker name before claim = single_thesis") — SPQ-2 requires the stricter direct "Speaker: claim" colon form with NO attribution verb/outlet name for the number_or_phrase_first class.
- example 1: "Зеленський каже в інтерв'ю для Fox News, що вересень був важким для України, але армія деокупувала 360 км..." → participants_or_format_first (attribution verb + named outlet)
- contrast: "Зеленський: вересень був важким для України, але армія деокупувала 360 км і довела, що ми не програємо" → number_or_phrase_first (direct colon, no attribution verb, no outlet name)
- source: user answer (case 1)

### Casual invite + role/attribution wrapper before colon-claim = participants_or_format_first

- rule: An opening that names WHO and THAT they said/described something (role + attribution verb), even in a casual "just check this out" framing, before the colon-claim, is `participants_or_format_first`. The claim following the colon does not rescue it — what's foregrounded is who-and-that-they-spoke, not the claim itself.
- example 5: "Просто заценіть, як описує що сталося після суперечки в Овальному кабінеті радник з нацбезпеки Волтц: українська команда була у сльозах..." → participants_or_format_first (role + "описує" wrapper precedes the claim)
- source: user answer (case 5)

### Named speaker + Zoom/event mechanics = participants_or_format_first

- example 2: "Фантастична Фіона Хіл про Путіна зараз онлайн в Київській Школі Економіки." → participants_or_format_first (speaker name + praise epithet + event mechanics, no concrete claim/number)
- example 3: "Найцікавіша розмова на YES на мою думку була тут - «War on the Ground». Питання: Чого найбільше бракує Україні?" → participants_or_format_first (event/panel name dominates the opener)
- source: user answer (cases 2, 3)

### Vague evaluative statement about named people (no real content, no format frame) = other

- rule: A short evaluative/praise statement naming people ("X та Y великі молодці") is `other`, not `participants_or_format_first` — there is no real hook AND no interview/event format being described. Two names alone with vague praise does not automatically trigger the participants/format class; that class requires an actual format/attribution/event frame.
- example 4: "Девіс та Федоров великі молодці." → other (vague praise, no hook, no format frame)
- source: user answer (case 4)

---

## Research / RES-1

### Schema — number-and-consequence vs report-name-first

- `number_and_consequence` — Post opens with a specific number as the hook + what it means OR a rhetorical question that leads to a number within the first 3 sentences. Any number used as the primary hook counts — even citation counts, reference counts, or indirect stats.
- `report_name_first` — Post opens with institution name, study name, institutional action ("KSE щоденно моніторить..."), or a report title. The number (if any) arrives after the institution/study is named.
- `other` — Not a research/findings post: general commentary, personal reflections, operational posts that reference data incidentally.
- Main test: number_and_consequence vs report_name_first.
- Scope: first 3 sentences.
- source: user approval

### Institution action in sentence 1 = report_name_first, even if number follows in sentence 2

- rule: If the post opens with what KSE/the institution IS DOING ("КШЕ щоденно моніторить..."), classify as report_name_first even if a key number appears in sentence 2.
- example A: "Київська Школа Економіки щоденно моніторить вихід компаній. 676 компаній продовжують діяльність в Росії." → report_name_first (institution action opener)
- source: user approval

### Question opener = number_and_consequence if a number arrives within 3 sentences

- rule: A rhetorical question that sets up a number within the first 3 sentences counts as number_and_consequence — the question is the hook, the number is the answer.
- example B: "Хто купив найбільше нафти та газу у Росії за перші 100 днів? Третє місце може вас здивувати. За це час Росія заробила 93 млрд євро." → number_and_consequence
- source: user approval

### Any number as hook counts — not only research-finding numbers

- rule: A number used as the primary opener counts as number_and_consequence regardless of what it measures: research findings, media citations, reference counts, damage totals all qualify.
- example D: "Топові світові ЗМІ посилались на дослідження KSE майже 30 разів в квітні-травні." → number_and_consequence (30 citations = the hook)
- contrast: "Financial Times цитує дослідження КШЕ і зробили інфографіку..." → report_name_first (institution/media citation framing, no number)
- source: user approval (cases C, D)


## Research / RES-2

### Schema — comparative numbers with decision vs informational findings

- `comparative_with_decision` — Post contains at least one quantitative figure (percentage, ranking with named peer, before/after comparison, projected outcome with stated magnitude) AND the POST AUTHOR or the institution whose study is reported makes an explicit policy or management recommendation ("треба", "має", "повинен", "ми рекомендуємо", "Євросоюз / Уряд має зробити X").
- `numbers_no_decision` — Post contains numbers (statistics, rankings, survey results, projections) but the author does NOT make a recommendation. Numbers are presented as findings — informational.
- `no_numbers` — Research/analytical post without any quantitative figures shown in the text. Interesting argument or qualitative thesis, but no numbers appear.
- `other` — Not a research/findings post.
- Main test: comparative_with_decision vs numbers_no_decision. Scope: full post text.
- source: user approval

### Decision point must come from the post author, not a cited third party

- rule: A third party's advocacy or position cited in the post does NOT count as a decision point. Only the post author's (or the study's own) recommendation counts.
- example A: "Російський експорт нафти впав на 30%... Германія змінила свою позицію і тепер виступає за ембарго на нафту." → numbers_no_decision (Germany's position = cited third party, author makes no recommendation)
- contrast: "KSE Institute: Європа має повністю заборонити морські послуги..." → comparative_with_decision (KSE Institute = study author makes the recommendation)
- source: user answer (case A = B, case B = A)

### Projected-impact numbers + explicit recommendation = comparative_with_decision

- rule: Future-scenario or projected numbers ("за 18 місяців втрати сягнуть $46 млрд") count as quantitative figures when paired with an explicit policy recommendation by the author/study.
- example B: "KSE Institute: Європа має повністю заборонити... За 18 місяців втрати росії можуть сягнути $46 млрд" → comparative_with_decision (recommendation + projected magnitude)
- source: user answer (case B = A)

### Rankings without recommendation = numbers_no_decision

- rule: A comparative ranking (rank position, score vs named competitor) with no author recommendation or decision implication = numbers_no_decision. Informational comparisons do not imply a choice.
- example C: "Ми на другому місці після УКУ. У нас 175, у УКУ 183." → numbers_no_decision (comparison shown, no recommendation made)
- source: user answer (case C = B)

### "Confirmed by data" without showing numbers = no_numbers

- rule: A claim that findings are "confirmed by data" or "supported by research" without showing any actual numbers in the post = no_numbers.
- example D: "ШІ шкодить критичному мисленню. Це підтверджено даними." → no_numbers (data referenced but not shown)
- source: user answer (case D = A)

### Survey percentages without author recommendation = numbers_no_decision

- rule: Survey results or public opinion percentages (64% support, highest since 2022) presented as findings without an author recommendation = numbers_no_decision.
- example E: "Підтримка суспільства США досягла найвищого рівня з 2022 року. 64% підтримують..." → numbers_no_decision (findings, no author recommendation)
- source: user answer (case E = A)
---

## Speech / Interview / Q&A / SPQ-1

### Schema — opening type: thesis vs vague vs format

- `single_thesis` — Post opens with one specific, concrete claim, finding, or position extracted from the speech/interview. Speaker name may appear first — that is fine as long as the CLAIM is specific and concrete (a position, number, verdict, demand). The reader knows exactly what the speaker said after sentence 1.
- `format_or_participant_first` — Post opens by describing the topic wrapper ("X розповідає про те що Y"), atmospheric fragments without an explicit claim, institutional framing before content ("Позиція X простою мовою"), or event/participant info without a stated thesis. The reader does not know what was claimed.
- `diplomatic_or_vague` — Post opens with positive but content-free language: productive meeting, support confirmed, broad affirmation, general praise, vague formulation without a concrete claim.
- `announcement` — Pre-event promotional post: zoom link, come join, event time/logistics. No speech content yet.
- `other` — First-person author Q&A or column post (TM speech category misclassified here); posts that have no speech/interview context.
- Main test: single_thesis vs diplomatic_or_vague vs format_or_participant_first (all three in main test). KW 3-way + pairwise MW.
- Scope: first 2 sentences.
- source: user approval

### Speaker name before claim = single_thesis (not format_or_participant_first)

- rule: If the post opens with "Speaker: [specific claim]" or "Speaker said [specific claim]", classify as `single_thesis` even though the speaker name comes first. The test is whether the claim is specific and concrete, not whether the name appears.
- example A: "Посол США в НАТО Метью Вітакер: заяви росіян про Ukraine drone strike залишаються непідтвердженими." → single_thesis (specific position stated immediately after the name)
- source: user answer (1 = A)

### "X розповідає про те що Y" = format_or_participant_first

- rule: A sentence of the form "X розповідає про те що Y" is a topic description wrapper — the topic Y is mentioned but no direct claim or thesis is stated. This is format_or_participant_first, not single_thesis.
- example B: "Каспаров розповідає про те що Трамп має психотип диктатора." → format_or_participant_first (indirect topic wrapper, not a direct quote or thesis)
- contrast: "Каспаров: Трамп має психотип диктатора." → single_thesis (direct claim)
- source: user answer (2 = B)

### Punchy atmospheric fragments without explicit claim = format_or_participant_first

- rule: A series of noun phrase fragments or atmospheric labels (e.g., "Сирія. Без Асада. Без хіджабу. Інтервʼю для преси.") that evoke a topic without stating a thesis = format_or_participant_first. There is no explicit claim the reader can act on.
- example: "Сирія. Без Асада. Без хіджабу. Інтервʼю для преси. Жінка у жінки. Прослухайте" → format_or_participant_first
- source: user answer (3 = A → format_or_participant_first)

### Institutional framing wrapper before content = format_or_participant_first

- rule: Opening with framing that labels what follows ("Позиція Х простою мовою", "Ось що сказав X") before stating the actual content = format_or_participant_first. The wrapper itself contains no thesis.
- example: "Позиція Київської школи економіки простою мовою (версія Mike Gorodetskyy!)" → format_or_participant_first (framing label, thesis comes after)
- source: user answer (4 = A → format_or_participant_first)

### First-person author Q&A / column post = other

- rule: Posts where the PAGE AUTHOR is answering interview questions about their own opinions (first-person reflection in interview format) belong to the TM speech / column category and were misclassified. → `other`, include_in_main_test = FALSE.
- example: "Журналіст запитав мене чи знищить штучний інтелект... Складне питання. Точно щось знищить." → other
- source: user answer (5 = B)

---

## KSE post / KSE-2

### Schema — educational/product post evidence vs announcement

- `with_evidence` — Post promotes a KSE educational program or product AND provides at least one: concrete result (outcome numbers, graduate stats), benchmark (ranking, comparative stat, specific outcome count), or proof of demand. Scope: any post about KSE's educational offering.
- `announcement_only` — Post promotes a KSE educational program or product WITHOUT concrete evidence — bare "we have this program, join."
- `other` — Post is NOT primarily about a KSE educational program or product: fundraising, student life, event recaps, research/analytical posts, general ops, war news.
- Main test: with_evidence vs announcement_only.
- source: user approval

### What counts as evidence

- rule: Naming a prestigious partner university or famous speaker ALONE does not count as a benchmark or evidence. Evidence requires numbers, outcomes, or external validation data.
- Named partner only (Milano, Milan, London) → announcement_only (no proof of quality/demand)
- Named speaker credentials alone (Chicago Booth professor, Nobel laureate) → announcement_only
- Specific outcome number (30 students/year will study in Toronto) → with_evidence
- Comparative stat (70% of KSE students study physically, vs 10% nationally) → with_evidence
- Ranking mention ("KSE серед лідерів приватної освіти в Україні") → with_evidence
- Employment/graduation outcome numbers → with_evidence
- source: user approval (cases A, B, C, D, E)

### Guest lectures are in-scope but usually announcement_only

- rule: Posts announcing guest lectures or public talks at KSE are in-scope educational/product posts. A famous speaker's credentials (e.g., "former Chicago Booth professor, MEP") do NOT count as a benchmark for KSE's program — classify as announcement_only unless KSE provides outcome data for the talk series.
- source: user approval (case C)

### General KSE educational stats are in-scope

- rule: Posts providing comparative educational stats about KSE (attendance rates, rankings, student numbers) are in-scope educational product posts, even if not promoting a specific course. A meaningful comparison vs. a national benchmark → with_evidence.
- example D: "70% студентів KSE навчаються фізично в університеті. В цілому в Україні — це 10%." → with_evidence
- source: user approval (case D)

---

## KSE post / KSE-1

### Schema — societal response vs institutional credential

- `societal_response` — The post is primarily about a problem in the world that KSE is helping to address. KSE appears as the vehicle or solution, not the headline. Remove KSE from the post and a story about a real problem remains.
- `credential_first` — The post is primarily about KSE's own achievement, status, partnership, or institutional action. Remove KSE and there is no content. The societal rationale (if any) is secondary.
- `other` — Event listings, thank-yous, student life, internal ops, recruitment — neither framing applies clearly.
- Scope: whole post intent, not just sentence 1.
- Main test: societal_response vs credential_first.
- source: user approval

### Whole post intent, not first sentence

- rule: Classify based on what the POST IS ABOUT, not which entity appears first in sentence 1. A KSE-subject opener does not automatically make a post credential_first if the overall message is about a societal problem.
- example B: "За час війни КШЕ підписала 53 меморандумів... Ми боремось з тим, щоб з України назавжди відтоку талантів." → societal_response (the post is about brain drain, 53 MoUs is the vehicle)
- example A: "Топові університети тепер працюють з Україною, а не як раніше з Росією. Дано: талановиті люди їдуть вчитись за кордон." → societal_response (post is about Ukraine's brain drain challenge)
- contrast with credential_first: "Raiffeisen Bank - Aval — партнер KSE з 2016 року. Він пожертвував €1M на наш проєкт..." → credential_first (post is about KSE's institutional partnership/donor, school shelters are secondary)
- source: user approval (cases A, B, D)

### Remove-KSE heuristic

- rule: Ask "if you removed KSE from this post, would there still be a story about a real problem?" If YES → societal_response. If the post would have no content without KSE → credential_first.
- source: derived from user approval pattern

### Societal observation opener = societal_response

- rule: Posts opening with a wartime societal discussion, educational challenge, or human observation — then positioning KSE as the response — are societal_response, even if the actual announcement is a KSE program or initiative.
- example C: "Десь на третьому тижні війни була дискусія про важливість військової кібербезпеки..." → societal_response
- example E: "Коли студенти катаються на гойдалках, навчання йде краще. 70% студентів KSE навчаються фізично..." → societal_response (pedagogical observation, KSE as example)
- source: user approval (cases C, E)

---

## Fundraising / FND-3

### Schema — beneficiary focus (concrete vs category)

- `concrete_focus` — The post's fundraising appeal is anchored to ONE specific, identifiable BENEFICIARY entity: a named person OR a named/uniquely identifiable location, building, or project.
- `category_focus` — The beneficiary is a generic group: "ветерани", "студенти", "ЗСУ", "школи", "мешканці звільнених територій", "військові", etc.
- `other` — No new fundraising ask: thank-you notes, milestone announcements, event recaps, institutional process posts.
- Main test: concrete_focus vs category_focus.
- Scope: first 3 sentences (focus should be established early).
- source: user approval

### What counts as "concrete" beneficiary

- rule: Specificity of the BENEFICIARY determines the class — not who is donating or what specific item is being donated.
- Named donors + generic beneficiaries → category_focus (e.g., "Едуард і Наталя Маршал внесли 10 тис дол на навчання ветеранів" → category_focus, beneficiaries = "ветерани")
- Specific product donated to generic recipients → category_focus (e.g., "500 дронів Мавік 3 для наших військових" → category_focus, recipients = "наші військові")
- Named location = concrete even if the people inside are unnamed (e.g., "Сумські лікарні", "Макарівська амбулаторія", "школа в Гонтарівці")
- One specific anonymous institution in one specific city = concrete (e.g., "одна школа в Черкасах")
- source: user approval (cases B, E, A, C)

### Named person as opener lens = concrete_focus

- rule: If the post introduces ONE named person as its focus, classify as concrete_focus — even if the donation ask then widens to "and others like him/her."
- example: "Це Євген, студент другого курсу KSE. Будь ласка, підтримайте можливість освіти його і таких як він внеском." → concrete_focus
- source: user approval (case D)

---

## Fundraising / FND-2

### Schema — why-before-CTA structure (full post)

- `why_first` — The post explicitly states STAKES, IMPACT, or URGENCY before asking for money or stating donation logistics. The reader understands why to act before being asked to act.
- `logistics_or_recap_first` — The post leads with institution action, event recap, amount needed, item list, or beneficiary label — and real impact/stakes appear only later or not at all.
- `other` — Pure thank-you/result posts, event recap posts with NO new donation ask.
- Scope: full post structure.
- source: user approval

### Naming what you collect for ≠ why

- rule: Stating the category or beneficiary of the collection ("гуманітарна підтримка", "для ТРО", "мешканці звільнених територій") does NOT count as stating "why". "Why" requires stakes, impact, or urgency — what happens if you don't donate, or what specific good will happen if you do.
- example A: "KSE збирає гроші на гуманітарну підтримку!" → logistics_or_recap_first ("humanitarian support" = category label, not why)
- example C: "KSE Foundation запускають збір... для мешканців звільнених від окупантів територій" → logistics_or_recap_first (naming beneficiary ≠ why)
- contrast: "Потрібна гривня зараз. Інакше броніки підуть до Росії" → why_first (stakes: vests go to Russia if you don't donate)
- source: user approval

### Need / context statement before institution announcement = why_first

- rule: If the post opens with a statement of need, context, or problem BEFORE announcing the collection, classify as why_first — even if the "why" is implied by the context rather than explicitly stated as impact.
- example B: "Потреби на війні змінюються. Зараз всі питають дрони. Ми знаємо де брати... Відсьогодні KSE Foundation..." → why_first (need stated before institution)
- source: user approval

### General war-context opener counts as "why"

- rule: A general statement about the war stakes ("Росія прагне знищити Україну сьогодні і в майбутньому") counts as stating why — it establishes why the donation matters, even if not specific to the exact item being collected.
- example E: "Росія прагне знищити Україну... KSE University допомагає дітям, яких зачепила війна... Це можливо тільки завдяки вам..." → why_first
- source: user approval

### Event recap with no new ask = other

- rule: A post recapping a charity event (who performed, what was auctioned, how much was raised) with NO new donation ask is `other`, not logistics_or_recap_first.
- example D: "Сьогодні на благодійному вечері співав Вакарчук. Він зачарував аудиторію. Продали ковдру за 800 тис грн..." → other (event recap, no new ask)
- does not apply when: The event recap ends with a new ask or a donation link → logistics_or_recap_first
- source: user approval

### Main comparison for FND-2

- rule: Main test is `why_first` vs `logistics_or_recap_first`. `other` excluded (include_in_main_test = FALSE).
- source: user approval

---

## Fundraising / FND-1

### Schema — opener type (first sentence scope)

- `value_first` — First sentence states a concrete already-achieved result: amount raised (with number), items delivered (with count), something built/completed. Implied value without specifics = NOT value_first.
- `deficit_first` — First sentence (or opening unit, see scope rule) states a specific unmet need: exact amount needed, exact item count, or a clearly described specific problem/gap with defined scope. Vague appeals ("потрібна ваша допомога") without specifics = NOT deficit_first.
- `institution_first` — The institution (KSE, KSE Foundation, Київська Школа Економіки, or "ми" = KSE team) is the grammatical subject performing an institutional action (launching, collecting, building a program). Applies even when KSE is doing something positive (building shelters), as long as KSE is the subject.
- `other` — Everything else: thank-you notes, event reports, context openers, personal stories, generic requests.
- source: user approval

### Scope: first sentence — but social formulas don't block sentence 2

- rule: Classify based on the FIRST SENTENCE. Exception: if sentence 1 is a pure social formula (thank-you, greeting, congratulations) with no fundraising content, it does NOT rescue the post — classify as `other`. But if sentence 1 is a fundraising-related opener (even vague), look at the first 1–2 sentences together.
- example D (other): "ТРО - дякую вам за захист України. ✅В четвер надійшли 500 бронежилетів." → other (sentence 1 = pure gratitude, no fundraising; value in sentence 2 does not override)
- example C (deficit_first): "Просимо вашої допомоги. Потрібно вирішити проблему: зробити людям на фронті нормальні умови щоб спати та відпочивати." → deficit_first (sentence 1 = fundraising ask; sentence 2 specifies the gap — opener unit = deficit)
- source: user approval

### KSE as subject = institution_first, even if building/delivering

- rule: If KSE/KSE Foundation/Київська Школа Економіки is the grammatical subject performing any institutional action (building, launching, collecting, oblаштовує), classify as institution_first — even if the action is building shelters or delivering aid, not just "launching a collect."
- example B: "Київська Щкола Економіки будує і облаштовує бомбосховища та укриття для шкіл." → institution_first
- source: user approval

### deficit_first does not require a dollar amount — specific gap suffices

- rule: A clearly described, specific, bounded gap counts as deficit_first even without a dollar figure. The problem must be concrete and defined, not generic.
- example C: "Потрібно вирішити проблему: зробити людям на фронті нормальні умови щоб спати та відпочивати." → deficit_first (specific bounded problem)
- contrast: "Потрібна ваша допомога." → other (too vague)
- source: user approval

### "5000 комплектів по низькій ціні. Потрібне часткове фінансування." = deficit_first

- rule: Stating a specific available supply + partial funding needed = deficit_first (the specific gap is the financing shortfall for a known quantity).
- example E: "5000 комплектів по низькій ціні. Потрібне часткове фінансування." → deficit_first
- source: user approval

### Main comparison for FND-1

- rule: Main test is (value_first + deficit_first) vs institution_first. `other` excluded (include_in_main_test = FALSE).
- source: user approval

---

## Human Story / HST-3

### Schema — one arc vs anthology (first 3 sentences)

- rule: Classify based on whether the post has ONE main character/arc or lists multiple distinct people/cases.
- `single_arc` — Post has one main character who drives the story. Secondary characters can appear as long as one person is clearly central. Also includes: one person used as a representative of a broader trend (they are still the protagonist).
- `anthology` — Post lists multiple distinct people or cases as separate examples. Even if they share the same event TYPE (multiple deaths, multiple Nobel laureates), listing them as parallel cases = anthology.
- `no_arc` — No specific person or event arc: general observation, group without named protagonist, situation statement.
- Scope: first 3 sentences.
- source: user approval

### One main character = single_arc, even with secondary characters

- rule: If there is one identifiable protagonist, classify as single_arc regardless of other characters appearing. The drone pilot who saves an old woman = single_arc (pilot is the main character).
- example A: "Оператор дрона помітив на снігу два слова... 19-річний пілот Максим..." → single_arc (pilot = main character)
- source: user approval

### Representative person = single_arc

- rule: When one person is introduced to illustrate a broader phenomenon, they are still the protagonist → single_arc. The broader trend is context, not a second arc.
- example B: "Багато українців планують повернутися... Олена із Запорізької..." → single_arc (Olena is the arc, the trend is context)
- source: user approval

### Multiple people as parallel actors = anthology, even with shared event

- rule: If the post introduces multiple people as separate, parallel actors (listing names + what each did), it is anthology — even if the event type is the same for all (all won Nobel, all died in battle).
- example C: "Джеймс Робінсон, Дарон Ачемоглу, та Саймонс Джонсон отримали Нобелівську." → anthology (three separate actors listed)
- example D: "Захищаючи Маріуполь загинув Едуард... У березні загинув Олексій." → anthology (separate deaths of separate people)
- source: user approval

### Main comparison for HST-3

- rule: Main test is `anthology` vs `single_arc`. `no_arc` excluded from main test.
- source: user approval

---

## Human Story / HST-2

### Schema — name placement (first two sentences)

- rule: Classify where the person's name first appears relative to any stake/role/action in the first TWO sentences.
- `name_first` — Person's proper name (or "Це [Name]") is the first meaningful element, before any role, action, or event is established. Age alone (37-річна) does NOT count as a stake — "37-річна [Name]" = name_first.
- `stake_first` — A role, action, event, or meaningful context appears BEFORE the person's name. This includes: verb before name ("Загинула Ірина"), role before name ("Військовий Богдан", "Математикіня Марина"), event in sentence 1 with name only in sentence 2. Age + role + name = stake_first because the role is present.
- `no_name` — No personal name appears in either of the first two sentences (group story, anonymous, object/situation focus).
- source: user approval

### Name as first word = name_first even if action follows immediately

- rule: If the name is syntactically the first element, classify as name_first regardless of what follows. The question is what comes BEFORE the name, not what comes after.
- example A: "Роксалана Підласа зробила неможливе." → name_first (name is word 1, even though action follows)
- example B: "Maksym Petrenko на щиті." → name_first (name is word 1, even though "на щиті" is dramatic)
- source: user correction

### Role before name = stake_first; age alone before name = name_first

- rule: A professional or social role (військовий, математикіня, художник, студент, журналіст) before the name = stake_first. Age alone (37-річна, 57-річний) = not a stake = name_first. Age + role + name = stake_first because the role is present.
- example C: "Українська математикіня Марина Вязовська стала лауреатом..." → stake_first (role precedes name)
- example E: "Військовий Богдан Климчук написав пост..." → stake_first (role precedes name)
- contrast: "37-річна Ніна Голубєва мила кров..." → name_first (only age precedes, no role)
- source: user approval

### Name only in sentence 2 after context in sentence 1 = stake_first

- rule: If sentence 1 establishes a context, event, or general statement (no name), and the name first appears in sentence 2 → stake_first. The context/stake came before the name.
- example D: "На війні гинуть наші випускники. Захищаючи Маріуполь загинув Едуард Горошочок." → stake_first (sentence 1 = general event, name only in sentence 2)
- source: user approval

### Main comparison for HST-2

- rule: Main test is `name_first` vs `stake_first`. `no_name` is excluded from the main test.
- source: user approval

---

## Human Story / HST-1

### Schema — opener type classes (first sentence only)

- rule: Classify only the FIRST sentence. Sentence 2 does not matter.
- `irreversible_event` — first sentence names a specific, concrete, interesting completed event that happened to a person. Death, injury, arrest, torture, major award, deportation, crime, battle outcome. NOT weak events: "повернулась", "приїхала", "walked" — those are not specific/interesting enough and count as bio.
- `bio_or_intro` — first sentence describes who the person is: "Це X.", "X — Y.", name + credentials, role, background, general description. No event.
- `scene` — first sentence opens with a vivid concrete physical scene: a specific place-moment, situation in progress. NOT a completed event and NOT dialogue.
- `dialogue` — first sentence is a direct quote or reproduced speech ("— Як ти?", "Я хотів би...", "Підозрюю, що...").
- `observation_or_reflection` — author's general observation, reaction, or pattern ("Новини про загибель стають рутинними."). Refers to events but names none specifically.
- `other` — place intro ("Це Сколе, на заході України."), memorial formula ("Героїв пам'ятаємо!"), photo captions, institutional posts that don't fit any class above.
- source: user approval

### "Повернулась", "приїхала", "walked" = bio_or_intro, not irreversible_event

- rule: Weak verbs of movement or existence (returned, arrived, came, existed, walked) do not make an opener `irreversible_event`. The event must be specific and interesting — something worth leading with.
- example: "Марія Власенко... повернулась в Україну будувати департамент." → bio_or_intro (name + credential + weak verb)
- source: user correction (C was misread as irreversible_event)

### Event named inside a "story label" counts as irreversible_event

- rule: If first sentence labels the post as a story ("Ще одна історія про X") AND the event (X) is explicitly stated and specific (e.g. "у якого відібрали все в Херсоні"), classify as `irreversible_event`. The story label doesn't make it bio.
- example: "Ще одна історія - аграрій у якого відібрали все в Херсоні." → irreversible_event (taking away of land/grain IS the event)
- source: user approval (B)

### Memorial formula ("Героїв пам'ятаємо!") = other

- rule: Anniversary tributes and memorial openers ("Героїв пам'ятаємо!", "Вічна пам'ять.") refer to a past death but are opener formulas, not event statements. → `other`
- example: "Героїв пам'ятаємо! Сьогодні річниця смерті Дениса Антіпова." → other
- source: user correction (D)

### Place/location intro ("Це Сколе...") = other, even with event in sentence 2

- rule: If sentence 1 introduces a place (not a person or event), classify as `other`, even if sentence 2 contains an event.
- example: "Це Сколе, на заході України. Мене впізнав літній чоловік..." → other (sentence 1 = place intro)
- source: user correction (A)

### Main comparison for HST-1

- rule: Main test is (irreversible_event + scene) vs `bio_or_intro`. Dialogue, observation_or_reflection, and other are EXCLUDED from the main test (include_in_main_test = false).
- source: user approval

---

## News / NEW-2

### Schema — verb form classes

- rule: Classify the MAIN verb in the first sentence by grammatical form, not by semantic strength.
- `active_completed` — active verb, past tense or perfective aspect (зробив, знищили, передала, підписала, заблокували)
- `active_ongoing` — active verb, present tense (руйнує, планує, загрожує, розглядає, збільшує, загрожує) — includes both strong and weak verbs
- `active_future` — active verb, future tense (зробить, робитиме)
- `passive` — passive form, no actor stated (робиться, робилось, підписано, затверджено, було знищено)
- `other_opener` — no clear action: "не буде X", "повинні/мають" (obligation not taken), noun phrases, questions
- source: user approval

### Multiple verbs in one sentence → clearest individual human actor wins

- rule: When a sentence has multiple verbs or actors, pick the verb whose actor is the clearest individual human. Named person > collective noun (e.g. Путін > Росія).
- example: "росія збільшує чисельність штату своєї армії, путін сьогодні підписав наказ." → Путін is the clearer actor, "підписав" = `active_completed`
- source: user approval

### "Видання пише, що X" → classify verb in X, not "пише"

- rule: Attribution prefix ("NYT пише, що", "Reuters повідомляє, що", "Bloomberg: ") is ignored. Classify the verb type of the actual reported action or claim in the content sentence.
- example: "WSJ пише, що Трамп підписав угоду" → "підписав" = `active_completed`
- source: user approval

### "не буде X" → other_opener

- rule: Sentences of the form "X не буде" or "більше X не буде" have no action and no actor performing an action — they state an absence. → `other_opener`
- example: "Більше екоспорту газу в Європу не буде." → `other_opener`
- source: user correction

### "повинні/мають/мусять" → other_opener

- rule: Modal obligation ("should", "must") states what someone ought to do, not an action taken or ongoing. → `other_opener`
- example: "США повинні збільшити інвестиції в дрони." → `other_opener`
- source: user correction

### Ukrainian short passive -но/-то → ALWAYS passive, no exceptions

- rule: Ukrainian verb forms ending in -но or -то (знищено, підписано, затверджено, зроблено, прийнято, вирішено) are ALWAYS passive. Context and implied doer are irrelevant. If a verb ends in -но/-то → passive, actor=none.
- example: "Міф, що НАТО це реальна армія — знищено." → passive (the model was confusing context meaning "someone destroyed it" and labeling it active_completed).
- does not apply when: Verb form is genuinely past active, e.g. "підписав" (not знищено/підписано).
- source: user correction

### "Актор + не буде + інфінітив" → active_future (NOT other_opener)

- rule: When a sentence has a clear actor AND "не буде" followed by an infinitive verb, it is a negated future action → `active_future`. Only "X не буде" where X is a noun (no actor, no infinitive) → `other_opener`.
- example: "(AFP) Росія не буде продавати валюту росіянам." → active_future (actor=Росія, verb=не буде продавати)
- contrast: "Більше екоспорту газу в Європу не буде." → other_opener (no actor, no infinitive — existence negation)
- source: user correction

### "Виявилось, що X" → strip wrapper, classify X

- rule: Discovery phrases ("Виявилось, що X", "З'ясувалось, що X", "Стало відомо, що X") are wrappers like attribution. Ignore the wrapper verb and classify the embedded sentence X.
- example: "Виявилось, що обмінним курсом в Україні керує НБУ, а в Росії — ЗСУ." → strip wrapper → НБУ керує → `active_ongoing`
- source: user correction

---

## News / NEW-1

### Rule 1 — Short evaluative second sentence counts as consequence

- rule: A brief evaluative label in the second sentence (e.g. "Це велике ніпрощо.", "Це нічого.", "Це провал.") counts as `consequence_or_contradiction` even if the first sentence is a bare event report.
- applies when: Second sentence is ≤ ~80 chars and directly answers "so what" with a judgment or label.
- does not apply when: Second sentence just adds more facts or another attribution.
- example: row 285 — "Зустріч між Лавровим та Рубіо відбулась. Це велике ніпрощо." → `consequence_or_contradiction`
- source: user approval

### Rule 2 — "Але" + qualification is NOT a consequence

- rule: A second sentence starting with "Але" that adds a limitation or qualification does NOT answer "so what" and stays `bare_fact_or_attribution`.
- applies when: Second sentence is a constraint clause like "Але лише поза НАТО.", "Але деталей немає."
- does not apply when: Second sentence with "але" actually names a concrete effect or risk for a third party.
- example: row 778 — "Politico: Трамп сказав… США можуть дати Україні гарантії безпеки… Але лише поза НАТО." → `bare_fact_or_attribution`
- source: user correction

### Rule 3 — Dramatic escalation stats count as consequence

- rule: A pair of sentences showing record numbers or a large proportional change (рекордні X, зросла у Y разів, впала у Z разів) counts as `consequence_or_contradiction`. The numbers carry the "so what."
- applies when: Stats in the first two sentences include "рекордн", "у N разів", "вперше за", or equivalent escalation language.
- does not apply when: Numbers are routine/contextual without escalation framing.
- example: row 864 — "росія запустила рекордні 11 739 безпілотників… кількість атак зросла у 5 разів" → `consequence_or_contradiction`
- source: user approval

### Rule 4 — "є гарними/поганими новинами для X" is always a consequence

- rule: Any phrasing of "X is good/bad news for Y" in the first two sentences is always `consequence_or_contradiction`, regardless of how the first sentence reads.
- applies when: "є гарними новинами", "є поганими новинами", "є хорошими новинами" (or close paraphrases) appear anywhere in the first two sentences.
- does not apply when: The phrase appears only in the body (after the first two sentences).
- example: row 189 — "Трамп призначить Рубіо… що є гарними новинами для України." → `consequence_or_contradiction`
- source: user correction (originally marked unclear_or_mixed)

### Rule 10 — Explicit evaluative adjective + "для нас/України" in ANY of the first two sentences counts as consequence

- rule: A sentence of the form "[adj] для нас/України/безпеки" where the adjective is evaluative (небезпечне, важливе, критичне, шкідливе, згубне, катастрофічне, корисне, вигідне) is an explicit "so what" and counts as `consequence_or_contradiction`, even if the other sentence in the pair is plain attribution.
- applies when: The evaluative adjective + "для X" appears in either the first or second sentence.
- does not apply when: The adjective is purely descriptive without an evaluative/consequential meaning.
- example: "Сьогодні вийшла стаття Financial Times, яка звинувачує Україну… Ця стаття створює спотворене уявлення про Україну, небезпечне для нас." → `consequence_or_contradiction`: s2 explicitly states the consequence ("dangerous for us").
- source: user correction

### Rule 6 — Default is bare_fact_or_attribution, not consequence

- rule: If you cannot find an EXPLICITLY WRITTEN "so what" in the first two sentences, classify as `bare_fact_or_attribution`. Do not infer the consequence yourself.
- applies when: No explicit consequence marker is present after checking all rules.
- does not apply when: One of the explicit markers below (Rules 1–4, Rule 7) fires.
- example: "(AFP) Росія не буде продавати валюту росіянам. З 9 березня до 9 вересня (півроку!)" → bare_fact: dramatic framing with exclamation mark, but no "so what" stated.
- source: user correction

### Rule 7 — Rhetorical questions do NOT answer "so what"

- rule: A sentence ending in "?" does not count as a consequence, even if it frames the "so what" as a question. A question poses the issue; it does not answer it.
- applies when: First or second sentence is a rhetorical question like "Чому?", "Що це означає?", "Хто платить?"
- does not apply when: The other sentence in the pair explicitly states the answer.
- example: "Казахстан відмовився від військового параду. Опитування: чому?" → bare_fact: the question is asked, not answered.
- source: user correction

### Rule 8 — "Виявилось, що X" does NOT count as consequence unless X contains an explicit implication

- rule: "Виявилось" is framing that sets up a revelation, but does not itself state the "so what." Only mark consequence if the content following "виявилось" explicitly states a risk, loss, or implication.
- applies when: "виявилось, що X" where X is a fact or clever observation.
- does not apply when: X contains explicit threat/risk/loss language.
- example: "Виявилось, що обмінним курсом в Росії керує ЗСУ." → bare_fact: clever irony, but "so what" must be inferred.
- source: user correction

### Rule 9 — English and parenthetical attributions are treated identically to Ukrainian attributions

- rule: "Azov reports X", "(AFP) X happened", "According to Reuters", "[Source] says" are all bare_fact_or_attribution, the same as Ukrainian attribution patterns.
- applies when: Post is in English with attribution verb, or Ukrainian post starts with "(Source)" in parentheses.
- does not apply when: N/A.
- example: "Azov reports a chemical attack in Mariupol. UAV allegedly dropped a substance." → bare_fact: "reports" = attribution verb.
- source: user correction

### Rule 5 — Misclassified speech/interview posts → excluded_wrong_category

- rule: A post that is clearly a speech, official address, or diplomatic statement (not a news report about one) should be marked `excluded_wrong_category` with `include_in_main_test = FALSE`.
- applies when: Post reads as a speech transcript, press release in first person, or formal diplomatic communiqué rather than a news hook.
- does not apply when: Post *reports* on what someone said (even with direct quotes) — that stays in the News classification.
- example: row 1116 — "Король Чарльз: Велика Британія та Німеччина разом підтримують Україну…" — identified as speech, not news → `excluded_wrong_category`
- source: user correction
