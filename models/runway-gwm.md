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

## Community cases (4)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=runwayml-920040">GWM Worlds 2 launch: worlds played live</a></b><br><sub>Runway GWM Worlds 2 · @runwayml · 🔖 402</sub><br>Runway&#x27;s film cuts between playable scenes labelled as generated with GWM Worlds 2, including a dinosaur ride, a snow motorbike, a desert swordfighter, a soldier in a ruined city and a toy car race. Arrow-key overlays, action timelines and written world prompts show how scenes are steered while they stream.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/runwayml/status/1999190929815580731"><img src="https://pbs.twimg.com/amplify_video_thumb/1999184955969064960/img/Ygd599G0ukt7rhBg?format=webp&amp;name=small" alt="First GWM Worlds: explore a scene live" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=runwayml-580731">First GWM Worlds: explore a scene live</a></b><br><sub>Runway GWM Worlds GWM-1 · @runwayml · 🔖 137</sub><br>A reel of explorable journeys, from a desert jeep and an ancient Greek-style street to a volcano flyover, a coral reef, a kayak and a neon city, mostly with arrow keys on screen. Runway introduced it as a world model that turns a static scene into a space you move through in real time, with geometry, lighting and physics.</td><td width="33%" valign="top"><a href="https://x.com/c_valenzuelab/status/2095548906281042144"><img src="https://pbs.twimg.com/amplify_video_thumb/2095547675772895235/img/fWdZaVxnZE-XYpRK?format=webp&amp;name=small" alt="Rainy street walk driven by timed action cues" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=c_valenzuelab-042144">Rainy street walk driven by timed action cues</a></b><br><sub>Runway GWM Worlds 2 · @c_valenzuelab · 🔖 1.5k</sub><br>A woman strolls a wet city pavement past a street cleaner while tracks below show which actions are being prompted. It demonstrates GWM Worlds 2 and its WorldPrompt method of separating lasting conditions from events over time.</td><td width="33%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/c_valenzuelab/status/2095639005974962554"><img src="https://pbs.twimg.com/amplify_video_thumb/2095638908885188610/img/ntt6q8oao34R_XTf?format=webp&amp;name=small" alt="Blue toy monster truck chases a red one" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=c_valenzuelab-962554">Blue toy monster truck chases a red one</a></b><br><sub>Runway GWM Worlds 2 · @c_valenzuelab · 🔖 23</sub><br>The clip here follows a blue toy monster truck chasing a red one around a low-poly backyard track; the post also has one of a green slime crashing into warehouse shelves, both watermarked GWM Worlds 2. Runway&#x27;s CEO says you define a world and then steer it with actions and camera moves.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
