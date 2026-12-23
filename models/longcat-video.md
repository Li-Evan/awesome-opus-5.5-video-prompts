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

## Community cases (4)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Meituan_LongCat/status/1982083998852763838"><img src="https://pbs.twimg.com/amplify_video_thumb/1982076252665126912/img/4hbFcJRqr4aeVQ5J?format=webp&amp;name=small" alt="LongCat-Video launch: minutes-long continuous shots" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=meituan_longcat-763838">LongCat-Video launch: minutes-long continuous shots</a></b><br><sub>LongCat-Video Base · @Meituan_LongCat · 🔖 189</sub><br>Meituan&#x27;s open-sourcing post pairs two takes of over four minutes, a night drive through city traffic and a ballerina dancing in a gilded opera house, with short clips of robot hands at a desk and a girl in a yellow coat flying over a beach in three styles. It presents a 13.6B base model that handles text-to-video, image-to-video and video continuation.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=linoy_tsaban-350157">Three caricature portraits trade lines about a cat</a></b><br><sub>LongCat-Video Avatar 1.6 · @linoy_tsaban · 🔖 18</sub><br>Three exaggerated portraits (a curly-haired man with a mustache, a cat-headed woman and a bald man with a giant white mustache) take turns speaking short lines about a missing cat while the others dim. The creator made the portraits with a Krea 2 LoRA and the voices with Drama 3, then animated them with LongCat-Video-Avatar 1.6.</td><td width="33%"></td><td width="33%"></td>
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

<sub>Last updated 2026-12-22.</sub>
