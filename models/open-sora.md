# Open-Sora

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/open-sora.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=open-sora)

> An open 11B model for text-to-video and image-to-video, released with its training code. No new model has come out since March 2025.

| | |
|---|---|
| **Latest** | 2.0 |
| **Released** | 2025-03-12 |
| **Status** | Available |
| **By** | HPC-AI Tech |
| **Where to use** | Open code and weights (Apache 2.0); self-host |
| **Pricing** | Free |
| **Clip length** | About 5 s |
| **Resolution** | 256px or 768px |
| **Sound** | None |
| **Inputs** | Text only, Image to video, Video editing |

## How to prompt Open-Sora

**Formula**

```text
[Subject and appearance] [action] in [setting].
[Camera angle and movement].
[Light, colours and mood].
```

**Do**

- For image-to-video, use --cond_type i2v_head with --ref; the model is tuned for it.
- For better text-to-video, use the text-to-image-to-video (t2i2v) config.
- Set --motion-score (default 4) to control how much moves.
- Add --refine-prompt True to have ChatGPT expand a short prompt (needs an OpenAI key).
- Write full descriptive sentences rather than keyword lists (general practice).

**Avoid**

- Don't expect sound.
- Don't expect clips much longer than 5 seconds.

### Syntax examples

Written for this list to show the syntax; results will vary.

**One detailed paragraph: subject, action, camera, then light and colour.**

```text
A lone cyclist in a yellow raincoat rides along a wet coastal road at dawn; spray rises from the rear wheel and gulls lift off the guardrail. The camera tracks beside her at hub height, then rises slowly to show the grey sea. Soft overcast light, muted blues with one warm yellow accent.
```

**Image-to-video (i2v_head): the picture sets the scene, so write the motion.**

```text
The paper boat drifts slowly toward the camera, turning in the current, and small ripples spread behind it.
```

[Official guide ↗](https://github.com/hpcaitech/Open-Sora#motion-score) · [Open-Sora ↗](https://github.com/hpcaitech/Open-Sora)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Melancholic cyberpunk close-up at a carnival

Puts mood, body language, background and a subtle pan or zoom into one upper-body shot.

```text
Imagine a cyberpunk close-up shot capturing the upper body of a character with an melancholic demeanor. The subject is gesturing with one hand while shaking the head, showcasing natural body language. The background features a vibrant carnival, complementing the character's pose. The lighting is dim and moody, emphasizing the contours of their face and upper body. The camera subtly pans or zooms, drawing attention to the harmony between expression, posture, and setting.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L2) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

### Red sports car on a mountain road

Car-ad recipe: subject and speed, reflective highlights, a camera pan, then mood and golden light.

```text
A sleek red sports car speeds through a winding mountain road, its engine roaring against the backdrop of towering snow-capped peaks. The sunlight glints off the polished surface, creating dazzling reflections. The camera pans to capture the lush greenery surrounding the road. The atmosphere is exhilarating, with a cinematic style emphasizing speed and adventure. The lighting is golden, suggesting early morning or late afternoon.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L3) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

### Chicks huddled under a heat lamp

Tiny behaviours and textures (peeping, nudging, straw) carry a close-up animal clip.

```text
A group of fluffy baby chicks huddle together under a heat lamp in a rustic barn. Their soft peeping fills the air as they nudge each other for warmth. The wooden floor beneath them is strewn with straw, and the gentle light creates a cozy, heartwarming atmosphere. The video captures their tiny, detailed movements in a close-up, realistic style.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L4) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

### Black-and-white pianist in an empty theatre

Sets the film look first, then contrasts the lit piano with the decaying room.

```text
A black-and-white film of a pianist playing in an empty theater. His fingers move deftly across the keys, the music echoing in the large, empty hall. Dust motes float in the air, caught in the faint light streaming through the high windows. The grand piano gleams under the spotlight, contrasting with the decaying seats and peeling walls. The atmosphere is haunting and nostalgic.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L5) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

### Glowing steam wave hits a stone wall

A one-line effects element: one material, one impact, one way it dissipates.

```text
A wave of glowing steam crashes into a stone wall, the vapor hissing and swirling as it dissipates.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L6) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

### Tomato surfing a ranch-dressing waterfall

Absurd food comedy: name the board and the terrain, then ask for exaggerated moves in 3D style.

```text
A tomato surfing on a piece of lettuce down a waterfall of ranch dressing, with exaggerated surfing moves and creamy wave effects to highlight the 3D animated fun.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L7) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

### Panda playing violin on a city bench

A performer plus a reacting crowd gives the clip a focal point and background life.

```text
A cheerful panda on a bustling city street, casually playing a violin while sitting on a bench. People passing by stop to enjoy the impromptu performance, and a group of children dance around, clapping their hands to the upbeat tempo. The panda’s paws move swiftly, creating a lively tune that brings a sense of joy and energy to the urban scene.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L8) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

### Crystal city on an alien mountainside

World-building in three sentences: structure, moving light, and where the glow comes from.

```text
A shimmering, crystalline city built into the side of a massive mountain on a distant planet. Waterfalls of liquid light cascade down the cliffs, with hovering bridges connecting the structures. The entire city glows as it absorbs energy from the planet’s core.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L9) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

### Pig splashing in a farm mud pond

Image-to-video prompt that restates the frame, then adds splashes and ripples for motion.

```text
A plump pig wallows in a muddy pond on a rustic farm, its pink snout poking out as it snorts contentedly. The camera captures the pig's playful splashes, sending ripples through the water under the midday sun. Wooden fences and a red barn stand in the background, framed by rolling green hills. The pig's muddy coat glistens in the sunlight, showcasing the simple pleasures of its carefree life.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/i2v.csv?plain=1#L2) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

### Hot air balloons over snowy mountain roads

A caption-style prompt organised by distance: balloons in the sky, snow below, a road with tiny cars for scale, then overall style and light.

```text
A vibrant scene of a snowy mountain landscape. The sky is filled with a multitude of colorful hot air balloons, each floating at different heights, creating a dynamic and lively atmosphere. The balloons are scattered across the sky, some closer to the viewer, others further away, adding depth to the scene.  Below, the mountainous terrain is blanketed in a thick layer of snow, with a few patches of bare earth visible here and there. The snow-covered mountains provide a stark contrast to the colorful balloons, enhancing the visual appeal of the scene.  In the foreground, a few cars can be seen driving along a winding road that cuts through the mountains. The cars are small compared to the vastness of the landscape, emphasizing the grandeur of the surroundings.  The overall style of the video is a mix of adventure and tranquility, with the hot air balloons adding a touch of whimsy to the otherwise serene mountain landscape. The video is likely shot during the day, as the lighting is bright and even, casting soft shadows on the snow-covered mountains.
```

<sub>[Open-Sora v1.2 sample prompts](https://github.com/hpcaitech/Open-Sora/blob/17cce908b22283acc3c946816c81f46dd442a453/assets/texts/t2v_samples.txt?plain=1#L3) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/17cce908b22283acc3c946816c81f46dd442a453/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Forest lake time-lapse from day to night

Describes a time-lapse as three successive frames while keeping the lake and forest as a constant backdrop.

```text
A serene night scene in a forested area. The first frame shows a tranquil lake reflecting the star-filled sky above. The second frame reveals a beautiful sunset, casting a warm glow over the landscape. The third frame showcases the night sky, filled with stars and a vibrant Milky Way galaxy. The video is a time-lapse, capturing the transition from day to night, with the lake and forest serving as a constant backdrop. The style of the video is naturalistic, emphasizing the beauty of the night sky and the peacefulness of the forest.
```

<sub>[Open-Sora v1.2 sample prompts](https://github.com/hpcaitech/Open-Sora/blob/17cce908b22283acc3c946816c81f46dd442a453/assets/texts/t2v_samples.txt?plain=1#L10) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/17cce908b22283acc3c946816c81f46dd442a453/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Wizard appears in a flash of lightning

One sentence with a trigger, an appearance and one moving detail is enough for a short fantasy beat.

```text
In a flash of lightning, a wizard appeared from thin air, his long robes billowing in the wind
```

<sub>[Open-Sora v1.2 sample prompts](https://github.com/hpcaitech/Open-Sora/blob/17cce908b22283acc3c946816c81f46dd442a453/assets/texts/t2v_short.txt?plain=1#L15) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/17cce908b22283acc3c946816c81f46dd442a453/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### One car, eight worlds with prompt switching

Prompt switching with |segment| markers: the car is repeated word for word while only the setting changes, ending in space (the command also passes a reference clip).

```text
|0|a white jeep equipped with a roof rack driving on a dirt road in a coniferous forest.|2|a white jeep equipped with a roof rack driving on a dirt road in the desert.|4|a white jeep equipped with a roof rack driving on a dirt road in a mountain.|6|A white jeep equipped with a roof rack driving on a dirt road in a city.|8|a white jeep equipped with a roof rack driving on a dirt road on the surface of a river.|10|a white jeep equipped with a roof rack driving on a dirt road under the lake.|12|a white jeep equipped with a roof rack flying into the sky.|14|a white jeep equipped with a roof rack driving in the universe. Earth is the background.
```

<sub>[Open-Sora v1.2 sample prompts](https://github.com/hpcaitech/Open-Sora/blob/17cce908b22283acc3c946816c81f46dd442a453/docs/commands.md?plain=1#L80) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/17cce908b22283acc3c946816c81f46dd442a453/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (2)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yangyou1991-877195">Open-Sora 1.2 reel: wildlife, portraits, neon city</a></b><br><sub>Open-Sora 1.2 · @YangYou1991 · 🔖 12</sub><br>A watermarked demo montage moves from a sunset lake and red sea cliffs to animals, period portraits, a 3D-style curly-haired girl, a neon city, ruined towers and an armored figure in a forest. Title cards call out any aspect ratio, 720p and stable portraits, then end on the GitHub link.</td><td width="33%" valign="top"><a href="https://x.com/HPCAITech/status/1769905493684961788"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1769904895745052672/pu/img/FXmpyh-xjHti8Hjg?format=webp&amp;name=small" alt="Prompt cards reveal Open-Sora 1.0 landscape clips" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hpcaitech-961788">Prompt cards reveal Open-Sora 1.0 landscape clips</a></b><br><sub>Open-Sora 1.0 · @HPCAITech · 🔖 3</sub><br>Title cards type out prompts and then show the results: a rocky coast from above, a waterfall, hot air balloons over a snowy valley, sunflowers, a starry lake and night traffic. HPC-AI Tech posted it as Open-Sora&#x27;s generation results, with the model weights offered on GitHub.</td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
