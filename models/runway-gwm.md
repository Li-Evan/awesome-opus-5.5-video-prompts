# Runway GWM Worlds

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/runway-gwm.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=runway-gwm)

> A research preview of Runway's real-time world model: start from a picture or video, then direct characters and the scene with text actions and speech as it runs.

| | |
|---|---|
| **Latest** | Worlds 2 |
| **Released** | 2026-09-03 |
| **Status** | Preview |
| **By** | Runway |
| **Where to use** | Research preview; request access from Runway |
| **Pricing** | Not published |
| **Clip length** | Live, no preset session length |
| **Resolution** | 720p, 24 fps |
| **Sound** | 48 kHz audio with speech |
| **Inputs** | Text only, Image to video, Video editing |

The template sketches the parts Runway describes; no exact input format has been published. Real-time avatars built on GWM-1 are available through the Runway API.

## How to prompt Runway GWM Worlds

**Formula**

```text
Scene: [environment, layout, materials, light, ambient sound].
Subjects: [name]: [looks and voice].
Laws: [gravity and collision, abilities, camera view].
First frame: [image].
Actions:
[start]–[end]s [subject] [action].
[start]–[end]s [subject] (speech) "[line]"
[start]–[end]s Scene: [change].
```

**Do**

- Set the laws up front: gravity, abilities and camera view.
- Address each action to a subject or the scene; actions can overlap.
- Treat a spoken line as one more timed action.
- Open with a first frame or a prefilled video; other reference images aren't supported.

**Avoid**

- Don't whip the camera around; very fast turns degrade the picture.
- Don't expect it to remember off-screen details for long.

### Syntax examples

Written for this list to show the syntax; results will vary.

**World setup first, then overlapping timed actions and one spoken line.**

```text
Scene: a small harbour at dusk, wet cobblestones, a wooden jetty, one lamp post; gulls and slapping water.
Subjects: Mara, a ferry keeper in a yellow raincoat with a calm, low voice. Biscuit, her small brown terrier.
Laws: Earth gravity; third-person camera following Mara.
First frame: [your image of the harbour].
Actions:
0–3s Mara looks up and waves.
2–6s Mara (speech) "Last ferry's in ten minutes, love."
5–8s Scene: rain starts and the lamp light shimmers on the stones.
```

[Runway GWM Worlds ↗](https://runway.com/research/introducing-gwm-worlds-2)

<sub>Last updated 2026-12-22.</sub>
