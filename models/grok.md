# Grok

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/grok.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=grok)

> SpaceXSI's (formerly xAI) main model for coding and long tasks; it makes video by writing code, while Grok Imagine generates video directly. Output costs $6 per million tokens, well below the Claude, GPT and Gemini flagships.

| | |
|---|---|
| **Latest** | 4.7 |
| **Released** | 2026-09-21 |
| **Status** | Available |
| **By** | SpaceXSI (xAI) |
| **Where to use** | Cursor, Grok Build (default model, all plans), API grok-4.7 |
| **Pricing** | $2 in / $6 out per 1M; $4 / $12 above 200K input |

## How to prompt Grok

**Formula**

```text
Build a [length] s, [size], [fps] fps video in [Remotion / canvas / Manim] for [audience].
Beats:
1. 0-[a] s: [action]
2. [a]-[b] s: [action]
3. [b]-[end] s: [action and final frame]
On-screen text, word for word: "[...]"
Style: [colours, fonts, motion]
Deliver: the project, the render command, and stills at [t1] and [t2].
Check the stills for overlap and cut-off text before you finish.
```

**Do**

- Set reasoning.effort on every request (high is the default); try xhigh for hard 3D or physics scenes.
- Stream long scene code and allow at least 900 seconds per request.
- Use the Responses API and send the encrypted reasoning back, so follow-up edits build on earlier thinking.
- Keep temperature near 0.7 and top_p near 0.95, as SpaceXSI advises.
- In Grok Build, install Remotion's plugin to set up video projects.

**Avoid**

- Expecting a video file from Grok 4.7; it returns text, and Grok Imagine is the video model.
- Treating an "incomplete" response as finished code; it was cut off.
- Using Chat Completions for multi-turn edits; the model's reasoning is lost between turns.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Numbered beats, one exact formula on screen and two stills to check.**

```text
Build a 10 s, 1280x720, 30 fps video in Manim for high-school students.
Beats:
1. 0-3 s: a unit circle; a radius starts turning.
2. 3-8 s: the height of the radius tip traces a sine wave to the right.
3. 8-10 s: bracket one full period; hold.
On-screen text, word for word: "height = sin(angle)"
Style: dark slate background, chalk-yellow curve.
Deliver the script, the render command, and stills at 2 s and 9 s.
```

[Official guide ↗](https://docs.grok.com/developers/model-capabilities/text/best-practices) · [Grok ↗](https://spacexsi.com/news/grok-4-7)

<sub>Last updated 2026-12-22.</sub>
