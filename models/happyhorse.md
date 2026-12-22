# HappyHorse

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/happyhorse.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=happyhorse)

> Makes 3-15 s videos with sound from text, a first frame or up to nine reference images; video editing still runs on 1.0. Alibaba Cloud's docs now recommend the newer HappyWan first.

| | |
|---|---|
| **Latest** | 1.1 |
| **Released** | 2026-06-16 |
| **Status** | Available |
| **By** | Alibaba |
| **Where to use** | Alibaba Cloud Model Studio API, or happyhorse.com |
| **Pricing** | Beijing API: ¥0.45 / ¥0.9 / ¥1.2 per second (480p / 720p / 1080p) |
| **Clip length** | 3-15 s |
| **Resolution** | 480p, 720p or 1080p, 24 fps |
| **Sound** | Generated with the video |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

Video editing uses the 1.0 model: input of 3-60 s, output of 3-15 s. happyhorse.com shows an upgrade prompt pointing to HappyWan.

## How to prompt HappyHorse

**Formula**

```text
[Subject] [action] in [place], [time or light].
Camera: [shot size], [one camera move].
[Speaker] says: "[line]"
Sound: [ambience and effects].
With references: the [person] in [Image 1] [action] in the [place] of [Image 2].
```

**Do**

- Refer to references as [Image 1], [Image 2] in upload order and name what is in each, e.g. “the woman in the red dress in [Image 1]”.
- Set ratio, resolution and length in the request settings, not only in the prompt.
- Use clear reference images: at least 400 px on the short side, ideally 720p or more.
- For image-to-video, write what happens next; the frame shape follows your first image.
- Set watermark to false if you do not want the default “Happy Horse” mark.
- Put spoken lines in quotes and say who speaks (general practice).

**Avoid**

- Prompts longer than 5,000 characters (2,500 Chinese); the rest is cut off.
- Small, blurry or heavily compressed reference images.
- Asking for more than 15 s in one clip.

### Syntax examples

Written for this list to show the syntax; results will vary.

**One quoted line with a named speaker; sounds come last.**

```text
A night-market noodle stall, steam rising under a string of bare bulbs. The cook ladles broth into a bowl, slides it across the counter to a tired office worker and says, "Same as yesterday?" Medium shot, slow push-in. Sizzling wok, chatter, scooters passing.
```

**Three references, one job each: person, object, place.**

```text
[Image 1] 中穿绿色开衫的女人，把 [Image 2] 里的台灯放到 [Image 3] 的书桌上，拧亮开关，暖光照亮桌面。中景，镜头缓慢推近。开关“咔嗒”一声，窗外有雨声。
```

[HappyHorse ↗](https://www.happyhorse.com)

## Community cases (11)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1UUGE6vExp/"><img src="https://i0.hdslb.com/bfs/archive/ba1358eca582c9a59ed5d2f2a4d2bf6b7d66f6a6.jpg@640w.webp" alt="Father and son flee a sea gone wrong" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1uuge6vexp">Father and son flee a sea gone wrong</a></b><br><sub>HappyHorse · @枺枺布布 · 🔖 1.6k</sub><br>Episode one of an original painterly anime series set in 2050: the sea wind dies, instruments fail and a father races his son back to port to fetch the boy&#x27;s mother. Made with HappyHorse.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv12vby6cekb">Seven advanced camera moves shown with HappyHorse</a></b><br><sub>HappyHorse 1.1 · @AIGC作业本NO1 · 🔖 649</sub><br>A how-to for seven camera moves, including a space fly-through, hero orbit, crane reveal and FPV dive, showing the written prompts and how character reference images are uploaded to HappyHorse.</td><td width="33%" valign="top"><a href="https://x.com/AIwithJessica/status/2079355561599226113"><img src="https://pbs.twimg.com/amplify_video_thumb/2079355458398396416/img/IDVISZwvZ3Ujbq9c.jpg" alt="Stone statues wake up to play football" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aiwithjessica-226113">Stone statues wake up to play football</a></b><br><sub>HappyHorse 1.1 · @AIwithJessica · 🔖 90</sub><br>Giant stone figures come alive and fight over a ball that sails past mountains, a coastal city and a packed stadium. VivaReel&#x27;s image model made the stills and HappyHorse 1.1 animated them; the creator shares the process and video prompt in replies.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Just_sharon7/status/2049377314664816844"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2049377271753113601/pu/img/bwdx736S8lQ_zOWm.jpg" alt="Ants thank a girl with a living heart" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=just_sharon7-816844">Ants thank a girl with a living heart</a></b><br><sub>HappyHorse 1.0 · @Just_sharon7 · 🔖 1</sub><br>An ant finds candy and fetches the whole colony, and when a watching girl leaves more, the ants line up into a heart. Made with HappyHorse 1.0 on HIX AI, with the shot-by-shot prompt in the post.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Stonic_AI/status/2071462018599862334"><img src="https://pbs.twimg.com/amplify_video_thumb/2071461251335757824/img/gvJ_dF1Va4PjE69e.jpg" alt="Carousel horse breaks loose and becomes a dragon" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=stonic_ai-862334">Carousel horse breaks loose and becomes a dragon</a></b><br><sub>HappyHorse · @Stonic_AI · 🔖 14</sub><br>A wooden carousel horse jumps off the ride, gallops through lightning and reshapes into a dragon and a winged steed. Made in HappyHorse on Pollo AI as a challenge entry, with a storyboard image used only for shot order and the timed scene prompt in the post.</td><td width="33%" valign="top"><a href="https://x.com/liluocheng13/status/2099025919335874938"><img src="https://pbs.twimg.com/amplify_video_thumb/2099025799508860928/img/4M5fJkRBsKbZxZpY.jpg" alt="Wuxia heroine skims a karst river among petals" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=liluocheng13-874938">Wuxia heroine skims a karst river among petals</a></b><br><sub>HappyHorse 1.0 · @liluocheng13 · 🔖 9</sub><br>A heroine in red and white robes glides over a still river between karst peaks and waterfalls while petals drift. The creator says later re-runs of this text-only prompt on Seedance, Kling and Wan all fell short of the HappyHorse 1.0 result, and posts it in full.</td><td width="33%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Just_sharon7/status/2085703762933436632"><img src="https://pbs.twimg.com/amplify_video_thumb/2085703289014820864/img/-bUctPJ8i6LxLi_P.jpg" alt="Old-iPhone look: waiting at a seaside bus stop" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=just_sharon7-436632">Old-iPhone look: waiting at a seaside bus stop</a></b><br><sub>HappyHorse 1.1 · @Just_sharon7 · 🔖 29</sub><br>At a sunny coastal bus stop a young woman checks the timetable, flips to a selfie and speaks Korean to camera. HappyHorse 1.1 was given one reference image purely for her face, plus a long posted prompt asking for the handheld look of an ageing phone camera.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1yFRvBrEtS/"><img src="https://i2.hdslb.com/bfs/archive/0b4686e317256755b09a683dc5bc239b794b523c.jpg@640w.webp" alt="Fox strategist dispenses backhanded advice in period skits" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1yfrvbrets">Fox strategist dispenses backhanded advice in period skits</a></b><br><sub>HappyHorse · @小鸟游呆毛 · 🔖 3.4k</sub><br>A 101-second comedy staged like a classic Chinese period drama, where a fox-headed advisor in scholar robes answers villagers and lords with cheeky put-downs. Made with HappyHorse.</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1mEdgBjE1J/"><img src="https://i1.hdslb.com/bfs/archive/65ab8fe8f01694561af72e24bd5bdc975abe539e.jpg@640w.webp" alt="Absurd forum jokes staged like 90s Hong Kong cinema" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1medgbje1j">Absurd forum jokes staged like 90s Hong Kong cinema</a></b><br><sub>HappyHorse · @火花狐狸 · 🔖 2.3k</sub><br>An 85-second reel acting out nonsense internet jokes with HappyHorse in the look of 1990s Hong Kong films: a racetrack quarrel, a woman weeping over a hamster and a startled man in sunglasses.</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1Ek9eBcEvG/"><img src="https://i1.hdslb.com/bfs/archive/c1fdbfdc1127614649baad13e2fcacfb15c9d3ae.jpg@640w.webp" alt="Deadpan tent strategist answers warlords&#x27; everyday wishes" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1ek9ebcevg">Deadpan tent strategist answers warlords&#x27; everyday wishes</a></b><br><sub>HappyHorse · @泰裤辣C总 · 🔖 703</sub><br>A 44-second HappyHorse skit styled like an old TV epic: armored leaders bring a seated strategist wishes such as living in a mansion and get deadpan answers.</td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/umesh_ai/status/2081765644064985375"><img src="https://pbs.twimg.com/amplify_video_thumb/2081763647085559808/img/GdjwVUH0UwMlkovK.jpg" alt="Sitcom scene recast with new faces and set" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=umesh_ai-985375">Sitcom scene recast with new faces and set</a></b><br><sub>HappyHorse · @umesh_ai · 🔖 17</sub><br>A video-to-video test on a sitcom-style clip using three character images, one location image and a text prompt. HappyHorse recasts all three people and the room while aiming to keep the original motion and timing, shown against the source.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
