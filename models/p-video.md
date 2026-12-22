# P-Video

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/p-video.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=p-video)

> Pruna's low-cost video models with sound, made for API use. 2 takes text, images or audio for up to 20 s; 2 Pro is built on MiniMax H3.

| | |
|---|---|
| **Latest** | 2 / 2 Pro |
| **Released** | 2026-09 |
| **Status** | Available |
| **By** | Pruna AI |
| **Where to use** | Pruna API |
| **Pricing** | 2: $0.025 per s at 720p (draft $0.015); 2 Pro from $0.01 |
| **Clip length** | 2: 1–20 s; 2 Pro: 5–15 s |
| **Resolution** | 2: 720p/1080p; 2 Pro: 480p/768p, upscaled to 4K |
| **Sound** | Generated; 2 also accepts input audio |
| **Inputs** | Text only, Image to video, Multiple references |

Prompt upsampling is on by default. The release month is 2 Pro's, as listed by Artificial Analysis.

## How to prompt P-Video

**Formula**

```text
[Subject] [action] in [environment]. [Shot type and camera move]. [Style]. [Lighting and mood]. Audio: [sound].
```

**Do**

- Cover subject, action, environment, shot type, style and context.
- Describe the shot: angle, camera movement and speed.
- End with an "Audio:" sentence for the sound, as Pruna's examples do.

**Avoid**

- Elements that contradict each other.
- Vague or abstract wording; results become unpredictable.

[Official guide ↗](https://www.pruna.ai/blog/prompting-guide-vision) · [P-Video ↗](https://www.pruna.ai/p-video-2)

<sub>Last updated 2026-12-22.</sub>
