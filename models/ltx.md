# LTX

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/ltx.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=ltx)

> An open-weights model that generates video and sound together from text, images, audio or video. Add-on controls handle editing, dubbing and HDR.

| | |
|---|---|
| **Latest** | 2.5 |
| **Released** | 2026-08-11 |
| **Status** | Available |
| **By** | Lightricks |
| **Where to use** | Gated weights on Hugging Face (32 GB+ VRAM), LTX API, ComfyUI |
| **Pricing** | Weights free under $10M yearly revenue; API $0.09-0.39/s |
| **Clip length** | 6-20 s (API) |
| **Resolution** | 720p to 4K |
| **Sound** | Dialogue, music, ambience |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

20 s clips need the Fast model at 720p or 1080p, 24-25 fps; Pro stops at 10 s.

## How to prompt LTX

**Formula**

```text
[Shot size and style] of [subject, with visible details] in [place].
[Light, colours and textures].
[Subject] [first action]. Then [next action], [physical sign of the emotion].
The camera [movement and when], ending on [what we see].
[Ambient sound or music]. [Speaker] says in [language or accent], "[line]".
```

**Do**

- Write one flowing present-tense paragraph of 4 to 8 sentences.
- Show emotion through the body: a tight jaw, a slow exhale.
- Quote spoken lines exactly, name the language or accent, and write pauses as actions.
- For multiple shots, keep to 2-4, name each cut and re-identify who is who.
- Say how the sound carries across cuts.

**Avoid**

- Don't use tag syntax from other models.
- Don't count on on-screen text coming out right.
- Don't ask for chaotic physics; it breaks into artifacts.

### Syntax examples

Written for this list to show the syntax; results will vary.

**One continuous shot: actions in order, emotion shown through breath and a smile, sound and dialogue at the end.**

```text
Close shot of an old potter at a spinning wheel in a sunlit workshop, clay dust hanging in the window light. Her wet thumbs press into the centre of the clay and a bowl opens, its walls rising slowly between her hands. She stops the wheel, tilts her head, lets out a long breath and smiles. The camera drifts in from the side and settles on the rim of the bowl and her muddy fingers. We hear the wheel slow to a stop and sparrows outside; she says quietly in English with a soft Irish accent, "There you are."
```

**Three shots with named cuts; the character is identified again and the sound carries across.**

```text
Wide shot of a night laundromat, cold fluorescent light on pale green tiles. A young man in a green hoodie sits on a plastic chair, watching a washer tumble. Hard cut to a close-up of the same young man in the green hoodie as the machine stops; he frowns and leans forward. "Come on," he mutters. Hard cut to the washer door swinging open: one red sock lies on top of a pile of pink shirts. The hum of the dryers carries on across every cut, then a single beep.
```

[Official guide ↗](https://docs.ltx.io/api-documentation/implementation-guides/prompting-guide) · [LTX ↗](https://ltx.io/model/ltx-2-5)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Donkey surfs from lava to frozen lake

Written for first- and last-frame interpolation: it names the starting world, the ending world and that the change between them is smooth.

```text
A donkey gracefully rides a surfboard, going from a fiery volcanic wave to a frozen, icy landscape. Initially, the dark brown donkey stands on a surfboard amidst a wave of lava, the intense orange flames illuminating its silhouette. The camera maintains a medium shot, slightly angled, capturing the donkey's determined expression. The scene shifts smoothly to a wide shot of the donkey on the same surfboard, now gliding across a frozen lake with scattered ice floes and snow-covered rocks. The lighting changes to a bright, clear winter day. The donkey's expression remains calm; its movement is smooth and controlled. The video is computer-generated imagery.
```

<sub>[ComfyUI-LTXVideo example workflows](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/08f892eace7a20ea441440f320dfa92f6d2abf5f/example_workflows/low_level/ltxvideo-frame-interpolation.json#L1087) · [Apache-2.0](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/08f892eace7a20ea441440f320dfa92f6d2abf5f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Chimp walks, snacks, then lies down

Long-video multi-prompting: three short actions separated by | play one after another on the same subject.

```text
a chimpanzee walks in the jungle |
a chimpanzee stops and eats a snack |
a chimpanzee lays on the ground
```

<sub>[ComfyUI-LTXVideo example workflows](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/08f892eace7a20ea441440f320dfa92f6d2abf5f/example_workflows/ltxv-13b-i2v-long-multi-prompt.json#L2845) · [Apache-2.0](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/08f892eace7a20ea441440f320dfa92f6d2abf5f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Red fox breathing steam in fresh snow

An image-to-video prompt that adds sensory detail a still picture cannot show: breath steam, muffled snow, water under the ice.

```text
A red fox moving gracefully, its russet coat vibrant against the white landscape, leaving perfect star-shaped prints behind as steam rises from its breath in the crisp winter air. The scene is wrapped in snow-muffled silence, broken only by the gentle murmur of water still flowing beneath the ice.
```

<sub>[ComfyUI-LTXVideo example workflows](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/08f892eace7a20ea441440f320dfa92f6d2abf5f/example_workflows/low_level/ltxvideo-i2v-distilled.json#L327) · [Apache-2.0](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/08f892eace7a20ea441440f320dfa92f6d2abf5f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### A gorilla walks in and gives a hug

With image-to-video you can write only what is new: one line brings in a new character and says what it does to the person already there.

```text
gorilla enters the scene and hugs the man
```

<sub>[ComfyUI-LTXVideo example workflows](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/08f892eace7a20ea441440f320dfa92f6d2abf5f/example_workflows/13b-distilled/ltxv-13b-dist-i2v-base.json#L1146) · [Apache-2.0](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/08f892eace7a20ea441440f320dfa92f6d2abf5f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Astronaut hatching from an egg on the Moon

Low-gravity dust, parallax between foreground and stars and a slow push-in are all spelled out, so a surreal subject still reads as film.

```text
An astronaut hatches from a fragile egg on the surface of the Moon, the shell cracking and peeling apart in gentle low-gravity motion. Fine lunar dust lifts and drifts outward with each movement, floating in slow arcs before settling back onto the ground. The astronaut pushes free in a deliberate, weightless motion, small fragments of the egg tumbling and spinning through the air. In the background, the deep darkness of space subtly shifts as stars glide with the camera's movement, emphasizing vast depth and scale. The camera performs a smooth, cinematic slow push-in, with natural parallax between the foreground dust, the astronaut, and the distant starfield. Ultra-realistic detail, physically accurate low-gravity motion, cinematic lighting, and a breath-taking, movie-like shot.
```

<sub>[Hugging Face Diffusers LTX-2 docs](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/docs/source/en/api/pipelines/ltx2.md?plain=1#L390) · [Apache-2.0](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Sunny highway cuts to a snowy mountain road

Chains two descriptions with "And then the camera switch to", a plain way to ask for a hard change of scene inside one clip.

```text
The video depicts a long, straight highway stretching into the distance, flanked by metal guardrails. The road is divided into multiple lanes, with a few vehicles visible in the far distance. The surrounding landscape features dry, grassy fields on one side and rolling hills on the other. The sky is mostly clear with a few scattered clouds, suggesting a bright, sunny day. And then the camera switch to a winding mountain road covered in snow, with a single vehicle traveling along it. The road is flanked by steep, rocky cliffs and sparse vegetation. The landscape is characterized by rugged terrain and a river visible in the distance. The scene captures the solitude and beauty of a winter drive through a mountainous region.
```

<sub>[Hugging Face Diffusers LTX-2 docs](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/docs/source/en/api/pipelines/ltx2.md?plain=1#L314) · [Apache-2.0](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Night walk from parked car to door

Opens with a one-line summary, then walks through every beat in order, joined by semicolons, and says where the camera finally holds still.

```text
A woman walks away from a white Jeep parked on a city street at night, then ascends a staircase and knocks on a door. The woman, wearing a dark jacket and jeans, walks away from the Jeep parked on the left side of the street, her back to the camera; she walks at a steady pace, her arms swinging slightly by her sides; the street is dimly lit, with streetlights casting pools of light on the wet pavement; a man in a dark jacket and jeans walks past the Jeep in the opposite direction; the camera follows the woman from behind as she walks up a set of stairs towards a building with a green door; she reaches the top of the stairs and turns left, continuing to walk towards the building; she reaches the door and knocks on it with her right hand; the camera remains stationary, focused on the doorway; the scene is captured in real-life footage.
```

<sub>[LTX-Video repository README](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/README.md?plain=1#L35) · [Apache-2.0](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Sad phone call on a rotary telephone

Carries emotion through concrete props and hands (which hand holds the phone, the glass, the ring) and lights the room from a single off-screen source.

```text
A man in a dimly lit room talks on a vintage telephone, hangs up, and looks down with a sad expression. He holds the black rotary phone to his right ear with his right hand, his left hand holding a rocks glass with amber liquid. He wears a brown suit jacket over a white shirt, and a gold ring on his left ring finger. His short hair is neatly combed, and he has light skin with visible wrinkles around his eyes. The camera remains stationary, focused on his face and upper body. The room is dark, lit only by a warm light source off-screen to the left, casting shadows on the wall behind him. The scene appears to be from a movie.
```

<sub>[LTX-Video repository README](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/README.md?plain=1#L36) · [Apache-2.0](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Guard opens a cell onto a quiet table

Blocks three people in one static shot by giving each one clothes, position and facing, plus the camera's exact vantage point.

```text
A prison guard unlocks and opens a cell door to reveal a young man sitting at a table with a woman. The guard, wearing a dark blue uniform with a badge on his left chest, unlocks the cell door with a key held in his right hand and pulls it open; he has short brown hair, light skin, and a neutral expression. The young man, wearing a black and white striped shirt, sits at a table covered with a white tablecloth, facing the woman; he has short brown hair, light skin, and a neutral expression. The woman, wearing a dark blue shirt, sits opposite the young man, her face turned towards him; she has short blonde hair and light skin. The camera remains stationary, capturing the scene from a medium distance, positioned slightly to the right of the guard. The room is dimly lit, with a single light fixture illuminating the table and the two figures. The walls are made of large, grey concrete blocks, and a metal door is visible in the background. The scene is captured in real-life footage.
```

<sub>[LTX-Video repository README](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/README.md?plain=1#L36) · [Apache-2.0](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Walk and talk, then cut to a shout

Asks for a cut inside a single prompt: follow the first character, then cut to a close-up of the second.

```text
A woman with short brown hair, wearing a maroon sleeveless top and a silver necklace, walks through a room while talking, then a woman with pink hair and a white shirt appears in the doorway and yells. The first woman walks from left to right, her expression serious; she has light skin and her eyebrows are slightly furrowed. The second woman stands in the doorway, her mouth open in a yell; she has light skin and her eyes are wide. The room is dimly lit, with a bookshelf visible in the background. The camera follows the first woman as she walks, then cuts to a close-up of the second woman's face. The scene is captured in real-life footage.
```

<sub>[LTX-Video repository README](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/README.md?plain=1#L38) · [Apache-2.0](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Two officers step into a dim room

Entry order, a slightly low static angle and low-key lighting are all stated, which fixes the mood before anything happens.

```text
Two police officers in dark blue uniforms and matching hats enter a dimly lit room through a doorway on the left side of the frame. The first officer, with short brown hair and a mustache, steps inside first, followed by his partner, who has a shaved head and a goatee. Both officers have serious expressions and maintain a steady pace as they move deeper into the room. The camera remains stationary, capturing them from a slightly low angle as they enter. The room has exposed brick walls and a corrugated metal ceiling, with a barred window visible in the background. The lighting is low-key, casting shadows on the officers' faces and emphasizing the grim atmosphere. The scene appears to be from a film or television show.
```

<sub>[LTX-Video repository README](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/README.md?plain=1#L38) · [Apache-2.0](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Man praising a tool straight to camera

Describes the frame first, then sounds and quoted lines in order, down to the sniffs between sentences.

```text
A medium close-up shot features a Caucasian man with a beard, wearing a green and white baseball cap without any letters on the front, and a light blue shirt over a white t-shirt. He is positioned in the center of the frame, looking intently directly at the camera, his eyes focused on camera. His facial expression is one of deep concentration, with his brow slightly raised. As he looks straight at the camera, a quick sniff sound is heard, and then he speaks with a deep male voice and a satisfied tone, saying, 'I think it's so good.' The camera remains static throughout, maintaining a shallow depth of field, which keeps the man in sharp focus while the background is softly blurred, showing a beige wall behind him. After a brief pause, another short, audible sniff is heard. The man then continues to speak, his voice maintaining the same quality, as he states, 'So good. So good.' He elaborates further, emphasizing his point with a final statement, 'This got to be, it's got to be the best tool I've ever seen.'
```

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/README.md?plain=1#L59) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · Prompts copied unchanged from the README and the LTX-2 trainer's sample configs (YAML line folds joined). © Lightricks, Apache-2.0: the licence of the code repository; model weights are licensed separately.</sub>

### Working at a desk in a home office

Action first, light second, then one dedicated sentence listing every sound.

```text
A woman with long brown hair sits at a wooden desk in a cozy home office, typing on a laptop while occasionally glancing at notes beside her. Soft natural light streams through a large window, casting warm shadows across the room. She pauses to take a sip from a ceramic mug, then continues working with focused concentration. The audio captures the gentle clicking of keyboard keys, the soft rustle of papers, and ambient room tone with occasional distant bird chirps from outside.
```

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/t2v_lora.yaml#L201) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · Prompts copied unchanged from the README and the LTX-2 trainer's sample configs (YAML line folds joined). © Lightricks, Apache-2.0: the licence of the code repository; model weights are licensed separately.</sub>

### Chef plating a dish with tweezers

Pairs precise hand movements with matching kitchen sounds.

```text
A chef in a white uniform stands in a professional kitchen, carefully plating a gourmet dish with precise movements. Steam rises from freshly cooked vegetables as he arranges them with tweezers. The stainless steel surfaces gleam under bright overhead lights, and various pots simmer on the stove behind him. The audio features the sizzling of pans, the clinking of utensils against plates, and the ambient hum of kitchen ventilation.
```

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/t2v_lora.yaml#L208) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · Prompts copied unchanged from the README and the LTX-2 trainer's sample configs (YAML line folds joined). © Lightricks, Apache-2.0: the licence of the code repository; model weights are licensed separately.</sub>

### Stroll along a path in a sunny park

Slow continuous motion plus layered outdoor sound; the repository uses it to validate video-to-video training.

```text
A man in a casual blue jacket walks along a winding path through a lush green park on a bright sunny afternoon. Tall oak trees line the pathway, their leaves rustling gently in the breeze. Dappled sunlight creates shifting patterns on the ground as he strolls at a relaxed pace, occasionally looking up at the scenery around him. The audio captures footsteps on gravel, birds singing in the trees, distant children playing, and the soft whisper of wind through the foliage.
```

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/v2v_ic_lora.yaml#L221) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · Prompts copied unchanged from the README and the LTX-2 trainer's sample configs (YAML line folds joined). © Lightricks, Apache-2.0: the licence of the code repository; model weights are licensed separately.</sub>

### Orange tabby watching birds from a windowsill

Small movements such as ear twitches keep a still subject alive, and the sound stays soft.

```text
A fluffy orange tabby cat sits perfectly still on a wooden windowsill, its green eyes intently tracking small birds hopping on a branch just outside the glass. The cat's ears twitch and rotate, following every movement. Warm afternoon light illuminates its fur, creating a soft golden glow. Behind the cat, a cozy living room with a bookshelf and houseplants is visible. The audio features gentle purring, occasional soft meows, muffled bird chirps through the window, and quiet ambient room sounds.
```

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/v2v_ic_lora.yaml#L232) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · Prompts copied unchanged from the README and the LTX-2 trainer's sample configs (YAML line folds joined). © Lightricks, Apache-2.0: the licence of the code repository; model weights are licensed separately.</sub>

### Guitarist practising in a warm recording studio

An audio-to-video training example: the audio file supplies the sound, so the text only describes the hands, the lamp light and the studio around the player.

```text
A musician plays an acoustic guitar in a dimly lit recording studio, fingers moving across the fretboard with practiced ease. The warm amber light from a desk lamp illuminates the wooden guitar body. Sound-absorbing panels line the walls, and a microphone stands nearby on a boom arm.
```

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/a2v_lora.yaml#L211) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · Prompts copied unchanged from the README and the LTX-2 trainer's sample configs (YAML line folds joined). © Lightricks, Apache-2.0: the licence of the code repository; model weights are licensed separately.</sub>

### Dusk rain on an old cobblestone street

For audio-driven scenery it describes what the rain does (puddles, ripples, glistening brick) rather than how it sounds.

```text
Rain falls steadily on a cobblestone street in a European town at dusk. Puddles form between the stones, creating ripples as new drops land. Old brick buildings line both sides of the narrow street, their facades glistening with moisture under warm streetlights.
```

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/a2v_lora.yaml#L219) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · Prompts copied unchanged from the README and the LTX-2 trainer's sample configs (YAML line folds joined). © Lightricks, Apache-2.0: the licence of the code repository; model weights are licensed separately.</sub>

### Knife reveals a potted plant made of cake

Effect LoRAs start with a trigger word (CAKEIFY) followed by one plain action: a knife cuts an object that turns out to be cake.

```text
CAKEIFY a person using a knife to cut a cake shaped like potted plant
```

<sub>[LTX-Video-Trainer effect LoRA configs](https://github.com/Lightricks/LTX-Video-Trainer/blob/e055182fa36dba6f48eb0919aef09d277da30fbd/configs/ltxv_13b_lora_cakeify.yaml#L54) · [Apache-2.0](https://github.com/Lightricks/LTX-Video-Trainer/blob/e055182fa36dba6f48eb0919aef09d277da30fbd/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Hands squeeze a squishy hot air balloon

The SQUISH trigger word plus a simple object name is all the squeeze effect needs.

```text
SQUISH two hands squeezing a squeezable object that is shaped like a hot air balloon
```

<sub>[LTX-Video-Trainer effect LoRA configs](https://github.com/Lightricks/LTX-Video-Trainer/blob/e055182fa36dba6f48eb0919aef09d277da30fbd/configs/ltxv_13b_lora_squish.yaml#L55) · [Apache-2.0](https://github.com/Lightricks/LTX-Video-Trainer/blob/e055182fa36dba6f48eb0919aef09d277da30fbd/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (19)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1uxxfzo/i_love_ltx23_cant_believe_we_have_free_things/"><img src="https://external-preview.redd.it/d2x0djI1cTE0a2RoMa7lnxwvVO0pW-tWmBwp-5ZRKCHCTYOzRxaambNqFodh.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=264e0a0ee128c65663dde40b56f7a1f7628e116e" alt="Moody painted scenes from diner to dim bar" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=beautiful_egg6188-1uxxfzo">Moody painted scenes from diner to dim bar</a></b><br><sub>LTX 2.3 · u/Beautiful_Egg6188 · ♥ 1.7k</sub><br>A woman lingers in a busy diner, rides an escalator and shares a smoke in a dim bar, all in warm painterly tones. Stills came from Krea 2 with the creator&#x27;s own LoRA; LTX 2.3 animated them at 18 fps and 720p.</td><td width="50%" valign="top"><a href="https://x.com/BrentLynch/status/2076146539857313804"><img src="https://pbs.twimg.com/amplify_video_thumb/2076145518389190656/img/EbEZSWs0o6yE1aXk?format=webp&amp;name=small" alt="Barbarian Comforts a Smoking Skeletal Monster" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=brentlynch-313804">Barbarian Comforts a Smoking Skeletal Monster</a></b><br><sub>LTX 2.3 · @BrentLynch · 🔖 138 · <a href="https://x.com/BrentLynch/status/2076146539857313804">prompt ↗</a></sub><br>In a rocky canyon a looming, smoking skeletal creature leans in with a grim question and ends up needing consolation, like an 80s practical-effects fantasy. Made with LTX 2.3 from a GPT Image 2 start frame.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tanzim31-1qflmgy">A spy story in neon, rain-soaked Dhaka</a></b><br><sub>LTX 2 · u/tanzim31 · ♥ 357</sub><br>Illustrated scenes trail a mysterious woman across wet streets and rooftops. LTX-2 on a 12GB RTX 3060 took about 12 minutes per 8-second shot with sound, mixing text-to-video with Midjourney stills.</td><td width="50%" valign="top"><p align="center"><a href="https://www.reddit.com/r/StableDiffusion/comments/1uz6nza/in_love_with_how_simple_the_process_is_ltx23krea2/"><img src="https://external-preview.redd.it/NzhuNDhxcjJ1dGRoMcF5K-rBEOBDqgc09W81q8UWUJa81cfc2W44DJs-aiab.png?width=320&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=98c202862e314140984949203c532f761a26ebf7" alt="A painterly woman moves through a quiet evening" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=beautiful_egg6188-1uz6nza">A painterly woman moves through a quiet evening</a></b><br><sub>LTX 2.3 · u/Beautiful_Egg6188 · ♥ 1.8k</sub><br>A dark-haired character in a painted style holds a drink, cooks and checks her phone under warm indoor light, in a half-minute piece made with LTX 2.3 and Krea 2.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=d_studioproject-684644">LTX 2.5 feature promo with a giant woman in a toy town</a></b><br><sub>LTX 2.5 · @D_studioproject · 🔖 160</sub><br>An LTX 2.5 feature promo: a woman in a cap opens a newspaper in a studio, towers over a pastel toy town and lies in a pool roped by tiny people while big captions pitch multishot, HDR and 8K. The creator made it with LTX 2.5, noting that one prompt can carry a whole scene with cuts, speech and sound.</td><td width="50%" valign="top"><a href="https://x.com/EugenioFierro3/status/1983946989462040613"><img src="https://pbs.twimg.com/amplify_video_thumb/1983946747635253248/img/AZApgmOiJQdPs4T4?format=webp&amp;name=small" alt="Worn commander rallies her troops after battle" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=eugeniofierro3-040613">Worn commander rallies her troops after battle</a></b><br><sub>LTX 2 · @EugenioFierro3 · 🔖 29 · <a href="https://x.com/EugenioFierro3/status/1983946989462040613">prompt ↗</a></sub><br>A dirt-streaked woman in an exosuit turns to her exhausted soldiers and delivers a speech before the view widens to an army carrying red banners. Generated with LTX-2 Fast, with the full prompt covering lines, camera and sound in the post.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=zshO2oy_s1w"><img src="https://i.ytimg.com/vi/zshO2oy_s1w/maxresdefault.jpg" alt="Moon rover story across four open models" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-zsho2oy_s1w">Moon rover story across four open models</a></b><br><sub>Kandinsky Video 6.0 Lite · @Applied AI Notes</sub><br>A 2x2 split shows an astronaut driving a glowing rover across the moon, stopping beside a rocket and climbing out, with Kandinsky 6.0 Lite in the bottom-right panel. Applied AI Notes says each model continued the next scene from its own last frame, with all clips matched at 720p and no audio.</td><td width="50%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/wilzap/status/2106854902035083328"><img src="https://pbs.twimg.com/amplify_video_thumb/2106854075832602625/img/lkRNHT7xJHvUaHoo?format=webp&amp;name=small" alt="Fox and panda spar on a temple walkway" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=wilzap-083328">Fox and panda spar on a temple walkway</a></b><br><sub>LTX 2.5 · @wilzap · 🔖 3</sub><br>A fox in blue and a panda in red square off in a kung fu style spar between red gates. The creator built a 3D reference in Blender, gave it to LTX 2.5 alongside text instructions and found the result better that way.</td><td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/1997700238828568730"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1997700182079574016/pu/img/3WgOmHUz5ujEFJiF?format=webp&amp;name=small" alt="Meteor shower escape compared across eight video models" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-568730">Meteor shower escape compared across eight video models</a></b><br><sub>Veo 3.1 · @HBCoop_ · 🔖 322 · <a href="https://x.com/HBCoop_/status/1997700238828568730">prompt ↗</a></sub><br>A father and daughter run down a suburban street as meteors streak overhead, rendered by Seedance Pro, Veo 3.1, Kling 2.6, Sora 2 Pro, LTX-2 Pro, Wan 2.5, Ray3 and Hailuo 2.3. Each got four tries on one labelled prompt, and silent clips had audio added with Mirelo and ElevenLabs.</td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1qae922/ltx2_i2v_isnt_perfect_but_its_still_awesome_my/"><img src="https://external-preview.redd.it/cXpvZnQwemd4c2NnMZwB9rY3vv_wVvyDyHFnqKF8-61C7a8m8Asg44S7FFSI.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=35696019bc1fd15bc2644ffe787f71a1e210d909" alt="Talking-Character Clips Generated Locally on 16GB VRAM" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yanokusnir-1qae922">Talking-Character Clips Generated Locally on 16GB VRAM</a></b><br><sub>LTX 2 · u/yanokusnir · ♥ 2.6k</sub><br>A montage of LTX-2 image-to-video tests rendered locally from Z-Image Turbo stills, from a couple gazing at each other to a cigar-puffing pig boss and two friends chatting into a mirror. The creator shares the ComfyUI workflow and the launch setting that made it work on a 16GB card.</td><td width="50%" valign="top"><a href="https://x.com/nakazakifam/status/2111929310256984210"><img src="https://pbs.twimg.com/amplify_video_thumb/2111929028416331776/img/uAfNsYzKkYz83nHl?format=webp&amp;name=small" alt="AI avatar video podcast with test inserts" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nakazakifam-984210">AI avatar video podcast with test inserts</a></b><br><sub>LTX 2.3 · @nakazakifam · 🔖 370</sub><br>A host in white talks into a studio mic while comparison images, test numbers and bold captions cut in. The two-avatar show combines LTX-2.3, GPT-Image-2.5 and synthetic voices with Opus 5.5; the creator found eye lines and face consistency a little tricky.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/nakazakifam/status/2115421296662036905"><img src="https://pbs.twimg.com/amplify_video_thumb/2115408391342370816/img/kWbKehDkPBgrZ9Z2?format=webp&amp;name=small" alt="Two AI hosts run a multilingual video podcast" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nakazakifam-036905">Two AI hosts run a multilingual video podcast</a></b><br><sub>LTX 2.3 · @nakazakifam · 🔖 183</sub><br>Two generated women talk at microphones about whether AI avatars make money, switching among Japanese, English, Korean and Spanish with stat overlays. LTX-2.3 lip-syncs GPT-Image-2.5 stills to ElevenLabs voices, with Opus 5.5 handling script and edit.</td><td width="50%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/AmirMushich/status/2098464881498370090"><img src="https://pbs.twimg.com/amplify_video_thumb/2098459847088103424/img/8Q85Yp1K30Liqsz0?format=webp&amp;name=small" alt="Car configurator site animated by AI video transitions" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=amirmushich-370090">Car configurator site animated by AI video transitions</a></b><br><sub>LTX · @AmirMushich · 🔖 598 · <a href="https://github.com/amirmushichge/veyra-interactive-car/blob/v1.0.0/docs/RECREATE.md">prompt ↗</a></sub><br>A demo car website where repainting, opening the hood and peeling down to the battery chassis play as smooth clips, built by a coding agent calling the LTX API, with GPT Images 2.5 for colour and wheel options and no 3D models. The post links the repo and website prompt.</td><td width="50%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/taku_studio/status/2120487739800068571"><img src="https://pbs.twimg.com/amplify_video_thumb/2120487637438148608/img/kDT5mMsEWcjkLuX1?format=webp&amp;name=small" alt="Torn-paper collage music video with a dancer" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=taku_studio-068571">Torn-paper collage music video with a dancer</a></b><br><sub>LTX 2.5 · @taku_studio · 🔖 36</sub><br>A woman dances among layers of torn coloured paper while lyrics and cut-out figures fill the frame, with one scene of hands laying picture cards on a table. It combines Midjourney images, LTX-2.5 and Blender video and a Suno song, with lyrics and editing by Claude Opus 5.5 and Fable 5.2.</td><td width="50%" valign="top"><a href="https://x.com/deadsun_0/status/2088358218862899247"><img src="https://pbs.twimg.com/amplify_video_thumb/2088350412898222080/img/HIVG6q-ZzSwB5ZBx?format=webp&amp;name=small" alt="Singer in red performs under warm club lights" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=deadsun_0-899247">Singer in red performs under warm club lights</a></b><br><sub>LTX 2.5 · @deadsun_0 · 🔖 1.1k</sub><br>A close performance shot of a woman in a red turtleneck singing into a stage mic, with the song from MiniMax Music 3 and the footage from LTX 2.5. Both were run locally for free on an RTX 3060.</td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2061494730417115402"><img src="https://pbs.twimg.com/amplify_video_thumb/2061494075141091328/img/W480mMydQ2Rv1UW5?format=webp&amp;name=small" alt="Pot boils over: four image-to-video models" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artificialanlys-115402">Pot boils over: four image-to-video models</a></b><br><sub>Cosmos 3 · @ArtificialAnlys · 🔖 1 · <a href="https://x.com/ArtificialAnlys/status/2061494730417115402">prompt ↗</a></sub><br>A four-up grid animates one kitchen still: in the Cosmos panel the pot foams over onto the lit burner, while LTX-2 Pro, Wan 2.2 and HunyuanVideo-1.5 handle it differently. Artificial Analysis made it from a shared start image and a one-line instruction for its image-to-video arena results.</td><td width="50%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/AmirMushich/status/2131449211287666918"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2131449162738589696/pu/img/SE6odu0oYtJ2LBrU?format=webp&amp;name=small" alt="AI fire footage becomes explosions in a browser game" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=amirmushich-666918">AI fire footage becomes explosions in a browser game</a></b><br><sub>LTX 2.5 · @AmirMushich · 🔖 89</sub><br>A first-person browser shooter sets off blasts built from a few seconds of LTX 2.5 fire, which Claude sliced into 3D sprites that also light the scene. Two generation takes cost about $1, and the prompt is in the post.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alexfredo87-894104">Depth Maps From AI Video Animate a Game Face</a></b><br><sub>LTX 2 · @alexfredo87 · 🔖 706</sub><br>A game developer generates a talking-face clip with an AI video model such as LTX 2, turns it into a depth map and uses that to displace a face mask, so expressions move in 3D; they report it holds up well on standalone headsets.</td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://www.reddit.com/r/comfyui/comments/1tw6zsc/ltx23_union_control_lora_8gb_vram/"><img src="https://external-preview.redd.it/cWg1cXRxNWduNTVoMWQfDSZOYwKhGzpnJzlg3K_BLpWxpbYHVM5rYw5-u4eq.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=cd6c2beb07d640ddb79fe17d6135510ba5ccd396" alt="Towel miming becomes a jungle snake handler" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bigboss_97-1tw6zsc">Towel miming becomes a jungle snake handler</a></b><br><sub>LTX 2.3 · u/big-boss_97 · ♥ 602</sub><br>A man acts with a rolled towel at home, and LTX-2.3 carries the motion into a jungle scene where he handles a big snake. The reference image came from Nano Banana; the run took about 900 seconds on an 8GB RTX 4070.</td><td width="50%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
