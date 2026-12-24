# DeepSeek

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/deepseek.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=deepseek)

> Open weights under MIT; DeepSeek says it can rebuild moving 3D scenes from videos with little prompting. Very cheap, though DeepSeek says it still trails the top closed models.

| | |
|---|---|
| **Latest** | V4.1 Flash |
| **Released** | 2026-09-10 |
| **Status** | Available |
| **By** | DeepSeek |
| **Where to use** | DeepSeek web and app, API deepseek-flash (OpenAI and Anthropic formats), open weights |
| **Pricing** | $0.15 in / $0.60 out per 1M off-peak; double at peak |

## How to prompt DeepSeek

**Formula**

```text
Task: write code that renders a [length] s, [size], [fps] fps video with [Three.js / Blender Python / canvas].
References: [attached stills] - match their [layout / camera / colours].
Timeline:
- 0-[a] s: [...]
- [a]-[end] s: [...]
On-screen text: "[...]"
Rules: every frame depends only on time (no timers, seeded randomness); one command renders the MP4.
Check: render stills at [t1] and [t2] and compare them with the references.
```

**Do**

- Send stills from your reference; the API accepts JPEG, PNG, GIF and WebP images, not video files.
- Thinking is on at high effort by default; use max for complex 3D scenes and low for small fixes.
- Long scene files fit: one reply can run to 384K tokens.
- Run big jobs off-peak; 01:00-04:00 and 06:00-10:00 UTC on weekdays cost double (Chinese holidays excepted).
- DeepSeek has no video prompting guide, so write a normal timed brief with a still-frame check (general practice).

**Avoid**

- Sending a video file as reference; only images are accepted.
- Tuning temperature in thinking mode; it has no effect.
- Using V4-Pro when you have reference images; it cannot see them.

### Syntax examples

Written for this list to show the syntax; results will vary.

**A Chinese brief with reference photos, a repeatable-render rule and a still-frame check.**

```text
任务：用 Three.js 写一段 12 秒、1920x1080、30fps 的视频，渲染成 MP4。
参考：附上两张胡同小院的照片，按它们搭布局和光线。
时间线：
0-4 秒：镜头从胡同口推进院门。
4-9 秒：院里石榴树的影子慢慢移动，表示从清晨到傍晚。
9-12 秒：停在黄昏，屋里亮起一盏灯。
画面文字："一天"
要求：每一帧只由时间决定，随机数固定种子；先出两张静帧，和照片对比。
```

[DeepSeek ↗](https://api-docs.deepseek.com/news/news261214/)

## Community cases (20)

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=samibizconsult-906928">A typed wish bursts into a particle film</a></b><br><sub>DeepSeek 4.1 · @SamiBizConsult · 🔖 131</sub><br>A typed line gives way to a glowing core, a particle storm and a lone monolith before the title card. Left to decide everything, DeepSeek V4.1 Flash wrote a WebGL2 engine driving 262,000 particles with synced sound in 79 minutes, for about $0.78.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1mLJe6fE8i/"><img src="https://i1.hdslb.com/bfs/archive/fb0bd629a63364edfa8c4cc88821665090e9b03c.jpg@640w.webp" alt="Chrome-lettered motion-design showreel from one open brief" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1mlje6fe8i">Chrome-lettered motion-design showreel from one open brief</a></b><br><sub>DeepSeek 4.1 · @comboxx · 🔖 19 · <a href="https://www.bilibili.com/video/BV1mLJe6fE8i/">prompt ↗</a></sub><br>A 15-second motion graphics reel with chrome lettering and an original score, running 900 frames at 60fps. DeepSeek V4.1 Flash built it in DeepSeek Harness (High mode) from a single open-ended brief.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=itsmeajaykv-718958">Mock product ads animated entirely with web code</a></b><br><sub>DeepSeek 4.1 · @ItsmeAjayKV · 🔖 6</sub><br>Animated spots for made-up products, a gem-matching game, an AI planner and a streaming service, built by DeepSeek-V4.1-Flash-1017 using only SVG, CSS and HTML.</td><td width="50%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1XRa56CELL"><img src="https://i1.hdslb.com/bfs/archive/86ec9100841c11bf5e7b980154aa71c2fea2febe.jpg@640w.webp" alt="Following one prompt through DeepSeek&#x27;s layers in 3D" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1xra56cell">Following one prompt through DeepSeek&#x27;s layers in 3D</a></b><br><sub>DeepSeek 4.1 · @Knappy · 🔖 2.1k</sub><br>A 6.5-minute explainer traces a question about why planes get lift through tokens, attention, expert routing, KV cache and sampling until the reply streams out. DeepSeek V4.1 Flash coded the visuals with Three.js and OpenGL.</td><td width="50%" valign="top"><a href="https://x.com/MiaAI_lab/status/2133919984791278036"><img src="https://pbs.twimg.com/amplify_video_thumb/2133919195985276928/img/DM520avsihyE9Vpp?format=webp&amp;name=small" alt="Sunlight to aurora told entirely in shaders" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=miaai_lab-278036">Sunlight to aurora told entirely in shaders</a></b><br><sub>DeepSeek 4.1 · @MiaAI_lab · 🔖 78 · <a href="https://x.com/MiaAI_lab/status/2133920460622422022">prompt ↗</a></sub><br>An 84-second science film follows light from the Sun to Earth&#x27;s magnetic shield and an aurora over a lake. GLSL code draws all the imagery, the audio is synthesised, and it was rendered in 4K on the creator&#x27;s own hardware.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV18rnw61EaA/"><img src="https://i1.hdslb.com/bfs/archive/5793347342f009692d86fa29267f3f9c6e693dd1.jpg@640w.webp" alt="Chibi-guided explainer on coding AI motion graphics" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv18rnw61eaa">Chibi-guided explainer on coding AI motion graphics</a></b><br><sub>DeepSeek 4.1 · @能工智人永不为奴 · 🔖 3.6k</sub><br>An animated explainer with flat motion graphics and chibi mascots on how code-driven AI motion videos work. Claude Opus 5.5 set the storyboard and look, while DeepSeek V4.1 Flash wrote and rendered the whole video for 14.69 yuan in about 30 minutes.</td><td width="50%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1E6ng6EE6t"><img src="https://i1.hdslb.com/bfs/archive/a248049e6b44599bce3c979e0a3f0399969e5630.jpg@640w.webp" alt="Shenzhen&#x27;s 44 years along one 3D street" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1e6ng6ee6t">Shenzhen&#x27;s 44 years along one 3D street</a></b><br><sub>DeepSeek 4.1 · @MakerJackie · 🔖 46</sub><br>A 36-second glide along a 3D street runs from a 1978 fishing village to the 2024 Shenzhen Bay skyline. The creator says DeepSeek V4.1 Flash handled the modeling, camera work, code and final cut.</td><td width="50%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ivanfioravanti-456374">Reference photo rebuilt as lantern-lit Blender night</a></b><br><sub>DeepSeek 4.1 · @ivanfioravanti · 🔖 28 · <a href="https://x.com/ivanfioravanti/status/2119810955219456374">prompt ↗</a></sub><br>From one reference picture, DeepSeek wrote Python that builds lakeside pavilions, lanterns, trees and rippling water procedurally in Blender and renders a 12-second aerial move, using no textures or downloaded models.</td><td width="50%" valign="top"><a href="https://x.com/loktar00/status/2111468860935127532"><img src="https://pbs.twimg.com/amplify_video_thumb/2111468564410486784/img/UTb7y_NklAjM3hTB?format=webp&amp;name=small" alt="Honeybee crawls across a sunflower in macro 3D" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=loktar00-127532">Honeybee crawls across a sunflower in macro 3D</a></b><br><sub>DeepSeek 4.1 · @loktar00 · 🔖 226</sub><br>Macro shots follow a honeybee over a sunflower&#x27;s seed disc before the camera pulls back to the whole bloom against a soft sky. The creator says DeepSeek V4.1 Flash built it in one turn with DeepSeek Harness; the on-screen label reads V4 Flash.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/deepseek_ai/status/2132452701372125495"><img src="https://pbs.twimg.com/amplify_video_thumb/2132451561867767809/img/HTD29DG4hKewj25z?format=webp&amp;name=small" alt="Gilded pelican cyclist staged as a glowing exhibit" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=deepseek_ai-125495">Gilded pelican cyclist staged as a glowing exhibit</a></b><br><sub>DeepSeek 4.1 · @deepseek_ai · 🔖 219</sub><br>DeepSeek&#x27;s demo has V4.1-Flash-1214 rebuild a moving scene in code from a few video references: a metallic pelican on a bicycle, staged like a museum piece with Chinese captions.</td><td width="50%" valign="top"><a href="https://x.com/deepseek_ai/status/2111375646223933650"><img src="https://pbs.twimg.com/tweet_video_thumb/HU0b9EFawAA1w0R?format=webp&amp;name=small" alt="Code-built Forbidden City toured from above" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=deepseek_ai-933650">Code-built Forbidden City toured from above</a></b><br><sub>DeepSeek 4.1 · @deepseek_ai · 🔖 289</sub><br>Red walls, tiled roofs and broad courtyards of a 3D Forbidden City pass under a cloudy sky as the camera moves. DeepSeek posts it as a V4.1-Flash-1017 example of building a whole project.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1bh4b6deey">X-ray 3D V12 engine built by DeepSeek</a></b><br><sub>DeepSeek 4.1 · @清风自如 · 🔖 2.9k</sub><br>A 3D V12 engine in the browser whose casing turns see-through to show the parts inside, set on a dark studio stage. DeepSeek V4.1 Flash built it for a few yuan, using about 59 million tokens at a 99.6% cache hit rate.</td><td width="50%" valign="top"><a href="https://x.com/superalesha/status/2111807210976379052"><img src="https://pbs.twimg.com/amplify_video_thumb/2111806666555686912/img/I1EGT3HBzQkztoCF?format=webp&amp;name=small" alt="Blender rocket climbs from launch pad to orbit" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=superalesha-379052">Blender rocket climbs from launch pad to orbit</a></b><br><sub>DeepSeek 4.1 · @superalesha · 🔖 61</sub><br>A rocket leaves the pad, passes volumetric clouds and coasts above a sunlit Earth. DeepSeek V4.1 Flash built the Blender scene in almost five hours of work, then 768 Cycles frames took 16 hours to render on RTX 3090s.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/MinLiBuilds/status/2125246857760915944"><img src="https://pbs.twimg.com/amplify_video_thumb/2125246417220571136/img/wSkqznQNaNfq-KD6?format=webp&amp;name=small" alt="Van Gogh&#x27;s Sower rebuilt as a walkable 3D world" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=minlibuilds-915944">Van Gogh&#x27;s Sower rebuilt as a walkable 3D world</a></b><br><sub>DeepSeek · @MinLiBuilds · 🔖 45 · <a href="https://x.com/MinLiBuilds/status/2125253648687227135">prompt ↗</a></sub><br>The Sower becomes an interactive scene from a text prompt alone, built by an anonymous model called HungerG and by DeepSeek-Flash under one setup: HungerG&#x27;s grass sways and its crows scatter, while DeepSeek&#x27;s stay still. The runs took 142 and 101 minutes unaided.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV17ExK61E5j/"><img src="https://i0.hdslb.com/bfs/archive/c2ffb48a9c4566d387446fcd4b69dfb40ba56683.jpg@640w.webp" alt="Steampunk street and rain-soaked machine in 3D" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv17exk61e5j">Steampunk street and rain-soaked machine in 3D</a></b><br><sub>DeepSeek 4.1 · @某科学的最终之作20001 · 🔖 442</sub><br>A steampunk district of brick buildings with a bulbous machine standing in the rain, modeled and animated with DeepSeek V4.1 Flash. The maker is an engineering student with no modeling experience who used free credits.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ItsmeAjayKV/status/2097671374693126427"><img src="https://pbs.twimg.com/amplify_video_thumb/2097661142407766016/img/Qc_RpgDZzsFr42ZV?format=webp&amp;name=small" alt="Floating island pagoda from a one-line prompt" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=itsmeajaykv-126427">Floating island pagoda from a one-line prompt</a></b><br><sub>DeepSeek 4.1 · @ItsmeAjayKV · 🔖 17 · <a href="https://x.com/ItsmeAjayKV/status/2097671374693126427">prompt ↗</a></sub><br>DeepSeek-V4.1-Flash answered a one-sentence request with a Three.js diorama: a hovering rock isle carrying a tiered red pagoda, stone steps and dark pines, slowly turning while tiny islets hang in the haze.</td><td width="50%" valign="top"><a href="https://x.com/ItsmeAjayKV/status/2111434381323907105"><img src="https://pbs.twimg.com/amplify_video_thumb/2111433186886737920/img/ENPV2DjRkof03cSv?format=webp&amp;name=small" alt="One-shot Three.js monstera with lifelike leaves" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=itsmeajaykv-907105">One-shot Three.js monstera with lifelike leaves</a></b><br><sub>DeepSeek 4.1 · @ItsmeAjayKV · 🔖 15</sub><br>A potted monstera with split glossy leaves is viewed from several angles beside a control panel. The creator says it came from a single attempt in pure Three.js with no outside assets.</td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1qMUcziE5P/"><img src="https://i2.hdslb.com/bfs/archive/84b6a51b5ecdbc4f02252f807730690c14882373.jpg@640w.webp" alt="Drivable polar expedition scene rendered live in WebGL" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1qmuczie5p">Drivable polar expedition scene rendered live in WebGL</a></b><br><sub>DeepSeek 4.1 · @一万亿美元 · 🔖 544</sub><br>A click on a polar photo sends the camera into it, behind a six-wheeled truck that passes six landmarks in one continuous run until aurora fills the night sky. DeepSeek-4.1-Flash made and edited it in DSH over six turns for 8 yuan, rendering live with Three.js.</td><td width="50%" valign="top"><a href="https://x.com/Mediocrity_Alex/status/2116354536684318921"><img src="https://pbs.twimg.com/amplify_video_thumb/2116354403183771648/img/BFLGmf086D2UtaM4?format=webp&amp;name=small" alt="Animated pelican cycles along a busy beach" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mediocrity_alex-318921">Animated pelican cycles along a busy beach</a></b><br><sub>DeepSeek 4.1 · @Mediocrity_Alex · ♥ 2</sub><br>A pelican in a scarf pedals past a lighthouse, sailboats and a crab, with a fish sitting in its bike basket. It came from a single attempt on a local DeepSeek V4.1 Flash setup in about 20 minutes.</td>
</tr>
</table>

### 🪞 AI on Itself

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=quimedesu-729941">DeepSeek&#x27;s self-portrait song as a particle lyric video</a></b><br><sub>DeepSeek 4.1 · @quimedesu · 🔖 6</sub><br>Kinetic lyrics, particle swarms and glowing orbits run for nearly five minutes, with words lighting up in time. DeepSeek V4.1 Flash wrote a song about itself and animated it in JavaScript, using about 20 million tokens for $0.30; the creator says the music came from YuE2.</td><td width="50%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
