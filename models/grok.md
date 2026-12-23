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

## Community cases (5)

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/diegocabezas01/status/2102170004795899965"><img src="https://pbs.twimg.com/amplify_video_thumb/2102079613786632192/img/KsN_D3jOhFVTSdnO?format=webp&amp;name=small" alt="Looping Robot Arm Restacks Colored Blocks on a Shelf" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=diegocabezas01-899965">Looping Robot Arm Restacks Colored Blocks on a Shelf</a></b><br><sub>Grok 4.7 · @diegocabezas01 · 🔖 7</sub><br>A rail-mounted robot arm picks up and restacks colored cubes on a wooden shelf in a soft flat illustration style. Grok 4.7 at xhigh wrote it from a one-line prompt, starting in an empty folder through the Grok Build CLI.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Daniel_Farinax/status/2087897669067026888"><img src="https://pbs.twimg.com/amplify_video_thumb/2087896259831164928/img/yZ7VzdruNY4qUpql?format=webp&amp;name=small" alt="Exploded turbofan engine ignites with roar and heat" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=daniel_farinax-026888">Exploded turbofan engine ignites with roar and heat</a></b><br><sub>Grok 4.6 · @Daniel_Farinax · 🔖 337</sub><br>A turbofan pulls apart into fan, compressor and turbine stages, then lights up with glowing heat, spinning spools and engine noise. Grok 4.6 modeled everything procedurally in Three.js.</td><td width="33%" valign="top"><a href="https://x.com/Daniel_Farinax/status/2102108210928796066"><img src="https://pbs.twimg.com/amplify_video_thumb/2102106820223418369/img/znOQ6ulD1XtY5-tv?format=webp&amp;name=small" alt="A gold watch comes apart while still ticking" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=daniel_farinax-796066">A gold watch comes apart while still ticking</a></b><br><sub>Grok 4.7 · @Daniel_Farinax · 🔖 12</sub><br>A green-dial gold watch separates into bezel, date ring and gear plates, then closes up again while its movement keeps running. Grok 4.7 generated it from scratch using Grok Build.</td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/cherry_mx_reds/status/2102098340699668865"><img src="https://pbs.twimg.com/amplify_video_thumb/2102098154581561344/img/-z8RT2hxh93nFTKl?format=webp&amp;name=small" alt="Brass Orrery Modeled and Lit in Blender" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=cherry_mx_reds-668865">Brass Orrery Modeled and Lit in Blender</a></b><br><sub>Grok 4.7 · @cherry_mx_reds · 🔖 114</sub><br>A polished brass orrery with a glowing center and small orbiting spheres turns on a dark stage. Grok 4.7 chose the subject itself and built it in Blender, told only to pick a job that would take around ten minutes.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/DannyLimanseta/status/2089023171672609084"><img src="https://pbs.twimg.com/amplify_video_thumb/2089020813244813312/img/t66s5TpjihaN8sg-?format=webp&amp;name=small" alt="Horde shooter torches thousands with a flamethrower" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dannylimanseta-609084">Horde shooter torches thousands with a flamethrower</a></b><br><sub>Grok 4.6 · @DannyLimanseta · 🔖 171</sub><br>A lone fighter blasts waves of enemies with guns and a flamethrower while a giant brute looms before a castle. Grok 4.6 coded the Three.js game, interface, effects and sounds; character models came from Meshy.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
