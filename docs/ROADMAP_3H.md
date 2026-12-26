# Дорожная карта: 3 часа доработки системы (round 2)

Старт: после влития PR #3. Каждый блок — с критерием готовности; статусы обновляются по факту прогонов.

| Блок | Мин | Задача | Критерий готовности | Статус |
|---|---|---|---|---|
| T1 | 0:00–0:20 | Route-eval корпус: 30 запросов RU/EN с ожидаемыми навыками + harness | baseline-метрика топ-3 измерена | ✅ |
| T2 | 0:20–0:40 | Тюнинг роутера по eval-провалам | ≥90% попаданий в топ-3, ядро топ-1 | ✅ |
| T3 | 0:40–0:55 | Чекер ссылок/путей в доках | 0 битых относительных ссылок в корневых доках | ✅ |
| T4 | 0:55–1:10 | Token-audit с бюджетами авто-загрузки | скрипт + гейты AGENTS/CLAUDE/START | ✅ |
| T5 | 1:10–1:30 | Tier-1: заменить auto-stub содержательным из тел навыков | у core-навыков нет auto-stub | ✅ |
| T6 | 1:30–1:45 | Валидация вложенных (640) режимом-отчётом | статистика по кодам ошибок | ✅ |
| T7 | 1:45–2:00 | Каталог: upstream-поля сабмодулей | url+init в catalog.json | ✅ |
| T8 | 2:00–2:15 | CI: evals/links/token-audit шагами | workflow валиден, шаги зелёные локально | ✅ |
| T9 | 2:15–2:30 | Глубокие доки: устаревшие пути/имена | 0 ссылок на skills/{ASR,TTS,LLM,VLM} | ✅ |
| T10 | 2:30–2:45 | Каталог: поле lines + счётчик тел ≥500 | схема v3.1, тесты обновлены | ✅ |
| T11 | 2:45–3:00 | Финальный аудит + коммит/push + новый PR | тесты зелёные, PR открыт | ✅ |

Команды проверки: `scripts/README.md`. Контекст раунда 1 — `worklog.md` (запись 2026-12-26).

## Итоги раунда 2 (факт)

- T1–T2: route-eval baseline **69% (25/36) → 100% (36/36)** топ-N; порог CI 90%.
- T3/T9: `check_links.py` — 11 файлов, **0 проблем**; uppercase-пути/имена вычищены из глубоких доков.
- T4: `token_audit.py` — авто-загрузка ~934 tok (бюджет 1500), первая задача ~4285 tok (бюджет 6500).
- T5: Tier-1 (10 навыков) — auto-stub заменён содержательным из тел; grep auto-stub по core = 0.
- T6: nested-report по 687 SKILL.md: **135/687 PASS**; коды: E_TRIGGER×550, E_BOUNDS×536, E_EXAMPLE×300, E_NAME×61, E_XML×17, E_SECRET×0 (ложный срабатывал на PASSWORD="password" — исправлен).
- T7/T10: catalog v3.1 — поля `upstream`/`init_command`/`lines`, `counts.long_body=24`.
- T8: CI-гейты route-evals/links/token-audit/nested-report добавлены; workflow YAML валиден.

## Раунд 3 (продолжение, 2026-12-26)

| Блок | Итог |
|---|---|
| R1 Route-eval v2 | 36→60 жёстких запросов, **60/60 (100%)**; оригинальные токены весомее синонимов; бандлам скидка на чужие trigger-имена |
| R2 Tier-2 enrichment | +16 leaf-навыков (asr/tts/vlm/llm/web-search/web-reader/image-generation/video-generation/docx/pdf/ppt/xlsx/charts/finance/humanizer/postiz-agent); auto-stub осталось 60/87 |
| R3 Nested grouping | `--nested-report` группирует худшие бандлы (≥5 файлов): pm-skills-phuryn 1/66, context-engineering-kit 1/64, … (проходит только обёртка — апстримы по spec-минимуму) |
| R4 Submodules docs | `docs/submodules.md` по факту апстримов на зафиксированных коммитах; ссылка из START_HERE |
| R5 Long-body split | skill-creator 515→473, skill-creator-anthropic 504→462 (платформенные разделы → references/); в CATALOG.md секция оставшихся 22 длинных тел |
| R6 Fresh-clone sim | Клон в /tmp + `python3 -S` (без site-packages): route/validate/evals/catalog/token-audit — OK; сабмодули неинициализированы ожидаемо |

Следующая очередь: оставшиеся 60 auto-stub (Tier-3), сплит ещё длинных тел по образцу R5 (postiz-agent, llm/zai-группа — платформенные/advanced разделы), nested-конформность курируемых бандлов по мере их обновления.

## Раунд 4 (2026-12-26, продолжение)

| Блок | Итог |
|---|---|
| R1 Route-eval v2 | 36→60 запросов, **60/60 (100%)**; оригинальные токены ×2 против синонимов; бандлам скидка на чужие trigger-имена |
| R2 Long-body split | asr 606→428, tts 760→408, vlm 614→466, image-generation 609→438, storyboard-manager 559→497, postiz-agent 822→524 (Advanced/Technical разделы → references/); осталось ≥500: 22→17 |
| R3 Tier-3 enrichment | Оставшиеся 60 auto-stub заменены: 20 — реальные примеры извлечены из тел, 20 — примеры уже были в теле, 20 — шаблон по собственному описанию; **auto-stub в топ-левеле: 0** |
| R4 Nested-пилоты | `fix_skills.py --nested <bundle>`: qdrant-skills (26) и claude-seo (28) — все вложенные до MUST; nested PASS 135→189/687 (28%). Очередь остальных бандлов: та же команда по одному |
| R5 Финал | Полный набор зелёный; пуш в PR #4 |

Следующая очередь: nested-пилоты остальных бандлов (pm-skills-phuryn, context-engineering-kit, product-manager-skills-deanpeters, aso-skills, marketing-skills-coreyhaines…), сплит оставшихся 17 длинных тел, ручное обогащение 20 шаблонных примеров Tier-3.

## Раунд 5 (2026-12-26, продолжение)

| Блок | Итог |
|---|---|
| R1 Nested mass | `--nested` по всем бандлам (кроме agno cookbook-фикстур) + superpowers/contentanalysis/frontend-slides/postiz-agent: **494 файла**; симлинк-алиасы postiz/frontend-slides исключены из обоих инструментов; ExtractWisdom → extract-wisdom. Nested PASS: 189→**682/685 (99,6%)**, падают только 3 agno-фикстуры |
| R2 Long-body tranche 2 | web-reader 1168→594, video-generation 1110→669, video-understand 943→430, web-search 940→446, image-edit 929→409, llm 884→537, image-understand 882→390, pdf 953→761, market-research-reports 934→701, marketing-mode 728→425, nanobanana-ppt 719→457, email-marketing-bible 711→362, linear-skill 706→467, seo-content-writer 684→537, humanizer 584→527. Тел ≥500: 17→**9** |
| R3 Исключения (осознанно) | last30days (1699): сквозной последовательный агентный воркфлоу — сплит ломает исполнение; pdf/market-research/video-generation/web-reader: оставшиеся тела — ядро (production lines / report structure / best practices), справочные хвосты уже вынесены |

Следующая очередь: ручная доводка 20 шаблонных Tier-3 примеров, дальнейший сплит 9 оставшихся длинных тел только по находке новых справочных разделов, agno-фикстуры не трогаем принципиально.
