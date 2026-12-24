# Pika

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/pika.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=pika)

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

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Surreal editorial portrait in a flower meadow

Pika's house style: editorial prose naming wardrobe, props, grade and framing, closed with clean-plate exclusions.

```text
A surreal high-fashion full-figure portrait of a striking model with short cropped spiky black hair, seated on the mossy overgrown limbs of a twisting sculptural branch in a mountain meadow under a vivid blue sky with puffy white clouds. She wears a chartreuse-green knit mini turtleneck dress with matching long gloves, layered pearl necklaces, tall white knee socks and silver heeled shoes. Around her float oversized felted-wool flowers in coral, salmon and dusty pink on thorned vines. Clear silhouette, editorial and painterly, saturated and dreamlike. Warm analog film grade, lifted milky blacks, pigmented (not neon) midtones, fine 35mm grain and halation, premium retro-futurist creative-studio look. Square 1:1 composition. No text, no logos, no wordmarks, no watermarks.
```

<sub>[Pika create plugin](https://github.com/Pika-Labs/pika-create-plugin/blob/2210616c3b947bd167d7ac24038015f597f74d5b/plugins/pika/skills/prompt-video/references/pika-2.5.md?plain=1#L13) · [MIT](https://github.com/Pika-Labs/pika-create-plugin/blob/2210616c3b947bd167d7ac24038015f597f74d5b/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Time-coded VFX re-render that locks everything else (template)

A VFX edit template (run on Seedance): lock everything in the original, then time-code the single change.

```text
Re-render this exact shot @Video1 in cinematic 4K. LOCK the original: [SUBJECT/IDENTITY — face, hair, build, wardrobe], performing [EXACT GESTURES, beat by beat]. Keep the SAME camera move ([CAMERA: static / pan / push-in / handheld], [timing]), the SAME framing ([SHOT SIZE + subject position]), the SAME lighting ([direction, hardness, color temp, time of day]) and the SAME palette ([dominant colors / mood]). CHANGE: [the VFX], time-coded — at [t0]–[t1]s [what the scene looks like before the change], then at [t2]s [the change triggers / VFX appears] and [how the scene reads after]. Everything not described by the change stays identical to @Video1. Photorealistic, high detail, consistent identity throughout.
```

<sub>[Pika Plugins](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/skills/4k-vfx/SKILL.md?plain=1#L99) · [Apache-2.0](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Four-beat cinematic app teaser template

A 15-second app ad (for Seedance) written as four timed beats, each bound to a screenshot reference.

```text
[Aesthetic] cinematic ad. [2-word genre]: [specific visual quality]. Pure black background.

BEAT 1 (Hook, 0–3s): [Camera action] — @Image1 is [exact UI description from Stage 1 feature map, as specific as possible, quoting actual UI text if visible]. [What happens — camera move + how the UI is framed or revealed].
BEAT 2 (Build A, 3–8s): [Camera cuts to] — @Image2 is [exact UI description]. [What the beat reveals about the feature — show the output or the moment of delight].
BEAT 3 (Build B / Reveal, 8–12s): [Camera sweeps to or pulls back] — @Image3 is [exact UI description]. [What the product overview or transformation moment shows].
BEAT 4 (Logo, 12–15s): Hard cut to black — @Image[last] is the [brand] wordmark. It materializes whole in a burst of [accent color] light and holds for the final overlay.

Style: [aesthetic-specific — e.g. "dark cinematic thriller, self-luminous UI on absolute black, electric blue accent"]. No text, no words rendered in motion.
```

<sub>[Pika Plugins](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/skills/app-sizzle/references/template-a-cinematic.md?plain=1#L6-L13) · [Apache-2.0](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Founder ad with voice profile and beats

Separates voice, wardrobe lock, shots, acting beats and spoken lines so a founder ad stays consistent and lip-synced (Seedance).

```text
The character (matching @Image1) in a setting whose visual style, palette, lighting and materials match @Image2.

CHARACTER VOICE: Sharp dry wit. Talks fast in clipped sentences with sudden pauses. Default slight smirk with one raised eyebrow. Eye-rolls on the pain points. Mischievous grin breaks through on punchlines but disappears immediately. Hands stay mostly still — the FACE does the work.
WARDROBE LOCK: wearing the same charcoal-washed brand graphic tee under an unbuttoned indigo-denim chore jacket throughout all 4 acts.

Shot C: The character lifts a charcoal-washed graphic tee toward camera, holding it flat at chest height. The shirt design exactly matches @Image3 — 'I SAW YOUR SEARCH HISTORY' with shocked cat illustration in bold white type. Match the print exactly, do not invent. Camera: slow lateral arc pan around toward eyeline. Background context: standing near the apparel rack against the brick wall on the right side of the loft, soft midday window light from camera-left.
Acting beats:
  • "You know that thing you almost typed?" — knowing low-key accusation; raised eyebrow on 'almost typed', slight head tilt.
  • "That weird search?" — held look, eyebrow stays up, hint of smirk arrives.
  • (silence) — beat lands, smirk grows, eyes flick to lens.
  • "Your cat saw it." — mischievous deadpan; lifts shirt slightly higher, single confident nod.
<<<voice_1>>>You know that thing you almost typed? That weird search? Your cat saw it.<<<voice_1>>>

Transition: Camera pulls back from the held shirt and arcs slightly left, the shirt lowers out of frame as we end on a medium shot with the apparel rack and brick wall now visible behind her.
Shot A: Medium shot, waist up, the character centered, looking at camera. Camera: slow subtle push-in dolly.
Acting beats:
  • "We turned it into a t-shirt." — matter-of-fact reveal; eyebrows up, slight smile arrives.
  • " — graphic tees with attitude." — the brand-line punctuation; smirk lands on 'attitude', eyes hold.
<<<voice_1>>>We turned it into a t-shirt — graphic tees with attitude.<<<voice_1>>>

Native lip-synced dialogue audio, no music overlay.
```

<sub>[Pika Plugins](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/skills/founder-product-video/SKILL.md?plain=1#L760-L780) · [Apache-2.0](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Jump-cut UGC ad skeleton with spoken lines

A 15-second vertical jump-cut ad skeleton: hook, three cuts and outro, each with framing and a spoken line.

```text
HOOK (0–3 sec) <visual setting + creator framing + face/body cue>. Says to camera, fast and energetic: "<hook line>". <style anchor — POV handheld, authentic, raw>.

JUMP CUT 1 (3–6 sec) <wide POV — creator's body language, product partially in frame edge>. <face cue>, says fast: "<setup line>".

JUMP CUT 2 (6–9 sec) <next visual beat — could be the screen close-up showing @Image2 OR another reaction beat, depending on which beat the dialogue arc puts the reveal>. Says (or voice continues over the shot if it's a screen close-up), fast and confident: "<reveal line>".

JUMP CUT 3 (9–12 sec) <next visual beat — same logic; one of the JUMP CUTs is the screen close-up, the others are wide-POV reaction shots>. Says, fast: "<insight twist line>".

OUTRO (12–15 sec) <selfie POV, mid-chest framing, same setting>. Says to camera, fast: "<punchline line>".

avatar is image 1, asset is image 2
```

<sub>[Pika Plugins](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/skills/ugc-ads/SKILL.md?plain=1#L160-L170) · [Apache-2.0](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Apply an edited frame to the whole video

Edit one frame first, then apply it to the whole video while locking face, motion and hand-held objects (run on Kling).

```text
Apply the change shown in <<<image_1>>> to <<<video_1>>>. Keep the person in
<<<video_1>>> with the EXACT same face, identity, expressions, motion and
timing; preserve the original video's kept sound track. The new
scene/background/clothing/lighting should match <<<image_1>>>. CRITICAL:
preserve every object the subject is holding or touching in <<<video_1>>> —
phones, products, drinks, bags, props — in the same hand and orientation every
frame. Keep mouth motion active through the final frame when the person is
speaking. Do not alter the person's identity.
```

<sub>[Pika Plugins](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/skills/fix-my-look/SKILL.md?plain=1#L142-L149) · [Apache-2.0](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (14)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Rhaps0dy_Sky/status/2116252032411504951"><img src="https://pbs.twimg.com/amplify_video_thumb/2116251914157330432/img/LGqcMtNTXdmWt5x9?format=webp&amp;name=small" alt="Teal-flame tower, blue magic and a red dusk" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rhaps0dy_sky-504951">Teal-flame tower, blue magic and a red dusk</a></b><br><sub>Pika H3 Flex · @Rhaps0dy_Sky · 🔖 4</sub><br>A painterly anime reel moves from a small boat near a tower wreathed in teal flame to a hooded woman conjuring blue light, a lone spire under a red sun and a white-haired figure crouching in a forest. The creator ran Pika H3 Flex both locally and through an API.</td><td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=T37_nxS_qQw"><img src="https://i.ytimg.com/vi/T37_nxS_qQw/maxresdefault.jpg" alt="A Lone Android Witnesses Planets&#x27; Final Hours" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-t37_nxs_qqw">A Lone Android Witnesses Planets&#x27; Final Hours</a></b><br><sub>Pika 2.1 · @Director Dave Clark</sub><br>A two-minute sci-fi short about a solitary android that travels from world to world collecting what remains of civilisations right before cosmic disasters. Dave Clark built it with Midjourney and Pika 2.1.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/multiversoai/status/2116020803305382021"><img src="https://pbs.twimg.com/amplify_video_thumb/2116020609314324480/img/d-E7gpyD06grf2oV?format=webp&amp;name=small" alt="Tin robot and mouse chef in miniature workshop" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=multiversoai-382021">Tin robot and mouse chef in miniature workshop</a></b><br><sub>Pika H3 Flex · @multiversoai · 🔖 2</sub><br>A boxy robot and an apron-wearing mouse prepare food at a lamp-lit workbench surrounded by spools and bottles, rendered in a handmade stop-motion look with Pika H3 Flex.</td><td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=JSxINEqDOnA"><img src="https://i.ytimg.com/vi/JSxINEqDOnA/maxresdefault.jpg" alt="First Love and Its Fading, in Film Frames" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-jsxineqdona">First Love and Its Fading, in Film Frames</a></b><br><sub>Pika · @Julie Wieland</sub><br>The short follows the giddy start of a relationship and the moment its colour drains away, told through filmic portraits. Julie Wieland made it using Midjourney, Pika and Premiere.</td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Artedeingenio/status/2115865326529220929"><img src="https://pbs.twimg.com/amplify_video_thumb/2115864536339062784/img/BNXvh98mgSK3BTSF?format=webp&amp;name=small" alt="Gravity breaks down across a crowded city" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artedeingenio-220929">Gravity breaks down across a crowded city</a></b><br><sub>Pika H3 Flex · @Artedeingenio · 🔖 2 · <a href="https://x.com/Artedeingenio/status/2115865326529220929">prompt ↗</a></sub><br>A red-coated woman picks her way through a metropolis where taxis float and streets tilt overhead. It is a 15-second text-to-video piece made with Pika H3 Flex, with the full prompt posted.</td><td width="50%" valign="top"><a href="https://x.com/theanu_Sayss/status/2115864065398780059"><img src="https://pbs.twimg.com/amplify_video_thumb/2115864009371189248/img/1l6dpMMppgCfXchb?format=webp&amp;name=small" alt="Black-clad heroine takes on red-robed fighters" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=theanu_sayss-780059">Black-clad heroine takes on red-robed fighters</a></b><br><sub>Pika H3 Flex · @theanu_Sayss · 🔖 307</sub><br>A woman in black kicks and parries through a ring of red-robed attackers on a pale, snowy quarry floor. The creator says Pika H3 Flex produced the whole brawl as a single 15-second take.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/0xbisc/status/2116025916816228459"><img src="https://pbs.twimg.com/amplify_video_thumb/2116022725991088128/img/VN-vL7a7Z0e4wJod?format=webp&amp;name=small" alt="Cosmic rider surfs a blazing light board" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=0xbisc-228459">Cosmic rider surfs a blazing light board</a></b><br><sub>Pika H3 Flex · @0xbisc · 🔖 57 · <a href="https://x.com/0xbisc/status/2116025923191652700">prompt ↗</a></sub><br>A lone figure on a glowing board carves through a star field, trailing comet-like streaks in a vertical frame. It is an early-access Pika H3 Flex clip with its prompt posted in the replies.</td><td width="50%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/pika_labs/status/2118401331048378605"><img src="https://pbs.twimg.com/amplify_video_thumb/2118400778272755712/img/XC1QjR7vyWKehrst?format=webp&amp;name=small" alt="Bold geometric type bounces to the beat" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pika_labs-378605">Bold geometric type bounces to the beat</a></b><br><sub>Pika H3 Flex · @pika_labs · ♥ 3</sub><br>Bright blocks and shapes shuffle into the word MOVE with rhythm-matched motion, animated from a static design input. Pika shared it as a motion graphics example for H3 Flex.</td><td width="50%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=6C-K6M2TH90"><img src="https://i.ytimg.com/vi/6C-K6M2TH90/maxresdefault.jpg" alt="Faceless DJs Trail Neon Light in Keyframe MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-6c-k6m2th90">Faceless DJs Trail Neon Light in Keyframe MV</a></b><br><sub>Pika · @Kelly Boesch AI Art</sub><br>Masked DJ figures in bright clothes melt into streaks of colour over their turntables. Midjourney stills were animated with Pika&#x27;s keyframe feature, Pikaframes, and set to a Suno track.</td><td width="50%" valign="top"><a href="https://x.com/kellyeld/status/2017975296998457690"><img src="https://pbs.twimg.com/amplify_video_thumb/2017975067175706624/img/VeUTUp-Wld5NBPIZ?format=webp&amp;name=small" alt="Surreal painted portraits morph with fish and birds" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kellyeld-457690">Surreal painted portraits morph with fish and birds</a></b><br><sub>Pika · @kellyeld · 🔖 120</sub><br>A Pika keyframe video for the creator&#x27;s own song, with self-written lyrics and Suno music: a centred sitter keeps changing face paint and headgear while fish and birds join in.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kellyeld/status/2032453281180725525"><img src="https://pbs.twimg.com/amplify_video_thumb/2032453042344460288/img/g-7pUXzoespuaOEy?format=webp&amp;name=small" alt="Walkers Cross a City of Stacked Floating Rooms" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kellyeld-725525">Walkers Cross a City of Stacked Floating Rooms</a></b><br><sub>Pika · @kellyeld · 🔖 52</sub><br>A three-minute music video where small figures walk streets lined with stacked rooms that break into a rocky path over a grey void. Midjourney images were animated with Pika keyframes for a song reworked in Suno.</td><td width="50%" valign="top"><a href="https://x.com/kellyeld/status/2013277289862041630"><img src="https://pbs.twimg.com/amplify_video_thumb/2013277125663424513/img/ZNqGM4g7Hf2v7Cpa?format=webp&amp;name=small" alt="Red assemblage insects and faces morph in sequence" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kellyeld-041630">Red assemblage insects and faces morph in sequence</a></b><br><sub>Pika · @kellyeld · 🔖 304</sub><br>A concept reel for a Carl Jung video: textured red mixed-media panels of insects and a face shift into one another through Pika keyframes, set to a Suno track called Transformation.</td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/pika_labs/status/2118401329416872326"><img src="https://pbs.twimg.com/amplify_video_thumb/2118400726292692992/img/BUl_pBUY6UBgJoUx?format=webp&amp;name=small" alt="One take circles an apartment block then pushes in" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pika_labs-872326">One take circles an apartment block then pushes in</a></b><br><sub>Pika H3 Flex · @pika_labs · 🔖 2</sub><br>The camera circles a white apartment block, moves right up to people on its balconies and draws back without a cut. Pika shared it as an example of H3 Flex camera control.</td><td width="50%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/GlitterPixely/status/2115881903077392420"><img src="https://pbs.twimg.com/amplify_video_thumb/2115881126392672256/img/7X_JGpCJRTmC2RM1?format=webp&amp;name=small" alt="Photo booth poses with a grumpy furry beast" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=glitterpixely-392420">Photo booth poses with a grumpy furry beast</a></b><br><sub>Pika H3 Flex · @GlitterPixely · 🔖 19 · <a href="https://x.com/GlitterPixely/status/2115881909490270514">prompt ↗</a></sub><br>A long-haired girl and her scowling white creature swap silly poses in rapid cuts before a red curtain, made with Pika H3 Flex. The prompt for the first clip is shared in a reply.</td><td width="50%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
