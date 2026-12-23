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
- Label speakers (S1), (S2) and put only the language tag and exact words inside &lt;d>…&lt;/d>.
- Describe each camera move as a sentence with direction, size and speed.
- Say if it is one continuous shot, or give cut times such as [Shot 2] At 00:03.000.
- Give every reference file one clear job.
- In the API, turn off rewrite to use your prompt exactly as written.

**Avoid**

- Leaving the music field empty; write N/A if you want none.
- Putting actions or tone notes inside &lt;d> tags.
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

## Community cases (6)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=T37_nxS_qQw"><img src="https://i.ytimg.com/vi/T37_nxS_qQw/maxresdefault.jpg" alt="A Lone Android Witnesses Planets&#x27; Final Hours" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-t37_nxs_qqw">A Lone Android Witnesses Planets&#x27; Final Hours</a></b><br><sub>Pika 2.1 · @Director Dave Clark</sub><br>A two-minute sci-fi short about a solitary android that travels from world to world collecting what remains of civilisations right before cosmic disasters. Dave Clark built it with Midjourney and Pika 2.1.</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=JSxINEqDOnA"><img src="https://i.ytimg.com/vi/JSxINEqDOnA/maxresdefault.jpg" alt="First Love and Its Fading, in Film Frames" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-jsxineqdona">First Love and Its Fading, in Film Frames</a></b><br><sub>Pika · @Julie Wieland</sub><br>The short follows the giddy start of a relationship and the moment its colour drains away, told through filmic portraits. Julie Wieland made it using Midjourney, Pika and Premiere.</td><td width="33%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=6C-K6M2TH90"><img src="https://i.ytimg.com/vi/6C-K6M2TH90/maxresdefault.jpg" alt="Faceless DJs Trail Neon Light in Keyframe MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-6c-k6m2th90">Faceless DJs Trail Neon Light in Keyframe MV</a></b><br><sub>Pika · @Kelly Boesch AI Art</sub><br>Masked DJ figures in bright clothes melt into streaks of colour over their turntables. Midjourney stills were animated with Pika&#x27;s keyframe feature, Pikaframes, and set to a Suno track.</td><td width="33%" valign="top"><a href="https://x.com/kellyeld/status/2017975296998457690"><img src="https://pbs.twimg.com/amplify_video_thumb/2017975067175706624/img/VeUTUp-Wld5NBPIZ?format=webp&amp;name=small" alt="Surreal painted portraits morph with fish and birds" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kellyeld-457690">Surreal painted portraits morph with fish and birds</a></b><br><sub>Pika · @kellyeld · 🔖 120</sub><br>A Pika keyframe video for the creator&#x27;s own song, with self-written lyrics and Suno music: a centred sitter keeps changing face paint and headgear while fish and birds join in.</td><td width="33%" valign="top"><a href="https://x.com/kellyeld/status/2032453281180725525"><img src="https://pbs.twimg.com/amplify_video_thumb/2032453042344460288/img/g-7pUXzoespuaOEy?format=webp&amp;name=small" alt="Walkers Cross a City of Stacked Floating Rooms" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kellyeld-725525">Walkers Cross a City of Stacked Floating Rooms</a></b><br><sub>Pika · @kellyeld · 🔖 52</sub><br>A three-minute music video where small figures walk streets lined with stacked rooms that break into a rocky path over a grey void. Midjourney images were animated with Pika keyframes for a song reworked in Suno.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/kellyeld/status/2013277289862041630"><img src="https://pbs.twimg.com/amplify_video_thumb/2013277125663424513/img/ZNqGM4g7Hf2v7Cpa?format=webp&amp;name=small" alt="Red assemblage insects and faces morph in sequence" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kellyeld-041630">Red assemblage insects and faces morph in sequence</a></b><br><sub>Pika · @kellyeld · 🔖 304</sub><br>A concept reel for a Carl Jung video: textured red mixed-media panels of insects and a face shift into one another through Pika keyframes, set to a Suno track called Transformation.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
