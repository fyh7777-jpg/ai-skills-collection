---
name: imagemagick
description: ImageMagick CLI for image conversion, resize, crop, composite, color adjustment, batch processing, and format conversion. Use when the user asks to resize, convert, watermark, or batch-process images with ImageMagick/convert/magick.
---

# ImageMagick

Use `magick` (or `convert` on older systems) for image operations.

## Common Commands

- Resize: `magick input.png -resize 800x600 output.png`
- Convert format: `magick photo.jpg photo.webp`
- Crop: `magick in.png -crop 400x300+50+50 out.png`
- Composite/watermark: `magick base.png overlay.png -gravity southeast -composite result.png`
- Batch: `magick mogrify -resize 50% *.jpg`

See references/recipes.md for detailed recipes.
