# Krea Realtime

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/krea-realtime.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=krea-realtime)

> A 14B open-weight model based on Wan 2.1 that streams video as it makes it (Krea reports 11 fps on one NVIDIA B200 and first frames in about a second). You can change the prompt mid-run or restyle a video or webcam feed.

| | |
|---|---|
| **Latest** | 14B |
| **Released** | 2025-10-20 |
| **Status** | Available |
| **By** | Krea |
| **Where to use** | Open weights on Hugging Face; run them with Krea's server code or diffusers |
| **Pricing** | Free weights; you need your own GPU (40 GB+ VRAM recommended) |
| **Clip length** | No stated limit; streams block by block for long clips |
| **Resolution** | 832×480 in Krea's code |
| **Sound** | — |
| **Inputs** | Text only, Image to video, Video editing |

Hugging Face labels the weights Apache-2.0, but Krea's GitHub inference code is CC BY-NC-SA 4.0 (non-commercial), so check before commercial use. Krea says complex camera moves are weak and results are less varied. The start-image option is in the demo server code, not on the model card.

## How to prompt Krea Realtime

**Formula**

```text
[Subject and look] [action, with how it moves step by step] in [place, plus anything else that moves].
[Light, colour, style]. [Shot size], simple camera.
Mid-run: [the same caption with one thing changed].
```

**Do**

- Write detailed captions that say exactly how things move; short, plain ones tend to come out nearly still.
- On long runs, keep sending fresh variations of the prompt so the motion does not start repeating.
- Steer in small steps and raise Blend Steps in the demo for a gentler switch; a jump to a very different subject is often ignored.
- It only looks back about 12 frames, so keep everything that must stay the same in each new prompt.
- For video-to-video, feed a clip, webcam or simple canvas shapes; a lower denoising strength stays closer to the input.
- The model card shows loading a Wan LoRA through diffusers for a fixed style; put its trigger word in the prompt.

**Avoid**

- Complex camera moves; Krea says the model struggles with them.
- Leaving one short line as the only prompt for a long run.

[Official guide ↗](https://www.krea.ai/blog/krea-realtime-14b) · [Krea Realtime ↗](https://huggingface.co/krea/krea-realtime-video)

## Community cases (4)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/krea_ai/status/1980358158376988747"><img src="https://pbs.twimg.com/amplify_video_thumb/1980348781506723841/img/-eGBvQn6Bxxk-fgI?format=webp&amp;name=small" alt="Krea Realtime open-source launch reel" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=krea_ai-988747">Krea Realtime open-source launch reel</a></b><br><sub>Krea Realtime 14B · @krea_ai · 🔖 716</sub><br>Krea&#x27;s launch clip cuts between a hummingbird at red flowers, a purple bloom close-up, a red sports car drifting on a forest road and an armoured rider galloping at golden hour, with title cards announcing open weights, 11 fps and 14 billion parameters before a six-panel grid. The announcement describes a 14B autoregressive model distilled from Wan 2.1 text-to-video that generates at 11 fps on a single B200.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/fffiloni/status/2070416138513666424"><img src="https://pbs.twimg.com/amplify_video_thumb/2070416127138660352/img/VYzAZntnw0wII4-V?format=webp&amp;name=small" alt="Astronaut walking through a misty jungle" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fffiloni-666424">Astronaut walking through a misty jungle</a></b><br><sub>Krea Realtime 14B · @fffiloni · 🔖 2</sub><br>An astronaut in a white suit strides toward the camera along a wet path through palms and haze in one unbroken shot. The creator posted it alongside their ZeroGPU Gradio demo for Krea Realtime Video text-to-video.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ericxtang/status/1997722690921136165"><img src="https://pbs.twimg.com/amplify_video_thumb/1997722014967058432/img/JF5wImAq0haTUPfN?format=webp&amp;name=small" alt="Real-time puppy with and without style LoRA" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ericxtang-136165">Real-time puppy with and without style LoRA</a></b><br><sub>Krea Realtime 14B · @ericxtang · 🔖 2</sub><br>A puppy sits on a grassy hill in two side-by-side versions, the right one restyled into a rounded cartoon look. The creator ran Krea Realtime 14B with a Pixar-like style LoRA inside Daydream Scope.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ErwannMillon/status/1977821340356034663"><img src="https://pbs.twimg.com/amplify_video_thumb/1977821015410610176/img/p6VVWJmMTWzWb8CS?format=webp&amp;name=small" alt="Live canvas demo: dragging an oval steers a car" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=erwannmillon-034663">Live canvas demo: dragging an oval steers a car</a></b><br><sub>Krea Realtime 14B · @ErwannMillon · 🔖 3</sub><br>Dragging a red oval across a two-colour canvas steers a red sports car around a race track in the generated video, with a short lag. A Krea researcher posted this a week before release as a demo of a 14B real-time video model they had trained.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
