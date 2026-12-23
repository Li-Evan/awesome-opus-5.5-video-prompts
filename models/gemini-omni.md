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
- Old control tags such as &lt;FIRST_FRAME> or &lt;IMAGE_REF_0>; they are deprecated.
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

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added. · [▶ Sample clip](https://storage.googleapis.com/generativeai-downloads/videos/omni_claymation_protein.mp4)</sub>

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

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added. · [▶ Sample clip](https://storage.googleapis.com/generativeai-downloads/videos/omni_alphabet_stop_motion.mp4)</sub>

### Woman opens a yellow umbrella in snow

Bracketed timecodes split one continuous handheld shot into two beats.

```text
[0-3s] A continuous handheld shot of a woman in a red coat standing still on a snowy city sidewalk looking forward. [3-6s] She slowly opens a bright yellow umbrella as soft snowflakes fall around her.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added. · [▶ Sample clip](https://storage.googleapis.com/generativeai-downloads/videos/omni_woman_walking_timing.mp4)</sub>

### Vertical neon rain on a cyberpunk corner

Place, light, reflections and traffic, then the shot type; the 9:16 aspect ratio is also set in the API call.

```text
    A futuristic cyberpunk street corner at night with glowing neon rain, reflections on
    wet pavement, and flying vehicles passing overhead. Cinematic vertical establishing shot.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added. · [▶ Sample clip](https://storage.googleapis.com/generativeai-downloads/videos/omni_cyberpunk_street_portrait.mp4)</sub>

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

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added. · [▶ Sample clip](https://storage.googleapis.com/generativeai-downloads/videos/omni_mirror_reflection_turn2.mp4)</sub>

### Pixel robot raises its lantern

Image-to-video on a generated pixel-art still: ask only for the gesture and the drifting particles.

```text
Animate the robot raising its lantern high as shimmering crystal dust swirls gently around the cavern.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added. · [▶ Sample clip](https://storage.googleapis.com/generativeai-downloads/videos/omni_robot_raising_lantern.mp4)</sub>

### Quiet campfire with no speech or text

States unwanted speech and on-screen text as plain 'No ...' sentences inside the prompt.

```text
A peaceful campfire glowing softly in a misty forest at dusk. No dialogue or voiceover. No text overlay on screen.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added. · [▶ Sample clip](https://storage.googleapis.com/generativeai-downloads/videos/omni_campfire_misty_forest.mp4)</sub>

## Community cases (27)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=krevixai-640919">Black-Gloved Hands Assemble a Coffee Midair</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 135</sub><br>Against pure black, gloved hands work a coffee splash, milk and a billow of foam into a cup, pitched as a cafe website clip. A storyboard goes into Gemini Omni with the prompt in the thread.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=krevixai-822040">Black-gloved hand swipes through designer sofas</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 345</sub><br>From an uploaded storyboard, Gemini Omni makes a first-person furniture ad: a gloved hand flicks sofa after sofa across a dark studio before the final pick lands in a styled living room. The prompt is in a reply.</td><td width="33%" valign="top"><a href="https://x.com/KrevixAi/status/2101930638022410525"><img src="https://pbs.twimg.com/amplify_video_thumb/2101930263722795009/img/2uKVaBLcYKHITR-W?format=webp&amp;name=small" alt="Scale model build turns into a showroom car ad" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=krevixai-410525">Scale model build turns into a showroom car ad</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 265</sub><br>Gloved hands assemble a scale model car, fitting its engine, brakes and headlights and spraying the white body red, until it sits on a studio turntable looking full-size, a reel template for garages. A storyboard goes into Gemini Omni with the prompt shared in the thread.</td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Gorden_Sun/status/2118541880136991028"><img src="https://pbs.twimg.com/amplify_video_thumb/2118541472677150720/img/1FX7OzZ3ZzaaAHqZ?format=webp&amp;name=small" alt="Making dumplings while snow falls outside" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gorden_sun-991028">Making dumplings while snow falls outside</a></b><br><sub>Gemini Omni 1.2 · @Gorden_Sun · 🔖 106</sub><br>Soft anime shots follow a woman making dumplings by a snowy window, from kneading and folding to boiling and plating. Made with Gemini Omni 1.2; the creator rates it near 90% of Seedance 2.0, much faster and cheaper but strictly moderated.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/FlowbyGoogle/status/2085812758726262812"><img src="https://pbs.twimg.com/amplify_video_thumb/2085812238871605248/img/nCj0eSyVF1LxUWV4?format=webp&amp;name=small" alt="Green-Screen Stunt Reskinned With New Character" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=flowbygoogle-262812">Green-Screen Stunt Reskinned With New Character</a></b><br><sub>Gemini Omni · @FlowbyGoogle · 🔖 331</sub><br>A two-step action recipe from the Flow team: generate the stunt as a green-screen performance, then have Gemini Omni hold its motion and camera while swapping in a new character and hallway. An opening line for the edit prompt is given.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/ViralOps_/status/2120299717041004544"><img src="https://pbs.twimg.com/amplify_video_thumb/2120163342971285504/img/jePmrVMhMY3yR4K3?format=webp&amp;name=small" alt="Casual bedroom selfie confession with natural handheld shake" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=viralops_-004544">Casual bedroom selfie confession with natural handheld shake</a></b><br><sub>Gemini Omni 1.2 · @ViralOps_ · 🔖 216</sub><br>Gemini Omni Flash 1.2 in Google Flow turns one reference photo into a 15-second vertical selfie of a young woman admitting she types messages and then never sends them. The post carries the full prompt with timed dialogue.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/johnAGI168/status/2094291245879160940"><img src="https://pbs.twimg.com/amplify_video_thumb/2094290992283140096/img/MaogORzgUA2lkwi6?format=webp&amp;name=small" alt="Selfie Hyperlapse Across Chinese Landmarks With Changing Outfits" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=johnagi168-160940">Selfie Hyperlapse Across Chinese Landmarks With Changing Outfits</a></b><br><sub>Gemini Omni 1.1 · @johnAGI168 · 🔖 142</sub><br>The shared prompt asks an uploaded character to take a 10-second selfie hyperlapse past 20 Chinese landmarks, jump-cutting on the beat with local outfits. The creator says Gemini Omni 1.1 Flash still struggles to keep the face consistent.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/fxmqs/status/2118686591594180730"><img src="https://pbs.twimg.com/amplify_video_thumb/2118686547251986432/img/-WvUb9ALVtoKKO9F?format=webp&amp;name=small" alt="Year-2000 West Lake Home Video, Two Models" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fxmqs-180730">Year-2000 West Lake Home Video, Two Models</a></b><br><sub>Seedance 2.5 · @fxmqs · 🔖 17</sub><br>Seedance 2.5 (top) and Gemini Omni 1.2 Flash (bottom) run one timed prompt imitating a friend&#x27;s year-2000 camcorder footage of a woman strolling by West Lake. The prompt pins down her dress, shoes and hair clip across four beats.</td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Tao100086/status/2130630939667787945"><img src="https://pbs.twimg.com/amplify_video_thumb/2130629589085130752/img/o2pTIRO2e7LCHrCy?format=webp&amp;name=small" alt="Noodles Take Shape as You Scroll" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tao100086-787945">Noodles Take Shape as You Scroll</a></b><br><sub>Gemini Omni 1.2 · @Tao100086 · 🔖 702</sub><br>Dough whips into wide noodles and a bowl of Shanxi oil-splashed noodles comes together as the page scrolls, reworking a viral croissant site. Six same-angle Nano Banana 3 stills become five Gemini Omni 1.2 Flash morphs, replayed frame by frame on a canvas.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ozansihay-310798">Turkish kinetic type, one word per color screen</a></b><br><sub>Gemini Omni · @ozansihay · 🔖 1.6k</sub><br>Each Turkish word lands on its own bold background with a different entrance and sound effect, adding up to a sentence about the model itself. The full prompt given to Gemini Omni Flash is in the post.</td><td width="33%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/enepty/status/2079459279552286905"><img src="https://pbs.twimg.com/amplify_video_thumb/2079459251907678208/img/IQVbiHOIrtLsSXwC?format=webp&amp;name=small" alt="Paper-cutout time-lapse of a nasi goreng stall" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=enepty-286905">Paper-cutout time-lapse of a nasi goreng stall</a></b><br><sub>Gemini Omni · @enepty · 🔖 824</sub><br>On aged parchment with map lines, a sticker-style cook makes nasi goreng, a stall pops up and crowds follow dotted routes until the tables fill. The creator generated it in Gemini and shared the text prompt.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=krevixai-960664">Macro Walkthrough of a Tooth Getting Filled</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 80</sub><br>Against black, a drill clears out decay, a needle tip lays in filling material and a polisher finishes the molar. The creator feeds Gemini Omni a storyboard image and posts the timestamped prompt in a reply.</td><td width="33%" valign="top"><a href="https://x.com/LeeLinAI123/status/2082814797083545947"><img src="https://pbs.twimg.com/amplify_video_thumb/2082813562137804801/img/h9jfOQ1-NW_lgAjU?format=webp&amp;name=small" alt="Eiffel Tower assembles itself from labeled parts" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leelinai123-545947">Eiffel Tower assembles itself from labeled parts</a></b><br><sub>Gemini Omni · @LeeLinAI123 · 🔖 23</sub><br>Lattice legs, platforms and the summit slide into place against a vintage engineering sheet. Gemini Omni animated it from a single reference used as the opening frame, guided by a very long prompt listing each part and the order.</td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ozansihay/status/2085420070952649179"><img src="https://pbs.twimg.com/amplify_video_thumb/2085419634270851072/img/AG3fNuGcYtKaTg8F?format=webp&amp;name=small" alt="Caveman concert among dinosaurs, seven models compared" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ozansihay-649179">Caveman concert among dinosaurs, seven models compared</a></b><br><sub>Seedance 2.5 · @ozansihay · 🔖 178</sub><br>One Turkish prompt for a documentary-feel concert of cave people, with dinosaurs roaming nearby, is rendered in turn by FLUX 3, Seedance 2.0 and 2.5, MiniMax H3, Kling 3.0, Gemini Omni Flash and Grok Imagine 1.5. The full prompt is in the post.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/kodama_aiojisan/status/2124344622327689338"><img src="https://pbs.twimg.com/amplify_video_thumb/2124331335510810624/img/Bd-g0bS7cvDJ3yiC?format=webp&amp;name=small" alt="Blender Render Becomes a Dusk Tokyo Flight" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kodama_aiojisan-689338">Blender Render Becomes a Dusk Tokyo Flight</a></b><br><sub>Gemini Omni 1.2 · @kodama_aiojisan · 🔖 2.3k</sub><br>A flight past lit towers toward Tokyo Tower at dusk, drawn first in Blender on Colab and then regenerated with Gemini Omni 1.2 Flash, all from inside Antigravity. An on-screen credit points to Japan&#x27;s PLATEAU city model.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/leaf_sanren/status/2126944249136730359"><img src="https://pbs.twimg.com/amplify_video_thumb/2126733066127499264/img/LyjNITzjS6Fc_fnj?format=webp&amp;name=small" alt="Hong Kong FPV Flights From Two Agents" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leaf_sanren-730359">Hong Kong FPV Flights From Two Agents</a></b><br><sub>Gemini Omni · @leaf_sanren · 🔖 1.4k</sub><br>Two night flights over Victoria Harbour share map data and a Colab GPU: Antigravity, able to watch a reference clip in motion, plans a low skim and steep climb, while Claude Code, working from still frames, stays flat. Gemini Omni makes the Blender previs photoreal, and camera settings and prompt are posted.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/jerrod_lew/status/2119026684443967902"><img src="https://pbs.twimg.com/amplify_video_thumb/2119026660788015104/img/uqKidWJ2pGSIEpPT?format=webp&amp;name=small" alt="Skyscraper assembles floor by floor with crash zooms" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jerrod_lew-967902">Skyscraper assembles floor by floor with crash zooms</a></b><br><sub>Gemini Omni 1.2 · @jerrod_lew · 🔖 232</sub><br>Starting from one uploaded city image, a tower builds up in layers while the camera punches in on particular parts. Made with Gemini Omni 1.2 Flash; image and prompt are in the comments.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/MrDasCreates/status/2118899067816484872"><img src="https://pbs.twimg.com/media/HWfXVn7aYAA8r3X?format=webp&amp;name=small" alt="Mount Fuji sunrise montage with pagoda and old street" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mrdascreates-484872">Mount Fuji sunrise montage with pagoda and old street</a></b><br><sub>Gemini Omni 1.2 · @MrDasCreates · 🔖 27</sub><br>Quick cuts of Mount Fuji at dawn: a red pagoda, an empty old-style street aimed at the peak and snow blowing off the summit. Made with Gemini Omni 1.2 Flash; the replies carry a detailed prompt asking for fifteen one-second shots.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/TechieBySA/status/2094066231997354159"><img src="https://pbs.twimg.com/media/HQ-eGSTXIAAEwom?format=webp&amp;name=small" alt="Embroidery threads stitch world landmarks onto fabric" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=techiebysa-354159">Embroidery threads stitch world landmarks onto fabric</a></b><br><sub>Gemini Omni 1.1 · @TechieBySA · 🔖 247</sub><br>Colored thread sews famous buildings, including the Eiffel Tower and the Colosseum, into raised embroidery on fabric. The model is Gemini Omni Flash 1.1, and the prompt sits in the replies.</td><td width="33%" valign="top"><a href="https://x.com/Strength04_X/status/2085930145374966138"><img src="https://pbs.twimg.com/amplify_video_thumb/2085929356984209408/img/n0G_b8-9K6cT0mK1?format=webp&amp;name=small" alt="Miniature farmhouse and pool built brick by brick" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=strength04_x-966138">Miniature farmhouse and pool built brick by brick</a></b><br><sub>Gemini Omni · @Strength04_X · 🔖 1.3k</sub><br>A tabletop build lays tiny bricks and mortar, raises a tile-roofed farmhouse and ends on a filled swimming pool. It pairs Nano Banana 2 with Gemini Omni Flash, with prompts and workflow in the thread.</td><td width="33%" valign="top"><a href="https://x.com/Stellakjbk/status/2080664490132029518"><img src="https://pbs.twimg.com/amplify_video_thumb/2080662952865054720/img/bWTBoIdTVhwqMgqH?format=webp&amp;name=small" alt="Slapstick cat and mouse chase across a kitchen" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=stellakjbk-029518">Slapstick cat and mouse chase across a kitchen</a></b><br><sub>Gemini Omni · @Stellakjbk · 🔖 31</sub><br>An original 3D slapstick chase: a chubby orange cat hunts a grey mouse into a flour bag, onto a robot vacuum and up to the fridge. The post includes the full Chinese prompt, which asks for one side-tracking shot where each move triggers the next.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/AiwithBloodline/status/2088227986881609877"><img src="https://pbs.twimg.com/amplify_video_thumb/2088227927632883712/img/-aRf1Zh0Nm3cuuJT?format=webp&amp;name=small" alt="Strawberry on paper turns into a smoothie bowl" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aiwithbloodline-609877">Strawberry on paper turns into a smoothie bowl</a></b><br><sub>Gemini Omni · @AiwithBloodline · 🔖 26</sub><br>Overhead shots move from a strawberry photographed on white paper to fruit and milk in a glass bowl, then a swirled pink dessert topped with mint. Gemini Omni Flash made it from a fill-in template where pencil sketches become real food.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/Fujimoto_hina/status/2133142785008210064"><img src="https://pbs.twimg.com/amplify_video_thumb/2133142715680645121/img/WVkHZRswk-0MX6i8?format=webp&amp;name=small" alt="Giant hand revives a dried-up miniature waterfall" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fujimoto_hina-210064">Giant hand revives a dried-up miniature waterfall</a></b><br><sub>Gemini Omni · @Fujimoto_hina · 🔖 13</sub><br>In a tabletop mountain village, a giant hand seals the cracked cliff with glowing glue, the falls surge back to life and a golden koi leaps out as tiny villagers celebrate. Made with Google Gemini from a JSON prompt included in the post.</td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/alexanderchen/status/2060322611586834518"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2060322564765835266/pu/img/k6qR2yVDOir5fUle?format=webp&amp;name=small" alt="Finch Hops Out of a Screen Onto a Hand" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=alexanderchen-834518">Finch Hops Out of a Screen Onto a Hand</a></b><br><sub>Gemini Omni · @alexanderchen · 🔖 701</sub><br>The creator fed Gemini Omni a video of a hand held below a screen showing their zebra finch photo, asking for the bird to come alive and hop onto the palm. The prompt is in the thread.</td><td width="33%" valign="top"><a href="https://x.com/KrevixAi/status/2094338682324938835"><img src="https://pbs.twimg.com/amplify_video_thumb/2094338550841958400/img/MW0YK48BnI2b8SHX?format=webp&amp;name=small" alt="Origami Folds Turn Concrete Shell Into Home" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=krevixai-938835">Origami Folds Turn Concrete Shell Into Home</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 187</sub><br>A gloved hand sets off paper-like folds that turn a bare concrete room into a lit, furnished living room. Before and after photos go into Gemini Omni, with the prompt given in the thread.</td><td width="33%" valign="top"><a href="https://x.com/alexanderchen/status/2057176690519089166"><img src="https://pbs.twimg.com/amplify_video_thumb/2057176000459612161/img/wTZ0HcgL_8PHxwbY?format=webp&amp;name=small" alt="Touching a glass pitcher sets off material swaps" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=alexanderchen-089166">Touching a glass pitcher sets off material swaps</a></b><br><sub>Gemini Omni · @alexanderchen · 🔖 165</sub><br>As a hand takes hold of a glass pitcher, Gemini Omni changes what it is made of while its shape and movement stay put. The prompt in the thread asks for a new material each second, ending as a glitchy line-art hologram.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leaf_sanren-115170">Repin&#x27;s seaside painting set in motion cheaply</a></b><br><sub>Gemini Omni · @leaf_sanren · 🔖 1.3k</sub><br>The laughing couple and surf from Repin&#x27;s painting What Freedom start moving with ambient sound. An agent prepared four first frames, generated 360p Omni clips through Google Flow, joined them with FFmpeg and upscaled to 1080p on Colab, spending 32 Flow credits.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
