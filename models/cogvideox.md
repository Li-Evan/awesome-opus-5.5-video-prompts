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

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Butterfly garden with a fountain and a wooden chair

Layers a scene front to back: moving butterflies, a fountain behind, a still chair in the shade.

```text
A garden comes to life as a kaleidoscope of butterflies flutters amidst the blossoms, their delicate wings casting shadows on the petals below. In the background, a grand fountain cascades water with a gentle splendor, its rhythmic sound providing a soothing backdrop. Beneath the cool shade of a mature tree, a solitary wooden chair invites solitude and reflection, its smooth surface worn by the touch of countless visitors seeking a moment of tranquility in nature's embrace.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L5) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/cf5953ea-96d3-48fd-9907-c4708752c714)</sub>

### Astronaut shakes hands with an alien on Mars

Anchors one clear action, the handshake, then places the rocket and sky around it.

```text
A suited astronaut, with the red dust of Mars clinging to their boots, reaches out to shake hands with an alien being, their skin a shimmering blue, under the pink-tinged sky of the fourth planet. In the background, a sleek silver rocket, a beacon of human ingenuity, stands tall, its engines powered down, as the two representatives of different worlds exchange a historic greeting amidst the desolate beauty of the Martian landscape.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L9) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/c182f606-8f8c-421d-b414-8487070fcfcb)</sub>

### Elderly painter by the sea at sunset

Small wind-driven details (hair, shirt, steam) give a seated subject enough motion.

```text
An elderly gentleman, with a serene expression, sits at the water's edge, a steaming cup of tea by his side. He is engrossed in his artwork, brush in hand, as he renders an oil painting on a canvas that's propped up against a small, weathered table. The sea breeze whispers through his silver hair, gently billowing his loose-fitting white shirt, while the salty air adds an intangible element to his masterpiece in progress. The scene is one of tranquility and inspiration, with the artist's canvas capturing the vibrant hues of the setting sun reflecting off the tranquil sea.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L11) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/7db2bbce-194d-434d-a605-350254b6c298)</sub>

### Thoughtful face in purple bar light

A compact portrait formula: coloured key light, one micro-action, blurred background.

```text
In a dimly lit bar, purplish light bathes the face of a mature man, his eyes blinking thoughtfully as he ponders in close-up, the background artfully blurred to focus on his introspective expression, the ambiance of the bar a mere suggestion of shadows and soft lighting.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L13) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/62b01046-8cab-44cc-bd45-4d965bb615ec)</sub>

### Golden retriever in sunglasses runs at the camera

Describes motion relative to the camera: the dog starts far away and grows larger as it runs in.

```text
A golden retriever, sporting sleek black sunglasses, with its lengthy fur flowing in the breeze, sprints playfully across a rooftop terrace, recently refreshed by a light rain. The scene unfolds from a distance, the dog's energetic bounds growing larger as it approaches the camera, its tail wagging with unrestrained joy, while droplets of water glisten on the concrete behind it. The overcast sky provides a dramatic backdrop, emphasizing the vibrant golden coat of the canine as it dashes towards the viewer.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L15) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/d78e552a-4b3f-4b81-ac3f-3898079554f6)</sub>

### Swans on a willow-lined lake

A calm nature shot built from gentle motion verbs: swaying branches, gliding swans, spreading ripples.

```text
On a brilliant sunny day, the lakeshore is lined with an array of willow trees, their slender branches swaying gently in the soft breeze. The tranquil surface of the lake reflects the clear blue sky, while several elegant swans glide gracefully through the still water, leaving behind delicate ripples that disturb the mirror-like quality of the lake. The scene is one of serene beauty, with the willows' greenery providing a picturesque frame for the peaceful avian visitors.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L17) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/30894f12-c741-44a2-9e6e-ddcacc231e5b)</sub>

### Mother rocking a baby in a dim nursery

Night-light glow and mobile shadows set the mood; lines about scent or a soothing voice will not show on screen.

```text
A Chinese mother, draped in a soft, pastel-colored robe, gently rocks back and forth in a cozy rocking chair positioned in the tranquil setting of a nursery. The dimly lit bedroom is adorned with whimsical mobiles dangling from the ceiling, casting shadows that dance on the walls. Her baby, swaddled in a delicate, patterned blanket, rests against her chest, the child's earlier cries now replaced by contented coos as the mother's soothing voice lulls the little one to sleep. The scent of lavender fills the air, adding to the serene atmosphere, while a warm, orange glow from a nearby nightlight illuminates the scene with a gentle hue, capturing a moment of tender love and comfort.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L19) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/926575ca-7150-435b-a0ff-4900a963297b)</sub>

### Toy ship sailing across a blue carpet

Turns an indoor object into an adventure by naming what the carpet stands in for.

```text
A detailed wooden toy ship with intricately carved masts and sails is seen gliding smoothly over a plush, blue carpet that mimics the waves of the sea. The ship's hull is painted a rich brown, with tiny windows. The carpet, soft and textured, provides a perfect backdrop, resembling an oceanic expanse. Surrounding the ship are various other toys and children's items, hinting at a playful environment. The scene captures the innocence and imagination of childhood, with the toy ship's journey symbolizing endless adventures in a whimsical, indoor setting.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L25) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/ea3af39a-3160-4999-90ec-2f7863c5b0e9)</sub>

### Street artist spray-painting a bird

A short prompt that still fixes who, wearing what, where, holding what and doing what.

```text
A street artist, clad in a worn-out denim jacket and a colorful bandana, stands before a vast concrete wall in the heart, holding a can of spray paint, spray-painting a colorful bird on a mottled wall.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L29) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/941d6661-6a8d-4a1b-b912-59606f0b2841)</sub>

### A boy runs home through a downpour

Builds a story beat from weather: the child's effort, the rain's motion and a warm house far back as the goal (the original mixes in Chinese words for lightning and thunder).

```text
A small boy, head bowed and determination etched on his face, sprints through the torrential downpour as闪电 crackles and 雷鸣 rumbles in the distance. The relentless rain pounds the ground, creating a chaotic dance of water droplets that mirror the Dramatic sky's anger. In the far background, the silhouette of a cozy home beckons, a faint beacon of safety and warmth amidst the fierce weather. The scene is one of perseverance and the unyielding spirit of a child braving the elements.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L7) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped.</sub>

### Astronaut on a peak under a cartoon sky

Mixes styles on purpose (a cartoon galaxy sky over an otherwise realistic scene) and names the accent colours.

```text
An astronaut stands triumphantly at the peak of a towering mountain. Panorama of rugged peaks and valleys. Very futuristic vibe and animated aesthetic. Highlights of purple and golden colors in the scene. The sky is looks like an animated/cartoonish dream of galaxies, nebulae, stars, planets, moons, but the remainder of the scene is mostly realistic.
```

<sub>[Hugging Face Diffusers CogVideoX examples](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/src/diffusers/pipelines/cogvideo/pipeline_cogvideox_fun_control.py#L63) · [Apache-2.0](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Twilight ocean waves with gulls overhead

A scenery prompt that layers motion (waves, glints, gulls) from the wide view down to close-up detail.

```text
A vast, shimmering ocean flows gracefully under a twilight sky, its waves undulating in a mesmerizing dance of blues and greens. The surface glints with the last rays of the setting sun, casting golden highlights that ripple across the water. Seagulls soar above, their cries blending with the gentle roar of the waves. The horizon stretches infinitely, where the ocean meets the sky in a seamless blend of hues. Close-ups reveal the intricate patterns of the waves, capturing the fluidity and dynamic beauty of the sea in motion.
```

<sub>[Hugging Face Diffusers CogVideoX examples](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/docs/source/en/training/cogvideox.md?plain=1#L243) · [Apache-2.0](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Beach woman caption grown from six words

The CogVideoX demo's example of expanding "a girl is on the beach": outfit and setting first, then Moments later, Then and Finally.

```text
A radiant woman stands on a deserted beach, arms outstretched, wearing a beige trench coat, white blouse, light blue jeans, and chic boots, against a backdrop of soft sky and sea. Moments later, she is seen mid-twirl, arms exuberant, with the lighting suggesting dawn or dusk. Then, she runs along the beach, her attire complemented by an off-white scarf and black ankle boots, the tranquil sea behind her. Finally, she holds a paper airplane, her pose reflecting joy and freedom, with the ocean's gentle waves and the sky's soft pastel hues enhancing the serene ambiance.
```

<sub>[CogVideo Gradio demo prompt-enhancer examples](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/inference/gradio_composite_demo/app.py#L189) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Vintage SUV kicking up dust on a mountain road

Fixes the camera behind the car first, then builds road, trees and sky around that view.

```text
The camera follows behind a white vintage SUV with a black roof rack as it speeds up a steep dirt road surrounded by pine trees on a steep mountain slope, dust kicks up from it’s tires, the sunlight shines on the SUV as it speeds along the dirt road, casting a warm glow over the scene. The dirt road curves gently into the distance, with no other cars or vehicles in sight. The trees on either side of the road are redwoods, with patches of greenery scattered throughout. The car is seen from the rear following the curve with ease, making it seem as if it is on a rugged drive through the rugged terrain. The dirt road itself is surrounded by steep hills and mountains, with a clear blue sky above with wispy clouds.
```

<sub>[CogVideoX-2b model card](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/README.md?code=true#L70) · [Apache-2.0](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/LICENSE) · Prompts copied unchanged from the CogVideoX-2b model card (a leading space in one caption is trimmed). Prompts already listed from the GitHub gallery are not repeated. © Zhipu AI, Apache-2.0. · [▶ Sample clip](https://github.com/user-attachments/assets/9de41efd-d4d1-4095-aeda-246dd834e91d)</sub>

### Close-up of a girl in a war-torn city

One sentence sets the ruined city; the rest goes to her face and eyes for an emotional close-up.

```text
In the haunting backdrop of a war-torn city, where ruins and crumbled walls tell a story of devastation, a poignant close-up frames a young girl. Her face is smudged with ash, a silent testament to the chaos around her. Her eyes glistening with a mix of sorrow and resilience, capturing the raw emotion of a world that has lost its innocence to the ravages of conflict.
```

<sub>[CogVideoX-2b model card](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/README.md?code=true#L82) · [Apache-2.0](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/LICENSE) · Prompts copied unchanged from the CogVideoX-2b model card (a leading space in one caption is trimmed). Prompts already listed from the GitHub gallery are not repeated. © Zhipu AI, Apache-2.0. · [▶ Sample clip](https://github.com/user-attachments/assets/938529c4-91ae-4f60-b96b-3c3947fa63cb)</sub>

### Panda playing guitar in a bamboo forest

Main character, small audience, light and background each get one clear sentence.

```text
A panda, dressed in a small, red jacket and a tiny hat, sits on a wooden stool in a serene bamboo forest. The panda's fluffy paws strum a miniature acoustic guitar, producing soft, melodic tunes. Nearby, a few other pandas gather, watching curiously and some clapping in rhythm. Sunlight filters through the tall bamboo, casting a gentle glow on the scene. The panda's face is expressive, showing concentration and joy as it plays. The background includes a small, flowing stream and vibrant green foliage, enhancing the peaceful and magical atmosphere of this unique musical performance.
```

<sub>[CogVideoX-2b model card](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/README.md?code=true#L222) · [Apache-2.0](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/LICENSE) · Prompts copied unchanged from the CogVideoX-2b model card (a leading space in one caption is trimmed). Prompts already listed from the GitHub gallery are not repeated. © Zhipu AI, Apache-2.0.</sub>

## Community cases (3)

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/Kijaidesign/status/1857450536091484527"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1857450163788206081/pu/img/hsdPDhqefk7bcmA3?format=webp&amp;name=small" alt="Camera Orbits a Painted Autumn Cabin From One Image" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kijaidesign-484527">Camera Orbits a Painted Autumn Cabin From One Image</a></b><br><sub>CogVideoX 1.5 · @Kijaidesign · 🔖 178</sub><br>A single picture of a riverside cabin in golden woods becomes an eight-second vertical orbit. Made with CogVideoX 1.5 image-to-video plus the DimensionX orbit LoRA, starting from an older Lumina-generated image.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/RisingSayak/status/1884916047779893398"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1884914947278417920/pu/img/5UE-EMnHyd4gq5ar?format=webp&amp;name=small" alt="Fine-tuned effects crush, crumble and slice objects" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=risingsayak-893398">Fine-tuned effects crush, crumble and slice objects</a></b><br><sub>CogVideoX · @RisingSayak · 🔖 57</sub><br>A grid of short clips from CogVideoX fine-tunes trained on small datasets: a press crushes a burger, a knife reveals cake inside a red cup, and other objects crumble or burst.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ingi_erlingsson/status/1881751662135746954"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1881748995384430592/pu/img/Yz8XCDZmK5AY5wiv?format=webp&amp;name=small" alt="Rough mockup edits become live-action motion" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ingi_erlingsson-746954">Rough mockup edits become live-action motion</a></b><br><sub>CogVideoX · @ingi_erlingsson · 🔖 33</sub><br>Side-by-side tests pair crude mockup edits, such as a moving hand, a tumbling car and a smiley ball on water, with the realistic video NoiseWarp and CogVideoX make from them in ComfyUI.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
