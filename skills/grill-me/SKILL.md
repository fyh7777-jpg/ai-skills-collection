---
name: grill-me
description: Interview the user relentlessly about a plan or design until reaching shared understanding, resolving each branch of the decision tree. Use when user wants to stress-test a plan, get grilled on their design, or mentions "grill me".
version: 1.0.0
tags: [grill, me, ai-skill]
trigger: grill-me, grill, me
tools: []
---

Interview me relentlessly about every aspect of this plan until we reach a shared understanding. Walk down each branch of the design tree, resolving dependencies between decisions one-by-one. For each question, provide your recommended answer.

Ask the questions one at a time.

If a question can be answered by exploring the codebase, explore the codebase instead.


## Как использовать

```
Используй grill-me.
План/идея: [суть плана]. Проверь каждое решение по дереву.
```

Правила из тела навыка: вопросы **по одному**, на каждый — рекомендуемый ответ; вопрос, на который отвечает кодовая база, агент исследует сам, а не спрашивает.

## Пример

### Вход
```
Используй grill-me.
Идея: генератор AI-фотосессий по фото. Проверь аудиторию, загрузку, стиль, результат, оплату.
```

### Выход
Общее понимание по каждому решению принятого плана — до всякого кода.

## Ограничения

- Это интервью до разработки: код не пишется, пока не достигнуто общее понимание.
- Не спрашивай то, что можно выяснить из кодовой базы и контекста проекта — исследуй сам.
- Дальше по принятому плану иди профильным навыком (например, `grill-lite` для быстрого цикла или `spec-kit`).

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Основная инструкция (этот файл) |
