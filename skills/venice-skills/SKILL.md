---
name: venice-skills
description: >
  Bundle index: 20 nested skills (venice-api-keys, venice-api-overview,
  venice-audio-music, venice-audio-speech, venice-audio-transcription,
  venice-augment…). Use when the user needs one of these skills or mentions
  venice skills: open exactly one nested SKILL.md from the table below.
version: 1.0.0
tags: [bundle, venice, skills]
trigger: >
  venice-skills, venice-api-keys, venice-api-overview, venice-audio-music,
  venice-audio-speech, venice-audio-transcription, venice-augment,
  venice-auth, venice-billing, venice-characters
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# venice-skills — индекс бандла

Это **не один навык**, а пакет из 20 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй venice-skills.
[Задача; нужен вложенный навык: venice-api-keys]
```

## Пример

### Вход
```
Используй venice-skills.
Нужно: venice-api-keys.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `venice-api-keys` | `skills/venice-api-keys/SKILL.md` | Manage Venice API keys. Covers GET/POST/PATCH/DELETE /api_keys, GET /api_keys/{id}, GET /api_keys/rate_limits, |
| `venice-api-overview` | `skills/venice-api-overview/SKILL.md` | High-level map of the Venice.ai API - base URL, authentication modes, endpoint categories, response headers, p |
| `venice-audio-music` | `skills/venice-audio-music/SKILL.md` | Async music / audio-track generation via Venice. Covers the /audio/quote + /audio/queue + /audio/retrieve + /a |
| `venice-audio-speech` | `skills/venice-audio-speech/SKILL.md` | Generate speech from text via POST /audio/speech. Covers TTS models (Kokoro, Qwen 3, xAI, Inworld, Chatterbox, |
| `venice-audio-transcription` | `skills/venice-audio-transcription/SKILL.md` | Transcribe audio files to text via POST /audio/transcriptions. Covers supported models (Parakeet, Whisper, Wiz |
| `venice-augment` | `skills/venice-augment/SKILL.md` | Venice augmentation endpoints for agent pipelines. Covers POST /augment/text-parser (extract text from PDF/DOC |
| `venice-auth` | `skills/venice-auth/SKILL.md` | Authenticate to the Venice API with a Bearer API key or with an x402 / SIWE wallet. Covers header formats, the |
| `venice-billing` | `skills/venice-billing/SKILL.md` | Venice billing and usage analytics - GET /billing/balance, GET /billing/usage (paginated per-request ledger, J |
| `venice-characters` | `skills/venice-characters/SKILL.md` | Discover and use Venice public characters (persona-driven system prompts with a bound model). Covers GET /char |
| `venice-chat` | `skills/venice-chat/SKILL.md` | Call POST /chat/completions on Venice. Covers the OpenAI-compatible request shape, Venice-only venice_paramete |
| `venice-crypto-rpc` | `skills/venice-crypto-rpc/SKILL.md` | Use Venice as a pay-per-call JSON-RPC proxy to 20+ EVM and Starknet networks. Covers GET /crypto/rpc/networks, |
| `venice-embeddings` | `skills/venice-embeddings/SKILL.md` | Call POST /embeddings on Venice. Covers request shape (input, model, encoding_format, dimensions, user), OpenA |
| `venice-errors` | `skills/venice-errors/SKILL.md` | Handle Venice API errors correctly. Covers the StandardError / DetailedError / ContentViolationError / X402Inf |
| `venice-image-edit` | `skills/venice-image-edit/SKILL.md` | Transform existing images with Venice. Covers POST /image/edit (prompt-driven single-image edit), /image/multi |
| `venice-image-generate` | `skills/venice-image-generate/SKILL.md` | Generate images with Venice. Covers POST /image/generate (Venice-native), POST /images/generations (OpenAI-com |
| `venice-models` | `skills/venice-models/SKILL.md` | Discover Venice models, their capabilities, constraints, and pricing. Covers GET /models (with ?type filter),  |
| `venice-responses` | `skills/venice-responses/SKILL.md` | Use Venice's Alpha POST /responses endpoint - an OpenAI-compatible Responses API with typed output blocks (rea |
| `venice-video` | `skills/venice-video/SKILL.md` | Generate and transcribe videos via Venice. Covers the async /video/quote + /video/queue + /video/retrieve + /v |
| `venice-x402` | `skills/venice-x402/SKILL.md` | Manage Venice x402 wallet credits. Covers POST /x402/top-up (payment discovery + signed USDC settlement), GET  |
| `template` | `template/SKILL.md` | One or two sentences describing exactly when an agent should load this skill and what it covers. Mention the s |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `skills/venice-api-keys/SKILL.md` | Вложенный навык |
| `skills/venice-api-overview/SKILL.md` | Вложенный навык |
| `skills/venice-audio-music/SKILL.md` | Вложенный навык |
| `skills/venice-audio-speech/SKILL.md` | Вложенный навык |
| `skills/venice-audio-transcription/SKILL.md` | Вложенный навык |
| `skills/venice-augment/SKILL.md` | Вложенный навык |
| `skills/venice-auth/SKILL.md` | Вложенный навык |
| `skills/venice-billing/SKILL.md` | Вложенный навык |
| `skills/venice-characters/SKILL.md` | Вложенный навык |
| `skills/venice-chat/SKILL.md` | Вложенный навык |
| `skills/venice-crypto-rpc/SKILL.md` | Вложенный навык |
| `skills/venice-embeddings/SKILL.md` | Вложенный навык |
| `skills/venice-errors/SKILL.md` | Вложенный навык |
| `skills/venice-image-edit/SKILL.md` | Вложенный навык |
| `skills/venice-image-generate/SKILL.md` | Вложенный навык |
| `skills/venice-models/SKILL.md` | Вложенный навык |
| `skills/venice-responses/SKILL.md` | Вложенный навык |
| `skills/venice-video/SKILL.md` | Вложенный навык |
| `skills/venice-x402/SKILL.md` | Вложенный навык |
| `template/SKILL.md` | Вложенный навык |
