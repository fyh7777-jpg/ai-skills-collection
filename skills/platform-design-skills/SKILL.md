---
name: platform-design-skills
description: >
  Bundle index: 8 nested skills (android, ios, ipados, macos, tvos,
  visionos…). Use when the user needs one of these skills or mentions platform
  design skills: open exactly one nested SKILL.md from the table below.
version: 1.0.0
tags: [bundle, platform, design]
trigger: platform-design-skills, android, ios, ipados, macos, tvos, visionos, watchos, web
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# platform-design-skills — индекс бандла

Это **не один навык**, а пакет из 8 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй platform-design-skills.
[Задача; нужен вложенный навык: android]
```

## Пример

### Вход
```
Используй platform-design-skills.
Нужно: android.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)
- `AGENTS.md` — точка входа пакета (AGENTS.md)
- `CLAUDE.md` — точка входа пакета (CLAUDE.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `android` | `skills/android/SKILL.md` | Material Design 3 and Android platform guidelines. Use when building Android apps with Jetpack Compose or XML  |
| `ios` | `skills/ios/SKILL.md` | Apple Human Interface Guidelines for iPhone. Use when building, reviewing, or refactoring SwiftUI/UIKit interf |
| `ipados` | `skills/ipados/SKILL.md` | Apple Human Interface Guidelines for iPad. Use when building iPad-optimized interfaces, implementing multitask |
| `macos` | `skills/macos/SKILL.md` | Apple Human Interface Guidelines for Mac. Use when building macOS apps with SwiftUI or AppKit, implementing me |
| `tvos` | `skills/tvos/SKILL.md` | Apple Human Interface Guidelines for Apple TV. Use when building tvOS apps with focus-based navigation, Siri R |
| `visionos` | `skills/visionos/SKILL.md` | Apple Human Interface Guidelines for Apple Vision Pro. Use when building spatial computing apps, implementing  |
| `watchos` | `skills/watchos/SKILL.md` | Apple Human Interface Guidelines for Apple Watch. Use when building watchOS apps, complications, or workout fe |
| `web` | `skills/web/SKILL.md` | Web platform design and accessibility guidelines. Use when building web interfaces, auditing accessibility, im |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `skills/android/SKILL.md` | Вложенный навык |
| `skills/ios/SKILL.md` | Вложенный навык |
| `skills/ipados/SKILL.md` | Вложенный навык |
| `skills/macos/SKILL.md` | Вложенный навык |
| `skills/tvos/SKILL.md` | Вложенный навык |
| `skills/visionos/SKILL.md` | Вложенный навык |
| `skills/watchos/SKILL.md` | Вложенный навык |
| `skills/web/SKILL.md` | Вложенный навык |
