---
name: resume-skills
description: >
  Bundle index: 27 nested skills (executive-resume-writer,
  interview-prep-generator, job-description-analyzer,
  linkedin-profile-optimizer, offer-comparison-analyzer,
  portfolio-case-study-writer…). Use when the user needs one of these skills
  or mentions resume skills: open exactly one nested SKILL.md from the table
  below.
version: 1.0.0
tags: [bundle, resume, skills]
trigger: >
  resume-skills, executive-resume-writer, interview-prep-generator,
  job-description-analyzer, linkedin-profile-optimizer,
  offer-comparison-analyzer, portfolio-case-study-writer,
  reference-list-builder, academic-cv-builder, career-changer-translator
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# resume-skills — индекс бандла

Это **не один навык**, а пакет из 27 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй resume-skills.
[Задача; нужен вложенный навык: executive-resume-writer]
```

## Пример

### Вход
```
Используй resume-skills.
Нужно: executive-resume-writer.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `executive-resume-writer` | `.agents/skills/executive-resume-writer/SKILL.md` | Create C-suite and VP level resumes emphasizing strategic leadership. Use when the user asks for executive res |
| `interview-prep-generator` | `.agents/skills/interview-prep-generator/SKILL.md` | Generate STAR stories, practice questions, and talking points from resume. Use when the user asks for intervie |
| `job-description-analyzer` | `.agents/skills/job-description-analyzer/SKILL.md` | Analyze job postings, calculate match scores, identify gaps, and create application strategy. Use when the use |
| `linkedin-profile-optimizer` | `.agents/skills/linkedin-profile-optimizer/SKILL.md` | Optimize LinkedIn profile for searchability, recruiter visibility, and engagement. Use when the user asks for  |
| `offer-comparison-analyzer` | `.agents/skills/offer-comparison-analyzer/SKILL.md` | Compare multiple job offers side-by-side with total compensation analysis. Use when the user asks for offer co |
| `portfolio-case-study-writer` | `.agents/skills/portfolio-case-study-writer/SKILL.md` | Transform resume bullets into detailed portfolio case studies. Use when the user asks for portfolio case study |
| `reference-list-builder` | `.agents/skills/reference-list-builder/SKILL.md` | Format professional references properly and prepare reference materials. Use when the user asks for reference  |
| `academic-cv-builder` | `skills/academic-cv-builder/SKILL.md` | Format CVs for academic positions with publications, grants, and teaching. Use when the user asks for academic |
| `career-changer-translator` | `skills/career-changer-translator/SKILL.md` | Translate skills from one industry to another, identify transferable skills. Use when the user asks for career |
| `cover-letter-generator` | `skills/cover-letter-generator/SKILL.md` | Create personalized, compelling cover letters from resume and job description. Use when the user asks for cove |
| `creative-portfolio-resume` | `skills/creative-portfolio-resume/SKILL.md` | Balance visual design with ATS compatibility for creative roles. Use when the user asks for creative portfolio |
| `executive-resume-writer` | `skills/executive-resume-writer/SKILL.md` | Create C-suite and VP level resumes emphasizing strategic leadership. Use when the user asks for executive res |
| `interview-prep-generator` | `skills/interview-prep-generator/SKILL.md` | Generate STAR stories, practice questions, and talking points from resume. Use when the user asks for intervie |
| `job-description-analyzer` | `skills/job-description-analyzer/SKILL.md` | Analyze job postings, calculate match scores, identify gaps, and create application strategy. Use when the use |
| `linkedin-profile-optimizer` | `skills/linkedin-profile-optimizer/SKILL.md` | Optimize LinkedIn profile for searchability, recruiter visibility, and engagement. Use when the user asks for  |
| `offer-comparison-analyzer` | `skills/offer-comparison-analyzer/SKILL.md` | Compare multiple job offers side-by-side with total compensation analysis. Use when the user asks for offer co |
| `portfolio-case-study-writer` | `skills/portfolio-case-study-writer/SKILL.md` | Transform resume bullets into detailed portfolio case studies. Use when the user asks for portfolio case study |
| `reference-list-builder` | `skills/reference-list-builder/SKILL.md` | Format professional references properly and prepare reference materials. Use when the user asks for reference  |
| `resume-ats-optimizer` | `skills/resume-ats-optimizer/SKILL.md` | Optimize resumes for Applicant Tracking Systems, check ATS compatibility, and analyze keyword match. Use when  |
| `resume-bullet-writer` | `skills/resume-bullet-writer/SKILL.md` | Transform weak resume bullets into achievement-focused statements with metrics and impact. Use when the user a |
| `resume-formatter` | `skills/resume-formatter/SKILL.md` | Ensure ATS-friendly formatting and create clean scannable layouts. Use when the user asks for resume formatter |
| `resume-quantifier` | `skills/resume-quantifier/SKILL.md` | Find opportunities to add metrics and estimate numbers when exact data unavailable. Use when the user asks for |
| `resume-section-builder` | `skills/resume-section-builder/SKILL.md` | Create targeted resume sections optimized for different experience levels and roles. Use when the user asks fo |
| `resume-tailor` | `skills/resume-tailor/SKILL.md` | Customize resume for specific job postings while maintaining truthfulness. Use when the user asks for resume t |
| `resume-version-manager` | `skills/resume-version-manager/SKILL.md` | Track different resume versions, maintain master resume, manage tailored versions. Use when the user asks for  |
| `salary-negotiation-prep` | `skills/salary-negotiation-prep/SKILL.md` | Research market rates, build negotiation strategy, and create counter-offer scripts. Use when the user asks fo |
| `tech-resume-optimizer` | `skills/tech-resume-optimizer/SKILL.md` | Optimize resumes for software engineering, PM, and technical roles. Use when the user asks for tech resume opt |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `.agents/skills/executive-resume-writer/SKILL.md` | Вложенный навык |
| `.agents/skills/interview-prep-generator/SKILL.md` | Вложенный навык |
| `.agents/skills/job-description-analyzer/SKILL.md` | Вложенный навык |
| `.agents/skills/linkedin-profile-optimizer/SKILL.md` | Вложенный навык |
| `.agents/skills/offer-comparison-analyzer/SKILL.md` | Вложенный навык |
| `.agents/skills/portfolio-case-study-writer/SKILL.md` | Вложенный навык |
| `.agents/skills/reference-list-builder/SKILL.md` | Вложенный навык |
| `skills/academic-cv-builder/SKILL.md` | Вложенный навык |
| `skills/career-changer-translator/SKILL.md` | Вложенный навык |
| `skills/cover-letter-generator/SKILL.md` | Вложенный навык |
| `skills/creative-portfolio-resume/SKILL.md` | Вложенный навык |
| `skills/executive-resume-writer/SKILL.md` | Вложенный навык |
| `skills/interview-prep-generator/SKILL.md` | Вложенный навык |
| `skills/job-description-analyzer/SKILL.md` | Вложенный навык |
| `skills/linkedin-profile-optimizer/SKILL.md` | Вложенный навык |
| `skills/offer-comparison-analyzer/SKILL.md` | Вложенный навык |
| `skills/portfolio-case-study-writer/SKILL.md` | Вложенный навык |
| `skills/reference-list-builder/SKILL.md` | Вложенный навык |
| `skills/resume-ats-optimizer/SKILL.md` | Вложенный навык |
| `skills/resume-bullet-writer/SKILL.md` | Вложенный навык |
| `skills/resume-formatter/SKILL.md` | Вложенный навык |
| `skills/resume-quantifier/SKILL.md` | Вложенный навык |
| `skills/resume-section-builder/SKILL.md` | Вложенный навык |
| `skills/resume-tailor/SKILL.md` | Вложенный навык |
| `skills/resume-version-manager/SKILL.md` | Вложенный навык |
| `skills/salary-negotiation-prep/SKILL.md` | Вложенный навык |
| `skills/tech-resume-optimizer/SKILL.md` | Вложенный навык |
