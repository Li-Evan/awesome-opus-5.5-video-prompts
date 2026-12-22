# Boreal

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/boreal.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=boreal)

> Creatify's ad-focused video model, post-trained on MiniMax H3. It makes 1–15 s clips with sound from text, first and last frames, or reference images, video and audio.

| | |
|---|---|
| **Latest** | H3 |
| **Released** | 2026-09-28 |
| **Status** | Available |
| **By** | Creatify |
| **Where to use** | Creatify and its API |
| **Pricing** | $0.04 / $0.12 / $0.26 per s (768p/1088p/2K) |
| **Clip length** | 1–15 s (default 10) |
| **Resolution** | 768p, 1088p, 2K |
| **Sound** | Dialogue and sound |
| **Inputs** | Text only, Image to video, Multiple references |

The older Boreal model runs up to 60 s at 720p for about 1 cent a second. On the API, any request with reference images or videos costs about 4x more.

## How to prompt Boreal

**Formula**

```text
[Subject] [action]. Camera: [movement]. [Speaker] says "[line]". Sound: [effects].
```

**Do**

- Describe the subject, action, camera and any dialogue or sound.
- With references, name them by type and order: Image 1, Video 1, Audio 1.
- Prompts are rewritten for ads by default; set prompt_enhancement to general or none for other work.

[Official guide ↗](https://docs.creatify.ai/api-documentation/boreal/model-boreal-h3) · [Boreal ↗](https://labs.creatify.ai/models/boreal-h3)

<sub>Last updated 2026-12-22.</sub>
