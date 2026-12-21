# 06 – Multimodal: sample output

**Date:** 2026-12-21
**Script:** [`06_multimodal.py`](../06_multimodal.py)

## Input

| Setting | Value |
|---|---|
| Model | `google_genai:gemini-3.5-flash-lite` (Gemini API free tier, `GOOGLE_API_KEY`) |
| Prompt | *Describe the contents of this image in one sentence.* |
| Image 1 | URL: `https://www.python.org/static/img/python-logo.png` |
| Image 2 | Disk: `assets/sample_image_small.jpg` (80 KB), sent as base64 |

## Answers

**From URL:**
> An image shows the logo for Python, a programming language, featuring its iconic blue and yellow snake symbol alongside the word "python" written in a faded, silver-gray font.

**From disk:**
> A bright orange tabby cat sits next to an open notebook with a pencil, a potted succulent, and a steaming cup of coffee on a wooden desk.

✅ Both correct (checked against the real images). Total time: ~10 s.

## What we tried first (and why it changed)

| Model | URL image | Base64 image |
|---|---|---|
| `openrouter:nvidia/nemotron-3.5-super-vl:free` | ❌ "No endpoints found that support image URLs" | ❌ timed out (>80 s) |
| `openrouter:google/gemma-4-26b-a4b-it:free` | – | ❌ timed out (>80 s) |
| `google_genai:gemini-2.5-flash` | ❌ 404: model retired | ❌ 404 |
| `google_genai:gemini-3.5-flash-lite` | ✅ 4 s | ✅ 71 s with the 2.2 MB PNG → **~5 s with the 80 KB JPG** |

## Notes

- **Multimodal** = the message `content` is a **list of blocks** (text + image), not one string.
- Two ways to send an image:
  - `{'type': 'image', 'url': ...}`: the provider downloads it (not every provider supports this).
  - `{'type': 'image', 'base64': ..., 'mime_type': 'image/jpeg'}`: you send the bytes yourself as text.
- **Shrink images before sending.** The 2.2 MB original took ~71 s; a 768 px JPG gives the same answer much faster (and costs fewer tokens on paid models).
- Used `response.text` instead of `response.content`: Gemini 3 returns `content` as a list of blocks, and `.text` always gives just the plain answer string.
