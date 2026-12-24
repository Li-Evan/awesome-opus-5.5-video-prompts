# Qwen

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/qwen.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=qwen)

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

## Community cases (20)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/KyleHessling1/status/2130796339151946111"><img src="https://pbs.twimg.com/amplify_video_thumb/2130445997692362752/img/eJWoACMWrqzWSL0s?format=webp&amp;name=small" alt="Rhyming winter tale of a child and a GPU" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kylehessling1-946111">Rhyming winter tale of a child and a GPU</a></b><br><sub>Qwen 4 · @KyleHessling1 · 🔖 35</sub><br>A narrated animation of nearly three minutes follows a child hauling a graphics card through the snow. A local Qwen 4 35B-A3B model coded the scenes and sound effects and wrote the rhymes, Qwen3-TTS read them, and Opus 5.5 only relayed the creator&#x27;s notes across five revisions.</td><td width="50%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=stevibe-722059">Qwen 3.6 versus Qwen4 on four canvas scenes</a></b><br><sub>Qwen 4 · @stevibe · 🔖 62</sub><br>A growing tree, a neon tram in the rain, a glass prism and a pop-up storybook are rendered side by side by both 35B models, showing how far the newer one has moved.</td><td width="50%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aijoey-778722">Slime Mold Solves a 3D Maze by Scent</a></b><br><sub>Qwen 4 Max · @aijoey · 🔖 1</sub><br>Two million simulated Physarum agents spread across a maze, link the two food sources and rewire when the food moves. Qwen 4 Max wrote it with no pathfinding, just agents following chemical trails, and overlays a BFS route for comparison.</td><td width="50%" valign="top"><a href="https://x.com/KyleHessling1/status/2129064181077094669"><img src="https://pbs.twimg.com/amplify_video_thumb/2128918017505665025/img/t9R6tgMGvkyskoeH?format=webp&amp;name=small" alt="Comic-style motion explainer on recursive self-improvement" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kylehessling1-094669">Comic-style motion explainer on recursive self-improvement</a></b><br><sub>Qwen 4 · @KyleHessling1 · 🔖 21</sub><br>Bright cards, a cheerful robot and charts explain how an AI writing code could keep improving itself and where hardware or data might stop it. Qwen 4 35B produced it in a single agent session on a local GPU.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ItsmeAjayKV/status/2120598391738818728"><img src="https://pbs.twimg.com/amplify_video_thumb/2120597469755301888/img/QWiY7EYDI6KiH1An?format=webp&amp;name=small" alt="One-Shot V8 Engine Cutaway with Code-Made Sound" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=itsmeajaykv-818728">One-Shot V8 Engine Cutaway with Code-Made Sound</a></b><br><sub>Qwen 4 Max · @ItsmeAjayKV · 🔖 11</sub><br>A rotatable V8 cutaway with control panel, firing order and engine noise synthesised in code. The Qwen 4 Max preview produced it in one pass without tools or imported assets, using about 85k tokens.</td><td width="50%" valign="top"><a href="https://x.com/bebuu_ai/status/2131388129177174182"><img src="https://pbs.twimg.com/amplify_video_thumb/2131380294079123456/img/45UoDwto4Nh-VtdI?format=webp&amp;name=small" alt="Hypercar showcase with an exploding teardown view" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bebuu_ai-174182">Hypercar showcase with an exploding teardown view</a></b><br><sub>Qwen 4 · @bebuu_ai · 🔖 427</sub><br>A white hypercar turns inside a panel-filled layout, then separates into labelled body, chassis and powertrain parts. Opus 5.5 planned and reviewed while a local Qwen 4 35B wrote the Three.js code, linked through MCP in Claude Code.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jensenloke-701761">Traveling Salesman Tour of Singapore&#x27;s MRT Stations</a></b><br><sub>Qwen 4 Max · @jensenloke · 🔖 1</sub><br>An offline web page animates route search on real Singapore MRT coordinates, from brute-force counting through greedy, 2-opt, annealing and exact dynamic programming, to a BFS, Dijkstra and A* race. Qwen 4 Max wrote it in Claude Code.</td><td width="50%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/NFT_Chen/status/2122810717539893756"><img src="https://pbs.twimg.com/amplify_video_thumb/2122810024934473728/img/KqJRwyx_8NfVRsqN?format=webp&amp;name=small" alt="Oil-Painted Autumn Walk with a Kite in Three.js" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nft_chen-893756">Oil-Painted Autumn Walk with a Kite in Three.js</a></b><br><sub>Qwen 4 Max · @NFT_Chen · 🔖 16</sub><br>A first-person stroll flying a swallow kite through maple woods up to a ridge, rendered like oil painting, with a key press that swaps the sky for a galaxy. Qwen 4 Max built it purely in Three.js over two days of repeated self-revision.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=superalesha-715706">Glowing jellyfish swarm pulses in deep water</a></b><br><sub>Qwen 4 · @superalesha · 🔖 20 · <a href="https://x.com/superalesha/status/2120718224031715706">prompt ↗</a></sub><br>Luminous jellyfish with pulsing bells and swaying tentacles float through the deep in a Three.js scene by Qwen4-Max. The creator ran it in two coding harnesses and included the prompt.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/tanglele0318/status/2122264972889563391"><img src="https://pbs.twimg.com/amplify_video_thumb/2122264036305666048/img/cDZ_qmvX1DL1UGUz?format=webp&amp;name=small" alt="Misty Rainforest Moss Garden with a Floating Stone" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tanglele0318-563391">Misty Rainforest Moss Garden with a Floating Stone</a></b><br><sub>Qwen 4 Max · @tanglele0318 · 🔖 3</sub><br>An interactive 3D moss terrarium with a hovering stone, fog, rain, light shafts and fireflies, plus sliders for the weather. A landscape designer made it with Qwen4-Max in Qoder, calling Blender over about four rounds.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=minlibuilds-790948">Night-lit Roman Colosseum built from pure code</a></b><br><sub>Qwen 4 · @MinLiBuilds · 🔖 145</sub><br>Two single-attempt scenes of a torch-lit Colosseum from Qwen4-35B-A3B play side by side, contrasting Q8 and Q6 quantizations. The Q8 run has richer arches, stonework and warm-cool lighting.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=superalesha-559213">Rainy Tokyo Ramen Stall Modeled via Blender MCP</a></b><br><sub>Qwen 4 Max · @superalesha · 🔖 32 · <a href="https://x.com/superalesha/status/2120666965060559213">prompt ↗</a></sub><br>A miniature night-time ramen stall with lanterns, a vending machine, glossy wet street and rain, modelled procedurally through Blender MCP by Qwen4-Max. One prompt was run in two coding harnesses and shown side by side.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=analogalok-551530">One-shot tour of a 3D solar system</a></b><br><sub>Qwen 4 · @analogalok · 🔖 6 · <a href="https://x.com/analogalok/status/2128898581436551530">prompt ↗</a></sub><br>Planets, ringed Saturn and a blazing sun appear in a single-file simulation that a locally run Qwen4-35B-A3B wrote in one attempt, with the exact one-line prompt shared.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/loktar00/status/2129731866731155704"><img src="https://pbs.twimg.com/amplify_video_thumb/2129716819573215232/img/A0SSt0SaaulE0e9V?format=webp&amp;name=small" alt="Snowy outdoor skating rink glowing with lights" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=loktar00-155704">Snowy outdoor skating rink glowing with lights</a></b><br><sub>Qwen 4 · @loktar00 · 🔖 5</sub><br>Small skaters glide around an ice rink ringed by pines, a red cabin and strings of bulbs, a low-poly winter scene created by Qwen 4 35B.</td><td width="50%" valign="top"><a href="https://x.com/ItsmeAjayKV/status/2121939161812697367"><img src="https://pbs.twimg.com/amplify_video_thumb/2121937352197386240/img/SzGgQgFs_CEnQ-Dz?format=webp&amp;name=small" alt="Koi pond hidden in an autumn forest" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=itsmeajaykv-697367">Koi pond hidden in an autumn forest</a></b><br><sub>Qwen 4 · @ItsmeAjayKV · 🔖 3</sub><br>Koi ripple an explorable 3D pond while leaves drift down and sunlight filters through orange trees. Qwen4-max-preview built it in one attempt, including controls that jump through time.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/loktar00/status/2130173275489628404"><img src="https://pbs.twimg.com/amplify_video_thumb/2130143230033301505/img/vfMzH7faFdjGQNqj?format=webp&amp;name=small" alt="Snowplow clearing a festive downtown street at night" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=loktar00-628404">Snowplow clearing a festive downtown street at night</a></b><br><sub>Qwen 4 · @loktar00 · 🔖 3</sub><br>A little plow pushes fresh snow along a lit city block with a decorated tree up ahead, a code-rendered winter vignette by Qwen 4 35B.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=stevibe-273721">Sushi animation refined across three feedback rounds</a></b><br><sub>Qwen 4 · @stevibe · 🔖 3</sub><br>Hands shape rice and drape salmon in a procedural 3D sequence, with Qwen4-Max&#x27;s first answer shown beside three revisions made after screenshot and code notes.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/aijoey/status/2129633388369686854"><img src="https://pbs.twimg.com/amplify_video_thumb/2129633358904778752/img/Cxn-_eVCFt_saDsR?format=webp&amp;name=small" alt="Detailed camera rebuilt as an interactive 3D model" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aijoey-686854">Detailed camera rebuilt as an interactive 3D model</a></b><br><sub>Qwen 4 · @aijoey · 🔖 1</sub><br>A digital take on a Sony A7 III sits on a studio turntable with lens detail and viewing controls, refined by Qwen 4 35B with the creator&#x27;s own Three.js skill over a long session.</td><td width="50%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aijoey-597748">Pixel ranger scene animated entirely by physics</a></b><br><sub>Qwen 4 · @aijoey · ♥ 12</sub><br>A side-view pixel world where the hero&#x27;s cape, grass, hanging lanterns and water ripples all move through live simulation instead of sprite sheets, built by Qwen 4.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=loktar00-714160">Torch-lit isometric roguelike dungeon written by Qwen</a></b><br><sub>Qwen 4 · @loktar00 · 🔖 73</sub><br>A tiny explorer moves through dim isometric rooms with hearts, coins and flickering torches, a playable roguelike that Qwen 4 35B generated from a prompt the creator had shared earlier.</td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
