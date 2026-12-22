# HunyuanVideo

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/hunyuan.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=hunyuan)

> Tencent's 8.3B open model for text-to-video and image-to-video. It runs on a 14 GB graphics card; clips have no sound.

| | |
|---|---|
| **Latest** | 1.5 |
| **Released** | 2025-11-20 |
| **Status** | Available |
| **By** | Tencent |
| **Where to use** | Open weights (GitHub, Hugging Face, ComfyUI); license excludes EU, UK, South Korea |
| **Pricing** | Weights free; Tencent Cloud CNY 0.3/s (720p) |
| **Clip length** | About 5 s by default |
| **Resolution** | 480p or 720p, upscalable to 1080p |
| **Sound** | None |
| **Inputs** | Text only, Image to video |

Products with more than 100 million monthly users need a separate license from Tencent.

## How to prompt HunyuanVideo

**Formula**

```text
Text-to-video:
[Subject with looks] [first action], then [next action] in [scene].
[Shot type], [camera movement], [lighting], [style], [atmosphere].

Image-to-video:
[How the subject moves]. [How the scene moves]. [Camera movement].
```

**Do**

- Break actions into steps and order them with 'first', 'then', 'next'.
- Turn emotions into things you can see: shaking hands, a lowered gaze.
- Say where things are in the frame, and tell characters apart by looks.
- Put any on-screen text in quotes.
- Add detail, but keep each sentence short and concrete.

**Avoid**

- Don't leave feelings as abstract words like 'sad' or 'tense'.
- Don't expect sound; it makes silent video.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Chinese text-to-video: actions in order, sign text in quotes, then shot, camera and light.**

```text
旧书店里，戴圆框眼镜、穿灰色开衫的店员站在木梯上。她先踮脚从最高一层抽出一本布面旧书，接着吹掉封面上的灰，然后低头翻开书页，嘴角慢慢上扬。书架旁挂着一块木牌，上面写着“旧书”。中景，镜头缓缓上移，午后暖光从右侧窗户斜照进来，写实风格，安静温暖。
```

**Image-to-video: only how she moves, how the scene changes and what the camera does.**

```text
The woman in the red scarf slowly turns her head to the left and blinks. Behind her, the streetlights flicker on one by one. The camera pulls back to show the wet pavement.
```

[Official guide ↗](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/blob/main/assets/HunyuanVideo_1_5_Prompt_Handbook_EN.md) · [HunyuanVideo ↗](https://hunyuan.tencent.com/video/zh)

<sub>Last updated 2026-12-22.</sub>
