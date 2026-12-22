# Claude Opus（Claude Opus）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/claude-opus.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&lang=zh)

> Anthropic 建议大多数任务都用它。它靠写代码做视频，不直接生成画面；官方称它做 3D、模拟和代码视频比 Opus 5.5 强很多。

| | |
|---|---|
| **最新版本** | 5.6 |
| **发布时间** | 2026-12-21 |
| **状态** | 可用 |
| **厂商** | Anthropic |
| **哪里能用** | claude.ai 付费套餐、Claude Code、API claude-opus-5-6、AWS、Google Cloud、Microsoft Foundry |
| **价格** | API 每百万 token：输入 $4，输出 $20 |

本列表中 2026 年 12 月 21 日之前的案例用的是 Opus 5.5。在欧盟和欧洲经济区，Claude Motion 导出的视频不带配音。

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

本列表按官方写法写的语法示例，效果因次而异。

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

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/recreating-references.mdx?plain=1#L51-L99) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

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

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/design-systems.mdx?plain=1#L405-L413) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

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

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/overview.mdx?plain=1#L86) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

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

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/color-grading.mdx?plain=1#L225) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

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

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/color-grading.mdx?plain=1#L176) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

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

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/color-grading.mdx?plain=1#L51) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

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

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/data-and-maps.mdx?plain=1#L22-L26) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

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

## 社区案例（399）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/twoclipping/status/2103835273813496100"><img src="https://pbs.twimg.com/amplify_video_thumb/2103830256347910144/img/YsUzKmE5XqGD9NZR.jpg" alt="苹果发布会风格的发布短片模板" width="100%"></a><br><b><a href="../prompts/launch.md#苹果发布会风格的发布短片模板">苹果发布会风格的发布短片模板</a></b><br><sub>Claude Opus 5.5 · @twoclipping · 🔖 3.8k</sub><br>29 秒一镜到底的发布短片，每个场景都从上一个变形而来：液态玻璃、光圈转场、实拍墙面，全卡 120 BPM。</td><td width="33%" valign="top"><a href="https://x.com/notdwd/status/2103995183255998633"><img src="https://pbs.twimg.com/amplify_video_thumb/2103993352626774016/img/D3j7CunT4umR54dy.jpg" alt="带档案影像的 55 秒品牌片模板" width="100%"></a><br><b><a href="../prompts/launch.md#带档案影像的-55-秒品牌片模板">带档案影像的 55 秒品牌片模板</a></b><br><sub>Claude Opus 5.5 · @notdwd · 🔖 48</sub><br>55 秒品牌片模板：CRT 档案影像、压印 logo 的 3D 按钮、ElevenLabs 旁白，逐帧渲染加胶片颗粒。</td><td width="33%" valign="top"><b><a href="../prompts/launch.md#仿1984的-opus-广告">仿《1984》的 Opus 广告</a></b><br><sub>Claude Opus 5.5 · @1littlecoder · 🔖 22</sub><br>用代码做的 30 秒 Opus 5.5 广告，致敬苹果《1984》；作者说它还自己检查了音量分贝。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/launch.md#独立游戏电影感预告片">独立游戏电影感预告片</a></b><br><sub>Claude Opus 5.5 · @design_oyaji · 🔖 2</sub><br>作者自制游戏的 30 秒电影感预告，Opus 调 Higgsfield MCP 和 JIZURA 完成。</td><td width="33%" valign="top"><b><a href="../prompts/launch.md#瑞克和莫蒂风的产品试播集">瑞克和莫蒂风的产品试播集</a></b><br><sub>Claude Opus 5.5 · @RohitTirunellai · 🔖 1</sub><br>瑞克和莫蒂画风的 30–60 秒产品宣传片：一集劫案或冒险试播，取材产品文档，TTS 配音，限花 37 美元。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/anas0ra/status/2103490331815952637"><img src="https://pbs.twimg.com/amplify_video_thumb/2103489980324589568/img/hiYHaMPjrUuuai01.jpg" alt="只给网址的网站宣传片" width="52%"></a></p><b><a href="../prompts/launch.md#只给网址的网站宣传片">只给网址的网站宣传片</a></b><br><sub>Claude Opus 5.5 · @anas0ra</sub><br>一句随口的法语指令，只给了网址，就做出 heeya.fr 的 15 秒宣传视频。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/launch.md#讲清-celld-价值的动画">讲清 celld 价值的动画</a></b><br><sub>Claude Opus 5.5 · @0xnfrith · 🔖 49</sub><br>53 秒动画，讲作者的产品 celld 为什么值得用；提示词只有一句，但项目里有更多上下文。</td><td width="33%" valign="top"><a href="https://x.com/0xRathi/status/2102986585004511319"><img src="https://pbs.twimg.com/amplify_video_thumb/2102986032291729408/img/D7p1sJ5gkBD803tp.jpg" alt="Tron 游戏自制预告片" width="100%"></a><br><b><a href="../prompts/launch.md#tron-游戏自制预告片">Tron 游戏自制预告片</a></b><br><sub>Claude Opus 5.5 · @0xRathi · 🔖 1</sub><br>只让它做个 Tron 游戏，它顺手出了 45 秒预告片，还带 3 个对手 AI 和原创配乐。</td><td width="33%" valign="top"><a href="https://x.com/twoclipping/status/2102554209166000267"><img src="https://pbs.twimg.com/amplify_video_thumb/2102553635750125568/img/FhzzVrDbiRbpVBMN.jpg" alt="极简风产品发布视频模板" width="100%"></a><br><b><a href="../prompts/launch.md#极简风产品发布视频模板">极简风产品发布视频模板</a></b><br><sub>Claude Opus 5.5 · @twoclipping · 🔖 1.4k</sub><br>20 秒产品发布视频模板，卡 120 BPM 节拍，用你自己的竖屏素材，配遮罩文字和 3D 视频轮播。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gauravsbuilding-711402&amp;lang=zh">屏幕长廊与赛道循环的发布动效片</a></b><br><sub>Claude Opus 5.5 · @gauravsbuilding · 🔖 1.2k</sub><br>15 秒发布片：镜头穿过屏幕长廊，冲进手机，再沿着标有内容步骤的赛道绕圈。作者让 Opus 5.5 开着 Ultracode 模式干了 12 小时才做出来。</td><td width="33%" valign="top"><a href="https://x.com/twoclipping/status/2104022075782332440"><img src="https://pbs.twimg.com/amplify_video_thumb/2104021819627864064/img/zycZnL-F14ILzXtl.jpg" alt="点餐应用一镜到底发布片" width="100%"></a><br><b><a href="../prompts/launch.md#点餐应用一镜到底发布片">点餐应用一镜到底发布片</a></b><br><sub>Claude Opus 5.5 · @twoclipping · 🔖 481</sub><br>15 秒一镜到底的发布片，每个场景由上一个变形而来，卡 130 BPM，Playwright 加 ffmpeg 出片。</td><td width="33%" valign="top"><b><a href="../prompts/launch.md#慢速揭示的-logo-动画">慢速揭示的 Logo 动画</a></b><br><sub>Claude Opus 5.5 · @tdinh_me · 🔖 418</sub><br>21 秒动效短片，画面一点点拼合，最后揭示 TypingMind 的 Logo；附上自家 Logo 即可复用。</td>
</tr>
</table>

[产品发布与广告 全部 137 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=launch&lang=zh)

### 🎬 叙事短片与电影感

<table>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/story.md#会飞起来的玻璃金箔马赛克">会飞起来的玻璃金箔马赛克</a></b><br><sub>Claude Opus 5.5 · @LCSlates · 🔖 858</sub><br>80 秒方形 WebGL2 短片：玻璃金箔马赛克的瓷片飞起，聚成鱼、仙鹤和星座，再咔嗒归位，声音在浏览器里合成。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=emollick-383837&amp;lang=zh">全代码生成的硬核科幻太空战</a></b><br><sub>Claude Opus 5.6 · @emollick · 🔖 133</sub><br>三支连看的全代码短片，由 Opus 5.6 在发帖人指导下完成：约 5 分钟讲究物理的土星太空战，约 2 分钟让片中角色回来讲制作过程的幕后片，还有约 5 分钟戏内视角的飞船建造纪录片。</td><td width="33%" valign="top"><b><a href="../prompts/story.md#雨站2d-动画分镜短片">《雨站》2D 动画分镜短片</a></b><br><sub>Claude Opus 5.5 · @zhu185178 · 🔖 131</sub><br>30 秒 4K 雨夜站台短片：GPT Image 画原画，超分加深度估计，自写 Python 2.5D 渲染器合成。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1SrSKzGEGw/"><img src="https://i1.hdslb.com/bfs/archive/a1bae6b0a6119c01f5917f50fa2e61834ba06255.jpg@640w.webp" alt="船夫从光标闪烁一路划进黑洞" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1srskzgegw&amp;lang=zh">船夫从光标闪烁一路划进黑洞</a></b><br><sub>Claude Opus 5.6 · @万仞堂 · 🔖 2</sub><br>主题、故事、片名一概不给，Opus 5.6 在 Claude Code 里花 45 分钟一次做完 3 分半短片：光标两闪之间，船夫追着一道光穿过云、草与深海，经刻字石殿和文字星河，最终没入黑洞。画面全靠代码计算，外来图片只有一张 NASA 星图，配乐也自己写。</td><td width="33%" valign="top"><a href="https://x.com/yumaeriel/status/2102930737955520903"><img src="https://pbs.twimg.com/amplify_video_thumb/2102929528351834112/img/oIqmLcssG03ek4Z_.jpg" alt="油画笔触短片：藏不住的情绪" width="100%"></a><br><b><a href="../prompts/story.md#油画笔触短片藏不住的情绪">油画笔触短片：藏不住的情绪</a></b><br><sub>Claude Opus 5.5 · @yumaeriel · 🔖 1</sub><br>30 秒 p5.js 短片，逐帧粗笔触油画质感，严格对齐附带的参考视频；深蓝人影体内的橙色情绪之光逐渐溢出。</td><td width="33%" valign="top"><b><a href="../prompts/story.md#有故事和对白的-2d-动画短片">有故事和对白的 2D 动画短片</a></b><br><sub>Claude Opus 5.5 · @ALSK_ai · 🔖 777</sub><br>60 秒 2D 动画短片，有故事和对白，配乐音效都用代码生成；作者把时长改成 1 分钟、agent 改成 10 个。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=theo-366451&amp;lang=zh">墨绿深水里游过一条透明发光鱼</a></b><br><sub>Claude Opus 5.6 · @theo · 🔖 612</sub><br>Opus 5.6 做的 84 秒氛围短片：暖光房间里的老收音机，墨绿深水中一扇孤零零的亮窗、一条通体透明的鱼，还有一栋灯火通明的楼。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/devteamdrew/status/2135099011409629323"><img src="https://pbs.twimg.com/media/HaFlWEcWcAAmqZn.jpg" alt="复古科幻海报风的无声星球短片" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=devteamdrew-629323&amp;lang=zh">复古科幻海报风的无声星球短片</a></b><br><sub>Claude Opus 5.6 · @devteamdrew · 🔖 243</sub><br>约两分钟的无声科幻短片：宇航员穿越外星荒原，掠过带环行星、巨型遗骸和黑色巨碑，画面带着老印刷品的颗粒感。作者称每一帧都是 Opus 5.6 写代码生成的。</td><td width="33%" valign="top"><b><a href="../prompts/story.md#bbc-腔的硅基自然动画">BBC 腔的“硅基自然”动画</a></b><br><sub>Claude Opus 5.5 · @Tz_2022 · 🔖 226</sub><br>近 8 分钟的 2D 仿自然纪录片动画，BBC 腔英文旁白、中英双语字幕，素材是作者写的开发者“迁徙”讽刺文。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/itsolelehmann/status/2103124033365762215"><img src="https://pbs.twimg.com/amplify_video_thumb/2103123980039458816/img/DDPjksrlzGkxSB1K.jpg" alt="火车窗外的四季" width="100%"></a><br><b><a href="../prompts/story.md#火车窗外的四季">火车窗外的四季</a></b><br><sub>Claude Opus 5.5 · @itsolelehmann · 🔖 199</sub><br>30 秒动画短片：温馨车厢窗外四季流转，布达佩斯大饭店式画风，画面和配乐全靠约 2800 行代码。</td><td width="33%" valign="top"><a href="https://x.com/ishuagra02/status/2103247844542922825"><img src="https://pbs.twimg.com/amplify_video_thumb/2103245897890967552/img/A-xuBLRBGH45yevL.jpg" alt="Claude 大战 ChatGPT" width="100%"></a><br><b><a href="../prompts/story.md#claude-大战-chatgpt">Claude 大战 ChatGPT</a></b><br><sub>Claude Opus 5.5 · @ishuagra02 · 🔖 42</sub><br>100 秒动漫风预告片，Claude 对决 ChatGPT，每一帧都由 Opus 用 JavaScript 画出。</td><td width="33%" valign="top"><a href="https://x.com/lemomo_ai/status/2135172418666967117"><img src="https://pbs.twimg.com/amplify_video_thumb/2135170976795242496/img/GZukhs-jJdYExpgr.jpg" alt="黑白手绘风的警局悬疑短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=lemomo_ai-967117&amp;lang=zh">黑白手绘风的警局悬疑短片</a></b><br><sub>Claude Opus 5.6 · @lemomo_ai · 🔖 26</sub><br>快节奏黑白手绘悬疑片，红色只点在关键处：扭曲的街道、粉笔画的小狗、被圈出的线索接连切换。用 Claude Opus 5.6 配合 Python 纯代码渲染，提示词就在帖子里。</td>
</tr>
</table>

[叙事短片与电影感 全部 46 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=story&lang=zh)

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/camperaigg/status/2135112396972949754"><img src="https://pbs.twimg.com/amplify_video_thumb/2135111868490641408/img/8Dye_6ykBIGxuI7-.jpg" alt="猎隼第一视角俯冲扑兔" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=camperaigg-949754&amp;lang=zh">猎隼第一视角俯冲扑兔</a></b><br><sub>Claude Opus 5.6 · @camperaigg · 🔖 255</sub><br>第一视角掠过秋天的山丘和树林，俯冲而下，利爪扑向金色草地里的野兔。由 Claude Opus 5.6 用纯 Three.js 写成，作者称花了 44 分钟、13 美元，一次成功。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/twoclipping/status/2103273003555402193"><img src="https://pbs.twimg.com/amplify_video_thumb/2103272964967804928/img/DTuQzS4NOGKMbTDA.jpg" alt="单个形状变形的 UI 动效循环" width="100%"></a><br><b><a href="../prompts/showreel.md#单个形状变形的-ui-动效循环">单个形状变形的 UI 动效循环</a></b><br><sub>Claude Opus 5.5 · @twoclipping · 🔖 21.3k</sub><br>同一个形状踩着 120 BPM 变成按钮、播放器、滑块、图表等，首尾无缝循环的方形 UI 动效。</td><td width="33%" valign="top"><a href="https://x.com/AmirMushich/status/2135153900714160129"><img src="https://pbs.twimg.com/amplify_video_thumb/2135151665858723840/img/Zmrk8x1FKrvx4aX6.jpg" alt="捏海绵弹小球，带动文字变形" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=amirmushich-160129&amp;lang=zh">捏海绵弹小球，带动文字变形</a></b><br><sub>Claude Opus 5.6 · @AmirMushich · 🔖 1.8k</sub><br>画面一边是捏海绵、弹小球的实拍，另一边是跟着同步变形的大字，还能在自制面板里调参数。作者指导 Opus 5.6 完成，思路来自经典动画法则。</td><td width="33%" valign="top"><a href="https://x.com/op7418/status/2104085484347818226"><img src="https://pbs.twimg.com/amplify_video_thumb/2104085291439144961/img/iAeJM8TyuCSzDBKb.jpg" alt="手游高光时刻动效模板" width="100%"></a><br><b><a href="../prompts/showreel.md#手游高光时刻动效模板">手游高光时刻动效模板</a></b><br><sub>Claude Opus 5.5 · @op7418 · 🔖 1.6k</sub><br>手游「高光时刻」动效模板，如开宝箱、段位晋升：Three.js 卡通 3D 主体、五段式演出、GSAP 编排。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/showreel.md#冲出画框的海报">冲出画框的海报</a></b><br><sub>Claude Opus 5.5 · @pankajkumar_dev · 🔖 19</sub><br>30 秒动效短片，一张海报冲出自己的画框，有镜头运动，配乐由模型自己作曲并踩点。</td><td width="33%" valign="top"><a href="https://x.com/samuel_spitz/status/2103544855276503053"><img src="https://pbs.twimg.com/amplify_video_thumb/2103539685092151296/img/yzD9s1r5Jd0p0Rdi.jpg" alt="作品集压轴动效短片" width="100%"></a><br><b><a href="../prompts/showreel.md#作品集压轴动效短片">作品集压轴动效短片</a></b><br><sub>Claude Opus 5.5 · @samuel_spitz · 🔖 14</sub><br>Opus 5.5 为自己做的 15 秒精彩集锦，提示词是爆火作品集提示词的改写版。</td><td width="33%" valign="top"><b><a href="../prompts/showreel.md#带-3d-段落和自制配乐的作品集">带 3D 段落和自制配乐的作品集</a></b><br><sub>Claude Opus 5.5 · @shneural · 🔖 6.5k</sub><br>同一句作品集提示词，max 档；Opus 自己加了一段 Blender 3D，还写了 128 BPM 配乐。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/uxmiles/status/2104618175803609305"><img src="https://pbs.twimg.com/amplify_video_thumb/2104617675125096449/img/A0FMnJHSH2lb-61q.jpg" alt="橙色圆点串起的动效设计自荐片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=uxmiles-609305&amp;lang=zh">橙色圆点串起的动效设计自荐片</a></b><br><sub>Claude Opus 5.5 · @uxmiles · 🔖 4.7k</sub><br>15 秒动态图形：一颗橙色圆点在大号黑字间弹跳穿梭，最后定格出“Opus 5.5，动效设计师”。发帖的设计工作室创始人说只用了三轮提示。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=vincentwei93-604116&amp;lang=zh">纯代码做出的十五种动画风格合集</a></b><br><sub>Claude Opus 5.5 · @VincentWei93 · 🔖 3.1k</sub><br>三分钟合集展示十五种可商用水准的风格，扁平矢量、赛博朋克雷达界面、像素游戏都有，画面、配乐和音效全由 Opus 5.5 写代码生成。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1Xrpj6ZEkk/"><img src="https://i0.hdslb.com/bfs/archive/31226dfe0bd4c76b344f80ed1ec0560fb096a715.jpg@640w.webp" alt="代码做出的24种视频风格合集" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1xrpj6zekk&amp;lang=zh">代码做出的24种视频风格合集</a></b><br><sub>Claude Opus 5.5 · @哈库那玛塔塔AI · 🔖 337</sub><br>用 Claude Opus 5.5 做的 24 种风格样片，从黏土定格、水墨到地铁线路图动画、综艺花字厨房小剧场，每段标着风格名。提示词要私信作者索取。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/techhalla/status/2103411244468498547"><img src="https://pbs.twimg.com/amplify_video_thumb/2103409564657885184/img/yzB3EAzZHx4veQ_X.jpg" alt="创作者品牌动态文字片头" width="100%"></a><br><b><a href="../prompts/showreel.md#创作者品牌动态文字片头">创作者品牌动态文字片头</a></b><br><sub>Claude Opus 5.5 · @techhalla · 🔖 332</sub><br>20 秒可循环的 1080×1080 动态文字片头，黑底配洋红和荧光绿，逐字弹簧、蒙版擦除、套印错位。</td><td width="33%" valign="top"><a href="https://x.com/ChatGptAstra/status/2103834787647807540"><img src="https://pbs.twimg.com/amplify_video_thumb/2103834731167264768/img/cHxyp922JQDILh2G.jpg" alt="高级审美的 15 秒动效视频" width="100%"></a><br><b><a href="../prompts/showreel.md#高级审美的-15-秒动效视频">高级审美的 15 秒动效视频</a></b><br><sub>Claude Opus 5.5 · @ChatGptAstra · 🔖 63</sub><br>一句中文提示词生成的 15 秒动态图形视频，只要求「动态设计师的高级审美」。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tkisrage-511298&amp;lang=zh">天使油画与战机混剪的迷幻快闪</a></b><br><sub>Claude Opus 5.6 · @tkisrage · 🔖 56</sub><br>26 秒高速拼贴快剪：油画天使、红色天空里成群的战机、像涡轮的瞳孔和巨型字幕。Opus 5.6 Max 按作者写得很细的要求做了 4 个多小时，提示词贴在回复里；作者认为还是能看出是 AI 做的。</td>
</tr>
</table>

[动效设计与作品集 全部 60 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=showreel&lang=zh)

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/claudeai/status/2135097194029949001"><img src="https://pbs.twimg.com/amplify_video_thumb/2135085877286113280/img/fqT8jkktIHh0ou78.jpg" alt="一镜从红杉林钻进原子世界" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=claudeai-949001&amp;lang=zh">一镜从红杉林钻进原子世界</a></b><br><sub>Claude Opus 5.6 · @claudeai · 🔖 1.9k</sub><br>Anthropic 官方演示：Opus 5.6 用代码做出 98 秒不间断放大，从参天红杉一直钻到单个原子，角落的比例尺实时标出当前尺度。</td><td width="33%" valign="top"><a href="https://x.com/emollick/status/2103688362960019567"><img src="https://pbs.twimg.com/amplify_video_thumb/2103687838420131840/img/HC_R1rLMlIn0SvvN.jpg" alt="九种画风讲递归" width="100%"></a><br><b><a href="../prompts/explainer.md#九种画风讲递归">九种画风讲递归</a></b><br><sub>Claude Opus 5.5 · @emollick · 🔖 292</sub><br>75 秒自我指涉的递归讲解，画风切换九次；画面用 React 和 SVG 绘制，音乐音效用 Python 合成。</td><td width="33%" valign="top"><b><a href="../prompts/explainer.md#什么是-transformer">什么是 Transformer</a></b><br><sub>Claude Opus 5.5 · @dotey · 🔖 1.7k</sub><br>给高中生讲 Transformer 和注意力机制的 12 分钟视频，xhigh 一次出片，配音用免费 Edge TTS。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/explainer.md#线稿风大气环流地理课">线稿风「大气环流」地理课</a></b><br><sub>Claude Opus 5.5 · @akokoi1 · 🔖 821</sub><br>近 5 分钟的线稿风高中地理课，讲「大气环流」，中英双语字幕加配乐，TTS 解说通过 TTS.md 和 .env 接入。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1VxhD6jE5V/"><img src="https://i1.hdslb.com/bfs/archive/592e6c4d16c7faa9a3c3b1ca995f7cdc9258ee8f.jpg@640w.webp" alt="纯代码做的星舰发射回收科普" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1vxhd6je5v&amp;lang=zh">纯代码做的星舰发射回收科普</a></b><br><sub>Claude Opus 5.5 · @风之谷AI · 🔖 586</sub><br>一条一分钟左右的星舰科普，从黄昏的发射台讲到筷子夹火箭，画面和音效由 Claude Opus 5.5 写代码做出（Blender、Remotion），旁白用语音合成。作者称耗时约 5 小时，用掉 200 美元套餐周额度的 18%。</td><td width="33%" valign="top"><b><a href="../prompts/explainer.md#加密如何保护文件传输">加密如何保护文件传输</a></b><br><sub>Claude Opus 5.5 · @SyntaxDiffusion · 🔖 551</sub><br>96 秒的加密文件传输可视化讲解，在 Sentinel 环境里完成，音效全用 Python 合成、ffmpeg 混音。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/afrog692245/status/2105355591095108035"><img src="https://pbs.twimg.com/amplify_video_thumb/2105353018103459840/img/QKuLLVuoULrGIONP.jpg" alt="动画讲解 AI 是怎么生成视频的" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=afrog692245-108035&amp;lang=zh">动画讲解 AI 是怎么生成视频的</a></b><br><sub>Claude Opus 5.5 · @afrog692245 · 🔖 306</sub><br>近六分钟的动画课，用图示和字幕讲清噪声扩散、潜空间压缩和流匹配如何生成视频。作者称只用一句话就让 Opus 5.5 做出来，原话放在评论区。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=akokoi1-904322&amp;lang=zh">从双缝干涉到黑洞的物理之美</a></b><br><sub>Claude Opus 5.5 · @akokoi1 · 🔖 125</sub><br>76 秒的影片从电子双缝干涉滑到地球与金星连线织出的五瓣花，再到发光的黑洞，配中文字幕和尺度标注。Opus 5.5 写代码完成，帖子里附了这条一句话提示词。</td><td width="33%" valign="top"><a href="https://x.com/Sayan_shanky/status/2103736579449868515"><img src="https://pbs.twimg.com/amplify_video_thumb/2103736171977461760/img/8B_zzyArcz6ZYJdr.jpg" alt="AI 数据中心内部 3D 短片" width="100%"></a><br><b><a href="../prompts/explainer.md#ai-数据中心内部-3d-短片">AI 数据中心内部 3D 短片</a></b><br><sub>Claude Opus 5.5 · @Sayan_shanky · 🔖 40</sub><br>2.5 分钟 3D 短片，从电网一路深入到 Blackwell 芯片，单个 HTML 文件，不用任何 3D 素材。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/koldo2k/status/2104114329322704965"><img src="https://pbs.twimg.com/amplify_video_thumb/2104114275564318720/img/xXOUKEj1VKLtWNtE.jpg" alt="色轮与八种配色和谐" width="100%"></a><br><b><a href="../prompts/explainer.md#色轮与八种配色和谐">色轮与八种配色和谐</a></b><br><sub>Claude Opus 5.5 · @koldo2k · 🔖 22</sub><br>22 秒讲清八种配色和谐：12 色相色轮旋转选色，每种和谐展开成全屏世界，音效由代码生成。</td><td width="33%" valign="top"><b><a href="../prompts/explainer.md#光子的旅程绘本风讲解">光子的旅程：绘本风讲解</a></b><br><sub>Claude Opus 5.5 · @AstroTheWizard · 🔖 13</sub><br>60 秒绘本风科普片，跟着一颗光子走出太阳，随机游走是真模拟，配 TTS 旁白、字幕和原创配乐。</td><td width="33%" valign="top"><a href="https://x.com/Sarut0biSasuke/status/2103418429248069973"><img src="https://pbs.twimg.com/amplify_video_thumb/2103418324017156096/img/--H01siR-2EJvhd7.jpg" alt="白俄罗斯鸡尾酒配方动画" width="100%"></a><br><b><a href="../prompts/explainer.md#白俄罗斯鸡尾酒配方动画">白俄罗斯鸡尾酒配方动画</a></b><br><sub>Claude Opus 5.5 · @Sarut0biSasuke · 🔖 3</sub><br>30 秒 1080p 配方讲解动画，从空杯做到一杯白俄罗斯；SVG 逐帧在无头浏览器里渲染，再交给 ffmpeg 合成。</td>
</tr>
</table>

[科普与讲解 全部 36 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=explainer&lang=zh)

### 📜 历史与纪录

<table>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/history.md#奥斯特里茨战役-5-分钟电影">奥斯特里茨战役 5 分钟电影</a></b><br><sub>Claude Opus 5.5 · @WinterArc2125 · 🔖 1.6k</sub><br>用代码渲染的 5 分钟奥斯特里茨战役电影，地形来自真实卫星数据，日出位置按史实，配乐和旁白也是它自己做的。</td><td width="33%" valign="top"><a href="https://x.com/alexalbert__/status/2102466523164274839"><img src="https://pbs.twimg.com/amplify_video_thumb/2102465460545675264/img/ILlgAuA7ctODSBai.jpg" alt="1906 年旧金山市场街复原" width="100%"></a><br><b><a href="../prompts/history.md#1906-年旧金山市场街复原">1906 年旧金山市场街复原</a></b><br><sub>Claude Opus 5.5 · @alexalbert__ · 🔖 433</sub><br>用 Blender Python 按保险地图、老影片和旧照片复原 1906 年地震前的旧金山市场街，沿街推进 10 秒。</td><td width="33%" valign="top"><b><a href="../prompts/history.md#沙画动画讲美国-250-年">沙画动画讲美国 250 年</a></b><br><sub>Claude Opus 5.5 · @Michaelzsguo · 🔖 367</sub><br>2 分钟沙画动画讲美国 250 年历史，带配乐音效，纯代码生成，没用 Blender 或 Three.js。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kewai386772-046855&amp;lang=zh">提灯走进佛教石窟的沉浸导览</a></b><br><sub>Claude Opus 5.5 · @KeWai386772 · 🔖 1.7k</sub><br>两分半左右的博物馆式石窟导览：一点灯光照亮满墙小佛壁画和悬浮的坐佛像，配中英双语字幕。作者称用 Opus 5.5 完成，提示词已经放出。</td><td width="33%" valign="top"><a href="https://x.com/camperaigg/status/2132842466051244049"><img src="https://pbs.twimg.com/amplify_video_thumb/2132838113181638656/img/lyxTLRKDm0qJnknN.jpg" alt="从原始人到 AI 接管的文明史" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=camperaigg-244049&amp;lang=zh">从原始人到 AI 接管的文明史</a></b><br><sub>Claude Opus 5.6 · @camperaigg · 🔖 1.2k</sub><br>一分钟影像时间线，从草原上的原始人类走到工业时代街区，再到火箭群升空、AI 取代人类。作者称 Opus 5.6 纯用 three.js 制作，耗时 122 分钟、花费 23 美元。</td><td width="33%" valign="top"><a href="https://x.com/dotey/status/2103964025683927166"><img src="https://pbs.twimg.com/amplify_video_thumb/2103961534720360448/img/YAzcNoKyq4Tk0IsR.jpg" alt="《中华文明史》史诗编年片" width="100%"></a><br><b><a href="../prompts/history.md#中华文明史史诗编年片">《中华文明史》史诗编年片</a></b><br><sub>Claude Opus 5.5 · @dotey · 🔖 251</sub><br>3 分半的中华文明编年片，宣纸白描与玄底泥金两种画风交替，五声调式配乐的 BPM 随朝代加快。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/songkeys/status/2102743212922384673"><img src="https://pbs.twimg.com/amplify_video_thumb/2102741054378360832/img/ItsKEXtZ75UNOn3v.jpg" alt="从人类诞生到 Opus 5.5" width="100%"></a><br><b><a href="../prompts/history.md#从人类诞生到-opus-55">从人类诞生到 Opus 5.5</a></b><br><sub>Claude Opus 5.5 · @songkeys · 🔖 216</sub><br>108 秒折纸涂鸦动画，从人类诞生讲到孵出 AI 和 Opus 5.5，几乎无字，纯 JavaScript 实现。</td><td width="33%" valign="top"><b><a href="../prompts/history.md#3-分钟看-83-年-ai-史">3 分钟看 83 年 AI 史</a></b><br><sub>Claude Opus 5.5 · @kloss_xyz · 🔖 128</sub><br>一句话提示词做出的 2 分 52 秒 AI 简史，调研、脚本和全部 5160 帧都出自 Claude，用真实录音。</td><td width="33%" valign="top"><a href="https://x.com/servasyy_ai/status/2135215369724055619"><img src="https://pbs.twimg.com/amplify_video_thumb/2135215231467208704/img/Vf2bq_2Djk0bjWtz.jpg" alt="金光一扫，罗马废墟变回盛世" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=servasyy_ai-055619&amp;lang=zh">金光一扫，罗马废墟变回盛世</a></b><br><sub>Claude Opus 5.6 · @servasyy_ai · 🔖 24</sub><br>20 秒 1080p 飞越斗兽场和罗马广场，一道金光扫过，残垣复原成帝国盛期。Opus 5.6（高思考档）写了 3698 行 Python 驱动 Blender，36 套程序化材质、零外部素材；连同 6 轮自查返工和 Colab L4 上约 1.5 小时的渲染，一共 3 小时 50 分。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/history.md#相机演变史未来感动效">相机演变史未来感动效</a></b><br><sub>Claude Opus 5.5 · @sachingmt · 🔖 2</sub><br>一行提示词做的 15 秒未来感动效，讲相机的演变，没给风格指导，配乐也由 Opus 生成。</td><td width="33%" valign="top"><a href="https://x.com/KawaiiSamizu/status/2135205538409382114"><img src="https://pbs.twimg.com/amplify_video_thumb/2135148795235041281/img/Qtw9pKxq8yNy-OIl.jpg" alt="沙画两分钟讲完美国 250 年" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kawaiisamizu-382114&amp;lang=zh">沙画两分钟讲完美国 250 年</a></b><br><sub>Claude Opus 5.6 · @KawaiiSamizu · ♥ 7</sub><br>只给一句话，Opus 5.6 就做出两分钟的模拟沙画，从血泪之路、妇女选举权一路演到登月，没借助 Blender 或 three.js；作者还拿几个月前 Opus 5.5 的同题版本做对照。</td><td width="33%" valign="top"><a href="https://x.com/treyscalez/status/2129510962940072293"><img src="https://pbs.twimg.com/amplify_video_thumb/2129510742386782210/img/snASHqzKgzzYCmKR.jpg" alt="纸质地图风讲解北美独立战争" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=treyscalez-072293&amp;lang=zh">纸质地图风讲解北美独立战争</a></b><br><sub>Claude Opus 5.5 · @treyscalez · 🔖 2.1k</sub><br>复古地图、帆船和纸质标签配上旁白，讲完英国加税、倾茶事件和 1775 至 1783 年的战争。作者用 Opus 5.5 写代码做成，并在长文里附上所用的技能包。</td>
</tr>
</table>

[历史与纪录 全部 25 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=history&lang=zh)

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/donaldjewkes/status/2102801274173587569"><img src="https://pbs.twimg.com/amplify_video_thumb/2102799458031534086/img/GBhRZ7O3fCXn59dk.jpg" alt="Claude Pop 新版 MV" width="100%"></a><br><b><a href="../prompts/music.md#claude-pop-新版-mv">Claude Pop 新版 MV</a></b><br><sub>Claude Opus 5.5 · @donaldjewkes · 🔖 12.1k</sub><br>《Claude Pop》2.5 分钟新 MV：Seedance 打底，ElevenLabs 做音效，JS 画歌词动画。</td><td width="33%" valign="top"><a href="https://x.com/DavidShulmanFL/status/2103336310089842921"><img src="https://pbs.twimg.com/amplify_video_thumb/2103336274031484928/img/WLYweRTsoz7b_hsF.jpg" alt="彼得·加布里埃尔风 MV" width="100%"></a><br><b><a href="../prompts/music.md#彼得加布里埃尔风-mv">彼得·加布里埃尔风 MV</a></b><br><sub>Claude Opus 5.5 · @DavidShulmanFL · 🔖 4</sub><br>60 秒音乐 MV，仿彼得·加布里埃尔《Sledgehammer》的风格，换上现代元素，歌也自己写。</td><td width="33%" valign="top"><p align="center"><a href="https://www.bilibili.com/video/BV1kVCyzWEAd/"><img src="https://i2.hdslb.com/bfs/archive/38e7a34312c9ae7cac8384977b141a84914c3ef8.jpg@640w.webp" alt="同一提示词，两大模型比拼歌词动画" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1kvcyzwead&amp;lang=zh">同一提示词，两大模型比拼歌词动画</a></b><br><sub>Claude Opus 5.5 · @永夜温柔-音符直播 · 🔖 31.4k</sub><br>上下分屏对比：两个模型拿到一样的指令，Claude Opus 5.5 在上、GPT-6.3 Astra 在下，各自为《勾指起誓》做一版宣纸水墨风歌词动画。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/music.md#90-年代-demoscene">90 年代 demoscene</a></b><br><sub>Claude Opus 5.5 · @gandamu_ml · 🔖 352</sub><br>C/C++ 加 OpenGL 实时渲染的 90 年代 demoscene，约 6 分钟，特效卡着作者给的 S3M 配乐。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/itnavi2022/status/2103416250743574988"><img src="https://pbs.twimg.com/amplify_video_thumb/2103416203654127616/img/MIjzjhsPmfOWF_3K.jpg" alt="15 秒动态文字 MV" width="52%"></a></p><b><a href="../prompts/music.md#15-秒动态文字-mv">15 秒动态文字 MV</a></b><br><sub>Claude Opus 5.5 · @itnavi2022 · 🔖 229</sub><br>15 秒动态文字 MV，文字随音乐起舞，全程只用 Opus 5.5。</td><td width="33%" valign="top"><a href="https://x.com/doubleunplussed/status/2103697580421181894"><img src="https://pbs.twimg.com/amplify_video_thumb/2103695379518967808/img/alJRSYjzfcpeX99w.jpg" alt="塞满 AI 梗的 MV" width="100%"></a><br><b><a href="../prompts/music.md#塞满-ai-梗的-mv">塞满 AI 梗的 MV</a></b><br><sub>Claude Opus 5.5 · @doubleunplussed · 🔖 165</sub><br>4 分多钟的 MV，给一首 Suno 的 AI 主题歌配画面，塞满 AI 安全圈的梗，风格参照现成的代码动画。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/miyumiyuna5/status/2103817763991290170"><img src="https://pbs.twimg.com/amplify_video_thumb/2103816489241604096/img/9DwwGbQW4oyDxI2H.jpg" alt="角色设定图做 VTuber MV" width="100%"></a><br><b><a href="../prompts/music.md#角色设定图做-vtuber-mv">角色设定图做 VTuber MV</a></b><br><sub>Claude Opus 5.5 · @miyumiyuna5 · 🔖 14</sub><br>3 分钟 VTuber MV，基于设定图和 VRM 模型；Opus 自查资料，调 GPT、Gemini、Veo 做素材。</td><td width="33%" valign="top"><b><a href="../prompts/music.md#碰撞奏乐机器">碰撞奏乐机器</a></b><br><sub>Claude Opus 5.5 · @KamStudioLabs · 🔖 2</sub><br>45 秒的奏乐机器，单个 47 KB 的 HTML 文件，每个音符都来自一次看得见的碰撞，声音全在浏览器里合成。</td><td width="33%" valign="top"><b><a href="../prompts/music.md#跟着上传歌曲踩点的歌词视频">跟着上传歌曲踩点的歌词视频</a></b><br><sub>Claude Opus 5.5 · @samaote</sub><br>根据上传的歌曲做的 30 秒歌词动态视频，由爆款作品集提示词改写而来，歌词和动画跟着人声与节拍走。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ParanoidAmerica/status/2103570879619686717"><img src="https://pbs.twimg.com/amplify_video_thumb/2103570572227604480/img/hPLcycf4wajwMDEZ.jpg" alt="诡异披萨店音乐 MV" width="100%"></a><br><b><a href="../prompts/music.md#诡异披萨店音乐-mv">诡异披萨店音乐 MV</a></b><br><sub>Claude Opus 5.5 · @ParanoidAmerica · 🔖 19</sub><br>2 分 21 秒、按歌词同步的 MV，拼贴风混圆珠笔速写；画面由 Opus 调本地 ComfyUI 和 SDXL 生成。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/anjmaxx/status/2103173729656459455"><img src="https://pbs.twimg.com/amplify_video_thumb/2103170637623922688/img/evTL55F1PySRV5f4.jpg" alt="纸感 K-pop 风故事音乐视频" width="52%"></a></p><b><a href="../prompts/music.md#纸感-k-pop-风故事音乐视频">纸感 K-pop 风故事音乐视频</a></b><br><sub>Claude Opus 5.5 · @anjmaxx · 🔖 10</sub><br>20 秒故事型 MV：两个古怪主角，纸感 JavaScript 动画配动态歌词和 AI 梗，可接 Seedance。</td><td width="33%" valign="top"><b><a href="../prompts/music.md#静态图配歌曲的迷幻故障风-mv">静态图配歌曲的迷幻故障风 MV</a></b><br><sub>Claude Opus 5.5 · @pound75423 · 🔖 6</sub><br>角色静态图配歌曲的迷幻故障风 MV，每拍切镜，Canvas 绘制加 Playwright 逐帧导出。</td>
</tr>
</table>

[MV 与歌词动画 全部 18 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=music&lang=zh)

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/anmoltukrel/status/2135147978532737435"><img src="https://pbs.twimg.com/amplify_video_thumb/2135131839073280000/img/sGPVVIlaWjJhkxY3.jpg" alt="骑车穿越纯代码复刻的曼哈顿" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=anmoltukrel-737435&amp;lang=zh">骑车穿越纯代码复刻的曼哈顿</a></b><br><sub>Claude Opus 5.6 · @anmoltukrel · 🔖 5.6k</sub><br>主角解锁共享单车，穿过褐石公寓和停满车的街道，远处是帝国大厦。这座能在浏览器里骑行探索的曼哈顿，由一百多个 Opus 5.6 智能体协作写代码搭成。</td><td width="33%" valign="top"><a href="https://x.com/DaLucasGonzalez/status/2135110849840972190"><img src="https://pbs.twimg.com/amplify_video_thumb/2135109916662616064/img/Arx5z1_bwQWqq6c5.jpg" alt="肥皂泡牛顿摆等超现实小场景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dalucasgonzalez-972190&amp;lang=zh">肥皂泡牛顿摆等超现实小场景</a></b><br><sub>Claude Opus 5.6 · @DaLucasGonzalez · 🔖 896</sub><br>几组写实到像实拍的超现实小场景：肥皂泡做的牛顿摆、剪刀剪水龙头的水流、夕阳下悬在鸡蛋上方的叉子。作者让 Opus 5.6 反复改进，写代码加 3D 软件花了 8 到 12 小时。</td><td width="33%" valign="top"><a href="https://x.com/studio_yebisu/status/2135191531745382474"><img src="https://pbs.twimg.com/amplify_video_thumb/2135191302245634048/img/Vv7ox29ZCx5jxMbU.jpg" alt="用真实地图数据拼出京都四季片头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=studio_yebisu-382474&amp;lang=zh">用真实地图数据拼出京都四季片头</a></b><br><sub>Claude Opus 5.6 · @studio_yebisu · 🔖 834</sub><br>剧集片头风格的京都 3D 巡礼：用国土地理院高程数据和约 47 万栋建筑的地图搭出城市，按方位分配四季，配原创音乐。作者只提了 5 行要求，约 3 个半小时出片，大部分时间花在渲染上。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/AxtonLiu/status/2103119648271290566"><img src="https://pbs.twimg.com/amplify_video_thumb/2103119572568313856/img/vedd97bTOFX7F0Qg.jpg" alt="光线步进渲染的鹈鹕骑车" width="100%"></a><br><b><a href="../prompts/worlds.md#光线步进渲染的鹈鹕骑车">光线步进渲染的鹈鹕骑车</a></b><br><sub>Claude Opus 5.5 · @AxtonLiu · 🔖 63</sub><br>38 秒「鹈鹕骑自行车」短片，Opus 自写 GPU 光线步进渲染器，栈桥、海面、天空和配乐全由代码生成。</td><td width="33%" valign="top"><a href="https://x.com/FornYapayZeka/status/2102888241443795431"><img src="https://pbs.twimg.com/amplify_video_thumb/2102871387123724288/img/VWZ6gVvt5QbO7k5x.jpg" alt="实时烟花与发光粒子秀" width="100%"></a><br><b><a href="../prompts/worlds.md#实时烟花与发光粒子秀">实时烟花与发光粒子秀</a></b><br><sub>Claude Opus 5.5 · @FornYapayZeka · 🔖 35</sub><br>纯代码做的 38 秒实时烟花和发光粒子表演，场景、美术方向和可重播的结尾都由 Opus 自己定。</td><td width="33%" valign="top"><a href="https://x.com/minosdevs/status/2103112945341251920"><img src="https://pbs.twimg.com/amplify_video_thumb/2103112926575910912/img/iZVnHGYtDMTFx5O4.jpg" alt="巴黎雨夜像素风 lofi 循环" width="100%"></a><br><b><a href="../prompts/worlds.md#巴黎雨夜像素风-lofi-循环">巴黎雨夜像素风 lofi 循环</a></b><br><sub>Claude Opus 5.5 · @minosdevs · 🔖 1.3k</sub><br>4 分钟无缝循环的巴黎雨夜像素画，有埃菲尔铁塔、塞纳河和飘落的欧元钞票，用作 lofi 视频背景。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/koldo2k/status/2103129343253778767"><img src="https://pbs.twimg.com/amplify_video_thumb/2103123431558348801/img/Y0JXLfCRvHmqUs6I.jpg" alt="穿过复古物件的无限缩放" width="100%"></a><br><b><a href="../prompts/worlds.md#穿过复古物件的无限缩放">穿过复古物件的无限缩放</a></b><br><sub>Claude Opus 5.5 · @koldo2k · 🔖 930</sub><br>20 秒无缝循环的无限缩放，穿过怀表、放大镜等复古物件飞进下一片风景，素材都经 Magnific MCP 生成。</td><td width="33%" valign="top"><b><a href="../prompts/worlds.md#由一个词生成的宇宙诞生动画">由一个词生成的宇宙诞生动画</a></b><br><sub>Claude Opus 5.5 · @MiaAI_lab · 🔖 791</sub><br>输入一个词就生成一整个宇宙的实时视听作品：星星、星系、行星都用着色器画，Web Audio 实时出音乐，不用素材文件。</td><td width="33%" valign="top"><a href="https://x.com/leo_xiaolei/status/2102724347446305104"><img src="https://pbs.twimg.com/amplify_video_thumb/2102724181070839808/img/tpN8vCDfQk3W-WYg.jpg" alt="从小生物到宇宙的变形之旅" width="100%"></a><br><b><a href="../prompts/worlds.md#从小生物到宇宙的变形之旅">从小生物到宇宙的变形之旅</a></b><br><sub>Claude Opus 5.5 · @leo_xiaolei · 🔖 160</sub><br>30 秒手绘风 Canvas 动画，照参考视频风格，从小生物形变到神经元、棱镜、向日葵、星系、黑洞、地出。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=studio_yebisu-937630&amp;lang=zh">深海水母群与太空海水玻璃方块</a></b><br><sub>Claude Opus 5.6 · @studio_yebisu · 🔖 147</sub><br>用 C++ 做的十场景演示：深海里发光的水母群、漂在太空中装着海水的玻璃方块，约 9600 万个多边形，没有任何实拍素材。作者称 Opus 5.6 花约 6 小时完成。</td><td width="33%" valign="top"><b><a href="../prompts/worlds.md#它能做出的最好的水模拟">它能做出的最好的水模拟</a></b><br><sub>Claude Opus 5.5 · @Avenoxai · 🔖 121</sub><br>直播时用一句土耳其语提示词做的水模拟，帖子里展示的是 Opus 做出的三个模拟之一。</td><td width="33%" valign="top"><a href="https://x.com/EnvolDev/status/2135148353919050235"><img src="https://pbs.twimg.com/amplify_video_thumb/2135148242258341888/img/WL9SmGqKIJfR_18H.jpg" alt="四个模型同题渲染翡翠巨浪冲浪" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=envoldev-050235&amp;lang=zh">四个模型同题渲染翡翠巨浪冲浪</a></b><br><sub>Claude Opus 5.6 · @EnvolDev · 🔖 55</sub><br>同一个冲浪提示词，四个模型各做一次纯代码版本（超高档），拼成四宫格：Opus 5.6 花 14.99 美元、约 3 小时 6 分，Sonnet 5.6 花 13.37 美元、2 小时 55 分，GPT-6.3 Astra 花 6.73 美元、54 分钟，Fable 5.2 花 74.26 美元、2 小时 8 分。发帖人仍认为 Astra 最强。</td>
</tr>
</table>

[世界观、3D 与风景 全部 28 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=worlds&lang=zh)

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Leo_Elory/status/2135137966590984366"><img src="https://pbs.twimg.com/amplify_video_thumb/2135137785073762304/img/qgbRIA9u_T3FBZfU.jpg" alt="纯代码写出的巨浪冲浪游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leo_elory-984366&amp;lang=zh">纯代码写出的巨浪冲浪游戏</a></b><br><sub>Claude Opus 5.6 · @Leo_Elory · 🔖 2.9k</sub><br>冲浪手在透光的碧绿巨浪上滑行，水花、山崖和云层一应俱全。Opus 5.6 花约一小时做出这款浏览器游戏，没用任何游戏引擎。</td><td width="33%" valign="top"><a href="https://x.com/Rubzem/status/2104253584737230926"><img src="https://pbs.twimg.com/amplify_video_thumb/2104252929427615744/img/5CzfzkTJGxkXH4WV.jpg" alt="可无缝探索数十颗星球的太空游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rubzem-230926&amp;lang=zh">可无缝探索数十颗星球的太空游戏</a></b><br><sub>Claude Opus 5.5 · @Rubzem · 🔖 2.2k</sub><br>太空探索游戏实机：带环巨行星、跃迁飞行和沙漠星球着陆。作者用 Opus 5.5 和 three.js 在 TesanaAI 上做成，称只用一条提示词就生成了八十多颗星球，生态和天气各不相同。</td><td width="33%" valign="top"><a href="https://x.com/alexalbert__/status/2135115179168072052"><img src="https://pbs.twimg.com/amplify_video_thumb/2135105535305523200/img/AJ4bSdBQu1zDJvat.jpg" alt="纯代码写成的雨战方程式赛车模拟" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=alexalbert__-072052&amp;lang=zh">纯代码写成的雨战方程式赛车模拟</a></b><br><sub>Claude Opus 5.6 · @alexalbert__ · 🔖 1.8k</sub><br>夜间湿滑赛道上，方程式赛车拖出大团水雾，画面在座舱视角和赛道旁之间切换。发帖人称整套模拟由 Opus 5.6 一次写成，全部是代码。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/axultan/status/2135136532034093296"><img src="https://pbs.twimg.com/amplify_video_thumb/2135136285065093120/img/Wacrssl1XVl1fmAf.jpg" alt="霓虹海港城市的游戏级场景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=axultan-093296&amp;lang=zh">霓虹海港城市的游戏级场景</a></b><br><sub>Claude Opus 5.6 · @axultan · 🔖 1k</sub><br>角色扒着电车穿过霓虹街区和夜色海港，整座城市放在一个 Blender 场景里。作者称 Opus 5.6 写代码并统筹、Higgsfield 生成素材、Python 做物理，用时 10 小时、消耗 1.48 亿 token。</td><td width="33%" valign="top"><a href="https://x.com/flxrnc/status/2135162447145169323"><img src="https://pbs.twimg.com/amplify_video_thumb/2135158317680865280/img/WrP13VwNMAE_BCya.jpg" alt="极光冰湖上的浏览器冬日游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=flxrnc-169323&amp;lang=zh">极光冰湖上的浏览器冬日游戏</a></b><br><sub>Claude Opus 5.6 · @flxrnc · 🔖 74</sub><br>一款免费浏览器冬日游戏的 52 秒预告：极光飘舞、冰面开裂、积雪栈桥伸向湖心。游戏和预告都由 Opus 5.6 用 Blender 和 Three.js 做出，约一小时，代码公开。</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/ClaudeAI/comments/1v94nal/people_liked_my_desert_so_heres_a_waterbending/"><img src="https://external-preview.redd.it/ZDI5amdqaTQ1MGdoMaJzpoDG05Ka7gczcR-jHwFjKT5Bu_izuzPSigfIUAHb.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=5ace7f1edbc88053a04a7a3949c452dab60786b6" alt="施法滑雪的角色，雪地实时留下沟痕" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=anyreputation8118-1v94nal&amp;lang=zh">施法滑雪的角色，雪地实时留下沟痕</a></b><br><sub>Claude Opus 5 · u/Any-Reputation8118 · ♥ 5.7k</sub><br>浏览器里的 WebGPU 演示：脚步、水系法术和滑雪都会在雪地上刻出痕迹，再慢慢填平，还有布料和法术光照。Claude Code 用 Opus 5 规划、编写、做性能分析，约 9 小时、400 万 token。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/ClaudeAI/comments/1y6y26j/started_messing_around_out_of_curiosity_now_i_am/"><img src="https://external-preview.redd.it/bGNrcW9jZjNxNjRpMbA1H78N3zyKXXHZ_M2_i21Rovl_8CcPPaHBETtBjdDW.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=b5d10664738df7e974afa0545a3fad032e44a8cf" alt="越南抗击蒙古题材的俯视角游戏预告" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=okpirate5732-1y6y26j&amp;lang=zh">越南抗击蒙古题材的俯视角游戏预告</a></b><br><sub>Claude Opus · u/Ok-Pirate5732 · ♥ 1.2k</sub><br>《100 Bodies in the Grass》的预告片：一款俯视角动作游戏，讲越南第三次抗击蒙古入侵，战场从稻田、村庄打到夜间丛林和山路。作者几乎没做过游戏，代码主要靠 Claude Opus 写，3D 素材用 Meshy 生成。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=macxou34-1ycozl9&amp;lang=zh">浏览器里就能玩的遥控车竞速游戏</a></b><br><sub>Claude Opus 5.5 · u/MacXou34 · ♥ 979</sub><br>免费网页遥控车游戏 Voltane 的预告片：小车在街道、雪地、家里的地毯和杂货铺里飞驰腾空，还能分屏对战。两个月里游戏代码全由 Opus 5.5 完成，车模、音效、配乐分别用 Tripo3D、ElevenLabs、Suno，预告片由 Claude 用 Remotion 制作。</td><td width="33%" valign="top"><a href="https://x.com/DannyLimanseta/status/2104215873120764032"><img src="https://pbs.twimg.com/amplify_video_thumb/2104215734662713344/img/aDVqvRdKjo8rrt8A.jpg" alt="挥舞巨型画笔的开放世界冒险游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dannylimanseta-764032&amp;lang=zh">挥舞巨型画笔的开放世界冒险游戏</a></b><br><sub>Claude Opus 5.5 · @DannyLimanseta · 🔖 3k</sub><br>用 Opus 5.5 做出的 3D 冒险游戏实机画面：兜帽主角抡起巨型画笔，不同颜色对应火、冰、弹跳和藤蔓招式，在海岛、地牢和 Boss 战里闯关。作者和儿子们花一个周六做成。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/maxleiter/status/2135110195638628677"><img src="https://pbs.twimg.com/amplify_video_thumb/2135110170250477568/img/Pa032ERwqFY-OrcM.jpg" alt="靠身体动作操控的单板滑雪游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=maxleiter-628677&amp;lang=zh">靠身体动作操控的单板滑雪游戏</a></b><br><sub>Claude Opus 5.6 · @maxleiter · 🔖 580</sub><br>作者对着摄像头侧身下蹲，操控 3D 单板滑手在雪坡上刻弯。游戏用 Opus 5.6 做成，以 Claude artifact 形式分享，点开就能玩。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/AnikaCodes/status/2132829837102546975"><img src="https://pbs.twimg.com/amplify_video_thumb/2132829725412503552/img/KSuoc3SUp7bnHC1q.jpg" alt="鹈鹕骑着奔马穿越荒漠" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=anikacodes-546975&amp;lang=zh">鹈鹕骑着奔马穿越荒漠</a></b><br><sub>Claude Opus 5.6 · @AnikaCodes · 🔖 6</sub><br>鹈鹕攥着缰绳，策马掠过台地剪影和金色落日，是 Sonnet 5.6 与 Opus 5.6 的同题测试。作者说这段花了两小时生成，马腿终于不别扭了。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=alightinastorm-947866&amp;lang=zh">在游戏世界里搭出的北极圣诞冒险</a></b><br><sub>Claude Opus 5.6 · @alightinastorm · 🔖 3</sub><br>一款北极题材小故事游戏的预告：在 Spawn 上做的，先和 Savi 一起策划，再让 High 档的 Opus 5.6 以外部智能体身份直接进到游戏世界里搭建。作者希望能让人玩上半小时左右。</td>
</tr>
</table>

[游戏与角色 全部 14 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=game&lang=zh)

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/remix.md#手绘草图变欢快短片">手绘草图变欢快短片</a></b><br><sub>Claude Opus 5.5 · @abderrahmen_g · 🔖 8</sub><br>用 JavaScript 做的欢快短片，声音与画面同步，素材是作者妻子的手绘草图，并参考了之前的示例视频。</td><td width="33%" valign="top"><a href="https://x.com/emollick/status/2103272686570918334"><img src="https://pbs.twimg.com/amplify_video_thumb/2103272247418908672/img/Af9EtBVQ5ZZXOAP8.jpg" alt="伏尼契手稿短片的动漫风重制" width="100%"></a><br><b><a href="../prompts/remix.md#伏尼契手稿短片的动漫风重制">伏尼契手稿短片的动漫风重制</a></b><br><sub>Claude Opus 5.5 · @emollick · 🔖 642</sub><br>追加一句提示词，把 Claude 自己做的伏尼契手稿讲解片重做成 2 分钟动漫风快剪版，结尾还有一首歌。</td><td width="33%" valign="top"><a href="https://x.com/stokebuilder/status/2103896101120356793"><img src="https://pbs.twimg.com/amplify_video_thumb/2103894869651689472/img/NX4NhFTUzwEBidTz.jpg" alt="给播客成片插满讲解动画" width="100%"></a><br><b><a href="../prompts/remix.md#给播客成片插满讲解动画">给播客成片插满讲解动画</a></b><br><sub>Claude Opus 5.5 · @stokebuilder · 🔖 23</sub><br>多 Agent 流程：在播客成片中找 35–50 处，插入统一品牌的全屏 HyperFrames 动画，保留画中画。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/remix.md#照参考视频做的加密主题像素动画">照参考视频做的加密主题像素动画</a></b><br><sub>Claude Opus 5.5 · @0xEvinho · 🔖 8</sub><br>20 秒像素风动画：给一段参考视频，加一句话，让它照着做一个加密货币主题的版本。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/Kiana_Liang0609/status/2103035980068557220"><img src="https://pbs.twimg.com/amplify_video_thumb/2103035308782870528/img/meLCmoOBQTiCIoXQ.jpg" alt="逐帧换装的跑酷子弹时间" width="52%"></a></p><b><a href="../prompts/remix.md#逐帧换装的跑酷子弹时间">逐帧换装的跑酷子弹时间</a></b><br><sub>Claude Opus 5.5 · @Kiana_Liang0609 · 🔖 1</sub><br>先用 Seedance 2.5 生成跑酷子弹时间镜头，再逐帧换风格；Opus 重绘了 189 帧、11 种造型。</td><td width="33%" valign="top"><a href="https://x.com/sab8a/status/2103144778481475686"><img src="https://pbs.twimg.com/amplify_video_thumb/2103144418165538817/img/7XT3rMnErm6GYZ3I.jpg" alt="口播素材剪成快节奏短片" width="100%"></a><br><b><a href="../prompts/remix.md#口播素材剪成快节奏短片">口播素材剪成快节奏短片</a></b><br><sub>Claude Opus 5.5 · @sab8a · 🔖 596</sub><br>把一段原始口播素材剪成 37 秒快节奏成片，带字幕、图形和音乐，用 Opus 5.5 加开源 OpenEdit。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/AxtonLiu/status/2102827887732932956"><img src="https://pbs.twimg.com/amplify_video_thumb/2102827850864934912/img/gvpyuocSy0AV1hip.jpg" alt="真人口播改线稿动画" width="52%"></a></p><b><a href="../prompts/remix.md#真人口播改线稿动画">真人口播改线稿动画</a></b><br><sub>Claude Opus 5.5 · @AxtonLiu · 🔖 440</sub><br>83 秒竖屏口播改成线稿动画 B-roll，真人缩到右下角圆形画中画；线稿由 Opus 用 Python 逐帧画出。</td><td width="33%" valign="top"><a href="https://x.com/ehsanik/status/2102885216692162993"><img src="https://pbs.twimg.com/amplify_video_thumb/2102883642603380736/img/GlJU0XMsrqu9dlOY.jpg" alt="临摹蒙娜丽莎的过程回放" width="100%"></a><br><b><a href="../prompts/remix.md#临摹蒙娜丽莎的过程回放">临摹蒙娜丽莎的过程回放</a></b><br><sub>Claude Opus 5.5 · @ehsanik · 🔖 46</sub><br>31 秒回放：Opus 先操控 Chrome 在 JS Paint 里一笔笔画出蒙娜丽莎，再按追问把过程做成视频。</td><td width="33%" valign="top"><a href="https://x.com/madpencil_/status/2103449418460753990"><img src="https://pbs.twimg.com/amplify_video_thumb/2103449232661479424/img/H3ooMwHnLIlyvyn_.jpg" alt="漫画风吉祥物动效短片" width="100%"></a><br><b><a href="../prompts/remix.md#漫画风吉祥物动效短片">漫画风吉祥物动效短片</a></b><br><sub>Claude Opus 5.5 · @madpencil_ · 🔖 5</sub><br>10 秒漫画风动效，带对白气泡和拟声字。输入一张渲染图、角色设定图和 10 秒片段，用的是作者未公开的自制 skill。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/supremebeme/status/2103272941832306746"><img src="https://pbs.twimg.com/amplify_video_thumb/2103272429724528640/img/XXawVzlE98ZowBcA.jpg" alt="终端上瘾 brainrot 视频" width="52%"></a></p><b><a href="../prompts/remix.md#终端上瘾-brainrot-视频">终端上瘾 brainrot 视频</a></b><br><sub>Claude Opus 5.5 · @supremebeme · 🔖 1</sub><br>46 秒 brainrot 风格短片，讲离不开终端、对 AI 上瘾，素材是作者一并喂进去的一篇文章。</td><td width="33%" valign="top"><a href="https://x.com/GEMu_book/status/2104001561718591563"><img src="https://pbs.twimg.com/amplify_video_thumb/2104001328892760064/img/cp6t4Z7ZA7Jnv3JU.jpg" alt="note 文章变 30 秒动画" width="100%"></a><br><b><a href="../prompts/remix.md#note-文章变-30-秒动画">note 文章变 30 秒动画</a></b><br><sub>Claude Opus 5.5 · @GEMu_book · ♥ 1</sub><br>一句日文提示词加文章链接，用 JavaScript 把 note 文章做成 30 秒动画。</td><td width="33%" valign="top"><a href="https://x.com/sab8a/status/2103591152847118409"><img src="https://pbs.twimg.com/amplify_video_thumb/2103590867202342912/img/KoH7hKg8HDevaECW.jpg" alt="原始素材剪成快节奏短视频" width="100%"></a><br><b><a href="../prompts/remix.md#原始素材剪成快节奏短视频">原始素材剪成快节奏短视频</a></b><br><sub>Claude Opus 5.5 · @sab8a · 🔖 298</sub><br>用 Open Edit 把原始素材剪成 20 秒社媒短视频：删掉停顿和口头禅，按参考样式加字幕，配图形和音乐。</td>
</tr>
</table>

[改编与视频编辑 全部 14 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=remix&lang=zh)

### 🪞 让 AI 讲自己

<table>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/self.md#opus-55-自我介绍">Opus 5.5 自我介绍</a></b><br><sub>Claude Opus 5.5 · @1littlecoder · 🔖 39</sub><br>Opus 5.5 的 10 秒动效自我介绍，提示词特意禁止角落边框和文字这类典型 AI 痕迹。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1rkh16heo6&amp;lang=zh">长提示词挤满 Claude 字符世界</a></b><br><sub>Claude Opus · @iamroody · 🔖 1.2k</sub><br>90 秒动画让 Claude 自述：提示词写得越长，它那个由汉字拼成的世界就越挤。没用任何视频模型，Python 按 60×80 字格画出 2160 帧，音乐音效由 NumPy 合成，8 进程约 7 分钟渲完。</td><td width="33%" valign="top"><a href="https://x.com/daniel_mac8/status/2103824976713306214"><img src="https://pbs.twimg.com/amplify_video_thumb/2103664903558942720/img/9Uv-bzhG6eSZ4z3P.jpg" alt="Claude 小人拍动作片" width="100%"></a><br><b><a href="../prompts/self.md#claude-小人拍动作片">Claude 小人拍动作片</a></b><br><sub>Claude Opus 5.5 · @daniel_mac8 · 🔖 193</sub><br>给 X 帖子配的 30 秒动画：Claude Code 终端炸开，一群 Claude 小人在拍动作片，风格照参考视频。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/goodside/status/2102937913726235004"><img src="https://pbs.twimg.com/amplify_video_thumb/2102937812727160833/img/z78Wa9WmWaH9Pm7O.jpg" alt="关于 Claude 的电影片头" width="100%"></a><br><b><a href="../prompts/self.md#关于-claude-的电影片头">关于 Claude 的电影片头</a></b><br><sub>Claude Opus 5.5 · @goodside · 🔖 192</sub><br>为一部虚构的「关于你」的电影做 75 秒片头字幕，人名全是编的；模型选了致敬几位导演的风格，直接交付 MP4。</td><td width="33%" valign="top"><a href="https://x.com/kloss_xyz/status/2104021881229869394"><img src="https://pbs.twimg.com/amplify_video_thumb/2103961990691782656/img/OOYJkYHNln-_Xn-W.jpg" alt="Claude 的私人速写本" width="100%"></a><br><b><a href="../prompts/self.md#claude-的私人速写本">Claude 的私人速写本</a></b><br><sub>Claude Opus 5.5 · @kloss_xyz · 🔖 165</sub><br>2 分半的速写本翻阅视频：20 页写满 Claude 的心事和自创笔迹，Three.js 翻页，钢琴配乐代码合成。</td><td width="33%" valign="top"><a href="https://x.com/0xLogicrw/status/2103053803386007607"><img src="https://pbs.twimg.com/amplify_video_thumb/2103050217767727105/img/B6u7RG0kC1yCNpWu.jpg" alt="Opus 5.5 自我宣传动画" width="100%"></a><br><b><a href="../prompts/self.md#opus-55-自我宣传动画">Opus 5.5 自我宣传动画</a></b><br><sub>Claude Opus 5.5 · @0xLogicrw · 🔖 71</sub><br>Opus 5.5 给自己做的宣传动画，全用 JavaScript 绘制并配背景音乐，原帖与 GPT 6 Sol 版对比。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/slvDev/status/2103569170075975986"><img src="https://pbs.twimg.com/amplify_video_thumb/2103567575363772416/img/L2BghRorhqWHPcDu.jpg" alt="Opus 5.5 自我宣传片" width="100%"></a><br><b><a href="../prompts/self.md#opus-55-自我宣传片">Opus 5.5 自我宣传片</a></b><br><sub>Claude Opus 5.5 · @slvDev · 🔖 31</sub><br>五个词的提示词，Opus 5.5 在 max 档位下给自己做了一支 18 秒宣传片。</td><td width="33%" valign="top"><b><a href="../prompts/self.md#opus-家族史动画">Opus 家族史动画</a></b><br><sub>Claude Opus 5.5 · @alu1337 · 🔖 5</sub><br>约 3 分钟的 Opus 家族史动画，画面全用 Remotion 代码绘制；原视频出自抖音作者，由发帖人转述。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ogilab_apps-466819&amp;lang=zh">用文字拼出海与鲸的自我介绍</a></b><br><sub>Claude Opus 5.6 · @ogilab_apps · 🔖 3</sub><br>作者只要求做一支大气的、30 秒左右的自我介绍，Opus 5.6 花约两小时交出：39 种语言写成的海、22 种语言拼成的鲸、窗灯就是本片代码的城市，配乐用公开乐器采样，没碰视频模型和剪辑软件。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/fuxiucoding/status/2103499167851245729"><img src="https://pbs.twimg.com/amplify_video_thumb/2103499108925456384/img/M2YQFsdRKVw2e-NV.jpg" alt="Opus 5.5 当剪辑师" width="100%"></a><br><b><a href="../prompts/self.md#opus-55-当剪辑师">Opus 5.5 当剪辑师</a></b><br><sub>Claude Opus 5.5 · @fuxiucoding · 🔖 1</sub><br>30 秒一镜到底动画，Opus 5.5 化身可爱角色剪短视频，配乐由 Gemini 的 Lyria 3 Pro 生成。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=thepsypaul_-1y62vsj&amp;lang=zh">回合制游戏里召唤 Claude 放大招</a></b><br><sub>Claude Opus 5.5 · u/ThePsyPaul_ · ♥ 1.3k</sub><br>剪影冒险者小队召唤出光芒万丈的 Claude，最后打出爆表的 99999 伤害，画面带电影黑边，像老牌角色扮演游戏的过场。Opus 最高强度约 75 分钟写出单个网页，音乐音效也用代码合成。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/Gorden_Sun/status/2103509008049144287"><img src="https://pbs.twimg.com/amplify_video_thumb/2103508846551670784/img/8G7g33DWq_ixKqk2.jpg" alt="Opus 5.5 剪中秋短视频" width="52%"></a></p><b><a href="../prompts/self.md#opus-55-剪中秋短视频">Opus 5.5 剪中秋短视频</a></b><br><sub>Claude Opus 5.5 · @Gorden_Sun · 🔖 73</sub><br>一镜到底的动画：Opus 5.5 在类似剪映的流程里剪一条中秋短视频，自己作电子乐并卡点。</td>
</tr>
</table>

[让 AI 讲自己 全部 20 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=self&lang=zh)

<sub>最后更新于 2026-12-22。</sub>
