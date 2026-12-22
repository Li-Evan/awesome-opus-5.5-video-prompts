# CogVideoX

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/cogvideox.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=cogvideox)

> Zhipu's open video models. The 1.5 release comes only in 5B; the older, lighter 2B makes 6 s 720x480 clips. Both run on modest GPUs in low-memory mode. The newer CogVideoX-3 is API-only and can add sound effects.

| | |
|---|---|
| **Latest** | 1.5 |
| **Released** | 2024-11-08 |
| **Status** | Available |
| **By** | Zhipu (Z.ai) |
| **Where to use** | Open weights (GitHub, Hugging Face); CogVideoX-3 on Zhipu / Z.ai API |
| **Pricing** | Weights free; CogVideoX-3 API $0.20 per video |
| **Clip length** | 5 or 10 s |
| **Resolution** | 1360x768, 16 fps |
| **Sound** | None (open models) |
| **Inputs** | Text only, Image to video, Video editing |

CogVideoX-3 (July 2025) goes up to 4K at 30 or 60 fps. The 2B weights are Apache 2.0; the 5B weights use the CogVideoX license.

## How to prompt CogVideoX

**Formula**

```text
[Subject with looks] [action] in [place]. [What is around it].
[Light and colours].
[Camera view and movement].
[Style].
```

**Do**

- Expand a short idea into a long description with an LLM; the repo ships a script for it.
- The open models read English only.
- Stay within about 220 tokens.
- For image-to-video, describe motion that can grow out of the picture.

**Avoid**

- Don't ask for camera cuts or scene changes in image-to-video.
- Don't write Chinese for the open models.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Open CogVideoX: one complete English description with actions in order.**

```text
An orange tabby cat sits on a sunny windowsill beside a small pot of basil. It watches a sparrow outside, lifts one paw and taps the glass twice; the sparrow hops back along the ledge. Warm morning light falls across the cat's whiskers and the white window frame. The camera holds a close view at the cat's eye level, then moves slightly closer. Realistic, soft colours.
```

**CogVideoX-3 on Zhipu's API accepts Chinese; keep it short and concrete.**

```text
雨天的石板小巷，一位老人撑着红伞慢慢走远，雨滴在水洼里荡开，镜头固定，电影感。
```

[Official guide ↗](https://github.com/zai-org/CogVideo#prompt-optimization) · [CogVideoX ↗](https://github.com/zai-org/CogVideo)

## Copy-ready prompts from official sources

### Butterfly garden with a fountain and a wooden chair

Layers a scene front to back: moving butterflies, a fountain behind, a still chair in the shade.

```text
A garden comes to life as a kaleidoscope of butterflies flutters amidst the blossoms, their delicate wings casting shadows on the petals below. In the background, a grand fountain cascades water with a gentle splendor, its rhythmic sound providing a soothing backdrop. Beneath the cool shade of a mature tree, a solitary wooden chair invites solitude and reflection, its smooth surface worn by the touch of countless visitors seeking a moment of tranquility in nature's embrace.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L5) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped.</sub>

### Astronaut shakes hands with an alien on Mars

Anchors one clear action, the handshake, then places the rocket and sky around it.

```text
A suited astronaut, with the red dust of Mars clinging to their boots, reaches out to shake hands with an alien being, their skin a shimmering blue, under the pink-tinged sky of the fourth planet. In the background, a sleek silver rocket, a beacon of human ingenuity, stands tall, its engines powered down, as the two representatives of different worlds exchange a historic greeting amidst the desolate beauty of the Martian landscape.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L9) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped.</sub>

### Elderly painter by the sea at sunset

Small wind-driven details (hair, shirt, steam) give a seated subject enough motion.

```text
An elderly gentleman, with a serene expression, sits at the water's edge, a steaming cup of tea by his side. He is engrossed in his artwork, brush in hand, as he renders an oil painting on a canvas that's propped up against a small, weathered table. The sea breeze whispers through his silver hair, gently billowing his loose-fitting white shirt, while the salty air adds an intangible element to his masterpiece in progress. The scene is one of tranquility and inspiration, with the artist's canvas capturing the vibrant hues of the setting sun reflecting off the tranquil sea.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L11) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped.</sub>

### Thoughtful face in purple bar light

A compact portrait formula: coloured key light, one micro-action, blurred background.

```text
In a dimly lit bar, purplish light bathes the face of a mature man, his eyes blinking thoughtfully as he ponders in close-up, the background artfully blurred to focus on his introspective expression, the ambiance of the bar a mere suggestion of shadows and soft lighting.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L13) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped.</sub>

### Golden retriever in sunglasses runs at the camera

Describes motion relative to the camera: the dog starts far away and grows larger as it runs in.

```text
A golden retriever, sporting sleek black sunglasses, with its lengthy fur flowing in the breeze, sprints playfully across a rooftop terrace, recently refreshed by a light rain. The scene unfolds from a distance, the dog's energetic bounds growing larger as it approaches the camera, its tail wagging with unrestrained joy, while droplets of water glisten on the concrete behind it. The overcast sky provides a dramatic backdrop, emphasizing the vibrant golden coat of the canine as it dashes towards the viewer.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L15) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped.</sub>

### Swans on a willow-lined lake

A calm nature shot built from gentle motion verbs: swaying branches, gliding swans, spreading ripples.

```text
On a brilliant sunny day, the lakeshore is lined with an array of willow trees, their slender branches swaying gently in the soft breeze. The tranquil surface of the lake reflects the clear blue sky, while several elegant swans glide gracefully through the still water, leaving behind delicate ripples that disturb the mirror-like quality of the lake. The scene is one of serene beauty, with the willows' greenery providing a picturesque frame for the peaceful avian visitors.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L17) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped.</sub>

### Mother rocking a baby in a dim nursery

Night-light glow and mobile shadows set the mood; lines about scent or a soothing voice will not show on screen.

```text
A Chinese mother, draped in a soft, pastel-colored robe, gently rocks back and forth in a cozy rocking chair positioned in the tranquil setting of a nursery. The dimly lit bedroom is adorned with whimsical mobiles dangling from the ceiling, casting shadows that dance on the walls. Her baby, swaddled in a delicate, patterned blanket, rests against her chest, the child's earlier cries now replaced by contented coos as the mother's soothing voice lulls the little one to sleep. The scent of lavender fills the air, adding to the serene atmosphere, while a warm, orange glow from a nearby nightlight illuminates the scene with a gentle hue, capturing a moment of tender love and comfort.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L19) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped.</sub>

### Toy ship sailing across a blue carpet

Turns an indoor object into an adventure by naming what the carpet stands in for.

```text
A detailed wooden toy ship with intricately carved masts and sails is seen gliding smoothly over a plush, blue carpet that mimics the waves of the sea. The ship's hull is painted a rich brown, with tiny windows. The carpet, soft and textured, provides a perfect backdrop, resembling an oceanic expanse. Surrounding the ship are various other toys and children's items, hinting at a playful environment. The scene captures the innocence and imagination of childhood, with the toy ship's journey symbolizing endless adventures in a whimsical, indoor setting.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L25) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped.</sub>

### Street artist spray-painting a bird

A short prompt that still fixes who, wearing what, where, holding what and doing what.

```text
A street artist, clad in a worn-out denim jacket and a colorful bandana, stands before a vast concrete wall in the heart, holding a can of spray paint, spray-painting a colorful bird on a mottled wall.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L29) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped.</sub>

<sub>Last updated 2026-12-22.</sub>
