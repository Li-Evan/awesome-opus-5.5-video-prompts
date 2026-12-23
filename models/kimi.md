# Kimi

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/kimi.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=kimi)

> Moonshot's strongest open-weight model, good at 3D in Blender, CAD and game engines. K3.2 Flash (Dec 22) is a faster, much cheaper option, in Kimi apps now with API access to follow.

| | |
|---|---|
| **Latest** | K3.1 Pro |
| **Released** | 2026-10 |
| **Status** | Available |
| **By** | Moonshot AI |
| **Where to use** | kimi.ai, Kimi app, Kimi Work, Kimi Code, API kimi-k3.1-pro, open weights |
| **Pricing** | $2 in / $10 out per 1M; K3.2 Flash $0.30 / $1.20 once its API opens |

Kimi's 3D Make can also export a 3D model as a video.

## How to prompt Kimi

**Formula**

```text
# Task
A [length] s, [size], [fps] fps video made with [Blender (Python) / Three.js / Godot], delivered as MP4.
# Reference
[attached sketch, image or clip] - copy its [shapes / motion / pacing]
# Steps
1. Plan the shots. 2. Build the assets. 3. Animate. 4. Render stills and check them. 5. Render and encode.
# Shots
0-[a] s: [...]
[a]-[end] s: [...]
# On-screen text
"""[exact words]"""
```

**Do**

- Give sketches or reference images for 3D work; it works out shapes and proportions from them.
- It reads video too: upload a clip through the files API to show the motion you want.
- Separate task, reference and shots with headings or triple quotes, and list the steps (Moonshot's prompt guide).
- Draft at low or high reasoning_effort; keep the default max for the final 3D build.
- With K3.2 Flash, state the length you want and what it must not touch; Moonshot says it over-explains and can overstep.

**Avoid**

- Setting temperature or top_p on K3.1 Pro; both are fixed.
- Putting public image URLs in API calls; send base64 or upload the file.
- Letting K3.2 Flash run an agent task with no boundaries.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Headings and triple quotes as Moonshot's guide suggests, with sketches to fix the proportions.**

```text
# 任务
用 Blender（Python 脚本）做一条 10 秒、1080x1920、30fps 的产品短片：一把手工陶瓷茶壶。
# 参考
附茶壶的正面和侧面草图，按比例建模。
# 镜头
0-3 秒：素坯一点点上釉。
3-8 秒：镜头绕壶一周。
8-10 秒：壶嘴冒出热气，定格。
# 画面文字
"""手作 · 柴烧"""
# 要求
先给三张静帧确认造型，再渲染整片。
```

[Official guide ↗](https://platform.kimi.ai/docs/guide/prompt-best-practice) · [Kimi ↗](https://www.kimi.ai/ai-models/kimi-k3-1-pro)

## Community cases (8)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=liu8in-776664">Minimal black launch teaser recreated by Kimi K3</a></b><br><sub>Kimi 3 · @liu8in · 🔖 877</sub><br>White type, grid squares and waveform sticks on black announce long context, many input types and that K3 is open. The poster had Kimi K3 recreate a leomeethewoo motion piece in HyperFrames with light prompting and left the result untuned.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/direkturcrypto/status/2116429103645806643"><img src="https://pbs.twimg.com/amplify_video_thumb/2116427706342809600/img/vHEqQYT-layRZrWZ?format=webp&amp;name=small" alt="Indonesian Stick-Figure Cartoon Episode Built in Remotion" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=direkturcrypto-806643">Indonesian Stick-Figure Cartoon Episode Built in Remotion</a></b><br><sub>Kimi 3.1 · @direkturcrypto · 🔖 119</sub><br>A three-minute 2D episode with round-headed characters, split screens, captions and synthetic voices, written by Kimi K3.1 Pro in Remotion under the Hermes harness. The creator puts the model bill at about Rp133,000 plus an ElevenLabs plan.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/Adidotdev/status/2114000799156277357"><img src="https://pbs.twimg.com/amplify_video_thumb/2113999810135273472/img/rx_YMWUW7jMWZasS?format=webp&amp;name=small" alt="Exploded Isometric Tube Turntable in Pure SVG" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=adidotdev-277357">Exploded Isometric Tube Turntable in Pure SVG</a></b><br><sub>Kimi 3.1 · @Adidotdev · 🔖 16</sub><br>An animated teardown of a direct-drive record player with vacuum tubes, drawn entirely in isometric SVG with flat four-tone shading on a cream plate. Kimi K3.1 made it with an anatomy skill and no outside assets, in about 18 minutes.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=shitunote-117349">Procedural Song-Dynasty River Market in Low Poly</a></b><br><sub>Kimi 3.1 · @shitunote · 🔖 10</sub><br>A low-poly Northern Song capital modelled after the Qingming scroll, with a winding river, arched bridge, boats and pedestrians written in Three.js by Kimi K3.1 Pro, then turned into a narrated Chinese tour. Both prompts are in the post.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/studio_yebisu/status/2135232298434126133"><img src="https://pbs.twimg.com/amplify_video_thumb/2135231452841435136/img/VJdLhQEMjq0zv9Md?format=webp&amp;name=small" alt="One-Take Toy Worlds Built by Forty Cheap Agents" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=studio_yebisu-126133">One-Take Toy Worlds Built by Forty Cheap Agents</a></b><br><sub>Kimi 3.2 · @studio_yebisu · 🔖 16</sub><br>A single-shot, 60-second three.js ride through miniature worlds with no images, imported models or footage. Opus 5.6 directed while 40 Kimi K3.2 Flash workers (29 at peak) wrote 99% of the scene code; the whole run took about 84 minutes, and at API list prices the director cost 6,539 yen and the workers 2,363 yen.</td><td width="33%" valign="top"><a href="https://x.com/thtbee_/status/2113729972754116779"><img src="https://pbs.twimg.com/amplify_video_thumb/2113727051341697024/img/6K9WQZRrJ3au85r0?format=webp&amp;name=small" alt="Mechanical Bee Specimen Page Built in 3D" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=thtbee_-116779">Mechanical Bee Specimen Page Built in 3D</a></b><br><sub>Kimi 3.1 · @thtbee_ · 🔖 15</sub><br>A museum-style page titled Apis Mechanica presents a glass-and-brass mechanical bee with labelled anatomy and moving wings. The creator says Kimi K3.1 Pro finished it in 31 minutes, spawning subagents along the way.</td><td width="33%" valign="top"><a href="https://x.com/Kmno4Z62942/status/2114311773637734432"><img src="https://pbs.twimg.com/amplify_video_thumb/2114310990406029312/img/NtgYPmyAECPeyImc?format=webp&amp;name=small" alt="Bedroom Rebuilt as 3D Scene from Two Photos" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kmno4z62942-734432">Bedroom Rebuilt as 3D Scene from Two Photos</a></b><br><sub>Kimi 3.1 · @Kmno4Z62942 · 🔖 3</sub><br>Given two photos, Kimi K3.1 Pro rebuilt the poster&#x27;s room as a 3D scene you can orbit, down to quilt folds, furniture placement and an open cabinet door. The creator believes the model wrote it in Three.js itself.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=itangieff-893649">Documentary Flight Over Mars, Dust Devils to Ice</a></b><br><sub>Kimi 3.1 · @ITangieff · 🔖 3</sub><br>A minute-long documentary-style flight over Mars passes boulder fields, a towering dust devil and spiral troughs in polar ice. The creator says Kimi K3.1 made it in under an hour and posted the prompt in a reply.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
