---
name: image-gen-edit
description: AI image generation and editing via Grok Imagine tools (create_image, edit). Use for generating new images from prompts, editing existing images, combining images, restyling, removing backgrounds, or any visual creation/editing request.
---

# Image Generation & Editing (Grok Imagine)

Use the `create_image` tool for all image generation and editing requests.

- Text-to-image: prompt only
- Edit: pass existing image path/id in `images`
- Combine: up to 4 images
- Aspect ratios: 1:1, 16:9, 9:16, 2:3, 3:2, auto

Always follow the tool schema. Never invent image URLs.
