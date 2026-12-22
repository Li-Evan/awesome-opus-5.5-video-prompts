# Pika

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/pika.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=pika)

> Pika's retrained version of MiniMax H3: clips with stereo sound from text, images or up to 12 references. Native 480p or 768p, with upscaling to 4K.

| | |
|---|---|
| **Latest** | H3 Flex |
| **Released** | 2026-10-29 |
| **Status** | Available |
| **By** | Pika |
| **Where to use** | Pika app and API; open weights not licensed for US, EU, UK or South Korea |
| **Pricing** | Plans from $10/month; 5 s at 768p costs 10 credits |
| **Clip length** | 3-15 s (5-15 s with open weights) |
| **Resolution** | 480p/768p native, upscaled up to 4K |
| **Sound** | Synced stereo; separate stems via API |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

## How to prompt Pika

**Formula**

```text
integrated_multimodal_description: [Shot 1] [visuals], [action], [camera move], [synced sound]. [Speaker] (S1) says, <d>[English] [line]</d>
overall_soundscape: [ambient sound across the clip]
non_diegetic_music: [score, or N/A]
```

**Do**

- Write the scene in English; keep dialogue and on-screen text in their own language.
- Label speakers (S1), (S2) and put only the language tag and exact words inside <d>…</d>.
- Describe each camera move as a sentence with direction, size and speed.
- Say if it is one continuous shot, or give cut times such as [Shot 2] At 00:03.000.
- Give every reference file one clear job.
- In the API, turn off rewrite to use your prompt exactly as written.

**Avoid**

- Leaving the music field empty; write N/A if you want none.
- Putting actions or tone notes inside <d> tags.
- More than 9 images, 3 videos or 3 audio clips, or 12 references in total.
- Using the open weights or their output in the US, EU, UK or South Korea.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Three fields, one short line of dialogue, no music.**

```text
integrated_multimodal_description: [Shot 1] A medium shot in a cramped bike repair shop at dusk. A young mechanic spins a rear wheel on the stand, leans in to listen, then pinches a loose spoke and grins. The camera pushes in slowly toward her hands. The wheel ticks with each turn, then runs silent. The mechanic (S1) says, <d>[English] Found your rattle.</d>
overall_soundscape: Quiet street traffic, the soft hum of a fan, a wrench set down on metal.
non_diegetic_music: N/A
```

[Official guide ↗](https://github.com/Pika-Labs/Pika-H3-Flex/blob/main/docs/prompt-guidance.md) · [Pika ↗](https://pika.art/blog/pika-h3-flex)

## Community cases (1)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/nrqa__/status/2115867448897654990"><img src="https://pbs.twimg.com/amplify_video_thumb/2115867138900836352/img/8E4zrYW0Gjz9LJMH.jpg" alt="Masquerade assassination thriller built from character sheets" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nrqa__-654990">Masquerade assassination thriller built from character sheets</a></b><br><sub>Pika H3 Flex · @nrqa__ · 🔖 18</sub><br>A masked ballroom dance ends in a quiet assassination, framed by a foggy park bench and a gilded revolving door. Every shot came from Pika H3 Flex reference-to-video, in 15-second takes at 768p that mostly rendered within a minute.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
