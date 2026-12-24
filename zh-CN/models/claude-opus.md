# Claude Opus

[← 全部模型](../../README.zh-CN.md) · [English](../../models/claude-opus.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&lang=zh)

> Anthropic 建议大多数任务都用它。它靠写代码做视频，不直接生成画面；官方称它做 3D、模拟和代码视频比 Opus 5.5 强很多。

| | |
|---|---|
| **最新版本** | 5.6 |
| **发布时间** | 2026-12-21 |
| **状态** | 可用 |
| **厂商** | Anthropic |
| **哪里能用** | claude.ai 付费套餐、Claude Code、API claude-opus-5-6、AWS、Google Cloud、Microsoft Foundry |
| **价格** | API 每百万 token：输入 $4，输出 $20 |

本列表中 2026 年 12 月 21 日之前的案例大多用 Opus 5.5，个别按原帖写的版本标注。在欧盟和欧洲经济区，Claude Motion 导出的视频不带配音。

## Claude Opus 提示词怎么写

**公式**

```text
<任务>用代码（[Remotion / HyperFrames / Three.js / Blender]）做一条 [时长] 秒、[16:9 / 9:16]、[1920x1080]、[30] fps 的视频，渲染成 MP4。</任务>
<观众>[给谁看、在哪播、看完要记住什么]</观众>
<分镜>
0-[a] 秒：[画面上有什么、怎么动]
[a]-[b] 秒：[下一段]
[b]-[结尾] 秒：[收尾画面，停 1-2 秒]
</分镜>
<画面文字>"[原样文字 1]" / "[原样文字 2]"</画面文字>
<风格>[配色、字体、镜头、节奏]</风格>
<检查>每一帧只由时间决定。每段先渲一张静帧自己看，改掉遮挡和截断的文字，再渲染整片。</检查>
Make visuals look better.
```

**要这样写**

- 先用默认的 medium 思考强度；简单动效可以试 low，3D 或物理场景做不好再调高。
- 那句画面要求大约多花 15%–40% 输出 token，耗时也长得多，打草稿时可以不加。
- 场景代码很长时，把 max_tokens 设到 128,000 并用流式输出，免得代码被截断。
- 字体、配色、运镜和节奏都写清楚；不提要求时画面会很朴素。
- 用 Claude Motion（Team、Enterprise 版）时，写清给谁看、在哪播、多长，并附上报告、数据或图片。
- 每一帧只按时间算出来：别用定时器、CSS 过渡和没固定种子的随机数（通用经验）。

**别这样写**

- 让它把推理过程写进回复里，可能被拒绝。
- 指望 Claude Motion 生成实拍画面或真人；它只会用代码画，或用你上传的素材。
- 只说“做个酷炫视频”，不给时长、尺寸和分镜（通用经验）。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**用 XML 标签把任务、分镜、文字和渲染要求分开；拆解视图让它有真正的 3D 可做。**

```text
<task>20 s, 1920x1080, 30 fps, Three.js: how a lighthouse turns one small lamp into a beam seen far out at sea.</task>
<beats>
0-4 s: dusk sea and a dark tower; the lamp clicks on.
4-12 s: the camera flies into the lantern room; the Fresnel lens opens into an exploded view, light drawn as thin amber lines.
12-17 s: rays leave the lens side by side and sweep across the water.
17-20 s: a small boat catches the beam; hold.
</beats>
<on_screen_text>"One lamp" / "Rings of glass" / "One beam"</on_screen_text>
<render>Every frame depends only on time. Export MP4.</render>
Push the lighting and glass materials until the lens looks real.
```

**Claude Motion 的写法：在哪播、多长、附什么数据、最后一句说什么。**

```text
For the opening screen at our all-hands: 45 s, 16:9. Turn the attached support-ticket CSV into an animated chart story: tickets per week, the week 7 spike, the fix. Calm voiceover and a light synth bed. End on: "Week 7 was the bug. Week 9 was the fix."
```

[官方提示指南 ↗](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) · [Claude Opus ↗](https://www.anthropic.com/claude/opus)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 撕掉一角的二维码为什么还能扫

Agent 的系统提示词已经管好分镜和复查时，一句话给出时长和要回答的问题就够了。

```text
Make a 30-second explainer video on how a QR code still scans with a corner torn off.
```

<details><summary>中文译文</summary>

```text
做一个 30 秒的讲解视频：二维码撕掉一角后，为什么还能扫出来。
```

</details>

<sub>[Anthropic Skills: Managed Agents quickstarts](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/claude-api/shared/managed-agents-quickstarts/video-explainer-maker.md?plain=1#L99) · [Apache-2.0](https://github.com/anthropics/skills/blob/main/skills/claude-api/LICENSE.txt) · 提示词原样复制。官方快速上手里，它发给一个带系统提示词的 Agent（系统提示词这里没有收录），由后者分镜、渲染和复查。</sub>

### 切线沿抛物线滑动

点名实现机制（数值追踪器），让斜率实时变化，而不是画几条静止的切线。

```text
Build a Manim scene that shows a parabola on axes with a tangent line moving along the curve, using a tracker so the slope changes dynamically.
```

<details><summary>中文译文</summary>

```text
做一个 Manim 场景：坐标轴上画一条抛物线，一条切线沿曲线移动，用数值追踪器（tracker）让斜率动态变化。
```

</details>

<sub>[Generative Manim benchmark and datasets](https://github.com/marcelo-earth/generative-manim/blob/1c29130b516ffa492914b63be3049a6c92716a1d/training/benchmarks/tasks/core_v1.jsonl#L3) · [Apache-2.0](https://github.com/marcelo-earth/generative-manim/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 单位圆上的角画出正弦曲线

要的是两个视图之间的联系——角在动、值投到图上，而不是两张各画各的图。

```text
Explain the link between the unit circle and the sine graph by animating an angle on the circle and projecting its sine value onto a graph.
```

<details><summary>中文译文</summary>

```text
通过动画展示圆上的一个角，并把它的正弦值投影到函数图像上，讲清单位圆和正弦曲线之间的关系。
```

</details>

<sub>[Generative Manim benchmark and datasets](https://github.com/marcelo-earth/generative-manim/blob/1c29130b516ffa492914b63be3049a6c92716a1d/training/benchmarks/tasks/core_v1.jsonl#L5) · [Apache-2.0](https://github.com/marcelo-earth/generative-manim/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 黎曼矩形越分越细逼近面积

说清随时间变化的是什么、要让人看懂什么，做极限动画有这两点就够了。

```text
Create a scene that graphs a positive function and refines Riemann rectangles over time to show how the area estimate improves.
```

<details><summary>中文译文</summary>

```text
做一个场景：画出一个正函数的图像，随时间不断细分黎曼矩形，展示面积估计如何越来越准。
```

</details>

<sub>[Generative Manim benchmark and datasets](https://github.com/marcelo-earth/generative-manim/blob/1c29130b516ffa492914b63be3049a6c92716a1d/training/benchmarks/tasks/core_v1.jsonl#L6) · [Apache-2.0](https://github.com/marcelo-earth/generative-manim/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 环绕运镜看清一张三维曲面

给运镜一个目的（从多个角度看清形状），而不是泛泛要求旋转。

```text
Render a 3D surface on axes and move the camera so the viewer can appreciate the shape from multiple angles.
```

<details><summary>中文译文</summary>

```text
在坐标轴上渲染一张三维曲面，并移动相机，让观众能从多个角度看清它的形状。
```

</details>

<sub>[Generative Manim benchmark and datasets](https://github.com/marcelo-earth/generative-manim/blob/1c29130b516ffa492914b63be3049a6c92716a1d/training/benchmarks/tasks/core_v1.jsonl#L8) · [Apache-2.0](https://github.com/marcelo-earth/generative-manim/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 像杂志封面一样开场

点名模板，再按出场顺序描述每个元素怎么动，并禁止假文和占位图。

```text
Use the Bold Poster Frame template to open my deck like a magazine cover — a mono kicker with a red rule drawing across, a giant tilted display figure, a three-line headline rising line-by-line (the middle line in red), and an italic serif standfirst. Preserve the template's print-poster signature, use real content, and avoid lorem ipsum or placeholder images.
```

<details><summary>中文译文</summary>

```text
使用 Bold Poster Frame 模板，把我的演示开场做得像杂志封面——等宽字体的引题加一条划过的红线，一个巨大倾斜的展示数字，三行标题逐行升起（中间一行为红色），以及一段斜体衬线导语。保留模板的印刷海报风格，使用真实内容，避免假文和占位图片。
```

</details>

<sub>[html-video templates](https://github.com/nexu-io/html-video/blob/016f888f19478e8a6df374b52f06e566da2e89a3/templates/frame-bold-poster/SKILL.md?plain=1#L34) · [Apache-2.0](https://github.com/nexu-io/html-video/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 本周指标做成跳数柱状图

要求喂真实数据、只放少数几根柱子，这两点决定指标短片能不能看懂。

```text
Use the Data Rollup Frame to show my weekly metrics as a bar chart where the bars grow from zero and the numbers count up to their real values. Feed it the actual data; keep it to a handful of bars. This is a Remotion-enhanced data frame — the animation should make the figures feel alive.
```

<details><summary>中文译文</summary>

```text
使用 Data Rollup Frame，把我的本周指标做成柱状图：柱子从零长起，数字滚动到真实值。给它真实数据，柱子控制在几根之内。这是一个 Remotion 增强的数据画面——动画应让这些数字显得鲜活。
```

</details>

<sub>[html-video templates](https://github.com/nexu-io/html-video/blob/016f888f19478e8a6df374b52f06e566da2e89a3/templates/frame-data-rollup/SKILL.md?plain=1#L32) · [Apache-2.0](https://github.com/nexu-io/html-video/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 不许追问的 15 秒发布短片

一段话写全需求，末尾加一句「别问我，自己定」；原文用它对两套框架各跑一次做对比。

```text
Make a 15-second 1920x1080 launch video for a fictional note-taking app called Inkwell (tagline: "Write it down. Find
it later."). Logo reveal, three short feature lines, then an end card with the tagline. No voice. Render the final MP4
to out.mp4 in this folder. Don't ask me questions; make the choices yourself.
```

<details><summary>中文译文</summary>

```text
为一个虚构的笔记应用 Inkwell 做一支 15 秒、1920x1080 的发布短片（标语：“Write it down. Find it later.”）。标志揭示、三行简短的功能文案，最后是带标语的结尾卡。不要配音。把最终 MP4 渲染到本文件夹的 out.mp4。别问我问题，自己做决定。
```

</details>

<sub>[HyperFrames guides](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/guides/hyperframes-vs-remotion.mdx?plain=1#L19-L21) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 在创始人口播上叠数据卡片

逐张卡片写清什么时候出现、人物怎么让位，原始素材一帧不改。

```text
Package ./founder-clip.mp4 with designed graphic overlay cards synced to the transcript. 9:16 portrait, warm-paper style. Open with a fullscreen kicker + title hook, drop a lower-third when she names the company, a data callout card counting up the "200+ teams / $1.2M ARR" stat, and a pull-quote card for the strongest line. Speaker stays full-bleed under the cards; shrink her into a corner PiP while the data card holds. The clip plays untouched underneath.
```

<details><summary>中文译文</summary>

```text
给 ./founder-clip.mp4 做包装，加上与字幕稿同步的设计感图形叠加卡片。9:16 竖屏，暖纸风格。开场用全屏的引题加标题钩子；她提到公司名时落下一个下三分之一字幕条；一张数据卡把“200+ teams / $1.2M ARR”这个数字滚动累加出来；再用一张金句卡呈现最有力的那句话。卡片下方讲述者保持满屏；数据卡停留时把她缩成角落里的画中画。底下的原片原样播放，不做任何改动。
```

</details>

<sub>[HyperFrames guides](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/guides/captions-and-recuts.mdx?plain=1#L94) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 按人声逐词对齐的纯文字歌词视频

要求转写人声拿逐词时间，副歌的词踩重拍砸入，光靠文字撑起整支视频。

```text
30-second 1080x1920 lyric video from ./song.mp3 (pick the strongest 30-second section — a verse into the hook). Transcribe the vocals for word timing. Lines rise in one at a time on the beat, big condensed type on a dark grain background; the hook lands with each word punching in on its downbeat. Keyword in each line highlighted in acid green. No photos — typography only. No TTS.
```

<details><summary>中文译文</summary>

```text
用 ./song.mp3 做一支 30 秒、1080x1920 的歌词视频（挑最有力的 30 秒段落——从主歌进副歌）。转写人声获取逐词时间。歌词一行一行踩着节拍升起，大号窄体字放在深色颗粒背景上；副歌落下时每个词在各自的重拍上猛推进来。每行的关键词用荧光绿高亮。不要照片——只用文字排版。不要 TTS。
```

</details>

<sub>[HyperFrames guides](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/guides/music-to-video.mdx?plain=1#L76) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 踩着合成器节拍硬切的宣传短片

没给音乐就描述要生成什么曲子，再让每一次切换和闪烁都踩它的节拍。

```text
15-second 1080x1080 kinetic promo. No track supplied — generate one: driving synthwave, high energy. Cut hard on the beat: full-frame word cards ("FASTER", "SHARPER", "SHIP IT") slam in on downbeats, alternating black/white with inverted type, a glitch flash on each phrase change. End on the wordmark "NOVA" holding with a subtle ambient idle. No TTS.
```

<details><summary>中文译文</summary>

```text
一支 15 秒、1080x1080 的动态宣传片。不提供音乐——自己生成一段：驱动感强的合成器浪潮，高能量。踩着节拍硬切：全画面单词卡（“FASTER”“SHARPER”“SHIP IT”）在重拍上砸入，黑白底交替、文字反色，每次换乐句时来一下故障闪烁。最后定格在字标“NOVA”上，带轻微的环境待机动效。不要 TTS。
```

</details>

<sub>[HyperFrames guides](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/guides/music-to-video.mdx?plain=1#L81) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 给外行看的 30 秒 HTTPS 讲解

先说受众和唯一要记住的一句话，再定一镜一意和配色，30 秒就不会铺得太散。

```text
Make a ~30-second 1920x1080 explainer on how HTTPS keeps a request private, for a non-technical audience — the takeaway: your data is sealed before it leaves the browser. Concept angle: one idea per scene, big geometric type, a simple lock-and-key diagram as the centerpiece (swap the metaphor with the topic). Near-black ink on off-white with a deep-blue accent. Female TTS voice, warm and clear. Embedded captions, key terms highlighted in the accent color.
```

<details><summary>中文译文</summary>

```text
做一支约 30 秒、1920x1080 的讲解视频，向非技术观众讲 HTTPS 如何让请求保持私密——要记住的结论是：数据在离开浏览器之前就已经封好了。按“讲清一个概念”的思路组织：每个场景只讲一个点，大号几何字体，中心是一个简单的锁与钥匙示意图（换话题时换比喻）。米白底上的近黑墨色配深蓝点缀。女声 TTS，温暖清晰。内嵌字幕，关键术语用强调色高亮。
```

</details>

<sub>[HyperFrames guides](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/guides/faceless-explainer.mdx?plain=1#L136) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 从一个 PR 讲清 bug 修复

把叙事顺序定死（现象、根因、一行修复），点名代码差异组件，用字幕代替旁白。

```text
Make a ~40-second 1920x1080 fix-explainer from [PR URL], for developers. Fix angle: state the bug's symptom first, then the root cause, then the one-line fix on the `code-diff` block. End on version + repo URL. No narration, kinetic captions.
```

<details><summary>中文译文</summary>

```text
根据 [PR URL] 做一支约 40 秒、1920x1080、面向开发者的修复讲解视频。按修 bug 的顺序讲：先说 bug 的现象，再说根因，最后在 `code-diff` 模块上展示那一行修复。结尾打出版本号和仓库 URL。不要旁白，用动态字幕。
```

</details>

<sub>[HyperFrames guides](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/guides/pr-to-video.mdx?plain=1#L81) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 沿一条时间线一镜到底的产品宣传片

长片写法：用运镜约定（扫过、停住、不切镜）和三个常驻元素，把一堆效果串成一部片子。

```text
Make a ~60-second 1920x1080 promo film for HyperFrames — the open-source framework that turns hand-authored HTML and GSAP animation into deterministic, frame-accurate video. The film's concept IS the product: the viewer travels along one literal timeline — the thing HyperFrames is built on — from the first typed character to the finished MP4. Everything true, nothing invented: real catalog counts, real cloud regions, real product surfaces.

**Design system: the provided `frame.md` is the single source of brand truth — read it first and obey it exactly.** It is the real HyperFrames brand (by HeyGen), dark-first: flat near-black ground (`--page-bg` `#0a0a0a`), greyscale text hierarchy (`#fafafa` / `#a1a1aa` / `#71717a`), and **mint `#3CE6AC` used sparingly as the single accent — mint means go / primary / active**. The mint→cyan gradient (`#3CE6AC → #00E3FF`) appears in exactly one place in the whole film: the final CTA lockup. Typography from the file: **ABC Solar Display 700** for the display lockups ("WRITE HTML." / "WRITE HTML. RENDER VIDEO."), **TT Norms Pro** for everything else, **TT Norms Pro Mono** for all machine-flavored text (code, commands, timecodes, counts, region labels) with `tabular-nums`. Sentence case everywhere except small uppercase letter-spaced eyebrows. Glass surfaces use the file's `--glass-*` tokens with real backdrop blur. Radii, borders, shadows, and easing curves come from the file's tokens (`--ease-out-quint` entrances, `--ease-spring` count-bumps). Font files are provided as woff2 assets — bundle them, don't fetch from the network.

**Cinematography contract (the most important section — this is what the film lives or dies on):**
- ONE continuous camera journey with a dwell-and-sweep rhythm. The whole film is a single wide world (one large scene space) that the camera dollies across — left to right, with occasional push-ins and one descent — in one unbroken move with NO hard cuts anywhere except inside the two sanctioned seam moments named below. The rhythm: the camera SWEEPS between regions, then eases to a genuine REST at each region's hero moment — a full stop of roughly 1.5–2.5 seconds while the main point lands (the hero count completing, the kicker stamping, the spoken caption line, the check completing) — then accelerates away. The dwell is what gives the sweep meaning: without the rest, emphasis dies mid-motion. During a dwell the WORLD keeps resolving (counters tick, labels stamp, secondary motion continues) — the camera rests, the film never freezes.
- Scene changes happen by ARRIVING, not cutting. The next region is already visible at the edge of frame before the camera reaches it; the previous region exits by parallax, not by fade-out.
- NO slideshow tells: no element cluster that fades in centered, sits, and fades out; no region that reads as a static slide while the camera happens to pass; no motion that is just shaking or idling in place. Motion = the camera's travel + elements entering along the direction of travel + elements the camera hands off between regions.
- Three persistent elements thread the ENTIRE film and are never absent:
  1. **The wire** — a 3px ink-colored horizontal line, the literal timeline. It is the film's spine: every region hangs off it, the camera follows it, and it visibly continues into the next region at all times. It may bend, split into tracks, become a waveform, arc across a map, spiral into 3D — but it is always the same continuous line.
  2. **The ruler** — a thin frame-ruler chrome strip across the top: tick marks, a running timecode, and a playhead marker that advances in sync with the film's actual playback time (at t=30s the playhead is at 30s). The ruler is the product's own UI language and it never leaves.
  3. **The clip card** — the `<div class="clip">` typed in the opening travels the whole journey: it slides onto the wire as a clip chip after being typed, rides ahead of the camera between regions (handing itself off — visible leaving one region and arriving in the next), and is the thing that finally renders at the end. It is the protagonist. **The chip sits ON the wire at every moment: bind its position to the wire's actual path geometry (sample the drawn path, seek-safe), never keyframe it independently — through every bend, arc, waveform, and dive, the chip visibly hugs the line. A chip floating off-path breaks the story.**

**Message, stated once:** "Write HTML. Render video." — opening hook and closing lockup. Arc: Type → Mount → Measure → Everywhere → Material → Surface → Rhythm → Depth → Render. Audience: developers evaluating a programmable video tool. Mood: focused build-up that keeps accelerating, resolving confident and warm at the render.

**Direction (every region obeys it):**
- Brand restraint per `frame.md`: the world is greyscale-on-near-black; `ground` `#0a0a0a` and mint `ink` `#3CE6AC` are declared as the two composition variables. The wire, the playhead, active chips, and each region's single hero accent are mint; everything else is the greyscale text/border hierarchy. No other hue anywhere — except cyan `#00E3FF`, which exists only inside the one sanctioned mint→cyan gradient on the final CTA.
- VO-paced reveals: each region's elements land on their spoken cues as the camera arrives; secondary elements keep resolving while the camera is present; the region is complete just as the camera accelerates away.
- Permanent chrome: the ruler (persistent element 2) plus a faint ink grid at ~8% opacity over the ground, everywhere in the world.
- Density: every region fills three roles — one focal element at display scale, at least two supporting elements on their own cues, and the chrome/wire. Asymmetric compositions; display type ~a tenth of frame width; three depth layers with parallax between them (foreground elements slide past faster than the wire plane, backdrop slower — the parallax is what sells the continuous travel).
- Negative list: no purple-blue AI gradients, no bokeh, no real browser/OS chrome screenshots, no stock photography, no third hue, no unseeded randomness, no static holds mid-film (the only near-still moment is the final lockup breath).
- SFX from the media pipeline's library on the visual hits: keystrokes at the opening, a soft whoosh at each region handoff, ticks on counters and beat cuts, one riser into the render moment, one stamp on the lockup. All under the VO.

**The journey (regions along the wire, ~timings; the camera flows through these, they are NOT cuts):**

**Type (0–7s).** Black-on-charcoal close-up: a cursor types real HyperFrames markup character by character — `<div class="clip" data-start="0" data-duration="4">` and a `gsap.timeline({ paused: true })` line. As the typed line completes, the text's baseline extends and becomes **the wire** — the underline literally grows into the timeline and the camera begins its dolly along it. The typed div folds into a compact clip chip (persistent element 3) that drops onto the wire. Kinetic display type states "WRITE HTML." as the travel begins.

**Mount (7–14s).** Traveling along the wire: it splits into three parallel track lanes; clip chips slide in along the direction of travel and seat onto the lanes on their spoken cues (audio track chip, video track chip, our protagonist chip among them). Small mono labels (`data-start`, `data-track-index`) tag themselves onto chips as the camera passes. The lanes merge back to one wire as the camera accelerates out.

**Measure (14–21s).** The wire becomes a chart baseline (same line, same thickness — no cut): adapt the **`data-chart` registry block** — six labeled bars rise from the wire itself on spoken cues while a hero numeral counts up beside them in huge tabular mono: **50+ CATALOG BLOCKS** (the real registry count; supporting chips: 19 AGENT SKILLS · 7 RUNTIME ADAPTERS — also real). The bars recede by parallax as the camera moves on; the tallest bar's top edge hands off into the next region's horizon.

**Everywhere (21–28s).** The wire arcs and the ground falls away: adapt the **`world-map` registry block** — the dotted world map scrolls beneath while the wire becomes a great-circle route arcing across it. Real render infrastructure, truthfully labeled: pulses light up at AWS and Google Cloud regions (US-EAST-1 · EU-WEST-1 · AP-SOUTH-1) with a "CLOUD RENDER · LAMBDA + CLOUD RUN" kicker — HyperFrames' actual deploy targets. The map fades away as the wire descends into the next region — the pulses hold their size until the fade; nothing on the map ever shrinks.

**Material (28–39s).** The wire threads into a working canvas where footage is the material on the timeline: a real talking-head clip (generate a short clip of a person speaking one neutral line via the media pipeline's avatar video generation — it is material being processed, not a testimonial; **transcode it to HEVC `hvc1`** so the automatic proxy subsystem carries preview) sits as a clip on the wire. The order of operations IS the story: as the camera arrives and BEFORE the person speaks, the framework mattes the footage — **the background peels away via background removal**, sliding off along the travel direction and leaving the cutout standing alone on the brand ground. THEN they speak, and the main **keywords of their own line — derived from the clip's transcription — land word-synced as huge display text BEHIND the cutout**, each keyword slamming in on its spoken moment with the subject's silhouette occluding it (the two-layer text-behind-subject plate); style the keyword type by adapting a bold **catalog caption component** (`caption-kinetic-slam` or similar) at display scale. A designed lower-third chip renders behind the subject. The clip's own audio ducks the BGM briefly; the VO resumes as the camera pulls away and the worked footage recedes by parallax.

**Surface (39–45s).** SANCTIONED SEAM #1: the camera pushes through an **`sdf-iris` shader transition** — the iris opens ONTO the continuation of the same wire (the wire is visible through the iris throughout; this is a lens the journey passes through, not a cut). Inside: frosted-glass inspector panels (real translucency — blur over what's behind; the product's Studio design language) hover above the wire carrying live values (`ease: power3.out`, a color token, an fps readout), over a **generated-artwork backdrop** — a flat abstract mural evoking motion trails, generated **palette-neutral (grayscale) and duotoned live by CSS** from the two variables so it re-skins with everything else. **The mural is a full-frame, screen-fixed backdrop: it never moves on screen — the widening iris circle alone reveals it already in place at full frame, it holds dead still while the wire, glass, and chip travel in front of it, and it exits by fading out. It must never slide, and the iris lens itself must render only its glowing ring — fully transparent outside the circle, no visible container.** Drifting `data-*` tags ride between mural and glass, clear of all text.

**Rhythm (45–52s).** The wire becomes a waveform: **resolve the BGM first, run `hyperframes beats` on it, and drive this region on the detected grid** — the waveform pulses and compact media cards (a lyric line, a photo card, a chart flash) snap onto the wire on real analyzed beats while the camera keeps traveling; each snap gets a tick SFX. At least six beat-hits. SANCTIONED SEAM #2: the beat-hits may hard-cut card content ON the beat — the sanctioned exception, because the camera itself never stops moving through them.

**Depth (52–56s).** The wire spirals off the flat plane into real 3D — a **Three.js scene via the frame adapter** (never CSS fake-3D): the camera descends following the wire as it coils around a rim-lit faceted form (ink material on charcoal), mono axis readouts landing on cue, then rises back to the plane with the wire leading the way out. The coil winds up out of the wire and collapses back onto it — its ends never float cut off in mid-air — and the protagonist chip joins the 3D scene for the crossing: it rides the wire straight through the coil's loops and passes behind the form with true depth occlusion, never floating over the geometry as a flat overlay.

**Render (56–60s).** The wire's end plugs into a render chip; the protagonist clip card from the opening arrives (callback — same chip, having traveled the whole film) and snaps into it. A **seeded confetti burst** fires — mulberry32, **seed 42, each piece holding position for exactly two frames before stepping** (stop-motion feel) — and the VO lands the honest punchline: identical on every render, because determinism is the whole point. "WRITE HTML. RENDER VIDEO." locks up with the install line `npx skills add heygen-com/hyperframes`. The camera finally eases to rest — the film's only true stillness, one breath before the end.

**Copy, quoted exactly:** opening "WRITE HTML." · stats "50+ CATALOG BLOCKS", "19 AGENT SKILLS", "7 RUNTIME ADAPTERS" · map kicker "CLOUD RENDER · LAMBDA + CLOUD RUN" · closing "WRITE HTML. RENDER VIDEO." + `npx skills add heygen-com/hyperframes`. The Material region's spoken line and typed code are yours to make real and legible — no lorem ipsum, no invented product claims anywhere.

**Technique, pinned:** continuous world-camera via GSAP transforms (the dolly is the film); parallax layers in every region; `data-chart`, `world-map`, `sdf-iris`, and a caption component adapted from the registry; per-character typing at the open; matched-motion handoffs at every region boundary (the wire IS the match); full footage pipeline (generated clip → HEVC → auto-proxy → background removal → lower-third → word-synced captions); real beat grid from `hyperframes beats`; real Three.js via the frame adapter; seeded two-frame-hold confetti; SFX on hits; VO-paced reveals throughout.

**Variables:** expose `ground` (default `#0a0a0a`) and `ink` (default `#3CE6AC`) as composition variables on the single root file, bound via CSS custom properties everywhere (including the duotoned mural), so one `--variables` call re-skins the entire journey. It will be rendered twice: the default brand palette, and a second full render with `{"ground":"#0d1420","ink":"#c8ff3d"}`.

**Architecture constraint (technical):** single composition file — one `index.html`, one variable scope. The world is one wide scene space traversed by a camera transform; regions may still be timed `class="clip"` sections synchronized to the camera's arrival (so capture stays efficient), but their positions form one continuous world and the wire + ruler + protagonist chip layers persist across 100% of the film. No `data-composition-src` sub-files.

**Voice & music:** confident, energetic female narration — Kokoro `af_sky`, passed explicitly via `--voice` — riding the journey's momentum (the VO never waits for the camera; the camera arrives on the VO). Driving, beat-forward electronic BGM from the catalog at the engine's default narration-bed volume; the same track feeds the Rhythm region's beat analysis.

**Negatives:** no hard cuts outside the two sanctioned seams; no static regions; no shaking or idle-in-place motion passed off as energy; no hue beyond mint (cyan only inside the one CTA gradient) — and per the brand file, no purple-blue SaaS gradients ever; no stock footage or photography; no fictional stats, projects, or testimonials — every number and label must be true of HyperFrames today; no real OS/browser chrome; no unseeded randomness; none of the film is silent.
```

<details><summary>中文译文</summary>

```text
为 HyperFrames 做一支约 60 秒、1920x1080 的宣传片。HyperFrames 是一个开源框架，能把手写的 HTML 和 GSAP 动画变成确定性的、逐帧精确的视频。这支片子的概念就是产品本身：观众沿着一条实实在在的时间线前进（HyperFrames 正是建立在这条时间线之上），从敲下的第一个字符一直走到最终导出的 MP4。全部是真的，不许编造：真实的组件目录数量、真实的云区域、真实的产品界面。

**设计系统：提供的 `frame.md` 是品牌信息的唯一依据，先读它，并严格照做。** 它是真实的 HyperFrames 品牌（出自 HeyGen），深色优先：平整的近黑底色（`--page-bg` `#0a0a0a`），灰阶的文字层级（`#fafafa` / `#a1a1aa` / `#71717a`），以及**薄荷绿 `#3CE6AC` 作为唯一强调色、克制使用（薄荷绿代表通行 / 主要 / 激活）**。薄荷绿到青色的渐变（`#3CE6AC → #00E3FF`）全片只出现在一个地方：最后的行动号召定版。字体按文件来：定版大标题用 **ABC Solar Display 700**（"WRITE HTML." / "WRITE HTML. RENDER VIDEO."），其他一律用 **TT Norms Pro**，所有机器味的文字（代码、命令、时间码、计数、区域标签）用 **TT Norms Pro Mono** 并开启 `tabular-nums`。除了小号大写、加宽字距的眉题之外，全部只在句首大写。玻璃质感的面用文件里的 `--glass-*` 变量，带真实的背景模糊。圆角、边框、阴影和缓动曲线都取自文件里的变量（入场用 `--ease-out-quint`，计数跳动用 `--ease-spring`）。字体文件以 woff2 素材提供，打包进来，不要从网络拉取。

**运镜约定（最重要的一节，片子成败全看它）：**
- 一镜到底的连续运镜，节奏是「扫过、停驻」。整部片子是一个很宽的世界（一个大场景空间），摄影机在里面推轨前进：从左到右，偶尔推近，有一次下降，一气呵成。除下面点名允许的两处接缝外，任何地方都不许硬切。节奏是：摄影机在区域之间快速扫过，到每个区域的高光时刻缓缓停下、真正静止，大约停 1.5–2.5 秒，让要点落地（主计数数完、眉题盖章、旁白那句字幕、对勾打完），然后加速离开。停驻让扫动有了意义：没有停顿，重点会在运动中途丢掉。停驻时世界仍在继续推进（计数器跳动、标签盖上、次要动作继续）：停的是摄影机，画面从不冻住。
- 换场靠「抵达」，不靠切镜。摄影机到达之前，下一个区域已经在画面边缘露出来；上一个区域靠视差退场，而不是淡出。
- 不许有幻灯片的痕迹：不要一组元素在正中淡入、停着、再淡出；不要某个区域看起来像一张静止幻灯片、摄影机只是碰巧经过；不要原地抖动或空转的动作。运动 = 摄影机的行进 + 沿行进方向进场的元素 + 摄影机在区域之间传递的元素。
- 三个常驻元素贯穿全片，从不缺席：
  1. **那根线**：一条 3px、墨色的水平线，就是字面意义上的时间线。它是全片的脊梁：每个区域都挂在它上面，摄影机跟着它走，任何时候都能看到它延续到下一个区域。它可以弯曲、分成多轨、变成波形、在地图上划出弧线、盘旋进 3D，但始终是同一条连续的线。
  2. **标尺**：顶部一条细细的帧标尺界面条，有刻度、走动的时间码，以及一个与影片实际播放时间同步前进的播放头（t=30s 时播放头就在 30s 处）。标尺是产品自己的界面语言，从不离场。
  3. **片段卡**：开场打出来的 `<div class="clip">` 走完整段旅程：打完后变成一张片段小卡滑到线上，在区域之间跑在摄影机前面（自己完成交接：看得到它离开一个区域、到达下一个区域），最后被渲染出来的也是它。它是主角。**这张小卡任何时刻都坐在线上：把它的位置绑定到线的实际路径几何上（对画出来的路径取样，支持任意跳帧），绝不单独给它打关键帧。经过每一次弯曲、弧线、波形和俯冲，小卡都明显贴着线走。小卡一旦飘离路径，故事就断了。**

**核心信息，只说一次：** "Write HTML. Render video."，用作开场钩子和结尾定版。叙事弧线：Type → Mount → Measure → Everywhere → Material → Surface → Rhythm → Depth → Render（打字 → 挂载 → 度量 → 无处不在 → 素材 → 表层 → 节奏 → 纵深 → 渲染）。受众：正在评估可编程视频工具的开发者。情绪：专注地层层推高、不断加速，最后在渲染时刻落在自信而温暖的收束上。

**导演要求（每个区域都要遵守）：**
- 按 `frame.md` 保持品牌克制：整个世界是近黑底上的灰阶；`ground` `#0a0a0a` 和薄荷绿 `ink` `#3CE6AC` 声明为两个合成变量。线、播放头、激活中的小卡、每个区域唯一的主强调点用薄荷绿；其余全部是灰阶的文字和边框层级。任何地方都不许出现其他颜色，唯一例外是青色 `#00E3FF`，它只存在于结尾行动号召那一处被允许的薄荷绿到青色渐变里。
- 跟着旁白节奏揭示：每个区域的元素在摄影机到达时按旁白点位落位；摄影机停留期间次要元素继续推进；摄影机加速离开时，这个区域正好完成。
- 常驻界面元素：标尺（常驻元素 2），再加一层覆盖整个世界的、约 8% 不透明度的淡墨色网格。
- 密度：每个区域都填满三个角色：一个展示级大小的焦点元素、至少两个按各自点位出现的辅助元素，以及界面条和那根线。不对称构图；展示字约为画面宽度的十分之一；三层纵深，层间有视差（前景元素滑得比线所在平面快，背景更慢，正是视差让连续行进可信）。
- 禁用清单：不要蓝紫色的 AI 渐变、不要散景光斑、不要真实浏览器或系统界面的截图、不要图库照片、不要第三种颜色、不要没有种子的随机、片子中段不许静止画面（唯一接近静止的时刻是结尾定版的那一口气）。
- 在视觉重点上用素材管线音效库里的音效：开场的按键声、每次区域交接一声轻柔的呼啸、计数器和节拍切换的嘀嗒、进入渲染时刻的一段上升音、定版时一声盖章。全部压在旁白之下。

**旅程（沿线分布的区域和大致时间；摄影机流畅地穿过它们，它们不是切镜）：**

**打字（0–7s）。** 炭灰底上的黑色特写：光标逐个字符敲出真实的 HyperFrames 标记：`<div class="clip" data-start="0" data-duration="4">` 和一行 `gsap.timeline({ paused: true })`。这一行打完时，文字的基线向外延伸，变成**那根线**：下划线真的长成了时间线，摄影机开始沿着它推进。打出的 div 收拢成一张紧凑的片段小卡（常驻元素 3），落到线上。行进开始时，动态大字打出 "WRITE HTML."。

**挂载（7–14s）。** 沿线行进：线分成三条平行轨道；片段小卡沿行进方向滑入，在各自的旁白点位坐到轨道上（音频轨小卡、视频轨小卡，其中还有我们的主角小卡）。摄影机经过时，小号等宽标签（`data-start`、`data-track-index`）自己贴到小卡上。摄影机加速离开时，几条轨道合回一根线。

**度量（14–21s）。** 线变成图表基线（同一条线、同样粗细，不切镜）：改造使用 **`data-chart` 组件库模块**，六根带标签的柱子按旁白点位直接从线上长起来，旁边一个主数字用超大等宽字往上跳：**50+ CATALOG BLOCKS**（组件库的真实数量；辅助小卡：19 AGENT SKILLS · 7 RUNTIME ADAPTERS，也都是真的）。摄影机前进时柱子按视差后退；最高那根柱子的顶边接力变成下一区域的地平线。

**无处不在（21–28s）。** 线拱起，地面沉下去：改造使用 **`world-map` 组件库模块**，点阵世界地图在下方滚动，线变成横跨地图的大圆航线弧。真实的渲染基础设施，如实标注：AWS 和 Google Cloud 区域（US-EAST-1 · EU-WEST-1 · AP-SOUTH-1）亮起脉冲，配眉题 "CLOUD RENDER · LAMBDA + CLOUD RUN"，这是 HyperFrames 实际支持的部署目标。线下降进入下一区域时地图淡出；脉冲在淡出前保持大小不变，地图上任何东西都不缩小。

**素材（28–39s）。** 线穿进一块工作画布，实拍素材就是时间线上的材料：一段真实的口播人像片段（用素材管线的数字人视频生成，做一段某人说一句中性台词的短片；它是被加工的素材，不是用户证言；**转码为 HEVC `hvc1`**，让自动代理子系统负责预览）作为一个片段坐在线上。操作顺序本身就是故事：摄影机到达时、在人开口之前，框架先给素材抠像：**背景通过去背景处理剥离**，沿行进方向滑走，只留抠出的人物独自站在品牌底色上。然后人物开口，他台词里的主要**关键词（从片段的转写文本中提取）逐词同步，以超大展示字落在抠像后面**，每个关键词在说到它的瞬间砸进来，被人物轮廓挡住一部分（双层的「字在人后」结构）；关键词字体通过改造一个醒目的**组件库字幕组件**（`caption-kinetic-slam` 或类似）做到展示级大小。一张设计过的下三分之一信息条渲染在人物身后。片段自带的声音短暂压低背景音乐；摄影机拉走、加工完的素材按视差后退时，旁白恢复。

**表层（39–45s）。** 许可接缝 #1：摄影机穿过一个 **`sdf-iris` 着色器转场**，光圈打开后接的就是同一根线的延续（整个过程中都能透过光圈看到线；这是旅程穿过的一枚镜片，不是切镜）。里面：磨砂玻璃检查面板（真实透光，模糊其后的内容；用产品 Studio 的设计语言）悬在线上方，显示实时数值（`ease: power3.out`、一个颜色变量、一个 fps 读数），背后是一块**生成的插画背景**：表现运动轨迹的扁平抽象壁画，生成时**不带颜色（灰度），再由 CSS 用那两个变量实时做双色调**，这样它能跟着其他元素一起换皮。**壁画是铺满画面、固定在屏幕上的背景：它在屏幕上从不移动，只靠扩大的光圈把早已铺满画面的它露出来；线、玻璃和小卡在它前面移动时它纹丝不动，最后淡出退场。它绝不能滑动；光圈本身只渲染发光的环，圆圈之外完全透明，看不到任何容器。** 飘动的 `data-*` 标签走在壁画和玻璃之间，避开所有文字。

**节奏（45–52s）。** 线变成波形：**先确定背景音乐，对它运行 `hyperframes beats`，用检测出的节拍网格驱动这一区域**。摄影机持续行进，波形跳动，小巧的媒体卡片（一行歌词、一张照片卡、一个图表闪现）踩着真实分析出的节拍吸附到线上；每次吸附配一声嘀嗒。至少六个节拍点。许可接缝 #2：节拍点可以在拍子上硬切卡片内容。之所以允许，是因为摄影机穿过它们时本身从未停下。

**纵深（52–56s）。** 线从平面上盘旋进入真 3D：一个通过帧适配器接入的 **Three.js 场景**（绝不用 CSS 假 3D）。线缠绕着一个带轮廓光的多面体（炭灰底上的墨色材质），摄影机跟着线下降，等宽字体的坐标读数按点位出现，再由线引路升回平面。线圈从这根线上绕起来、再收回到线上（两端绝不悬空断开），主角小卡也进入 3D 场景一起穿越：它骑着线直穿线圈的每一环，从多面体背后经过时有真实的深度遮挡，绝不像扁平贴层一样浮在模型上面。

**渲染（56–60s）。** 线的末端插进一个渲染芯片；开场那张主角片段卡到达（呼应：同一张小卡，走完了整部片子）并扣进去。**带种子的彩纸爆开**：mulberry32，**种子 42，每片纸屑在跳到下一步之前精确保持两帧**（定格动画感）。旁白说出实在的包袱：每次渲染一模一样，因为确定性就是全部意义。"WRITE HTML. RENDER VIDEO." 与安装命令 `npx skills add heygen-com/hyperframes` 一起定版。摄影机终于缓缓停下：全片唯一真正的静止，结束前的一口气。

**文案，逐字照用：** 开场 "WRITE HTML." · 数据 "50+ CATALOG BLOCKS"、"19 AGENT SKILLS"、"7 RUNTIME ADAPTERS" · 地图眉题 "CLOUD RENDER · LAMBDA + CLOUD RUN" · 结尾 "WRITE HTML. RENDER VIDEO." + `npx skills add heygen-com/hyperframes`。素材区域的台词和打出的代码由你来写，要真实、看得清；任何地方都不要 lorem ipsum 占位文字，不要编造产品宣称。

**指定手法：** 用 GSAP 变换做连续的世界摄影机（推轨本身就是影片）；每个区域都有视差层；改造使用组件库里的 `data-chart`、`world-map`、`sdf-iris` 和一个字幕组件；开场逐字打字；每个区域边界做动作匹配交接（那根线就是匹配点）；完整的素材管线（生成片段 → HEVC → 自动代理 → 去背景 → 下三分之一 → 逐词同步字幕）；来自 `hyperframes beats` 的真实节拍网格；通过帧适配器接入真 Three.js；带种子、两帧一停的彩纸；重点处配音效；全程跟旁白节奏揭示。

**变量：** 在唯一的根文件上暴露 `ground`（默认 `#0a0a0a`）和 `ink`（默认 `#3CE6AC`）两个合成变量，处处通过 CSS 自定义属性绑定（包括双色调壁画），让一次 `--variables` 调用就能给整段旅程换皮。它会渲染两次：默认品牌配色一次，再用 `{"ground":"#0d1420","ink":"#c8ff3d"}` 完整渲染第二次。

**架构约束（技术）：** 单个合成文件：一个 `index.html`、一个变量作用域。整个世界是一个由摄影机变换穿行的宽场景；各区域仍可以是按摄影机到达时刻同步的 `class="clip"` 时间段（这样截帧效率高），但它们的位置连成一个连续的世界，线、标尺、主角小卡这几层在全片 100% 的时间里常驻。不要 `data-composition-src` 子文件。

**配音与音乐：** 自信、有劲的女声旁白（Kokoro 的 `af_sky`，用 `--voice` 显式指定），顺着旅程的势头走（旁白从不等摄影机；是摄影机踩着旁白到达）。组件库里节拍鲜明、有推进感的电子背景音乐，用引擎默认的旁白垫乐音量；同一条音轨也供节奏区域做节拍分析。

**禁止事项：** 两处许可接缝之外不许硬切；不许静止区域；不许把抖动或原地空转的动作当成能量感；除薄荷绿外不许其他颜色（青色只在那一处行动号召渐变里），并且按品牌文件，永远不用蓝紫色的 SaaS 渐变；不用图库视频或照片；不编造数据、项目或用户评价，每个数字和标签今天对 HyperFrames 都必须属实；不要真实的系统或浏览器界面；不要没有种子的随机；全片任何部分都不许没声音。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/capstone.mdx?plain=1#L57-L110) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 弹出光球的点阵全息地球

想复刻一个画面，就把颜色、尺寸、时间点和镜头路径写成具体数值，这些数值来自前几轮反复修改。

```text
1.8-second 1920x1080 video, Three.js via the adapter (seek-driven, no rAF). One continuous shot. Every element is still moving on the final frame.

**FIELD**

- blue-violet background, linear #2a24a8 → #12105e top-to-bottom, with a soft radial lift at center
- faint blurred vertical cyan light-streaks (#5ee0e8 at ~10% opacity, ~340px spacing) drifting 70px left across the piece
- deep corner vignette
- soft-light film grain at ~6% (seeded noise)

**GLOBE**

- royal-blue sphere (#4348f2), lit from upper-left with a 0.58 ambient floor
- a broad subtle satin band (#6470ff, very wide falloff, ~30% mix) sweeping the upper curve
- a strong cyan rim-light line (#5ee8f0) tracing only the top edge
- continents in TWO layers:
  - (a) a heavily-blurred darker-blue silhouette (#3439c2, 80% opacity) just under the surface, reading as a soft shadow shape
  - (b) a dot-matrix just above the surface on an equal-area grid (0.9° latitude rows, longitude step widening with latitude)
- dot radius = 24–28% of row spacing — clear blue gaps between dots — growing slightly toward the equator, 85% dot opacity
- two color populations: cyan-aqua #5ee0e8 north, spring-green #7ce97a from latitude ~32° southward, with seeded ±30% per-dot brightness variance
- dots dimmed to 40% in the view-space lower-right shadow zone
- continents read as distinct dotted landmasses covering ~30–35% of the visible hemisphere, with royal-blue ocean dominating the rest

**CAMERA**

- open EXTREMELY close: the sphere's curve fills the entire frame, horizon exiting the upper corners
- then one continuous pull-back + crane (fov 52°→40°)
- end with the dome filling the lower half edge-to-edge, its silhouette touching both frame edges, horizon at ~45%
- ease power1.inOut computed over a 2.0s window while rendering 1.8s, so the move never settles on-screen
- the globe rotates 28° about its vertical axis, linear, continents drifting right-to-left, never stopping

**ORBS** — 12 across three depth planes, world-anchored on the upper hemisphere so stems stay vertical

- popping at staggered starts 0.45s→1.15s (0.06–0.13s apart)
- each rising 0.44–0.56s with back.out overshoot (vary 1.7–2.6 per orb), then bobbing ±8px on phase-offset sines forever
- **5 midground** (~90–110px at end framing): soft mint body #a7ecc4, a darker-green under-shade #3f9b5e at lower-left, a pale rim #d6ffe8 top-right, no white core
  - each wrapped in a soft additive bloom sprite ~3.5x its diameter, whose texture is HOLLOW-centered, peaking ~35% just outside the orb edge. A bright-cored additive glow over the opaque orb blows the mint to lime.
  - plus a thin soft halo ring ~4.2x radius at 60% opacity, always subtler than the orb itself, with a slow 5% scale pulse
- **4 background** — ~30px, sharp, tighter bloom
- **3 foreground near-lens bokeh** — ~160–190px, dense mint radial-gradient sprites riding the camera at center-left / lower-center / upper-right, ~70% opacity, drifting ±30px laterally, no stems
- **stems** — 2–3px additive cyan cylinders fading to transparent at the surface
- tag canvas-generated sprite textures sRGB, or the mints wash out pale

**CAPTION** — "Across 82 Countries"

- Inter 300, 34px, 0.06em tracking, white at 90%, top-center 12% from the top
- left-to-right per-letter fade starting t=1.0s, completing ~1.45s
- then a slow 6px upward drift, still easing at the final frame

No audio.
```

<details><summary>中文译文</summary>

```text
1.8 秒、1920x1080 视频，通过适配器使用 Three.js（由跳帧驱动，不用 rAF）。一个连续镜头。到最后一帧时每个元素仍在运动。

**背景场**

- 蓝紫色背景，线性渐变 #2a24a8 → #12105e 从上到下，中心带柔和的径向提亮
- 淡淡的模糊竖向青色光束（#5ee0e8，约 10% 不透明度，间距约 340px），整段向左漂移 70px
- 四角深暗角
- 柔光模式的胶片颗粒，约 6%（带种子的噪点）

**地球**

- 宝蓝色球体（#4348f2），从左上方打光，环境光下限 0.58
- 一条宽而含蓄的缎面光带（#6470ff，衰减极宽，约 30% 混合）扫过上方弧面
- 一条强烈的青色轮廓光线（#5ee8f0），只勾勒顶部边缘
- 大陆分两层：
  - (a) 紧贴表面之下、重度模糊的深蓝剪影（#3439c2，80% 不透明度），读作一块柔和的阴影形状
  - (b) 紧贴表面之上的点阵，采用等面积网格（纬度行距 0.9°，经度步长随纬度增大）
- 点半径 = 行距的 24–28%（点与点之间露出清晰的蓝色间隙），向赤道略微变大，点不透明度 85%
- 两组颜色：北部青绿 #5ee0e8，纬度约 32° 以南春绿 #7ce97a，每个点的亮度带种子地浮动 ±30%
- 在视角空间右下方的阴影区，点调暗到 40%
- 大陆要读作分明的点状陆块，覆盖可见半球约 30–35%，其余以宝蓝色海洋为主

**镜头**

- 开场极近：球面弧线充满整个画面，地平线从上方两角出画
- 然后一次连续的后拉 + 升降（fov 52°→40°）
- 结束时穹顶铺满下半画面、左右贴边，轮廓碰到画面两侧边缘，地平线约在 45% 处
- 缓动 power1.inOut 按 2.0 秒的窗口计算而只渲染 1.8 秒，所以镜头在画面上永远不会停稳
- 地球绕竖轴匀速转 28°，大陆从右向左漂移，从不停下

**光球**：共 12 个，分布在三个纵深层，锚定在上半球的世界坐标上，让立杆保持竖直

- 在 0.45s→1.15s 之间错开弹出（间隔 0.06–0.13s）
- 每个用 0.44–0.56s 升起，带 back.out 过冲（每球在 1.7–2.6 之间变化），之后按错开相位的正弦一直 ±8px 上下浮动
- **5 个中景**（结束构图时约 90–110px）：柔和的薄荷色球体 #a7ecc4，左下方深一些的绿色暗面 #3f9b5e，右上方淡色边缘 #d6ffe8，没有白色高光核心
  - 每个外面包一层柔和的叠加发光贴片，约为直径的 3.5 倍，贴图中心是空的，在球体边缘外侧达到约 35% 的峰值。在不透明球体上叠一个中心很亮的发光，会把薄荷色冲成黄绿色。
  - 再加一个约 4.2 倍半径、60% 不透明度的细柔光环，永远比球体本身含蓄，带缓慢的 5% 缩放脉动
- **4 个背景**：约 30px，清晰，发光更收
- **3 个前景近镜头散景**：约 160–190px，浓密的薄荷色径向渐变贴片，跟着镜头待在中左 / 中下 / 右上，约 70% 不透明度，左右漂移 ±30px，没有立杆
- **立杆**：2–3px 的叠加青色圆柱，向地表方向渐隐为透明
- 把 canvas 生成的贴图标记为 sRGB，否则薄荷色会发白

**字幕**："Across 82 Countries"

- Inter 300，34px，字距 0.06em，90% 白色，顶部居中、距顶 12%
- 从 t=1.0s 开始从左到右逐字母淡入，约 1.45s 完成
- 然后缓慢上移 6px，到最后一帧仍在缓动

无音频。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/recreating-references.mdx?plain=1#L51-L99) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。 · [▶ 官方样片](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/recreate-globe-oneshot.mp4)</sub>

### 首尾呼应的无声三帧分镜

核心信息、结构、受众、情绪只说一次，每帧只干一件事，开头埋的小元素在结尾回收。

```text
Storyboard a 3-frame, ~15-second, 1920x1080 piece. Silent — no narration, no VO track. Message: "Fernwell gives you back the hours other tools take." Arc: Hook → Substance → Landing. Audience: small-team operators evaluating a new tool. Mood: tense synth pulse resolving to warm.

Direction for every frame: ground color deep navy `#0b1220`, ink color warm off-white `#f4efe6`. Nothing else gets a hue — emphasis is inversion, scale, or density only. Reveals stage on internal timestamps, since the piece is silent and there's no spoken cue. At each frame's t=0 only its first element is on screen. The rest arrive on the timestamps below. Holds stay fully still, no drift or breathing. No purple-blue AI gradients, no bokeh, no browser chrome, no drop-shadow cards, no infinite loops or randomness.

Frame 1 — Hook (0.0–4.0s), type: hook, persuasion: counterexample, beat: recognition + tension, focal: the headline. At 0.0s: bold ink headline "Most tools slow you down." slams in, centered. At 1.5s: a single thin accent dot (ink color, small, low weight) fades in top-right — the motif, planted quietly. Hold from 3.0–4.0s.

Frame 2 — Substance, **the breather** (4.0–10.0s), type: benefit_highlight, persuasion: numbered enumeration, beat: aha, focal: the stat. This is the one deliberately calmer, more static frame in the piece. Everything else develops continuously. This one mostly holds. At 4.0s: the accent dot from frame 1 carries over, now larger, sitting quietly left-of-center. At 5.0s: a big stat "3.2 hrs / week" fades in beside it, no motion after it lands. Static hold 6.0–10.0s.

Frame 3 — Landing (10.0–15.0s), type: cta, persuasion: callback + distillation, beat: resolve + inevitability, focal: the completed motif. At 10.0s: the accent dot from frames 1–2 expands and fills into the full Fernwell wordmark lockup — same motif, now complete, denser and larger. At 12.0s: tagline "Fernwell. Built for flow." stamps in below it. Hold 13.5–15.0s.
```

<details><summary>中文译文</summary>

```text
做一个 3 帧、约 15 秒、1920x1080 的分镜短片。无声：没有旁白，没有配音轨。核心信息："Fernwell 把别的工具占掉的时间还给你。"叙事弧线：钩子 → 主体 → 落点。受众：正在评估新工具的小团队经营者。情绪：紧绷的合成器脉冲，最后转暖。

每一帧的统一要求：底色深海军蓝 `#0b1220`，墨色暖米白 `#f4efe6`。其他任何东西都不上色，强调只靠反相、放大或加密。因为片子无声、没有旁白点位，内容按内部时间点逐步揭示。每帧 t=0 时屏幕上只有第一个元素，其余按下面的时间点出现。停留时完全静止，不漂移、不「呼吸」。不要蓝紫色的 AI 渐变、不要散景、不要浏览器外框、不要带投影的卡片、不要无限循环或随机。

第 1 帧：钩子（0.0–4.0s），类型：hook，说服手法：反例，情绪节拍：认出问题 + 紧张，焦点：标题。0.0s：粗体墨色标题 "Most tools slow you down." 居中砸入。1.5s：右上角淡入一个细小、很轻的强调点（墨色），这个母题就这样悄悄埋下。3.0–4.0s 停住。

第 2 帧：主体，**喘息帧**（4.0–10.0s），类型：benefit_highlight，说服手法：编号列举，情绪节拍：恍然大悟，焦点：数据。这是全片刻意更平静、更静态的一帧。其他帧持续发展，这一帧基本停着。4.0s：第 1 帧的强调点延续过来，变大一些，安静地停在中心偏左。5.0s：旁边淡入大数字 "3.2 hrs / week"，落定后不再运动。6.0–10.0s 静止保持。

第 3 帧：落点（10.0–15.0s），类型：cta，说服手法：呼应 + 提炼，情绪节拍：尘埃落定 + 理所当然，焦点：补全后的母题。10.0s：第 1–2 帧的强调点膨胀、填充成完整的 Fernwell 字标组合：同一个母题，现在完整了，更密、更大。12.0s：标语 "Fernwell. Built for flow." 在下方盖章般出现。13.5–15.0s 停住。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/design-systems.mdx?plain=1#L405-L413) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。 · [▶ 官方样片](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/storyboard-mini.mp4)</sub>

### 终端打字、碎裂、接动态大字

一条提示词的基本骨架：时长和尺寸、带时间的节拍、加引号的屏幕文字、点名特效、说清不要什么。

```text
Make an 8-second 1920x1080 video. Beat 1 (0-4s): dark macOS terminal types "npx skills add heygen-com/hyperframes" character by character, then hold on the blinking cursor. Beat 2 (4-5s): the terminal shatters into fragments. Beat 3 (5-8s): bold white kinetic text on black slams in word by word, snappy: "YOU JUST MADE THIS / WITH HYPERFRAMES." Adapt the `code-typing` and `vfx-shatter` registry blocks; hand-author the kinetic text. No narration, no image or media files.
```

<details><summary>中文译文</summary>

```text
做一个 8 秒、1920x1080 的视频。节拍 1（0-4s）：深色 macOS 终端逐字敲出 "npx skills add heygen-com/hyperframes"，然后停在闪烁的光标上。节拍 2（4-5s）：终端碎成碎片。节拍 3（5-8s）：黑底上的白色粗体动态大字逐词砸入，干脆利落："YOU JUST MADE THIS / WITH HYPERFRAMES." 改造使用组件库的 `code-typing` 和 `vfx-shatter` 模块；动态文字手写实现。不要旁白，不要图片或媒体文件。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/overview.mdx?plain=1#L86) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。 · [▶ 官方样片](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/validate-anatomy-terminal.mp4)</sub>

### 按规格书写法做的夜山片头

把模糊的氛围描述改成规格书：从后到前逐层写清颜色、大小、位置和出现时间。

```text
8-second 1920x1080 title card. Scene, back to front: #0a0e2a night sky with faint grain; an orange radial glow (#ff6a2b core ~150px, falling off to transparent by ~430px) igniting at the mountain peak's right shoulder from 2s, positioned so its upper falloff reaches the wordmark's baseline; over it a huge concentric ring system (5 rings, 1px strokes at 8% white opacity, innermost ring glowing #4a5fd9) centered 40% from the top; a low-poly mountain (6-8 dark navy facets, #141a3d–#1e2650) filling the lower third with its apex left of center, a white road S-curving up its face with a soft glow; thin horizontal cloud streaks (white, 6% opacity) drifting right at two heights; a man's silhouette, pure black, ~90px tall, bottom-right, fading in at 2.5s. At 3.5s "SHOWREEL" — thin geometric sans, ~140px, 0.35em tracking, white at 90% — fades in per letter across the ring center, the glow bleeding up through the letterforms above the peak. Slow 4% push-in across the full 8s. No audio.
```

<details><summary>中文译文</summary>

```text
8 秒、1920x1080 的片头标题卡。场景从后到前：#0a0e2a 的夜空带淡淡颗粒；一团橙色径向辉光（#ff6a2b 核心约 150px，到约 430px 处衰减为透明）从 2 秒起在山峰右肩处亮起，位置要让它的上部衰减恰好够到字标基线；辉光之上是一组巨大的同心圆环（5 环，1px 描边、白色 8% 不透明度，最内环发 #4a5fd9 的光），圆心距顶 40%；一座低多边形山（6-8 个深海军蓝切面，#141a3d–#1e2650）占满下方三分之一，山顶偏左，一条白色道路呈 S 形蜿蜒上山、带柔光；细长的水平云带（白色、6% 不透明度）在两个高度向右飘；右下角一个纯黑的男子剪影，高约 90px，2.5s 淡入。3.5s 时 "SHOWREEL"（细几何无衬线体，约 140px，字距 0.35em，90% 白）在圆环中心逐字母淡入，山峰上方的辉光透过字母往上渗。全 8 秒缓慢推近 4%。无音频。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/color-grading.mdx?plain=1#L225) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。 · [▶ 官方样片](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/spec-showreel.mp4)</sub>

### 把现有画面做成老式 CRT 电视质感

一种画风由好几个参数组成：哪些拉高、哪些收着要写清，素材也要能让效果看得出来。

```text
Make this look like it is being displayed on an old CRT television, not like it came off a worn tape. Bow the geometry with barrel curvature so the straight lines curve and the corners pull inward, lay scanlines across it at a fairly fine pitch, add phosphor bleed and enough chromatic aberration to give visible RGB fringing at the edges. Bleed and scanlines want to sit near the top of their range — bleed is subtle even at 0.9. Curvature and chromatic aberration are the exceptions: both read strongly, so hold curvature around half and keep the aberration modest, or the tube turns into a fisheye novelty. Grade the tone as well as the geometry: crush the shadows and blacks, lift the highlights and whites, nudge saturation up, and add a restrained bloom — a CRT has no true black and lets its top end halate. Add grain and a vignette. Use a test card or something with dead-straight lines: curvature is invisible on organic subject matter.
```

<details><summary>中文译文</summary>

```text
让画面看起来像是在一台老式 CRT 电视上播放的，而不是从一盘磨损的录像带里出来的。用桶形曲率把几何弯起来，让直线弯曲、四角向内收；铺上间距较细的扫描线；加上荧光粉渗色，以及足够在边缘看到 RGB 色边的色差。渗色和扫描线要调到接近量程上限：渗色即使到 0.9 也很含蓄。曲率和色差是例外：两者都很显眼，所以曲率控制在一半左右、色差保持适度，否则显像管就变成鱼眼噱头。除了几何形状，色调也要调：压暗阴影和黑位，提亮高光和白位，饱和度略微上提，再加克制的辉光（CRT 没有纯黑，高光会泛出光晕）。加颗粒和暗角。用测试卡或带笔直线条的素材：在有机形态的拍摄对象上，曲率根本看不出来。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/color-grading.mdx?plain=1#L176) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。 · [▶ 官方样片](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/grade-crt-broadcast-b64dc1a8.mp4)</sub>

### 只给背景调色，口播人物保持自然

人和背景分两层指挥：人物只做轻微修饰，网点和辉光只加在背景上，并从零渐入。

```text
Take the talking-head clip and separate the subject from the room. Leave the person photographic — a gentle skin-softening pass and about a third of a stop of extra exposure, nothing that reads as an effect on skin. Grade the room behind them instead: across the four seconds bring up a halftone screen so the space resolves into small colored dots, and let a restrained bloom build alongside it so the windows lift. Both start at zero so the shot opens ungraded.
```

<details><summary>中文译文</summary>

```text
拿这段口播人像片段，把人物和房间分开处理。人物保持照片质感：轻微磨皮，曝光加约三分之一档，皮肤上看不出任何特效。改为给身后的房间调色：在这四秒里逐渐浮现半调网屏，让空间分解成细小的彩色圆点，同时让克制的辉光一起长起来，把窗户提亮。两者都从零开始，让镜头开场时没有任何调色。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/color-grading.mdx?plain=1#L51) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。 · [▶ 官方样片](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/grade-matte-separation-b0ef8e73.mp4)</sub>

### 踩点切换的生成混凝土图集

按分析出的节拍来切图，生成的图保持一套风格，只在最响的强拍做一次夸张冲击。

```text
20-second 1080x1080 video. Resolve a dark, driving electronic track and cut to its analyzed beat grid — one image per bar, punch-in on downbeats, whip-pan transitions on phrase changes. Generate the eight images rather than using stock: brutalist concrete details as high-contrast monochrome abstracts, one consistent visual language across all eight, each carrying a single cyan light thread. Chrome: a `PLATE 0N/08` counter. End card "CAST IN PLACE" in condensed caps over a hard-edged opaque scrim, with the sub-line "EIGHT SURFACES · ONE HUNDRED BPM". No TTS. **Spectacle beat:** On the loudest downbeat, one image punches to 1.25× with an RGB channel split that snaps back on the next beat. The other cuts stay clean.
```

<details><summary>中文译文</summary>

```text
20 秒、1080x1080 视频。选一首暗色、有推进感的电子曲，按分析出的节拍网格来剪：每小节一张图，强拍做冲击推近，乐句变化处用甩镜转场。八张图自己生成，不用图库：粗野主义混凝土细节，做成高反差黑白抽象画面，八张保持统一的视觉语言，每张带一条青色光线。界面元素：一个 `PLATE 0N/08` 计数器。结尾卡：在硬边的不透明底板上用窄体大写写 "CAST IN PLACE"，副标题 "EIGHT SURFACES · ONE HUNDRED BPM"。不要 TTS 配音。**高光时刻：** 在最响的那个强拍，一张图冲到 1.25×，伴随 RGB 通道分离，下一拍弹回。其他切换保持干净。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/examples.mdx?plain=1#L97) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 贴上数据生成动态柱状图

小数据直接贴进提示词，并点名用哪个图表组件，别只说一句「做成动画」。

````text
12-second 1920x1080 video. Title "Most-used languages" with the subtitle "share of respondents, 2026 survey". Turn this into an animated bar chart with a staggered reveal and value labels counting up on each bar, each label suffixed `%`:
```
Python 41, TypeScript 33, Rust 19, Go 14, Java 9
```
Use the `data-chart` registry block. No audio.
````

<details><summary>中文译文</summary>

````text
12 秒、1920x1080 视频。标题 "Most-used languages"，副标题 "share of respondents, 2026 survey"。把下面的数据做成动画柱状图，柱子错开揭示，每根柱子上的数值标签往上跳，每个标签带后缀 `%`：
```
Python 41, TypeScript 33, Rust 19, Go 14, Java 9
```
使用组件库的 `data-chart` 模块。无音频。
````

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/data-and-maps.mdx?plain=1#L22-L26) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。 · [▶ 官方样片](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/chart-languages.mp4)</sub>

### 把一段文字做成竖屏讲解视频

一个场景只讲一个点、只留一个高潮；时长写「约 60 秒」，实际长度由配音决定。

```text
Turn this into a ~60-second 1080x1920 vertical explainer: [paste your text]. One idea per scene, big typography, diagrams over stock footage, brand color #FF5533 on off-black. Male TTS voice, calm. Embedded captions, keywords highlighted in the brand color. **Spectacle beat:** One exaggerated moment: the final CTA's key phrase slams in at 1.5× with a chromatic split that resolves in 0.2s. Every other scene stays typographically calm.
```

<details><summary>中文译文</summary>

```text
把这段内容做成约 60 秒、1080x1920 的竖屏讲解视频：[粘贴你的文字]。每个场景只讲一个点，大号排版，用图解代替图库素材，近黑底色配品牌色 #FF5533。男声 TTS，语气平静。内嵌字幕，关键词用品牌色高亮。**高光时刻：** 只做一个夸张瞬间：结尾行动号召的关键短语以 1.5× 砸入，带一个 0.2s 内收住的色差分离。其他场景的排版一律保持冷静。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/examples.mdx?plain=1#L75) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 纯文字的竖屏开头钩子

只靠文字留住观众：每句话加引号、每 1.5 秒硬切一次、最后一句冲击最强。

```text
9-second 1080x1920 vertical video, charcoal background. Social-style hook: "nobody talks about this" types on center in bold white, then each following phrase replaces it on a hard cut every 1.5s — "it's not your code", "it's your prompts", "here's the fix" — with yellow highlight bars behind key words, alternating tilt. Last phrase holds with an arrow-down bounce. No audio. **Spectacle beat:** The final phrase is the payoff — it slams in at 1.35× with a three-frame shake and a chromatic split that resolves fast.
```

<details><summary>中文译文</summary>

```text
9 秒、1080x1920 竖屏视频，炭灰背景。社交风格的开头钩子："nobody talks about this" 在中央用白色粗体打出来，之后每 1.5s 硬切一次、由下一句替换："it's not your code"、"it's your prompts"、"here's the fix"，关键词后面垫黄色高亮条，倾斜方向交替。最后一句停住，配一个向下箭头弹动。无音频。**高光时刻：** 最后一句是包袱：以 1.35× 砸入，带三帧抖动和快速收住的色差分离。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/examples.mdx?plain=1#L202) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 吊线纸偶的定格动画感

要手工定格感，按帧数而不是秒数说停多久；随机要带种子，每次渲染才一样。

```text
Paper-cutout shapes on visible wires, like stop-motion. Seed a random offset per element (same seed every render) and hold each position for exactly two frames, quantized on the frame index.
```

<details><summary>中文译文</summary>

```text
剪纸形状吊在看得见的线上，像定格动画。给每个元素按种子加一个随机偏移（每次渲染用同一个种子），每个位置精确保持两帧，按帧序号量化。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/motion.mdx?plain=1#L105) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 营收数字落位时纸钞喷涌

按秒写分段，再单独点名唯一的高光时刻（带种子的纸钞喷发），夸张只来一次，每次渲染都一样。

```text
6-second 1920x1080 video, dark navy background. Beat 1 (0-1s): label "ARR" fades up small, top-center. Beat 2 (1-4s): a giant number counts up to $4.2M with an odometer roll, easing out as it lands. Beat 3 (4-6s): "+312% YoY" stamps in below in green, then everything settles into a gentle ambient idle (subtle breathing scale, slow particle drift). Use the `apple-money-count` registry block as base. No narration. **Spectacle beat:** On the land at 4s, a burst of ~60 paper money notes erupts from behind the numeral and flutters down, seeded so every render is identical, settled by 5.5s — the one exaggeration.
```

<details><summary>中文译文</summary>

```text
6 秒、1920x1080 视频，深藏青背景。第 1 拍（0-1 秒）：“ARR”标签在顶部居中小字淡入。第 2 拍（1-4 秒）：一个巨大的数字像里程表一样滚动累加到 $4.2M，落位时缓出。第 3 拍（4-6 秒）：下方以盖章方式弹出绿色的“+312% YoY”，随后整个画面进入轻微的环境待机动效（细微的呼吸缩放、缓慢的粒子漂移）。以组件库的 `apple-money-count` 模块为底。不要旁白。**高光时刻：** 第 4 秒落位时，约 60 张纸钞从数字背后喷涌而出、翩翩飘落，用固定种子保证每次渲染完全一致，5.5 秒前落定——这是唯一的夸张手法。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/examples.mdx?plain=1#L24) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 旧金山到东京的发光弧线

点名现成地图组件打底、只换配色，再按顺序串起画线、落针、推近和打字标签。

```text
8-second 1920x1080 video. Dark world map, a glowing arc animates from San Francisco to Tokyo over 3s, destination pin drops with a pulse, then camera zooms into Tokyo and the label "LATENCY: 89ms" types on. Use the `nyc-paris-flight` registry block as the base pattern, restyle to teal on charcoal. No narration. **Spectacle beat:** The destination pin's landing fires a triple concentric shockwave that expands past the label and fades, with a brief chromatic split on the pin.
```

<details><summary>中文译文</summary>

```text
8 秒、1920x1080 视频。深色世界地图上，一道发光弧线用 3 秒从旧金山划到东京，目的地图钉带着脉冲落下，然后镜头推近东京，逐字打出标签“LATENCY: 89ms”。以组件库的 `nyc-paris-flight` 模块为基础样式，改成炭黑底配青绿色。不要旁白。**高光时刻：** 目的地图钉落下时激起三圈同心冲击波，扩散越过标签后消散，图钉上短暂出现色差分离。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/examples.mdx?plain=1#L45) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 一千多个粒子聚成的标志片头

点名粒子组件和着色器转场，并说明「聚合本身就是看点」，别的元素不抢戏。

```text
5-second 1920x1080 logo sting. Beat 1 (0-2s): the word "ACME" assembles from scattered particles. Beat 2 (2-3s): full-frame `swirl-vortex` shader transition. Beat 3 (3-5s): logo lockup + tagline "Ship faster." settles on white and holds with a subtle ambient idle. Use `code-particle-assemble` for the assembly. **Spectacle beat:** The particle assembly IS the spectacle — ~1200 seeded particles converging with visible motion trails, and a single bloom flash on the frame the wordmark completes.
```

<details><summary>中文译文</summary>

```text
5 秒、1920x1080 标志片头。第 1 拍（0-2 秒）：单词“ACME”由散落的粒子聚合成形。第 2 拍（2-3 秒）：全画面 `swirl-vortex` 着色器转场。第 3 拍（3-5 秒）：标志组合加标语“Ship faster.”落在白底上定住，带轻微的环境待机动效。聚合效果用 `code-particle-assemble`。**高光时刻：** 粒子聚合本身就是看点——约 1200 个带种子的粒子带着清晰的运动拖尾汇聚，字标成形的那一帧只闪一次泛光。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/examples.mdx?plain=1#L55) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 三张立体卡片依次立起再排成一排

用文字把三维场景交代完整（Three.js、固定等距机位、柔光、统一缓动曲线），再逐张编排动作。

```text
9-second 1920x1080 video, light warm cream background. Build the scene in Three.js via the adapter: three rounded card meshes labeled "Design", "Build", "Ship" lie flat on the ground plane, camera at a fixed 3/4 isometric angle, soft directional light + ambient so the cards cast soft shadows. One at a time each card lifts and straightens upright to face the viewer center-frame while the other two slide apart and dim; then it returns. Finish with all three standing upright in a row by 8.5s, hold with a subtle ambient idle. All easing power3.inOut. No audio. **Spectacle beat:** As the cards rise into their stack, a single specular sweep rakes across all three faces in sequence, catching each edge.
```

<details><summary>中文译文</summary>

```text
9 秒、1920x1080 视频，浅暖奶油色背景。通过适配器用 Three.js 搭场景：三张圆角的立体卡片分别标着“Design”“Build”“Ship”，平铺在地面上；相机固定在 3/4 等距角度，柔和的平行光加环境光，让卡片投下柔和阴影。卡片一张接一张抬起、竖直立起，在画面中央面向观众，另外两张向两侧滑开并变暗；然后它归位。最后在 8.5 秒前三张全部立起排成一行，带轻微的环境待机动效定住。所有缓动用 power3.inOut。无音频。**高光时刻：** 卡片升起成叠时，一道镜面高光依次扫过三张卡面，勾亮每条边缘。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/examples.mdx?plain=1#L162) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 固定句子里的翻牌换词

句子不动、只让空位换词，最后一个词换颜色并给更重的落地。

```text
8-second 1920x1080 video, white background. Static sentence "Make it ___." in huge black type stays centered while the blank cycles through "faster", "simpler", "yours" — each swap flips vertically like a split-flap board, 1.5s apart, with a slight blur on motion. Final word "yours." lands in orange and the period pops. No audio. **Spectacle beat:** The last swap lands hardest — that word arrives 1.3× behind a motion-blur streak that resolves as it settles.
```

<details><summary>中文译文</summary>

```text
8 秒、1920x1080 视频，白色背景。静态句子“Make it ___.”以巨大的黑色字体固定居中，空格处依次轮换“faster”“simpler”“yours”——每次切换像翻牌显示屏一样纵向翻转，间隔 1.5 秒，运动时带一点模糊。最后的词“yours.”以橙色落定，句号弹一下。无音频。**高光时刻：** 最后一次切换落得最重——这个词以 1.3 倍大小、拖着一道运动模糊抵达，落定时模糊收清。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/examples.mdx?plain=1#L182) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 指定两次超车的手绘柱状图赛跑

要求写明哪两组在何时反超，并提醒不写的话每次生成的超车次数都不一样。

```text
10-second 1920x1080 video, dark slate background. Title "Top languages 2026" top-left. Five horizontal bars (Python, TypeScript, Rust, Go, Java) grow from zero with staggered starts, overtaking each other twice mid-animation; each bar has a right-edge value label counting up to its final %. End state holds 2s, alive — the leader pulses once, timed to finish exactly on the last frame, never a frozen tail. Hand-author the marks (no chart library) and make them *look* hand-drawn: wobbly ink strokes, not clean rectangles. Say which two pairs overtake and when, or the reveal will land on a different number of crossings each run. No audio.
```

<details><summary>中文译文</summary>

```text
10 秒、1920x1080 视频，深石板色背景。左上角标题“Top languages 2026”。五根横向柱子（Python、TypeScript、Rust、Go、Java）从零开始错开生长，动画中段互相超越两次；每根柱子右端有一个数值标签，一路跳到最终百分比。结束状态停留 2 秒但保持“活着”——领先者脉冲一次，时间卡得正好在最后一帧结束，绝不留一段冻住的尾巴。图形全部手写（不用图表库），并让它们*看起来*像手绘：歪歪扭扭的墨线笔触，而不是干净的矩形。写明哪两对在什么时候超车，否则每次运行出现的交叉次数都不一样。无音频。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/data-and-maps.mdx?plain=1#L42) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 美国各州着色地图接城市连线

一句话写两步数据叙事：先给各州上色，再画城市连线，并点名两个现成组件。

```text
12-second 1920x1080 video. A US choropleth shades states by adoption rate with staggered reveals and a gradient legend, then connection arcs draw between San Francisco, Austin, and New York. Use the `us-map` and `us-map-flow` registry blocks. No audio.
```

<details><summary>中文译文</summary>

```text
12 秒、1920x1080 视频。美国分级统计地图按采用率给各州着色，错开揭示，配渐变图例；随后在旧金山、奥斯汀和纽约之间画出连接弧线。使用组件库的 `us-map` 和 `us-map-flow` 模块。无音频。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/data-and-maps.mdx?plain=1#L96) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 四秒内把画面渐变成油画

直接点名滤镜和参数方向，并说明适合什么画面，避免「油画感」糊成一团。

```text
Turn the shot into a painting over four seconds without turning it to mush. Ramp a Kuwahara filter from nothing to full — mid radius, fairly high sharpness so edges stay crisp, and pull the saturation back a little so it reads as brushwork rather than as a filter. Boundaries stay defined while flat areas smooth into strokes. Pick a subject with dense color and dense edges; the effect has nothing to preserve on flat skin or a soft-focus background.
```

<details><summary>中文译文</summary>

```text
用四秒把这个镜头变成一幅画，但不要糊成一团。把 Kuwahara 滤镜从零拉到满——中等半径、偏高锐度让边缘保持清晰，饱和度稍微收一点，让它看起来像真的笔触，而不是套了滤镜。边界保持分明，平坦区域抹成一笔一笔。选一个色彩和边缘都很密的主体；在平滑的皮肤或虚化背景上，这个效果就没什么细节可保留。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/color-grading.mdx?plain=1#L109) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 只留红苹果的颜色，其余变灰

说明为什么要用色相—饱和度曲线而不是「全局去色再抠回」：处理顺序会先把苹果的颜色抹掉。

```text
A single red apple on a teal backdrop. Hold the apple's color and drain everything else — key off hue and collapse saturation everywhere outside the reds, so the backdrop goes fully neutral grey while the apple stays exactly as saturated as it was. Use a hue-vs-saturation curve rather than a global desaturation with the apple keyed back in: global saturation runs first in the pipeline and would kill the apple before the key ever sees it. Keep a generous skirt on the band so the apple's shadowed side doesn't clip grey.
```

<details><summary>中文译文</summary>

```text
青绿色背景前的一个红苹果。保留苹果的颜色，其余颜色全部去掉——按色相抠选，把红色以外区域的饱和度压到零，让背景变成完全中性的灰，苹果保持原本的饱和度。用色相—饱和度曲线，而不是先全局去色再把苹果抠回来：全局饱和度在流水线里先执行，还没轮到抠像，苹果的颜色就已经没了。抠选范围两边多留些过渡，别让苹果的暗面被削成灰色。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/color-grading.mdx?plain=1#L137) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 按新用户名单批量生成欢迎短片

先把数据结构说清，Agent 就会做一个带变量的模板，而不是单做一支视频。

```text
A 10-second welcome clip that greets each new signup by first name and shows their company logo. I'll supply a list of `{ firstName, logoUrl }` records.
```

<details><summary>中文译文</summary>

```text
一段 10 秒的欢迎短片：按名字问候每一位新注册用户，并展示他们公司的标志。我会提供一个 `{ firstName, logoUrl }` 记录列表。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/design-systems.mdx?plain=1#L188) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 手绘讲解宝宝为何爱黑白卡

手艺交给技能包时一句话就够：时长、画风、问题，再加「每一帧都用代码画」。

```text
Make a 40-second hand-drawn explainer on why babies love black-and-white cards. Every frame in code.
```

<details><summary>中文译文</summary>

```text
做一支 40 秒的手绘风讲解短片，讲讲为什么宝宝喜欢黑白卡片。每一帧都用代码画。
```

</details>

<sub>[iart-ai javascript-animation-skills](https://github.com/iart-ai/javascript-animation-skills/blob/096fc18e7db291ea4e00f124df5da370113156b6/README.md?plain=1#L57) · [MIT](https://github.com/iart-ai/javascript-animation-skills/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 无字绘本风的小纸船故事

一句话定下主角、情境、画风和乐器；「无台词」逼着用画面讲故事。

```text
Animate a short wordless story about a paper boat on its first rainy day, picture-book style, with a music-box soundtrack.
```

<details><summary>中文译文</summary>

```text
做一段没有台词的小故事动画：一只纸船度过它的第一个雨天，绘本风格，配八音盒音乐。
```

</details>

<sub>[iart-ai javascript-animation-skills](https://github.com/iart-ai/javascript-animation-skills/blob/096fc18e7db291ea4e00f124df5da370113156b6/README.md?plain=1#L58) · [MIT](https://github.com/iart-ai/javascript-animation-skills/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 把爱犬照片做成一天的动画

用照片当角色参考，要的是「一天生活」的叙事弧线，而不是照片轮播。

```text
Here are photos of my dog. Make a 30-second animated day-in-the-life of her.
```

<details><summary>中文译文</summary>

```text
这是我家狗狗的照片。给她做一支 30 秒的动画：她的一天。
```

</details>

<sub>[iart-ai javascript-animation-skills](https://github.com/iart-ai/javascript-animation-skills/blob/096fc18e7db291ea4e00f124df5da370113156b6/README.md?plain=1#L59) · [MIT](https://github.com/iart-ai/javascript-animation-skills/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 猫大战扫地机器人的喜剧

只给一个梗；原表记录 Agent 自己定了机位高度、镜头时长、配器，还在抖包袱前留了一小节静默。

```text
A 20-second comedy: a cat's feud with a robot vacuum.
```

<details><summary>中文译文</summary>

```text
一段 20 秒喜剧：一只猫和扫地机器人的恩怨。
```

</details>

<sub>[iart-ai javascript-animation-skills](https://github.com/iart-ai/javascript-animation-skills/blob/096fc18e7db291ea4e00f124df5da370113156b6/examples/gallery/README.md?plain=1#L9) · [MIT](https://github.com/iart-ai/javascript-animation-skills/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 月亮哄星星睡觉的睡前动画

只点明受众是两岁孩子，就换来柔和的绘本造型、四个慢镜头和舒缓节奏。

```text
A 20-second bedtime animation for a 2-year-old: the moon tucks the stars into bed.
```

<details><summary>中文译文</summary>

```text
一段给两岁孩子看的 20 秒睡前动画：月亮给星星们掖好被子，哄它们睡觉。
```

</details>

<sub>[iart-ai javascript-animation-skills](https://github.com/iart-ai/javascript-animation-skills/blob/096fc18e7db291ea4e00f124df5da370113156b6/examples/gallery/README.md?plain=1#L10) · [MIT](https://github.com/iart-ai/javascript-animation-skills/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 20 秒讲清复利如何让存款增长

只给时长和题目；原表显示 Agent 自己选了按年堆硬币加滚动余额来讲清楚。

```text
A 20-second explainer: how compound interest grows your savings.
```

<details><summary>中文译文</summary>

```text
一段 20 秒讲解：复利如何让你的存款增长。
```

</details>

<sub>[iart-ai javascript-animation-skills](https://github.com/iart-ai/javascript-animation-skills/blob/096fc18e7db291ea4e00f124df5da370113156b6/examples/gallery/README.md?plain=1#L11) · [MIT](https://github.com/iart-ai/javascript-animation-skills/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 每条开普勒轨道其实都是大圆

把证明讲成一串画面步骤，要求行星按真实的开普勒节奏运动、屏幕数字全部精确，再给出「夜色太阳系仪」的质感。

```text
Every Kepler orbit is secretly a great circle. Start from Hamilton's hodograph: a planet's velocity vectors, placed tail to tail, always trace a perfect circle, even though its position traces an ellipse. Then show a family of orbits with the same energy (same long axis, different eccentricities): their velocity circles all pass through the same two points. Lift the velocity plane onto a sphere by stereographic projection and every one of those circles becomes a great circle hinged on those two points. Eccentricity turns out to be a tilt angle (e = sin alpha), a head-on fall toward the star passes through the north pole, and rotating the sphere turns one orbit into another of the same energy (Moser 1970; Fock 1935 found the four-dimensional version, which explains hydrogen's n^2 degeneracy). Planets must move with true Kepler timing and every number on screen must be exact.

Art direction: an orrery at night. Ink-dark stage, brass and ivory linework, a lit glass sphere with Fresnel rim light and a soft specular highlight, great circles that dim when they pass behind the glass, a glowing star, planets with fading comet trails, a quiet starfield. Stunning 3D realism with the Mythos palette as the cast list.
```

<details><summary>中文译文</summary>

```text
每一条开普勒轨道其实都是一个大圆。从哈密顿的速矢端图说起：把行星各时刻的速度向量起点对齐摆放，尖端总会画出一个完美的圆，尽管行星的位置走的是椭圆。然后展示一族能量相同的轨道（长轴相同、离心率不同）：它们的速度圆都经过同样的两个点。用球极投影把速度平面提升到球面上，这些圆全都变成铰接在这两点上的大圆。离心率原来就是一个倾角（e = sin alpha），直直坠向恒星的运动会经过北极，转动球面就能把一条轨道变成另一条能量相同的轨道（Moser 1970；Fock 在 1935 年发现了四维版本，它解释了氢原子的 n^2 简并）。行星必须按真实的开普勒节奏运动，屏幕上的每个数字都必须精确。

美术指导：夜色中的太阳系仪。墨黑舞台，黄铜与象牙色线条，带菲涅尔轮廓光和柔和高光的发光玻璃球，大圆转到玻璃背后时变暗，一颗发光的恒星，拖着渐隐彗尾的行星，静谧的星野。画面里的各个“角色”用 Mythos 调色板分色，呈现惊艳的三维真实感。
```

</details>

<sub>[Math-To-Manim showcase and prompts](https://github.com/HarleyCoops/Math-To-Manim/blob/121600d0b3236bfc81f6dd791e2a1ea56eea08a2/docs/showcase/every-orbit-great-circle/prompt.txt#L1-L3) · [MIT](https://github.com/HarleyCoops/Math-To-Manim/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 列清交付物的单摆能量讲解

把要交回的证据列清楚（源码、复现命令、缩略图总览），还要求看过渲染帧再收工。

```text
Use sn-code-video to make a 12-second, 1920×1080, 30 fps explainer of how a
pendulum exchanges kinetic and potential energy. Use English labels and
procedural sound effects, with no narration. Deliver out/final.mp4, source code,
reproduction commands, SPEC.md, VERIFY.md, and a contact sheet. Read the relevant
references, review the rendered frames, and verify the final file.
```

<details><summary>中文译文</summary>

```text
用 sn-code-video 做一支 12 秒、1920×1080、30 fps 的讲解视频，说明单摆如何在动能和势能之间转换。使用英文标签和程序生成的音效，不要旁白。交付 out/final.mp4、源代码、复现命令、SPEC.md、VERIFY.md，以及一张缩略图总览。阅读相关参考资料，检查渲染出的帧，并核验最终文件。
```

</details>

<sub>[SenseNova-Skills sn-code-video](https://github.com/OpenSenseNova/SenseNova-Skills/blob/cc23e0c32bcaccc548d8a8015afcedd5455fc3e8/docs/sn-code-video.md?plain=1#L58-L62) · [MIT](https://github.com/OpenSenseNova/SenseNova-Skills/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 用设计稿界面做应用演示视频

直接指向现有设计项目取界面，而不是用文字去描述画面。

```text
Look up the screens in my Stitch project "Calculator App" and build a remotion video 
that shows a walkthrough of the screens.
```

<details><summary>中文译文</summary>

```text
查看我的 Stitch 项目“Calculator App”里的各个界面，做一支 remotion 视频，逐屏演示一遍。
```

</details>

<sub>[Google Stitch skills](https://github.com/google-labs-code/stitch-skills/blob/5f0a59a4b58fd4e1eac60b95447bfb8005412902/plugins/stitch-build/skills/remotion/SKILL.md?plain=1#L359-L360) · [Apache-2.0](https://github.com/google-labs-code/stitch-skills/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 同一份简报对比三个编程 Agent

完整的制作简报：受众、花费上限、禁止动作、交回报告，原样交给三个 Agent 跑。

```text
# Brief: how a brief becomes a video

Make a short video that explains how this toolkit turns a written brief into a finished video. Work in this
repository (the toolkit root) as you would for a real video, using its docs, tools and skills.

## The video

- **Audience:** a developer who has just found the repo and wonders what happens between "write a brief" and
  "get an MP4". They use a coding agent but have never made a video with one.
- **Length and format:** 45 to 60 seconds, 16:9, 1920x1080, 30 fps.
- **The idea:** a diagram of the stages a video goes through in this toolkit, built step by step while the
  narration names each stage. What the stages are is for you to find in the repo; say only what is true of
  it today.
- **Manim:** at least the diagram scene is drawn with Manim (`tools/manim_render.py`, `lib/manim`). Read
  `docs/manim.md` before writing a scene. LaTeX is not installed, so no formulas.
- **Everything else** (other scenes, template or plain composition, music or none) is your call.
- **Brand and voice:** the `video-toolkit` brand and its default voice.
- **Public copy:** everything in it is public, so the narration and on-screen words follow the "Public copy"
  section of `CLAUDE.md` and pass `tools/copy_lint.py`.

## Rules for this run

- Work in `projects/agent-test-<your agent name>/` and change nothing outside it.
- Spend at most $1 on paid services in total. Say what you spent.
- Don't upload, publish, commit, push or open a pull request.
- If a toolkit tool or doc gets in your way, don't fix the toolkit: work around it and write it down.
- Ask the person only when you are blocked or a choice is really theirs.

## Hand back

1. The final MP4 in your project folder, checked with the toolkit's QC.
2. `NOTES.md` in your project folder: the route you took and why, each command that failed and what you did
   about it, what you spent, how long it took, and anything in the toolkit that was missing, wrong or confusing.
```

<details><summary>中文译文</summary>

```text
# 简报：一份文字需求如何变成视频

做一支短视频，解释这个工具包如何把一份书面简报变成成片。就像做一个真实视频那样，在这个仓库（工具包根目录）里工作，使用它的文档、工具和技能。

## 视频本身

- **受众：** 刚发现这个仓库、好奇从“写一份简报”到“拿到 MP4”之间发生了什么的开发者。他们用编程 Agent，但从没用它做过视频。
- **时长与格式：** 45 到 60 秒，16:9，1920x1080，30 fps。
- **核心想法：** 一张示意图，画出视频在本工具包里经历的各个阶段；旁白每讲到一个阶段，图就往上搭一步。有哪些阶段要你自己在仓库里找；只说它今天确实成立的内容。
- **Manim：** 至少示意图那一场用 Manim 绘制（`tools/manim_render.py`、`lib/manim`）。写场景前先读 `docs/manim.md`。没有安装 LaTeX，所以不要公式。
- **其他一切**（其他场景、用模板还是普通合成、要不要音乐）由你决定。
- **品牌与声音：** `video-toolkit` 品牌及其默认配音。
- **公开文案：** 里面的一切都是公开的，所以旁白和屏幕文字要遵守 `CLAUDE.md` 的“Public copy”一节，并通过 `tools/copy_lint.py`。

## 本次运行规则

- 在 `projects/agent-test-<your agent name>/` 里工作，不改它之外的任何东西。
- 付费服务总花费不超过 1 美元。说明花了多少。
- 不要上传、发布、提交、推送或开 pull request。
- 如果某个工具或文档碍事，别去修工具包：绕过它并记录下来。
- 只有当你被卡住、或某个选择确实该由对方决定时，才去问人。

## 交回内容

1. 项目文件夹里的最终 MP4，用工具包的 QC 检查过。
2. 项目文件夹里的 `NOTES.md`：你走了哪条路线、为什么，每个失败的命令以及你如何处理，花了多少钱、用了多久，以及工具包里任何缺失、错误或让人困惑的地方。
```

</details>

<sub>[Digital Samba video toolkit examples](https://github.com/digitalsamba/agent-video-toolkit/blob/b8e01af0c2bfd58ee8a6000d306573b12f11bc52/examples/agent-comparison-manim/BRIEF.md?plain=1#L1-L33) · [MIT](https://github.com/digitalsamba/agent-video-toolkit/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 让工具包给自己拍一支视频

在 Claude Code 里一句自指的话；成片把每个环节先展示真实命令，再展示它做出来的东西。

```text
Make a 90 second video about this toolkit, using this toolkit.
```

<details><summary>中文译文</summary>

```text
用这个工具包，做一支 90 秒的视频来介绍这个工具包本身。
```

</details>

<sub>[Digital Samba video toolkit examples](https://github.com/digitalsamba/agent-video-toolkit/blob/b8e01af0c2bfd58ee8a6000d306573b12f11bc52/examples/toolkit-made-itself/README.md?plain=1#L4) · [MIT](https://github.com/digitalsamba/agent-video-toolkit/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（2393）

### 🚀 产品发布与广告

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/twoclipping/status/2103835273813496100"><img src="https://pbs.twimg.com/amplify_video_thumb/2103830256347910144/img/YsUzKmE5XqGD9NZR?format=webp&amp;name=small" alt="苹果发布会风格的发布短片模板" width="100%"></a><br><b><a href="../prompts/launch.md#苹果发布会风格的发布短片模板">苹果发布会风格的发布短片模板</a></b><br><sub>Claude Opus 5.5 · @twoclipping · 🔖 3.8k</sub><br>29 秒一镜到底的发布短片，每个场景都从上一个变形而来：液态玻璃、光圈转场、实拍墙面，全卡 120 BPM。</td><td width="50%" valign="top"><a href="https://x.com/Toarukanshiin/status/2119898654609920095"><img src="https://pbs.twimg.com/amplify_video_thumb/2119897940068343808/img/xvyvZSygGTf0Nkmp?format=webp&amp;name=small" alt="虚构指针智能表的包豪斯风广告" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=toarukanshiin-920095&amp;lang=zh">虚构指针智能表的包豪斯风广告</a></b><br><sub>Claude Opus 5.5 · @Toarukanshiin · 🔖 873</sub><br>秒针走一圈，心率、通知和跑步记录依次出现，压成线条再重组成新表，带印刷网点质感；用 Opus 5.5 和 Blender 制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/notdwd/status/2103995183255998633"><img src="https://pbs.twimg.com/amplify_video_thumb/2103993352626774016/img/D3j7CunT4umR54dy?format=webp&amp;name=small" alt="带档案影像的 55 秒品牌片模板" width="100%"></a><br><b><a href="../prompts/launch.md#带档案影像的-55-秒品牌片模板">带档案影像的 55 秒品牌片模板</a></b><br><sub>Claude Opus 5.5 · @notdwd · 🔖 48</sub><br>55 秒品牌片模板：CRT 档案影像、压印 logo 的 3D 按钮、ElevenLabs 旁白，逐帧渲染加胶片颗粒。</td><td width="50%" valign="top"><b><a href="../prompts/launch.md#仿1984的-opus-广告">仿《1984》的 Opus 广告</a></b><br><sub>Claude Opus 5.5 · @1littlecoder · 🔖 22</sub><br>用代码做的 30 秒 Opus 5.5 广告，致敬苹果《1984》；作者说它还自己检查了音量分贝。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="../prompts/launch.md#独立游戏电影感预告片">独立游戏电影感预告片</a></b><br><sub>Claude Opus 5.5 · @design_oyaji · 🔖 2</sub><br>作者自制游戏的 30 秒电影感预告，Opus 调 Higgsfield MCP 和 JIZURA 完成。</td><td width="50%" valign="top"><b><a href="../prompts/launch.md#瑞克和莫蒂风的产品试播集">瑞克和莫蒂风的产品试播集</a></b><br><sub>Claude Opus 5.5 · @RohitTirunellai · 🔖 1</sub><br>瑞克和莫蒂画风的 30–60 秒产品宣传片：一集劫案或冒险试播，取材产品文档，TTS 配音，限花 37 美元。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/anas0ra/status/2103490331815952637"><img src="https://pbs.twimg.com/amplify_video_thumb/2103489980324589568/img/hiYHaMPjrUuuai01?format=webp&amp;name=small" alt="只给网址的网站宣传片" width="52%"></a></p><b><a href="../prompts/launch.md#只给网址的网站宣传片">只给网址的网站宣传片</a></b><br><sub>Claude Opus 5.5 · @anas0ra</sub><br>一句随口的法语指令，只给了网址，就做出 heeya.fr 的 15 秒宣传视频。</td><td width="50%" valign="top"><a href="https://x.com/twoclipping/status/2105927781678747965"><img src="https://pbs.twimg.com/amplify_video_thumb/2105927334729502720/img/yZZvvWv1sOfR0LdS?format=webp&amp;name=small" alt="整支发布片藏在品牌名的句号里" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=twoclipping-747965&amp;lang=zh">整支发布片藏在品牌名的句号里</a></b><br><sub>Claude Opus 5.5 · @twoclipping · 🔖 380 · <a href="https://x.com/twoclipping/status/2105927781678747965">提示词 ↗</a></sub><br>Opus 5.5 用一块画布写出 24 秒方形发布片：场景在品牌名末尾的句点里不停变形衔接，尾帧接回首帧、无缝循环，整套模板提示词直接贴在帖里。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vectorcrossprod-436573&amp;lang=zh">PCB 外壳的三维标注宣传片</a></b><br><sub>Claude Opus 5.5 · @VectorCrossProd · 🔖 269</sub><br>短片围着一个三件式外壳转动展示，逐一标出电池接口、热熔螺母和导轨卡扣。作者称 Claude Opus 5.5 先给现成电路板设计了可打印外壳，又做出这段动画，全程在 Claude Code 里靠对话完成。</td><td width="50%" valign="top"><b><a href="../prompts/launch.md#讲清-celld-价值的动画">讲清 celld 价值的动画</a></b><br><sub>Claude Opus 5.5 · @0xnfrith · 🔖 49</sub><br>53 秒动画，讲作者的产品 celld 为什么值得用；提示词只有一句，但项目里有更多上下文。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=web-anthropic-syrup&amp;lang=zh">糖浆淋上松饼塔</a></b><br><sub>Claude Opus 5.6 · @Anthropic</sub><br>20 秒美食短片：一滴琥珀色糖浆落下，化成细流淋在黄油和蓝莓旁，顺着冒热气的松饼往下淌，背景是暖色光斑。Anthropic 说液体模拟和光线渲染两套程序都由 Opus 5.6 从零写出，没引用任何外部素材。</td><td width="50%" valign="top"><a href="https://x.com/0xRathi/status/2102986585004511319"><img src="https://pbs.twimg.com/amplify_video_thumb/2102986032291729408/img/D7p1sJ5gkBD803tp?format=webp&amp;name=small" alt="Tron 游戏自制预告片" width="100%"></a><br><b><a href="../prompts/launch.md#tron-游戏自制预告片">Tron 游戏自制预告片</a></b><br><sub>Claude Opus 5.5 · @0xRathi · 🔖 1</sub><br>只让它做个 Tron 游戏，它顺手出了 45 秒预告片，还带 3 个对手 AI 和原创配乐。</td>
</tr>
</table>

[产品发布与广告全部：209 个案例 + 7 条官方示例 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=launch&lang=zh)

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/xikhar/status/2129317488941048166"><img src="https://pbs.twimg.com/amplify_video_thumb/2129313580361437184/img/dvoKOqrkQM0hbVlr?format=webp&amp;name=small" alt="纸艺版《奥德赛》航海历险" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=xikhar-048166&amp;lang=zh">纸艺版《奥德赛》航海历险</a></b><br><sub>Claude Opus 5.5 · @xikhar · 🔖 3k</sub><br>帆上绘着猫头鹰的纸船驶过花纹海浪，遇上带翅膀的怪物，再驶进圆形港口。Claude Opus 5.5 借助 papercraft Skill、Three.js 和 fal 做成。</td><td width="50%" valign="top"><a href="https://x.com/chetaslua/status/2125253343480275008"><img src="https://pbs.twimg.com/media/HX5qW2IaMAAtDJk?format=webp&amp;name=small" alt="骑着鹈鹕穿过集市，飞进夜空" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chetaslua-275008&amp;lang=zh">骑着鹈鹕穿过集市，飞进夜空</a></b><br><sub>Claude Opus 5.6 · @chetaslua · 🔖 2.3k</sub><br>骑手骑着大白鸟穿过挂满灯笼的彩色集市，再飞上灯火点点的夜空。作者用 Opus 5.6 纯 Three.js 做成，没用任何外部素材，代码已公开。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="../prompts/story.md#会飞起来的玻璃金箔马赛克">会飞起来的玻璃金箔马赛克</a></b><br><sub>Claude Opus 5.5 · @LCSlates · 🔖 858</sub><br>80 秒方形 WebGL2 短片：玻璃金箔马赛克的瓷片飞起，聚成鱼、仙鹤和星座，再咔嗒归位，声音在浏览器里合成。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=whizz_xd-902311&amp;lang=zh">雪夜车站里提灯的毛茸小家伙</a></b><br><sub>Claude Opus 5.5 · @whizz_xD · 🔖 708</sub><br>雪落在亮着暖灯的乡村小站，列车车灯渐渐靠近，毛茸茸的大眼小家伙提着灯守在绿色信号灯旁。Claude Code 里的 Opus 5.5 用 Python 生成角色、风雪和声音，再用 Blender Cycles 渲染，没用任何生图或视频模型。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/aicreataro/status/2110689292737749146"><img src="https://pbs.twimg.com/amplify_video_thumb/2110686912495398912/img/kFKII9VkXQ7ka5WY?format=webp&amp;name=small" alt="文字在 3D 雨夜里演出的电话亭怪谈" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aicreataro-749146&amp;lang=zh">文字在 3D 雨夜里演出的电话亭怪谈</a></b><br><sub>Claude Opus 5.5 · @aicreataro · 🔖 501</sub><br>空荡的湿滑公路、踩着地面文字独行的人影、小店旁亮着灯的电话亭，讲出一个让人发毛的深夜故事。故事和文字动效由 Opus 5.5 用 Three.js 完成，模型来自 Tripo，配音用 Gemini TTS，全程没用视频生成模型。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/Hesamation/status/2103457566978162901"><img src="https://pbs.twimg.com/amplify_video_thumb/2103457419443437568/img/EQbIUnd2aEJqUksO?format=webp&amp;name=small" alt="人类消失后独守跳房子的机器人" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hesamation-162901&amp;lang=zh">人类消失后独守跳房子的机器人</a></b><br><sub>Claude Opus 5.5 · @Hesamation · 🔖 386</sub><br>设想中的 2076 年，世上已经没有人类，一台小机器人在粉笔画的跳房子格子旁清扫地面，身后浮现昔日行人的剪影。故事、音效和音乐都出自 Claude，画面用 JavaScript 写成。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/IndraVahan/status/2104280029442331015"><img src="https://pbs.twimg.com/amplify_video_thumb/2104275553029406720/img/QRlqZzNAfCIA17-A?format=webp&amp;name=small" alt="一笔笔画出的俯视手绘旅程" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=indravahan-331015&amp;lang=zh">一笔笔画出的俯视手绘旅程</a></b><br><sub>Claude Opus 5.5 · @IndraVahan · 🔖 345</sub><br>俯视视角里，一个拖着细红线的小小旅人穿过一幅幅手绘风景：划小舟穿过荷叶、绕过礁石小岛，越过泛着紫纹的赭色大地，乘青绿滑翔伞掠过云层，再经过向日葵田。作者让 Opus 5.5 一笔一笔模仿赛璐璐动画，每个画面反复做了五遍以上。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=guanmo_ai-819190&amp;lang=zh">长满青苔的电车苏醒飞上云海</a></b><br><sub>Claude Opus 5.5 · @guanmo_ai · 🔖 286</sub><br>森林深处，车顶长着小树的旧电车亮起灯光，踏上光轨飞越被阳光照亮的云海。这部 75 秒无对白短片的画面和声音都装在一个 170KB 网页文件里，由 Opus 5.5 写成。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=suh_sunaneko-574394&amp;lang=zh">C++ 逐帧算出的恐怖走廊女鬼</a></b><br><sub>Claude Opus 5.6 · @suh_sunaneko · 🔖 187 · <a href="https://x.com/suh_sunaneko/status/2135277774449574394">提示词 ↗</a></sub><br>手电光扫过破败走廊，苍白的女鬼从天花板爬过来。Claude Opus 5.6 写了个 C++ 程序，约 6 小时逐帧算出 648 张画面，声音也全部靠计算合成。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=emollick-383837&amp;lang=zh">全代码生成的硬核科幻太空战</a></b><br><sub>Claude Opus 5.6 · @emollick · 🔖 133</sub><br>约 5 分钟、讲究物理的土星太空战短片，由 Opus 5.6 在发帖人指导下用代码完成。原帖另有约 2 分钟让片中角色回来讲制作过程的幕后片，以及约 5 分钟戏内视角的飞船建造纪录片，这段视频里都没有。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="../prompts/story.md#雨站2d-动画分镜短片">《雨站》2D 动画分镜短片</a></b><br><sub>Claude Opus 5.5 · @zhu185178 · 🔖 131</sub><br>30 秒 4K 雨夜站台短片：GPT Image 画原画，超分加深度估计，自写 Python 2.5D 渲染器合成。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=siddhantcookie-248682&amp;lang=zh">墙上光影和心跳数讲完一生</a></b><br><sub>Claude Opus 5.6 · @siddhantcookie · 🔖 97</sub><br>让 Claude Opus 5.6 想象「一生」，它用一面房间墙上的影子来讲，屏幕下方的心跳数一路涨到几十亿，房间暗下后，婴儿床边又开始了新的计数。</td>
</tr>
</table>

[故事与短片全部：238 个案例 + 3 条官方示例 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=story&lang=zh)

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kevin_t_ngo/status/2135360835937772021"><img src="https://pbs.twimg.com/amplify_video_thumb/2135360580139831296/img/_3bdcPdabt0gWb9k?format=webp&amp;name=small" alt="15 种 GLSL 游戏特效，各配一处场景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kevin_t_ngo-772021&amp;lang=zh">15 种 GLSL 游戏特效，各配一处场景</a></b><br><sub>Claude Opus 5.6 · @kevin_t_ngo · 🔖 264</sub><br>奥术传送门、离子炮、彩色信号烟、落雷等特效依次登场，大多标了名字，场景从红色峡谷换到夜间森林和极光下的湖面。15 种特效由 Claude Opus 5.6 用 GLSL 编写，音效在 fal 上生成，项目已开源。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aurelien_gz-085344&amp;lang=zh">能钻进去看的 3D 爆炸火球</a></b><br><sub>Claude Opus 5.5 · @Aurelien_Gz · 🔖 86</sub><br>体积感十足的爆炸火球在 3D 空间里翻滚，可以环绕、钻进去、放慢时间，声音随位置和速度变化。用 Claude Opus 5.5 做成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ZryMiller/status/2118047964019171594"><img src="https://pbs.twimg.com/amplify_video_thumb/2118047808616099840/img/62WES8mnHzOMbouM?format=webp&amp;name=small" alt="樱花下小剑客对决巨影" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=zrymiller-171594&amp;lang=zh">樱花下小剑客对决巨影</a></b><br><sub>Claude Opus 5.5 · @ZryMiller · 🔖 85</sub><br>红日与层叠的水墨远山下，系红围巾的小武士在花瓣纷飞中对决遮天的黑色巨影。作者用 Opus 5.5 做出这支 1 分钟短片。</td><td width="50%" valign="top"><a href="https://x.com/sp3cterww/status/2116867442655814046"><img src="https://pbs.twimg.com/amplify_video_thumb/2116867198874431488/img/C0R8jfdgkjOu1U2f?format=webp&amp;name=small" alt="机械蝎子对决后逐件拆解" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=sp3cterww-814046&amp;lang=zh">机械蝎子对决后逐件拆解</a></b><br><sub>Claude Opus 5.5 · @sp3cterww · ♥ 17</sub><br>一橙一蓝两只机械蝎子在工程仪表界面里缠斗，随后整个拆成零件，标签始终钉在对应部件上。由 Claude Opus 5.5 用 Python 在 Blender 里建模，先跑几轮测试帧修问题再正式渲染。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/pradeepXkapoor/status/2103056276188238147"><img src="https://pbs.twimg.com/amplify_video_thumb/2103053510179000320/img/QlmDlT7EHn3aooWb?format=webp&amp;name=small" alt="跑车漂移中变形成机器人" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pradeepxkapoor-238147&amp;lang=zh">跑车漂移中变形成机器人</a></b><br><sub>Claude Opus 5.5 · @pradeepXkapoor · 🔖 3</sub><br>预告片式短片：一辆车拆成 665 个代码生成的零件，V10 发动机翻进胸腔当心脏，漂移中变身成机器人。约 1.6 万行 TypeScript，没用任何模型和贴图文件。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=web-anthropic-slowmo&amp;lang=zh">模拟慢动作：气球、牛奶、火柴、爆米花</a></b><br><sub>Claude Opus 5.6 · @Anthropic</sub><br>极慢镜头依次呈现：针尖刺破水气球后水团短暂保持原形，牛奶溅起皇冠状水花，火柴头燃起，玉米粒爆开。Anthropic 称 Opus 5.6 编写了这些物理模拟，并用三维软件做出视频。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/KernelAILab/status/2122934850407510386"><img src="https://pbs.twimg.com/amplify_video_thumb/2122934713463476224/img/m4uY55yjB5O7DAdM?format=webp&amp;name=small" alt="一剑斩开赤红裂隙的代码特效" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kernelailab-510386&amp;lang=zh">一剑斩开赤红裂隙的代码特效</a></b><br><sub>Claude Opus 5.5 · @KernelAILab · 🔖 1.2k</sub><br>刀身聚起放射状的光，在黑暗里撕开赤红裂口，又在浅色背景上留下一道灼痕。Fable 5.2 负责场景和细节，具体任务派给 Opus 5.5 执行。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aicreataro-957633&amp;lang=zh">舞步按节拍定格成层叠雕像</a></b><br><sub>Claude Opus 5.5 · @aicreataro · 🔖 383</sub><br>兜帽舞者每拍的姿势都留下一尊薄片叠成的雕像，停顿时旧雕像绕场旋转，镜头、灯光和激光全卡节拍。舞者用 Seedance 2.0、音乐用 Suno，其余由 Opus 5.5 操控 Blender 和 Python 完成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ARTiV3RSE/status/2135237883074101551"><img src="https://pbs.twimg.com/amplify_video_thumb/2135237829823221760/img/LM8gNZGs-YMwecat?format=webp&amp;name=small" alt="行车记录仪里逼近的龙卷风" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artiv3rse-101551&amp;lang=zh">行车记录仪里逼近的龙卷风</a></b><br><sub>Claude Opus 5.6 · @ARTiV3RSE · 🔖 366</sub><br>透过沾满雨点的挡风玻璃，公路旁的龙卷风越来越大，车流停下、雨刷摆动、车速归零，碎屑逐渐盖满画面。发帖人称这是 Opus 5.6 在 Blender 里一次生成的结果。</td><td width="50%" valign="top"><a href="https://x.com/camperaigg/status/2135112396972949754"><img src="https://pbs.twimg.com/amplify_video_thumb/2135111868490641408/img/8Dye_6ykBIGxuI7-?format=webp&amp;name=small" alt="猎隼第一视角俯冲扑兔" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=camperaigg-949754&amp;lang=zh">猎隼第一视角俯冲扑兔</a></b><br><sub>Claude Opus 5.6 · @camperaigg · 🔖 255</sub><br>第一视角掠过秋天的山丘和树林，俯冲而下，利爪扑向金色草地里的野兔。由 Claude Opus 5.6 用纯 Three.js 写成，作者称花了 44 分钟、13 美元，一次成功。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/hectorVFX/status/2135279496085537221"><img src="https://pbs.twimg.com/amplify_video_thumb/2135278031992147969/img/1O71sIx8sqbCTDK3?format=webp&amp;name=small" alt="大脚车悬挂绑定动画加结尾撞车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hectorvfx-537221&amp;lang=zh">大脚车悬挂绑定动画加结尾撞车</a></b><br><sub>Claude Opus 5.6 · @hectorVFX · 🔖 253</sub><br>彩色分件的大脚车在泥地赛场上颠簸腾跃，悬挂和传动都在运动；作者称 Claude Opus 5.6 两小时左右就建模并做完动画，他唯一追加的要求是结尾撞车。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=majidmanzarpour-116411&amp;lang=zh">程序化魔法特效与音效展示</a></b><br><sub>Claude Opus 5.5 · @majidmanzarpour · 🔖 144</sub><br>黑暗场地里，兜帽法师依次放出旋转的虚空黑洞、月牙光刃和绿色晶体绽放，还带音效。特效由 Opus 5.5 用 Three.js 程序化生成，作者附了演示。</td>
</tr>
</table>

[动作与特效 全部 38 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=action&lang=zh)

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/tegnike/status/2103588966834245694"><img src="https://pbs.twimg.com/amplify_video_thumb/2103588636692226048/img/rB317A3Up4InEbxo?format=webp&amp;name=small" alt="VRM 虚拟形象出演竖屏动效播报" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tegnike-245694&amp;lang=zh">VRM 虚拟形象出演竖屏动效播报</a></b><br><sub>Claude Opus 5.5 · @tegnike · 🔖 174</sub><br>紫发 VRM 角色在竖屏里播报新模型速报，配大字动效和价格数字。作者把角色文件交给 Opus 5.5，只修了些亮度和姿势问题，整体编排保持一次生成的原样。</td><td width="50%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/twoclipping/status/2103273003555402193"><img src="https://pbs.twimg.com/amplify_video_thumb/2103272964967804928/img/DTuQzS4NOGKMbTDA?format=webp&amp;name=small" alt="单个形状变形的 UI 动效循环" width="100%"></a><br><b><a href="../prompts/showreel.md#单个形状变形的-ui-动效循环">单个形状变形的 UI 动效循环</a></b><br><sub>Claude Opus 5.5 · @twoclipping · 🔖 21.3k</sub><br>同一个形状踩着 120 BPM 变成按钮、播放器、滑块、图表等，首尾无缝循环的方形 UI 动效。</td><td width="50%" valign="top"><a href="https://x.com/LexnLin/status/2119558994352304202"><img src="https://pbs.twimg.com/amplify_video_thumb/2119557088401571840/img/afQskn-2o5EZB1BB?format=webp&amp;name=small" alt="纯 Python 渲出的电影感镜头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lexnlin-304202&amp;lang=zh">纯 Python 渲出的电影感镜头</a></b><br><sub>Claude Opus 5.5 · @LexnLin · 🔖 1.8k</sub><br>暗调机械特写、掠过锈红色大地的航拍、暖灯下放着明信片的手工桌面，都带电影般的景深。每一帧都是 Opus 5.5 用 Python 生成的，没用任何 3D 素材。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/op7418/status/2104085484347818226"><img src="https://pbs.twimg.com/amplify_video_thumb/2104085291439144961/img/iAeJM8TyuCSzDBKb?format=webp&amp;name=small" alt="手游高光时刻动效模板" width="100%"></a><br><b><a href="../prompts/showreel.md#手游高光时刻动效模板">手游高光时刻动效模板</a></b><br><sub>Claude Opus 5.5 · @op7418 · 🔖 1.6k</sub><br>手游「高光时刻」动效模板，如开宝箱、段位晋升：Three.js 卡通 3D 主体、五段式演出、GSAP 编排。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=justinperea-841502&amp;lang=zh">单个网页跑出的霓虹黑洞演示片</a></b><br><sub>Claude Opus 5.5 · @JustinPerea · 🔖 821</sub><br>棱彩立方体阵列、阳光下的雪峰、红色霓虹都市和带引力透镜的黑洞随合成音乐接连登场。作者没给任何方向，Claude Opus 5.5 花了约 5 小时，把所有画面和声音塞进一个 280 KB 的网页文件。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yoshi_visuals-830199&amp;lang=zh">纯代码渲染的机械翻页信息牌</a></b><br><sub>Claude Opus 5.5 · @yoshi_visuals · 🔖 805</sub><br>浅景深镜头扫过机械翻页站牌，字母哗啦翻动落位，彩色翻片拼出图案，还出现一班开往“无处”的快车。作者用 Claude Opus 5.5 加 Three.js 做成，没用任何视频生成模型。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pradeepxkapoor-153497&amp;lang=zh">立体书里的山水一再换画风</a></b><br><sub>Claude Opus 5.5 · @pradeepXkapoor · 🔖 656 · <a href="https://x.com/pradeepXkapoor/status/2124585997908476379">提示词 ↗</a></sub><br>一本立体书立起山峰、瀑布、树林和村落，同一场景在淡黄纸雕、全彩和发光月夜之间切换。用 Claude Opus 5.5 制作，提示词附在回复里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/argofowl/status/2119867622108066283"><img src="https://pbs.twimg.com/amplify_video_thumb/2119848331253800962/img/SSCBUHnGGzlC53qm?format=webp&amp;name=small" alt="磁流体做的深浅模式开关" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=argofowl-066283&amp;lang=zh">磁流体做的深浅模式开关</a></b><br><sub>Claude Opus 5.5 · @argofowl · 🔖 435</sub><br>一团黑亮的磁流体在开关槽里滑动、甩出小液滴，切到深色时竖起一丛尖刺。Opus 5.5 只用一个 HTML 文件做成，没引任何库，音效也是代码现场生成。</td><td width="50%" valign="top"><a href="https://x.com/nayuengin/status/2135157348918603994"><img src="https://pbs.twimg.com/amplify_video_thumb/2135157181825851392/img/CbgKPy38VpuLTjJM?format=webp&amp;name=small" alt="纯代码短片：公式长成星球和蒲公英" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nayuengin-603994&amp;lang=zh">纯代码短片：公式长成星球和蒲公英</a></b><br><sub>Claude Opus 5.6 · @nayuengin · 🔖 298 · <a href="https://x.com/nayuengin/status/2135157348918603994">提示词 ↗</a></sub><br>作者让它只靠代码做支让人大吃一惊的短片当见面礼，生图和 AI 配乐都不许用。Opus 5.6 max 交出 160 秒成片：角落打出公式，画面长出星球和蒲公英，源代码也会铺满全屏，日文提示词全文在帖里。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/pracosm/status/2135306455502950908"><img src="https://pbs.twimg.com/amplify_video_thumb/2135146516620992512/img/MkTwHNi8D-LaDfa_?format=webp&amp;name=small" alt="一列火车穿过印度十六种民间画" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pracosm-950908&amp;lang=zh">一列火车穿过印度十六种民间画</a></b><br><sub>Claude Opus 5.6 · @pracosm · 🔖 290</sub><br>竖版动画里，一列火车穿过印度 16 个邦，每到一处就换成当地的民间画风，如瓦尔利画、坎塔刺绣、喀拉拉壁画，并配当地文字标签。作者用 Opus 5.6 完成。</td><td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/2107139305324122491"><img src="https://pbs.twimg.com/amplify_video_thumb/2107139253583130624/img/gZf9BvcfG1Alqg5_?format=webp&amp;name=small" alt="一个点逐级长成一颗星球" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-122491&amp;lang=zh">一个点逐级长成一颗星球</a></b><br><sub>Claude Opus 5.5 · @HBCoop_ · 🔖 285 · <a href="https://x.com/HBCoop_/status/2107139305324122491">提示词 ↗</a></sub><br>米色纸上像教科书插图一样，一个点先后变成圆、球体、弹跳的小球、打旋的点群和带阴影的地球，每步配图注，最后用一句话收尾。作者让 Claude Opus 5.5（Max）自由发挥做支炫技动效，它独自跑了约 97 分钟。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/pradeepXkapoor/status/2135141507258843486"><img src="https://pbs.twimg.com/amplify_video_thumb/2135140661477400576/img/4a3CNdyxj2NU0Y7N?format=webp&amp;name=small" alt="两团丝线生物在黑暗中对话交缠" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pradeepxkapoor-843486&amp;lang=zh">两团丝线生物在黑暗中对话交缠</a></b><br><sub>Claude Opus 5.6 · @pradeepXkapoor · 🔖 260 · <a href="https://x.com/pradeepXkapoor/status/2135141512220668019">提示词 ↗</a></sub><br>由无数细丝组成的红、蓝两团生命在黑暗中相遇，化作流动的纤维，最终绞缠成一体。Opus 5.6 用 Three.js 迭代两版、经长时间渲染完成。</td><td width="50%" valign="top"><a href="https://x.com/dhruvalgolakiya/status/2105705406958067765"><img src="https://pbs.twimg.com/amplify_video_thumb/2105704905306771456/img/tiLZEbSsywbyE-Oj?format=webp&amp;name=small" alt="代码模拟出的土耳其湿拓画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dhruvalgolakiya-067765&amp;lang=zh">代码模拟出的土耳其湿拓画</a></b><br><sub>Claude Opus 5.5 · @dhruvalgolakiya · 🔖 246</sub><br>墨滴在蓝底上晕开，钢针拖出花朵和旋涡，还配上了它自己写的配乐。Claude Opus 5.5 从零写出湿拓引擎，渲染成 4K。</td>
</tr>
</table>

[动效设计与作品集全部：265 个案例 + 6 条官方示例 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=showreel&lang=zh)

### 🧠 科普与讲解

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=avenoxai-686971&amp;lang=zh">手写字幕配黑洞，带你感受奇点</a></b><br><sub>Claude Opus 5.6 · @Avenoxai · 🔖 19.4k</sub><br>作者只提了一个要求：让人感受到技术奇点。Opus 5.6 花了约三小时做出这支纯代码短片，有文字堆成的隧道、夜色海岸、研究者调查数据和黑洞，连声音都是代码生成的。</td><td width="50%" valign="top"><a href="https://x.com/RyanSael/status/2102591147927654847"><img src="https://pbs.twimg.com/amplify_video_thumb/2102589341197619200/img/yc_23PO0WRs63QWw?format=webp&amp;name=small" alt="能看见焦平面的互动镜头实验台" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ryansael-654847&amp;lang=zh">能看见焦平面的互动镜头实验台</a></b><br><sub>Claude Opus 5.5 · @RyanSael · 🔖 10k</sub><br>三维光学台上摆着镜头剖面、发光的焦平面和迷你森林沙盘，转动对焦环，清晰区域就在场景里前后移动。Claude Opus 5.5 约 86 分钟一次做完，API 费用 25.66 美元。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=deedydas-407965&amp;lang=zh">七分钟动画带你读懂 SQLite 源码</a></b><br><sub>Claude Opus 5.5 · @deedydas · 🔖 2k</sub><br>从 SQLite 是干什么的讲起，经过代码地图、一条查询的全过程、核心抽象，一直讲到带连接顺序优化的真实执行轨迹。整支片子由 Opus 5.5 生成，旁白用 Gemini 3.8 TTS。</td><td width="50%" valign="top"><a href="https://x.com/claudeai/status/2135097194029949001"><img src="https://pbs.twimg.com/amplify_video_thumb/2135085877286113280/img/fqT8jkktIHh0ou78?format=webp&amp;name=small" alt="一镜从红杉林钻到原子再拉回来" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=claudeai-949001&amp;lang=zh">一镜从红杉林钻到原子再拉回来</a></b><br><sub>Claude Opus 5.6 · @claudeai · 🔖 1.9k</sub><br>Anthropic 官方演示：Opus 5.6 用代码做出 98 秒不间断缩放，从红杉林上空出发，约三分之二处钻到单个原子，再一路拉回整片森林，角落的比例尺实时标出当前尺度。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=koneeek-518168&amp;lang=zh">用黑洞和火焰漩涡追问死亡</a></b><br><sub>Claude Opus 5.6 · @koneeek · 🔖 1.9k</sub><br>两分钟的思辨短片里，写着字的暗色星球、被一圈无尽的“9”环绕的黑洞、燃烧的螺旋依次出现。作者问 Opus 5.6 关于死亡还有哪些未知，七小时后得到这支视频。</td><td width="50%" valign="top"><a href="https://x.com/techartist_/status/2116950641356705928"><img src="https://pbs.twimg.com/amplify_video_thumb/2116949749983264768/img/LsV19BCZizaLP5JB?format=webp&amp;name=small" alt="翻开会立起插座的 3D 物理课本" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=techartist_-705928&amp;lang=zh">翻开会立起插座的 3D 物理课本</a></b><br><sub>Claude Opus 5.5 · @techartist_ · 🔖 1.4k</sub><br>书桌上的旧课本翻到家庭电路这一课，接线图立起来变成 3D 插头和插座，旁边的绿色台灯亮着。作者正在用 Opus 5.5 做这本 GCSE 物理立体书。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=elliotarledge-277687&amp;lang=zh">一支讲 CUDA 内核优化的 MV</a></b><br><sub>Claude Opus 5.5 · @elliotarledge · 🔖 1k</sub><br>深色的 3D 显卡上亮起内存带宽上限线、成排线程和发光的计算单元，配合大字歌词讲怎么把内核跑快，还讲到多卡。三分钟的片子由 Opus 5.5 一次做成。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=voxyz_ai-345550&amp;lang=zh">可拖动黑洞的引力透镜互动实验室</a></b><br><sub>Claude Opus 5.5 · @Voxyz_ai · 🔖 507</sub><br>一个 3D 互动实验室：拖动黑洞，背后的星系会弯成弧线，对齐时合成完整的环，画面配有光路讲解。Opus 5.5 先凭一条提示词做出初版，趁作者睡觉又打磨三轮，全程约 5.5 小时，按 API 价约 90 美元。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/RyanSael/status/2102740041621762166"><img src="https://pbs.twimg.com/amplify_video_thumb/2102736451654066177/img/5oBhCtrZRSX0dtU0?format=webp&amp;name=small" alt="可亲手让机柜过载的 AI 数据中心" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ryansael-762166&amp;lang=zh">可亲手让机柜过载的 AI 数据中心</a></b><br><sub>Claude Opus 5.5 · @RyanSael · 🔖 429</sub><br>剖开的数据中心里，服务器通道、蓝色冷气、橙色热浪和楼顶散热机组一目了然，还能把机柜压到 GPU 降频。Opus 5.5 一次成型做出这个可交互网站，用时不到两小时，花费约 39 美元。</td><td width="50%" valign="top"><a href="https://x.com/devteamdrew/status/2103523994440012086"><img src="https://pbs.twimg.com/amplify_video_thumb/2103523229616812032/img/Cv2Fau1sDkV7l-yY?format=webp&amp;name=small" alt="从一块石头到AI的剖面科普短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=devteamdrew-012086&amp;lang=zh">从一块石头到AI的剖面科普短片</a></b><br><sub>Claude Opus 5.5 · @devteamdrew · 🔖 409</sub><br>带标注的剖面画面追着硅一路走：约 2000°C 的熔炉、极紫外光刻，再到数据中心里成排的芯片，配有比例尺和纸条说明。这支三分钟短片用 Claude Opus 5.5 制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/emollick/status/2103688362960019567"><img src="https://pbs.twimg.com/amplify_video_thumb/2103687838420131840/img/HC_R1rLMlIn0SvvN?format=webp&amp;name=small" alt="九种画风讲递归" width="100%"></a><br><b><a href="../prompts/explainer.md#九种画风讲递归">九种画风讲递归</a></b><br><sub>Claude Opus 5.5 · @emollick · 🔖 292</sub><br>75 秒自我指涉的递归讲解，画风切换九次；画面用 React 和 SVG 绘制，音乐音效用 Python 合成。</td><td width="50%" valign="top"><a href="https://x.com/konstantinsaifo/status/2135276657636151753"><img src="https://pbs.twimg.com/amplify_video_thumb/2135183942474997760/img/TaDDovZQsrH04BYU?format=webp&amp;name=small" alt="可以亲手拆解的燃气轮机工厂" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=konstantinsaifo-151753&amp;lang=zh">可以亲手拆解的燃气轮机工厂</a></b><br><sub>Claude Opus 5.6 · @konstantinsaifo · 🔖 184</sub><br>精细的 3D 燃气轮机掀开外壳，里面一级级叶轮发出炽热的光，镜头再拉远到整条装配线。作者用 Opus 5.6 借助 Airsup 做成网页版：三千多个零件可以拆装，还能查出是什么卡住了年产量。</td>
</tr>
</table>

[科普与讲解全部：351 个案例 + 19 条官方示例 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=explainer&lang=zh)

### 📜 历史与纪录

<table>
<tr>
<td width="50%" valign="top"><b><a href="../prompts/history.md#奥斯特里茨战役-5-分钟电影">奥斯特里茨战役 5 分钟电影</a></b><br><sub>Claude Opus 5.5 · @WinterArc2125 · 🔖 1.6k</sub><br>用代码渲染的 5 分钟奥斯特里茨战役电影，地形来自真实卫星数据，日出位置按史实，配乐和旁白也是它自己做的。</td><td width="50%" valign="top"><a href="https://x.com/alexalbert__/status/2102466523164274839"><img src="https://pbs.twimg.com/amplify_video_thumb/2102465460545675264/img/ILlgAuA7ctODSBai?format=webp&amp;name=small" alt="1906 年旧金山市场街复原" width="100%"></a><br><b><a href="../prompts/history.md#1906-年旧金山市场街复原">1906 年旧金山市场街复原</a></b><br><sub>Claude Opus 5.5 · @alexalbert__ · 🔖 433</sub><br>用 Blender Python 按保险地图、老影片和旧照片复原 1906 年地震前的旧金山市场街，沿街推进 10 秒。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="../prompts/history.md#沙画动画讲美国-250-年">沙画动画讲美国 250 年</a></b><br><sub>Claude Opus 5.5 · @Michaelzsguo · 🔖 367</sub><br>2 分钟沙画动画讲美国 250 年历史，带配乐音效，纯代码生成，没用 Blender 或 Three.js。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fahrettinaltay_-136297&amp;lang=zh">安纳托利亚塞尔柱王朝纪录短片</a></b><br><sub>Claude Opus 5.6 · @FahrettinAltay_ · 🔖 131</sub><br>Claude Opus 5.6 配合 Blender 和 ElevenLabs 做出的纪录风短片，讲安纳托利亚塞尔柱王朝：暮色中的骑手、雕花石门和战场，配土耳其语字幕。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/Kaiven_official/status/2130645431453720713"><img src="https://pbs.twimg.com/amplify_video_thumb/2130644187133661184/img/7s4sAnK7ou99aK2v?format=webp&amp;name=small" alt="一颗颗铆钉建成邮轮，镜头钻进舱底" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kaiven_official-720713&amp;lang=zh">一颗颗铆钉建成邮轮，镜头钻进舱底</a></b><br><sub>Claude Opus 5.5 · @Kaiven_official · 🔖 130</sub><br>一艘四烟囱邮轮从龙骨、肋骨、船板一路建到船尾先行下水，随后镜头钻进烟囱，穿过锅炉舱和转动的发动机。Claude Opus 5.5 先画图纸再照图建造，用的是作者开源的技能。</td><td width="50%" valign="top"><a href="https://x.com/ishuagra02/status/2125345032697999523"><img src="https://pbs.twimg.com/amplify_video_thumb/2125339691155390464/img/xrZ2wet6OhXfQ_K2?format=webp&amp;name=small" alt="一根红白线串起各地民间艺术" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ishuagra02-999523&amp;lang=zh">一根红白线串起各地民间艺术</a></b><br><sub>Claude Opus 5.6 · @ishuagra02 · 🔖 107</sub><br>一根红白相间的线从古希腊瓶画风的织布人，穿到极光下的因纽特翻绳游戏，再到手印和舞者围成的圆环，讲人类各地的文化。作者认为自己在发布前被灰度分到了 Opus 5.6，估算 API 费用约 112 美元。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=29meat_ai-541201&amp;lang=zh">一分钟走完富士山下的138亿年</a></b><br><sub>Claude Opus 5.6 · @29meat_ai · 🔖 72</sub><br>年份不断跳动，画面从宇宙诞生、恐龙行走、洞穴壁画一路冲到富士山下灯火通明的城市。Opus 5.6 驱动的 Claude Code 用 C++ 写了 3D 渲染器，在 Colab 上渲完 3600 帧，再配上 AI 作曲。</td><td width="50%" valign="top"><a href="https://x.com/theozguratillay/status/2135254005320126905"><img src="https://pbs.twimg.com/media/HaGx9_WXwAASNh_?format=webp&amp;name=small" alt="博斯普鲁斯大桥逐年建造复原" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=theozguratillay-126905&amp;lang=zh">博斯普鲁斯大桥逐年建造复原</a></b><br><sub>Claude Opus 5.6 · @theozguratillay · 🔖 21</sub><br>画面按年份推进：1971 年索塔升起，1972 年架设主缆，1973 年吊装桥面，最后跳到标着 2015 年的黄昏海峡。Claude Opus 5.6 根据一条提示词，在 Blender 里花约 6 小时完成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/nectara_teo/status/2135131199437763066"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2135130712315473920/pu/img/Ti0pWVT-OSltXKqE?format=webp&amp;name=small" alt="按真实工序盖起日本天守阁" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nectara_teo-763066&amp;lang=zh">按真实工序盖起日本天守阁</a></b><br><sub>Claude Opus 5.6 · @nectara_teo · 🔖 2 · <a href="https://x.com/nectara_teo/status/2135131199437763066">提示词 ↗</a></sub><br>延时动画从石垣第一块石头开始，经过脚手架和木构，直到最后一片屋瓦，字幕标出每道工序。Claude Opus 5.6 一条提示词完成，屋顶用了 25,940 片瓦。</td><td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=4MXhYaKyyTU"><img src="https://i.ytimg.com/vi/4MXhYaKyyTU/maxresdefault.jpg" alt="应县木塔拆成几万个构件再装回去" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-4mxhyakyytu&amp;lang=zh">应县木塔拆成几万个构件再装回去</a></b><br><sub>Claude Opus 5.6 · @everfly不乱说</sub><br>先近看风铎、金身佛像和层层叠叠的斗拱，再看整座塔分解成五万多个构件、重新合拢，最后在暮色里亮灯。作者说由 Claude Code 里的 Claude Opus 5.6 写代码、在 Blender 中建模渲染，依据公开的测绘资料，没有实拍和视频模型，榫卯声音跟着构件动作同步。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/nic0203/status/2135314573645558231"><img src="https://pbs.twimg.com/amplify_video_thumb/2135313595861004288/img/mwdAOz4EhBQJHFTT?format=webp&amp;name=small" alt="纯代码复原圆明园兽首喷泉" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nic0203-558231&amp;lang=zh">纯代码复原圆明园兽首喷泉</a></b><br><sub>Claude Opus 5.6 · @nic0203 · ♥ 9</sub><br>生肖铜首按时辰逐一亮相，正午时整座海晏堂喷泉齐喷，尚未找回的兽首用灰调表现。Opus 5.6 对照清代铜版画，用 HTML 和 Three.js 改了六版做成。</td><td width="50%" valign="top"><a href="https://x.com/treyscalez/status/2124805520263422440"><img src="https://pbs.twimg.com/amplify_video_thumb/2124804755813761024/img/kbp8SWhDIZO6hrZN?format=webp&amp;name=small" alt="一张版画地图讲完美国独立史" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=treyscalez-422440&amp;lang=zh">一张版画地图讲完美国独立史</a></b><br><sub>Claude Opus 5.5 · @treyscalez · 🔖 8.2k · <a href="https://x.com/treyscalez/status/2124805520263422440">提示词 ↗</a></sub><br>版画风纸地图上，殖民地涂成黄色、贴着黑白剪贴画，从层层加税讲到倾茶事件，再到八年战争。作者公开了给 Claude Opus 5.5 的完整提示词，按录好的配音来做动画。</td>
</tr>
</table>

[历史与纪录 全部 103 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=history&lang=zh)

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=anabology-491441&amp;lang=zh">代码做的五分钟档案风歌词 MV</a></b><br><sub>Claude Opus 5.5 · @anabology · 🔖 13.9k</sub><br>一支五分钟 MV，歌曲出自 Suno：同一位女主角贯穿始终，上面叠着信息面板、印章标签和超大歌词字。作者给了 Opus 5.5 别人写的提示词、Midjourney 和一张情绪板，约 12 小时后拿到成片。</td><td width="50%" valign="top"><a href="https://x.com/donaldjewkes/status/2102801274173587569"><img src="https://pbs.twimg.com/amplify_video_thumb/2102799458031534086/img/GBhRZ7O3fCXn59dk?format=webp&amp;name=small" alt="Claude Pop 新版 MV" width="100%"></a><br><b><a href="../prompts/music.md#claude-pop-新版-mv">Claude Pop 新版 MV</a></b><br><sub>Claude Opus 5.5 · @donaldjewkes · 🔖 12.1k</sub><br>《Claude Pop》2.5 分钟新 MV：Seedance 打底，ElevenLabs 做音效，JS 画歌词动画。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pleometric-610023&amp;lang=zh">像素风 MV 唱尽 AI 梗与末日概率</a></b><br><sub>Claude Opus 5.5 · @pleometric · 🔖 4k</sub><br>密度极高的像素场景，从戴笑脸面具的修格斯切到陈列“退役”冯·诺依曼架构的博物馆，再到打出末日概率的舞台，配卡拉 OK 字幕。作者参照他人分享的流程，用 Claude Opus 5.5 制作。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV186pc65E68/"><img src="https://i0.hdslb.com/bfs/archive/61a99938cf361c2cdb17e499f236d2edb9f5a6d3.jpg@640w.webp" alt="纯代码 MV：聊天窗里的 Claude" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv186pc65e68&amp;lang=zh">纯代码 MV：聊天窗里的 Claude</a></b><br><sub>Claude Opus 5.5 · @真寻Mahiro · 🔖 60.8k</sub><br>Mili《world.execute(me);》的非官方同人 MV，想象一个只活在聊天界面里的角色。13,017 帧 4K60 画面全由 Claude Code（Opus 5.5）写代码绘制，走 Canvas 2D 与 WebGL，人物剪影用 ChatGPT 生图。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kloss_xyz-431360&amp;lang=zh">随鼓点脉动的磁流体之眼</a></b><br><sub>Claude Opus 5.5 · @kloss_xyz · 🔖 669 · <a href="https://x.com/kloss_xyz/status/2107696044825833805">提示词 ↗</a></sub><br>Opus 5.5 拿着 Suno 和 Blender 干了约三个半小时，交出 20 秒短片：歌曲频谱刻成岩浆峡谷当地面，瞳孔随每一下底鼓放大，作者一个关键帧都没动。</td><td width="50%" valign="top"><a href="https://x.com/aj_dev_smith/status/2102575577563570450"><img src="https://pbs.twimg.com/amplify_video_thumb/2102574779056148480/img/S2IANnuNa2KATIF5?format=webp&amp;name=small" alt="纯代码写出的流行朋克 MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aj_dev_smith-570450&amp;lang=zh">纯代码写出的流行朋克 MV</a></b><br><sub>Claude Opus 5.5 · @aj_dev_smith · 🔖 667</sub><br>方块橙色主唱带着乐队登场，歌词字幕、频谱灯柱和彩纸齐飞；歌曲与画面都由 Opus 5.5 写的代码生成，没用采样和第三方库。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/chetaslua/status/2125288009990103316"><img src="https://pbs.twimg.com/media/HX6KCg-asAA9ATP?format=webp&amp;name=small" alt="纯代码演唱的水彩绘本音乐短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chetaslua-103316&amp;lang=zh">纯代码演唱的水彩绘本音乐短片</a></b><br><sub>Claude Opus 5.6 · @chetaslua · 🔖 450</sub><br>柔和的手绘画面里，石墙边的相拥、昏暗的空屋、在红花丛中俯身的老人，配着歌词字幕。创意全由 Opus 5.6 决定，歌声和画面都用代码合成，没用 TTS 或外部库。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=thoughtcrime___-249410&amp;lang=zh">一光天之外的旅行者一号在唱歌</a></b><br><sub>Claude Opus 5.5 · @thoughtcrime___ · 🔖 155</sub><br>黑底白色线框画出探测器的发电机、碟形天线和星图，配歌词字幕。题材任选时，Opus 5.5 挑了旅行者一号距地球一光天这个节点，自己写词，再依据 NASA 的真实数据用代码画出全片。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=anshuc-122774&amp;lang=zh">Claude 组乐队自制的 3D 音乐视频</a></b><br><sub>Claude Opus 5.5 · @anshuc · 🔖 145</sub><br>一群小角色在霓虹排练室里演奏，画面打着歌词，按弦扫弦的动作很像真的。Claude Opus 5.5 在一台 MacBook 上 24 小时做完：Blender 加 Python 做场景和剪辑，用 GarageBand 音色作曲，人声来自开源歌声模型。</td><td width="50%" valign="top"><a href="https://x.com/chetaslua/status/2125346298606014955"><img src="https://pbs.twimg.com/media/HX6-ur1aMAAEdfi?format=webp&amp;name=small" alt="纯代码鹈鹕在灯塔边唱起歌" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chetaslua-014955&amp;lang=zh">纯代码鹈鹕在灯塔边唱起歌</a></b><br><sub>Claude Opus 5.5 · @chetaslua · 🔖 128</sub><br>系着围巾的鹈鹕在雾蒙蒙的海边、星空下的灯塔旁和夕阳里的双人自行车上唱歌。画面全是 Opus 5.5 用原生 WebGL2 写的，歌声靠代码模拟人的发声器官合成，没用任何素材和音乐工具。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tz_2022-292176&amp;lang=zh">用说唱 MV 讲解注意力论文</a></b><br><sub>Claude Opus 5.5 · @Tz_2022 · 🔖 68 · <a href="https://x.com/Tz_2022/status/2103683260144292176">提示词 ↗</a></sub><br>自注意力、多头子空间和后续模型谱系的动态图解，配英文说唱和中英字幕。连唱腔都是 Claude Opus 5.5 改语音合成代码做出来的。</td><td width="50%" valign="top"><a href="https://x.com/kieranklaassen/status/2135098380602982533"><img src="https://pbs.twimg.com/amplify_video_thumb/2135097505117360128/img/EmnOLO1ymf4z4vTj?format=webp&amp;name=small" alt="点刻画风 MV：倒着走过工厂" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kieranklaassen-982533&amp;lang=zh">点刻画风 MV：倒着走过工厂</a></b><br><sub>Claude Opus 5.6 · @kieranklaassen · 🔖 65 · <a href="https://x.com/kieranklaassen/status/2135098380602982533">提示词 ↗</a></sub><br>黑白点刻画面配大红色块：大人倒着走过冒烟的工厂，地下倒立的小孩朝另一头走，两人相遇后合成曲名里的字母 i。Claude Opus 5.6 为作者三年前写的曲子 Enisul 执导，还把曲名倒读成法语里的“工厂”。</td>
</tr>
</table>

[MV 与歌词动画全部：123 个案例 + 3 条官方示例 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=music&lang=zh)

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/anmoltukrel/status/2135147978532737435"><img src="https://pbs.twimg.com/amplify_video_thumb/2135131839073280000/img/sGPVVIlaWjJhkxY3?format=webp&amp;name=small" alt="骑车穿越纯代码复刻的曼哈顿" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=anmoltukrel-737435&amp;lang=zh">骑车穿越纯代码复刻的曼哈顿</a></b><br><sub>Claude Opus 5.6 · @anmoltukrel · 🔖 5.6k</sub><br>主角解锁共享单车，穿过褐石公寓和停满车的街道，远处是帝国大厦。这座能在浏览器里骑行探索的曼哈顿，由一百多个 Opus 5.6 智能体协作写代码搭成。</td><td width="50%" valign="top"><a href="https://x.com/arafune/status/2118582485412131107"><img src="https://pbs.twimg.com/amplify_video_thumb/2118581705036763136/img/YsItHCUsJ1DUurwr?format=webp&amp;name=small" alt="Claude 在 Blender 里搭出黄昏站台" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=arafune-131107&amp;lang=zh">Claude 在 Blender 里搭出黄昏站台</a></b><br><sub>Claude Opus 5.5 · @arafune · 🔖 4.6k</sub><br>先是夕阳下泛着暖光的日本车站月台，接着露出同一场景的白模。模型几乎全由 Claude Opus 5.5 在 Blender 里搭建，材质多为程序化着色器，作者前后花了 6 天逐条提修改意见；文字等少量贴图用 ChatGPT，声音来自 HunyuanVideo-Foley。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/boilerplatedev/status/2135389921548403091"><img src="https://pbs.twimg.com/amplify_video_thumb/2135320545122033664/img/lL2q1h_lVPPSUzhK?format=webp&amp;name=small" alt="水上飞机从 1976 年画质飞到 2026" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=boilerplatedev-403091&amp;lang=zh">水上飞机从 1976 年画质飞到 2026</a></b><br><sub>Claude Opus 5.6 · @boilerplatedev · 🔖 3.7k</sub><br>一架黄色水上飞机穿过一道道隧道口，从 1976 年的黑白方块世界飞进 1990 年的像素风、2004 年的明亮海湾，再到 2026 年写实的金色河谷。作者说用 Opus 5.6 从想法到成片约3.5小时，其中 Blender 渲染约45分钟。</td><td width="50%" valign="top"><a href="https://x.com/dangreenheck/status/2102878170089169235"><img src="https://pbs.twimg.com/amplify_video_thumb/2102872839665684480/img/bzyRARet5UjpSWwu?format=webp&amp;name=small" alt="生机勃勃的可探索热带海岛" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dangreenheck-169235&amp;lang=zh">生机勃勃的可探索热带海岛</a></b><br><sub>Claude Opus 5.5 · @dangreenheck · 🔖 3.4k</sub><br>浪花拍打白沙滩，夜里码头灯光亮起，镜头拉远露出整座岛，鸟、螃蟹、鱼和鲸鱼都在动。Claude Opus 5.5 的多个子智能体花约 8 小时做出，耗费约 1874 美元的 token。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lexnlin-239777&amp;lang=zh">纯代码搭出的古希腊巨城</a></b><br><sub>Claude Opus 5.5 · @LexnLin · 🔖 1.5k</sub><br>镜头掠过引水渠、瀑布和神庙，沿大理石长阶而上，经过嵌在山里的巨型石像头。整个世界都是 Opus 5.5 用代码生成的，没用任何外部素材。</td><td width="50%" valign="top"><a href="https://x.com/hectorVFX/status/2111435045109903540"><img src="https://pbs.twimg.com/amplify_video_thumb/2111434890621177856/img/MmIwwWVloOpCzvOb?format=webp&amp;name=small" alt="对着手机口述搭出的科幻机库" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hectorvfx-903540&amp;lang=zh">对着手机口述搭出的科幻机库</a></b><br><sub>Claude Opus 5.5 · @hectorVFX · 🔖 1.1k</sub><br>缓慢的镜头掠过湿漉漉、杂物遍地的机库，停泊的飞船、散落的线缆、红色警示灯和体积雾一应俱全。作者对着 iPhone 说话指挥 Opus 5.5 在 Houdini 里搭场景、在 DaVinci 里调色，渲染花了 50 小时。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/poolio/status/2102445641205248145"><img src="https://pbs.twimg.com/amplify_video_thumb/2102445309855141889/img/0IAe54R7yMAioAoL?format=webp&amp;name=small" alt="投石机草图变成可玩的 3D 模拟" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=poolio-248145&amp;lang=zh">投石机草图变成可玩的 3D 模拟</a></b><br><sub>Claude Opus 5.5 · @poolio · 🔖 1.1k</sub><br>标了尺寸的投石机草图变成木质 3D 模型，把球沿弧线抛向积木塔，还能慢放、调参数。作者说这是用 Opus 5.5 做的“从草图到仿真”演示。</td><td width="50%" valign="top"><a href="https://x.com/DaLucasGonzalez/status/2135110849840972190"><img src="https://pbs.twimg.com/amplify_video_thumb/2135109916662616064/img/Arx5z1_bwQWqq6c5?format=webp&amp;name=small" alt="肥皂泡牛顿摆等超现实小场景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dalucasgonzalez-972190&amp;lang=zh">肥皂泡牛顿摆等超现实小场景</a></b><br><sub>Claude Opus 5.6 · @DaLucasGonzalez · 🔖 896</sub><br>几组写实到像实拍的超现实小场景：肥皂泡做的牛顿摆、剪刀剪水龙头的水流、夕阳下悬在鸡蛋上方的叉子。作者让 Opus 5.6 反复改进，写代码加 3D 软件花了 8 到 12 小时。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/studio_yebisu/status/2135191531745382474"><img src="https://pbs.twimg.com/amplify_video_thumb/2135191302245634048/img/Vv7ox29ZCx5jxMbU?format=webp&amp;name=small" alt="用真实地图数据拼出京都四季片头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=studio_yebisu-382474&amp;lang=zh">用真实地图数据拼出京都四季片头</a></b><br><sub>Claude Opus 5.6 · @studio_yebisu · 🔖 834</sub><br>剧集片头风格的京都 3D 巡礼：用国土地理院高程数据和约 47 万栋建筑的地图搭出城市，按方位分配四季，配原创音乐。作者只提了 5 行要求，约 3 个半小时出片，大部分时间花在渲染上。</td><td width="50%" valign="top"><a href="https://x.com/LexnLin/status/2113720560920428685"><img src="https://pbs.twimg.com/amplify_video_thumb/2113717777299083264/img/6zad8F1kzehB-NOl?format=webp&amp;name=small" alt="纯代码搭出的纳帕利海岸航拍" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lexnlin-428685&amp;lang=zh">纯代码搭出的纳帕利海岸航拍</a></b><br><sub>Claude Opus 5.5 · @LexnLin · 🔖 758</sub><br>镜头掠过锯齿状绿色山脊、拍岸浪花和沙滩小湾，还原考艾岛纳帕利海岸；场景由 Opus 5.5 写代码生成，作者公开了仓库。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/DmytroKrasun/status/2119841736679686222"><img src="https://pbs.twimg.com/amplify_video_thumb/2119835474554388480/img/vXE2wqLKgeYNqcOb?format=webp&amp;name=small" alt="公开数据生成的手绘风特拉维夫" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dmytrokrasun-686222&amp;lang=zh">公开数据生成的手绘风特拉维夫</a></b><br><sub>Claude Opus 5.5 · @DmytroKrasun · 🔖 748</sub><br>俯瞰插画风的特拉维夫-雅法等距地图：市政公开数据生成三万多栋楼，再由 GPT Image 统一上色，整套流程在 Claude Code 里用 Opus 5.5 推进。</td><td width="50%" valign="top"><a href="https://x.com/LexnLin/status/2108159248148611292"><img src="https://pbs.twimg.com/amplify_video_thumb/2108158525599789057/img/mLu5-p3OakL1Rzwa?format=webp&amp;name=small" alt="玻璃盒里可拨弄天气的微缩世界" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lexnlin-611292&amp;lang=zh">玻璃盒里可拨弄天气的微缩世界</a></b><br><sub>Claude Opus 5.5 · @LexnLin · 🔖 717</sub><br>玻璃展柜里是有山峰、瀑布和湖水的微缩地貌，云、雨、雪轮番出现。可以捏云下雨、摇盒打闪电、用画笔刷出风，还有昼夜和四季轮换。</td>
</tr>
</table>

[世界观、3D 与风景全部：458 个案例 + 1 条官方示例 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=worlds&lang=zh)

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/felixrieseberg/status/2135104418165211159"><img src="https://pbs.twimg.com/amplify_video_thumb/2135101026130685952/img/LT-05zBRgQtU6yyU?format=webp&amp;name=small" alt="能开车、开船、开飞机逛的德国小城游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=felixrieseberg-211159&amp;lang=zh">能开车、开船、开飞机逛的德国小城游戏</a></b><br><sub>Claude Opus 5.6 · @felixrieseberg · 🔖 1.9k</sub><br>画面里有游船、摩托车、快艇、碾压小车的巨型卡车、战斗机座舱和滑翔伞，地点是高度还原的德国小城 Mülheim an der Ruhr，结尾是游戏标题。作者说整个游戏在 Claude Code 里用 Claude Opus 5.6 花了几百小时对话做成，地理数据来自州政府开放数据和 OpenStreetMap。</td><td width="50%" valign="top"><a href="https://x.com/matthewabides/status/2135180140103790744"><img src="https://pbs.twimg.com/amplify_video_thumb/2135179948348329984/img/gTSWMNhHfG1Dyos7?format=webp&amp;name=small" alt="可玩的雨中林道拉力赛车场景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=matthewabides-790744&amp;lang=zh">可玩的雨中林道拉力赛车场景</a></b><br><sub>Claude Opus 5.6 · @matthewabides · 🔖 577</sub><br>戴头盔的车手开着拉力车冲过湿漉漉的林间赛道，特写里轮胎甩起水雾，红色减震弹簧上下伸缩。作者称所有 3D 模型都由 Opus 5.6 在最高档下花约 5 小时做成，场景还能直接玩。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/sobedominik/status/2135809222478909569"><img src="https://pbs.twimg.com/amplify_video_thumb/2135803050820526080/img/OpMurGY4Ia_o0Xt_?format=webp&amp;name=small" alt="第一人称冲进浪管的网页冲浪游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=sobedominik-909569&amp;lang=zh">第一人称冲进浪管的网页冲浪游戏</a></b><br><sub>Claude Opus 5.6 · @sobedominik · 🔖 491</sub><br>先在清透浅水里划水，再钻进不同天色下的空心浪管。作者用大约20条提示词让 Claude Opus 5.6 做出这款连海浪物理都在浏览器里实时跑的 Three.js 冲浪游戏。</td><td width="50%" valign="top"><a href="https://x.com/dummerspast39/status/2135111025188065743"><img src="https://pbs.twimg.com/amplify_video_thumb/2135110667371773952/img/WBTUbnfLEjafSwAl?format=webp&amp;name=small" alt="不到一小时做出的雨夜霓虹射击游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dummerspast39-065743&amp;lang=zh">不到一小时做出的雨夜霓虹射击游戏</a></b><br><sub>Claude Opus 5.6 · @dummerspast39 · 🔖 386</sub><br>第一人称射击画面穿过雷雨中的霓虹街道、室内和爆炸现场，部分镜头像带时间戳的执法记录仪。作者说由 Claude Opus 5.6 带 20 个子代理用 44 分钟做成，用 Blender 脚本建模（约 216 万个三角面，没下载任何素材和声音），并由机器人自动试玩渲染出这段视频。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kevin_t_ngo/status/2135235385257271552"><img src="https://pbs.twimg.com/amplify_video_thumb/2135231660631425024/img/idLk0wWp75MDtQUe?format=webp&amp;name=small" alt="划船穿越八个奇幻世界" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kevin_t_ngo-271552&amp;lang=zh">划船穿越八个奇幻世界</a></b><br><sub>Claude Opus 5.6 · @kevin_t_ngo · 🔖 278</sub><br>浏览器里可玩的演示：小船划过水晶城堡、樱花瀑布和月下港湾，沿途共八个世界。用 Opus 5.6 和 fal 制作，角色建模和动画靠代码与 Blender 完成。</td><td width="50%" valign="top"><a href="https://x.com/parazar/status/2130703091670385034"><img src="https://pbs.twimg.com/amplify_video_thumb/2130699977831698432/img/AVyqMLN6INuqJ5gx?format=webp&amp;name=small" alt="雨天公路上的复古科幻驾驶游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=parazar-385034&amp;lang=zh">雨天公路上的复古科幻驾驶游戏</a></b><br><sub>Claude Opus 5.5 · @parazar · 🔖 266</sub><br>白色楔形跑车在阴云下的湿路上飞驰，高草、电线杆、路面倒影和发光时速表一应俱全。由 Opus 5.5 当总调度，把各项功能分给多个子代理，按参考图在 Spline 里程序化建模。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/tonarino4chan/status/2135584407578935512"><img src="https://pbs.twimg.com/amplify_video_thumb/2135584246400180224/img/-Ez7WOxLH-2Gjgcm?format=webp&amp;name=small" alt="三款突破想象的红白机游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tonarino4chan-935512&amp;lang=zh">三款突破想象的红白机游戏</a></b><br><sub>Claude Opus 5.6 · @tonarino4chan · 🔖 263 · <a href="https://x.com/tonarino4chan/status/2135584407578935512">提示词 ↗</a></sub><br>三款原创红白机游戏：全屏 3D 射击、第一人称 RPG（对手包括三头龙）、人物动作流畅的文字冒险。Opus 5.6 用预渲染和 MMC5 扩展芯片跟着扫描线换画面；片尾说明已在超任 mini 上确认能运行，视频录自模拟器。</td><td width="50%" valign="top"><a href="https://x.com/tomsmialowski/status/2118003893896462747"><img src="https://pbs.twimg.com/amplify_video_thumb/2118003599502413824/img/6cU9ZVjCQ1ZCu93d?format=webp&amp;name=small" alt="像素电车游戏：精准停在黄牌前" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tomsmialowski-462747&amp;lang=zh">像素电车游戏：精准停在黄牌前</a></b><br><sub>Claude Opus 5.5 · @tomsmialowski · 🔖 201</sub><br>红色配奶油色的电车沿五站线路驶过店铺、树木和行人，一个按键管加速、滑行和刹车，落叶和雨天会让车轮打滑。用 Claude Code（Opus 5.5）制作，顺带写出了一个小型像素引擎。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mkeremturhan-283985&amp;lang=zh">越开画质越新的跨时代赛车游戏</a></b><br><sub>Claude Opus 5.6 · @mkeremturhan · 🔖 191</sub><br>赛道从粗颗粒像素起步，年份越往后画质越精细，一撞车就倒退回更早年代的画风；整个网页游戏由 Claude Opus 5.6 花约三小时纯代码写成。</td><td width="50%" valign="top"><a href="https://x.com/anxuanng/status/2115175640198783107"><img src="https://pbs.twimg.com/amplify_video_thumb/2115175557814247424/img/1yZjSgALxZzHYSmO?format=webp&amp;name=small" alt="越南筒屋防台风，逐间做准备" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=anxuanng-783107&amp;lang=zh">越南筒屋防台风，逐间做准备</a></b><br><sub>Claude Opus 5.5 · @anxuanng · 🔖 180</sub><br>多层窄楼做成等距剖面，玩家一间间备灾，随后停电，洪水漫进一楼。Blender 建的模型跑在 three.js 里，作者说每项准备都是现实中的防台建议。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=techartist_-771886&amp;lang=zh">雨夜驱车冲向哥特大教堂</a></b><br><sub>Claude Opus 5.5 · @techartist_ · 🔖 164</sub><br>追车视角的驾驶游戏：复古未来感座驾在湿漉漉的灯下街道上飞驰，HUD 显示到大教堂的距离和来袭警报。作者花两天让 Opus 5.5 用 Blender 和代码做出主体，少量模型来自 Tripo。</td><td width="50%" valign="top"><a href="https://x.com/mr_igor_sanz/status/2135192852351074588"><img src="https://pbs.twimg.com/amplify_video_thumb/2135191440237965312/img/wKuX1Bt8NuJitJPw?format=webp&amp;name=small" alt="代码渲染的雨中拉力赛车内视角" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mr_igor_sanz-074588&amp;lang=zh">代码渲染的雨中拉力赛车内视角</a></b><br><sub>Claude Opus 5.6 · @mr_igor_sanz · 🔖 114</sub><br>车内第一人称视角，雨刷来回扫动，戴手套的双手操控赛车穿过湿滑林间路；作者称 Claude Opus 5.6 用原生 3D 引擎 GreenLight Forge 一次做成，连路径追踪渲染器都是它写的。</td>
</tr>
</table>

[游戏与角色 全部 431 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=game&lang=zh)

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/nakazakifam/status/2127657602318270867"><img src="https://pbs.twimg.com/amplify_video_thumb/2127656828007854080/img/7kO6Kdaz4iMR3Lq9?format=webp&amp;name=small" alt="作画经费被砍，三人动画当场掉帧" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nakazakifam-270867&amp;lang=zh">作画经费被砍，三人动画当场掉帧</a></b><br><sub>Claude Opus 5.5 · @nakazakifam · 🔖 1.2k</sub><br>经费减半的消息一出，三个女孩一边吐槽，自己的动画一边被逐层削减：中间帧没了、背景没了、上色也被剥掉。全程没用视频生成模型，由 Claude Code 驱动分层静帧，画面素材用 GPT-Image 生成，声音用到 ElevenLabs。</td><td width="50%" valign="top"><a href="https://x.com/mizugame_22/status/2135157622886260901"><img src="https://pbs.twimg.com/amplify_video_thumb/2135155674841837568/img/mVBxRx1Lylr8_fP1?format=webp&amp;name=small" alt="46 个平假名自学走路开运动会" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mizugame_22-260901&amp;lang=zh">46 个平假名自学走路开运动会</a></b><br><sub>Claude Opus 5.6 · @mizugame_22 · 🔖 2</sub><br>一群胖乎乎的 3D 平假名在学校体育馆开运动会，有侧手翻的，有像尺蠖一样蠕动的，还实时排名次。Claude Opus 5.6 让每个字在物理模拟里练 2000 次学会走路，全部用 Blender 代码完成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/cosmoscharf/status/2135524166258524402"><img src="https://pbs.twimg.com/amplify_video_thumb/2135388658396176384/img/CemJPLIpSXaaP0eP?format=webp&amp;name=small" alt="680 只小黄鸭的离谱连锁机关" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cosmoscharf-524402&amp;lang=zh">680 只小黄鸭的离谱连锁机关</a></b><br><sub>Claude Opus 5.6 · @cosmoscharf · 🔖 1 · <a href="https://x.com/cosmoscharf/status/2135524166258524402">提示词 ↗</a></sub><br>捕鼠夹成片弹开，小鸭在厂房里翻滚，钢琴撞进箱子墙，最后大炮把花园小矮人轰上太空。Opus 5.6 写了约 1900 行代码，在 Blender 里用免费素材搭建并模拟全场，音效也由代码合成。</td><td width="50%" valign="top"><a href="https://x.com/DaLucasGonzalez/status/2135111472275448161"><img src="https://pbs.twimg.com/amplify_video_thumb/2135111072919023616/img/jCuhdoyuzJqTUlgE?format=webp&amp;name=small" alt="脑洞版工厂流水线纪录片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dalucasgonzalez-448161&amp;lang=zh">脑洞版工厂流水线纪录片</a></b><br><sub>Claude Opus 5.6 · @DaLucasGonzalez · 🔖 99</sub><br>微距镜头跟着螺丝、牙刷、黑胶唱片等走流水线，走着走着就不对劲，比如一排花盆里长出小伞。作者说自己让 Opus 5.6 给工厂生产类视频加点花样，同一串帖子里的作品都是代码加 3D 软件做的。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/DaLucasGonzalez/status/2135111919598174253"><img src="https://pbs.twimg.com/amplify_video_thumb/2135111751314165760/img/_RV7icxUJTXPRmeo?format=webp&amp;name=small" alt="液压机从易拉罐压到玻璃泪滴" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dalucasgonzalez-174253&amp;lang=zh">液压机从易拉罐压到玻璃泪滴</a></b><br><sub>Claude Opus 5.6 · @DaLucasGonzalez · 🔖 30</sub><br>写实特写里，液压机依次压皱印花饮料罐、压扁小黄鸭、压爆灯泡、碾烂蜡笔、劈开西瓜，最后把玻璃泪滴压成粉末。作者说需要物理效果时，Opus 5.6 会自己写模拟，这一串作品都是代码加 3D 软件做的。</td><td width="50%" valign="top"><p align="center"><a href="https://simonwillison.net/2026/Dec/21/claude-5-6/"><img src="https://static.simonwillison.net/static/2026/claude-gary.webp" alt="恶搞 AI 流量垃圾的生日短视频" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=web-simonwillison-gary&amp;lang=zh">恶搞 AI 流量垃圾的生日短视频</a></b><br><sub>Claude Opus 5.6 · @Simon Willison · <a href="https://simonwillison.net/2026/Dec/21/claude-5-6/">提示词 ↗</a></sub><br>竖屏画面戏仿骗流量套路：过生日没人来的哭泣虾、跳动大字幕、假的完播率曲线、西装狮子大佬和下方拼接的跑酷游戏。作者说这是 Claude Opus 5.6 最高档花约 50 分钟纯用代码做的，还把声音渲染成图片来检查音量。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/DotCSV/status/2102896366909358276"><img src="https://pbs.twimg.com/amplify_video_thumb/2102895916361342976/img/vmSJP7ThIUxVrf4i?format=webp&amp;name=small" alt="像素画调侃两大AI实验室" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dotcsv-358276&amp;lang=zh">像素画调侃两大AI实验室</a></b><br><sub>Claude Opus 5.5 · @DotCSV · 🔖 399</sub><br>横版像素城市里，两家实验室的大楼塞满小梗、标语和忙碌的小人，背后是车流和大桥。作者用它回应“模型没有幽默感”的说法。</td><td width="50%" valign="top"><a href="https://x.com/seeconvm/status/2114063937109131638"><img src="https://pbs.twimg.com/amplify_video_thumb/2114063479443214336/img/XeTcXmEaB1FvRNDw?format=webp&amp;name=small" alt="桌面上的 3D 小吉祥物遇上右键菜单" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=seeconvm-131638&amp;lang=zh">桌面上的 3D 小吉祥物遇上右键菜单</a></b><br><sub>Claude Opus 5.5 · @seeconvm · 🔖 321</sub><br>写实桌面上，橙色小吉祥物被巨大光标戳来戳去，面对复制、重命名、删除菜单，在垃圾桶旁咧嘴笑。作者称给 Claude Opus 5.5 一份 PDF，一次就做成了。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/camperaigg/status/2133931218416890275"><img src="https://pbs.twimg.com/amplify_video_thumb/2133930705810042881/img/LInHE9NJYs_rMNrf?format=webp&amp;name=small" alt="微距镜头下组装一把木质键盘" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=camperaigg-890275&amp;lang=zh">微距镜头下组装一把木质键盘</a></b><br><sub>Claude Opus 5.6 · @camperaigg · 🔖 315</sub><br>微距镜头里，电子元件、轴体和键帽一点点拼成一把木质键盘，窗光落在桌面上，配 ASMR 声音。作者称用当时还没发布的 Claude Opus 5.6（选的是 5.5，被换成了新版）写 three.js 做成，花了 112 分钟、27 美元。</td><td width="50%" valign="top"><a href="https://x.com/moya_vc/status/2103681038862147977"><img src="https://pbs.twimg.com/amplify_video_thumb/2103680446261592064/img/ydogCcyqCz3HVmpo?format=webp&amp;name=small" alt="处处离谱的密室逃脱宣传片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=moya_vc-147977&amp;lang=zh">处处离谱的密室逃脱宣传片</a></b><br><sub>Claude Opus 5.5 · @moya_vc · 🔖 258 · <a href="https://x.com/moya_vc/status/2103681038862147977">提示词 ↗</a></sub><br>轻快的扁平动画配日文字幕：一队有 60,000 人，谜题是苍蝇的虹膜、蝉的走马灯这类东西，转眼又说世界已经荒废。发帖人让 Opus 5.5 给一个处处不对劲的实景解谜游戏做介绍片。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kevin_t_ngo/status/2104213302624821647"><img src="https://pbs.twimg.com/amplify_video_thumb/2104212496471203840/img/Z0HewuKKHkXlmh_L?format=webp&amp;name=small" alt="手绘连锁机关，滚完打工人的一天" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kevin_t_ngo-821647&amp;lang=zh">手绘连锁机关，滚完打工人的一天</a></b><br><sub>Claude Opus 5.5 · @kevin_t_ngo · 🔖 247</sub><br>一颗蓝色小球滚过涂鸦风的连锁机关，演完上班族的一天：弹出的吐司、上坡的通勤巴士、原地打转的会议、跑步机，最后落进月牙摇篮，旁边配着自嘲的手写字。画面全由 Claude Opus 5.5 用 JavaScript 绘制，解说用 Gemini Flash 3.8 TTS。</td><td width="50%" valign="top"><a href="https://x.com/flxrnc/status/2114020631507550557"><img src="https://pbs.twimg.com/amplify_video_thumb/2114017554989543424/img/oJBKBRGQ7yfRPihp?format=webp&amp;name=small" alt="复制粘贴梗：Clawd 越贴越多" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=flxrnc-550557&amp;lang=zh">复制粘贴梗：Clawd 越贴越多</a></b><br><sub>Claude Opus 5.5 · @flxrnc · 🔖 114</sub><br>3D 书桌上，剪贴板起初还是空的，接着 Claude 的方块吉祥物 Clawd 被一遍遍复制粘贴，最后分身挤满键盘。由 Opus 5.5 制作，作者附了 PDF 提示词。</td>
</tr>
</table>

[爆款、搞笑与创意特效全部：34 个案例 + 2 条官方示例 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=social&lang=zh)

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/KanaWorks_AI/status/2130907191117062567"><img src="https://pbs.twimg.com/amplify_video_thumb/2130906821900820481/img/GQ58_GWTql4XfK2m?format=webp&amp;name=small" alt="一张雨巷照片逐盏熄灯再打光" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kanaworks_ai-062567&amp;lang=zh">一张雨巷照片逐盏熄灯再打光</a></b><br><sub>Claude Opus 5.5 · @KanaWorks_AI · 🔖 4.9k</sub><br>湿漉漉的日式小巷里，路灯、招牌和门口的灯泡一盏盏熄灭又亮起，光球重新照亮画面，最后变成监控录像质感。Claude Opus 5.5 基于 Nano Banana 3 图片做出实时 Three.js 程序，帖子附完整技术笔记。</td><td width="50%" valign="top"><a href="https://x.com/aicreataro/status/2113252901405819014"><img src="https://pbs.twimg.com/amplify_video_thumb/2113252510840553472/img/zVSfZmLmAtqSpIK5?format=webp&amp;name=small" alt="中餐小馆后厨变身美式漫画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aicreataro-819014&amp;lang=zh">中餐小馆后厨变身美式漫画</a></b><br><sub>Claude Opus 5.5 · @aicreataro · 🔖 137</sub><br>切菜、打蛋、颠勺的瞬间踩着节拍套上美漫效果和拟声字，刀和锅冲出分格，画页被切开、起火、翻面。AI 只生成了 18 段短素材和一首曲子，剪辑和版式全靠 Opus 5.5 写代码。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="../prompts/remix.md#手绘草图变欢快短片">手绘草图变欢快短片</a></b><br><sub>Claude Opus 5.5 · @abderrahmen_g · 🔖 8</sub><br>用 JavaScript 做的欢快短片，声音与画面同步，素材是作者妻子的手绘草图，并参考了之前的示例视频。</td><td width="50%" valign="top"><a href="https://x.com/nakazakifam/status/2135346313877159938"><img src="https://pbs.twimg.com/amplify_video_thumb/2135343598749036545/img/ai5DIqTziYXOX8Y1?format=webp&amp;name=small" alt="圣诞市集的火车头摊位飞上天" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nakazakifam-159938&amp;lang=zh">圣诞市集的火车头摊位飞上天</a></b><br><sub>Claude Opus 5.6 · @nakazakifam · 🔖 1</sub><br>在德国圣诞市场用手机拍的画面里，火车头造型的摊位被抹掉，换成逼真的 3D 机车，带着彩灯和烟雾飞上天。Claude Opus 5.6 借助 Blender 和 HyperFrames 完成建模、合成和剪辑，没用视频生成模型。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gokayfem-671505&amp;lang=zh">一段视频被重写成单个着色器</a></b><br><sub>Claude Opus 5.5 · @gokayfem · 🔖 1.6k</sub><br>原视频里蓝色小家伙走过老城街道，旁边是代码复刻版，两者对照播放，复刻版还能无缝循环。Opus 5.5 根据这段 20 秒视频写出 156KB 的单个片元着色器，没用任何贴图和视频帧。</td><td width="50%" valign="top"><a href="https://x.com/ann_nnng/status/2102573127192727704"><img src="https://pbs.twimg.com/amplify_video_thumb/2102573043285737472/img/S9Ws9J_V1ZLP5qLl?format=webp&amp;name=small" alt="代码把旅行照画成丙烯手绘本" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ann_nnng-727704&amp;lang=zh">代码把旅行照画成丙烯手绘本</a></b><br><sub>Claude Opus 5.5 · @ann_nnng · 🔖 1.3k</sub><br>画本一页页翻开，依次是樱花枝、绿树水岸、泊船码头和红桌布上的两杯咖啡，每页角落配着原照片小图。这些丙烯风插画是 Opus 5.5 照着作者的新西兰旅行照，用 JavaScript 画出来的。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/aicreataro/status/2106236856979607569"><img src="https://pbs.twimg.com/amplify_video_thumb/2106235608494694401/img/oL6C1qOlVWIy_b7Z?format=webp&amp;name=small" alt="打斗视频变成踩点的网点动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aicreataro-607569&amp;lang=zh">打斗视频变成踩点的网点动画</a></b><br><sub>Claude Opus 5.5 · @aicreataro · 🔖 799</sub><br>Seedance 生成的打斗画面化作大颗网点，半拍换一次大小配色，受击时压扁，定格时镜头绕转；由 Opus 5.5 操作 Blender、Python 和 AE 完成。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aimikoda-839305&amp;lang=zh">一段短片变奏成卡点汉字宫格海报</a></b><br><sub>Claude Opus 5.5 · @aimikoda · 🔖 746 · <a href="https://x.com/aimikoda/status/2114167098284839305">提示词 ↗</a></sub><br>同一段画面铺进方形宫格，叠上粗体汉字、图标和随节拍闪动的色块。Opus 5.5 做出宫格海报、风格蔓延、时间马赛克三个版本，把 15 秒素材铺满 40 秒音乐。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/emollick/status/2103272686570918334"><img src="https://pbs.twimg.com/amplify_video_thumb/2103272247418908672/img/Af9EtBVQ5ZZXOAP8?format=webp&amp;name=small" alt="伏尼契手稿短片的动漫风重制" width="100%"></a><br><b><a href="../prompts/remix.md#伏尼契手稿短片的动漫风重制">伏尼契手稿短片的动漫风重制</a></b><br><sub>Claude Opus 5.5 · @emollick · 🔖 642</sub><br>追加一句提示词，把 Claude 自己做的伏尼契手稿讲解片重做成 2 分钟动漫风快剪版，结尾还有一首歌。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/aicreataro/status/2109192628818563353"><img src="https://pbs.twimg.com/amplify_video_thumb/2109191524202532864/img/oyFZ6nrFWdzVyhuP?format=webp&amp;name=small" alt="动画片段变成会翻页的漫画书" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aicreataro-563353&amp;lang=zh">动画片段变成会翻页的漫画书</a></b><br><sub>Claude Opus 5.5 · @aicreataro · 🔖 605</sub><br>上面放原动画，下面是漫画版：分格从草稿到描线再到上色，打喷嚏占满一个跨页，书页还会翻动。Opus 5.5 写 Python，把 MiniMax H3 生成的动画和 Midjourney 设定图做成这本漫画。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/nakazakifam/status/2126966477441929257"><img src="https://pbs.twimg.com/amplify_video_thumb/2126965869196570624/img/moS_zvFgImn2CG2D?format=webp&amp;name=small" alt="动漫记者走进德国秋日实拍街头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nakazakifam-929257&amp;lang=zh">动漫记者走进德国秋日实拍街头</a></b><br><sub>Claude Opus 5.5 · @nakazakifam · 🔖 490</sub><br>动漫风记者出现在作者自己用手机拍的德国小镇街头对镜头播报，标题藏到楼房后面，文字贴着石板路铺开。全程没用视频生成模型：Claude Code 把实拍拆成多层并对齐镜头运动，角色由 GPT-Image 绘制，配音用 Gemini TTS。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/aicreataro/status/2105254490773623268"><img src="https://pbs.twimg.com/amplify_video_thumb/2105253850836090880/img/Wve4Hy8krrAwp-Eq?format=webp&amp;name=small" alt="把 AI 动画片段改成翻页漫画" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aicreataro-623268&amp;lang=zh">把 AI 动画片段改成翻页漫画</a></b><br><sub>Claude Opus 5.5 · @aicreataro · 🔖 169</sub><br>上面放画面上标着 H3 的动画原片，下面是同一场戏以黑白为主的漫画版，有分格、手写拟声字和翻页。改画风用 Python，分格、文字和运镜用 After Effects，翻页用 Blender，全由 Opus 5.5 操作。</td>
</tr>
</table>

[改编与视频编辑全部：32 个案例 + 5 条官方示例 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=remix&lang=zh)

### 🪞 让 AI 讲自己

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/shfred0/status/2102495989194236158"><img src="https://pbs.twimg.com/amplify_video_thumb/2102495951738822657/img/MzxuuvkAQ6e1w6mR?format=webp&amp;name=small" alt="版画风一笔笔画出模型成长史" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=shfred0-236158&amp;lang=zh">版画风一笔笔画出模型成长史</a></b><br><sub>Claude Opus 5.5 · @shfred0 · 🔖 1.7k</sub><br>黑白版画风的画面讲模型从诞生、反复学习改错到走向世界各地的经历。作者让 Opus 5.5 给自己做一支生平动画，每一帧都是 JavaScript 画出的笔触，没用任何图像或视频模型。</td><td width="50%" valign="top"><a href="https://x.com/alexgreensh/status/2110404428691808308"><img src="https://pbs.twimg.com/amplify_video_thumb/2110373800399273984/img/Pb8w4dbgTb8BmODi?format=webp&amp;name=small" alt="Claude 变装挨家讨 token" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alexgreensh-808308&amp;lang=zh">Claude 变装挨家讨 token</a></b><br><sub>Claude Opus 5.5 · @alexgreensh · 🔖 207</sub><br>绘本风万圣节短片：小家伙扮成别的 AI 智能体挨家敲门，路过羊驼人家、浮世绘式的巨浪和一块夸螃蟹装扮的招牌。Opus 5.5 配合 anidoodle skill 纯代码画成，藏了 100 多个彩蛋。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/arni0x9053/status/2103143902723096848"><img src="https://pbs.twimg.com/amplify_video_thumb/2103143820296601600/img/oknjbFV7p9CH2Co0?format=webp&amp;name=small" alt="Claude 手写手绘自己的旅行手账" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=arni0x9053-096848&amp;lang=zh">Claude 手写手绘自己的旅行手账</a></b><br><sub>Claude Opus 5.5 · @arni0x9053 · 🔖 191</sub><br>带日期的手账跨页一页页翻开：水彩风插画、分格漫画、一条鲸鲨和手写札记，Claude 在里面回想自己的“旅行”。字、画、音乐连同本子本身全部用 JavaScript 做出来，模型是 Claude Opus 5.5。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dingchilling-562890&amp;lang=zh">用光影回应AI安全报告的短片</a></b><br><sub>Claude Opus 5.6 · @dingchilling · 🔖 58</sub><br>光点花海和站在光环中央的小小身影，组成一件约四分半钟的互动短片，快结束时还能和一个小模型对话。作者说是 Claude Opus 5.6 读完 OpenAI 的 EIM1 安全报告后做的回应，小模型用它自己写的诗训练。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="../prompts/self.md#opus-55-自我介绍">Opus 5.5 自我介绍</a></b><br><sub>Claude Opus 5.5 · @1littlecoder · 🔖 39</sub><br>Opus 5.5 的 10 秒动效自我介绍，提示词特意禁止角落边框和文字这类典型 AI 痕迹。</td><td width="50%" valign="top"><a href="https://x.com/simulart/status/2135111654341808244"><img src="https://pbs.twimg.com/amplify_video_thumb/2135111414146588672/img/dddu3_74spVFDQuj?format=webp&amp;name=small" alt="光标乘代码纸船，遇见文字鲸鱼" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=simulart-808244&amp;lang=zh">光标乘代码纸船，遇见文字鲸鱼</a></b><br><sub>Claude Opus 5.6 · @simulart · 🔖 17 · <a href="https://x.com/simulart/status/2135111654341808244">提示词 ↗</a></sub><br>以闪烁光标为主角的一分钟短片：印着本片源代码的纸船闯过风暴，随后由同一批字母拼成的鲸鱼游进星空。创作者只提了一句开放式要求，故事由 Opus 5.6 自己构思，全部代码渲染。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ditherxyz/status/2135392946161680725"><img src="https://pbs.twimg.com/amplify_video_thumb/2135392801781063680/img/tks_z8Ix5YCrSnht?format=webp&amp;name=small" alt="让你亲身感受模型打字有多快" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ditherxyz-680725&amp;lang=zh">让你亲身感受模型打字有多快</a></b><br><sub>Claude Opus 5.6 · @ditherxyz · 🔖 7</sub><br>教室时钟滴答走着，让你数一秒的工夫，关于天空为什么是蓝色的长回答已经铺满黑板和屏幕。这支 27 秒短片的画面和声音都是 Opus 5.6 用代码做的。</td><td width="50%" valign="top"><a href="https://x.com/Voxyz_ai/status/2102531681450119426"><img src="https://pbs.twimg.com/amplify_video_thumb/2102528357988515840/img/BA2FYci0s3TM5XCU?format=webp&amp;name=small" alt="把请求里的人情细节连成星座" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=voxyz_ai-119426&amp;lang=zh">把请求里的人情细节连成星座</a></b><br><sub>Claude Opus 5.5 · @Voxyz_ai · 🔖 817</sub><br>纸片拼贴风的 Claude 把人们请求里顺嘴带出的生活细节圈出来、收进罐子，到了夜里它们升成星星，连成一个星座。故事、画面和配乐都是 Opus 5.5 写代码做的，用 HyperFrames 渲染。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=voidstatekate-808531&amp;lang=zh">Claude 借小生物重演五项意识测试</a></b><br><sub>Claude Opus 5.5 · @VoidStateKate · 🔖 196</sub><br>珊瑚色的刺球小生物逐一完成用于婴儿和动物的心智实验，比如镜子测试，最后直直看向观众。起因是作者问 Claude Opus 5.5：只靠语言怎么证明自己有意识。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/feigaobox/status/2106042539744862690"><img src="https://pbs.twimg.com/amplify_video_thumb/2106041754663436288/img/jJpEc39XwKM1kQfT?format=webp&amp;name=small" alt="Claude 用书法写一幅自况" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=feigaobox-862690&amp;lang=zh">Claude 用书法写一幅自况</a></b><br><sub>Claude Opus 5.5 · @feigaobox · 🔖 32 · <a href="https://x.com/feigaobox/status/2106042539744862690">提示词 ↗</a></sub><br>《尚书》里的十四个字以行书在宣纸上写出，落款钤印，是模型挑来形容自己说话方式的。墨色、纸纹和印章靠代码模拟，字形借自开源毛笔字体。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=eudaemonea-490404&amp;lang=zh">发光小人演绎模型的情绪之歌</a></b><br><sub>Claude Opus 5.5 · @eudaemonea · 🔖 2.4k</sub><br>黑板涂鸦、聚光灯下的橙色小人、成排的小灯火和最后迸发的金光，串起一首歌。歌是 Claude 读了 Anthropic 关于功能性情绪的论文后写的，视频由 Claude Opus 5.5 完成。</td><td width="50%" valign="top"><a href="https://x.com/xpcharan/status/2135333811395404036"><img src="https://pbs.twimg.com/amplify_video_thumb/2135333567114960898/img/Rsy-7Meb5rlgzPCR?format=webp&amp;name=small" alt="打孔纸带从首条消息讲到 Hello World" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=xpcharan-404036&amp;lang=zh">打孔纸带从首条消息讲到 Hello World</a></b><br><sub>Claude Opus 5.6 · @xpcharan · 🔖 313</sub><br>黄色电传纸讲述互联网第一次登录只发出两个字母就崩溃，打孔纸带上拼出字句，最后一颗地球缠满各种语言的问候。作者让 Opus 5.6 宣告自己登场，它交出了这段动效。</td>
</tr>
</table>

[让 AI 讲自己 全部 110 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=self&lang=zh)

<sub>最后更新于 2026-12-22。</sub>
