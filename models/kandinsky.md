# Kandinsky Video

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/kandinsky.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=kandinsky)

> MIT-licensed models that make 5-second clips with speech, lip-sync and sound from text or images. The 3B Lite version runs on a 16 GB card.

| | |
|---|---|
| **Latest** | 6.0 |
| **Released** | 2026-10-06 |
| **Status** | Available |
| **By** | Kandinsky Lab |
| **Where to use** | Open code and weights (MIT); Diffusers, ComfyUI, Hugging Face demo |
| **Pricing** | Free |
| **Clip length** | 5 s |
| **Resolution** | 480x864, upscalable to 1080p |
| **Sound** | Speech with lip-sync, SFX, music |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

Kandinsky 6.5 (announced November 26, 2026) is on the Kandinsky site and API with longer 2K clips, but its weights are not open. There is no separate prompt guide; the format here follows the repo's prompt rewriter.

## How to prompt Kandinsky Video

**Formula**

```text
[Shot size] of [subject and appearance] in [place]. The camera [is static / slowly pushes in].
[Action, then next action, within 5 seconds]. [Speaker] says, <S>[exact words]<E>
[Light and visual style].
<AUDCAP>[One sentence: effects, ambience, music].<ENDAUDCAP>
```

**Do**

- Aim for 180-300 words in one paragraph: shot size, looks, actions in order, light.
- Use exactly one camera sentence, such as 'The camera is static.'
- Speech goes as speaker, verb, then &lt;S>exact words&lt;E>.
- Keep every sound in the closing AUDCAP sentence, not in the scene text.
- Use quotes only for text that should appear on screen.

**Avoid**

- Don't write 'mood', 'feeling' or 'atmosphere'; describe what is seen.
- Don't add quality tags like '4K, masterpiece'.
- Don't pack in more action than fits in 5 seconds.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Text-to-video with sound, in the format of the repo's prompt rewriter.**

```text
Medium close-up of a middle-aged baker with a short grey beard and a flour-dusted brown apron over a navy shirt, standing at a wooden counter in a small bakery before sunrise. The camera is static. Behind him, racks of round loaves cool under a brass lamp, and a window shows a pale blue street. His rolled sleeves show forearms dusted with flour, and a few crumbs dot the counter beside a wooden scale. He lifts a crusty sourdough loaf with both hands, turns it so the scored top faces the lens, then taps the underside twice with his knuckle and raises his eyebrows. He leans slightly toward the lens and says, <S>Hear that? It's ready.<E> He sets the loaf on a linen cloth, brushes flour off his fingers and gives a small nod, keeping his eyes on the bread. Steam drifts from a loaf on the nearest rack. Warm lamplight falls from the left across his face and the crust, with cool morning light from the window on the right; natural documentary style with true-to-life colours.
<AUDCAP>Two hollow taps on crust, a low oven fan and a few birds outside the window.<ENDAUDCAP>
```

**Image-to-video: the picture already shows who and where, so write only what changes.**

```text
The girl in the picture pinches one end of her red ribbon and pulls it loose, letting her hair fall over her shoulders. The camera slowly pushes in. She smiles and says, <S>Finally.<E>
<AUDCAP>A light breeze and distant wind chimes.<ENDAUDCAP>
```

[Kandinsky Video ↗](https://kandinskylab.ai/en/models/)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Astronaut gallops a black horse at golden hour

The prompt fed into the workflow's prompt-expansion node: costume and subject, motion details, low angle, sky colours, then style words.

```text
A heroic astronaut in a sleek, futuristic white-and-silver space suit with reflective visor down, galloping on a majestic black stallion through rugged, snow-capped mountain peaks at golden hour. The horse’s mane flows wildly as it leaps over a rocky ridge, kicking up dust, while the astronaut grips the reins tightly, their suit subtly illuminated by the warm glow of the setting sun. Dramatic low-angle shot, with vast misty valleys below and a sky shifting from deep orange to twilight purple. Cinematic lighting, hyper-detailed, with a sense of epic adventure and sci-fi wonder.
```

<sub>[Kandinsky 5 ComfyUI workflow](https://github.com/kandinskylab/kandinsky-5/blob/3a74261b957df0446c1969c5cedf8bbb07969ac2/comfyui/kandinsky5_lite_T2V.json#L268) · [MIT](https://github.com/kandinskylab/kandinsky-5/blob/3a74261b957df0446c1969c5cedf8bbb07969ac2/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Stone samurai calls down lightning over a neon city

Visual description first, then an 'Audio:' clause listing every sound and an explicit no-dialogue, no-text rule.

```text
cinematic shot: a giant stone samurai on a stormy cliff above a neon city opens glowing golden eyes and raises a katana. Blue lightning strikes the blade, creating a massive shockwave through the clouds. The camera rapidly pulls back from a low angle. Photorealistic, epic scale, dark blue and gold lighting, rain, sparks, volumetric lightning, blockbuster quality. Audio: heavy rain, deep thunder, metallic sword hum, rising brass and choir, electrical crackle, perfectly synchronized lightning impact, sub-bass shockwave. No dialogue, text, or logos.
```

<sub>[Kandinsky 6.0 examples](https://huggingface.co/kandinskylab/FastKandinsky-6.0-Pro-NVPF4-QAD/blob/4b242f55cf823b25c5812d70fd9a36c6d445e318/README.md?code=true#L66) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · Prompts copied unchanged. 001-002 come from the Hugging Face model cards (also marked MIT), 003-006 from the GitHub repository. 002 is a Python string split over several lines in the card's sample code, joined here.</sub>

### Red dragon wakes on a pile of gold

Image-to-video prompt that says what happens next in the picture, with a slow push-in and matching sounds.

```text
cinematic shot: a red dragon wakes on a mound of gold coins in a sunlit cave, slowly unfolds its wings and lowers its head toward the glowing stream below. Coins slide and clink down the pile as the dragon shifts its weight. The camera slowly pushes in toward the dragon's eyes. Photorealistic, fantasy, warm golden light, drifting dust motes, lush cave flowers. Audio: deep rumbling breath, leathery wing flaps, clinking coins, trickling water, distant echoing roar. No dialogue, text, or logos.
```

<sub>[Kandinsky 6.0 examples](https://huggingface.co/kandinskylab/Kandinsky-6.0-Pro-distill-5s-Diffusers/blob/80d5e6c7f646c5f512b684e2da0765618d805894/README.md?code=true#L94) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · Prompts copied unchanged. 001-002 come from the Hugging Face model cards (also marked MIT), 003-006 from the GitHub repository. 002 is a Python string split over several lines in the card's sample code, joined here.</sub>

### Two scarlet macaws preening in a rainforest

The workflow pairs it with a separate audio caption: "loud macaw squawks, rustling feathers and leaves, lively rainforest ambience with distant birdsong and insects".

```text
Two scarlet macaws with brilliant red, yellow and blue feathers perch on a mossy branch in a lush tropical rainforest. One spreads its wings wide and flaps them, then both turn their heads and gently preen each other. Bright sunlight streams through the dense green canopy, lighting up the saturated plumage and the glistening wet leaves, while vivid orange and magenta tropical flowers bloom around the branch. Vibrant colors, sharp detail, cinematic nature documentary shot with shallow depth of field.
```

<sub>[Kandinsky 6.0 examples](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/comfyui/example_workflows/Kandinsky%206.0%20Text%20to%20Video%2BAudio.json#L107) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · Prompts copied unchanged. 001-002 come from the Hugging Face model cards (also marked MIT), 003-006 from the GitHub repository. 002 is a Python string split over several lines in the card's sample code, joined here.</sub>

### Woman says one line, then turns to the window

Spoken words go in &lt;S>…&lt;E>; the paired audio caption reads "A clear, natural female voice. Quiet indoor ambience, no music."

```text
A cinematic close-up of a young adult woman in soft daylight. She looks into the camera and clearly says <S>Look there!<E>, her lips moving naturally with the words. After finishing the line, she smoothly turns her head to look toward the window beside her. Her hair moves naturally with the turn. She finishes with a warm smile, looking out of the window. Clearly visible, relaxed movement. Static camera, continuous shot.
```

<sub>[Kandinsky 6.0 examples](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/comfyui/example_workflows/Kandinsky%206.0%20Image%20to%20Video%2BAudio.json#L107) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · Prompts copied unchanged. 001-002 come from the Hugging Face model cards (also marked MIT), 003-006 from the GitHub repository. 002 is a Python string split over several lines in the card's sample code, joined here.</sub>

### Cat turns to the camera and says hello

The smallest talking-shot template: an action chain, then the spoken word wrapped in &lt;S>…&lt;E>.

```text
A cat is lying on a mat, turns toward the camera, opens its mouth and says <S>Hello<E>
```

<sub>[Kandinsky 6.0 examples](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/README.md?plain=1#L65) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · Prompts copied unchanged. 001-002 come from the Hugging Face model cards (also marked MIT), 003-006 from the GitHub repository. 002 is a Python string split over several lines in the card's sample code, joined here.</sub>

### Walking to the doorway between two frames

With first and last frames supplied, the prompt only needs to name the movement that connects them.

```text
The person walks toward the doorway.
```

<sub>[Kandinsky 6.0 examples](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/docs/generation_modes.md?plain=1#L86) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · Prompts copied unchanged. 001-002 come from the Hugging Face model cards (also marked MIT), 003-006 from the GitHub repository. 002 is a Python string split over several lines in the card's sample code, joined here.</sub>

### Cat lifeguard in sunglasses at the pool

A comic one-liner built from an animal, an accessory and a job.

```text
A cat wearing sunglasses and working as a lifeguard at a pool.
```

<sub>[KandinskyVideo repository README](https://github.com/ai-forever/KandinskyVideo/blob/914eac1e5bd87c31eec8d2205199bf54b790e0f1/README.md?plain=1#L46) · [Apache-2.0](https://github.com/ai-forever/KandinskyVideo/blob/914eac1e5bd87c31eec8d2205199bf54b790e0f1/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (5)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kandinskylab_ai-055345">Kandinsky 6.0 launch reel with synced sound</a></b><br><sub>Kandinsky Video 6.0 · @kandinskylab_ai · 🔖 34</sub><br>A vertical montage runs through a news reporter with a UFO and dinosaurs behind, a hedgehog getting a haircut, a mouse dancing before cats, a pug drummer with a poodle singer, a toy-brick builder and a desert selfie run, ending on a Kandinsky 6.0 Video title. Kandinsky Lab posted it to announce the open-source 3B Lite and 29B Pro models, which generate video with synchronized audio.</td><td width="33%" valign="top"><a href="https://x.com/kandinskylab_ai/status/1990186903921184940"><img src="https://pbs.twimg.com/amplify_video_thumb/1990186571635544064/img/mZtRa2R1a6orCVD_?format=webp&amp;name=small" alt="Crystal horse figurine turns on a white stand" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kandinskylab_ai-184940">Crystal horse figurine turns on a white stand</a></b><br><sub>Kandinsky Video 5.0 Lite · @kandinskylab_ai · 🔖 1</sub><br>A faceted crystal horse figurine turns on a white stand in the clip shown here. Kandinsky Lab posted it with a second, lava-fountain clip as two 5-second demos of its Kandinsky 5.0 Video Lite image-to-video model.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kandinskylab_ai-276088">Desert bike ride and folk dress in Kandinsky reel</a></b><br><sub>Kandinsky Video 5.0 Pro · @kandinskylab_ai · 🔖 5</sub><br>A desert mountain-bike ride, a smiling woman in folk dress and other clips alternate with cards about physics and prompt understanding. Kandinsky Lab released the reel while open-sourcing the 19B model, which makes 10-second HD video from text or images.</td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=9YiXoYVuCGA"><img src="https://i.ytimg.com/vi/9YiXoYVuCGA/maxresdefault.jpg" alt="Anime rain walk: Kandinsky 6.0 Pro comparison" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-9yixoyvucga">Anime rain walk: Kandinsky 6.0 Pro comparison</a></b><br><sub>Kandinsky Video 6.0 Pro · @momus</sub><br>Three models animate the same opening frames: a girl in a yellow raincoat climbing rainy stone steps, looking up into the rain and setting a potted seedling on a windowsill. Wan 2.2, Kandinsky 6.0 Pro and MiniMax H3 play in turn and then side by side, each labeled on screen. Creator momus says similar prompts were used for all three.</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=zshO2oy_s1w"><img src="https://i.ytimg.com/vi/zshO2oy_s1w/maxresdefault.jpg" alt="Moon rover story across four open models" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-zsho2oy_s1w">Moon rover story across four open models</a></b><br><sub>Kandinsky Video 6.0 Lite · @Applied AI Notes</sub><br>A 2x2 split shows an astronaut driving a glowing rover across the moon, stopping beside a rocket and climbing out, with Kandinsky 6.0 Lite in the bottom-right panel. Applied AI Notes says each model continued the next scene from its own last frame, with all clips matched at 720p and no audio.</td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
