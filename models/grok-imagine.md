# Grok Imagine

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/grok-imagine.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=grok-imagine)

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
- Call images <IMAGE_0>, <IMAGE_1>… (a pinned first frame is <IMAGE_0>) and voices <AUDIO_0> to <AUDIO_2>.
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

## Community cases (8)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/dvorahfr/status/2029112532204498969"><img src="https://pbs.twimg.com/amplify_video_thumb/2029110715282243584/img/oIHtLLllCyRKPIdW.jpg" alt="Sketch-drawn children chat beside a forest pond" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dvorahfr-498969">Sketch-drawn children chat beside a forest pond</a></b><br><sub>Grok Imagine · @dvorahfr · 🔖 345</sub><br>Two sketch-style children meet at a pond, talk and wander into the woods with a fox. The creator made the image, animated and extended it in Grok Imagine, and says a native-language prompt asking for no dialogue still got French lines, while a later English prompt got English.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/dvorahfr/status/2031360154969534591"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2031360101915791360/pu/img/0L2RCMIevGwOhIAQ.jpg" alt="Golden-winged angel on a mountaintop at sunset" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dvorahfr-534591">Golden-winged angel on a mountaintop at sunset</a></b><br><sub>Grok Imagine · @dvorahfr · 🔖 124</sub><br>A winged woman in flowing robes stands on a peak in low golden light while the view swings around her. Image and video were both made in Grok Imagine, then lengthened with a short instruction to pan right.</td><td width="33%" valign="top"><a href="https://x.com/Huff4Congress/status/2091703665216065863"><img src="https://pbs.twimg.com/amplify_video_thumb/2091703440850206720/img/ZolhE_KoWNT6jDEK.jpg" alt="Odysseus and Circe as a four-minute film" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=huff4congress-065863">Odysseus and Circe as a four-minute film</a></b><br><sub>Grok Imagine · @Huff4Congress · 🔖 47</sub><br>A live-action style short follows Odysseus through olive groves, a pen of pigs and Circe&#x27;s stone halls. The creator says a single brief asking Grok for a film of about four minutes, strong enough to win a contest, produced it.</td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/aimikoda/status/2128465932389330977"><img src="https://pbs.twimg.com/amplify_video_thumb/2128465511767855104/img/Emzb2M3jQdtldH6L.jpg" alt="White-haired elf swordswoman transforms into cat warrior" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aimikoda-330977">White-haired elf swordswoman transforms into cat warrior</a></b><br><sub>Grok Imagine · @aimikoda · 🔖 314</sub><br>An anime elf draws her katana, vanishes into ribbons of pale green energy and comes back in sleek feline armor. Made with Grok Imagine image-to-video, with the prompt shared in the thread.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aimikoda-334711">Elf archer draws her bow in rapid close-ups</a></b><br><sub>Grok Imagine · @aimikoda · 🔖 118</sub><br>A silver-haired elf crosses a dark forest, catches a sound and draws a rune-carved black bow, shown almost entirely through extreme close-ups and crash zooms. Text-to-video in Grok Imagine from a sectioned prompt posted with it.</td><td width="33%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/venturetwins/status/2048087980913648120"><img src="https://pbs.twimg.com/amplify_video_thumb/2048087816878665728/img/Mc8bgrwhI34OHA2g.jpg" alt="Three lifelike talking clips testing lip sync" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=venturetwins-648120">Three lifelike talking clips testing lip sync</a></b><br><sub>Grok Imagine · @venturetwins · 🔖 219</sub><br>An office worker at her desk, students in uniform on a Japanese side street and a man cradling a fluffy cat each speak over ambient sound. The creator tried the updated Grok Imagine video generator and says every clip took a single try.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/dvorahfr/status/2107161388367938035"><img src="https://pbs.twimg.com/amplify_video_thumb/2107161243219853313/img/WTEPjK-Jc-6C0I2G.jpg" alt="Feisty fluffy chick seen from ground level" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dvorahfr-938035">Feisty fluffy chick seen from ground level</a></b><br><sub>Grok Imagine · @dvorahfr · 🔖 12</sub><br>A plump 3D chick struts, squabbles with a yellow rival and faces off with a passing dragonfly, filmed from near the dirt. Grown in about an hour in Grok Imagine from one short opening prompt.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/KnightWorlds/status/2115786168985870531"><img src="https://pbs.twimg.com/amplify_video_thumb/2115785431933444096/img/l60Q96XKSFOROJno.jpg" alt="Camera drifts inside a frozen knighting painting" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=knightworlds-870531">Camera drifts inside a frozen knighting painting</a></b><br><sub>Grok Imagine · @KnightWorlds · 🔖 16</sub><br>A classical painting of a crowned woman knighting a kneeling warrior becomes a still diorama the camera pushes into and circles. The painting was uploaded to Grok Imagine with a posted prompt that keeps every element motionless and moves only the viewpoint.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
