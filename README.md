# Facebook Тимофія Милованова — перевірка гіпотез про структуру поста

Чи впливають конкретні структурні рішення в тексті Facebook-постів Тимофія Милованова
(2020–2025, 3 941 пост) на кількість лайків? 17 гіпотез про перше речення, лід, вибір
слів і фокус — перевірені статистично, а не на око.

**[Відкрити дашборд з результатами →](https://andrii-kondratok.github.io/kse-fb-hypotheses/)**

## Що тут

- **[hypothesis.md](hypothesis.md)** — список усіх 17 гіпотез по категоріях (News, Human Story, Fundraising, KSE post, Research, Speech/Interview/Q&A, Person Profile, Investigation article).
- **[CLAUDE.md](CLAUDE.md)** — повна методологія й трекер прогресу (яка гіпотеза, який вердикт, який файл результатів).
- **[CLASSIFICATION_LESSONS.md](CLASSIFICATION_LESSONS.md)** — усі правила класифікації, вироблені разом з автором на неоднозначних кейсах, з прикладами.
- **[KSE_hypotheses_results.xlsx](KSE_hypotheses_results.xlsx)** — зведена таблиця всіх результатів.
- **`data/`** — категорійні CSV (вибірки постів по категоріях) + повний класифікований датасет.
- **`outputs/classified/`** — кожен пост із присвоєним класом від OpenAI API.
- **`outputs/scripts/`** — Jupyter-ноутбуки класифікації (`classify_<ID>_openai.ipynb`) та R-скрипти статистичних тестів (`<ID>_tests.R`).
- **`outputs/results/`** — результати кожної гіпотези: вердикт, таблиці Mann-Whitney/Kruskal-Wallis, інтерпретація, застереження (`<ID>_results.md`).
- **`docs/`** — статичний дашборд (GitHub Pages).
- **`scrapers/`** — актуальні скрипти збору даних з Facebook і синхронізації з Notion (Content Pulse).

## Методологія коротко

1. **Гіпотеза → категорія → CSV.** Кожна гіпотеза тестується на постах відповідної категорії (Human Story, Fundraising, тощо), відфільтрованих з повного датасету `classified_posts_V3.csv`.
2. **Класифікація через OpenAI API** (`gpt-4o-mini`, `temperature=0`), ніколи rule-based. Перед фінальним промптом — 5 граничних кейсів обговорюються з автором, правила фіксуються, промпт затверджується вручну.
3. **Статистика:** Mann-Whitney U / Wilcoxon rank-sum для двогрупових порівнянь, Kruskal-Wallis для 3+ груп. T-тести не використовуються — розподіл лайків має сильний правий скіс.
4. **Два результати на гіпотезу:** raw likes (первинний) і `likes_norm = likes / rolling_avg_180d` (вторинний — прибирає часовий тренд, наприклад сплеск уваги 2022 року). Якщо нормалізований результат суперечить raw, довіряємо нормалізованому.
5. **Відсікання викидів:** кожен тест рахується на `no_cut`, `top5_removed`, `top10_removed` (ранг за роком). Вердикт вважається стійким, якщо не змінюється між зрізами.

Повна версія зі всіма деталями — у [CLAUDE.md](CLAUDE.md).

## Підсумок результатів

| Вердикт | Кількість |
|---|---:|
| confirmed | 3 |
| directional support (raw значущий, але не після нормалізації) | 5 |
| not supported | 8 |
| not supported — reversed | 1 |

Деталі й числа — на [дашборді](https://andrii-kondratok.github.io/kse-fb-hypotheses/) або в [KSE_hypotheses_results.xlsx](KSE_hypotheses_results.xlsx).

## Обмеження

Кореляційне дослідження на даних однієї сторінки/акаунту — зовнішня валідність обмежена,
причинно-наслідковий зв'язок не доведений. Класифікація автоматична (LLM), не ручна розмітка
кожного поста. Кілька гіпотез мають малий n у одному з класів — позначено в примітках і в
`outputs/results/*.md` як застереження.

## `scrapers/`

Актуальні скрипти для збору постів з Facebook і синхронізації метрик у Notion (Content Pulse):

- `fb_incremental_scraper.py`, `backfill_fb_history.py`, `backfill_category_fb.py` — збір і донабір постів.
- `fb_refresh_session.py` — оновлення сесії для headless-скрапінгу (потребує ручного логіну в браузері).
- `notion_content.py`, `notion_metrics.py`, `daily_twitter_to_notion.py` — синхронізація з Notion.
- `test_match_and_upsert.py`, `test_match_and_upsert_fb.py` — тести логіки зіставлення/апсерту.

Усі секрети (Notion token, FB-сесія) читаються з змінних середовища — у репозиторії їх немає.
