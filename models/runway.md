# Runway

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/runway.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=runway)

> Gen-4.5 makes 2-10 s, 720p clips from text or an image. Aleph 2.0 edits existing video of up to 30 s from written instructions.

| | |
|---|---|
| **Latest** | Gen-4.5, Aleph 2.0 |
| **Released** | 2026-05-21 |
| **Status** | Available |
| **By** | Runway |
| **Where to use** | runway.com paid plans, or API (gen4.5, aleph2) |
| **Pricing** | Plans from $12/month billed yearly; API $0.12/s (Gen-4.5), $0.28/s (Aleph 2.0) |
| **Clip length** | 2-10 s; Aleph edits up to 30 s |
| **Resolution** | 720p; Aleph up to 1080p |
| **Sound** | — |
| **Inputs** | Text only, Image to video, Video editing |

Runway's own pages disagree on whether Gen-4.5 generates sound, so test before relying on it. The platform also offers other companies' models.

## How to prompt Runway

**Formula**

```text
Text to video:
[Shot type], [camera movement]: [subject] [action] in [environment]. [Light, style, extra detail].
Image to video:
The [subject] [action]. The camera [movement]. Then [next action].
```

**Do**

- For text-to-video, lead with shot type and camera, then subject, action, setting and extra detail.
- For image-to-video, describe only motion: what the subject does and how the camera moves.
- Order events with “then” or time marks such as [00:01].
- In Aleph, open with a verb (add, remove, change, replace, re-light, re-style) and describe the result.
- Say what you want to happen rather than what you do not want.

**Avoid**

- Tight cause-and-effect chains; Runway lists effects arriving before causes as a Gen-4.5 flaw.
- API prompts over 1,000 characters.
- Re-describing what the input image already shows.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Camera first, then subject, action, place and light.**

```text
Low-angle tracking shot: a courier on a yellow bicycle weaves through a flooded market street at dawn, spray fanning from the wheels. Warm light breaks between the awnings, handheld feel.
```

**Aleph: a verb plus the result, then what stays.**

```text
Re-light the scene as late evening: the street lamps switch on and the sky turns deep blue. Keep the people, their movement and the framing as they are.
```

[Official guide ↗](https://help.runwayml.com/hc/en-us/articles/47313737321107-Text-to-Video-Prompting-Guide) · [Runway ↗](https://runway.com/research/introducing-runway-gen-4.5)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Foggy coastal lighthouse on 35mm film

Ending a scene sentence with a film gauge (35mm) sets the image's texture.

```text
A lighthouse in coastal fog as waves crash against the rocks, 35mm film
```

<sub>[Runway CLI](https://github.com/runwayml/cli/blob/cab1e43aaf747afb7ee162e95693be52e25e61dc/README.md?plain=1#L105) · [Apache-2.0](https://github.com/runwayml/cli/blob/cab1e43aaf747afb7ee162e95693be52e25e61dc/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Easter makeover for a cat video

A video edit paired with a keyframe image: the text only names what to add.

```text
Add the easter elements to the cat video
```

<sub>[Runway API spec (runwayml/openapi)](https://github.com/runwayml/openapi/blob/0e1a8daa5e22c1b921ac061cc393ad8605e3332c/openapi.with-code-samples.json#L31732) · [Apache-2.0](https://github.com/runwayml/openapi/blob/0e1a8daa5e22c1b921ac061cc393ad8605e3332c/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Astronaut finds a glowing alien forest

A single story sentence is the whole input to Runway's multi-shot video recipe.

```text
A lone astronaut discovers a glowing forest on a distant planet
```

<sub>[Runway API spec (runwayml/openapi)](https://github.com/runwayml/openapi/blob/0e1a8daa5e22c1b921ac061cc393ad8605e3332c/openapi.with-code-samples.json#L33572) · [Apache-2.0](https://github.com/runwayml/openapi/blob/0e1a8daa5e22c1b921ac061cc393ad8605e3332c/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Zoom out while the product sparkles

Image-to-video for ads (run on Seedance 2): one camera move plus one small effect on the product.

```text
Camera slowly zooms out, product sparkles
```

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-generate-video/SKILL.md?plain=1#L83) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Golden retriever in a wildflower field at sunset

Gen-4.5 text-to-video: subject, action, place and light in one sentence.

```text
A golden retriever running through a field of wildflowers at sunset
```

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · © 2026 RunwayML, Inc. (MIT). Prompt strings copied unchanged from code samples in the rw-integrate-video skill at commit 16353db (since replaced); Chinese translations added.</sub>

### Bring a still to life with a gentle wind

Image-to-video: the still carries the content; add one soft motion.

```text
The scene comes to life with gentle wind
```

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · © 2026 RunwayML, Inc. (MIT). Prompt strings copied unchanged from code samples in the rw-integrate-video skill at commit 16353db (since replaced); Chinese translations added.</sub>

### Slow pan right to reveal mountains

One named camera move and what it reveals.

```text
Camera slowly pans right revealing a mountain range
```

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · © 2026 RunwayML, Inc. (MIT). Prompt strings copied unchanged from code samples in the rw-integrate-video skill at commit 16353db (since replaced); Chinese translations added.</sub>

### Restyle footage as a cartoon

Gen-4 Aleph video-to-video restyle: one instruction over existing footage.

```text
Transform into an animated cartoon style
```

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · © 2026 RunwayML, Inc. (MIT). Prompt strings copied unchanged from code samples in the rw-integrate-video skill at commit 16353db (since replaced); Chinese translations added.</sub>

### Day to night at a mountain cabin

First and last frame images plus one transition sentence (the sample runs Seedance 2 through Runway).

```text
Smooth transition from day to night in a cozy mountain cabin
```

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · © 2026 RunwayML, Inc. (MIT). Prompt strings copied unchanged from code samples in the rw-integrate-video skill at commit 16353db (since replaced); Chinese translations added.</sub>

### Orbiting product reveal for a vertical ad

With the product photo as reference (Seedance 2), the text describes motion and light and lets the background change mid-shot.

```text
Smooth camera orbit around the product, soft studio lighting, clean white background fading to lifestyle setting, elegant product reveal
```

<sub>[Runway Studio Skills](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/COOKBOOK.md?plain=1#L41) · [MIT](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Golden-hour push-in ending on product detail

Ends the camera move on a named close-up, so the clip has a clear final frame.

```text
Slow dolly push-in on the product, warm golden hour lighting, premium feel, camera settles on a close-up of the product details
```

<sub>[Runway Studio Skills](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/COOKBOOK.md?plain=1#L52) · [MIT](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Product turning on a marble pedestal

A square product shot: the subject rotates on a pedestal while light and background stay calm.

```text
Product slowly rotating on a marble pedestal, soft ambient light, clean minimal background, studio photography feel
```

<sub>[Runway Studio Skills](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/COOKBOOK.md?plain=1#L63) · [MIT](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Lifestyle product shot with natural interaction

A lifestyle preset asks for natural use of the product rather than a studio orbit.

```text
Product in a real-world setting, natural lighting, person interacting with the product naturally, warm and inviting atmosphere
```

<sub>[Runway Studio Skills](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/COOKBOOK.md?plain=1#L105) · [MIT](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Dark tech reveal with accent lighting

A gadget preset pairs a dark background and accent light with a slow push-in.

```text
Dramatic lighting on the product, slow camera push-in revealing details, dark background with accent lighting, futuristic feel
```

<sub>[Runway Studio Skills](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/COOKBOOK.md?plain=1#L108) · [MIT](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Dewy skincare close-up with soft bokeh

Texture cues such as dewdrops and soft bokeh carry the premium skincare feel.

```text
Close-up of the product with soft bokeh background, dewdrops on the surface, gentle camera movement, spa-like atmosphere, luxurious
```

<sub>[Runway Studio Skills](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/COOKBOOK.md?plain=1#L111) · [MIT](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Steaming food on a styled table

Writes steam or condensation into the shot as the sensory cue that makes food look appetising.

```text
Product on a styled table setting, steam or condensation visible, warm ambient lighting, appetizing presentation, slow camera dolly
```

<sub>[Runway Studio Skills](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/COOKBOOK.md?plain=1#L114) · [MIT](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (22)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=yZefgqg2OU8"><img src="https://i.ytimg.com/vi/yZefgqg2OU8/maxresdefault.jpg" alt="Veiled woman in a black desert turns vengeful" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-yzefgqg2ou8">Veiled woman in a black desert turns vengeful</a></b><br><sub>Runway · @Alex Naghavi</sub><br>A 48-hour Runway Gen:48 contest entry, this dialogue-free short sets a lavish banquet in a black desert and follows a veiled woman whose endless giving turns into revenge. Visuals used Midjourney and Runway, with sound by Dan Taplin, and it took a People&#x27;s Choice honor.</td><td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=gW34giOGl4g"><img src="https://i.ytimg.com/vi/gW34giOGl4g/maxresdefault.jpg" alt="Shot-reverse-shot talk between two consistent sci-fi characters" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-gw34giogl4g">Shot-reverse-shot talk between two consistent sci-fi characters</a></b><br><sub>Runway 4 · @Director Dave Clark</sub><br>A man and a woman talk across a table in a teal-lit sci-fi canteen, covered like a live-action scene with a two-shot, close-ups and over-the-shoulders. ChatGPT helped plan the shots, Veo and Runway Gen-4 turned stills into video, and Dreamina or OmniHuman handled lip sync.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/genel_ai/status/2014611775627653487"><img src="https://pbs.twimg.com/amplify_video_thumb/2014610435547574272/img/U8Ffkvh22ChAqOw_?format=webp&amp;name=small" alt="Winter seaside road trip with a quiet heroine" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=genel_ai-653487">Winter seaside road trip with a quiet heroine</a></b><br><sub>Runway 4.5 · @genel_ai · 🔖 163</sub><br>A woman dozes in a moving car, stands on a snowy shore and gazes into the evening light under a cool film grade. Made with Runway Gen-4.5 image-to-video; the creator praises its camerawork and colour but says prompt fidelity and consistency still slip.</td><td width="50%" valign="top"><a href="https://x.com/TomLikesRobots/status/2015202621728952347"><img src="https://pbs.twimg.com/amplify_video_thumb/2015201026446385152/img/Imz_X76VFlVMxKt1?format=webp&amp;name=small" alt="Anime Girl Fades from a Sunlit Street" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tomlikesrobots-952347">Anime Girl Fades from a Sunlit Street</a></b><br><sub>Runway 4.5 · @TomLikesRobots · 🔖 20</sub><br>A short anime story called Missing, where a girl with a bob walks a quiet sunny street and slowly turns translucent. Keyframes were built from a single image with Nano Banana, animated in Runway Gen-4.5 and scored with Suno.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=3UFU9qoX2Ec"><img src="https://i.ytimg.com/vi/3UFU9qoX2Ec/maxresdefault.jpg" alt="Gothic claymation-style hunt for grandma&#x27;s vanished cats" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-3ufu9qox2ec">Gothic claymation-style hunt for grandma&#x27;s vanished cats</a></b><br><sub>Runway 4 · @Paige Piskin</sub><br>A silent clay-look short: while her family packs up a late grandmother&#x27;s old house, a girl finds a note about the cats, visits the grave and meets a black cat there. It was made for Runway&#x27;s Gen48 in about four hours, using Gen-4 reference images and designs from Krea and ChatGPT.</td><td width="50%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/MayorKingAI/status/2015893708751962176"><img src="https://pbs.twimg.com/amplify_video_thumb/2015893631841009665/img/oDNJo17BFHYYYimZ?format=webp&amp;name=small" alt="Kling 2.6 and Gen-4.5 action shots head-to-head" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mayorkingai-962176">Kling 2.6 and Gen-4.5 action shots head-to-head</a></b><br><sub>Runway 4.5 · @MayorKingAI · 🔖 174 · <a href="https://x.com/MayorKingAI/status/2015893775290335252">prompt ↗</a></sub><br>A soldier fleeing a blast, a fire-breathing dragon and a lightning-lit gargoyle appear in stacked comparisons of Kling 2.6 and Runway Gen-4.5. Source stills came from Nano Banana Pro, and the thread lists the prompts for all nine tests.</td><td width="50%" valign="top"><a href="https://x.com/0xInk_/status/2014248415291715716"><img src="https://pbs.twimg.com/amplify_video_thumb/2014247869830852608/img/7-O6IRwHLMTEOpmg?format=webp&amp;name=small" alt="Rider drifts a sci-fi bike across a white void" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=0xink_-715716">Rider drifts a sci-fi bike across a white void</a></b><br><sub>Runway 4.5 · @0xInk_ · 🔖 68</sub><br>A woman in a hoodie and wraparound shades leans into a futuristic motorbike as it kicks up thick dust on a seamless white stage. The eight-second shot is an early experiment with Runway Gen-4.5.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/1971230761173828065"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1971230737773805568/pu/img/olicNY9HCjE-UHiJ?format=webp&amp;name=small" alt="Eight video models ride the same mountain road" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-828065">Eight video models ride the same mountain road</a></b><br><sub>Wan 2.5 · @HBCoop_ · 🔖 466 · <a href="https://x.com/HBCoop_/status/1971230761173828065">prompt ↗</a></sub><br>A grid of motorbike rides generated from one first-person racing prompt on Veo 3, Kling 2.5, PixVerse 5, Wan 2.5, Runway Gen-4, Luma Ray3, Hailuo 02 and Seedance Pro, with up to four tries each. The prompt is printed in the middle of the frame.</td><td width="50%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/JoelKwartler/status/1995530996960391612"><img src="https://pbs.twimg.com/amplify_video_thumb/1995530243277533184/img/dYA5H-DY4ILAQdc9?format=webp&amp;name=small" alt="Same prompts on Runway Gen-2 and Gen-4.5" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=joelkwartler-391612">Same prompts on Runway Gen-2 and Gen-4.5</a></b><br><sub>Runway 4.5 · @JoelKwartler · 🔖 78 · <a href="https://x.com/JoelKwartler/status/1995530996960391612">prompt ↗</a></sub><br>Stacked clips of a bird, a jogger with an apple and a passing train set Runway&#x27;s 2023 model against Gen-4.5. Both generations ran identical short text prompts, printed on screen.</td><td width="50%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Diesol/status/2015465756482564295"><img src="https://pbs.twimg.com/amplify_video_thumb/2015465267791327232/img/Qm7wqkf7ZM799_VU?format=webp&amp;name=small" alt="Alternate 1984 Mars Bathed in Orange Haze" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=diesol-564295">Alternate 1984 Mars Bathed in Orange Haze</a></b><br><sub>Runway 4.5 · @Diesol · 🔖 101</sub><br>A two-minute piece of retro-future Mars world-building: wrecked hulls, crews in rock tunnels and lone figures crossing red dust. Diesol animated the stills with Runway&#x27;s Gen-4.5.</td><td width="50%" valign="top"><a href="https://x.com/KanaWorks_AI/status/1968937683415408677"><img src="https://pbs.twimg.com/amplify_video_thumb/1968935212735414273/img/lNXUMJxK8ywjqEEC?format=webp&amp;name=small" alt="Six models animate a Pegasus herd under stars" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kanaworks_ai-408677">Six models animate a Pegasus herd under stars</a></b><br><sub>Luma Ray 3 · @KanaWorks_AI · 🔖 37 · <a href="https://x.com/KanaWorks_AI/status/1968937683415408677">prompt ↗</a></sub><br>A shonen-style herd of winged horses races over a glowing sea, rendered by Seedance Pro 1, Veo 3, Ray3, Kling 2.1, Runway Gen-4 and Hailuo 02 from one prompt and one start frame. Each model&#x27;s best of five takes is shown.</td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/rayisdoingfilm/status/1950923736619610297"><img src="https://pbs.twimg.com/amplify_video_thumb/1950922025796513792/img/SlmG0yqiHFkL2y7n?format=webp&amp;name=small" alt="Mushroom-capped creature wanders a glowing blue forest" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rayisdoingfilm-610297">Mushroom-capped creature wanders a glowing blue forest</a></b><br><sub>Runway Aleph · @rayisdoingfilm · 🔖 347</sub><br>A round yellow creature with a mossy cap and glowing cheeks explores a bioluminescent woodland over several shots. All of it came from Runway Aleph, reusing one starting clip as the character reference.</td><td width="50%" valign="top"><a href="https://x.com/AiFreak_tool/status/2014224727603359951"><img src="https://pbs.twimg.com/amplify_video_thumb/2014222657063976960/img/qHOjoDE02028NNKp?format=webp&amp;name=small" alt="Yellow tortoise surfs a cloud past floating towers" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aifreak_tool-359951">Yellow tortoise surfs a cloud past floating towers</a></b><br><sub>Runway 4.5 · @AiFreak_tool · 🔖 53</sub><br>A cartoon tortoise with a little bird sidekick rides a cloud between brick towers hanging in the sky. The creator tried Runway Gen-4.5 right at release and felt the 3D animation was close to cinema quality.</td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=zT--pV0gMf8"><img src="https://i.ytimg.com/vi/zT--pV0gMf8/maxresdefault.jpg" alt="Voice memo becomes a giant river eel comedy" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-zt--pv0gmf8">Voice memo becomes a giant river eel comedy</a></b><br><sub>Runway 4.5 · @daito manabe</sub><br>From one iPhone voice memo plus a brief request, Codex with custom skills wrote the script, ran Runway Gen-4.5 through its API, added Japanese subtitles and uploaded a one-minute comedy with no shot-by-shot editing. Night fishermen and an enormous eel-like fish set up a deadpan joke about a Nakameguro delicacy served at a formal dinner.</td><td width="50%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=coffeevectors-462178">Phone Face Acting Drives a Veo 3 Scene</a></b><br><sub>Runway Act Two · @CoffeeVectors · 🔖 397</sub><br>A Veo 3 shot of a woman in a red-lit corridor gets a new performance: Runway Act Two maps the creator&#x27;s own iPhone face close-up onto her, and ElevenLabs swaps the voice. The original clip is shown for comparison.</td><td width="50%" valign="top"><a href="https://x.com/rayisdoingfilm/status/1951644970785353784"><img src="https://pbs.twimg.com/amplify_video_thumb/1951644029541564416/img/h6ebB0ZxXq_GW4P-?format=webp&amp;name=small" alt="Drawn red path guides a forest creature" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rayisdoingfilm-353784">Drawn red path guides a forest creature</a></b><br><sub>Runway Aleph · @rayisdoingfilm · 🔖 329</sub><br>Runway Aleph reworks a source video so the creature travels along a red motion path drawn on an added sketch image. The short prompt is in the replies.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=eOsTHYMv8xs"><img src="https://i.ytimg.com/vi/eOsTHYMv8xs/maxresdefault.jpg" alt="Masked driver short grown from one stock shot" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-eosthymv8xs">Masked driver short grown from one stock shot</a></b><br><sub>Runway Aleph · @Sachin Shrestha</sub><br>Only the opening street view is Pexels stock; Runway Aleph generated what follows, including a black SUV in heavy rain, a masked figure at the wheel, a drive-through speaker and a bespectacled driver at dusk. The creator calls it a first version and sees the method helping with rough cuts and VFX planning.</td><td width="50%" valign="top"><a href="https://x.com/jerrod_lew/status/1951640088414146688"><img src="https://pbs.twimg.com/amplify_video_thumb/1951639907081863168/img/WzIlLTaFE3Rc5tEd?format=webp&amp;name=small" alt="Aleph adds sweeping camera transitions to existing shots" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jerrod_lew-146688">Aleph adds sweeping camera transitions to existing shots</a></b><br><sub>Runway Aleph · @jerrod_lew · 🔖 251</sub><br>Side-by-side views show an explosion, a waterfall and a subway platform before and after Runway Aleph swings the camera to a new viewpoint, with no closing frame to guide it. The creator was trying out a prompt approach another user had shared.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/oFaleco/status/1950133789407019427"><img src="https://pbs.twimg.com/amplify_video_thumb/1950133268713517056/img/SN8UghFGDG0vS57w?format=webp&amp;name=small" alt="Aleph restyles two park clips with one-line prompts" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ofaleco-019427">Aleph restyles two park clips with one-line prompts</a></b><br><sub>Runway Aleph · @oFaleco · 🔖 156</sub><br>Early-access Runway Aleph tests sit above their source clips with the text used: a man strolling and a man on a bench are each restyled four ways. The results range from a thunderstorm, snow, sunset and spring flowers to a psychedelic world, a wrecked city and a war scene.</td><td width="50%" valign="top"><a href="https://x.com/simeonnz/status/1953058182450037036"><img src="https://pbs.twimg.com/amplify_video_thumb/1953057265663320064/img/mKfKFSlpCOMAU3W6?format=webp&amp;name=small" alt="Marked-Up First Frame Adds Underwater Smoke Plumes" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=simeonnz-037036">Marked-Up First Frame Adds Underwater Smoke Plumes</a></b><br><sub>Runway Aleph · @simeonnz · 🔖 110 · <a href="https://x.com/simeonnz/status/1953058182450037036">prompt ↗</a></sub><br>Runway Aleph adds purple and orange plumes to footage of a diver seated before a sunken structure, following instructions drawn on the first frame. The marked frame and original clip are in the replies.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/jerrod_lew/status/2058291000561566134"><img src="https://pbs.twimg.com/amplify_video_thumb/2058290945796517888/img/T6zMrWqENzvkUpOK?format=webp&amp;name=small" alt="One skateboard move carried across swapped worlds" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jerrod_lew-566134">One skateboard move carried across swapped worlds</a></b><br><sub>Runway Aleph 2 · @jerrod_lew · 🔖 29</sub><br>The same skateboarder glides down a sunset highway, past big cats on a forest road and over the sea on a glowing hoverboard. The creator explains Aleph 2 can edit from any frame: Nano Banana 2 redraws that frame and the change is applied to the whole clip.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/MartinNebelong/status/1951684278951268674"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1951684185287979008/pu/img/aMtK4WlRyJ1JQOKc?format=webp&amp;name=small" alt="Rough 3D sculpt becomes a photoreal fisherman mini-story" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=martinnebelong-268674">Rough 3D sculpt becomes a photoreal fisherman mini-story</a></b><br><sub>Runway Aleph · @MartinNebelong · 🔖 23</sub><br>Runway Aleph reshapes one of the creator&#x27;s rough Dreams sculpts into a jungle elder, then a storm-tossed fisherman who later turns up on a motel TV and in a dockside interview, with captions narrating each change. The first two versions play beneath the original for comparison, Sora video-to-video cleans up detail, and the creator&#x27;s reply credits Runway Act-Two for the lip-sync.</td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
