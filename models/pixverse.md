# PixVerse

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/pixverse.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=pixverse)

> AIsphere's model. V7 makes 3-60 s clips with sound (60 s is beta), up to 2K, and accepts timestamps down to 0.1 s.

| | |
|---|---|
| **Latest** | V7 |
| **Released** | 2026-12-15 |
| **Status** | Available |
| **By** | AIsphere |
| **Where to use** | PixVerse web and mobile apps; PixVerse API |
| **Pricing** | API $0.036/s (480p) to $0.267/s (2K); $0.071 at 720p |
| **Clip length** | 3-60 s (60 s beta) |
| **Resolution** | 480p, 720p, 1080p, 2K |
| **Sound** | Dialogue, music, SFX; multilingual |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

PixVerse also runs R2 (2026-09-22), a separate real-time world model you steer with prompts and WASD keys. The official guide was written for the V7 preview. On V7, jobs with a reference video bill input plus output seconds.

## How to prompt PixVerse

**Formula**

```text
Create a [length]-second, [ratio] [style] video: [one-line concept].
Use @image1 for [who or what], keep [features]. Keep [people, props, place] unchanged.
0–[3] s: [action and camera].
[3]–[7] s: [action and camera].
Sound: [dialogue, effects, music, or none].
Do not: [the few things that must not happen].
```

**Do**

- Order: format and one-line concept, references, fixed elements, timed beats, camera, sound, exclusions.
- Make the time ranges add up to the clip length.
- For a one-take, write phases of one camera move, not separate shots.
- For edits, name what must survive and the one thing that changes.
- Give each subject its own reference (@image1, @image2).
- If speech comes out unclear, shorten lines and pair each with one action.

**Avoid**

- Expecting frame-exact timing; timestamps only guide.
- Long lists of defects to avoid; describe what you want instead.
- Large casts; identities drift, so use fewer people.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Ranges add up to 12 s; the product has its own reference.**

```text
Create a 12-second, 9:16 photoreal ad: a ceramic mug survives a very clumsy morning.
Use @image1 for the mug; keep its shape, glaze and handle. Same wooden table and window light throughout.
0–4 s: a sleepy man's elbow nudges the mug toward the edge; low close-up.
4–8 s: the mug teeters as the camera arcs around it.
8–12 s: he catches it and breathes out; hold on the mug, handle toward the camera.
Sound: chair creak, ceramic scrape, a relieved laugh. No music, no added text.
```

**A short clip planned range by range.**

```text
一段 8 秒、16:9 的写实短片：快递小哥在楼下接住一只从阳台掉下来的纸风车。
0–3 秒：仰拍阳台，风车被风吹落。
3–6 秒：镜头跟着风车打转下落。
6–8 秒：小哥伸手接住，抬头笑了一下。
声音：风声和电动车提示音，没有配乐，不要字幕。
```

[Official guide ↗](https://pixverse.ai/en/blog/pixverse-v7-prompt-guide) · [PixVerse ↗](https://pixverse.ai/)

## Copy-ready prompts from official sources

### Cat astronaut floating in space

The smallest text-to-video call: subject, role and place in one line.

```text
A cat astronaut floating in space
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/README.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Slow aerial orbit of an alpine lake

One camera move plus one place; the example runs PixVerse V7 at 1080p, 12 s, 21:9.

```text
A slow aerial orbit around an alpine lake
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/references/video-models.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Dolly-in on a lonely wait at a rainy bus stop

Turns a feeling into one camera move, a lit setting and a mood line (written for Seedance).

```text
Slow dolly-in on a girl waiting alone at a rainy bus stop at night. Neon reflections in the rain; the long wait feels lonely.
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/seedance-vibe-creating.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Extend a clip: the truck falls, the driver jumps

Video extension: point at the clip as @video1 and say only what happens next (Seedance).

```text
Continue @video1: the truck falls and the driver jumps out.
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/seedance-prompt-optimize.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Borrow motion from a video and voice from audio

Each reference has one job: image for identity, video for motion, audio for voice (PixVerse V7).

```text
@image1 follows the movement in @video1 and speaks with @audio1
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/references/video-reference.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Relight footage into a sunset

Video edit: state the single change as one imperative sentence.

```text
Turn the afternoon light into a sunset
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/edit-video.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Pull back to reveal a poster

Image-to-video for a designed poster: describe only the reveal motion.

```text
Camera slowly pulls back revealing the full poster
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/workflows/mondo-poster-to-video-pipeline.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Screen-print poster builds up layer by layer

Animate the printing process itself so the layers arrive one by one.

```text
Screen-print colors appear one layer at a time
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/workflows/mondo-poster-to-video-pipeline.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Pulsing neon and drifting haze on a sci-fi poster

Keep the poster still and add two small motions to bring it alive.

```text
Neon accents pulse subtly; atmospheric haze drifts
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/workflows/mondo-poster-to-video-pipeline.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Template: replace one feature in a video

Name the old and new feature, and say which action and camera must survive the edit (Seedance).

```text
Strictly edit @video1, replacing [old feature] with [new feature]; preserve the requested action and camera.
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/seedance-prompt-optimize.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Template: add an element to a video

Say what to add, where or when, and what stays unchanged (Seedance).

```text
In @video1, add [element] at [requested place/time]; preserve [unchanged content].
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/seedance-prompt-optimize.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

## Community cases (7)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/yangleiocx3/status/2132754511789756522"><img src="https://pbs.twimg.com/amplify_video_thumb/2132753229003796481/img/4_xJaVo9J5Mb1Oyw.jpg" alt="Ink-wash swordsman story animated from twelve paintings" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yangleiocx3-756522">Ink-wash swordsman story animated from twelve paintings</a></b><br><sub>PixVerse 7 · @yangleiocx3 · 🔖 12</sub><br>An old master and a child share a wuxia tale in splashed black ink and red ribbon, where one two-character line is heard twice, sixty years apart. The 32-second short was made in PixVerse V7 from a dozen ink paintings, keeping the model&#x27;s own voice audio.</td><td width="33%" valign="top"><a href="https://x.com/lb1800/status/2132666328704340224"><img src="https://pbs.twimg.com/amplify_video_thumb/2132664843509669888/img/nR3sF4h5Z4MNK_X4.jpg" alt="A mother and son&#x27;s life in one schoolyard shot" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=lb1800-340224">A mother and son&#x27;s life in one schoolyard shot</a></b><br><sub>PixVerse 7 · @lb1800 · 🔖 16</sub><br>On an autumn school playground a boy grows up beside his mother until only an old woman remains, without a line of dialogue. PixVerse V7 produced the 60-second single-take animation in about 20 minutes, and the full prompt is in the comments.</td><td width="33%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/byMirum/status/2133223379981258974"><img src="https://pbs.twimg.com/amplify_video_thumb/2133222213729796096/img/DUXPiLCx2Fl0hpeU.jpg" alt="Sea monsters swallow each other around a tiny boat" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bymirum-258974">Sea monsters swallow each other around a tiny boat</a></b><br><sub>PixVerse 7 · @byMirum · 🔖 112</sub><br>A shark, a kraken, a sea serpent and a gigantic whale devour one another beside a small boat in a storm, while one more shape waits in the fog. Each arrival was timed with second markers written into a PixVerse V7 prompt.</td><td width="33%" valign="top"><a href="https://x.com/ChatGptAstra/status/2132786932635627568"><img src="https://pbs.twimg.com/amplify_video_thumb/2132785008058552320/img/u01KQewx70BnaYLw.jpg" alt="Umbrella against blade in a rain-soaked alley fight" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chatgptastra-627568">Umbrella against blade in a rain-soaked alley fight</a></b><br><sub>PixVerse 7 · @ChatGptAstra · 🔖 34</sub><br>Two fighters trade armed strikes in a wet, neon-tinged alley across several angles. The creator says one prompt and one reference image in PixVerse V7 produced the 30-second test in about six minutes.</td><td width="33%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Pluvio9yte/status/2132658235547251051"><img src="https://pbs.twimg.com/amplify_video_thumb/2132658205671215104/img/NK4lD8djJRqrL8Bq.jpg" alt="Nine-shot coastal travel vlog from one portrait" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=pluvio9yte-251051">Nine-shot coastal travel vlog from one portrait</a></b><br><sub>PixVerse 7 · @Pluvio9yte · 🔖 8</sub><br>A woman travels from bright sea cliffs to an evening waterfront while her face and outfit stay stable. Nine shots, spoken lines and ambient sound went into one PixVerse V7 prompt with a portrait reference, giving 20 seconds at 1080p in about five minutes for 320 credits.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/monami_ai01/status/2132761549840462226"><img src="https://pbs.twimg.com/amplify_video_thumb/2132761492189765632/img/rJYCTZ87_p3dGOr3.jpg" alt="One skateboarder shifts through nine visual styles" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=monami_ai01-462226">One skateboarder shifts through nine visual styles</a></b><br><sub>PixVerse 7 · @monami_ai01 · 🔖 50</sub><br>A rider in a red jacket keeps skating as the world flips from anime to live-action looks to neon wireframe and beyond. The creator says PixVerse V7 fitted nine looks into one 60-second generation, priced at $0.14 per second.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/checheluna3/status/2132741409426010358"><img src="https://pbs.twimg.com/amplify_video_thumb/2132741353373368320/img/mH2s7X0CGoS33MLx.jpg" alt="Zombie hairdresser delivers a perfect hairdo in 3D" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=checheluna3-010358">Zombie hairdresser delivers a perfect hairdo in 3D</a></b><br><sub>PixVerse 7 · @checheluna3 · 🔖 295</sub><br>A customer is washed and styled by a zombie stylist who turns out to be great at the job, ending with a festive selfie together. The vertical PixVerse V7 clip borrows the idea for its prompt from another creator.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
