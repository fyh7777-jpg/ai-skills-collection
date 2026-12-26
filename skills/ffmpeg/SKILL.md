---
name: ffmpeg
description: Use this skill for media processing with ffmpeg/ffprobe — inspect, convert, trim, resize, compress, extract frames/audio, replace audio, mute, make GIFs, add subtitles/overlays, and combine videos. Triggers on 'combine these videos', 'merge my clips', 'join these videos together', 'put them end to end', 'stitch the clips into one video', 'concatenate these files', 'make one long video from these parts', 'append the second video to the first', 'chain these videos', 'compress video', 'extract audio', 'resize video', 'make gif', 'remove audio', 'thumbnail', 'storyboard', 'slideshow', 'social-media crop', 'codec settings', 'crf', 'preset', 'stream mapping', 'ffmpeg troubleshooting'.
version: 1.0.0
tags: [ffmpeg, ai-skill]
trigger: ffmpeg
tools: []
---

# FFmpeg Media Processing

Use `ffmpeg` and `ffprobe` for all media tasks. Prefer non-destructive operations and always verify with ffprobe before and after.

## Quick Patterns

- Inspect: `ffprobe -v quiet -print_format json -show_format -show_streams input.mp4`
- Convert: `ffmpeg -i input.mov -c:v libx264 -crf 23 -c:a aac output.mp4`
- Trim: `ffmpeg -ss 00:00:10 -to 00:00:30 -i input.mp4 -c copy clip.mp4`
- Concat: create file list then `ffmpeg -f concat -safe 0 -i list.txt -c copy out.mp4`
- Extract audio: `ffmpeg -i video.mp4 -vn -acodec copy audio.aac`
- GIF: `ffmpeg -i input.mp4 -vf "fps=10,scale=480:-1:flags=lanczos" -c:v gif out.gif`

See references/recipes.md for more recipes.

## Как использовать

```
Используй ffmpeg.
Use this skill for media processing with ffmpeg/ffprobe — inspect, convert, trim, resize, compress, extract frames/audio, replace audio, mute, make.
```

## Пример

### Вход
```
Используй ffmpeg.
Use this skill for media processing with ffmpeg/ffprobe — inspect, convert, trim, resize, compress, extract frames/audio, replace audio, mute, make.
```

### Выход
Результат строго по назначению выше (Use this skill for media processing with ffmpeg/ffprobe — inspect, convert, trim, resize, compress, extract frames/audio, replace audio, mute, make); проверка — по разделу «Ограничения».

## Ограничения

- Работай только внутри назначения навыка: Use this skill for media processing with ffmpeg/ffprobe — inspect, convert, trim, resize, compress, extract frames/audio, replace audio, mute, make. Задачи вне области — назови и подбери профильный навык через `scripts/route.py`.
- Не выдумывай факты, API и результаты проверок; непроверенное помечай «не проверено».
- Перед завершением сверь результат с запросом и покажи доказательства проверки.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Основная инструкция (этот файл) |
