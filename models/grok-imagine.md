# Grok Imagine

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/grok-imagine.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=grok-imagine)

> Makes 1-15 s videos with sound from text, an image, up to 14 reference images or preset voices; Lite is the cheapest. Editing and extending still need the older model.

| | |
|---|---|
| **Latest** | 1.5 / 1.5 Lite |
| **Released** | 2026-06-16 |
| **Status** | Available |
| **By** | SpaceXSI (xAI) |
| **Where to use** | grok.com/imagine, Grok apps, xAI API |
| **Pricing** | API per second: 1.5 $0.08-0.25, Lite $0.02-0.14 |
| **Clip length** | 1-15 s |
| **Resolution** | 480p-1080p; references up to 720p |
| **Sound** | Lip-synced speech, effects, ambience; can be turned off |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

Video editing and extension run on the older grok-imagine-video (up to 720p). xAI's docs now use the company name SpaceXSI.

## How to prompt Grok Imagine

**Formula**

```text
[Shot] of [subject] [action] in [place]. The camera [movement]. [Light].
Sound: [ambience, effects]. [Speaker] says: "[line]"
With references: the [person] from <IMAGE_0> [action] with the [object] from <IMAGE_1>, speaking with the voice from <AUDIO_0>: "[line]"
```

**Do**

- For text-to-video, describe camera movement, lighting and sound along with the action.
- With many references, give each one a single role and place, keep the cast small and props still.
- Call images &lt;IMAGE_0>, &lt;IMAGE_1>… (a pinned first frame is &lt;IMAGE_0>) and voices &lt;AUDIO_0> to &lt;AUDIO_2>.
- For keyframes, make one still and edit it into the others so the scene matches.
- Use the same image as first and last frame to make a loop.
- When editing, say what changes and what must stay the same.

**Avoid**

- Setting an aspect ratio for image-to-video; it is ignored.
- Sending references or voices to Lite; it takes only text or one image.
- Expecting 1080p in reference mode.
- Planning on your own voice recording; the public API offers preset voices only.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Camera, light and sound in plain sentences, plus one quoted line.**

```text
A barber trims a sleepy man's beard in a small neon-lit shop at night. The camera slides slowly from the mirror to the chair. The barber taps the man's shoulder and says, "You're late, kid." Clippers buzz, rain ticks on the window.
```

**Each reference has one job: person, product, voice.**

```text
The woman from <IMAGE_0> stands at a kitchen counter, lifts the steel thermos from <IMAGE_1> and unscrews the lid so steam curls up. Looking at the camera, she says with the voice from <AUDIO_0>: "Still hot after twelve hours."
```

[Official guide ↗](https://docs.x.ai/developers/model-capabilities/video/overview) · [Grok Imagine ↗](https://x.ai/news/grok-imagine-video-1-5)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Gentle push-in with wind in the hair

A gentle push-in plus wind in the hair is a simple way to bring a portrait still to life.

```text
gentle camera push-in with wind moving the hair
```

<sub>[xAI Grok Build](https://github.com/xai-org/grok-build/blob/2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8/crates/codegen/xai-grok-tools/src/implementations/grok_build/video_gen/mod.rs#L1173) · [Apache-2.0](https://github.com/xai-org/grok-build/blob/2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Tagged reference person speaking with preset voice

Reference images and preset voices are addressed inside the text with &lt;IMAGE_i> and &lt;AUDIO_i> tags.

```text
The person from <IMAGE_1> walks toward the camera, speaking with the voice from <AUDIO_0>
```

<sub>[xAI Grok Build](https://github.com/xai-org/grok-build/blob/2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8/crates/codegen/xai-grok-tools/src/implementations/grok_build/video_gen/mod.rs#L1281) · [Apache-2.0](https://github.com/xai-org/grok-build/blob/2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Misty lake at sunrise

A text-to-video baseline: one scene, one time of day and one slow motion in a single line.

```text
A serene lake at sunrise with mist rolling over the water
```

<sub>[xAI Python SDK](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/README.md?plain=1#L186) · [Apache-2.0](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Slow zoom that brings a still alive

With an input image, the prompt only needs the camera move and a sense of life.

```text
The camera slowly zooms in as the scene comes to life
```

<sub>[xAI Python SDK](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/README.md?plain=1#L200) · [Apache-2.0](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Walking through a futuristic city with references

With reference images carrying the style and content, the text only states who does what, and where.

```text
A person walking through a futuristic city
```

<sub>[xAI Python SDK](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/README.md?plain=1#L212) · [Apache-2.0](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Add a rainbow to existing footage

A video edit can be a short imperative that names only what to add.

```text
Add a rainbow in the sky
```

<sub>[xAI Python SDK](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/README.md?plain=1#L230) · [Apache-2.0](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Extend the clip to reveal a skyline

An extension prompt describes only what happens next, here a reveal by zooming out.

```text
The camera slowly zooms out to reveal the city skyline
```

<sub>[xAI Python SDK](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/README.md?plain=1#L243) · [Apache-2.0](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Four seasons of one oak, keyframed

With first frame, keyframes and last frame pinned, the text describes the change in between and keeps the camera locked.

```text
A locked-off time-lapse of a single oak across a year: buds burst into blossom, the canopy thickens through summer, then blazes orange in autumn while clouds race overhead
```

<sub>[xAI Python SDK](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/examples/sync/video_keyframes.py#L41-L42) · [Apache-2.0](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Paper boat drifting down a rainy street

A small moving object in a wet setting gives the model one clear path to animate.

```text
A paper boat drifting down a rain-soaked street
```

<sub>[xAI TypeScript SDK](https://github.com/xai-org/xai-sdk-ts/blob/7f31aa427293cfb5c2d4092c17298d4bcaf10301/README.md?plain=1#L869) · [Apache-2.0](https://github.com/xai-org/xai-sdk-ts/blob/7f31aa427293cfb5c2d4092c17298d4bcaf10301/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Crashing waterfall with a slow pull back

For image-to-video, say which element should move and how the camera moves, in one sentence.

```text
Make the water crash down and slowly pan out the camera
```

<sub>[xAI TypeScript SDK](https://github.com/xai-org/xai-sdk-ts/blob/7f31aa427293cfb5c2d4092c17298d4bcaf10301/README.md?plain=1#L895) · [Apache-2.0](https://github.com/xai-org/xai-sdk-ts/blob/7f31aa427293cfb5c2d4092c17298d4bcaf10301/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Give a portrait subject a silver necklace

A one-object edit names the item and who gets it, and nothing else.

```text
Give the woman a silver necklace
```

<sub>[xAI TypeScript SDK](https://github.com/xai-org/xai-sdk-ts/blob/7f31aa427293cfb5c2d4092c17298d4bcaf10301/README.md?plain=1#L909) · [Apache-2.0](https://github.com/xai-org/xai-sdk-ts/blob/7f31aa427293cfb5c2d4092c17298d4bcaf10301/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (25)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Artedeingenio/status/2021253509828505823"><img src="https://pbs.twimg.com/amplify_video_thumb/2021252748855971841/img/Z-yc-JEd7wdBwKDY?format=webp&amp;name=small" alt="Retro-Futurist Short in European Graphic Novel Style" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artedeingenio-505823">Retro-Futurist Short in European Graphic Novel Style</a></b><br><sub>Grok Imagine · @Artedeingenio · 🔖 613</sub><br>A three-minute, quiet sci-fi mood piece of snowy launch decks and cluttered control rooms: Midjourney concept art, animated with great restraint in Grok Imagine, with Suno supplying voice-over and score.</td><td width="50%" valign="top"><a href="https://x.com/dvorahfr/status/2086504649251586538"><img src="https://pbs.twimg.com/amplify_video_thumb/2086504556175798272/img/GzM-PAlyAUj9gGr2?format=webp&amp;name=small" alt="Tiny critters with pink umbrellas in the rain" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dvorahfr-586538">Tiny critters with pink umbrellas in the rain</a></b><br><sub>Grok Imagine · @dvorahfr · 🔖 466</sub><br>Small doll-like bugs carry a pink parasol and a lantern over wet leaves and puddles and meet a ladybug. The creator used Grok Imagine to see how long the characters could stay the same, and says they held up.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/hedo_ist/status/2061826441709330804"><img src="https://pbs.twimg.com/amplify_video_thumb/2061824484470935553/img/Yd8Qn-Nce1LEyAGx?format=webp&amp;name=small" alt="Illustrated beach comedy with a singer on the sand" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hedo_ist-330804">Illustrated beach comedy with a singer on the sand</a></b><br><sub>Grok Imagine · @hedo_ist · 🔖 375</sub><br>A sunlit beach comedy in a bold poster-illustration style: a big man in a flowered shirt clutching his brow, a friend&#x27;s frantic phone call captioned &quot;Mom, i love you&quot;, and a singer with a microphone on the sand. The creator says Grok alone was enough for the whole short, singing lip-sync included.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chrisgwinnla-587237">Burst Frames From an Imaginary Italian Giallo</a></b><br><sub>Grok Imagine 1.5 · @ChrisGwinnLA · 🔖 211</sub><br>Short 1970s-style scenes go by: a suited man looking down in a wood-panelled room, a black-hooded figure reaching toward the camera and standing in a dark hall, a tense exchange by a window. Grok Imagine 1.5 grew them from one reference image, and the creator roughed up the picture to feel older.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/dvorahfr/status/2032484076825809004"><img src="https://pbs.twimg.com/amplify_video_thumb/2032469438834851840/img/04Y7OwzovKUnAt-3?format=webp&amp;name=small" alt="Goggled cyborg woman roams a ruined wasteland" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dvorahfr-809004">Goggled cyborg woman roams a ruined wasteland</a></b><br><sub>Grok Imagine · @dvorahfr · 🔖 872</sub><br>A woman in a three-lens headset and a suit fitted with metal parts walks past scrap structures, tangled cables and hazy flats. The creator made character and landscape as separate Grok images, joined them through image references and extended the clip rather than cutting.</td><td width="50%" valign="top"><a href="https://x.com/dvorahfr/status/2029112532204498969"><img src="https://pbs.twimg.com/amplify_video_thumb/2029110715282243584/img/oIHtLLllCyRKPIdW?format=webp&amp;name=small" alt="Sketch-drawn children chat beside a forest pond" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dvorahfr-498969">Sketch-drawn children chat beside a forest pond</a></b><br><sub>Grok Imagine · @dvorahfr · 🔖 345</sub><br>Two sketch-style children meet at a pond, talk and wander into the woods with a fox. The creator made the image, animated and extended it in Grok Imagine, and says a native-language prompt asking for no dialogue still got French lines, while a later English prompt got English.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/minchoi/status/2127624472048050384"><img src="https://pbs.twimg.com/amplify_video_thumb/2127623189031243776/img/DINoqrCnywPVS37j?format=webp&amp;name=small" alt="A lone woman walks rain-soaked Tokyo at night" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=minchoi-050384">A lone woman walks rain-soaked Tokyo at night</a></b><br><sub>Grok Imagine · @minchoi · 🔖 152 · <a href="https://x.com/minchoi/status/2127624598543888541">prompt ↗</a></sub><br>Wet neon roads, a fogged shop window and a tight close-up make a film-like 15-second Grok Imagine sequence. The creator put the prompt in a comment.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/dvorahfr/status/2031360154969534591"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2031360101915791360/pu/img/0L2RCMIevGwOhIAQ?format=webp&amp;name=small" alt="Golden-winged angel on a mountaintop at sunset" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dvorahfr-534591">Golden-winged angel on a mountaintop at sunset</a></b><br><sub>Grok Imagine · @dvorahfr · 🔖 124</sub><br>A winged woman in flowing robes stands on a peak in low golden light while the view swings around her. Image and video were both made in Grok Imagine, then lengthened with a short instruction to pan right.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Huff4Congress/status/2091703665216065863"><img src="https://pbs.twimg.com/amplify_video_thumb/2091703440850206720/img/ZolhE_KoWNT6jDEK?format=webp&amp;name=small" alt="Odysseus and Circe as a four-minute film" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=huff4congress-065863">Odysseus and Circe as a four-minute film</a></b><br><sub>Grok Imagine · @Huff4Congress · 🔖 47 · <a href="https://x.com/Huff4Congress/status/2091703665216065863">prompt ↗</a></sub><br>A live-action style short follows Odysseus through olive groves, a pen of pigs and Circe&#x27;s stone halls. The creator says a single brief asking Grok for a film of about four minutes, strong enough to win a contest, produced it.</td><td width="50%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/aimikoda/status/2128465932389330977"><img src="https://pbs.twimg.com/amplify_video_thumb/2128465511767855104/img/Emzb2M3jQdtldH6L?format=webp&amp;name=small" alt="White-haired elf swordswoman transforms into cat warrior" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aimikoda-330977">White-haired elf swordswoman transforms into cat warrior</a></b><br><sub>Grok Imagine · @aimikoda · 🔖 314 · <a href="https://x.com/aimikoda/status/2128466200715837629">prompt ↗</a></sub><br>An anime elf draws her katana, vanishes into ribbons of pale green energy and comes back in sleek feline armor. Made with Grok Imagine image-to-video, with the prompt shared in the thread.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aimikoda-334711">Elf archer draws her bow in rapid close-ups</a></b><br><sub>Grok Imagine · @aimikoda · 🔖 118 · <a href="https://x.com/aimikoda/status/2128383767924334711">prompt ↗</a></sub><br>A silver-haired elf crosses a dark forest, catches a sound and draws a rune-carved black bow, shown almost entirely through extreme close-ups and crash zooms. Text-to-video in Grok Imagine from a sectioned prompt posted with it.</td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/venturetwins/status/2048087980913648120"><img src="https://pbs.twimg.com/amplify_video_thumb/2048087816878665728/img/Mc8bgrwhI34OHA2g?format=webp&amp;name=small" alt="Three lifelike talking clips testing lip sync" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=venturetwins-648120">Three lifelike talking clips testing lip sync</a></b><br><sub>Grok Imagine · @venturetwins · 🔖 219</sub><br>An office worker at her desk, students in uniform on a Japanese side street and a man cradling a fluffy cat each speak over ambient sound. The creator tried the updated Grok Imagine video generator and says every clip took a single try.</td><td width="50%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/yunta_tsai/status/2091397023484576069"><img src="https://pbs.twimg.com/amplify_video_thumb/2091396688061870080/img/w19U_6Tbd79TDEXT?format=webp&amp;name=small" alt="How light becomes the picture on your phone" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yunta_tsai-576069">How light becomes the picture on your phone</a></b><br><sub>Grok Imagine · @yunta_tsai · 🔖 325</sub><br>An eight-minute, two-part explainer of the camera pipeline, assembled entirely by chatting on a phone: Grok Imagine made the footage, Grok Voice narrated and the Grok bot built the physics diagrams.</td><td width="50%" valign="top"><a href="https://x.com/old_pgmrs_will/status/2108908117874635170"><img src="https://pbs.twimg.com/amplify_video_thumb/2108904710912827392/img/rjuMnpWl2gJT9jv6?format=webp&amp;name=small" alt="Automated AI newscast over candy-colored 3D sets" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=old_pgmrs_will-635170">Automated AI newscast over candy-colored 3D sets</a></b><br><sub>Grok Imagine · @old_pgmrs_will · 🔖 157 · <a href="https://x.com/old_pgmrs_will/status/2108908117874635170">prompt ↗</a></sub><br>Japanese headline cards and captions walk through the day&#x27;s AI stories over candy-colored 3D backdrops. A Grok Bot agent paired with Opus 5.5 picked topics from X trends, using Grok Imagine for footage and Eleven V4 for narration.</td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/tetsuoai/status/2119341048367665201"><img src="https://pbs.twimg.com/amplify_video_thumb/2119335911423127552/img/FKEmQISwyEBJVbQr?format=webp&amp;name=small" alt="Gothic theatre sings how a transformer works" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tetsuoai-665201">Gothic theatre sings how a transformer works</a></b><br><sub>Grok Imagine 1.5 · @tetsuoai · 🔖 874</sub><br>A five-minute music video sings through the transformer paper in a candlelit opera house, with GPT-2 XL attention data and lyrics on screen. AgenC agents worked about 27 hours, mixing Grok Imagine, Seedance 2.5, MiniMax H3 and Blender shots.</td><td width="50%" valign="top"><a href="https://x.com/kallistosiii/status/2122494506566390205"><img src="https://pbs.twimg.com/media/HXSdXm2akAAactH?format=webp&amp;name=small" alt="Era-Hopping Singer Tracked by an On-Screen Year Timeline" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kallistosiii-390205">Era-Hopping Singer Tracked by an On-Screen Year Timeline</a></b><br><sub>Grok Imagine · @kallistosiii · 🔖 529</sub><br>A black-bobbed character sings through scenes from different years while a counter and progress timeline mark the jumps, with newspaper and typography interludes. The footage is from Grok Imagine and the music from Suno; Opus 5.5 is also credited.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/tetsuoai/status/2131253757338173780"><img src="https://pbs.twimg.com/amplify_video_thumb/2106969538961244162/img/RXLEXbW7NXHAtaCU?format=webp&amp;name=small" alt="Lyric video of TV eyes and a sleeping colossus" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tetsuoai-173780">Lyric video of TV eyes and a sleeping colossus</a></b><br><sub>Grok Imagine · @tetsuoai · 🔖 81</sub><br>Dreamlike scenes, such as a field of old televisions showing eyes and a boat beside a giant sculpted head, carry on-screen lyrics of a dance track. The visuals come from Grok Imagine.</td><td width="50%" valign="top"><a href="https://x.com/ozansihay/status/2085420070952649179"><img src="https://pbs.twimg.com/amplify_video_thumb/2085419634270851072/img/AG3fNuGcYtKaTg8F?format=webp&amp;name=small" alt="Caveman concert among dinosaurs, seven models compared" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ozansihay-649179">Caveman concert among dinosaurs, seven models compared</a></b><br><sub>Seedance 2.5 · @ozansihay · 🔖 178 · <a href="https://x.com/ozansihay/status/2085420070952649179">prompt ↗</a></sub><br>One Turkish prompt for a documentary-feel concert of cave people, with dinosaurs roaming nearby, is rendered in turn by FLUX 3, Seedance 2.0 and 2.5, MiniMax H3, Kling 3.0, Gemini Omni Flash and Grok Imagine 1.5. The full prompt is in the post.</td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/94vanAI/status/2033699789238378954"><img src="https://pbs.twimg.com/amplify_video_thumb/2033699690819293184/img/4Mx5Jf4Z0oecYKaN?format=webp&amp;name=small" alt="Woman rides a giant paper plane above skyscrapers" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=94vanai-378954">Woman rides a giant paper plane above skyscrapers</a></b><br><sub>Grok Imagine · @94vanAI · 🔖 13 · <a href="https://x.com/94vanAI/status/2033699789238378954">prompt ↗</a></sub><br>A woman in a pink knit sweater sits atop an enormous folded paper airplane gliding past glass towers, rivers and parks. Made with Grok Imagine, and the full prompt is in the post.</td><td width="50%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/icreatelife/status/1987063774449430763"><img src="https://pbs.twimg.com/amplify_video_thumb/1987063720108040194/img/VuuPeYmBCr09uM7y?format=webp&amp;name=small" alt="Mock JRPG gameplay through a lantern-lit market" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=icreatelife-430763">Mock JRPG gameplay through a lantern-lit market</a></b><br><sub>Grok Imagine · @icreatelife · 🔖 550 · <a href="https://x.com/icreatelife/status/1987063774449430763">prompt ↗</a></sub><br>The view trails a blonde heroine through a crowded bazaar under slanting light, complete with health bars and a minimap. The creator generated it with Grok Imagine&#x27;s text-to-video and included the whole prompt.</td><td width="50%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Artedeingenio/status/1990446754022490519"><img src="https://pbs.twimg.com/amplify_video_thumb/1990446364761747456/img/6DSQuoQNrXSals7r?format=webp&amp;name=small" alt="Nineties anime cooking scenes with ASMR kitchen sounds" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artedeingenio-490519">Nineties anime cooking scenes with ASMR kitchen sounds</a></b><br><sub>Grok Imagine · @Artedeingenio · 🔖 206</sub><br>A young woman kneads dough, works eggs in a pan and slices bread in soft hand-drawn shots. Made with Grok Imagine to look like old-school animation, with quiet kitchen sounds.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/dvorahfr/status/2107161388367938035"><img src="https://pbs.twimg.com/amplify_video_thumb/2107161243219853313/img/WTEPjK-Jc-6C0I2G?format=webp&amp;name=small" alt="Fluffy chicks tussle over a worm, seen from ground level" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dvorahfr-938035">Fluffy chicks tussle over a worm, seen from ground level</a></b><br><sub>Grok Imagine · @dvorahfr · 🔖 12 · <a href="https://x.com/dvorahfr/status/2107161388367938035">prompt ↗</a></sub><br>A plump 3D chick meets a big red earthworm, two chicks scrap over it until a hawk carries it off, then they chase a dragonfly down a dirt track. Grown in about an hour in Grok Imagine from one short opening prompt.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/riotboy2024/status/2092217560788000816"><img src="https://pbs.twimg.com/amplify_video_thumb/2092215626962190336/img/VSOTkTNsv8yUxFfS?format=webp&amp;name=small" alt="Four models, one hand-drawn chocolate bread prompt" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=riotboy2024-000816">Four models, one hand-drawn chocolate bread prompt</a></b><br><sub>Seedance 2.5 · @riotboy2024 · 🔖 1.7k · <a href="https://x.com/riotboy2024/status/2092217560788000816">prompt ↗</a></sub><br>One six-shot, hands-only baking brief in Korean is run on Grok, MiniMax H3, Seedance 2.5 and Wan 3.0. The creator ranks Seedance top, noting H3 returned live action and Wan added forbidden music.</td><td width="50%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kaolti/status/2084650873880219929"><img src="https://pbs.twimg.com/amplify_video_thumb/2084650558820958208/img/VD2Xne_hTMHoyI7n?format=webp&amp;name=small" alt="Moving Mask Reveals a Restyled Macro Beetle World" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kaolti-219929">Moving Mask Reveals a Restyled Macro Beetle World</a></b><br><sub>Grok Imagine · @kaolti · 🔖 672</sub><br>On a mock landing page, a ragged glowing mask sweeps across a macro nature scene to uncover a restyled version underneath. It combines Grok Imagine footage, Kling O1 restyling and Fable.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/KnightWorlds/status/2115786168985870531"><img src="https://pbs.twimg.com/amplify_video_thumb/2115785431933444096/img/l60Q96XKSFOROJno?format=webp&amp;name=small" alt="Camera drifts inside a frozen knighting painting" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=knightworlds-870531">Camera drifts inside a frozen knighting painting</a></b><br><sub>Grok Imagine · @KnightWorlds · 🔖 16 · <a href="https://x.com/KnightWorlds/status/2115786168985870531">prompt ↗</a></sub><br>A classical painting of a crowned woman knighting a kneeling warrior becomes a still diorama the camera pushes into and circles. The painting was uploaded to Grok Imagine with a posted prompt that keeps every element motionless and moves only the viewpoint.</td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
