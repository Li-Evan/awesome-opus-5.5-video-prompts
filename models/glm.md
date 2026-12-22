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

<sub>Last updated 2026-12-22.</sub>
