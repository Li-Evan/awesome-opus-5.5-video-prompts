# GLM

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/glm.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=glm)

> Z.ai says it writes code to make and edit videos, build games and model in 3D. It reads images and video, but can think for a very long time before answering.

| | |
|---|---|
| **Latest** | 5.4 |
| **Released** | 2026-11-23 |
| **Status** | Available |
| **By** | Z.ai (Zhipu) |
| **Where to use** | Z.ai API glm-5.4 and GLM Coding Plan; no 5.4 weights yet |
| **Pricing** | $1.40 in / $4.40 out per 1M; Coding Plan from $18 a month |

## How to prompt GLM

**Formula**

```text
Goal: [the video and its job]
Context: [audience, where it plays, assets or existing code]
Constraints: [length] s, [size], [fps] fps, [SVG / Three.js / Remotion], exact text "[...]", [colours]
Plan first, then build.
Beats:
0-[a] s: [...]
[a]-[end] s: [...]
Done when: one command renders the MP4, all text is fully on screen, and [your own check].
```

**Do**

- Give goal, context, constraints and a "done when" line (Z.ai's coding-agent guide).
- For multi-scene work, have it write a shot plan before any code.
- Z.ai recommends temperature 1, top_p 0.95 and reasoning_effort max.
- Attach reference images or video; it reads both.
- Keep lasting rules such as size, fps and style in a project file instead of repeating them.

**Avoid**

- Expecting a quick reply on a hard scene; it can loop in very long thinking.
- Trying to turn thinking off; GLM-5.4 only runs with it on.
- A one-line ask for a multi-scene animation (general practice).

### Syntax examples

Written for this list to show the syntax; results will vary.

**Follows Z.ai's goal, context, constraints and done-when shape, with a planning step.**

```text
Goal: a 30 s explainer on why bridges have expansion joints.
Context: loops on a screen at a city open day, no sound.
Constraints: 1920x1080, 30 fps, SVG animation in one HTML file, labels readable from 3 m.
Plan first, then build.
Beats:
0-8 s: a steel bridge on a cold morning; a gap shows at the joint.
8-20 s: the sun climbs; the deck grows longer and the gap almost closes.
20-26 s: a second bridge with no joint; its deck buckles.
26-30 s: the two side by side.
Text: "Heat makes steel longer" / "The gap gives it room"
Done when: every label stays up at least 3 s and the loop restarts without a jump.
```

[Official guide ↗](https://docs.z.ai/devpack/resources/best-practice) · [GLM ↗](https://docs.z.ai/guides/llm/glm-5.4)

## Community cases (7)

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/superalesha/status/2124930242972156027"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2124930130640318464/pu/img/tGfZLOCkmcBQ9uRd?format=webp&amp;name=small" alt="Crystal caustics and a mirror-decoded candlelit drawing" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=superalesha-156027">Crystal caustics and a mirror-decoded candlelit drawing</a></b><br><sub>GLM 5.4 · @superalesha · 🔖 35</sub><br>One scene splits lamplight through a calcite crystal beside cracked ice; in the other, a mirrored cylinder turns a smeared candlelit drawing into a clear picture. GLM-5.4 wrote both as library-free WebGL2 pages in OpenCode.</td><td width="33%" valign="top"><a href="https://x.com/Smartpigai/status/2127050182949011562"><img src="https://pbs.twimg.com/amplify_video_thumb/2127049813757952000/img/y-VdS2IhiFr-t5oV?format=webp&amp;name=small" alt="A steam train circles a papercraft valley" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=smartpigai-011562">A steam train circles a papercraft valley</a></b><br><sub>GLM 5.4 · @Smartpigai · 🔖 3</sub><br>A red steam train loops a layered cardboard valley of pines, river and village, filmed like a tilt-shift miniature. GLM-5.4 made it with the open-source Papercraft skill, which is linked in the replies.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ivanfioravanti-916153">A 3D pop-up book tours Japan</a></b><br><sub>GLM 5.4 · @ivanfioravanti · 🔖 11</sub><br>Each spread of an interactive book on a wooden table unfolds a new paper landmark, from a Tokyo skyline to Mount Fuji and snowy hills, with fact cards along the way. GLM 5.4 built it at max reasoning effort.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=niklaslenz_ai-071003">Neon cyberpunk harbor built from digits and ASCII</a></b><br><sub>GLM 5.4 · @niklaslenz_ai · ♥ 18</sub><br>A digit-built moon hangs over neon cranes and a sweeping lighthouse, all mirrored in dark water. GLM-5.4 made it from one prompt in 2 hours 40 minutes with no manual fixes.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/atomtanstudio/status/2124846366862327960"><img src="https://pbs.twimg.com/amplify_video_thumb/2124845921376800768/img/vrHbLy6zecSytLIv?format=webp&amp;name=small" alt="A top-hatted T-Rex pedals a penny-farthing through London" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=atomtanstudio-327960">A top-hatted T-Rex pedals a penny-farthing through London</a></b><br><sub>GLM 5.4 · @atomtanstudio · ♥ 4</sub><br>A green dinosaur in a top hat pedals past lamplit shopfronts under a full moon. GLM-5.4 wrote the SVG animation and fixed its misplaced handlebars after studying a video of the creator&#x27;s earlier output frame by frame.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🪞 AI on Itself

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mikeluan123-980521">A Z mascot sings its story in collage</a></b><br><sub>GLM 5.4 · @mikeluan123 · 🔖 74</sub><br>A small Z-shaped mascot reads through papers, stands atop the globe and sings in first person as lyrics type along the bottom, all in textured collage. GLM-5.4 painted it with HTML Canvas and wrote the song, which was produced with Suno.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/fenderespn4/status/2124916359822000444"><img src="https://pbs.twimg.com/amplify_video_thumb/2124915770484461568/img/tQdKlVfWLj_rWgZ1?format=webp&amp;name=small" alt="GLM Codes Its Own Mascot Music Video" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fenderespn4-000444">GLM Codes Its Own Mascot Music Video</a></b><br><sub>GLM 5.4 · @fenderespn4 · 🔖 6</sub><br>A vertical flat-graphics music video of a little over two minutes follows a Z-shaped mascot from a campfire to temple columns and a night sky. Asked in a single sentence, GLM 5.4 spent more than four hours coding it in HTML canvas, set to a Suno song.</td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
