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

<a id="official-prompts"></a>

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

### Cat performs a dance taken from video

Gives each reference one job and says which quality to take from it: movement and rhythm only.

```text
The cat from @image1 performs the dance from @video1. Take only the movement and rhythm from @video1.
```

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L55) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Paper boat stopping just short of a lotus leaf

Instead of 'drifts and stops', the prompt defines the exact end state: a thin line of water remains.

```text
Fixed camera. The orange paper boat drifts toward the lotus leaf, gradually slowing. When it stops, a thin line of bright water still separates its bow from the edge of the leaf.
```

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L120) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Three-shot farewell by a red taxi

Timed shot labels, consistent identifiers, delivery notes for lines and a music cue turn a vague farewell into a 15-second scene.

```text
15 seconds, 21:9 widescreen, realistic drama.
In soft daylight, a young man and woman talk across the open door of a red taxi.
A slow, gentle piano melody plays throughout.

shot1 | 0–4 s
Medium shot over the man's shoulder. He stands at frame left with his back to the camera, in a dark blue sweater. The woman, in a camel coat, looks down at the ground. Distant street noise fades.
She frowns slightly and says softly in English, "I don't want to get hurt again."

shot2 | 4–8.5 s
Cut to a reverse medium-wide shot. She reaches her right hand past the open door, and he takes it gently in his left.
He looks at her face and answers in English, calm and warm, "You won't, I promise."

shot3 | 8.5–15 s
Cut to a wider shot from the same side. They still hold hands. She walks toward frame right, and their arms stretch as the distance grows.
She looks back once, lets go, and exits past the right edge.
His hand drops to his side. The camera slowly pushes in on him as he watches her leave. The piano fades on his still face.
```

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L129-L144) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Day-to-night dragon pillar timelapse in one take

Saying 'one continuous take' and using time ranges without shot labels keeps a timelapse as one shot.

```text
12 seconds, 16:9, realistic day-to-night timelapse, one continuous take. Fixed low angle, unchanged framing.

0–4 s: A pale stone pillar carved with a coiling dragon stands slightly right of center against a deep red wall. Clouds race past and the daylight warms.
4–8 s: The clouds turn pink, then orange-purple. The pillar and wall darken as the sky fades to deep blue.
8–12 s: Warm light rises from below. The dragon reappears and casts a wide shadow on the wall. Hold on the lit carving against the night sky.
```

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L153-L157) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Calm face, fingertips creasing the letter

Shows hidden emotion by keeping the face still and changing one small action.

```text
Her expression stays calm, but her fingertips slowly tighten, creasing the letter.
```

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L72) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Photo flips to reveal a white lighthouse

Separates what the camera sees from what the character sees to stage a reveal.

```text
The back of the photo faces the camera. He freezes, then turns it to reveal a white lighthouse.
```

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L79) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Arc and rise past an arch

For a compound move, says where the camera travels, where it points and where the subject stays.

```text
Past the arch, the camera arcs right and rises while turning left to keep the red sail centered.
```

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L85) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Narrow light beam sweeping across emblems

Defines a moving light by source, path and width, with a checkpoint of what is lit when.

```text
A narrow beam from the upper right sweeps left to right. When the middle emblem is lit, the left is dark again and the right is not yet lit.
```

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L88) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Cocktail shaker toss timed to the knock

Groups a flowing action into one time range and pins the key sound to a tenth of a second.

```text
0–2.4 s: he tosses, catches, and lowers the shaker. 2.4 s: its base hits the bar with a crisp knock.
```

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L93) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Suitcase lift with visible weight and swing

Weight reads through the delay before movement starts and what keeps moving after it stops.

```text
The handle pulls taut before the case leaves the ground. When he stops, the tag swings on, then settles.
```

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L95) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Banners rising one by one down a street

Makes an invisible force visible by having objects react one after another.

```text
The nearest banner lifts first, then the next, down the street. When the farthest rises, the nearest has fallen.
```

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L101) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Frost flower forms, holds and melts

Times a life cycle in three ranges (forming, holding, fading) and states what remains.

```text
0–2 s: a frost flower forms. 2–5 s: it holds. 5–7 s: it melts, leaving a thin wet trail.
```

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L102) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (13)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=allaaisling-784678">A Glowing Ring and a Hangar of Captured Craft</a></b><br><sub>PixVerse 7 · @AllaAisling · 🔖 75</sub><br>A one-minute sci-fi mystery: after 80 years lost, a woman spots a hand in a window, while a luminous ring, a robot claw and walls of stored vehicles build the reveal. Made with PixVerse V7.</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=3oIooeXxnFw"><img src="https://i.ytimg.com/vi/3oIooeXxnFw/maxresdefault.jpg" alt="Clockwork Chinese Architecture Adventure Mixes Art Styles" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-3oiooexxnfw">Clockwork Chinese Architecture Adventure Mixes Art Styles</a></b><br><sub>PixVerse 7 · @lucia-AIGC</sub><br>An original adventure where traditional Chinese joinery becomes a vast machine world, with puzzles, chases and switches between live action, 3D and gilded 2D looks. Lucia Lu made it as an early PixVerse V7 tester.</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=l1NnXqz6Z1Q"><img src="https://i.ytimg.com/vi/l1NnXqz6Z1Q/maxresdefault.jpg" alt="Moon-Born Siblings Look Back at a Blue Earth" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-l1nnxqz6z1q">Moon-Born Siblings Look Back at a Blue Earth</a></b><br><sub>PixVerse 7 · @青山飞尘</sub><br>A sci-fi short narrated from an AI&#x27;s viewpoint about a brother and sister during humanity&#x27;s move into deep space, asking where Moon-born children would call home. Made with PixVerse V7.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/AmirMushich/status/2133691358560858497"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2133691312889049088/pu/img/YGIGfqSz47NLuxoG?format=webp&amp;name=small" alt="A Ceramic Bird Links Seven Changing Moods" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=amirmushich-858497">A Ceramic Bird Links Seven Changing Moods</a></b><br><sub>PixVerse 7 · @AmirMushich · 🔖 8</sub><br>One woman passes through seven feelings in a minute while her surroundings restyle, from watercolour washes to floating theatre seats, with a little ceramic bird always present. PixVerse V7 is used to show the face staying consistent.</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=nnGY6NfQlTc"><img src="https://i.ytimg.com/vi/nnGY6NfQlTc/hqdefault.jpg" alt="Paper Pop-Up Couple Bound by Crimson Silk" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-nngy6nfqltc">Paper Pop-Up Couple Bound by Crimson Silk</a></b><br><sub>PixVerse 7 · @Midvx77</sub><br>A wordless pop-up-book story follows two people through the seasons into old age, with a crimson silk bookmark holding their memories together. Made with PixVerse V7, with the project canvas linked.</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=xWk9zcWs2ss"><img src="https://i.ytimg.com/vi/xWk9zcWs2ss/maxresdefault.jpg" alt="Three-Man Vault Heist in Cold Noir Tones" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-xwk9zcws2ss">Three-Man Vault Heist in Cold Noir Tones</a></b><br><sub>PixVerse 6 · @AI VIDEOS</sub><br>Three men pull off a timed vault job in a teal-tinted thriller that nods to the film Heat. Nano Banana made each shot&#x27;s first frame, PixVerse V6 the motion, ElevenLabs the narration, with editing in Filmora.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1ALxc6GEBp/"><img src="https://i0.hdslb.com/bfs/archive/8fc114510faf6a5d908b397709c6630018918f63.jpg@640w.webp" alt="A night stalked by a woman in red" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1alxc6gebp">A night stalked by a woman in red</a></b><br><sub>PixVerse · @TACO两面性 · 🔖 436</sub><br>A six-minute horror short about a night of being stalked by a woman in red, told largely in deep shadow. Made with PixVerse.</td><td width="33%" valign="top"><a href="https://x.com/cfryant/status/2132875384622399779"><img src="https://pbs.twimg.com/amplify_video_thumb/2132874502098882560/img/FTj9tcGQ354W7ulj?format=webp&amp;name=small" alt="Sixty-Second One-Take Through a Mid-Century Hall" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=cfryant-399779">Sixty-Second One-Take Through a Mid-Century Hall</a></b><br><sub>PixVerse 7 · @cfryant · 🔖 5</sub><br>The camera trails men in suits from a packed hall into an office in one unbroken 60-second take with dialogue. It was the creator&#x27;s first PixVerse V7 test, $4.26 at 720p on fal, with a warning that cramming in too many lines makes the model flub them.</td><td width="33%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ChatGptAstra/status/2132786932635627568"><img src="https://pbs.twimg.com/amplify_video_thumb/2132785008058552320/img/u01KQewx70BnaYLw?format=webp&amp;name=small" alt="Umbrella against blade in a rain-soaked alley fight" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chatgptastra-627568">Umbrella against blade in a rain-soaked alley fight</a></b><br><sub>PixVerse 7 · @ChatGptAstra · 🔖 34</sub><br>Two fighters trade armed strikes in a wet, neon-tinged alley across several angles. The creator says one prompt and one reference image in PixVerse V7 produced the 30-second test in about six minutes.</td><td width="33%" valign="top"><a href="https://x.com/HBCoop_/status/1971230761173828065"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1971230737773805568/pu/img/olicNY9HCjE-UHiJ?format=webp&amp;name=small" alt="Eight video models ride the same mountain road" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hbcoop_-828065">Eight video models ride the same mountain road</a></b><br><sub>Wan 2.5 · @HBCoop_ · 🔖 466</sub><br>A grid of motorbike rides generated from one first-person racing prompt on Veo 3, Kling 2.5, PixVerse 5, Wan 2.5, Runway Gen-4, Luma Ray3, Hailuo 02 and Seedance Pro, with up to four tries each. The prompt is printed in the middle of the frame.</td><td width="33%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/monami_ai01/status/2132761549840462226"><img src="https://pbs.twimg.com/amplify_video_thumb/2132761492189765632/img/rJYCTZ87_p3dGOr3?format=webp&amp;name=small" alt="One skateboarder shifts through nine visual styles" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=monami_ai01-462226">One skateboarder shifts through nine visual styles</a></b><br><sub>PixVerse 7 · @monami_ai01 · 🔖 50</sub><br>A rider in a red jacket keeps skating as the world flips from anime to live-action looks to neon wireframe and beyond. The creator says PixVerse V7 fitted nine looks into one 60-second generation, priced at $0.14 per second.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/checheluna3/status/2132741409426010358"><img src="https://pbs.twimg.com/amplify_video_thumb/2132741353373368320/img/mH2s7X0CGoS33MLx?format=webp&amp;name=small" alt="Zombie hairdresser delivers a perfect hairdo in 3D" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=checheluna3-010358">Zombie hairdresser delivers a perfect hairdo in 3D</a></b><br><sub>PixVerse 7 · @checheluna3 · 🔖 295</sub><br>A customer is washed and styled by a zombie stylist who turns out to be great at the job, ending with a festive selfie together. The vertical PixVerse V7 clip borrows the idea for its prompt from another creator.</td><td width="33%" valign="top"><a href="https://x.com/aziz4ai/status/1962750851623116913"><img src="https://pbs.twimg.com/amplify_video_thumb/1962750687948713984/img/t1721uvCQziJTWkd?format=webp&amp;name=small" alt="One black plate swaps dishes in one take" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aziz4ai-116913">One black plate swaps dishes in one take</a></b><br><sub>PixVerse 5 · @aziz4ai · 🔖 270</sub><br>Nano Banana holds one black plate steady while the food changes, then PixVerse V5 transitions stitch the stills into a single overhead shot. The steps and prompts are in the thread.</td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
