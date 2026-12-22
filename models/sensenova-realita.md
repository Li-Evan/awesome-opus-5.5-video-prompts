# SenseNova-Realita

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/sensenova-realita.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=sensenova-realita)

> SenseTime's real-time digital human model. From one reference image it streams a talking character driven by text, audio or a reference voice, with actions you can change mid-stream.

| | |
|---|---|
| **Latest** | 1.0 |
| **Released** | 2026-12 |
| **Status** | Available |
| **By** | SenseTime |
| **Where to use** | Open code and weights (GitHub, Hugging Face) |
| **Pricing** | Free weights; self-host |
| **Clip length** | Continuous; up to 24 h |
| **Resolution** | 768p or 544p, 24 fps |
| **Sound** | Speech with lip sync |
| **Inputs** | Image to video, Multiple references |

Code is Apache 2.0; weights use the MiniMax H3 community license (US, EU, UK and South Korea need MiniMax's approval). LightX2V's tests reach real time on four (544p) or eight (768p) RTX 5090s; with FP8 presets the two audio-input modes also run on one.

## How to prompt SenseNova-Realita

**Formula**

```text
global_text: <Subject 1> is [identity, clothes, framing, lighting, background].
motion_text: [Shot 1] Static Shot. <Subject 1>, [same look]. [One action] and holds it. [Stays silent / says a line], facing the camera.
```

**Do**

- Put identity, look, framing, lighting and background in global_text, with no actions there.
- In each motion prompt, change only the action and lines; keep the rest the same.
- Big, clear two-arm upper-body poses work most reliably.
- Switch every 17 frames for quick poses; use about 3.5 s segments for talking gestures.

**Avoid**

- Object phrases like "as if holding a sword"; the model often draws the sword.
- Framing or loose sleeves that hide the hands and elbows.

[Official guide ↗](https://github.com/OpenSenseNova/SenseNova-Realita/blob/main/docs/prompt_switching.md) · [SenseNova-Realita ↗](https://www.sensenova.ai/realita)

<sub>Last updated 2026-12-22.</sub>
