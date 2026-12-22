# MuseSteamer

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/musesteamer.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=musesteamer)

> Image-to-video only: turns a photo into a 5 s clip, or 10 s with the audio model, which can make people speak Chinese lines with lip sync.

| | |
|---|---|
| **Latest** | 2.1 |
| **Released** | — |
| **Status** | Available |
| **By** | Baidu |
| **Where to use** | Baidu Qianfan API; Huixiang platform |
| **Pricing** | Billed in points; only the older Air model is priced (¥1 per 5 s) |
| **Clip length** | 5 s; audio model 5 or 10 s |
| **Resolution** | 720p; 1080p on 2.0 Pro |
| **Sound** | Dialogue and ambient sound with the audio model |
| **Inputs** | Image to video |

The effects model ignores text prompts. Baidu's docs mix 2.0 and 2.1 model IDs, so check the API reference.

## How to prompt MuseSteamer

**Formula**

```text
[Subject described by visible traits] [one action], [slight or medium] motion. [Camera move], [shot size], [angle].
Audio model: [which person] says: "[short line]"
```

**Do**

- Identify the subject by what is visible, such as “the girl in the yellow hat”.
- State how big the motion is: slight, medium or strong.
- Use basic camera terms: push in, pull out, pan, follow, shot size, angle.
- Keep lines short: about 20 Chinese characters for 5 s, 35 for 10 s.
- With two speakers, say who each is and who talks first.
- Write in Chinese, under 500 characters; it works better than English.

**Avoid**

- Shot changes or very fast zooms.
- Describing a still background; keep any background motion weaker than the subject's.
- Lines for more than two characters.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Audio model: one subject, one action, motion size, camera, then a short line.**

```text
穿藏青色围裙的花店老板娘，低头给一束向日葵扎上麻绳，轻微运动，镜头缓慢拉近，中景，平视角度。老板娘说：“送人的话，这束最亮。”
```

**No dialogue: subject, action, motion size and camera.**

```text
戴黄色帽子的小男孩蹲在水坑边，伸手放下一只纸船，纸船慢慢漂远，中等运动，镜头跟随纸船向右移动，近景。
```

[Official guide ↗](https://cloud.baidu.com/doc/qianfan-docs/s/hmes3gwe3) · [MuseSteamer ↗](https://cloud.baidu.com/doc/qianfan-docs/s/rmejr4y27)

<sub>Last updated 2026-12-22.</sub>
