# Atlas

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/atlas.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=atlas)

> World Labs' model makes new views, videos and 3D from your images along camera paths you set. The text describes the scene; the camera is set in the tool.

| | |
|---|---|
| **Latest** | Atlas |
| **Released** | 2026-11-12 |
| **Status** | Available |
| **By** | World Labs |
| **Where to use** | Atlas web app and developer API |
| **Pricing** | Credits (1,000 per US$); Frameboy live session up to 1 min $0.50 |
| **Clip length** | Up to 1 min per video |
| **Resolution** | 720p-class via API; up to 1440p announced |
| **Sound** | None |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

Martel, announced December 21, 2026, turns one image into a persistent 3D world; so far it is a research post.

## How to prompt Atlas

**Formula**

```text
[Place], [time of day and light], [materials and objects], [visual style].
(Camera path: place cameras in the Atlas app, or pass targetCameras in the API.)
```

**Do**

- Describe the scene's content and look only.
- Supply sharp, overlapping views with consistent exposure.
- Render a video as one request, one camera per frame; don't split it into batches.
- Keep the path in open space, close to views you already have.
- Reuse the returned promptUsed with enhancement off to keep a consistent look.

**Avoid**

- Don't write camera directions such as 'rotate around the person'.
- Don't write edits such as 'add a car'; use masked editing.
- Don't make crowds or moving people the main subject.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Scene description only; the camera path is set separately.**

```text
A narrow stone alley in an old hill town just after rain, warm lamps in the doorways, a blue evening sky, weathered ochre walls, realistic photograph.
```

[Official guide ↗](https://docs.atlas.worldlabs.ai/atlas-generate) · [Atlas ↗](https://www.worldlabs.ai/blog/atlas)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Move into a photographed room and circle the table

A flythrough request from one photo: name the entry move and what to circle.

```text
Make a video that moves into the room in this photo and circles the table.
```

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/README.md) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · © 2026 World Labs Technologies, Inc. (Apache-2.0). Requests copied unchanged from the README and the atlas-flythrough evals; Chinese translations added.</sub>

### Eight-second orbit inside a bookshop

Adding a duration and 'once' pins down how far the orbit travels.

```text
Make an 8-second video that goes into the room in evals/files/bookshop.jpg and circles the display table once.
```

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/skills/atlas-flythrough/evals/evals.json) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · © 2026 World Labs Technologies, Inc. (Apache-2.0). Requests copied unchanged from the README and the atlas-flythrough evals; Chinese translations added.</sub>

### Open-ended flythrough of a bookshop

An open request: the skill builds the room out first, then picks a path that ends on a new view.

```text
Make a flythrough video of the room in evals/files/bookshop.jpg.
```

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/skills/atlas-flythrough/evals/evals.json) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · © 2026 World Labs Technologies, Inc. (Apache-2.0). Requests copied unchanged from the README and the atlas-flythrough evals; Chinese translations added.</sub>

### Four-second push-in with a slight right turn

Direction, length and 'don't check in' get a short push-in with no back-and-forth.

```text
From evals/files/bookshop.jpg, make a 4-second push toward the display table with a slight turn to the right. Don't check in with me, just deliver the video.
```

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/skills/atlas-flythrough/evals/evals.json) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · © 2026 World Labs Technologies, Inc. (Apache-2.0). Requests copied unchanged from the README and the atlas-flythrough evals; Chinese translations added.</sub>

### Fly around a table to the reverse view

A test case showing that asking for the reverse view forces the tool to build the whole room first, not only the visible side.

```text
Make a flythrough from `room.jpg` around the table to the reverse view.
```

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/tests/scenarios.md?plain=1#L13) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · © 2026 World Labs Technologies, Inc. (Apache-2.0). Requests copied unchanged from the README and the atlas-flythrough evals; Chinese translations added.</sub>

### Splats first, then an orbit of the table

One request for both a 3D reconstruction and an orbit video, so both can reuse the same posed views.

```text
Make splats from `room.jpg`, then a video orbiting the table.
```

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/tests/scenarios.md?plain=1#L24) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · © 2026 World Labs Technologies, Inc. (Apache-2.0). Requests copied unchanged from the README and the atlas-flythrough evals; Chinese translations added.</sub>

## Community cases (8)

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/theworldlabs/status/2094839764335902927"><img src="https://pbs.twimg.com/amplify_video_thumb/2094838566400753664/img/mrwhsWaIhXSTV4Ml?format=webp&amp;name=small" alt="Bullet-time orbit around a strawberry splashing into milk" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=theworldlabs-902927">Bullet-time orbit around a strawberry splashing into milk</a></b><br><sub>Atlas · @theworldlabs · 🔖 290</sub><br>A strawberry drops into a bowl of milk and the splash hangs frozen while the viewpoint swings around it. World Labs says Atlas built these angles from just a few ordinary cameras.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/smallfly/status/2114837539542483433"><img src="https://pbs.twimg.com/amplify_video_thumb/2114837143868555264/img/OS6Az8F4Li4O2whg?format=webp&amp;name=small" alt="Desk Monitor Becomes a Portal to Another Hallway" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=smallfly-483433">Desk Monitor Becomes a Portal to Another Hallway</a></b><br><sub>Atlas · @smallfly · 🔖 241</sub><br>A moving camera watches an office monitor that seems to open, through a glowing blue edge, onto a reimagined version of the corridor behind it. World Labs Atlas and Marble 2 restyled the creator&#x27;s own 3D capture, which renders live as Gaussian splats.</td><td width="33%" valign="top"><a href="https://x.com/theworldlabs/status/2094839761290866969"><img src="https://pbs.twimg.com/amplify_video_thumb/2094830673563619328/img/IxKcaB6X77F6adxE?format=webp&amp;name=small" alt="Hand-plotted camera path tours seven reference views" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=theworldlabs-866969">Hand-plotted camera path tours seven reference views</a></b><br><sub>Atlas · @theworldlabs · 🔖 201</sub><br>World Labs laid out a camera route by hand and had Atlas turn seven pictures into a one-minute 1440p flight past a village well, a high-tech control room and a giant hollow tree.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=theworldlabs-684577">Walk through an overgrown greenhouse city from one image</a></b><br><sub>Atlas · @theworldlabs · 🔖 118</sub><br>A stroll under foliage and metal framing that Atlas viewfinder extended from one picture. The scene can also be exported as a Gaussian splat with a collision mesh and explored in a web browser.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=theworldlabs-740747">One image grows into a flyable point-cloud world</a></b><br><sub>Atlas · @theworldlabs · 🔖 231</sub><br>World Labs walks through how Atlas expands a single picture into a large 3D space, then renders a flythrough along a route drawn through its point cloud.</td><td width="33%" valign="top"><a href="https://x.com/smallfly/status/2117805436246032583"><img src="https://pbs.twimg.com/amplify_video_thumb/2117804885789782017/img/Pj5ccn0-p_388NZO?format=webp&amp;name=small" alt="Office Hallway Recast as a Decaying Biotech Lab" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=smallfly-032583">Office Hallway Recast as a Decaying Biotech Lab</a></b><br><sub>Atlas · @smallfly · 🔖 52</sub><br>Through the same monitor-as-window setup, an office corridor turns into a worn-out biotech research site that still lines up with the real walls. The creator generated it from an existing splat scan with Ailleurs, a self-built tool on top of World Labs&#x27; Atlas and Marble 2.</td><td width="33%" valign="top"><a href="https://x.com/smallfly/status/2114005935999864855"><img src="https://pbs.twimg.com/amplify_video_thumb/2114005415193178112/img/t7TE-028TwKqsiFw?format=webp&amp;name=small" alt="Glowing portal opens from a real hallway" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=smallfly-864855">Glowing portal opens from a real hallway</a></b><br><sub>Atlas · @smallfly · 🔖 12</sub><br>A blue ring of light appears in a view of the creator&#x27;s hallway and reveals an alternate version behind it, generated with World Labs models and lined up with the real space in Vitre.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/smallfly/status/2118433214247162117"><img src="https://pbs.twimg.com/amplify_video_thumb/2118432950450561024/img/b8l64L841UcPapnC?format=webp&amp;name=small" alt="Real hallway redecorated as a vivid alternate interior" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=smallfly-162117">Real hallway redecorated as a vivid alternate interior</a></b><br><sub>Atlas · @smallfly · 🔖 10</sub><br>From a Gaussian-splat scan of the actual corridor, the creator used Atlas through a self-built tool to produce a brightly coloured redesign at true scale, then displayed it lined up with the physical space.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
