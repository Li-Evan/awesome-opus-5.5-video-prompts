---
name: video-prompts
description: Find real AI video examples and write better video prompts for a specific model (Veo, Kling, Seedance, Sora, Hailuo, Runway, Claude code-rendered video and more). Use when the user asks for a video prompt, wants a reference for a shot or style, or asks which video model to use. 找视频案例、写视频提示词、挑视频模型时使用。
---

# Video prompts

Data lives in the Awesome AI Video Prompts collection. Read it over HTTP:

- Cases, models and taxonomy: `https://li-evan.github.io/awesome-opus-5.5-video-prompts/site/data.json`
- Full prompts keyed by case id: `https://li-evan.github.io/awesome-opus-5.5-video-prompts/site/prompts.json`

`data.json` holds `entries` (community cases), `open` (openly licensed official prompts), `templates` (fill-in prompts for common jobs, with models that fit), `moves` (camera moves, shot sizes and angles with a phrase for each), `models` (specs, numeric `num` fields such as `max_seconds` or `audio`, official `links.guide` and `prompt_guide`) and `categories`, `styles`, `techniques`, `modes`. In `prompts.json`, `remix_en` / `remix_zh` are our own prompts written from a case's footage.

## How to answer

1. Work out the model (ask only if it changes the answer; otherwise pick by the model's `best` field and say why), the kind of video (`category`), and the look (`styles`, `techniques`).
2. Filter `entries` on those fields and search `title`, `description` and `craft`. Rank by `quality`, then `metrics.bookmarks`.
3. Reply with 3 to 5 references: title, model, what makes it work (`craft`), and the creator's post `url`. Never copy another creator's prompt text; link to the post. Quote full prompts only from `open` (name the license) or entries whose `access` is `full`, with the author and link. You may offer a case's `remix_en` / `remix_zh`, saying it was written from the video by this list, is not the creator's prompt and has not been run.
4. Write a new prompt for the user's idea following the model's `prompt_guide` (formula, tips, avoid); if a `templates` item matches the job, start from it and fill the brackets. Say that results vary between runs.

Specs, prices and limits change often; point to the model's official links before the user spends credits.
