# Agnes Video

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/agnes.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=agnes)

> Video model from Agnes AI, built by Singapore's Sapiens Technology. 3.0 Preview is text-to-video only, up to 15 s at 1080p with sound; 2.5 also takes frames and references.

| | |
|---|---|
| **Latest** | 3.0 Preview |
| **Released** | 2026-12 |
| **Status** | Preview |
| **By** | Agnes AI |
| **Where to use** | Agnes API |
| **Pricing** | API $0.08 per s (3.0); from $0.025 (2.5) |
| **Clip length** | 3.0: up to 15 s; 2.5: 4–12 s |
| **Resolution** | 3.0: 1080p; 2.5: 720p–2K |
| **Sound** | Generated with the video |
| **Inputs** | Text only, Image to video, Multiple references |

Artificial Analysis lists 3.0 as built on MiniMax H3 and 2.5 on LTX-2.5. The prompt guide is for 2.5.

## How to prompt Agnes Video

**Formula**

```text
[Subject and setting]. [Action and change]. Camera: [move or shot size]. Style: [light, color, mood]. Sound: [ambience or action sounds]. Keep [what must not change].
```

**Do**

- Write in order: subject and setting, action, camera, style, sound, what must stay the same.
- Name the camera move or shot size: push, pan, tracking, fixed.
- In reference mode, name each file and its job, e.g. "Use <Picture 1> as the character reference."

**Avoid**

- Uploading references without saying how to use them.

[Official guide ↗](https://wiki.agnes-ai.com/en/docs/agnes-video-25) · [Agnes Video ↗](https://platform.agnes-ai.com)

<sub>Last updated 2026-12-22.</sub>
