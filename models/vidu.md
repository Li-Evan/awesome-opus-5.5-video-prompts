# Vidu

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/vidu.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=vidu)

> Shengshu's model. Q4 Preview builds 3-16 s clips with sound from up to 15 images and 3 reference voices, up to 4K.

| | |
|---|---|
| **Latest** | Q4 Preview |
| **Released** | 2026-10-07 |
| **Status** | Preview |
| **By** | Shengshu Technology |
| **Where to use** | vidu.com / vidu.cn and API |
| **Pricing** | Q4 API $0.045/s (540p), $0.08 (720p/1080p), $0.32 (4K) |
| **Clip length** | 3-16 s |
| **Resolution** | 540p to 4K |
| **Sound** | Dialogue, SFX; up to 3 reference voices |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

The prompt guide is hosted by Alibaba Cloud and is not Q4-specific. Q4 text-to-video appears in the API docs but not on the product page. Open-weight Vidu S3 (2026-12) is a separate real-time avatar and live-editing model; its license excludes the US, EU, UK and South Korea.

## How to prompt Vidu

**Formula**

```text
[Subject] [action] in [scene], [surroundings], [art style or medium].
Camera: [push in / static / aerial], [shot size], [angle]. Motion: [大动态 / 中等动态 / 小动态].
Reference mode: [@reference_image_1] uses [reference_audio_1] to say: "[line]".
```

**Do**

- Build from subject or scene, scene details, surroundings, then art style.
- Set motion size with 大动态, 中等动态 or 小动态 (large, medium, small motion).
- Name camera moves and framing plainly: push in, pull out, static, aerial, close-up, low angle.
- Show direction with size changes: the bus grows while the trees behind it shrink.
- Repeat the key style in different words at the start and end.
- In reference mode, address files by tag: [@reference_image_1], [reference_audio_1].

**Avoid**

- Many or scattered subjects.
- Vague words and flowery narration.
- Director styles on live action; the guide keeps them for anime text-to-video.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Guide formula plus a motion-size word.**

```text
一位老钟表匠在堆满齿轮的小铺里给铜钟上发条，窗外下着雨，暖色写实胶片风格。镜头缓缓推近到他的手指，小动态。
```

**Reference-to-video: people and voice are addressed by tag.**

```text
In a sunlit kitchen, [@reference_image_1] pours tea for [@reference_image_2], then uses [reference_audio_1] to say: "Sit down, it's still hot." Static medium shot, warm film look, small motion.
```

[Official guide ↗](https://help.aliyun.com/zh/model-studio/vidu-video-generation-prompt-guide) · [Vidu ↗](https://www.vidu.com/vidu-q4)

## Community cases (8)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1Z2g56YELp/"><img src="https://i1.hdslb.com/bfs/archive/5b4cec525b265e0c311bcf377dd5e35bb2cb78ec.jpg@640w.webp" alt="Subway, convertible and waltz: five camera-motion setups" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1z2g56yelp">Subway, convertible and waltz: five camera-motion setups</a></b><br><sub>Vidu · @Vidu-AI · 🔖 4k</sub><br>A Vidu prompt lesson on five ways camera and subject can move, from tracking alongside a running woman to a locked-off view of waltzing dancers smeared by motion blur, with prompts shown on screen.</td><td width="33%" valign="top"><a href="https://x.com/TomLikesRobots/status/2109770987319472311"><img src="https://pbs.twimg.com/amplify_video_thumb/2109769808153579520/img/laC2s9IygauX2DRw.jpg" alt="Two kids and white critters under giant walkers" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tomlikesrobots-472311">Two kids and white critters under giant walkers</a></b><br><sub>Vidu Q4 · @TomLikesRobots · 🔖 16</sub><br>A first Vidu Q4 test: a boy and a little girl with plump white animals cross a hazy wasteland beneath towering rusted walking machines. The creator asked for jump cuts, mistyped one word in the prompt, and was still impressed by the animation.</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1s8L165ETs/"><img src="https://i0.hdslb.com/bfs/archive/a0a7d5427eeeb07e5f8f8aae36a71b6368388ec5.jpg@640w.webp" alt="Dolly zoom, whip pan and crane-out from keyframes" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1s8l165ets">Dolly zoom, whip pan and crane-out from keyframes</a></b><br><sub>Vidu · @Vidu-AI · 🔖 1.1k</sub><br>Three classic moves demonstrated with first and last frames in Vidu: a space-warping dolly zoom, a whip pan that joins two places and a crane pull-back that leaves a figure behind. Scenes include a candy-pink motel and white sea cliffs.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV14SjR6LEXq/"><img src="https://i1.hdslb.com/bfs/archive/c5553eeff14a373143baa18df584d8cbf93f0f05.jpg@640w.webp" alt="Noir, neon, teal-orange and vintage color recipes" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv14sjr6lexq">Noir, neon, teal-orange and vintage color recipes</a></b><br><sub>Vidu · @Vidu-AI · 🔖 972</sub><br>A Vidu mini-guide to four film looks (black-and-white noir, magenta-cyan neon, teal and orange, warm vintage), pairing sample shots with keyword lists.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Framer_X/status/2030279570759565503"><img src="https://pbs.twimg.com/amplify_video_thumb/2030264181828816896/img/Uj-VP9t7riACik5J.jpg" alt="Red-Caped Fighter Under a Crimson Sky" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=framer_x-565503">Red-Caped Fighter Under a Crimson Sky</a></b><br><sub>Vidu Q3 · @Framer_X · 🔖 84</sub><br>Dark anime shots of a fierce fighter, forked lightning and a red wasteland, made from one input image and prompt by Vidu Q3 on top and Sora 2 below.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1Dit36sETc/"><img src="https://i0.hdslb.com/bfs/archive/a5de272b5a60d498dcb695f4042111acb1bb218b.jpg@640w.webp" alt="Traditional Chinese color pairings shot as cinematic scenes" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1dit36setc">Traditional Chinese color pairings shot as cinematic scenes</a></b><br><sub>Vidu · @Vidu-AI · 🔖 1.7k</sub><br>Nine classic Chinese color combinations, such as snow white with cinnabar, each become a Vidu scene: palace walls in falling snow, lotus leaves seen from below, desert caravans and a blue night city, with prompts on screen.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Korgamiai/status/2130327419005411729"><img src="https://pbs.twimg.com/amplify_video_thumb/2130326120276938752/img/LGhi2mW-Yruyavo9.jpg" alt="Silver-Haired Anime Gunslinger Takes Aim" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=korgamiai-411729">Silver-Haired Anime Gunslinger Takes Aim</a></b><br><sub>Vidu Q4 · @Korgamiai · 🔖 9</sub><br>A tight shot of a silver-haired character with a skull mask levelling a pistol, used to compare Vidu Q4 Preview at 2K and 720p. The prompt is in a pinned comment, and the creator admits the gun never fired.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV12Qnm6vEHi/"><img src="https://i2.hdslb.com/bfs/archive/c7b4779a98fc561ec03bfc3b22570e9e752a08fb.jpg@640w.webp" alt="Editing light, shadow, fog, wind and rain into shots" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv12qnm6vehi">Editing light, shadow, fog, wind and rain into shots</a></b><br><sub>Vidu Q4 · @Vidu-AI · 🔖 1.6k</sub><br>Five before-and-after edits in Vidu Q4, each adding one atmosphere element to an existing shot: evening sun on a balcony, long shadows on a palace wall, fog around a ship, wind across a meadow and rain on a window. The edit instructions appear on screen.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
