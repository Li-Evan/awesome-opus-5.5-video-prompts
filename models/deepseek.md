# DeepSeek

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/deepseek.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=deepseek)

> Open weights under MIT; DeepSeek says it can rebuild moving 3D scenes from videos with little prompting. Very cheap, though DeepSeek says it still trails the top closed models.

| | |
|---|---|
| **Latest** | V4.1 Flash |
| **Released** | 2026-12-14 |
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

## Community cases (1)

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/MinLiBuilds/status/2125246857760915944"><img src="https://pbs.twimg.com/amplify_video_thumb/2125246417220571136/img/wSkqznQNaNfq-KD6.jpg" alt="Van Gogh&#x27;s Sower rebuilt as a walkable 3D world" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=minlibuilds-915944">Van Gogh&#x27;s Sower rebuilt as a walkable 3D world</a></b><br><sub>DeepSeek · @MinLiBuilds · 🔖 45</sub><br>The Sower becomes an interactive scene from a text prompt alone, built by an anonymous model called HungerG and by DeepSeek-Flash under one setup: HungerG&#x27;s grass sways and its crows scatter, while DeepSeek&#x27;s stay still. The runs took 142 and 101 minutes unaided.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
