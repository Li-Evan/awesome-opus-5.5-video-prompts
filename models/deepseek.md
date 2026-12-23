# DeepSeek

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/deepseek.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=deepseek)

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

## Community cases (7)

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=samibizconsult-906928">A typed wish bursts into a particle film</a></b><br><sub>DeepSeek 4.1 · @SamiBizConsult · 🔖 131</sub><br>A typed line gives way to a glowing core, a particle storm and a lone monolith before the title card. Left to decide everything, DeepSeek V4.1 Flash wrote a WebGL2 engine driving 262,000 particles with synced sound in 79 minutes, for about $0.78.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1XRa56CELL"><img src="https://i1.hdslb.com/bfs/archive/86ec9100841c11bf5e7b980154aa71c2fea2febe.jpg@640w.webp" alt="Following one prompt through DeepSeek&#x27;s layers in 3D" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1xra56cell">Following one prompt through DeepSeek&#x27;s layers in 3D</a></b><br><sub>DeepSeek 4.1 · @Knappy · 🔖 2.1k</sub><br>A 6.5-minute explainer traces a question about why planes get lift through tokens, attention, expert routing, KV cache and sampling until the reply streams out. DeepSeek V4.1 Flash coded the visuals with Three.js and OpenGL.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1E6ng6EE6t"><img src="https://i1.hdslb.com/bfs/archive/a248049e6b44599bce3c979e0a3f0399969e5630.jpg@640w.webp" alt="Shenzhen&#x27;s 44 years along one 3D street" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1e6ng6ee6t">Shenzhen&#x27;s 44 years along one 3D street</a></b><br><sub>DeepSeek 4.1 · @MakerJackie · 🔖 46</sub><br>A 36-second glide along a 3D street runs from a 1978 fishing village to the 2024 Shenzhen Bay skyline. The creator says DeepSeek V4.1 Flash handled the modeling, camera work, code and final cut.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/loktar00/status/2111468860935127532"><img src="https://pbs.twimg.com/amplify_video_thumb/2111468564410486784/img/UTb7y_NklAjM3hTB?format=webp&amp;name=small" alt="Honeybee crawls across a sunflower in macro 3D" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=loktar00-127532">Honeybee crawls across a sunflower in macro 3D</a></b><br><sub>DeepSeek 4.1 · @loktar00 · 🔖 226</sub><br>Macro shots follow a honeybee over a sunflower&#x27;s seed disc before the camera pulls back to the whole bloom against a soft sky. DeepSeek V4.1 Flash built the 3D scene in a single turn with DeepSeek Harness.</td><td width="33%" valign="top"><a href="https://x.com/superalesha/status/2111807210976379052"><img src="https://pbs.twimg.com/amplify_video_thumb/2111806666555686912/img/I1EGT3HBzQkztoCF?format=webp&amp;name=small" alt="Blender rocket climbs from launch pad to orbit" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=superalesha-379052">Blender rocket climbs from launch pad to orbit</a></b><br><sub>DeepSeek 4.1 · @superalesha · 🔖 61</sub><br>A rocket leaves the pad, passes volumetric clouds and coasts above a sunlit Earth. DeepSeek V4.1 Flash built the Blender scene in almost five hours of work, then 768 Cycles frames took 16 hours to render on RTX 3090s.</td><td width="33%" valign="top"><a href="https://x.com/MinLiBuilds/status/2125246857760915944"><img src="https://pbs.twimg.com/amplify_video_thumb/2125246417220571136/img/wSkqznQNaNfq-KD6?format=webp&amp;name=small" alt="Van Gogh&#x27;s Sower rebuilt as a walkable 3D world" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=minlibuilds-915944">Van Gogh&#x27;s Sower rebuilt as a walkable 3D world</a></b><br><sub>DeepSeek · @MinLiBuilds · 🔖 45</sub><br>The Sower becomes an interactive scene from a text prompt alone, built by an anonymous model called HungerG and by DeepSeek-Flash under one setup: HungerG&#x27;s grass sways and its crows scatter, while DeepSeek&#x27;s stay still. The runs took 142 and 101 minutes unaided.</td>
</tr>
</table>

### 🪞 AI on Itself

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=quimedesu-729941">DeepSeek&#x27;s self-portrait song as a particle lyric video</a></b><br><sub>DeepSeek 4.1 · @quimedesu · 🔖 6</sub><br>Kinetic lyrics, particle swarms and glowing orbits run for nearly five minutes, with words lighting up in time. DeepSeek V4.1 Flash wrote a song about itself and animated it in JavaScript, using about 20 million tokens for $0.30; the creator says the music came from YuE2.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
