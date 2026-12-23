# Higgsfield Cinema Studio

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/higgsfield.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=higgsfield)

> A production workspace that runs Seedance and other video models, with menus for camera, lens, lighting and pacing. Higgsfield's own DoP model turns an image into a 3 or 5 s preset camera move.

| | |
|---|---|
| **Latest** | 4.0 |
| **Released** | 2026-08-12 |
| **Status** | Available |
| **By** | Higgsfield |
| **Where to use** | higgsfield.ai and API |
| **Pricing** | Credit-based; 5 s at 1080p costs 80 credits |
| **Clip length** | 4-30 s (DoP: 3 or 5 s) |
| **Resolution** | 480p-1080p; API 480p or 720p |
| **Sound** | Generated with the video; can be turned off |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

Cinema Studio is a tool, not a model. Many models on the platform come from other companies.

## How to prompt Higgsfield Cinema Studio

**Formula**

```text
[Framing] on [focal subject] in [place]: [what happens]. [Light source and its direction].
Shot 1 (0.0-[x]s): [action]. Shot 2 ([x]-[y]s): [action].
Audio: [sounds].
```

**Do**

- Name the framing and who the viewer should follow.
- Make prompt and settings agree: with Contre jour lighting, put the light source behind the subject.
- Set Tempo to Single shot when you need one continuous take.
- For multi-shot scenes, time each shot and give it one action.
- Call saved characters and places with @; up to 50 references.
- Test on a 5 s clip and change one setting at a time.

**Avoid**

- Expecting the word “cinematic” or a preset to direct the scene for you.
- Trusting on-screen text or logos; check every frame before publishing.
- Using @ tags in the API; references there are written like <<&lt;image_1>>>.

### Syntax examples

Written for this list to show the syntax; results will vary.

**In the panel: f/1.4 aperture, Practicals lighting, Single shot tempo.**

```text
Medium close-up on a night-shift baker in a dim bakery, flour hanging in the air. She lifts a tray of bread from the oven and smiles as the crust crackles. Warm orange light from the open oven door, the rest of the room cool blue. Audio: crackling crust, oven hum, distant early traffic.
```

[Official guide ↗](https://higgsfield.ai/blog/cinema-studio-4.0-full-tutorial) · [Higgsfield Cinema Studio ↗](https://higgsfield.ai/cinematic-video-generator)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Five-second motion cover reveal (template)

Starts without text, animates title, tagline and button in, and ends exactly on the supplied end frame.

```text
Premium 5-second motion cover reveal, smooth cinematic easing. The scene
starts WITHOUT any text or plates: [SCENE AT START + CONTEXT MOTION — e.g.
"the fluffy lime creature slowly rotates, its fur rippling in the light,
stars drifting"]. Then the title "[TITLE TEXT]" [ENTRANCE MOTION matched to
its typography], the tagline fades up beneath it, and the small rounded pill
button slides in with a soft bounce. All elements ease precisely into their
final positions and the video ends exactly on the provided end frame, holding
still for the last moments. Subtle camera push-in, no flicker, no extra text,
no new objects.
```

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/higgsfield-websites/references/cover-animator.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · © 2026 Higgsfield AI (MIT). Prompts copied unchanged (blockquote markers removed); some are requests to the Higgsfield agent. Chinese translations added.</sub>

### Locked-camera sprite action loop (template)

Same start and end frame plus strict locks on camera, framing and facing make a loopable game sprite.

```text
<one action>. Camera locked, no camera movement, no zoom, subject stays fully in frame, plain static background. The character performs ONLY this action; nothing else happens. The subject keeps facing the same direction for the entire video.
```

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/higgsfield-websites/references/game-2d-animation.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · © 2026 Higgsfield AI (MIT). Prompts copied unchanged (blockquote markers removed); some are requests to the Higgsfield agent. Chinese translations added.</sub>

### Subtle product reveal from a still photo

Image-to-video for ads: one restrained camera move plus 'ambient motion' keeps the product intact.

```text
subtle product reveal, camera slowly pulls back, ambient motion
```

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/COOKBOOK.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · © 2026 Higgsfield AI (MIT). Prompts copied unchanged (blockquote markers removed); some are requests to the Higgsfield agent. Chinese translations added.</sub>

### Handheld neon rainy street from a start image

With a start image, the prompt adds only camera feel and atmosphere.

```text
cinematic handheld shot, neon rainy street
```

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/higgsfield-generate/SKILL.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · © 2026 Higgsfield AI (MIT). Prompts copied unchanged (blockquote markers removed); some are requests to the Higgsfield agent. Chinese translations added.</sub>

### Sketch-guided edit: make the jacket red

Draw-to-video: a marked-up frame and timestamp show where to edit; the words only say what.

```text
make the jacket red
```

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/higgsfield-generate/references/workflows.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · © 2026 Higgsfield AI (MIT). Prompts copied unchanged (blockquote markers removed); some are requests to the Higgsfield agent. Chinese translations added.</sub>

### Four UGC ad angles from one product link

A one-message brief to a video agent: product URL, four ad angles, aspect ratio and length.

```text
Make UGC ads for my product https://shop.example.com/sneakers — try 4 different
angles: organic UGC, unboxing reveal, presenter review, and a TV-spot version.
9:16 for TikTok and Reels. 15 seconds each.
```

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/COOKBOOK.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · © 2026 Higgsfield AI (MIT). Prompts copied unchanged (blockquote markers removed); some are requests to the Higgsfield agent. Chinese translations added.</sub>

### Turn a PDF into a vertical Spanish explainer

Give the source file, length, format and language, and ask to preview styles first.

```text
Turn report.pdf into a one-minute vertical explainer in Spanish. Show me the available styles first.
```

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/COOKBOOK.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · © 2026 Higgsfield AI (MIT). Prompts copied unchanged (blockquote markers removed); some are requests to the Higgsfield agent. Chinese translations added.</sub>

### Weekly founder update from a pasted script

Paste the exact script and set framing, background and tone; placeholders mark what to fill in.

```text
Make a 60-second video of me with this script:

  Hey team — this week we shipped X and started Y. Three things to know:
  one, [...]. Two, [...]. Three, [...]. See you Friday.

Landscape, neutral background, conversational tone.
```

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/COOKBOOK.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · © 2026 Higgsfield AI (MIT). Prompts copied unchanged (blockquote markers removed); some are requests to the Higgsfield agent. Chinese translations added.</sub>

## Community cases (4)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/higgsfield_ai/status/1910455736284721499"><img src="https://pbs.twimg.com/amplify_video_thumb/1910454421755994112/img/0ODh8Mh6xmhTHBSf?format=webp&amp;name=small" alt="Higgsfield Mix stacks camera moves in one shot" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=higgsfield_ai-721499">Higgsfield Mix stacks camera moves in one shot</a></b><br><sub>Higgsfield Cinema Studio DoP · @higgsfield_ai · 🔖 564</sub><br>A fast montage labels motion presets on screen, from a building explosion, an eyes-in push and a lens flare to pairings such as timelapse with FPV and an overhead crane with a crash zoom. Higgsfield released it in April 2025 to launch Mix, which stacks presets in one shot on its own DoP image-to-video model.</td><td width="33%" valign="top"><a href="https://x.com/higgsfield_ai/status/2087609525734183414"><img src="https://pbs.twimg.com/amplify_video_thumb/2087603417481121792/img/A5E88ufd5Bi0Y0g3?format=webp&amp;name=small" alt="Cinema Studio 4 launch film tours its controls" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=higgsfield_ai-183414">Cinema Studio 4 launch film tours its controls</a></b><br><sub>Higgsfield Cinema Studio 4.0 · @higgsfield_ai · 🔖 281</sub><br>A film crew shoots a jungle rope-bridge scene, then the film runs through camera-move presets, lighting setups, hex color palettes, an emotion wheel and a 30-second shot extended into a prequel and sequel. Higgsfield posted it as the launch film for Cinema Studio 4, and its title and end cards name the product.</td><td width="33%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=9MlK5VTMD88"><img src="https://i.ytimg.com/vi/9MlK5VTMD88/maxresdefault.jpg" alt="Weary commuter starts noticing everything red" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-9mlk5vtmd88">Weary commuter starts noticing everything red</a></b><br><sub>Higgsfield Cinema Studio 4.0 · @EN FILM.</sub><br>A tired Tokyo office worker drifts through grey streets until a talk with an old man in a cafe sets him noticing red things and small kindnesses. Hiroki Shioya says all footage was generated inside Higgsfield Cinema Studio with no outside images or references, and only some sound came from Adobe Firefly.</td><td width="33%" valign="top"><a href="https://x.com/Solopopsss/status/2008961579728130159"><img src="https://pbs.twimg.com/amplify_video_thumb/2008961175891968000/img/IP3gSCgOnlnk7Wzd?format=webp&amp;name=small" alt="A grotesque mutation short about egg protein" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=solopopsss-130159">A grotesque mutation short about egg protein</a></b><br><sub>Higgsfield Cinema Studio · @Solopopsss · 🔖 133</sub><br>A gaunt man with huge ears stares in a white-lit room, a glossy egg-like blob quivers on a table and a hulking mutant bares its teeth. The creator says Higgsfield Cinema Studio alone produced this deliberately strange short.</td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
