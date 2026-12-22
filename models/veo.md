# Veo

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/veo.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=veo)

> Google's previous main video model: 4, 6 or 8 s clips with synced sound, up to 4K. Still GA on Google Cloud, but the Gemini API has replaced it with Gemini Omni.

| | |
|---|---|
| **Latest** | 3.1 |
| **Released** | 2025-10-15 |
| **Status** | Available |
| **By** | Google |
| **Where to use** | Google Cloud API; Veo 3.1 Lite in Flow |
| **Pricing** | With audio at 720p: Lite $0.05/s, Fast $0.10, Standard $0.40 |
| **Clip length** | 4, 6 or 8 s |
| **Resolution** | 720p, 1080p, 4K (Lite: no 4K) |
| **Sound** | Dialogue, SFX, ambience |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

GA on Google Cloud since 2025-11-17, retiring May 4, 2027 or later; Lite is still Preview. Gemini API Veo 3.1 previews shut down 2026-10-22. In Flow, the only Veo left is 3.1 Lite, next to Omni Flash 1.2.

## How to prompt Veo

**Formula**

```text
[Shot size, angle, camera move, lens]: [subject] [action] in [setting]. [Style and mood].
[Speaker] says, "[line]".
SFX: [sound effect].
Ambient noise: [background sound].
```

**Do**

- Order the prompt: camera, subject, action, setting, style.
- Use camera words: dolly, tracking, aerial, POV, low angle, shallow depth of field.
- Quote dialogue; label sound with 'SFX:' and 'Ambient noise:'.
- Describe the scene you want instead of what should be missing.
- Within 8 s, script shots with timestamps like [00:00-00:02].
- For a planned transition, give first and last frames and describe the move and sound between.

**Avoid**

- 'No' or 'don't' in the negative-prompt field; just list the items.
- Prompts in languages other than English.
- Plots longer than 8 s in one prompt; use extension instead.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Camera first, a quoted line, labelled sound.**

```text
Low-angle tracking shot, 35mm look: a young drummer carries a snare drum down a rain-soaked alley, neon reflections in the puddles, moody blue and amber. He stops under an awning and says, "We're late again."
SFX: one crisp rimshot.
Ambient noise: steady rain and distant traffic.
```

**Three timestamped shots within 8 seconds.**

```text
[00:00-00:02] Extreme close-up: thread slips through the eye of a needle.
[00:02-00:05] The camera pulls back to a tailor's hands stitching a navy lapel.
[00:05-00:08] Wide shot of the small shop at night, one lamp on. SFX: scissors snip.
```

[Official guide ↗](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1) · [Veo ↗](https://deepmind.google/models/veo/)

## Copy-ready prompts from official sources

### Garden gnome sings a pop song

Shortest text-to-video recipe: who, what sound they make and where, in one line (the notebook runs it at 16:9, 6 s, audio on).

```text
a garden gnome singing a pop song in a whimsical outdoor garden
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_video_generation.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Potter praises a bowl on the wheel

A colon after 'remarks' puts a spoken line inside an action shot; generated 9:16 with audio on Veo 3.1 Fast.

```text
sculpting a bowl on a pottery wheel while the person sculpting remarks: wow, I love this one
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_video_generation.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### White chair spins and turns purple

Ties a color change to one 360-degree rotation, so the transformation has a clear start, path and end (Veo 3.1 Lite).

```text
A sleek, modern white swivel chair begins to rotate smoothly in a full 360-degree circle. As it spins, a vibrant purple glow gradually washes over the fabric, transitioning the chair from pure white to a deep royal purple by the time it completes its rotation.
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_video_generation.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Zoom out over a flower field

Image-to-video: the still already gives the scene, so the prompt only asks for a camera move and the music.

```text
zoom out of the flower field, play whimsical music
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_video_generation.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Glass of milk placed beside cookies

First-and-last-frame control: a cookie still and a cookies-with-milk still are the endpoints; the text describes the action between them.

```text
a hand reaches in and places a glass of milk next to the plate of cookies
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_advanced_controls.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Chipmunk climbs down to join a rabbit

Interpolation between two forest stills: name the character, the path it takes and where it ends up.

```text
the chipmunk climbs down the tree to sit next to the rabbit
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_advanced_controls.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Butterfly lands on a flower

Video extension: describe only what happens next in the existing clip (a 7-second continuation of a red-flower video).

```text
a butterfly flies in and lands on the flower
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_advanced_controls.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Two people chat over coffee

Two subject reference images keep both people consistent; the text adds the setting, the action and the conversation topic.

```text
a woman and a man drinking a cup of coffee in a cafe, chatting about the new restaurant around the block
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_reference_to_video.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Corgi jumps onto the couch to read

A single scene reference fixes the living room while the text introduces a new character and a chain of actions.

```text
a Corgi walks around in a living room, then jumps on the couch and starts reading a book on the coffee table
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_reference_to_video.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Vase of flowers set on a kitchen table

A product reference image keeps the vase consistent while someone carries it in and sets it down.

```text
a person walks in carrying a vase full of flowers and places the vase on a kitchen table
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_reference_to_video.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Woman wheels a blue suitcase through flowers

Combines scene, product and person references, then uses a shot size to frame them together.

```text
a wide shot of a woman wheeling a blue suitcase through a flower field
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_reference_to_video.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Shaman portrait with a mechanical owl

Dense subject description: skin, clothing, props and a companion together make one very specific character.

```text
"A hyper-realistic, cinematic portrait of a wise, androgynous shaman of
indeterminate age. Their weathered skin is etched with intricate, bioluminescent
circuit-like tattoos that pulse with a soft, cyan light. They are draped in
ceremonial robes woven from dark moss and shimmering, metallic fiber-optic
threads. In one hand, they hold a gnarled wooden staff entwined with glowing
energy conduits and topped with a floating, crystalline artifact. Perched on
their shoulder is a small, mechanical owl with holographic wings and camera-lens
eyes that blink with a soft, red light. Their expression is serene and ancient,
eyes holding a deep, knowing look"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#subject) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Gloved hand extracts a hidden data chip

Sequences actions and an emotional turn: a careful cut, the extraction, then an off-screen creak that flips calm into alarm.

```text
"A gloved hand carefully slices open the spine of an ancient, leather-bound book
with a scalpel. The hand then delicately extracts a tiny, metallic data chip
hidden within the binding. The character's eyes, previously focused and calm,
widen in a flash of alarm as a floorboard creaks off-screen. They quickly palm
the chip, their head snapping up to scan the dimly lit room, their body tense
and listening for any other sound"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#action) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Rainy street of giant glowing mushrooms

World-building in one scene: place, light source, reflections and the only sounds you hear.

```text
"The scene is a rain-slicked, crumbling street in a forgotten city, shrouded in
perpetual twilight. Giant, bioluminescent mushrooms have sprouted from the
cracked asphalt, casting an eerie, pulsating green and purple glow onto the
decaying facades of skeletal skyscrapers. A gentle, constant rain creates
shimmering reflections in the puddles below, and the only sounds are the soft
patter of rain and a low, otherworldly hum from the glowing fungi"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#scene-or-context) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Bird's-eye view of a hedge maze

Names the camera angle first, then adds one contrasting detail, a red coat, so the eye has a target.

```text
"A bird's-eye view of a vast, intricate maze made of high green hedges. A lone
figure in a red coat is visible, moving through the labyrinthine paths below"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#camera-angles) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Slow zoom into an ancient compass

Writes the zoom from its starting frame to its ending frame, so the camera move has a clear destination.

```text
"A slow, dramatic zoom in on a mysterious, ancient compass lying on a dusty map.
The camera starts wide, showing the map and a flickering candle, then smoothly
zooms in until the intricate, glowing symbols on the compass face fill the
entire frame"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#camera-movements) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Rack focus from a bullet casing to a witness

Rack focus: name the foreground object, the background subject and the direction focus travels.

```text
"A medium shot of a detective's hand in the foreground, holding a single, spent
bullet casing. The camera then performs a slow rack focus, shifting from the
casing to reveal the anxious face of a witness in the background, now in sharp
focus"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#lens-and-optical-effects) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### City skyline time-lapse from day to night

States that the camera is static, then lists what changes over time: sun, shadows, city lights and traffic.

```text
"A time-lapse of a bustling city skyline as day transitions to night. The camera
is static. Watch as the sun sets, casting long shadows, and the city lights
begin to twinkle on, with streaks of car headlights moving along the streets
below"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#temporal-elements) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Detective questions a sweating informant

Two speakers with lines written after colons, plus the only ambient sounds to set the tension.

```text
"A medium shot in a dimly lit interrogation room. The seasoned detective says:
Your story has holes. The nervous informant, sweating under a single bare bulb,
replies: I'm telling you everything I know. The only other sounds are the slow,
rhythmic ticking of a wall clock and the faint sound of rain against the window"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#audio) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Jump-cut outfit changes in place

Jump-cut effect: say what stays locked (background, framing, light) and what changes on every cut.

```text
"A person sitting in the same position but wearing different outfits, with sharp
jump cuts between each outfit change. The background should stay static and the
person should reappear instantly in the new outfit, creating a fast-paced,
rhythmic jump cut effect. The lighting and framing should remain consistent to
emphasize the sudden changes"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#cinematic-terms) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Stylized oak tree in a strong wind

Pair with the negative prompt 'urban background, man-made structures, dark, stormy, or threatening atmosphere': list unwanted things instead of writing 'no' or 'don't'.

```text
Generate a short, stylized animation of a large, solitary oak tree with leaves blowing vigorously in a strong wind. The tree should have a slightly exaggerated, whimsical form, with dynamic, flowing branches. The leaves should display a variety of autumn colors, swirling and dancing in the wind. The animation should feature a gentle, atmospheric soundtrack and use a warm, inviting color palette.
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#negative-prompts) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Historian Clara finds a clue in a Paris archive

Reusable character and voice block: paste it unchanged into every scene prompt and keep the same seed (scene 1 of 3).

```text
"A medium shot, with the camera slowly dollying forward in a dimly lit, grand
Parisian archive. Dust motes dance in a single beam of light from a high window.
Clara, a historian in her early 30s, with observant, dark brown
eyes that hold a quiet intensity. She has chin-length, black hair styled in a
classic bob. She is dressed in a sophisticated, dark navy-blue
wool coat, with a silk scarf patterned with subtle gold and cream designs tied
around her neck. She stands before a large, ancient wooden table, carefully
turning the fragile, yellowed page of a massive, leather-bound book. Her
expression is one of deep concentration. In a voice that is crisp
and clear, with a thoughtful, analytical tone and a standard American
accent, Clara says: It has to be here"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/best-practice#achieve-character-and-voice-consistency) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Drone-like rise revealing a wide landscape

Image-to-video: the source still (a blue pickup before sunflowers) already sets subject and style, so the prompt only moves the camera.

```text
"A sweeping drone-like aerial view starting from ground level and rising to
reveal the entire landscape in epic proportions"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/best-practice#direct-camera-movement) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

## Community cases (14)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Fujimoto_hina/status/2094644333882540334"><img src="https://pbs.twimg.com/amplify_video_thumb/2094644292270833664/img/kwce1ZBq_0-eQPIY.jpg" alt="Potato Becomes Crisps in a Food Commercial" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fujimoto_hina-540334">Potato Becomes Crisps in a Food Commercial</a></b><br><sub>Veo 3.1 · @Fujimoto_hina · 🔖 241</sub><br>A potato bursts from sunlit soil, slices itself in mid-air and ends up as golden chips in a bowl, a 10-second spot from Veo 3.1. The timecoded JSON prompt is in the post.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Diesol/status/1980922041131028515"><img src="https://pbs.twimg.com/amplify_video_thumb/1980921278333685760/img/Tch2vadqzktnj-aG.jpg" alt="A Little Robot&#x27;s Short From One Image" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=diesol-028515">A Little Robot&#x27;s Short From One Image</a></b><br><sub>Veo 3.1 · @Diesol · 🔖 1k</sub><br>Bloom, an animated short of nearly two minutes about a small robot, grows out of a single hero picture. Veo 3.1 shots were extended and new scenes added with Scenebuilder and the Insert feature.</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1uokcfm/perfect_code/"><img src="https://external-preview.redd.it/eXc3NGtsOWJwaWJoMfFqSFnfMsK0tUGBI7DPPDFVpl-_C9Bo0ZhVv_O1uLlA.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=cd1b7ada4f5b66df50dde08cc37b030fa51d895a" alt="An android drama built from character sheets" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=interestingheat866-1uokcfm">An android drama built from character sheets</a></b><br><sub>Veo · u/Interesting-Heat-866 · ♥ 93</sub><br>A three-minute sci-fi story about androids and the people around them, with characters and locations designed in ChatGPT and then generated in Veo. The post records where Veo kept drifting from the sheets.</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1q9w0vh/my_first_cartoon_made_in_veo3/"><img src="https://external-preview.redd.it/MmJvaGJpb3U0cGNnMbJvGQqH7EEQrEhcGFEc9EhSBLlmHLF2ZJGxhJBnlIug.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=6cd9908da74254bc0c80aa58a2c523afd9c9be05" alt="A comic rocker storms a wrestling-ring arena" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=johnnysbacklinks-1q9w0vh">A comic rocker storms a wrestling-ring arena</a></b><br><sub>Veo 3 · u/johnnysbacklinks · ♥ 46</sub><br>A bandana-wearing rocker, a packed arena and guitar heroics in the ring fill this two-and-a-half-minute comic-style short, the creator&#x27;s debut cartoon in Veo 3.</td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1t3e88q/the_dinosaur_i_made_using_veo3/"><img src="https://external-preview.redd.it/cDJmYWlrcXZwM3pnMfPiAa4u8h7oRfAx81ifqdQ2WHXxaxxi5-IEYUNV3E3f.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=9a9e1335d2fb7618b017911618e3f175d2b1abdc" alt="A T-rex tears into a crashed helicopter" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gasdelicious5453-1t3e88q">A T-rex tears into a crashed helicopter</a></b><br><sub>Veo 3 · u/GasDelicious5453 · ♥ 42</sub><br>In a rain-soaked jungle, a tyrannosaur stomps and bites at a burning helicopter wreck across widescreen shots made with Veo 3.</td><td width="33%" valign="top"><a href="https://x.com/HBCoop_/status/1997700238828568730"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1997700182079574016/pu/img/3WgOmHUz5ujEFJiF.jpg" alt="Meteor shower escape compared across eight video models" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hbcoop_-568730">Meteor shower escape compared across eight video models</a></b><br><sub>Veo 3.1 · @HBCoop_ · 🔖 322</sub><br>A father and daughter run down a suburban street as meteors streak overhead, rendered by Seedance Pro, Veo 3.1, Kling 2.6, Sora 2 Pro, LTX-2 Pro, Wan 2.5, Ray3 and Hailuo 2.3. Each got four tries on one labelled prompt, and silent clips had audio added with Mirelo and ElevenLabs.</td><td width="33%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/HBCoop_/status/1995206291120087487"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1995206269234274304/pu/img/xmokgYtF2Uylm73e.jpg" alt="Neon-Lit Game Streamer Reacts Beside Chat" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hbcoop_-087487">Neon-Lit Game Streamer Reacts Beside Chat</a></b><br><sub>Veo 3.1 · @HBCoop_ · 🔖 314</sub><br>A woman laughs and leans over her controller on a neon-lit stream with scrolling chat and a viewer count. The character came from Midjourney, the frame from Nano Banana Pro and the motion from Veo 3.1 in Flow, with the full prompt shared.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/xiaoying_eth/status/1982730004791251394"><img src="https://pbs.twimg.com/amplify_video_thumb/1982726234158084096/img/dJv01dmWZGIp_8Nq.jpg" alt="Painted Worlds and a Street Interview Reel" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=xiaoying_eth-251394">Painted Worlds and a Street Interview Reel</a></b><br><sub>Veo 3.1 · @xiaoying_eth · 🔖 171</sub><br>A reel of Veo 3.1 tests, moving from a swimmer in a starry painted sea and a leopard in a blue jungle to a Chinese street interview. Eight examples come with prompts in the thread.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/servasyy_ai/status/2000155538680901952"><img src="https://pbs.twimg.com/amplify_video_thumb/2000154975859773440/img/9lpOoHRKu-9gaX4_.jpg" alt="Ancient Travelers Journey All the Way to Chang&#x27;an" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=servasyy_ai-901952">Ancient Travelers Journey All the Way to Chang&#x27;an</a></b><br><sub>Veo 3 · @servasyy_ai · 🔖 58</sub><br>A captioned journey runs from terraced waterfall gardens through India to Chang&#x27;an under the stars. Nano Banana stills were animated with Veo 3 and joined; the image prompt is shared.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1r4jfgg/testing_veo_3_consistency_with_rapid_dance/"><img src="https://external-preview.redd.it/dmExcTdkN3NkZ2pnMT_BLOtE65wSaS43Wb9UiiMtlbewPyy3BgH0Ad9vMTzu.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=038357c54696dae44adf58cd3569c4fb7fc69a77" alt="White-clad dance squad in hard backlight" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=vegetablesky5543-1r4jfgg">White-clad dance squad in hard backlight</a></b><br><sub>Veo 3 · u/Vegetable-Sky5543 · ♥ 51</sub><br>Dancers in white move in formation through fast choreography against a bright haze, a test of whether Veo 3 keeps a group consistent. The one-line prompt is in the post and the music is from Suno.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/venturetwins/status/1992725268855968071"><img src="https://pbs.twimg.com/amplify_video_thumb/1992725046331371520/img/KBidKuGzUdxRcQFo.jpg" alt="Timelapse Room Makeovers Between Two Stills" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=venturetwins-968071">Timelapse Room Makeovers Between Two Stills</a></b><br><sub>Veo 3.1 · @venturetwins · 🔖 1.8k</sub><br>Bare rooms sprout a tree loft and other features as workers build in fast motion. Nano Banana Pro paints the finished look onto an empty-room picture, and Veo 3.1 fills in the work between those first and last frames.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/VEO3/comments/1tvscbc/nano_banana_pro_veo_31_is_a_ridiculously_good/"><img src="https://external-preview.redd.it/bmFtem04MGUzMzVoMYJyBBLfqx7fn2RBn9AWUxJtR9-ZxTAYob00bKwZzx36.png?width=320&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=88b569aea81380c6beac4b24bd38d31816971883" alt="Masked warrior built from one character sheet" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=wazirai-1tvscbc">Masked warrior built from one character sheet</a></b><br><sub>Veo 3.1 · u/Wazir-AI · ♥ 45</sub><br>A helmeted warrior with a skull-like face plate stands in cold haze. The video lays out each stage: a three-view character sheet, the first and last frames, then the Veo 3.1 result.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/GeminiApp/status/1978573611293446333"><img src="https://pbs.twimg.com/amplify_video_thumb/1978571541538656256/img/W22ESD8frQw9BAKY.jpg" alt="Black Bear Rides a Mountain Bike" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=geminiapp-446333">Black Bear Rides a Mountain Bike</a></b><br><sub>Veo 3.1 · @GeminiApp · 🔖 384</sub><br>A black bear pedals down a golden forest trail as the camera chases it and cuts in close. The Gemini team breaks down the prompt to show how extra detail and camera moves were added in Veo 3.1.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/songguoxiansen/status/1983460352248422535"><img src="https://pbs.twimg.com/amplify_video_thumb/1983460218739851264/img/HMwnJbji7ASiu5BO.jpg" alt="One Three-Panel Photo, Three Car Shots" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=songguoxiansen-422535">One Three-Panel Photo, Three Car Shots</a></b><br><sub>Veo 3.1 · @songguoxiansen · 🔖 48</sub><br>A stacked picture (face in a wing mirror, man leaning on a black Mustang, rear view) is split by Veo 3.1 into separate 2-3 second shots, 8 seconds in all. The short prompt is posted; trim the opening grid frame afterwards.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
