# Qwen

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/qwen.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=qwen)

> Qwen4-Max is Alibaba's hosted flagship and reads images and video; the open-weight Qwen4-35B-A3B (Apache 2.0) runs on your own hardware. Alibaba highlights front-end, 3D and game work.

| | |
|---|---|
| **Latest** | 4 |
| **Released** | 2026-11-16 |
| **Status** | Available |
| **By** | Alibaba |
| **Where to use** | Alibaba Cloud Model Studio and Qwen Cloud APIs (OpenAI and Anthropic compatible); 35B weights on Hugging Face |
| **Pricing** | Qwen4-Max $1.50 in / $4.50 out per 1M (Singapore) |

Qwen-SVG is a separate research project that generates pictures, video and sound as SVG code.

## How to prompt Qwen

**Formula**

```text
#Background# [what the video is for]
#Objective# A [length] s, [size], [fps] fps video made with [HTML + SVG / Three.js / Remotion].
#Style# [look, motion, reference]
#Tone# [calm / playful / serious]
#Audience# [who]
#Beats# 0-[a] s: [...]; [a]-[end] s: [...]
#Text# "[exact words]"
#Response# [project files, render command, three checked stills]
```

**Do**

- Use Alibaba's prompt frame: background, objective, style, tone, audience and response.
- Paste a sample of the output you want, such as one finished scene file.
- List the build steps and fence reference material off with clear separators.
- Give long scripts room: the 35B model card suggests a 131,072-token limit for the final answer.
- Attach a reference clip when motion matters; both models read video.

**Avoid**

- A tight output limit on long builds; the code gets cut off.
- Mixing reference material into instructions with no separators.
- A one-line brief for a multi-scene video (general practice).

### Syntax examples

Written for this list to show the syntax; results will vary.

**Alibaba's section-marker frame written in Chinese, ending with an exact list of deliverables.**

```text
#背景# 社区图书馆周末活动的大屏预告。
#目标# 用 HTML + SVG 做一段 15 秒、1920x1080、30fps 的动画。
#风格# 剪纸风，用翻书转场。
#受众# 带孩子来借书的家长。
#分镜#
0-4 秒：一本书翻开，书页里长出一棵纸片小树。
4-11 秒：两场活动依次从书页上立起来。
11-15 秒：书合上，封面上显示时间。
#文字# "周六故事会" / "周日手作课" / "上午 10 点开始"
#输出# 单个 HTML 文件，动画只由时间驱动；附渲染命令和三张静帧。
```

[Official guide ↗](https://www.alibabacloud.com/help/en/model-studio/prompt-engineering-guide) · [Qwen ↗](https://qwen.ai/blog?id=qwen4-max)

## Community cases (7)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/KyleHessling1/status/2130796339151946111"><img src="https://pbs.twimg.com/amplify_video_thumb/2130445997692362752/img/eJWoACMWrqzWSL0s?format=webp&amp;name=small" alt="Rhyming winter tale of a child and a GPU" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kylehessling1-946111">Rhyming winter tale of a child and a GPU</a></b><br><sub>Qwen 4 · @KyleHessling1 · 🔖 35</sub><br>A narrated animation of nearly three minutes follows a child hauling a graphics card through the snow. A local Qwen 4 35B-A3B model coded the scenes and sound effects and wrote the rhymes, Qwen3-TTS read them, and Opus 5.5 only relayed the creator&#x27;s notes across five revisions.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aijoey-778722">Slime Mold Solves a 3D Maze by Scent</a></b><br><sub>Qwen 4 Max · @aijoey · 🔖 1</sub><br>Two million simulated Physarum agents spread across a maze, link the two food sources and rewire when the food moves. Qwen 4 Max wrote it with no pathfinding, just agents following chemical trails, and overlays a BFS route for comparison.</td><td width="33%" valign="top"><a href="https://x.com/ItsmeAjayKV/status/2120598391738818728"><img src="https://pbs.twimg.com/amplify_video_thumb/2120597469755301888/img/QWiY7EYDI6KiH1An?format=webp&amp;name=small" alt="One-Shot V8 Engine Cutaway with Code-Made Sound" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=itsmeajaykv-818728">One-Shot V8 Engine Cutaway with Code-Made Sound</a></b><br><sub>Qwen 4 Max · @ItsmeAjayKV · 🔖 11</sub><br>A rotatable V8 cutaway with control panel, firing order and engine noise synthesised in code. The Qwen 4 Max preview produced it in one pass without tools or imported assets, using about 85k tokens.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jensenloke-701761">Traveling Salesman Tour of Singapore&#x27;s MRT Stations</a></b><br><sub>Qwen 4 Max · @jensenloke · 🔖 1</sub><br>An offline web page animates route search on real Singapore MRT coordinates, from brute-force counting through greedy, 2-opt, annealing and exact dynamic programming, to a BFS, Dijkstra and A* race. Qwen 4 Max wrote it in Claude Code.</td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/NFT_Chen/status/2122810717539893756"><img src="https://pbs.twimg.com/amplify_video_thumb/2122810024934473728/img/KqJRwyx_8NfVRsqN?format=webp&amp;name=small" alt="Oil-Painted Autumn Walk with a Kite in Three.js" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nft_chen-893756">Oil-Painted Autumn Walk with a Kite in Three.js</a></b><br><sub>Qwen 4 Max · @NFT_Chen · 🔖 16</sub><br>A first-person stroll flying a swallow kite through maple woods up to a ridge, rendered like oil painting, with a key press that swaps the sky for a galaxy. Qwen 4 Max built it purely in Three.js over two days of repeated self-revision.</td><td width="33%" valign="top"><a href="https://x.com/tanglele0318/status/2122264972889563391"><img src="https://pbs.twimg.com/amplify_video_thumb/2122264036305666048/img/cDZ_qmvX1DL1UGUz?format=webp&amp;name=small" alt="Misty Rainforest Moss Garden with a Floating Stone" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tanglele0318-563391">Misty Rainforest Moss Garden with a Floating Stone</a></b><br><sub>Qwen 4 Max · @tanglele0318 · 🔖 3</sub><br>An interactive 3D moss terrarium with a hovering stone, fog, rain, light shafts and fireflies, plus sliders for the weather. A landscape designer made it with Qwen4-Max in Qoder, calling Blender over about four rounds.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=superalesha-559213">Rainy Tokyo Ramen Stall Modeled via Blender MCP</a></b><br><sub>Qwen 4 Max · @superalesha · 🔖 32</sub><br>A miniature night-time ramen stall with lanterns, a vending machine, glossy wet street and rain, modelled procedurally through Blender MCP by Qwen4-Max. One prompt was run in two coding harnesses and shown side by side.</td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
