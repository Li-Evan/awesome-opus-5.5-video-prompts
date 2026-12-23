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

## Community cases (8)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/laszlogaal_/status/1891840450287620604"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1891839299294986242/pu/img/Q5GDk7GBQJcOUjb4?format=webp&amp;name=small" alt="Black-and-white window-seat naps in coarse film grain" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=laszlogaal_-620604">Black-and-white window-seat naps in coarse film grain</a></b><br><sub>HunyuanVideo · @laszlogaal_ · 🔖 17</sub><br>Monochrome travellers gaze and doze beside their windows on a long journey in 4:3, rendered locally with HunyuanVideo on a five-year-old, non-workstation GPU. A self-trained LoRA for rough 8mm grain plus a grade in post give it an old-film feel.</td><td width="33%" valign="top"><a href="https://x.com/kk_design_dev/status/1903855327508144512"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1903855099505688576/pu/img/qOzydOUSZ2Tw3Coi?format=webp&amp;name=small" alt="Snowy portrait from a homemade video LoRA" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kk_design_dev-144512">Snowy portrait from a homemade video LoRA</a></b><br><sub>HunyuanVideo · @kk_design_dev · 🔖 23</sub><br>A woman with a short bob in a white coat turns and smiles at the camera against a hazy winter scene. The creator trained a HunyuanVideo LoRA on fal for about $5, using screenshots of a clip animated from a Flux still.</td><td width="33%" valign="top"><a href="https://x.com/kiyoshi_shin/status/1897685561181347855"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1897684771775614976/pu/img/1Z6Q2MIEL4Uc3vWr?format=webp&amp;name=small" alt="Local RTX 4090 animates a street portrait" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kiyoshi_shin-347855">Local RTX 4090 animates a street portrait</a></b><br><sub>HunyuanVideo · @kiyoshi_shin · 🔖 4</sub><br>A woman in a scarf on a narrow Japanese shopping street turns and raises her hand as people pass behind. It is a local HunyuanVideo image-to-video test at 960x720 that took 6–7 minutes per 2-second clip on an RTX 4090.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=zshO2oy_s1w"><img src="https://i.ytimg.com/vi/zshO2oy_s1w/maxresdefault.jpg" alt="Moon rover story across four open models" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-zsho2oy_s1w">Moon rover story across four open models</a></b><br><sub>Kandinsky Video 6.0 Lite · @Applied AI Notes</sub><br>A 2x2 split shows an astronaut driving a glowing rover across the moon, stopping beside a rocket and climbing out, with Kandinsky 6.0 Lite in the bottom-right panel. Applied AI Notes says each model continued the next scene from its own last frame, with all clips matched at 720p and no audio.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=0tuGBrDbXU0"><img src="https://i.ytimg.com/vi/0tuGBrDbXU0/maxresdefault.jpg" alt="Amateur-Snapshot Realism from a Boring-Reality Hunyuan LoRA" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-0tugbrdbxu0">Amateur-Snapshot Realism from a Boring-Reality Hunyuan LoRA</a></b><br><sub>HunyuanVideo · @KudzuEye</sub><br>Candid clips of ordinary moments, like a man eating pie at an event or a woman waving as she poses with a man in front of a red bus, show off a Hunyuan LoRA built for an unpolished amateur-camera look with finer detail.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/kohya_tech/status/1996429707198484559"><img src="https://pbs.twimg.com/amplify_video_thumb/1996429613611012096/img/3eQuzy9noIgeV5Bc?format=webp&amp;name=small" alt="Anime singer from a stills-trained video LoRA" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kohya_tech-484559">Anime singer from a stills-trained video LoRA</a></b><br><sub>HunyuanVideo 1.5 · @kohya_tech · 🔖 5</sub><br>An anime girl with black and blue hair sings into a microphone while confetti falls. The creator reports getting text-to-video LoRA training to work on HunyuanVideo 1.5 using still images only.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2061494730417115402"><img src="https://pbs.twimg.com/amplify_video_thumb/2061494075141091328/img/W480mMydQ2Rv1UW5?format=webp&amp;name=small" alt="Pot boils over: four image-to-video models" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=artificialanlys-115402">Pot boils over: four image-to-video models</a></b><br><sub>Cosmos 3 · @ArtificialAnlys · 🔖 1</sub><br>A four-up grid animates one kitchen still: in the Cosmos panel the pot foams over onto the lit burner, while LTX-2 Pro, Wan 2.2 and HunyuanVideo-1.5 handle it differently. Artificial Analysis made it from a shared start image and a one-line instruction for its image-to-video arena results.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/Kijaidesign/status/1864440991836426694"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1864440520413466624/pu/img/3z_SloSIAp3RzXvB?format=webp&amp;name=small" alt="Rally car turned into a charging hippo" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kijaidesign-426694">Rally car turned into a charging hippo</a></b><br><sub>HunyuanVideo · @Kijaidesign · 🔖 247</sub><br>A stacked before-and-after where footage of a rally car kicking up dust becomes a hippo charging through water, using HunyuanVideo video-to-video. The creator sampled 101 frames at 768x432 in about two minutes within 20GB of VRAM.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
