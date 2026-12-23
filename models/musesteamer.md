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

## Community cases (5)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Baidu_Inc/status/1941151611755393210"><img src="https://pbs.twimg.com/amplify_video_thumb/1941050497521078272/img/nhXyWpjGbyZI2h-z?format=webp&amp;name=small" alt="A Rainy-Night Romance Launches MuseSteamer" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=baidu_inc-393210">A Rainy-Night Romance Launches MuseSteamer</a></b><br><sub>MuseSteamer · @Baidu_Inc · 🔖 222</sub><br>On wet neon streets a young man waits while a woman sips coffee by a rain-streaked window and later walks away under a clear umbrella, told with Chinese subtitles and closing on a title card. Baidu used the half-minute film to announce MuseSteamer, which it says turns one image into video with Chinese dialogue and sound effects.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=4LmP3N3aCWw"><img src="https://i.ytimg.com/vi/4LmP3N3aCWw/maxresdefault.jpg" alt="A Driver Outruns Dinosaurs to Get Home" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-4lmp3n3acww">A Driver Outruns Dinosaurs to Get Home</a></b><br><sub>MuseSteamer 2.0 · @Chris Yao</sub><br>In this two-minute sci-fi short, a driver escapes storms and tyrannosaurs, then faces a giant spider at a control station until his hack breaks the monsters apart and he gets home to his family. Director Yao Qi&#x27;s end credits name Baidu MuseSteamer as the video model; at Baidu&#x27;s 2.0 launch he said the 40-plus shots came from more than 120 generated clips.</td><td width="33%" valign="top"><a href="https://x.com/Baidu_Inc/status/1958771224072659407"><img src="https://pbs.twimg.com/amplify_video_thumb/1958753154612568064/img/eFqxDDNL_BO0U8Oc?format=webp&amp;name=small" alt="Straw-hatted swordsman in a cold-toned wuxia scene" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=baidu_inc-659407">Straw-hatted swordsman in a cold-toned wuxia scene</a></b><br><sub>MuseSteamer 2.0 · @Baidu_Inc · 🔖 166</sub><br>A swordsman in a broad woven hat moves through a cold blue-grey rocky world: arms spread in mid-air, a glowing fissure splitting the ground, a horned giant looming, then a leap through flying rocks. Baidu used it to show off MuseSteamer 2.0 image-to-video.</td><td width="33%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=uhRHUBN546w"><img src="https://i.ytimg.com/vi/uhRHUBN546w/maxresdefault.jpg" alt="Straw-Hatted Warrior Faces a Horned Beast" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-uhrhubn546w">Straw-Hatted Warrior Faces a Horned Beast</a></b><br><sub>MuseSteamer 2.0 · @Baidu Inc.</sub><br>A warrior in a conical bamboo hat overlooks a vast arena, crouches among terracotta soldiers, then leaps at a giant blue horned beast with red eyes amid cracked, glowing ground. Baidu&#x27;s channel published it as a MuseSteamer 2.0 image-to-video showcase, and the model&#x27;s watermark stays on screen.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Baidu_Inc/status/1978505872805658960"><img src="https://pbs.twimg.com/amplify_video_thumb/1978501491293093890/img/SWUcc3o-CRe-UppZ?format=webp&amp;name=small" alt="Puppy Witches Ride Brooms Through Old Streets" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=baidu_inc-658960">Puppy Witches Ride Brooms Through Old Streets</a></b><br><sub>MuseSteamer · @Baidu_Inc · 🔖 209</sub><br>A fluffy white puppy in a witch hat and cape rides a broom down a hazy old street, climbs into the sky, is joined by a second flying puppy and swoops past pedestrians. Baidu posted it to show that MuseSteamer can now keep extending video past its earlier 10-second limit, and the footage carries the model&#x27;s watermark.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
