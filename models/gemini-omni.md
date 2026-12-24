# Gemini Omni

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/gemini-omni.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=gemini-omni)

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

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Tabby cat on a sunny windowsill, one take

Asks for one continuous shot up front, since Omni otherwise tends to cut, then lists sounds and rules out dialogue.

```text
Continuous, unbroken handheld shot of a fluffy tabby cat sitting on a sunny windowsill, looking out into a leafy garden. The cat's tail twitches slowly, and its ears rotate slightly toward ambient noises. Sunbeams illuminate dust motes in the air. Sound design: Gentle breeze, distant bird chirps. No dialogue.
```

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#single-scene) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Timecoded walk into a glowing doorway

Bracketed timecodes give each five-second block one action, with no special syntax needed.

```text
[0-5s] A person is walking down a quiet street
[5-10s] They stop and turn around toward a glowing doorway
[10-15s] They start running into the portal
```

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#timing-events) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Paper airplane glides through a busy library

An unbroken tracking shot with one moving target gives the camera a clear path.

```text
A single unbroken tracking shot following a paper airplane gliding through a bustling library.
```

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#control-video-duration) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Turn a motion sketch into realistic footage

Uses a drawing purely as a motion guide and says plainly that the drawing itself must not appear.

```text
turn this into realistic footage, using the drawing only as a guide for movement, do not show the drawing in the final video
```

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#image-to-video-generation) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Sunrise forest melts into a starry snow night

With both frames supplied, the prompt only names the two states and asks for a smooth cinematic transition.

```text
A smooth cinematic transition from a lush green forest at sunrise to a snowy forest under a starry night sky.
```

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#first-and-last-frame-interpolation) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Mirror ripples like liquid when touched

A video edit keyed to an event already in the footage: at the touch, the mirror and arm transform.

```text
When the person touches the mirror, make the mirror ripple beautifully like liquid, and the person's arm turns into reflective mirror material
```

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#edit-your-own-videos) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### New character walks in and waves

Extension with a reference image: say that the pictured character should enter and what they do.

```text
Extend this video: have the character shown in the reference image enter the scene and wave.
```

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#extending-with-reference-media) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Add a lap cat, keep everything else

The docs' simplified edit names only the change and locks everything else, replacing a long description.

```text
Add a cat that jumps onto his lap, he begins to pet it. Keep everything else the same.
```

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#prompts-for-editing) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### One animated word on screen at a time

Kinetic type: exact words, one per second, each in a different animation style, with no dialogue.

```text
One word on the screen at a time: "did, you, know, that, Omni, can, do, awesome, text?" Each word appears for 1s with a different animated style. No dialogue.
```

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#text-in-videos) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Readable text on sign, storefront and plate

Spells out the text for every background surface so signs do not come out as gibberish.

```text
There is a street sign that says: "This is an AI generation by Omni", there is a storefront that says: "All you need AI", there's a car with the number plate: "OMNI1.2"
```

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#text-in-videos) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Rapid-fire montage of rare things, labelled

A fill-in-the-blank template: a new item every second, upbeat music and an on-screen label.

```text
Make a rapid fire video that shows a different rare [thing] every 1s, upbeat music, include text to label the thing.
```

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#meta-prompting) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Talking robot explores Martian ruins in one take

A full production brief: timed actions and speech, strict camera rules and physics constraints such as not walking through rocks.

```text
A cinematic, single unbroken continuous take of an expressive metallic exploration robot
    with glowing cyan optical sensors navigating an ancient Martian stone ruins chamber.
    Golden hour sunlight streams through cracked stone archways, illuminating floating dust motes.
    The robot walks forward from 10 meters away, stepping carefully on flagstone pavers,
    maneuvering deliberately around a foreground moss-covered boulder.
    At 4 seconds, the robot stops, turns toward the camera, gestures with its right hand,
    and speaks aloud in a friendly synthetic voice:
    "Initial telemetry confirms ancient ruins. Atmospheric sensors indicate stable pressure."
    The robot concludes speaking at 8.2 seconds, lowers its hand to its side, and gazes forward.
    Camera remains completely continuous: zero cuts, zero angle snaps, smooth forward tracking shot.
    Physical realism: Firm ground contact, physical weight, absolutely no walking through rocks.
```

<sub>[Gemini Cookbook agentic video notebook](https://github.com/google-gemini/cookbook/blob/3ea735d06232f83e2da82f73d3ace15be60074dd/examples/Autonomous_video_production_with_omni_and_agents.ipynb?plain=1#L339-L349) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Extend the robot walk toward an altar

The continuation restates what must stay identical and which physics must hold, to fight drift.

```text
Extend this video seamlessly from the exact final frame in a single continuous camera take.
    The robot lowers its hand, maneuvers around a foreground boulder toward an ancient altar,
    and points to a glowing glyph.
    Maintain identical temple architecture, warm sunlight, robot design, and firm ground contact.
    Physical constraints: Steer around solid obstacles; never clip through rock.
    Background environment must remain rigid and static. Forward walking kinematics with traction.
```

<sub>[Gemini Cookbook agentic video notebook](https://github.com/google-gemini/cookbook/blob/3ea735d06232f83e2da82f73d3ace15be60074dd/examples/Autonomous_video_production_with_omni_and_agents.ipynb?plain=1#L611-L616) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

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

### Cavern crumbles as a dragon awakens

A follow-up turn on a generated pixel-art still states only the new event, and the look carries over.

```text
Everything shakes as the cavern crumbles and a dragon wakes up.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/3ea735d06232f83e2da82f73d3ace15be60074dd/quickstarts/Get_started_Omni.ipynb?plain=1#L711) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Locked-perspective follow of a silver sports car

States the one-take demand several ways and locks the viewpoint, producing a clip built to be extended.

```text
[0-10s] Single unbroken continuous camera shot from a locked perspective gliding forward along a scenic coastal road at sunset. A sleek silver sports car cruises smoothly in front of the camera. Completely continuous unbroken take.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/3ea735d06232f83e2da82f73d3ace15be60074dd/quickstarts/Get_started_Omni.ipynb?plain=1#L1069) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Car turns onto a twilight coastal bridge

A multi-turn extension opens with 'Continue the shot' and adds the next turn of the road and a change of light.

```text
Continue the shot: the car turns smoothly onto a scenic coastal bridge at twilight as distant lighthouses begin to glow.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/3ea735d06232f83e2da82f73d3ace15be60074dd/quickstarts/Get_started_Omni.ipynb?plain=1#L1107-L1108) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Pocket watch ticking on an open notebook

A product-style close shot: one ornate object, the surface it rests on and one tiny motion, in a single take.

```text
Continuous unbroken handheld shot of an ornate antique golden pocket watch resting on an open leather notebook, its second hand ticking smoothly forward.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/3ea735d06232f83e2da82f73d3ace15be60074dd/quickstarts/Get_started_Omni.ipynb?plain=1#L1478) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Timed mirror touches set up a restyle

Gives exact timestamps for repeated touches so a later edit can change the style on each one.

```text
A person stands in front of a mirror. At 0:05, she touches the mirror then she does it again at 0:07, 0:08 and 0:09
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/3ea735d06232f83e2da82f73d3ace15be60074dd/quickstarts/Get_started_Omni.ipynb?plain=1#L1663) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Typed words appear on the wall, then unfold

Ties on-screen typography to the character: she types, the words curve above her, then her touch straightens them.

```text
A head-on shot of a woman sitting at a desk behind a closed laptop against a pale green wall. She opens the laptop and begins typing on the keyboard. As she types the words 'This is Omni' appear in a curved formation on the wall above her head in a typewriter font. She then gets up from the chair at the desk and touches the writing so that the 'This is Omni' text unfolds into a straight line.
```

<sub>[Google Cloud GenMedia Creative Studio](https://github.com/GoogleCloudPlatform/genmedia-creative-studio/blob/7eca72ad249c02003d9f662c5ce7aea2a24db5e9/test/eap_omni_agent_platform.py#L134) · [Apache-2.0](https://github.com/GoogleCloudPlatform/genmedia-creative-studio/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Timecoded runner from stretch to aerial reveal

Three timecoded beats end on a wide aerial shot, so the timeline doubles as a shot list.

```text
[0-5s] A runner stretches at the starting line in early morning mist
[5-10s] They sprint forward along the wet coastal road
[10-15s] Wide aerial shot as the sun breaks over the cliffs
```

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L362-L364) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Cyber warrior in a painterly reference style

Borrows only the painterly look from the image and describes the new subject and action in words.

```text
A cybernetic warrior walking through a rain-soaked street in the painterly style of the reference image
```

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L118) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Cellist shot with a reference video's camera

A reference video supplies camera movement and lighting, while the text supplies the new performer.

```text
A cellist performing on stage with the expressive camera movement and lighting style of the reference video
```

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L126) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Crystal orb spins in a seamless loop

Loop trick: pass the same image as first and last frame, then describe a continuous motion.

```text
A crystal orb spinning continuously in place
```

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L110) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Day turns to night between two frames

Tells the model each uploaded image's job in plain words instead of using control tags.

```text
Use the first image as the starting frame and the second image as the final frame, smoothly transitioning from day to night.
```

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L413) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Studio fashion walk built from three references

Assigns each reference by order (woman, bag, set) and states they are not starting frames.

```text
A studio fashion sequence: the woman from the first image holds the leather bag from the second image while walking across the set shown in the third image. Use the given images as character, prop, and environment references rather than literal starting frames.
```

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L414) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Violinist borrows bowing and framing from video

Splits roles across media: the image gives identity and the video gives motion and framing.

```text
The violinist shown in the reference image performs on a dimly lit stage using the bow movement and camera framing from the reference video.
```

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L415) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Swap in a red coat from a reference

An object-swap edit that points to the reference item and freezes everything else.

```text
Replace the coat with the red coat from the reference image. Keep everything else the same.
```

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L149) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Extension cuts wide as two enter a station

In an extension, say whether the shot continues or cuts, and name the same characters to keep them.

```text
Cut to a wide shot showing the same two characters entering the station
```

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L395) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Space fish tours planets with crafted titles

Repeats one camera pattern per planet, gives each title its own material and ends by ruling out jumps.

```text
A 3D animated montage of a cute, bioluminescent cosmic space-fish with big expressive eyes and iridescent fins exploring the Solar System. On each planet, the camera slowly pushes in on the curious fish before zooming out to reveal the vast planetary landscape alongside bold 3D title text crafted from that planet's terrain: first floating over the red canyons of MARS (in chiseled, dusty red sandstone letters), then gliding through the golden rings of SATURN (in swirling amber cloud and glittering ice-crystal letters), and finally swimming through the deep blue storms of NEPTUNE (in wind-carved, frosted sapphire-ice letters), all rendered with rich volumetric lighting and cinematic 3D animation with smooth transitions and no jumps.
```

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L327) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Orbit a bench to reveal the man's face

With first and last frames supplied, the text only describes the camera path that connects them.

```text
The camera moves around the bench to reveal the man's face. One continuous shot with no cuts.
```

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L494) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Penguin performs three moves from reference clips

Motion transfer: reference videos carry the moves, and the text only names the performer, format and length.

```text
A penguin doing three movements back to back. 9:16 aspect ratio. 7 second video.
```

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L618) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Holographic charts rise around a sleek laptop

A compact product shot: the surface, the object and the motion graphics rising from it.

```text
A sleek laptop sits on a reflective white desk as clean 3D holographic bar charts and upward-trending line graphs rise into the air around it.
```

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L678) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Open brief: a lonely robot finds friendship

A deliberately open brief that leaves story, setting and shots for the model to invent.

```text
Create a video about a lonely robot who finds friendship in a most unexpected place.
```

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L722) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Gliding tour of labelled cookie ingredients

Describes one gliding move, a label that pops in and out per ingredient, and a resting end frame.

```text
Raw cookie ingredients beautifully laid out on a kitchen counter. The view glides smoothly from one ingredient to the next. As each individual ingredient fills the view, a sleek 3D text graphic pops up to label it. The sequence finishes by resting intimately on the rich textures and details of the final ingredient after the label disappears.
```

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L765) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Three edits at once on a dog video

Batches several precise swaps into short sentences: the animal, the accessory and the props.

```text
Change the dog to the cat. Remove the backpack and add a propeller hat. Change the tennis balls to balls of yarn.
```

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L967) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Extension sends the dog into a conference room

An extension adds the next comedic beat in one sentence while the character carries over.

```text
The dog runs into a conference room and starts to type on a computer.
```

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L1011) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Claymation explains Newton's first law

An explainer brief that sets the material, a no-hands rule, lip sync and the physics moment to show.

```text
A claymation explainer of Newton's First Law of Motion, everything is made out of clay, no hands, stop motion, sync character's words to mouth movements, show a cute ball character moving and then being stopped by a wall
```

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L1061) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Ginger kitten climbs an old oak tree

A tiny physical detail, claws digging into bark, makes the single handheld take feel real.

```text
A fluffy ginger kitten carefully climbing the gnarled trunk of an old oak tree, tiny claws digging into the bark as it pulls itself higher in a single continuous handheld shot.
```

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L1146) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Drone glides over a misty sunrise valley

Describes the flight path first, then a separate sound line layering wind, birds and a swell without dialogue.

```text
A sweeping cinematic drone shot flying low over a misty mountain valley at sunrise, gliding above a winding river and pine forest as golden light breaks over the distant peaks. Wisps of fog drift through the trees. Sound design: gentle wind, distant birdsong, and a soft orchestral swell. No dialogue.
```

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L1219) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Suitcase unzips into a sticker-filled travel promo

Writes product choreography as an ordered chain: roll, stand, unzip, open, title, then stickers.

```text
A single continuous shot of a hard-shell suitcase rolling. It stops, stands vertically, unzips alongside and then opens in half. The wheels and shell stay solid. White bubbly retro text reading 'Omnicase' pops out of the center. Colorful travel stickers pop up around the text: a plane, palm tree, boat, city skyline, and a train.
```

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_flash_video_gen.ipynb?plain=1#L408) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (35)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=krevixai-640919">Black-Gloved Hands Assemble a Coffee Midair</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 135 · <a href="https://x.com/KrevixAi/status/2098754302877577475">prompt ↗</a></sub><br>Against pure black, gloved hands work a coffee splash, milk and a billow of foam into a cup, pitched as a cafe website clip. A storyboard goes into Gemini Omni with the prompt in the thread.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/Strength04_X/status/2078516405251801458"><img src="https://pbs.twimg.com/amplify_video_thumb/2078516364617412608/img/3ZkDsLc3WJdQHPwF?format=webp&amp;name=small" alt="Frying pan commercial built from a storyboard sheet" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=strength04_x-801458">Frying pan commercial built from a storyboard sheet</a></b><br><sub>Gemini Omni · @Strength04_X · 🔖 772</sub><br>A vertical kitchen ad shows a non-stick pan in close-up, fries an egg and flips the pan to reveal its base. GPT Image 2 laid out an eight-frame storyboard and Gemini Omni Flash made the video.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/Strength04_X/status/2094760813794111843"><img src="https://pbs.twimg.com/amplify_video_thumb/2094760684235988992/img/7mUMfjmVJ1sdE5XG?format=webp&amp;name=small" alt="Coconut water ad with condensation and splashing shells" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=strength04_x-111843">Coconut water ad with condensation and splashing shells</a></b><br><sub>Gemini Omni 1.1 · @Strength04_X · 🔖 667</sub><br>A chilled bottle, its cap, flying coconut pieces and droplets fill a vertical beverage spot planned as an eight-scene storyboard. The creator used Nano Banana 2 and Gemini Omni Flash 1.1.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=krevixai-822040">Black-gloved hand swipes through designer sofas</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 345 · <a href="https://x.com/KrevixAi/status/2099935075093622827">prompt ↗</a></sub><br>From an uploaded storyboard, Gemini Omni makes a first-person furniture ad: a gloved hand flicks sofa after sofa across a dark studio before the final pick lands in a styled living room. The prompt is in a reply.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/KrevixAi/status/2101930638022410525"><img src="https://pbs.twimg.com/amplify_video_thumb/2101930263722795009/img/2uKVaBLcYKHITR-W?format=webp&amp;name=small" alt="Scale model build turns into a showroom car ad" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=krevixai-410525">Scale model build turns into a showroom car ad</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 265 · <a href="https://x.com/KrevixAi/status/2101930645320618466">prompt ↗</a></sub><br>Gloved hands assemble a scale model car, fitting its engine, brakes and headlights and spraying the white body red, until it sits on a studio turntable looking full-size, a reel template for garages. A storyboard goes into Gemini Omni with the prompt shared in the thread.</td><td width="50%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Gorden_Sun/status/2118541880136991028"><img src="https://pbs.twimg.com/amplify_video_thumb/2118541472677150720/img/1FX7OzZ3ZzaaAHqZ?format=webp&amp;name=small" alt="Making dumplings while snow falls outside" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gorden_sun-991028">Making dumplings while snow falls outside</a></b><br><sub>Gemini Omni 1.2 · @Gorden_Sun · 🔖 106</sub><br>Soft anime shots follow a woman making dumplings by a snowy window, from kneading and folding to boiling and plating. Made with Gemini Omni 1.2; the creator rates it near 90% of Seedance 2.0, much faster and cheaper but strictly moderated.</td><td width="50%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/FlowbyGoogle/status/2085812758726262812"><img src="https://pbs.twimg.com/amplify_video_thumb/2085812238871605248/img/nCj0eSyVF1LxUWV4?format=webp&amp;name=small" alt="Green-Screen Stunt Reskinned With New Character" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=flowbygoogle-262812">Green-Screen Stunt Reskinned With New Character</a></b><br><sub>Gemini Omni · @FlowbyGoogle · 🔖 331</sub><br>A two-step action recipe from the Flow team: generate the stunt as a green-screen performance, then have Gemini Omni hold its motion and camera while swapping in a new character and hallway. An opening line for the edit prompt is given.</td><td width="50%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/ViralOps_/status/2120299717041004544"><img src="https://pbs.twimg.com/amplify_video_thumb/2120163342971285504/img/jePmrVMhMY3yR4K3?format=webp&amp;name=small" alt="Casual bedroom selfie confession with natural handheld shake" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=viralops_-004544">Casual bedroom selfie confession with natural handheld shake</a></b><br><sub>Gemini Omni 1.2 · @ViralOps_ · 🔖 216 · <a href="https://x.com/ViralOps_/status/2120299717041004544">prompt ↗</a></sub><br>Gemini Omni Flash 1.2 in Google Flow turns one reference photo into a 15-second vertical selfie of a young woman admitting she types messages and then never sends them. The post carries the full prompt with timed dialogue.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/johnAGI168/status/2094291245879160940"><img src="https://pbs.twimg.com/amplify_video_thumb/2094290992283140096/img/MaogORzgUA2lkwi6?format=webp&amp;name=small" alt="Selfie Hyperlapse Across Chinese Landmarks With Changing Outfits" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=johnagi168-160940">Selfie Hyperlapse Across Chinese Landmarks With Changing Outfits</a></b><br><sub>Gemini Omni 1.1 · @johnAGI168 · 🔖 142 · <a href="https://x.com/johnAGI168/status/2094291245879160940">prompt ↗</a></sub><br>The shared prompt asks an uploaded character to take a 10-second selfie hyperlapse past 20 Chinese landmarks, jump-cutting on the beat with local outfits. The creator says Gemini Omni 1.1 Flash still struggles to keep the face consistent.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/fxmqs/status/2118686591594180730"><img src="https://pbs.twimg.com/amplify_video_thumb/2118686547251986432/img/-WvUb9ALVtoKKO9F?format=webp&amp;name=small" alt="Year-2000 West Lake Home Video, Two Models" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fxmqs-180730">Year-2000 West Lake Home Video, Two Models</a></b><br><sub>Seedance 2.5 · @fxmqs · 🔖 17 · <a href="https://x.com/fxmqs/status/2118686591594180730">prompt ↗</a></sub><br>Seedance 2.5 (top) and Gemini Omni 1.2 Flash (bottom) run one timed prompt imitating a friend&#x27;s year-2000 camcorder footage of a woman strolling by West Lake. The prompt pins down her dress, shoes and hair clip across four beats.</td><td width="50%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Tao100086/status/2130630939667787945"><img src="https://pbs.twimg.com/amplify_video_thumb/2130629589085130752/img/o2pTIRO2e7LCHrCy?format=webp&amp;name=small" alt="Noodles Take Shape as You Scroll" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tao100086-787945">Noodles Take Shape as You Scroll</a></b><br><sub>Gemini Omni 1.2 · @Tao100086 · 🔖 702</sub><br>Dough whips into wide noodles and a bowl of Shanxi oil-splashed noodles comes together as the page scrolls, reworking a viral croissant site. Six same-angle Nano Banana 3 stills become five Gemini Omni 1.2 Flash morphs, replayed frame by frame on a canvas.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ozansihay-310798">Turkish kinetic type, one word per color screen</a></b><br><sub>Gemini Omni · @ozansihay · 🔖 1.6k · <a href="https://x.com/ozansihay/status/2061015300737310798">prompt ↗</a></sub><br>Each Turkish word lands on its own bold background with a different entrance and sound effect, adding up to a sentence about the model itself. The full prompt given to Gemini Omni Flash is in the post.</td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/vladdubchak_x/status/2079607787475128622"><img src="https://pbs.twimg.com/amplify_video_thumb/2079599766594342912/img/X3cavUW2Ppw9Ae6v?format=webp&amp;name=small" alt="Paper-cut collage panels animated like Vox explainers" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vladdubchak_x-128622">Paper-cut collage panels animated like Vox explainers</a></b><br><sub>Gemini Omni · @vladdubchak_x · 🔖 213</sub><br>Cut-paper tiles move side by side: a diver on a board, a miner opening a crystal seam and a lantern bearer under a swirl of moths. The team made it with Gemini Omni through a skill they open-sourced.</td><td width="50%" valign="top"><a href="https://x.com/enepty/status/2079459279552286905"><img src="https://pbs.twimg.com/amplify_video_thumb/2079459251907678208/img/IQVbiHOIrtLsSXwC?format=webp&amp;name=small" alt="Paper-cutout time-lapse of a nasi goreng stall" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=enepty-286905">Paper-cutout time-lapse of a nasi goreng stall</a></b><br><sub>Gemini Omni · @enepty · 🔖 824 · <a href="https://x.com/enepty/status/2079459279552286905">prompt ↗</a></sub><br>On aged parchment with map lines, a sticker-style cook makes nasi goreng, a stall pops up and crowds follow dotted routes until the tables fill. The creator generated it in Gemini and shared the text prompt.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=krevixai-960664">Macro Walkthrough of a Tooth Getting Filled</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 80 · <a href="https://x.com/KrevixAi/status/2098824819420848303">prompt ↗</a></sub><br>Against black, a drill clears out decay, a needle tip lays in filling material and a polisher finishes the molar. The creator feeds Gemini Omni a storyboard image and posts the timestamped prompt in a reply.</td><td width="50%" valign="top"><a href="https://x.com/LeeLinAI123/status/2082814797083545947"><img src="https://pbs.twimg.com/amplify_video_thumb/2082813562137804801/img/h9jfOQ1-NW_lgAjU?format=webp&amp;name=small" alt="Eiffel Tower assembles itself from labeled parts" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leelinai123-545947">Eiffel Tower assembles itself from labeled parts</a></b><br><sub>Gemini Omni · @LeeLinAI123 · 🔖 23 · <a href="https://x.com/LeeLinAI123/status/2082814797083545947">prompt ↗</a></sub><br>Lattice legs, platforms and the summit slide into place against a vintage engineering sheet. Gemini Omni animated it from a single reference used as the opening frame, guided by a very long prompt listing each part and the order.</td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tanglele0318-092250">Misty nature shots captioned with Chinese solar terms</a></b><br><sub>Gemini Omni 1.2 · @tanglele0318 · 🔖 324</sub><br>Wet tea leaves, windblown branches and a dusk lake crossed by birds appear with calligraphy naming seasonal terms. An Opus 5.5 bot directed Google Flow, using Nano Banana 2.1 stills, Omni 1.2 Flash video and Lyria music.</td><td width="50%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ozansihay/status/2085420070952649179"><img src="https://pbs.twimg.com/amplify_video_thumb/2085419634270851072/img/AG3fNuGcYtKaTg8F?format=webp&amp;name=small" alt="Caveman concert among dinosaurs, seven models compared" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ozansihay-649179">Caveman concert among dinosaurs, seven models compared</a></b><br><sub>Seedance 2.5 · @ozansihay · 🔖 178 · <a href="https://x.com/ozansihay/status/2085420070952649179">prompt ↗</a></sub><br>One Turkish prompt for a documentary-feel concert of cave people, with dinosaurs roaming nearby, is rendered in turn by FLUX 3, Seedance 2.0 and 2.5, MiniMax H3, Kling 3.0, Gemini Omni Flash and Grok Imagine 1.5. The full prompt is in the post.</td><td width="50%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kodama_aiojisan/status/2124344622327689338"><img src="https://pbs.twimg.com/amplify_video_thumb/2124331335510810624/img/Bd-g0bS7cvDJ3yiC?format=webp&amp;name=small" alt="Blender Render Becomes a Dusk Tokyo Flight" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kodama_aiojisan-689338">Blender Render Becomes a Dusk Tokyo Flight</a></b><br><sub>Gemini Omni 1.2 · @kodama_aiojisan · 🔖 2.3k</sub><br>A flight past lit towers toward Tokyo Tower at dusk, drawn first in Blender on Colab and then regenerated with Gemini Omni 1.2 Flash, all from inside Antigravity. An on-screen credit points to Japan&#x27;s PLATEAU city model.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/leaf_sanren/status/2126944249136730359"><img src="https://pbs.twimg.com/amplify_video_thumb/2126733066127499264/img/LyjNITzjS6Fc_fnj?format=webp&amp;name=small" alt="Hong Kong FPV Flights From Two Agents" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leaf_sanren-730359">Hong Kong FPV Flights From Two Agents</a></b><br><sub>Gemini Omni · @leaf_sanren · 🔖 1.4k</sub><br>Two night flights over Victoria Harbour share map data and a Colab GPU: Antigravity, able to watch a reference clip in motion, plans a low skim and steep climb, while Claude Code, working from still frames, stays flat. Gemini Omni makes the Blender previs photoreal, and camera settings and prompt are posted.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/jerrod_lew/status/2119026684443967902"><img src="https://pbs.twimg.com/amplify_video_thumb/2119026660788015104/img/uqKidWJ2pGSIEpPT?format=webp&amp;name=small" alt="Skyscraper assembles floor by floor with crash zooms" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jerrod_lew-967902">Skyscraper assembles floor by floor with crash zooms</a></b><br><sub>Gemini Omni 1.2 · @jerrod_lew · 🔖 232 · <a href="https://x.com/jerrod_lew/status/2119026702282338443">prompt ↗</a></sub><br>Starting from one uploaded city image, a tower builds up in layers while the camera punches in on particular parts. Made with Gemini Omni 1.2 Flash; image and prompt are in the comments.</td><td width="50%" valign="top"><a href="https://x.com/XiaoKooeye/status/2085747183446630895"><img src="https://pbs.twimg.com/amplify_video_thumb/2085747104887296000/img/3w6DUV3WNpI-NsO0?format=webp&amp;name=small" alt="A cloud woman swings above the mountain peaks" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=xiaokooeye-630895">A cloud woman swings above the mountain peaks</a></b><br><sub>Gemini Omni · @XiaoKooeye · 🔖 13 · <a href="https://x.com/XiaoKooeye/status/2085747240300339568">prompt ↗</a></sub><br>A figure sculpted from cloud sits on a rope swing high over snowy peaks and cradles a floating bubble, then a white bird takes off from her hands and flies toward the sun. It was generated from text alone with Gemini Omni, with the prompt left in the comments.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/MrDasCreates/status/2118899067816484872"><img src="https://pbs.twimg.com/media/HWfXVn7aYAA8r3X?format=webp&amp;name=small" alt="Mount Fuji sunrise montage with pagoda and old street" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mrdascreates-484872">Mount Fuji sunrise montage with pagoda and old street</a></b><br><sub>Gemini Omni 1.2 · @MrDasCreates · 🔖 27</sub><br>Quick cuts of Mount Fuji at dawn: a red pagoda, an empty old-style street aimed at the peak and snow blowing off the summit. Made with Gemini Omni 1.2 Flash; the replies carry a detailed prompt asking for fifteen one-second shots.</td><td width="50%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/TechieBySA/status/2094066231997354159"><img src="https://pbs.twimg.com/media/HQ-eGSTXIAAEwom?format=webp&amp;name=small" alt="Embroidery threads stitch world landmarks onto fabric" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=techiebysa-354159">Embroidery threads stitch world landmarks onto fabric</a></b><br><sub>Gemini Omni 1.1 · @TechieBySA · 🔖 247 · <a href="https://x.com/TechieBySA/status/2094066239760974233">prompt ↗</a></sub><br>Colored thread sews famous buildings, including the Eiffel Tower and the Colosseum, into raised embroidery on fabric. The model is Gemini Omni Flash 1.1, and the prompt sits in the replies.</td><td width="50%" valign="top"><a href="https://x.com/Strength04_X/status/2085930145374966138"><img src="https://pbs.twimg.com/amplify_video_thumb/2085929356984209408/img/n0G_b8-9K6cT0mK1?format=webp&amp;name=small" alt="Miniature farmhouse and pool built brick by brick" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=strength04_x-966138">Miniature farmhouse and pool built brick by brick</a></b><br><sub>Gemini Omni · @Strength04_X · 🔖 1.3k · <a href="https://x.com/Strength04_X/status/2085930397666328858">prompt ↗</a></sub><br>A tabletop build lays tiny bricks and mortar, raises a tile-roofed farmhouse and ends on a filled swimming pool. It pairs Nano Banana 2 with Gemini Omni Flash, with prompts and workflow in the thread.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Strength04_X/status/2086643354385944937"><img src="https://pbs.twimg.com/amplify_video_thumb/2086643004144828416/img/SVLu_dQVDmQ7ReY_?format=webp&amp;name=small" alt="Miniature luxury treehouse built up piece by piece" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=strength04_x-944937">Miniature luxury treehouse built up piece by piece</a></b><br><sub>Gemini Omni Flash · @Strength04_X · 🔖 461 · <a href="https://x.com/Strength04_X/status/2086643633521041855">prompt ↗</a></sub><br>A tiny wooden cabin takes shape on a branch, from bare framing and a spirit level to shingles, painted siding and lit windows, with fingers placing details. Stills came from Nano Banana 2 and motion from Gemini Omni Flash.</td><td width="50%" valign="top"><a href="https://x.com/Strength04_X/status/2088098956534493293"><img src="https://pbs.twimg.com/amplify_video_thumb/2088098330937278464/img/EdR_2LS4IA1NyWVq?format=webp&amp;name=small" alt="Giant hands build a miniature lakeside cabin" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=strength04_x-493293">Giant hands build a miniature lakeside cabin</a></b><br><sub>Gemini Omni Flash · @Strength04_X · 🔖 182 · <a href="https://x.com/Strength04_X/status/2088099110641607165">prompt ↗</a></sub><br>Human fingers assemble a timber frame on a tiny platform in the water and finish a miniature house with roof and porch. Nano Banana 2 images were animated with Gemini Omni Flash.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Stellakjbk/status/2080664490132029518"><img src="https://pbs.twimg.com/amplify_video_thumb/2080662952865054720/img/bWTBoIdTVhwqMgqH?format=webp&amp;name=small" alt="Slapstick cat and mouse chase across a kitchen" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=stellakjbk-029518">Slapstick cat and mouse chase across a kitchen</a></b><br><sub>Gemini Omni · @Stellakjbk · 🔖 31 · <a href="https://x.com/Stellakjbk/status/2080664490132029518">prompt ↗</a></sub><br>An original 3D slapstick chase: a chubby orange cat hunts a grey mouse into a flour bag, onto a robot vacuum and up to the fridge. The post includes the full Chinese prompt, which asks for one side-tracking shot where each move triggers the next.</td><td width="50%" valign="top"><a href="https://x.com/AiwithBloodline/status/2088227986881609877"><img src="https://pbs.twimg.com/amplify_video_thumb/2088227927632883712/img/-aRf1Zh0Nm3cuuJT?format=webp&amp;name=small" alt="Strawberry on paper turns into a smoothie bowl" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aiwithbloodline-609877">Strawberry on paper turns into a smoothie bowl</a></b><br><sub>Gemini Omni · @AiwithBloodline · 🔖 26 · <a href="https://x.com/AiwithBloodline/status/2088227986881609877">prompt ↗</a></sub><br>Overhead shots move from a strawberry photographed on white paper to fruit and milk in a glass bowl, then a swirled pink dessert topped with mint. Gemini Omni Flash made it from a fill-in template where pencil sketches become real food.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/Fujimoto_hina/status/2133142785008210064"><img src="https://pbs.twimg.com/amplify_video_thumb/2133142715680645121/img/WVkHZRswk-0MX6i8?format=webp&amp;name=small" alt="Giant hand revives a dried-up miniature waterfall" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fujimoto_hina-210064">Giant hand revives a dried-up miniature waterfall</a></b><br><sub>Gemini Omni · @Fujimoto_hina · 🔖 13 · <a href="https://x.com/Fujimoto_hina/status/2133142785008210064">prompt ↗</a></sub><br>In a tabletop mountain village, a giant hand seals the cracked cliff with glowing glue, the falls surge back to life and a golden koi leaps out as tiny villagers celebrate. Made with Google Gemini from a JSON prompt included in the post.</td><td width="50%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/alexanderchen/status/2060322611586834518"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2060322564765835266/pu/img/k6qR2yVDOir5fUle?format=webp&amp;name=small" alt="Finch Hops Out of a Screen Onto a Hand" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alexanderchen-834518">Finch Hops Out of a Screen Onto a Hand</a></b><br><sub>Gemini Omni · @alexanderchen · 🔖 701 · <a href="https://x.com/alexanderchen/status/2060322614506107225">prompt ↗</a></sub><br>The creator fed Gemini Omni a video of a hand held below a screen showing their zebra finch photo, asking for the bird to come alive and hop onto the palm. The prompt is in the thread.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/maxescu/status/2060431716934877264"><img src="https://pbs.twimg.com/amplify_video_thumb/2060430999583145984/img/51jEkujoJKWCrM9a?format=webp&amp;name=small" alt="One Waiting-Room Clip Rewritten as Polaroids and More" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=maxescu-877264">One Waiting-Room Clip Rewritten as Polaroids and More</a></b><br><sub>Gemini Omni · @maxescu · 🔖 227</sub><br>Two people sit on waiting-room chairs in the top clip, while the Omni edits below move them to a window or a bench and even lay the scene out as Polaroids on a table. The source footage came from Seedance 2.0.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/KrevixAi/status/2094338682324938835"><img src="https://pbs.twimg.com/amplify_video_thumb/2094338550841958400/img/MW0YK48BnI2b8SHX?format=webp&amp;name=small" alt="Origami Folds Turn Concrete Shell Into Home" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=krevixai-938835">Origami Folds Turn Concrete Shell Into Home</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 187 · <a href="https://x.com/KrevixAi/status/2094338687169347822">prompt ↗</a></sub><br>A gloved hand sets off paper-like folds that turn a bare concrete room into a lit, furnished living room. Before and after photos go into Gemini Omni, with the prompt given in the thread.</td><td width="50%" valign="top"><a href="https://x.com/alexanderchen/status/2057176690519089166"><img src="https://pbs.twimg.com/amplify_video_thumb/2057176000459612161/img/wTZ0HcgL_8PHxwbY?format=webp&amp;name=small" alt="Touching a glass pitcher sets off material swaps" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alexanderchen-089166">Touching a glass pitcher sets off material swaps</a></b><br><sub>Gemini Omni · @alexanderchen · 🔖 165 · <a href="https://x.com/alexanderchen/status/2057176691903279524">prompt ↗</a></sub><br>As a hand takes hold of a glass pitcher, Gemini Omni changes what it is made of while its shape and movement stay put. The prompt in the thread asks for a new material each second, ending as a glitchy line-art hologram.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leaf_sanren-115170">Repin&#x27;s seaside painting set in motion cheaply</a></b><br><sub>Gemini Omni · @leaf_sanren · 🔖 1.3k</sub><br>The laughing couple and surf from Repin&#x27;s painting What Freedom start moving with ambient sound. An agent prepared four first frames, generated 360p Omni clips through Google Flow, joined them with FFmpeg and upscaled to 1080p on Colab, spending 32 Flow credits.</td><td width="50%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
