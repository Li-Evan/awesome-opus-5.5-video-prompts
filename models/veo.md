# Veo

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/veo.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=veo)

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

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Two explorers whisper over a cryptic drawing

Spoken lines go in quotes inside the action, each tied to a speaker and a manner of speaking.

```text
A close up of two people staring at a cryptic drawing on a wall, torchlight flickering.
A man murmurs, 'This must be it. That's the secret code.' The woman looks at him and whispering excitedly, 'What did you find?'
```

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#dialogue) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Drone chases a red convertible at sunset

The first line sets the drone framing; the second adds acceleration and engine sound as a separate beat.

```text
Drone shot following a classic red convertible driven by a man along a winding coastal road at sunset, waves crashing against the rocks below.
The convertible accelerates fast and the engine roars loudly.
```

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#realism) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Stop-motion robot tends a glowing mushroom garden

One sentence is enough when it names the animation medium, a character, a task and a setting.

```text
A whimsical stop-motion animation of a tiny robot tending to a garden of glowing mushrooms on a miniature planet.
```

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#style) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Upbeat vertical montage of making pizza

Lists the cooking steps in shot order and adds music and energy level; the sample renders it in 9:16.

```text
A montage of pizza making: a chef tossing and flattening the floury dough, ladling rich red tomato sauce in a spiral, sprinkling mozzarella cheese and pepperoni, and a final shot of the bubbling golden-brown pizza, upbeat electronic music with a rhythmical beat is playing, high energy professional video.
```

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#aspect-ratio) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Drone dives into the Grand Canyon at sunset

Writes the drone move in stages (slow approach, accelerate, dive, fly inside) so the shot builds.

```text
A stunning drone view of the Grand Canyon during a flamboyant sunset that highlights the canyon's colors. The drone slowly flies towards the sun then accelerates, dives and flies inside the canyon.
```

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#resolution) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Flamingo couture walk across a turquoise lagoon

Reference images carry the dress, woman and glasses, while the prompt scripts the walk, the pull-back and the mood.

```text
The video opens with a medium, eye-level shot of a beautiful woman with dark hair and warm brown eyes. She wears a magnificent, high-fashion flamingo dress with layers of pink and fuchsia feathers, complemented by whimsical pink, heart-shaped sunglasses. She walks with serene confidence through the crystal-clear, shallow turquoise water of a sun-drenched lagoon. The camera slowly pulls back to a medium-wide shot, revealing the breathtaking scene as the dress's long train glides and floats gracefully on the water's surface behind her. The cinematic, dreamlike atmosphere is enhanced by the vibrant colors of the dress against the serene, minimalist landscape, capturing a moment of pure elegance and high-fashion fantasy.
```

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#reference-images) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Ghost on a swing fades into fog

First and last frames pin the start and end, and the prompt narrates how she disappears between them.

```text
A cinematic, haunting video. A ghostly woman with long white hair and a flowing dress swings gently on a rope swing beneath a massive, gnarled tree in a foggy, moonlit clearing. The fog thickens and swirls around her, and she slowly fades away, vanishing completely. The empty swing is left swaying rhythmically on its own in the eerie silence.
```

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#using-first-and-last-video-frames) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Butterfly extension meets a playful puppy

An extension prompt picks up where the source clip ended (a butterfly flying into the garden) and adds the next beat.

```text
Track the butterfly into the garden as it lands on an orange origami flower. A fluffy white puppy runs up and gently pats the flower.
```

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#extending-veo-videos) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Hikers find fresh claw marks on a tree

Screenplay-style audio with speaker labels, delivery notes in parentheses and a final list of ambient sounds.

```text
A wide shot of a misty Pacific Northwest forest. Two exhausted hikers, a man and a woman, push through ferns when the man stops abruptly, staring at a tree. Close-up: Fresh, deep claw marks are gouged into the tree's bark. Man: (Hand on his hunting knife) "That's no ordinary bear." Woman: (Voice tight with fear, scanning the woods) "Then what is it?" A rough bark, snapping twigs, footsteps on the damp earth. A lone bird chirps.
```

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#audio) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Paper cut-out librarians and forbidden books

A style, two named roles and one line each are enough to set up a twist.

```text
Paper Cut-Out Animation. New Librarian: "Where do you keep the forbidden books?" Old Curator: "We don't. They keep us."
```

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#audio) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Tiny surfers ride waves in a stone sink

Image-to-video from a miniature still: it states what moves (waves, faucet, surfers) and adds a slow pan.

```text
A surreal, cinematic macro video. Tiny surfers ride perpetual, rolling waves inside a stone bathroom sink. A running vintage brass faucet generates the endless surf. The camera slowly pans across the whimsical, sunlit scene as the miniature figures expertly carve the turquoise water.
```

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#use-reference-images) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Cartoon angler fish in a princess costume

With two reference images (a fish and a costume), the prompt only says how to combine and animate them.

```text
Create a silly cartoon version of the fish wearing the costume, swimming and waving the wand around.
```

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#use-reference-images) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Melting icicles annotated element by element

A teaching prompt that labels each part in parentheses: composition, subject, context, ambiance, motion and action.

```text
Close up shot (composition) of melting icicles (subject) on a frozen rock wall (context) with cool blue tones (ambiance), zoomed in (camera motion) maintaining close-up detail of water drips (action).
```

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#icicles) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Desperate man on a rotary phone, neon green

The detailed rewrite of a plain request adds wardrobe, prop, light source, dolly-in, depth of field and mood.

```text
A close-up cinematic shot follows a desperate man in a weathered green trench coat as he dials a rotary phone mounted on a gritty brick wall, bathed in the eerie glow of a green neon sign. The camera dollies in, revealing the tension in his jaw and the desperation etched on his face as he struggles to make the call. The shallow depth of field focuses on his furrowed brow and the black rotary phone, blurring the background into a sea of neon colors and indistinct shadows, creating a sense of urgency and isolation.
```

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#man-on-the-phone) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Fluffy snow creature prances through cartoon woods

Expands a one-line character idea with environment, motion, emotion and a target tone.

```text
Create a short 3D animated scene in a joyful cartoon style. A cute creature with snow leopard-like fur, large expressive eyes, and a friendly, rounded form happily prances through a whimsical winter forest. The scene should feature rounded, snow-covered trees, gentle falling snowflakes, and warm sunlight filtering through the branches. The creature's bouncy movements and wide smile should convey pure delight. Aim for an upbeat, heartwarming tone with bright, cheerful colors and playful animation.
```

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#snow-leopard) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Vertical rainforest waterfall with gentle camera moves

A 9:16 brief that says what to render realistically, what to capture, how the camera moves and the mood.

```text
Create a video highlighting the smooth motion of a majestic Hawaiian waterfall within a lush rainforest. Focus on realistic water flow, detailed foliage, and natural lighting to convey tranquility. Capture the rushing water, misty atmosphere, and dappled sunlight filtering through the dense canopy. Use smooth, cinematic camera movements to showcase the waterfall and its surroundings. Aim for a peaceful, realistic tone, transporting the viewer to the serene beauty of the Hawaiian rainforest.
```

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#aspect-ratios) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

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

### Raindrop lands on a red rose petal

An extreme close-up keeps the frame tiny on purpose: one drop, one petal and one small consequence, the tremble.

```text
"An extreme close-up of a single, glistening drop of rain as it lands on the
petal of a vibrant red rose, causing the petal to tremble slightly"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#camera-angles) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Woman in a night café with soft bokeh

Names the depth of field, then says exactly what stays sharp and what dissolves into bokeh.

```text
A cinematic close-up portrait of a woman sitting in a café at night, with a very
shallow depth of field. Her face is in sharp focus, while the city lights
outside the window behind her are transformed into soft, beautiful bokeh circles
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#lens-and-optical-effects) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Dolly zoom on a cliff edge

Names the camera effect and also describes how it should look, with the background rushing away.

```text
vertigo effect (dolly zoom) on a character standing at the edge of a cliff, the background rushing away.
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#lens-and-optical-effects) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Sepia 1920s street with period costumes

A one-line period look: era, tone, grain and costume are enough.

```text
"A vintage 1920s street scene, sepia toned, film grain, with characters in
period attire"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#artistic-style) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Single rose bud slowly unfurls on camera

Locks the camera and asks for a gradual change, adding that the evolution should stay subtle.

```text
"A close-up of a single red rose bud, its petals tightly closed. The camera
remains static as the flower slowly and gracefully unfurls over the course of
the shot, revealing its vibrant inner layers. The evolution is subtle, showing a
clear but gradual change"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#temporal-elements) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Low-angle portrait of a somber man

The docs' recommended rewrite of a rambling idea: shot type, subject, lighting and mood in two sentences.

```text
Low-angle close-up shot of a man with a somber expression. The scene is dimly lit, conveying a melancholic mood
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/best-practice#use-clear-and-specific-prompts) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Rain-streaked noir drive through a neon city

One focused moment per short clip: this is clip 2 of a detective story split into three separate prompts.

```text
a car driving through a neon-lit city at night, with rain streaking across the windshield, in a film noir style
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/best-practice#focus-short-videos-on-a-single-scene) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Historian Clara on a Paris bridge at twilight

Scene 2 of 3 repeats the character and voice block word for word and changes only the place, action and line.

```text
"A wide shot of the Pont des Arts in Paris at twilight, the sky a mix of deep
blue and soft orange. The lights of the city are beginning to twinkle on along
the Seine. Clara, a historian in her early 30s, with observant,
dark brown eyes that hold a quiet intensity. She has chin-length, black hair
styled in a classic bob. She is dressed in a sophisticated, dark
navy-blue wool coat, with a silk scarf patterned with subtle gold and cream
designs tied around her neck. She leans against the railing, looking out at the
water, a small, triumphant smile on her face. She pulls a folded, old map from
her coat pocket and looks down at it. In a voice that is crisp and
clear, with a thoughtful, analytical tone and a standard American
accent, Clara says: I knew it. The path starts from here"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/best-practice#achieve-character-and-voice-consistency) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

## Community cases (47)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Fujimoto_hina/status/2094644333882540334"><img src="https://pbs.twimg.com/amplify_video_thumb/2094644292270833664/img/kwce1ZBq_0-eQPIY?format=webp&amp;name=small" alt="Potato Becomes Crisps in a Food Commercial" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fujimoto_hina-540334">Potato Becomes Crisps in a Food Commercial</a></b><br><sub>Veo 3.1 · @Fujimoto_hina · 🔖 241 · <a href="https://x.com/Fujimoto_hina/status/2094644333882540334">prompt ↗</a></sub><br>A potato bursts from sunlit soil, slices itself in mid-air and ends up as golden chips in a bowl, a 10-second spot from Veo 3.1. The timecoded JSON prompt is in the post.</td><td width="50%" valign="top"><a href="https://x.com/Fujimoto_hina/status/2107732918932328800"><img src="https://pbs.twimg.com/amplify_video_thumb/2107732874346778624/img/pr_vawTPmc1DqeoX?format=webp&amp;name=small" alt="Tiny artisans peel a giant banana for gelato" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fujimoto_hina-328800">Tiny artisans peel a giant banana for gelato</a></b><br><sub>Veo 3.1 · @Fujimoto_hina · 🔖 42</sub><br>A macro food-commercial diorama in which centimetre-tall workers with ladders, ropes and tools process an enormous banana on dark rock. Veo 3.1 generated the ten seconds from a JSON prompt.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Salmaaboukarr/status/1946929763030839573"><img src="https://pbs.twimg.com/amplify_video_thumb/1946929304631148544/img/DXl36UhsSdVGji9W?format=webp&amp;name=small" alt="Clear suitcase fills with smoke and turns yellow" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=salmaaboukarr-839573">Clear suitcase fills with smoke and turns yellow</a></b><br><sub>Veo 3 · @Salmaaboukarr · 🔖 2.4k · <a href="https://x.com/Salmaaboukarr/status/1946929765232886097">prompt ↗</a></sub><br>Under a studio softbox, yellow smoke billows inside a clear ribbed suitcase until the shell turns solid yellow and the last puffs drift away. A Veo 3 product-ad test, with the prompt shared under the post.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chillaikalan__-824452">Pink salt scrub jar assembles piece by piece</a></b><br><sub>Veo 3.1 · @ChillaiKalan__ · 🔖 550 · <a href="https://x.com/ChillaiKalan__/status/2029019321364824452">prompt ↗</a></sub><br>With the camera locked on an empty red set, a glass jar of pink salt scrub, its lid, berries, white blossoms and leaves arrive one by one until the pack shot is complete. Made with Nano Banana Pro and Veo 3.1; the step-by-step prompt is in the post.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Fujimoto_hina/status/2104102096882802907"><img src="https://pbs.twimg.com/amplify_video_thumb/2104102062703476736/img/5g4PeZF8g0hUfUfX?format=webp&amp;name=small" alt="Dragon Fruit Churned Into Sorbet in Macro" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fujimoto_hina-802907">Dragon Fruit Churned Into Sorbet in Macro</a></b><br><sub>Veo 3.1 · @Fujimoto_hina · 🔖 72 · <a href="https://x.com/Fujimoto_hina/status/2104102096882802907">prompt ↗</a></sub><br>A ten-second food spot follows a magenta pitaya from the first cut, through a frosty churning drum, to a ridged scoop on a dark backdrop. The whole JSON prompt is posted.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1zrjdzSERR/"><img src="https://i1.hdslb.com/bfs/archive/c2462525b82c0e088bc14c5d346bd0a7d974c472.jpg@640w.webp" alt="A perfume ad told through one couple&#x27;s lifetime" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1zrjdzserr">A perfume ad told through one couple&#x27;s lifetime</a></b><br><sub>Veo 3 · @AI小玩家Tom · 🔖 885</sub><br>A perfume commercial told through one couple, cutting between their school days and old age among autumn leaves. The creator says it took a day and cost US$125 on Veo 3.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Fujimoto_hina/status/2094803500488372359"><img src="https://pbs.twimg.com/amplify_video_thumb/2094803438379184128/img/YNSmgwsvvJgccIN6?format=webp&amp;name=small" alt="Cocoa Pod Transforms Into a Finished Chocolate Bar" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fujimoto_hina-372359">Cocoa Pod Transforms Into a Finished Chocolate Bar</a></b><br><sub>Veo 3.1 · @Fujimoto_hina · 🔖 58 · <a href="https://x.com/Fujimoto_hina/status/2094803500488372359">prompt ↗</a></sub><br>A 10-second Veo 3.1 food commercial moves from a rain-beaded cocoa pod through swirling beans and molten chocolate to a hand lifting the finished bar.</td><td width="50%" valign="top"><a href="https://x.com/Strength04_X/status/2008521548555235749"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2008521230706704384/pu/img/HG5m7h_bW0L0IwW_?format=webp&amp;name=small" alt="Seed grows into apple tree, then juice carton" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=strength04_x-235749">Seed grows into apple tree, then juice carton</a></b><br><sub>Veo 3.1 · @Strength04_X · 🔖 16 · <a href="https://x.com/Strength04_X/status/2008521548555235749">prompt ↗</a></sub><br>A time-lapse ad concept where a seed takes root, becomes a fruit-laden apple tree and ends as a juice carton among fallen apples. The post gives the full JSON prompt and pairs this Veo 3.1 take with a Sora 2 Pro run of it.</td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Diesol/status/1980922041131028515"><img src="https://pbs.twimg.com/amplify_video_thumb/1980921278333685760/img/Tch2vadqzktnj-aG?format=webp&amp;name=small" alt="A Little Robot&#x27;s Short From One Image" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=diesol-028515">A Little Robot&#x27;s Short From One Image</a></b><br><sub>Veo 3.1 · @Diesol · 🔖 1k</sub><br>Bloom, an animated short of nearly two minutes about a small robot, grows out of a single hero picture. Veo 3.1 shots were extended and new scenes added with Scenebuilder and the Insert feature.</td><td width="50%" valign="top"><a href="https://x.com/CoffeeVectors/status/1945508252659187884"><img src="https://pbs.twimg.com/amplify_video_thumb/1945508160883539968/img/sPs0_sLVseOIodgA?format=webp&amp;name=small" alt="Talking Frog Gives a Walk-and-Talk Spaceship Tour" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=coffeevectors-187884">Talking Frog Gives a Walk-and-Talk Spaceship Tour</a></b><br><sub>Veo 3 · @CoffeeVectors · 🔖 804</sub><br>A frog crew member in rumpled gear strolls a glowing spaceship while chatting to camera. Three clips, from Midjourney images animated in Veo 3, were joined in Premiere Pro into one continuous walk.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1QDjKz8Esc/"><img src="https://i1.hdslb.com/bfs/archive/f258091e9afa0db0f2fdce322e20dec26ee0d616.jpg@640w.webp" alt="Lava, Mars and battlefield heroes try again" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1qdjkz8esc">Lava, Mars and battlefield heroes try again</a></b><br><sub>Veo 3 · @DiDi_OK · 🔖 501</sub><br>A short that jumps between a lava field, a Mars landing and a battlefield, with each protagonist deciding to have another go. The creator made it with Veo 3 as a try at telling stories their own way.</td><td width="50%" valign="top"><a href="https://x.com/ai_for_success/status/1966017715803664695"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1966017682337370112/pu/img/52s5clrgZB_mQ8QW?format=webp&amp;name=small" alt="Supercar Entry Cut Into Four Shots via JSON" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ai_for_success-664695">Supercar Entry Cut Into Four Shots via JSON</a></b><br><sub>Veo 3 · @ai_for_success · 🔖 336 · <a href="https://x.com/ai_for_success/status/1966017715803664695">prompt ↗</a></sub><br>A man walks to a white supercar, the door swings upward, he climbs in and starts the engine across four camera angles. Made with Veo 3 image-to-video from a structured prompt shared in full.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/azed_ai/status/1966509746107871273"><img src="https://pbs.twimg.com/amplify_video_thumb/1966509694790606848/img/42rMq1pIM3SPw3Rq?format=webp&amp;name=small" alt="Gesture ripples across a neon high-rise apartment" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=azed_ai-871273">Gesture ripples across a neon high-rise apartment</a></b><br><sub>Veo 3 · @azed_ai · 🔖 249 · <a href="https://x.com/azed_ai/status/1966509746107871273">prompt ↗</a></sub><br>A person in sleek loungewear touches thin air in a glass home above a cyberpunk city, sending rings of light outward. The full Veo 3 JSON prompt is shared in the post.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV14zHBzdEBA/"><img src="https://i2.hdslb.com/bfs/archive/2f508be74e08b69926317930f04c2948c8249f61.jpg@640w.webp" alt="Black Room sci-fi short questions whether reality exists" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv14zhbzdeba">Black Room sci-fi short questions whether reality exists</a></b><br><sub>Veo 3 · @DiDi_OK · 🔖 2.8k</sub><br>A sci-fi short cutting between a card marked Blackroom, a studio interview and a figure in a protective suit beside lava. Adapted from a work by Chen Qiufan and made with Veo 3 for an AI film contest.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=iamemily2050-589314">Woman lifts an arc of golden light</a></b><br><sub>Veo 3 · @IamEmily2050 · 🔖 194 · <a href="https://x.com/IamEmily2050/status/1968877704876589314">prompt ↗</a></sub><br>On a black stage with drifting dust, a woman in a long dark dress holds a glowing crescent of light overhead. The creator ran a JSON prompt on Veo 3 Fast in the Gemini app.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1BRbPzAEER/"><img src="https://i0.hdslb.com/bfs/archive/67bebe85cfbebcecbb0f88bd8f690693f31fec08.jpg@640w.webp" alt="Farewell My Concubine on a ruined battlefield" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1brbpzaeer">Farewell My Concubine on a ruined battlefield</a></b><br><sub>Veo 3 · @CyberWavee · 🔖 707</sub><br>A retelling of Xiang Yu and Consort Yu&#x27;s last night, moving from a battlefield strewn with the fallen to a firelit tent. One person made it in three days with Veo 3, Midjourney and Minimax audio.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1ybJ6zWE5J/"><img src="https://i0.hdslb.com/bfs/archive/49cfca3f8af86d04f0be3c4a1ecd6398e03a0737.jpg@640w.webp" alt="Sci-fi western gunman on a desert train" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1ybj6zwe5j">Sci-fi western gunman on a desert train</a></b><br><sub>Veo 3 · @AI-Talk · 🔖 701</sub><br>A compact western with a sci-fi twist aboard a train crossing red desert. Picture, sound, voices and lip sync all came from Veo 3 in Flow, in about two hours.</td><td width="50%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1uokcfm/perfect_code/"><img src="https://external-preview.redd.it/eXc3NGtsOWJwaWJoMfFqSFnfMsK0tUGBI7DPPDFVpl-_C9Bo0ZhVv_O1uLlA.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=cd1b7ada4f5b66df50dde08cc37b030fa51d895a" alt="An android drama built from character sheets" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=interestingheat866-1uokcfm">An android drama built from character sheets</a></b><br><sub>Veo · u/Interesting-Heat-866 · ♥ 93</sub><br>A three-minute sci-fi story about androids and the people around them, with characters and locations designed in ChatGPT and then generated in Veo. The post records where Veo kept drifting from the sheets.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1q9w0vh/my_first_cartoon_made_in_veo3/"><img src="https://external-preview.redd.it/MmJvaGJpb3U0cGNnMbJvGQqH7EEQrEhcGFEc9EhSBLlmHLF2ZJGxhJBnlIug.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=6cd9908da74254bc0c80aa58a2c523afd9c9be05" alt="A rocker turns boxer to take on a bank-robbing brute" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=johnnysbacklinks-1q9w0vh">A rocker turns boxer to take on a bank-robbing brute</a></b><br><sub>Veo 3 · u/johnnysbacklinks · ♥ 46</sub><br>After TV news shows a bald bruiser hauling off a bank vault, a cartoon Eddie Van Halen trains, boxes him in a packed arena and wins with his guitar. The two-and-a-half-minute comic-style short is the creator&#x27;s debut cartoon in Veo 3.</td><td width="50%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1puvewj/the_planet_that_doesnt_let_go_veo_31/"><img src="https://external-preview.redd.it/aWYxbnkwejFmNzlnMdPZFYEPKWGAlnt2PMwcFkv25pz2zMcTGfMeasdaBjKV.png?format=pjpg&amp;auto=webp&amp;s=78d0d770110a197d065f436eb6de637617666e82" alt="Lone Astronaut in a Retro Cockpit over Stormy Seas" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rkascope-1puvewj">Lone Astronaut in a Retro Cockpit over Stormy Seas</a></b><br><sub>Veo 3.1 · u/RKAScope · ♥ 28</sub><br>A nearly four-minute sci-fi short in which an astronaut works a weathered, instrument-packed cockpit and a grey sea churns beneath rocky mountains. Made with Veo 3.1; the creator feels the imagery succeeded more than the storytelling.</td>
</tr>
</table>

[All in Stories and Short Films: 13 cases + 19 official samples →](https://li-evan.github.io/awesome-ai-video-prompts/?m=veo&c=story)

### ⚡ Action and VFX

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/CoffeeVectors/status/1948082017070936509"><img src="https://pbs.twimg.com/amplify_video_thumb/1948081892420358144/img/PxmYb14A8ehQIgi4?format=webp&amp;name=small" alt="Iron mask layers peel open to reveal faces" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=coffeevectors-936509">Iron mask layers peel open to reveal faces</a></b><br><sub>Veo 3 · @CoffeeVectors · 🔖 515 · <a href="https://x.com/CoffeeVectors/status/1948082017070936509">prompt ↗</a></sub><br>Midjourney images animated in Veo 3: intricate metal masks split into sliding layers, retract to uncover a face and turn into ornate neckpieces. The core video prompt and negative prompt are shared.</td><td width="50%" valign="top"><a href="https://x.com/azed_ai/status/1969079543286939993"><img src="https://pbs.twimg.com/amplify_video_thumb/1969079489583071233/img/Mt68z8g9bYD5Npz_?format=webp&amp;name=small" alt="Squad wakes sleeping ice beasts under the aurora" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=azed_ai-939993">Squad wakes sleeping ice beasts under the aurora</a></b><br><sub>Veo 3 · @azed_ai · 🔖 72 · <a href="https://x.com/azed_ai/status/1969079543286939993">prompt ↗</a></sub><br>Soldiers cross a frozen ridge strewn with wreckage, spot creatures curled around a ruined mech carrier, then scatter as red eyes open and the pack charges. A Veo 3 shot made in the Gemini app.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1t3e88q/the_dinosaur_i_made_using_veo3/"><img src="https://external-preview.redd.it/cDJmYWlrcXZwM3pnMfPiAa4u8h7oRfAx81ifqdQ2WHXxaxxi5-IEYUNV3E3f.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=9a9e1335d2fb7618b017911618e3f175d2b1abdc" alt="A T-rex tears into a crashed helicopter" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gasdelicious5453-1t3e88q">A T-rex tears into a crashed helicopter</a></b><br><sub>Veo 3 · u/GasDelicious5453 · ♥ 42</sub><br>In a rain-soaked jungle, a tyrannosaur stomps and bites at a burning helicopter wreck across widescreen shots made with Veo 3.</td><td width="50%" valign="top"><a href="https://x.com/heyglif/status/1947035392496238817"><img src="https://pbs.twimg.com/amplify_video_thumb/1947033507596775424/img/jCRRdHFBBcBGHMb8?format=webp&amp;name=small" alt="Soot-stained hands typing on a burning keyboard" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=heyglif-238817">Soot-stained hands typing on a burning keyboard</a></b><br><sub>Veo 3 · @heyglif · 🔖 458 · <a href="https://x.com/heyglif/status/1947035392496238817">prompt ↗</a></sub><br>An extreme close-up of grimy hands typing while each key flares, smokes and cools back to a glow. Lens, grain, lighting and action are all spelled out as a JSON prompt for Veo 3.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/1997700238828568730"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1997700182079574016/pu/img/3WgOmHUz5ujEFJiF?format=webp&amp;name=small" alt="Meteor shower escape compared across eight video models" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-568730">Meteor shower escape compared across eight video models</a></b><br><sub>Veo 3.1 · @HBCoop_ · 🔖 322 · <a href="https://x.com/HBCoop_/status/1997700238828568730">prompt ↗</a></sub><br>A father and daughter run down a suburban street as meteors streak overhead, rendered by Seedance Pro, Veo 3.1, Kling 2.6, Sora 2 Pro, LTX-2 Pro, Wan 2.5, Ray3 and Hailuo 2.3. Each got four tries on one labelled prompt, and silent clips had audio added with Mirelo and ElevenLabs.</td><td width="50%" valign="top"><a href="https://x.com/CharaspowerAI/status/1970163711185649943"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1970163682039431171/pu/img/vfmWcckcdBK4AvuV?format=webp&amp;name=small" alt="Panicking bee races through a crowded university hallway" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=charaspowerai-649943">Panicking bee races through a crowded university hallway</a></b><br><sub>Veo 3 · @CharaspowerAI · 🔖 232 · <a href="https://x.com/CharaspowerAI/status/1970163711185649943">prompt ↗</a></sub><br>The camera rides just behind an oversized bee as it tears down a school corridor, students smearing past through a fisheye lens. The creator shares it as structured JSON for Veo 3, run through Leonardo.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1xaJHzzE4K/"><img src="https://i2.hdslb.com/bfs/archive/54dbdbacda3e0bd2dbdc9289967f9ddab2190f9c.jpg@640w.webp" alt="Black lightning disaster engulfs a city" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1xajhzze4k">Black lightning disaster engulfs a city</a></b><br><sub>Veo 3 · @黑色闪电-第七区 · 🔖 388</sub><br>A disaster short where a black, crackling force floods a city as a family watches the news. Everything from picture to lip sync came from Veo 3 in Flow over about four hours.</td><td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/1971230761173828065"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1971230737773805568/pu/img/olicNY9HCjE-UHiJ?format=webp&amp;name=small" alt="Eight video models ride the same mountain road" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-828065">Eight video models ride the same mountain road</a></b><br><sub>Wan 2.5 · @HBCoop_ · 🔖 466 · <a href="https://x.com/HBCoop_/status/1971230761173828065">prompt ↗</a></sub><br>A grid of motorbike rides generated from one first-person racing prompt on Veo 3, Kling 2.5, PixVerse 5, Wan 2.5, Runway Gen-4, Luma Ray3, Hailuo 02 and Seedance Pro, with up to four tries each. The prompt is printed in the middle of the frame.</td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/IamEmily2050/status/1940631726507938275"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1940631694110810113/pu/img/c67vr_F6Dgklap5a?format=webp&amp;name=small" alt="Yeti Films a Selfie Vlog in the Forest" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=iamemily2050-938275">Yeti Films a Selfie Vlog in the Forest</a></b><br><sub>Veo 3 · @IamEmily2050 · 🔖 1.2k · <a href="https://x.com/IamEmily2050/status/1940631726507938275">prompt ↗</a></sub><br>A shaggy white Yeti in a roomy T-shirt holds a phone on a stick and chatters to camera, ending in a scream. Veo 3 Fast generated it from a JSON prompt that spells out shot, subject, scene and lighting.</td><td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/1995206291120087487"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1995206269234274304/pu/img/xmokgYtF2Uylm73e?format=webp&amp;name=small" alt="Neon-Lit Game Streamer Reacts Beside Chat" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-087487">Neon-Lit Game Streamer Reacts Beside Chat</a></b><br><sub>Veo 3.1 · @HBCoop_ · 🔖 314 · <a href="https://x.com/HBCoop_/status/1995206291120087487">prompt ↗</a></sub><br>A woman laughs and leans over her controller on a neon-lit stream with scrolling chat and a viewer count. The character came from Midjourney, the frame from Nano Banana Pro and the motion from Veo 3.1 in Flow, with the full prompt shared.</td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/xiaoying_eth/status/1982730004791251394"><img src="https://pbs.twimg.com/amplify_video_thumb/1982726234158084096/img/dJv01dmWZGIp_8Nq?format=webp&amp;name=small" alt="Painted Worlds and a Street Interview Reel" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=xiaoying_eth-251394">Painted Worlds and a Street Interview Reel</a></b><br><sub>Veo 3.1 · @xiaoying_eth · 🔖 171 · <a href="https://x.com/xiaoying_eth/status/1982730004791251394">prompt ↗</a></sub><br>A reel of Veo 3.1 tests, moving from a swimmer in a starry painted sea and a leopard in a blue jungle to a Chinese street interview. Eight examples come with prompts in the thread.</td><td width="50%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/servasyy_ai/status/2000155538680901952"><img src="https://pbs.twimg.com/amplify_video_thumb/2000154975859773440/img/9lpOoHRKu-9gaX4_?format=webp&amp;name=small" alt="Ancient Travelers Journey All the Way to Chang&#x27;an" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=servasyy_ai-901952">Ancient Travelers Journey All the Way to Chang&#x27;an</a></b><br><sub>Veo 3 · @servasyy_ai · 🔖 58</sub><br>A captioned Silk Road journey runs from Egypt&#x27;s pyramids past Babylon&#x27;s Hanging Gardens and India&#x27;s bazaars to the lantern-hung gates of Chang&#x27;an. Nano Banana stills were animated with Veo 3 and joined; the image prompt is shared.</td><td width="50%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1qxteq0/kore/"><img src="https://external-preview.redd.it/bmoxa2dvOTVzeGhnMTpw-_PZi0s4P9hKLn7NokDht5nPScoDaID0GKVLZO-L.png?format=pjpg&amp;auto=webp&amp;s=2318608219ac404c0a7bfd390d249563b1b900b8" alt="Masked City Dwellers Dance Their Way into the Jungle" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ranaviv-1qxteq0">Masked City Dwellers Dance Their Way into the Jungle</a></b><br><sub>Veo 3.1 · u/RanAviv · ♥ 28</sub><br>Masked, feathered city characters dance from a mid-century living room into a night jungle with speaker stacks and a campfire. Stills were built and revised with Nano Banana Pro in a self-made AI Studio tool, animated with Veo 3.1 and cut in Premiere.</td><td width="50%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1r4pf9w/testing_google_veos_consistency_1960s_fossestyle/"><img src="https://external-preview.redd.it/eGVvenBmeG1uaGpnMYx5L7rzV2Xr8fQlLduVSx5Ir3hOibRMbJdMJC7ku9k5.png?format=pjpg&amp;auto=webp&amp;s=950f1f3cf4d199fe6e335291f9d98753f0781abd" alt="Aloof 1960s Dance with a Never-Spilling Drink Tray" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vegetablesky5543-1r4pf9w">Aloof 1960s Dance with a Never-Spilling Drink Tray</a></b><br><sub>Veo · u/Vegetable-Sky5543 · ♥ 27</sub><br>In a vintage Manhattan restaurant, a suited smoker and a waitress in a mustard mini dress strike stiff, angular dance poses while her loaded tray stays level. The creator used Veo to check how well characters and props hold up.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1r4jfgg/testing_veo_3_consistency_with_rapid_dance/"><img src="https://external-preview.redd.it/dmExcTdkN3NkZ2pnMT_BLOtE65wSaS43Wb9UiiMtlbewPyy3BgH0Ad9vMTzu.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=038357c54696dae44adf58cd3569c4fb7fc69a77" alt="White-clad dance squad in hard backlight" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vegetablesky5543-1r4jfgg">White-clad dance squad in hard backlight</a></b><br><sub>Veo 3 · u/Vegetable-Sky5543 · ♥ 51 · <a href="https://www.reddit.com/r/VEO3/comments/1r4jfgg/testing_veo_3_consistency_with_rapid_dance/">prompt ↗</a></sub><br>Dancers in white move in formation through fast choreography against a bright haze, a test of whether Veo 3 keeps a group consistent. The one-line prompt is in the post and the music is from Suno.</td><td width="50%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/venturetwins/status/1992725268855968071"><img src="https://pbs.twimg.com/amplify_video_thumb/1992725046331371520/img/KBidKuGzUdxRcQFo?format=webp&amp;name=small" alt="Timelapse Room Makeovers Between Two Stills" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=venturetwins-968071">Timelapse Room Makeovers Between Two Stills</a></b><br><sub>Veo 3.1 · @venturetwins · 🔖 1.8k</sub><br>Bare rooms sprout a tree loft and other features as workers build in fast motion. Nano Banana Pro paints the finished look onto an empty-room picture, and Veo 3.1 fills in the work between those first and last frames.</td><td width="50%" valign="top"><a href="https://x.com/MayorKingAI/status/1940545714393940344"><img src="https://pbs.twimg.com/amplify_video_thumb/1940545661172371456/img/if5_qOh7ZtKPBP6c?format=webp&amp;name=small" alt="One Take From Food Stalls Into a Packed Arcade" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mayorkingai-940344">One Take From Food Stalls Into a Packed Arcade</a></b><br><sub>Veo 3 · @MayorKingAI · 🔖 929 · <a href="https://x.com/MayorKingAI/status/1940545726775546277">prompt ↗</a></sub><br>An eight-second continuous shot pushes through a steamy night-time food alley into arcades lined with machines, passing a girl singing. Made with Veo 3 Fast; the prompt is in the replies.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1BHe8zJE81/"><img src="https://i2.hdslb.com/bfs/archive/4998dc6e8472d561c2e6130e894b9eeeea493ff4.jpg@640w.webp" alt="Fantasy feasts from old tavern to tribal camp" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1bhe8zje81">Fantasy feasts from old tavern to tribal camp</a></b><br><sub>Veo 3 · @Delevin2002的创意工坊 · 🔖 1.6k</sub><br>Each scene lays a meal in a different world: an old Chinese restaurant, a fiery robot workshop and a tribal campsite feast. Made with Veo 3.</td><td width="50%" valign="top"><a href="https://x.com/KanaWorks_AI/status/1968937683415408677"><img src="https://pbs.twimg.com/amplify_video_thumb/1968935212735414273/img/lNXUMJxK8ywjqEEC?format=webp&amp;name=small" alt="Six models animate a Pegasus herd under stars" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kanaworks_ai-408677">Six models animate a Pegasus herd under stars</a></b><br><sub>Luma Ray 3 · @KanaWorks_AI · 🔖 37 · <a href="https://x.com/KanaWorks_AI/status/1968937683415408677">prompt ↗</a></sub><br>A shonen-style herd of winged horses races over a glowing sea, rendered by Seedance Pro 1, Veo 3, Ray3, Kling 2.1, Runway Gen-4 and Hailuo 02 from one prompt and one start frame. Each model&#x27;s best of five takes is shown.</td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://www.reddit.com/r/VEO3/comments/1tvscbc/nano_banana_pro_veo_31_is_a_ridiculously_good/"><img src="https://external-preview.redd.it/bmFtem04MGUzMzVoMYJyBBLfqx7fn2RBn9AWUxJtR9-ZxTAYob00bKwZzx36.png?width=320&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=88b569aea81380c6beac4b24bd38d31816971883" alt="Masked warrior built from one character sheet" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=wazirai-1tvscbc">Masked warrior built from one character sheet</a></b><br><sub>Veo 3.1 · u/Wazir-AI · ♥ 45</sub><br>A helmeted warrior with a skull-like face plate stands in cold haze. The video lays out each stage: a three-view character sheet, the first and last frames, then the Veo 3.1 result.</td><td width="50%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/GeminiApp/status/1978573611293446333"><img src="https://pbs.twimg.com/amplify_video_thumb/1978571541538656256/img/W22ESD8frQw9BAKY?format=webp&amp;name=small" alt="Black Bear Rides a Mountain Bike" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=geminiapp-446333">Black Bear Rides a Mountain Bike</a></b><br><sub>Veo 3.1 · @GeminiApp · 🔖 384 · <a href="https://x.com/GeminiApp/status/1978573620508303677">prompt ↗</a></sub><br>A black bear pedals down a golden forest trail as the camera chases it and cuts in close. The Gemini team breaks down the prompt to show how extra detail and camera moves were added in Veo 3.1.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1QFeRz6EGC/"><img src="https://i0.hdslb.com/bfs/archive/537942b5ed28d795d4c153fe8666b35618251d22.jpg@640w.webp" alt="Drinks poured from vessels made of their ingredients" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1qferz6egc">Drinks poured from vessels made of their ingredients</a></b><br><sub>Veo 3 · @Delevin2002的创意工坊 · 🔖 319</sub><br>Satisfying pours where the bottle and cup are both shaped from the drink&#x27;s own ingredient, such as bitter melon, sandwich cookies and cactus. Made with Veo 3.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/IamEmily2050/status/1941717275628724371"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1941717257475751936/pu/img/q9d0JOMsOf7cLESe?format=webp&amp;name=small" alt="Winking claw pose copied by a pixel sidekick" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=iamemily2050-724371">Winking claw pose copied by a pixel sidekick</a></b><br><sub>Veo 3 · @IamEmily2050 · 🔖 289 · <a href="https://x.com/IamEmily2050/status/1941717275628724371">prompt ↗</a></sub><br>A woman in a white shirt and black tie throws a claw pose and winks as a blushing pixel creature pops into the corner and mimics her. Made with Veo 3 Fast from a JSON prompt with dialogue and sound cues.</td><td width="50%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/MartinNebelong/status/1945128949438197784"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1945128597372432384/pu/img/b8oBAiuvTzgTXO6T?format=webp&amp;name=small" alt="One rough sketch jumps into many new worlds" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=martinnebelong-197784">One rough sketch jumps into many new worlds</a></b><br><sub>Veo 3 · @MartinNebelong · 🔖 1.5k</sub><br>A hand drawing of three characters turns into live actors, a Times Square billboard and other settings. The creator used Veo 3 image-to-video with a short template that cuts to a new context on the very first frame while keeping the sketch as subject.</td><td width="50%" valign="top"><a href="https://x.com/venturetwins/status/1948771505783144641"><img src="https://pbs.twimg.com/amplify_video_thumb/1948770476287041536/img/oWGQXBa20mIFIJp4?format=webp&amp;name=small" alt="Panther and cat act out notes on frame one" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=venturetwins-144641">Panther and cat act out notes on frame one</a></b><br><sub>Veo 3 · @venturetwins · 🔖 2.1k · <a href="https://x.com/venturetwins/status/1948771505783144641">prompt ↗</a></sub><br>On a doorbell-style night porch, a small black cat turns up, hops onto a black panther and the two leave, following steps written on the first frame. The text prompt only told Veo 3 to wipe those notes and carry them out in order.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/songguoxiansen/status/1983460352248422535"><img src="https://pbs.twimg.com/amplify_video_thumb/1983460218739851264/img/HMwnJbji7ASiu5BO?format=webp&amp;name=small" alt="One Three-Panel Photo, Three Car Shots" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=songguoxiansen-422535">One Three-Panel Photo, Three Car Shots</a></b><br><sub>Veo 3.1 · @songguoxiansen · 🔖 48 · <a href="https://x.com/songguoxiansen/status/1983460352248422535">prompt ↗</a></sub><br>A stacked picture (face in a wing mirror, man leaning on a black Mustang, rear view) is split by Veo 3.1 into separate 2-3 second shots, 8 seconds in all. The short prompt is posted; trim the opening grid frame afterwards.</td><td width="50%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
