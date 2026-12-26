---
name: pm-skills-phuryn
description: >
  Bundle index: 65 nested skills (ab-test-analysis, cohort-analysis,
  sql-queries, brainstorm-okrs, create-prd, dummy-dataset…). Use when the user
  needs one of these skills or mentions pm skills phuryn: open exactly one
  nested SKILL.md from the table below.
version: 1.0.0
tags: [bundle, pm, skills]
trigger: >
  pm-skills-phuryn, ab-test-analysis, cohort-analysis, sql-queries,
  brainstorm-okrs, create-prd, dummy-dataset, job-stories, outcome-roadmap,
  pre-mortem
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# pm-skills-phuryn — индекс бандла

Это **не один навык**, а пакет из 65 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй pm-skills-phuryn.
[Задача; нужен вложенный навык: ab-test-analysis]
```

## Пример

### Вход
```
Используй pm-skills-phuryn.
Нужно: ab-test-analysis.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `ab-test-analysis` | `pm-data-analytics/skills/ab-test-analysis/SKILL.md` | Analyze A/B test results with statistical significance, sample size validation, confidence intervals, and ship |
| `cohort-analysis` | `pm-data-analytics/skills/cohort-analysis/SKILL.md` | Perform cohort analysis on user engagement data — retention curves, feature adoption trends, and segment-level |
| `sql-queries` | `pm-data-analytics/skills/sql-queries/SKILL.md` | Generate SQL queries from natural language descriptions. Supports BigQuery, PostgreSQL, MySQL, and other diale |
| `brainstorm-okrs` | `pm-execution/skills/brainstorm-okrs/SKILL.md` | Brainstorm team-level OKRs aligned with company objectives — qualitative objectives with measurable key result |
| `create-prd` | `pm-execution/skills/create-prd/SKILL.md` | Create a Product Requirements Document using a comprehensive 8-section template covering problem, objectives,  |
| `dummy-dataset` | `pm-execution/skills/dummy-dataset/SKILL.md` | Generate realistic dummy datasets for testing with customizable columns, constraints, and output formats (CSV, |
| `job-stories` | `pm-execution/skills/job-stories/SKILL.md` | Create job stories using the 'When [situation], I want to [motivation], so I can [outcome]' format with detail |
| `outcome-roadmap` | `pm-execution/skills/outcome-roadmap/SKILL.md` | Transform an output-focused roadmap into an outcome-focused one that communicates strategic intent. Rewrites i |
| `pre-mortem` | `pm-execution/skills/pre-mortem/SKILL.md` | Run a pre-mortem risk analysis on a PRD or launch plan. Categorizes risks as Tigers (real problems), Paper Tig |
| `prioritization-frameworks` | `pm-execution/skills/prioritization-frameworks/SKILL.md` | Reference guide to 9 prioritization frameworks with formulas, when-to-use guidance, and templates — RICE, ICE, |
| `release-notes` | `pm-execution/skills/release-notes/SKILL.md` | Generate user-facing release notes from tickets, PRDs, or changelogs. Creates clear, engaging summaries organi |
| `retro` | `pm-execution/skills/retro/SKILL.md` | Facilitate a structured sprint retrospective — what went well, what didn't, and prioritized action items with  |
| `sprint-plan` | `pm-execution/skills/sprint-plan/SKILL.md` | Plan a sprint with capacity estimation, story selection, dependency mapping, and risk identification. Use when |
| `stakeholder-map` | `pm-execution/skills/stakeholder-map/SKILL.md` | Build a stakeholder map using a power/interest grid, identify communication strategies per quadrant, and gener |
| `summarize-meeting` | `pm-execution/skills/summarize-meeting/SKILL.md` | Summarize a meeting transcript into structured notes with date, participants, topic, key decisions, summary po |
| `test-scenarios` | `pm-execution/skills/test-scenarios/SKILL.md` | Create comprehensive test scenarios from user stories with test objectives, starting conditions, user roles, s |
| `user-stories` | `pm-execution/skills/user-stories/SKILL.md` | Create user stories following the 3 C's (Card, Conversation, Confirmation) and INVEST criteria with descriptio |
| `wwas` | `pm-execution/skills/wwas/SKILL.md` | Create product backlog items in Why-What-Acceptance format — independent, valuable, testable items with strate |
| `beachhead-segment` | `pm-go-to-market/skills/beachhead-segment/SKILL.md` | Identify the first beachhead market segment for a product launch. Evaluates segments against burning pain, wil |
| `competitive-battlecard` | `pm-go-to-market/skills/competitive-battlecard/SKILL.md` | Create sales-ready competitive battlecards comparing your product against a specific competitor — positioning, |
| `growth-loops` | `pm-go-to-market/skills/growth-loops/SKILL.md` | Identify growth loops (flywheels) for sustainable traction. Evaluates 5 loop types: Viral, Usage, Collaboratio |
| `gtm-motions` | `pm-go-to-market/skills/gtm-motions/SKILL.md` | Identify the best GTM motions and tools across 7 motion types: Inbound, Outbound, Paid Digital, Community, Par |
| `gtm-strategy` | `pm-go-to-market/skills/gtm-strategy/SKILL.md` | Create a go-to-market strategy covering marketing channels, messaging, success metrics, and launch timeline. U |
| `ideal-customer-profile` | `pm-go-to-market/skills/ideal-customer-profile/SKILL.md` | Identify the Ideal Customer Profile (ICP) from research data with demographics, behaviors, JTBD, and needs. Us |
| `competitor-analysis` | `pm-market-research/skills/competitor-analysis/SKILL.md` | Analyze competitors with strengths, weaknesses, and differentiation opportunities. Identifies direct competito |
| `customer-journey-map` | `pm-market-research/skills/customer-journey-map/SKILL.md` | Create an end-to-end customer journey map with stages, touchpoints, emotions, pain points, and opportunities.  |
| `market-segments` | `pm-market-research/skills/market-segments/SKILL.md` | Identify 3-5 potential customer segments with demographics, JTBD, and product fit analysis. Use when exploring |
| `market-sizing` | `pm-market-research/skills/market-sizing/SKILL.md` | Estimate market size using TAM, SAM, and SOM with top-down and bottom-up approaches. Use when sizing a market  |
| `sentiment-analysis` | `pm-market-research/skills/sentiment-analysis/SKILL.md` | Analyze user feedback data to identify segments with sentiment scores, JTBD, and product satisfaction insights |
| `user-personas` | `pm-market-research/skills/user-personas/SKILL.md` | Create refined user personas from research data — 3 personas with JTBD, pains, gains, and unexpected insights. |
| `user-segmentation` | `pm-market-research/skills/user-segmentation/SKILL.md` | Segment users from feedback data based on behavior, JTBD, and needs. Identifies at least 3 distinct user segme |
| `marketing-ideas` | `pm-marketing-growth/skills/marketing-ideas/SKILL.md` | Generate 5 creative, cost-effective marketing ideas with channels, messaging, and engagement rationale. Use wh |
| `north-star-metric` | `pm-marketing-growth/skills/north-star-metric/SKILL.md` | Define a North Star Metric and 3-5 supporting input metrics that form a metrics constellation. Classify the bu |
| `positioning-ideas` | `pm-marketing-growth/skills/positioning-ideas/SKILL.md` | Brainstorm product positioning ideas differentiated from competitors. Identifies top competitors and generates |
| `product-name` | `pm-marketing-growth/skills/product-name/SKILL.md` | Brainstorm 5 unique, memorable product names with rationale aligned to brand values and target audience. Use w |
| `value-prop-statements` | `pm-marketing-growth/skills/value-prop-statements/SKILL.md` | Generate value proposition statements for marketing, sales, and onboarding from existing value propositions. U |
| `analyze-feature-requests` | `pm-product-discovery/skills/analyze-feature-requests/SKILL.md` | Analyze and prioritize a list of feature requests by theme, strategic alignment, impact, effort, and risk. Use |
| `brainstorm-experiments-existing` | `pm-product-discovery/skills/brainstorm-experiments-existing/SKILL.md` | Design experiments to test assumptions for an existing product — prototypes, A/B tests, spikes, and other low- |
| `brainstorm-experiments-new` | `pm-product-discovery/skills/brainstorm-experiments-new/SKILL.md` | Design lean startup experiments (pretotypes) for a new product. Creates XYZ hypotheses and suggests low-effort |
| `brainstorm-ideas-existing` | `pm-product-discovery/skills/brainstorm-ideas-existing/SKILL.md` | Brainstorm product ideas for an existing product using multi-perspective ideation from PM, Designer, and Engin |
| `brainstorm-ideas-new` | `pm-product-discovery/skills/brainstorm-ideas-new/SKILL.md` | Brainstorm feature ideas for a new product in initial discovery from PM, Designer, and Engineer perspectives.  |
| `identify-assumptions-existing` | `pm-product-discovery/skills/identify-assumptions-existing/SKILL.md` | Identify risky assumptions for a feature idea in an existing product across Value, Usability, Viability, and F |
| `identify-assumptions-new` | `pm-product-discovery/skills/identify-assumptions-new/SKILL.md` | Identify risky assumptions for a new product idea across 8 risk categories including Go-to-Market, Strategy, a |
| `interview-script` | `pm-product-discovery/skills/interview-script/SKILL.md` | Create a structured customer interview script with JTBD probing questions, warm-up, core exploration, and wrap |
| `metrics-dashboard` | `pm-product-discovery/skills/metrics-dashboard/SKILL.md` | Define and design a product metrics dashboard with key metrics, data sources, visualization types, and alert t |
| `opportunity-solution-tree` | `pm-product-discovery/skills/opportunity-solution-tree/SKILL.md` | Build an Opportunity Solution Tree (OST) to structure product discovery — map a desired outcome to opportuniti |
| `prioritize-assumptions` | `pm-product-discovery/skills/prioritize-assumptions/SKILL.md` | Prioritize assumptions using an Impact × Risk matrix and suggest experiments for each. Use when triaging a lis |
| `prioritize-features` | `pm-product-discovery/skills/prioritize-features/SKILL.md` | Prioritize a backlog of feature ideas based on impact, effort, risk, and strategic alignment with top 5 recomm |
| `summarize-interview` | `pm-product-discovery/skills/summarize-interview/SKILL.md` | Summarize a customer interview transcript into a structured template with JTBD, satisfaction signals, and acti |
| `ansoff-matrix` | `pm-product-strategy/skills/ansoff-matrix/SKILL.md` | Generate an Ansoff Matrix analysis mapping growth strategies across market penetration, market development, pr |
| `business-model` | `pm-product-strategy/skills/business-model/SKILL.md` | Generate a Business Model Canvas with all 9 building blocks. Use when creating a business model, documenting h |
| `lean-canvas` | `pm-product-strategy/skills/lean-canvas/SKILL.md` | Generate a Lean Canvas with problem, solution, metrics, cost structure, UVP, unfair advantage, channels, segme |
| `monetization-strategy` | `pm-product-strategy/skills/monetization-strategy/SKILL.md` | Brainstorm 3-5 monetization strategies with audience fit, risks, and validation experiments. Use when explorin |
| `pestle-analysis` | `pm-product-strategy/skills/pestle-analysis/SKILL.md` | Perform a PESTLE analysis covering Political, Economic, Social, Technological, Legal, and Environmental factor |
| `porters-five-forces` | `pm-product-strategy/skills/porters-five-forces/SKILL.md` | Perform Porter's Five Forces analysis — competitive rivalry, supplier power, buyer power, threat of substitute |
| `pricing-strategy` | `pm-product-strategy/skills/pricing-strategy/SKILL.md` | Analyze and design pricing strategies including pricing models, competitive pricing analysis, willingness-to-p |
| `product-strategy` | `pm-product-strategy/skills/product-strategy/SKILL.md` | Create a comprehensive product strategy using the 9-section Product Strategy Canvas — vision, segments, costs, |
| `product-vision` | `pm-product-strategy/skills/product-vision/SKILL.md` | Brainstorm an inspiring, achievable, and emotional product vision that motivates teams and aligns stakeholders |
| `startup-canvas` | `pm-product-strategy/skills/startup-canvas/SKILL.md` | Generate a Startup Canvas combining Product Strategy (9 sections) and Business Model (costs + revenue) for a n |
| `swot-analysis` | `pm-product-strategy/skills/swot-analysis/SKILL.md` | Perform a detailed SWOT analysis — strengths, weaknesses, opportunities, and threats with actionable recommend |
| `value-proposition` | `pm-product-strategy/skills/value-proposition/SKILL.md` | Design a detailed value proposition using a 6-part JTBD template — Who, Why, What before, How, What after, Alt |
| `draft-nda` | `pm-toolkit/skills/draft-nda/SKILL.md` | Draft a detailed Non-Disclosure Agreement between two parties covering information types, jurisdiction, and cl |
| `grammar-check` | `pm-toolkit/skills/grammar-check/SKILL.md` | Identify grammar, logical, and flow errors in text and suggest targeted fixes without rewriting the entire tex |
| `privacy-policy` | `pm-toolkit/skills/privacy-policy/SKILL.md` | Draft a detailed privacy policy covering data types, jurisdiction, GDPR and compliance considerations, and cla |
| `review-resume` | `pm-toolkit/skills/review-resume/SKILL.md` | Comprehensive PM resume review and tailoring against 10 best practices including XYZ+S formula, keyword optimi |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `pm-data-analytics/skills/ab-test-analysis/SKILL.md` | Вложенный навык |
| `pm-data-analytics/skills/cohort-analysis/SKILL.md` | Вложенный навык |
| `pm-data-analytics/skills/sql-queries/SKILL.md` | Вложенный навык |
| `pm-execution/skills/brainstorm-okrs/SKILL.md` | Вложенный навык |
| `pm-execution/skills/create-prd/SKILL.md` | Вложенный навык |
| `pm-execution/skills/dummy-dataset/SKILL.md` | Вложенный навык |
| `pm-execution/skills/job-stories/SKILL.md` | Вложенный навык |
| `pm-execution/skills/outcome-roadmap/SKILL.md` | Вложенный навык |
| `pm-execution/skills/pre-mortem/SKILL.md` | Вложенный навык |
| `pm-execution/skills/prioritization-frameworks/SKILL.md` | Вложенный навык |
| `pm-execution/skills/release-notes/SKILL.md` | Вложенный навык |
| `pm-execution/skills/retro/SKILL.md` | Вложенный навык |
| `pm-execution/skills/sprint-plan/SKILL.md` | Вложенный навык |
| `pm-execution/skills/stakeholder-map/SKILL.md` | Вложенный навык |
| `pm-execution/skills/summarize-meeting/SKILL.md` | Вложенный навык |
| `pm-execution/skills/test-scenarios/SKILL.md` | Вложенный навык |
| `pm-execution/skills/user-stories/SKILL.md` | Вложенный навык |
| `pm-execution/skills/wwas/SKILL.md` | Вложенный навык |
| `pm-go-to-market/skills/beachhead-segment/SKILL.md` | Вложенный навык |
| `pm-go-to-market/skills/competitive-battlecard/SKILL.md` | Вложенный навык |
| `pm-go-to-market/skills/growth-loops/SKILL.md` | Вложенный навык |
| `pm-go-to-market/skills/gtm-motions/SKILL.md` | Вложенный навык |
| `pm-go-to-market/skills/gtm-strategy/SKILL.md` | Вложенный навык |
| `pm-go-to-market/skills/ideal-customer-profile/SKILL.md` | Вложенный навык |
| `pm-market-research/skills/competitor-analysis/SKILL.md` | Вложенный навык |
| `pm-market-research/skills/customer-journey-map/SKILL.md` | Вложенный навык |
| `pm-market-research/skills/market-segments/SKILL.md` | Вложенный навык |
| `pm-market-research/skills/market-sizing/SKILL.md` | Вложенный навык |
| `pm-market-research/skills/sentiment-analysis/SKILL.md` | Вложенный навык |
| `pm-market-research/skills/user-personas/SKILL.md` | Вложенный навык |
| `pm-market-research/skills/user-segmentation/SKILL.md` | Вложенный навык |
| `pm-marketing-growth/skills/marketing-ideas/SKILL.md` | Вложенный навык |
| `pm-marketing-growth/skills/north-star-metric/SKILL.md` | Вложенный навык |
| `pm-marketing-growth/skills/positioning-ideas/SKILL.md` | Вложенный навык |
| `pm-marketing-growth/skills/product-name/SKILL.md` | Вложенный навык |
| `pm-marketing-growth/skills/value-prop-statements/SKILL.md` | Вложенный навык |
| `pm-product-discovery/skills/analyze-feature-requests/SKILL.md` | Вложенный навык |
| `pm-product-discovery/skills/brainstorm-experiments-existing/SKILL.md` | Вложенный навык |
| `pm-product-discovery/skills/brainstorm-experiments-new/SKILL.md` | Вложенный навык |
| `pm-product-discovery/skills/brainstorm-ideas-existing/SKILL.md` | Вложенный навык |
| `pm-product-discovery/skills/brainstorm-ideas-new/SKILL.md` | Вложенный навык |
| `pm-product-discovery/skills/identify-assumptions-existing/SKILL.md` | Вложенный навык |
| `pm-product-discovery/skills/identify-assumptions-new/SKILL.md` | Вложенный навык |
| `pm-product-discovery/skills/interview-script/SKILL.md` | Вложенный навык |
| `pm-product-discovery/skills/metrics-dashboard/SKILL.md` | Вложенный навык |
| `pm-product-discovery/skills/opportunity-solution-tree/SKILL.md` | Вложенный навык |
| `pm-product-discovery/skills/prioritize-assumptions/SKILL.md` | Вложенный навык |
| `pm-product-discovery/skills/prioritize-features/SKILL.md` | Вложенный навык |
| `pm-product-discovery/skills/summarize-interview/SKILL.md` | Вложенный навык |
| `pm-product-strategy/skills/ansoff-matrix/SKILL.md` | Вложенный навык |
| `pm-product-strategy/skills/business-model/SKILL.md` | Вложенный навык |
| `pm-product-strategy/skills/lean-canvas/SKILL.md` | Вложенный навык |
| `pm-product-strategy/skills/monetization-strategy/SKILL.md` | Вложенный навык |
| `pm-product-strategy/skills/pestle-analysis/SKILL.md` | Вложенный навык |
| `pm-product-strategy/skills/porters-five-forces/SKILL.md` | Вложенный навык |
| `pm-product-strategy/skills/pricing-strategy/SKILL.md` | Вложенный навык |
| `pm-product-strategy/skills/product-strategy/SKILL.md` | Вложенный навык |
| `pm-product-strategy/skills/product-vision/SKILL.md` | Вложенный навык |
| `pm-product-strategy/skills/startup-canvas/SKILL.md` | Вложенный навык |
| `pm-product-strategy/skills/swot-analysis/SKILL.md` | Вложенный навык |
| `pm-product-strategy/skills/value-proposition/SKILL.md` | Вложенный навык |
| `pm-toolkit/skills/draft-nda/SKILL.md` | Вложенный навык |
| `pm-toolkit/skills/grammar-check/SKILL.md` | Вложенный навык |
| `pm-toolkit/skills/privacy-policy/SKILL.md` | Вложенный навык |
| `pm-toolkit/skills/review-resume/SKILL.md` | Вложенный навык |
