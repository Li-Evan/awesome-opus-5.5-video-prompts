# HyperFlow H3

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/hyperflow.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=hyperflow)

> Video Rebirth's 4–8 step speed-up of MiniMax H3 with INT8 and GGUF weights. It makes 5–15 s clips with stereo sound from text, frames or up to 12 references.

| | |
|---|---|
| **Latest** | Flash |
| **Released** | 2026-11 |
| **Status** | Available |
| **By** | Video Rebirth |
| **Where to use** | Open weights on Hugging Face; ComfyUI |
| **Pricing** | Free weights; self-host |
| **Clip length** | 5.2–15 s |
| **Resolution** | 1344×768 by default, 24 fps |
| **Sound** | 32 kHz stereo |
| **Inputs** | Text only, Image to video, Multiple references |

Uses the MiniMax H3 license: the EU, UK, South Korea and US need MiniMax's approval, and products must show "MiniMax H3". Runs on 24 GB GPUs; not an official MiniMax product.

## How to prompt HyperFlow H3

**Formula**

```text
[Subject] [action] in [setting]. Camera: [movement]. Sound: [dialogue, effects, ambience].
```

**Do**

- Put subject, action, setting, camera and sound in one prompt.
- Name references in order: <Picture 1>, <Video 1>, &lt;Audio 1>.
- Use 4 steps for speed, 6 (default) for balance, 8 for quality.

**Avoid**

- Negative prompts; the model runs without CFG.
- Audio references without at least one image or video reference.

[Official guide ↗](https://huggingface.co/VideoRebirthAI/hyperflow-h3-flash#prompts) · [HyperFlow H3 ↗](https://huggingface.co/VideoRebirthAI/hyperflow-h3-flash)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Chef slides ramen as rain taps the window

One action and one sound in two clauses is enough to get matching audio from an audio-video model.

```text
A chef slides a steaming bowl of ramen across a wooden counter; rain taps on the window.
```

<sub>[HyperFlow-H3-Flash repository](https://github.com/Video-Rebirth/hyperflow-h3-flash/blob/dc67ea77de7795a570a41f98dc97e48f66a5828b/README.md?plain=1#L92) · [Apache-2.0](https://github.com/Video-Rebirth/hyperflow-h3-flash/blob/dc67ea77de7795a570a41f98dc97e48f66a5828b/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (7)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/video_rebirth/status/2118729708988969078"><img src="https://pbs.twimg.com/amplify_video_thumb/2118729547126616064/img/RB74bUo6ImtMmYNR?format=webp&amp;name=small" alt="Mid-air dancers, gilded hall and singer in HyperFlow reel" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=video_rebirth-969078">Mid-air dancers, gilded hall and singer in HyperFlow reel</a></b><br><sub>HyperFlow H3 Flash · @video_rebirth · 🔖 544</sub><br>Two dancers reach for each other mid-air against a pink sky, an elegant group crosses a gilded hall and a man sings into a microphone. Video Rebirth shared it while open-sourcing a 6-step, 14B version of its MiniMax H3-based model.</td><td width="33%" valign="top"><a href="https://x.com/video_rebirth/status/2101009602943098907"><img src="https://pbs.twimg.com/amplify_video_thumb/2101007001371484160/img/ur_bEsYRJKpFMnA-?format=webp&amp;name=small" alt="HyperFlow open-source reel of stunts and masquerade" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=video_rebirth-098907">HyperFlow open-source reel of stunts and masquerade</a></b><br><sub>HyperFlow H3 · @video_rebirth · 🔖 514</sub><br>A figure crouches on a crane above a night city, an anime fighter takes on a giant brute and a masked woman poses at a ball, under captions about camera control and identity. Video Rebirth released the reel when open-sourcing H3 HyperFlow, built on MiniMax H3.</td><td width="33%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/video_rebirth/status/2114331341806592422"><img src="https://pbs.twimg.com/amplify_video_thumb/2114330231914070016/img/-id25l5Nwnn0QNQW?format=webp&amp;name=small" alt="Agent loop directs an endless Alice adventure" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=video_rebirth-592422">Agent loop directs an endless Alice adventure</a></b><br><sub>HyperFlow H3 Infinity · @video_rebirth · 🔖 386</sub><br>A girl in a blue dress drifts toward a glowing portal, sits inside a giant gear and climbs stairs to a garden on a cloud. HyperFlow Infinity makes each shot, reviews it and updates memory before directing the next; the full film lasts 60 minutes.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=video_rebirth-801098">Noir bar scene with a single red dress</a></b><br><sub>HyperFlow H3 · @video_rebirth · 🔖 13</sub><br>Rain runs down a bar window, a man in a fedora lights a cigarette and a woman in a red dress enters as the only color in a black-and-white world. Video Rebirth shared it as a maker demo when HyperFlow went open source.</td><td width="33%" valign="top"><a href="https://x.com/DeepForest_Inc/status/2118808820013244894"><img src="https://pbs.twimg.com/amplify_video_thumb/2118802491894902786/img/cIkQSCq21HtSPRF2?format=webp&amp;name=small" alt="Rainy boutique shot: 25 steps versus 6" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=deepforest_inc-244894">Rainy boutique shot: 25 steps versus 6</a></b><br><sub>HyperFlow H3 Flash · @DeepForest_Inc · 🔖 486</sub><br>A woman under a clear umbrella turns at a lit boutique window, MiniMax-H3 Base on the left and HyperFlow H3 Flash on the right. On an RTX 5090 the creator timed the 5-second clips at 540 and 115 seconds.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/comfyui/comments/1y0antl/hyperflow_h3_flash_faster_generation_with_6gb_of/"><img src="https://external-preview.redd.it/YWpzbXdpMnl2azJpMYhC5_PCcLYcls9kZMfjXATEdoxu-FNOPuPNytlnmOqG.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=17b2781d20b6e902fcbe226c8ac64f10ba2ec9f7" alt="Viking beach and harbour ride on 6GB VRAM" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=cgpixel23-1y0antl">Viking beach and harbour ride on 6GB VRAM</a></b><br><sub>HyperFlow H3 Flash · u/cgpixel23 · ♥ 215</sub><br>A test reel for the distilled HyperFlow H3 Flash, including one shot where pictures of a woman, a mint scooter and a seaside courtyard combine into a single ride, plus a Viking, a cyclist and a forest chase. The creator reports about 0.7 megapixels in roughly 20 minutes on a 6GB card at six steps.</td><td width="33%" valign="top"><a href="https://x.com/video_rebirth/status/2104879341155107041"><img src="https://pbs.twimg.com/amplify_video_thumb/2104878977819213824/img/aj-ZuYarSIwkd_jU?format=webp&amp;name=small" alt="Lone traveler faces a dragon across tall grass" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=video_rebirth-107041">Lone traveler faces a dragon across tall grass</a></b><br><sub>HyperFlow H3 · @video_rebirth · ♥ 11</sub><br>A cloaked figure wades into waist-high grass while a dragon and a flock of winged beasts cross the cloudy sky ahead. It is a HyperFlow maker demo testing consistency, camera control and film-like detail.</td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
