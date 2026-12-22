# Gemini Omni

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/gemini-omni.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=gemini-omni)

> Google's video model that you refine by chatting. Each run makes 3-15 s with sound, and clips can be extended to 30 s.

| | |
|---|---|
| **Latest** | 1.2 Flash |
| **Released** | 2026-11-05 |
| **Status** | Available |
| **By** | Google |
| **Where to use** | Gemini app, Flow, Google Vids; Gemini API (paid tier) |
| **Pricing** | API $0.023/s (360p) to $0.209/s (4K); about $0.07/s at 720p |
| **Clip length** | 3-15 s; extend to 30 s |
| **Resolution** | 360p, 720p; upscaled 1080p and 4K |
| **Sound** | Dialogue, music, SFX |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

Editing or extending uploaded video is unavailable in the EEA, Switzerland and UK. All output carries a SynthID watermark.

## How to prompt Gemini Omni

**Formula**

```text
[Shot size and camera move]: [subject] [action] in [place]. [Light and style].
[0-5s] [first beat]
[5-10s] [second beat]
Audio: ["dialogue"], [ambient sound], [music, or none].
Single continuous shot, no scene cuts.
```

**Do**

- It cuts between shots by default; for one take write 'single continuous shot, no scene cuts'.
- Keep edit prompts short and add 'Keep everything else the same.'
- Describe the sound you want, especially music.
- Time events in plain words or with timecodes such as [0-5s], [5-10s].
- Say what signs and on-screen text should read, in quotes.
- Say in words what each reference image or video is for.

**Avoid**

- Over-describing edits; it can change things you didn't ask for.
- Old control tags such as <FIRST_FRAME> or <IMAGE_REF_0>; they are deprecated.
- Relying on other languages for precise results; only English is fully supported.
- Expecting audio references or voice editing; neither is supported.

### Syntax examples

Written for this list to show the syntax; results will vary.

**One take, two timed beats, sound spelled out.**

```text
Low tracking shot following a red toy train around a breakfast table, morning side light, shallow depth of field. Single continuous shot, no scene cuts.
[0-5s] The train passes a cereal bowl as a spoon clinks against it.
[5-10s] It stops beside a mug and a child's hand taps it forward again.
Audio: small wheels on wood, a kettle hissing in the background, no music.
```

**Follow-up edit: one change, keep the rest.**

```text
Turn the afternoon into an overcast evening and switch on the street lamps. Keep everything else the same.
```

[Official guide ↗](https://ai.google.dev/gemini-api/docs/omni#prompt-guide) · [Gemini Omni ↗](https://deepmind.google/models/gemini-omni/)

## Copy-ready prompts from official sources

### Claymation explainer of protein folding

Subject, material, a constraint (no hands) and an accuracy demand in two lines; the notebook pairs it with high thinking.

```text
    claymation explainer of protein folding, everything is made out of clay,
    no hands, stop motion, accurate
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Alphabet shown as 26 unusual objects

A structured brief: one item per letter, matching lower thirds, frame-level pacing and a music direction.

```text
    The video shows items of the alphabet. An unusual item starting with each
    letter is shown sitting on a table (like a Capybara for C, disco globe for D
    and Lava Lamp for L). Show 3 to 5 letters at the same time, then move to the
    next group. All 26 letters must be represented by 26 items with matching lower
    thirds displaying the letter. Rapid fire, roughly 9 frames per item at 24FPS.
    Accompanied by calm smooth music.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Woman opens a yellow umbrella in snow

Bracketed timecodes split one continuous handheld shot into two beats.

```text
[0-3s] A continuous handheld shot of a woman in a red coat standing still on a snowy city sidewalk looking forward. [3-6s] She slowly opens a bright yellow umbrella as soft snowflakes fall around her.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Vertical neon rain on a cyberpunk corner

Place, light, reflections and traffic, then the shot type; the 9:16 aspect ratio is also set in the API call.

```text
    A futuristic cyberpunk street corner at night with glowing neon rain, reflections on
    wet pavement, and flying vehicles passing overhead. Cinematic vertical establishing shot.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Puppy wizard and goggled owl by a campfire

Assigns four reference images by order (two characters, two accessories) in plain language, with no special tags.

```text
    In a single unbroken scene around a twilight campfire in a forest, use the provided
    images as character and wardrobe references: the golden retriever puppy from the first
    reference image is wearing the starry blue wizard hat from the second reference image,
    and the brown owl from the third reference image is wearing the brass steampunk goggles
    from the fourth reference image. Both characters sit happily together as embers float
    into the evening sky. Do not use the reference images as literal starting frames.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Reference art framed as a painting in a study

Reference-to-video: reuse an image as a painting inside a new room and say it is not the first frame.

```text
A continuous handheld shot moving slowly through a cozy Victorian study with warm fireplace lighting. Hanging framed on the wooden wall is a painting depicting the exact scene from the reference image. Do not use the reference image as the literal starting frame.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Looping light transition inside a cavern

Passes the same image as both first and last frame so the light change can loop.

```text
Use the first image as the starting frame and the second image as the ending frame for a smooth continuous looping light transition inside the cavern.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Sports car slows for a waving traveler

Extends an earlier clip and brings in a new character from a reference image while restating the same camera position.

```text
[0-10s] The single continuous tracking shot continues unbroken from the exact same camera perspective behind the car. The silver sports car gently slows down near the shoulder of the road as the traveler from the reference image with her yellow backpack comes into view by the railing and waves cheerfully.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Recolor the car to metallic blue

Conversational edit: name the one change and ask to keep everything else the same.

```text
Change the car color to metallic blue. Keep everything else the same.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Style changes on every mirror touch

Second-turn edit keyed to an on-screen action, not timecodes; the first clip has her touching a mirror at 0:05, 0:07, 0:08 and 0:09.

```text
The style of the video changes every time the person touches the mirror
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Pixel robot raises its lantern

Image-to-video on a generated pixel-art still: ask only for the gesture and the drifting particles.

```text
Animate the robot raising its lantern high as shimmering crystal dust swirls gently around the cavern.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Quiet campfire with no speech or text

States unwanted speech and on-screen text as plain 'No ...' sentences inside the prompt.

```text
A peaceful campfire glowing softly in a misty forest at dusk. No dialogue or voiceover. No text overlay on screen.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

## Community cases (9)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=krevixai-640919">Black-Gloved Hands Assemble a Coffee Midair</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 135</sub><br>Against pure black, gloved hands work a coffee splash, milk and a billow of foam into a cup, pitched as a cafe website clip. A storyboard goes into Gemini Omni with the prompt in the thread.</td><td width="33%" valign="top"><a href="https://x.com/KrevixAi/status/2101930638022410525"><img src="https://pbs.twimg.com/amplify_video_thumb/2101930263722795009/img/2uKVaBLcYKHITR-W.jpg" alt="Auto Shop Promo From Brakes to Showroom" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=krevixai-410525">Auto Shop Promo From Brakes to Showroom</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 265</sub><br>Gloved hands fit a brake disc and tend a white car&#x27;s front before a red coupe appears on a studio turntable, a reel template for garages. A storyboard goes into Gemini Omni with the prompt shared in the thread.</td><td width="33%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Gorden_Sun/status/2118541880136991028"><img src="https://pbs.twimg.com/amplify_video_thumb/2118541472677150720/img/1FX7OzZ3ZzaaAHqZ.jpg" alt="Anime Woman at Home as Snow Falls" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gorden_sun-991028">Anime Woman at Home as Snow Falls</a></b><br><sub>Gemini Omni 1.2 · @Gorden_Sun · 🔖 106</sub><br>Soft anime shots follow a woman at a snowy window, then her bare feet on a wooden floor, made with Gemini Omni 1.2. The creator rates it near 90% of Seedance 2.0, much faster and cheaper but strictly moderated.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/FlowbyGoogle/status/2085812758726262812"><img src="https://pbs.twimg.com/amplify_video_thumb/2085812238871605248/img/nCj0eSyVF1LxUWV4.jpg" alt="Green-Screen Stunt Reskinned With New Character" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=flowbygoogle-262812">Green-Screen Stunt Reskinned With New Character</a></b><br><sub>Gemini Omni · @FlowbyGoogle · 🔖 331</sub><br>A two-step action recipe from the Flow team: generate the stunt as a green-screen performance, then have Gemini Omni hold its motion and camera while swapping in a new character and hallway. An opening line for the edit prompt is given.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Tao100086/status/2130630939667787945"><img src="https://pbs.twimg.com/amplify_video_thumb/2130629589085130752/img/o2pTIRO2e7LCHrCy.jpg" alt="Noodles Take Shape as You Scroll" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tao100086-787945">Noodles Take Shape as You Scroll</a></b><br><sub>Gemini Omni 1.2 · @Tao100086 · 🔖 702</sub><br>Dough whips into wide noodles and a bowl of Shanxi oil-splashed noodles comes together as the page scrolls, reworking a viral croissant site. Six same-angle Nano Banana 3 stills become five Gemini Omni 1.2 Flash morphs, replayed frame by frame on a canvas.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/enepty/status/2079459279552286905"><img src="https://pbs.twimg.com/amplify_video_thumb/2079459251907678208/img/IQVbiHOIrtLsSXwC.jpg" alt="Paper-cutout time-lapse of a nasi goreng stall" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=enepty-286905">Paper-cutout time-lapse of a nasi goreng stall</a></b><br><sub>Gemini Omni · @enepty · 🔖 824</sub><br>On aged parchment with map lines, a sticker-style cook makes nasi goreng, a stall pops up and crowds follow dotted routes until the tables fill. The creator generated it in Gemini and shared the text prompt.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/kodama_aiojisan/status/2124344622327689338"><img src="https://pbs.twimg.com/amplify_video_thumb/2124331335510810624/img/Bd-g0bS7cvDJ3yiC.jpg" alt="Blender Render Becomes a Dusk Tokyo Flight" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kodama_aiojisan-689338">Blender Render Becomes a Dusk Tokyo Flight</a></b><br><sub>Gemini Omni 1.2 · @kodama_aiojisan · 🔖 2.3k</sub><br>A flight past lit towers toward Tokyo Tower at dusk, drawn first in Blender on Colab and then regenerated with Gemini Omni 1.2 Flash, all from inside Antigravity. An on-screen credit points to Japan&#x27;s PLATEAU city model.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/leaf_sanren/status/2126944249136730359"><img src="https://pbs.twimg.com/amplify_video_thumb/2126733066127499264/img/LyjNITzjS6Fc_fnj.jpg" alt="Hong Kong FPV Flights From Two Agents" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leaf_sanren-730359">Hong Kong FPV Flights From Two Agents</a></b><br><sub>Gemini Omni · @leaf_sanren · 🔖 1.4k</sub><br>Two night flights over Victoria Harbour share map data and a Colab GPU: Antigravity, able to watch a reference clip in motion, plans a low skim and steep climb, while Claude Code, working from still frames, stays flat. Gemini Omni makes the Blender previs photoreal, and camera settings and prompt are posted.</td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/KrevixAi/status/2094338682324938835"><img src="https://pbs.twimg.com/amplify_video_thumb/2094338550841958400/img/MW0YK48BnI2b8SHX.jpg" alt="Origami Folds Turn Concrete Shell Into Home" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=krevixai-938835">Origami Folds Turn Concrete Shell Into Home</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 187</sub><br>A gloved hand sets off paper-like folds that turn a bare concrete room into a lit, furnished living room. Before and after photos go into Gemini Omni, with the prompt given in the thread.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
