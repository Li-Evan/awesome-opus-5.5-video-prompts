# Cosmos

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/cosmos.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=cosmos)

> NVIDIA's open model family generates and reasons about video, sound and robot actions, mainly for robotics and self-driving. It comes in 4B, 16B and 64B sizes.

| | |
|---|---|
| **Latest** | 3 |
| **Released** | 2026-05 |
| **Status** | Available |
| **By** | NVIDIA |
| **Where to use** | Open weights (Hugging Face) and NIM containers; try it on build.nvidia.com |
| **Pricing** | Free (OpenMDW-1.1) |
| **Clip length** | 5-400 frames (default 189, about 8 s at 24 fps) |
| **Resolution** | 256p to 720p |
| **Sound** | 48 kHz stereo |
| **Inputs** | Text only, Image to video, Video editing |

Sizes: Super 64B, Nano 16B, Edge 4B (added July 2026).

## How to prompt Cosmos

**Formula**

```text
[Subject, with looks] [actions, in order] in [place].
[Shot size], [camera angle], [camera movement].
[Light] and [style].
Sound: [effects, ambience, speech].
Output: [720p], [16:9], [5s], [24 fps].
```

**Do**

- Upsample prompts into the structured JSON for the best quality.
- State resolution, aspect ratio, duration and fps literally.
- In JSON, time each action (e.g. 0:00-0:05) and narrate the clip second by second.
- Pass the negative prompt shipped with the model examples.

**Avoid**

- Don't treat outputs as physically accurate simulation.
- Don't push long, high-resolution clips if motion must stay stable.
- Don't rely on objects coming back unchanged after being hidden.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Plain input for the official upsampler, which returns the JSON the model reads.**

```text
A yellow warehouse robot with a single gripper arm lifts a blue plastic crate from a low pallet, turns, and sets it on a conveyor. Wide shot at eye level, static camera. Cool overhead warehouse lighting, realistic live action. Sound: motor whine, a soft thud as the crate lands, distant forklift beeps. Output: 720p, 16:9, 5s, 24 fps.
```

[Official guide ↗](https://github.com/NVIDIA/cosmos-framework/blob/main/docs/prompt_upsampling.md) · [Cosmos ↗](https://research.nvidia.com/labs/cosmos-lab/cosmos3/)

<sub>Last updated 2026-12-22.</sub>
