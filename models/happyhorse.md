# HappyHorse

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/happyhorse.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=happyhorse)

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

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Rooftop hello from a pink-haired schoolgirl

The HappyHorse formula of scene, subject, motion, a tagged voice line and sound, ending with what must not change.

```text
昼休みの学校の屋上、青空と白い雲、風が心地よい。
桜色のロングヘアの少女がフェンスに寄りかかり、こちらを見て笑っている。

少女が手を振り、カメラがゆっくり寄る。
[少女、ネイティブな日本語、明るく元気な若い女性声、嬉しそう] 言う：
「ねえ！来てくれたんだ！」

背景に風の音、遠くで校庭のざわめき、明るいピアノの BGM。
映画級質感、キャラの顔・髪・制服が変わらない。
```

<details><summary>English translation</summary>

```text
School rooftop at lunch break, blue sky and white clouds, a pleasant breeze.
A girl with long cherry-blossom-pink hair leans on the fence, looking this way and smiling.

The girl waves; the camera slowly moves closer.
[Girl, native Japanese, bright and lively young female voice, happy] says:
“Hey! You came!”

Wind in the background, distant bustle from the schoolyard, cheerful piano music.
Film-quality texture; the character's face, hair and uniform stay unchanged.
```

</details>

<sub>[Alibaba Cloud Model Studio skills](https://github.com/modelstudioai/skills/blob/4945a1b823a33f47615b18abcd87e9d7f8623389/skills/happyhorse-prompt-studio/SKILL.md?plain=1#L412) · [Apache-2.0](https://github.com/modelstudioai/skills/blob/4945a1b823a33f47615b18abcd87e9d7f8623389/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (16)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=manualdeia-189432">A boy faces giant machines in 90s anime style</a></b><br><sub>HappyHorse 1.1 · @manualdeia · 🔖 1</sub><br>Four 15-second scenes follow a boy with a homemade spear through a ruined coast, a flooded subway and a rooftop before he charges a towering machine. Happy Horse 1.1 animated them from GPT Image character art and opening frames, and the linked article walks through the process.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1UUGE6vExp/"><img src="https://i0.hdslb.com/bfs/archive/ba1358eca582c9a59ed5d2f2a4d2bf6b7d66f6a6.jpg@640w.webp" alt="Father and son flee a sea gone wrong" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1uuge6vexp">Father and son flee a sea gone wrong</a></b><br><sub>HappyHorse · @枺枺布布 · 🔖 1.6k</sub><br>Episode one of an original painterly anime series set in 2050: the sea wind dies, instruments fail and a father races his son back to port to fetch the boy&#x27;s mother. Made with HappyHorse.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/GilangR90760584/status/2090475030379725022"><img src="https://pbs.twimg.com/amplify_video_thumb/2090470851879882752/img/wrFw9Kln3s0K70QX?format=webp&amp;name=small" alt="The Last Canvas, a Golden Painterly Romance" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gilangr90760584-725022">The Last Canvas, a Golden Painterly Romance</a></b><br><sub>HappyHorse 1.1 · @GilangR90760584 · ♥ 13</sub><br>A two-minute HappyHorse short about a woman who can never reach the sun and paints the world below it instead, carried by warm backlit close-ups, forest scenes and subtitled lines.</td><td width="50%" valign="top"><a href="https://x.com/AIwithJessica/status/2079355561599226113"><img src="https://pbs.twimg.com/amplify_video_thumb/2079355458398396416/img/IDVISZwvZ3Ujbq9c?format=webp&amp;name=small" alt="Stone statues wake up to play football" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aiwithjessica-226113">Stone statues wake up to play football</a></b><br><sub>HappyHorse 1.1 · @AIwithJessica · 🔖 90 · <a href="https://x.com/AIwithJessica/status/2079355843083133009">prompt ↗</a></sub><br>Giant stone figures come alive and fight over a ball that sails past mountains, a coastal city and a packed stadium. VivaReel&#x27;s image model made the stills and HappyHorse 1.1 animated them; the creator shares the process and video prompt in replies.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=Bma1loFFlAE"><img src="https://i.ytimg.com/vi/Bma1loFFlAE/maxresdefault.jpg" alt="Old Horse Breeder and Wild Stallion on the Steppe" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-bma1lofflae">Old Horse Breeder and Wild Stallion on the Steppe</a></b><br><sub>HappyHorse 1.1 · @GHOST ENGINE FILMS</sub><br>A one-minute period drama set in the 1800s on Eurasian grasslands follows an ageing horse breeder and a stallion no one can tame. Made with Happy Horse 1.1, with attention to flying manes, dust and heavy robes.</td><td width="50%" valign="top"><p align="center"><a href="https://www.bilibili.com/video/BV12VbY6CEkb/"><img src="https://i1.hdslb.com/bfs/archive/873d0325bfe703bd85baed5d3479a772d21e5e34.jpg@640w.webp" alt="Seven advanced camera moves shown with HappyHorse" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv12vby6cekb">Seven advanced camera moves shown with HappyHorse</a></b><br><sub>HappyHorse 1.1 · @AIGC作业本NO1 · 🔖 649 · <a href="https://www.bilibili.com/video/BV12VbY6CEkb/">prompt ↗</a></sub><br>A how-to for seven camera moves, including a space fly-through, hero orbit, crane reveal and FPV dive, showing the written prompts and how character reference images are uploaded to HappyHorse.</td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=4pKFjO1cjVY"><img src="https://i.ytimg.com/vi/4pKFjO1cjVY/maxresdefault.jpg" alt="One Courier Sprints Through Five Movie Genres" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-4pkfjo1cjvy">One Courier Sprints Through Five Movie Genres</a></b><br><sub>HappyHorse 1.1 · @Douglas Clemens</sub><br>A 15-second chase keeps the same red-jacketed courier and glowing envelope while the world around him flips from a city street to noir, a frontier town, neon cyberpunk and a castle fantasy. Made on the Happy Horse site with Happy Horse 1.1.</td><td width="50%" valign="top"><a href="https://x.com/Stonic_AI/status/2071462018599862334"><img src="https://pbs.twimg.com/amplify_video_thumb/2071461251335757824/img/gvJ_dF1Va4PjE69e?format=webp&amp;name=small" alt="Carousel horse breaks loose and becomes a dragon" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=stonic_ai-862334">Carousel horse breaks loose and becomes a dragon</a></b><br><sub>HappyHorse · @Stonic_AI · 🔖 14 · <a href="https://x.com/Stonic_AI/status/2071462018599862334">prompt ↗</a></sub><br>A wooden carousel horse jumps off the ride, gallops through lightning and reshapes into a dragon and a winged steed. Made in HappyHorse on Pollo AI as a challenge entry, with a storyboard image used only for shot order and the timed scene prompt in the post.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Zidanstudio777/status/2099025919335874938"><img src="https://pbs.twimg.com/amplify_video_thumb/2099025799508860928/img/4M5fJkRBsKbZxZpY?format=webp&amp;name=small" alt="Wuxia heroine skims a karst river among petals" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=liluocheng13-874938">Wuxia heroine skims a karst river among petals</a></b><br><sub>HappyHorse 1.0 · @Zidanstudio777 · 🔖 9 · <a href="https://x.com/Zidanstudio777/status/2099025919335874938">prompt ↗</a></sub><br>A heroine in red and white robes glides over a still river between karst peaks and waterfalls while petals drift. The creator says later re-runs of this text-only prompt on Seedance, Kling and Wan all fell short of the HappyHorse 1.0 result, and posts it in full.</td><td width="50%" valign="top"><a href="https://x.com/Diplomeme/status/2087122563667575162"><img src="https://pbs.twimg.com/amplify_video_thumb/2087121144738697216/img/gdVXJaR9gHTH3Rdx?format=webp&amp;name=small" alt="Phone-style footage of pirates raiding a redcoat ship" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=diplomeme-575162">Phone-style footage of pirates raiding a redcoat ship</a></b><br><sub>HappyHorse 1.1 · @Diplomeme · 🔖 7</sub><br>Shaky handheld footage puts viewers in the thick of a pirate raid on a British warship, with cannon smoke, close fighting and officers at the rail watching the raiders pull away. The short runs just over a minute and was made with Happy Horse 1.1.</td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Just_sharon7/status/2085703762933436632"><img src="https://pbs.twimg.com/amplify_video_thumb/2085703289014820864/img/-bUctPJ8i6LxLi_P?format=webp&amp;name=small" alt="Old-iPhone look: waiting at a seaside bus stop" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=just_sharon7-436632">Old-iPhone look: waiting at a seaside bus stop</a></b><br><sub>HappyHorse 1.1 · @Just_sharon7 · 🔖 29 · <a href="https://x.com/Just_sharon7/status/2085703762933436632">prompt ↗</a></sub><br>At a sunny coastal bus stop a young woman checks the timetable, flips to a selfie and speaks Korean to camera. HappyHorse 1.1 was given one reference image purely for her face, plus a long posted prompt asking for the handheld look of an ageing phone camera.</td><td width="50%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=ySVWS404J6M"><img src="https://i.ytimg.com/vi/ySVWS404J6M/maxresdefault.jpg" alt="A Boy Made of Newspaper Drifts Through a Dream" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-ysvws404j6m">A Boy Made of Newspaper Drifts Through a Dream</a></b><br><sub>HappyHorse · @BRAINBUSTER TV</sub><br>A music short whose hero and whole world are cut from newspapers, magazines and cardboard, gliding past paper planes and giant clock faces. Nearly all footage came from Happy Horse on TapNow in about four hours, with Suno music.</td><td width="50%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1yFRvBrEtS/"><img src="https://i2.hdslb.com/bfs/archive/0b4686e317256755b09a683dc5bc239b794b523c.jpg@640w.webp" alt="Fox strategist dispenses backhanded advice in period skits" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1yfrvbrets">Fox strategist dispenses backhanded advice in period skits</a></b><br><sub>HappyHorse · @小鸟游呆毛 · 🔖 3.4k</sub><br>A 101-second comedy staged like a classic Chinese period drama, where a fox-headed advisor in scholar robes answers villagers and lords with cheeky put-downs. Made with HappyHorse.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1mEdgBjE1J/"><img src="https://i1.hdslb.com/bfs/archive/65ab8fe8f01694561af72e24bd5bdc975abe539e.jpg@640w.webp" alt="Absurd forum jokes staged like 90s Hong Kong cinema" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1medgbje1j">Absurd forum jokes staged like 90s Hong Kong cinema</a></b><br><sub>HappyHorse · @火花狐狸 · 🔖 2.3k</sub><br>An 85-second reel acting out nonsense internet jokes with HappyHorse in the look of 1990s Hong Kong films: a racetrack quarrel, a woman weeping over a hamster and a startled man in sunglasses.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1Ek9eBcEvG/"><img src="https://i1.hdslb.com/bfs/archive/c1fdbfdc1127614649baad13e2fcacfb15c9d3ae.jpg@640w.webp" alt="Deadpan tent strategist answers warlords&#x27; everyday wishes" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1ek9ebcevg">Deadpan tent strategist answers warlords&#x27; everyday wishes</a></b><br><sub>HappyHorse · @泰裤辣C总 · 🔖 703</sub><br>A 44-second HappyHorse skit styled like an old TV epic: armored leaders bring a seated strategist wishes such as living in a mansion and get deadpan answers.</td><td width="50%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/umesh_ai/status/2081765644064985375"><img src="https://pbs.twimg.com/amplify_video_thumb/2081763647085559808/img/GdjwVUH0UwMlkovK?format=webp&amp;name=small" alt="Sitcom scene recast with new faces and set" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=umesh_ai-985375">Sitcom scene recast with new faces and set</a></b><br><sub>HappyHorse · @umesh_ai · 🔖 17</sub><br>A video-to-video test on a sitcom-style clip using three character images, one location image and a text prompt. HappyHorse recasts all three people and the room while aiming to keep the original motion and timing, shown against the source.</td><td width="50%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
