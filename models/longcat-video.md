# LongCat-Video

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/longcat-video.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=longcat-video)

> Meituan's open 13.6B video model turns text or an image into video and keeps extending clips for minutes. Its Avatar checkpoints make a character talk or sing to audio you supply.

| | |
|---|---|
| **Latest** | Base + Avatar 1.6 |
| **Released** | 2026-11-15 |
| **Status** | Available |
| **By** | Meituan |
| **Where to use** | Open weights on Hugging Face and ModelScope; run the GitHub code yourself |
| **Pricing** | Free (MIT license) |
| **Clip length** | About 6 s per segment, chained up to about 5 min; Meituan says Avatar 1.6 passes 10 min |
| **Resolution** | 480p at 15 fps, refined to 720p at 30 fps; Avatar 480p or 720p |
| **Sound** | Base model silent; Avatar uses the speech or singing you supply |
| **Inputs** | Text only, Image to video, Video editing |

The base model (2025-10-25) makes picture only; talking or singing needs the separate Avatar checkpoints and your own audio. 1.6 is the avatar release (2026-11-15). The MIT license grants no rights to Meituan trademarks or patents.

## How to prompt LongCat-Video

**Formula**

```text
[Visual style, e.g. realistic footage]. [Subject: looks and clothes] [first action], then [next action].
[Background, weather, light]. [Shot size]; the camera [follows / pans / stays still].

Long video, one prompt per segment:
1: the full scene and the first action.
2 onward: [the same person] [the next action].

Avatar, with your audio:
[Person: hair, clothes] is speaking, [expression and gestures], in [place].
```

**Do**

- Write one detailed paragraph, in English or Chinese: visual style, the subject's looks, actions in order, background and light.
- Name the camera move and shot size (pan, tilt, zoom, close-up); the training captions included them.
- To move a long video on, give one prompt per segment: the first sets the scene, later ones only the next action.
- With a start image, a detailed prompt, a short one or even none will run.
- Avatar: say the person is talking, and describe looks, actions and setting; longer prompts hold up better.
- If an avatar keeps repeating a gesture, set --ref_img_index to 30.

**Avoid**

- Expecting sound from the base model.
- Tuning negative prompts for the 16-step fast mode; it ignores them.
- Packing many actions into one segment; each lasts only about 6 seconds.

[Official guide ↗](https://github.com/meituan-longcat/LongCat-Video) · [LongCat-Video ↗](https://meituan-longcat.github.io/LongCat-Video/)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Boy shares ice cream with a Labrador

Names the style first, then the child's details, the companion dog, one clear action and finally the light and background.

```text
In a realistic photography style, a white boy around seven or eight years old sits on a park bench, wearing a light blue T-shirt, denim shorts, and white sneakers. He holds an ice cream cone with vanilla and chocolate flavors, and beside him is a medium-sized golden Labrador. Smiling, the boy offers the ice cream to the dog, who eagerly licks it with its tongue. The sun is shining brightly, and the background features a green lawn and several tall trees, creating a warm and loving scene.
```

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/run_demo_text_to_video.py#L28) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Woman sips coffee by a café window

An image-to-video prompt that walks through one action chain in order: reach, lift, sip, put down, look out.

```text
A woman sits at a wooden table by the window in a cozy café. She reaches out with her right hand, picks up the white coffee cup from the saucer, and gently brings it to her lips to take a sip. After drinking, she places the cup back on the table and looks out the window, enjoying the peaceful atmosphere.
```

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/run_demo_image_to_video.py#L31) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Motorcycle ride between water and forest

A continuation prompt that keeps the motion steady (accelerating, centred between guardrails) and names the viewpoint.

```text
A person rides a motorcycle along a long, straight road that stretches between a body of water and a forested hillside. The rider steadily accelerates, keeping the motorcycle centered between the guardrails, while the scenery passes by on both sides. The video captures the journey from the rider’s perspective, emphasizing the sense of motion and adventure.
```

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/run_demo_video_continuation.py#L41) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Skateboarder carves a curve on mountain road

A long-video prompt that orders the action (stand, crouch, touch the road, turn, rise) and keeps one follow camera throughout.

```text
realistic filming style, a person wearing a dark helmet, a deep-colored jacket, blue jeans, and bright yellow shoes rides a skateboard along a winding mountain road. The skateboarder starts in a standing position, then gradually lowers into a crouch, extending one hand to touch the road surface while maintaining a low center of gravity to navigate a sharp curve. After completing the turn, the skateboarder rises back to a standing position and continues gliding forward. The background features lush green hills flanking both sides of the road, with distant snow-capped mountain peaks rising against a clear, bright blue sky. The camera follows closely from behind, smoothly tracking the skateboarder’s movements and capturing the dynamic scenery along the route. The scene is shot in natural daylight, highlighting the vivid outdoor environment and the skateboarder’s fluid actions.
```

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/run_demo_long_video.py#L27) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Interactive opener: slicing bread in a kitchen

The first segment of an interactive video sets the whole scene, including the milk and glass that later segments use.

```text
The kitchen is bright and airy, featuring white cabinets and a wooden countertop. A loaf of freshly baked bread rests on a cutting board, and a glass and a carton of milk are positioned nearby. A woman wearing a floral apron stands at the wooden countertop, skillfully slicing a golden-brown loaf of bread with a sharp knife. The bread is resting on a cutting board, and crumbs scatter around as she cuts.
```

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/run_demo_interactive_video.py#L28) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Singer in red jacket amid stage smoke

An audio-driven avatar prompt describes pose, wardrobe and atmosphere, while lip movement comes from the audio file.

```text
A western man stands on stage under dramatic lighting, holding a microphone close to their mouth. Wearing a vibrant red jacket with gold embroidery, the singer is speaking while smoke swirls around them, creating a dynamic and atmospheric scene.
```

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/assets/avatar/single_example_1.json#L2) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Two-person studio take with shared microphone

Opens with 'Static camera' and describes how two speakers face each other and move to the rhythm, suiting two-audio avatar generation.

```text
Static camera, In a professional recording studio, two people stand facing each other, both wearing large headphones. They are speaking clearly into a large condenser microphone suspended between them. They looked at each other affectionately and occasionally shook their heads according to the rhythm. The soundproofed walls and visible recording equipment create an atmosphere focused on capturing high-quality audio as they interact and communicate.
```

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/assets/avatar/multi_example_1.json#L2) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Anime yoga flow from downward dog

A model answer from LongCat's built-in prompt rewriter: style first, then a movement split into start, transition and finish.

```text
anime style, in a bright, white room with a large window, a woman in black athletic wear is on a black yoga mat. She starts in a downward-facing dog position, with her hands and feet on the mat, and her body forming an inverted V shape. She then begins to move her hands forward, maintaining the downward-facing dog position. As she continues to move her hands, she starts to lower her head towards the mat. Finally, she brings her head closer to the mat, completing the movement.
```

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/longcat_video/utils/prompt_enhancer.py#L62) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Sketched plane writes Happy Birthday in sky

A short image-to-video rewrite that names the non-photo style up front and puts the on-screen words in quotes.

```text
black line sketch style, an airplane flies through the sky, leaving a white trail from its tail that forms the words "Happy birthday."
```

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/longcat_video/utils/prompt_enhancer.py#L89) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (7)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Meituan_LongCat/status/1982083998852763838"><img src="https://pbs.twimg.com/amplify_video_thumb/1982076252665126912/img/4hbFcJRqr4aeVQ5J?format=webp&amp;name=small" alt="LongCat-Video launch: a four-minute night drive" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=meituan_longcat-763838">LongCat-Video launch: a four-minute night drive</a></b><br><sub>LongCat-Video Base · @Meituan_LongCat · 🔖 189</sub><br>From Meituan&#x27;s post open-sourcing LongCat-Video: one continuous take of more than four minutes drives forward through night traffic, past lit towers, trees and street lamps with the moon overhead. The post presents a 13.6B base model that handles text-to-video, image-to-video and video continuation.</td><td width="33%" valign="top"><a href="https://x.com/Meituan_LongCat/status/2000929976917615040"><img src="https://pbs.twimg.com/amplify_video_thumb/2000928312307408898/img/wmNuK1GZge7N-QwF?format=webp&amp;name=small" alt="LongCat avatar launch: singing, talking and selling" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=meituan_longcat-615040">LongCat avatar launch: singing, talking and selling</a></b><br><sub>LongCat-Video Avatar · @Meituan_LongCat · 🔖 167</sub><br>A night-time singer, a talk-show host and a kitchen presenter perform in turn, each under a caption naming a skill. Meituan used the reel to release LongCat-Video-Avatar, an audio-driven model aimed at long videos.</td><td width="33%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=linoy_tsaban-350157">Three caricature portraits trade lines about a cat</a></b><br><sub>LongCat-Video Avatar 1.6 · @linoy_tsaban · 🔖 18</sub><br>Three exaggerated portraits (a curly-haired man with a mustache, a cat-headed woman and a bald man with a giant white mustache) take turns speaking short lines about a missing cat while the others dim. The creator made the portraits with a Krea 2 LoRA and the voices with Drama 3, then animated them with LongCat-Video-Avatar 1.6.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=victormustar-412356">Sloth, woman and anglerfish speak from still images</a></b><br><sub>LongCat-Video Avatar 1.6 · @victormustar · 🔖 141</sub><br>A sloth in a velvet jacket, a young woman with braids and a fish-faced diver talk with matching mouth movements. The creator built a Hugging Face Space where LongCat Avatar 1.6 turns an image plus audio into a talking clip.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LatentSpacer/status/2123340773852615150"><img src="https://pbs.twimg.com/amplify_video_thumb/2123340637940445184/img/mtSuMOTpdasOT9TE?format=webp&amp;name=small" alt="Chimp radio host explains LongCat Avatar" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=latentspacer-615150">Chimp radio host explains LongCat Avatar</a></b><br><sub>LongCat-Video Avatar 1.6 · @LatentSpacer · 🔖 98</sub><br>A chimpanzee radio host in headphones runs a late-night call-in show about talking pictures, patching in two chimp callers while diagrams of the model&#x27;s inputs and chained segments appear beside him. The creator ported LongCat Video Avatar 1.6 to ComfyUI and drove the talking head from a start image, a prompt and speech.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=pu-pxj58kF4"><img src="https://i.ytimg.com/vi/pu-pxj58kF4/maxresdefault.jpg" alt="AI lounge singer performs a full song" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-pu-pxj58kf4">AI lounge singer performs a full song</a></b><br><sub>LongCat-Video Avatar 1.6 · @Donny M</sub><br>A blonde AI singer in glasses performs in a candle-lit lounge through a song of nearly five minutes, switching between leaning by a piano, sitting with a handheld mic and standing at a mic stand. The creator says LongCat Avatar 1.6 in Wan2GP built it from five stills and the isolated vocal, rendered in pieces joined at pauses, with candle flicker added afterwards.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/Meituan_LongCat/status/2059998123674452350"><img src="https://pbs.twimg.com/amplify_video_thumb/2059913450059681793/img/FYQT1zmZHA7H3UOk?format=webp&amp;name=small" alt="Kitten sulks when its owner gets home late" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=meituan_longcat-452350">Kitten sulks when its owner gets home late</a></b><br><sub>LongCat-Video Avatar 1.5 · @Meituan_LongCat · 🔖 2</sub><br>A fluffy orange kitten speaks to camera under a point-of-view caption about coming home late, then a card asks what you will do next. It is Meituan&#x27;s maker demo for LongCat-Video-Avatar 1.5.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
