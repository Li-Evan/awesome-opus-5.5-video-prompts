# Qwen

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/qwen.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=qwen)

> Qwen4-Max is Alibaba's hosted flagship and reads images and video; the open-weight Qwen4-35B-A3B (Apache 2.0) runs on your own hardware. Alibaba highlights front-end, 3D and game work.

| | |
|---|---|
| **Latest** | 4 |
| **Released** | 2026-11-16 |
| **Status** | Available |
| **By** | Alibaba |
| **Where to use** | Alibaba Cloud Model Studio and Qwen Cloud APIs (OpenAI and Anthropic compatible); 35B weights on Hugging Face |
| **Pricing** | Qwen4-Max $1.50 in / $4.50 out per 1M (Singapore) |

Qwen-SVG is a separate research project that generates pictures, video and sound as SVG code.

## How to prompt Qwen

**Formula**

```text
#Background# [what the video is for]
#Objective# A [length] s, [size], [fps] fps video made with [HTML + SVG / Three.js / Remotion].
#Style# [look, motion, reference]
#Tone# [calm / playful / serious]
#Audience# [who]
#Beats# 0-[a] s: [...]; [a]-[end] s: [...]
#Text# "[exact words]"
#Response# [project files, render command, three checked stills]
```

**Do**

- Use Alibaba's prompt frame: background, objective, style, tone, audience and response.
- Paste a sample of the output you want, such as one finished scene file.
- List the build steps and fence reference material off with clear separators.
- Give long scripts room: the 35B model card suggests a 131,072-token limit for the final answer.
- Attach a reference clip when motion matters; both models read video.

**Avoid**

- A tight output limit on long builds; the code gets cut off.
- Mixing reference material into instructions with no separators.
- A one-line brief for a multi-scene video (general practice).

### Syntax examples

Written for this list to show the syntax; results will vary.

**Alibaba's section-marker frame written in Chinese, ending with an exact list of deliverables.**

```text
#背景# 社区图书馆周末活动的大屏预告。
#目标# 用 HTML + SVG 做一段 15 秒、1920x1080、30fps 的动画。
#风格# 剪纸风，用翻书转场。
#受众# 带孩子来借书的家长。
#分镜#
0-4 秒：一本书翻开，书页里长出一棵纸片小树。
4-11 秒：两场活动依次从书页上立起来。
11-15 秒：书合上，封面上显示时间。
#文字# "周六故事会" / "周日手作课" / "上午 10 点开始"
#输出# 单个 HTML 文件，动画只由时间驱动；附渲染命令和三张静帧。
```

[Official guide ↗](https://www.alibabacloud.com/help/en/model-studio/prompt-engineering-guide) · [Qwen ↗](https://qwen.ai/blog?id=qwen4-max)

<sub>Last updated 2026-12-22.</sub>
