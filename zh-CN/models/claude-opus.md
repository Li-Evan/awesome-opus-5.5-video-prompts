# Claude Opus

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

## 社区案例（588）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/twoclipping/status/2103835273813496100"><img src="https://pbs.twimg.com/amplify_video_thumb/2103830256347910144/img/YsUzKmE5XqGD9NZR?format=webp&amp;name=small" alt="苹果发布会风格的发布短片模板" width="100%"></a><br><b><a href="../prompts/launch.md#苹果发布会风格的发布短片模板">苹果发布会风格的发布短片模板</a></b><br><sub>Claude Opus 5.5 · @twoclipping · 🔖 3.8k</sub><br>29 秒一镜到底的发布短片，每个场景都从上一个变形而来：液态玻璃、光圈转场、实拍墙面，全卡 120 BPM。</td><td width="33%" valign="top"><a href="https://x.com/notdwd/status/2103995183255998633"><img src="https://pbs.twimg.com/amplify_video_thumb/2103993352626774016/img/D3j7CunT4umR54dy?format=webp&amp;name=small" alt="带档案影像的 55 秒品牌片模板" width="100%"></a><br><b><a href="../prompts/launch.md#带档案影像的-55-秒品牌片模板">带档案影像的 55 秒品牌片模板</a></b><br><sub>Claude Opus 5.5 · @notdwd · 🔖 48</sub><br>55 秒品牌片模板：CRT 档案影像、压印 logo 的 3D 按钮、ElevenLabs 旁白，逐帧渲染加胶片颗粒。</td><td width="33%" valign="top"><b><a href="../prompts/launch.md#仿1984的-opus-广告">仿《1984》的 Opus 广告</a></b><br><sub>Claude Opus 5.5 · @1littlecoder · 🔖 22</sub><br>用代码做的 30 秒 Opus 5.5 广告，致敬苹果《1984》；作者说它还自己检查了音量分贝。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/launch.md#独立游戏电影感预告片">独立游戏电影感预告片</a></b><br><sub>Claude Opus 5.5 · @design_oyaji · 🔖 2</sub><br>作者自制游戏的 30 秒电影感预告，Opus 调 Higgsfield MCP 和 JIZURA 完成。</td><td width="33%" valign="top"><b><a href="../prompts/launch.md#瑞克和莫蒂风的产品试播集">瑞克和莫蒂风的产品试播集</a></b><br><sub>Claude Opus 5.5 · @RohitTirunellai · 🔖 1</sub><br>瑞克和莫蒂画风的 30–60 秒产品宣传片：一集劫案或冒险试播，取材产品文档，TTS 配音，限花 37 美元。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/anas0ra/status/2103490331815952637"><img src="https://pbs.twimg.com/amplify_video_thumb/2103489980324589568/img/hiYHaMPjrUuuai01?format=webp&amp;name=small" alt="只给网址的网站宣传片" width="52%"></a></p><b><a href="../prompts/launch.md#只给网址的网站宣传片">只给网址的网站宣传片</a></b><br><sub>Claude Opus 5.5 · @anas0ra</sub><br>一句随口的法语指令，只给了网址，就做出 heeya.fr 的 15 秒宣传视频。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/twoclipping/status/2105927781678747965"><img src="https://pbs.twimg.com/amplify_video_thumb/2105927334729502720/img/yZZvvWv1sOfR0LdS?format=webp&amp;name=small" alt="整支发布片藏在品牌名的句号里" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=twoclipping-747965&amp;lang=zh">整支发布片藏在品牌名的句号里</a></b><br><sub>Claude Opus 5.5 · @twoclipping · 🔖 380</sub><br>Opus 5.5 用一块画布写出 24 秒方形发布片：场景在品牌名末尾的句点里不停变形衔接，尾帧接回首帧、无缝循环，整套模板提示词直接贴在帖里。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=vectorcrossprod-436573&amp;lang=zh">PCB 外壳的三维标注宣传片</a></b><br><sub>Claude Opus 5.5 · @VectorCrossProd · 🔖 269</sub><br>短片围着一个三件式外壳转动展示，逐一标出电池接口、热熔螺母和导轨卡扣。作者称 Claude Opus 5.5 先给现成电路板设计了可打印外壳，又做出这段动画，全程在 Claude Code 里靠对话完成。</td><td width="33%" valign="top"><b><a href="../prompts/launch.md#讲清-celld-价值的动画">讲清 celld 价值的动画</a></b><br><sub>Claude Opus 5.5 · @0xnfrith · 🔖 49</sub><br>53 秒动画，讲作者的产品 celld 为什么值得用；提示词只有一句，但项目里有更多上下文。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=web-anthropic-syrup&amp;lang=zh">糖浆淋上松饼塔</a></b><br><sub>Claude Opus 5.6 · @Anthropic</sub><br>20 秒美食短片：一滴琥珀色糖浆落下，化成细流淋在黄油和蓝莓旁，顺着冒热气的松饼往下淌，背景是暖色光斑。Anthropic 说液体模拟和光线渲染两套程序都由 Opus 5.6 从零写出，没引用任何外部素材。</td><td width="33%" valign="top"><a href="https://x.com/0xRathi/status/2102986585004511319"><img src="https://pbs.twimg.com/amplify_video_thumb/2102986032291729408/img/D7p1sJ5gkBD803tp?format=webp&amp;name=small" alt="Tron 游戏自制预告片" width="100%"></a><br><b><a href="../prompts/launch.md#tron-游戏自制预告片">Tron 游戏自制预告片</a></b><br><sub>Claude Opus 5.5 · @0xRathi · 🔖 1</sub><br>只让它做个 Tron 游戏，它顺手出了 45 秒预告片，还带 3 个对手 AI 和原创配乐。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=everestchris6-399895&amp;lang=zh">纯代码折叠屏发布片，附通用提示词</a></b><br><sub>Claude Opus 5.5 · @everestchris6 · 🔖 2.8k</sub><br>铰链特写、大号参数文字和电池内部画面，拼成一支发布会风格的折叠屏短片，由 Opus 5.5 写代码完成。原帖给出一份可直接填空的需求模板，指定用 GSAP 和 Three.js 实现。</td>
</tr>
</table>

[产品发布与广告全部：151 个案例 + 2 条官方示例 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=launch&lang=zh)

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/story.md#会飞起来的玻璃金箔马赛克">会飞起来的玻璃金箔马赛克</a></b><br><sub>Claude Opus 5.5 · @LCSlates · 🔖 858</sub><br>80 秒方形 WebGL2 短片：玻璃金箔马赛克的瓷片飞起，聚成鱼、仙鹤和星座，再咔嗒归位，声音在浏览器里合成。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=emollick-383837&amp;lang=zh">全代码生成的硬核科幻太空战</a></b><br><sub>Claude Opus 5.6 · @emollick · 🔖 133</sub><br>约 5 分钟、讲究物理的土星太空战短片，由 Opus 5.6 在发帖人指导下用代码完成。原帖另有约 2 分钟让片中角色回来讲制作过程的幕后片，以及约 5 分钟戏内视角的飞船建造纪录片，这段视频里都没有。</td><td width="33%" valign="top"><b><a href="../prompts/story.md#雨站2d-动画分镜短片">《雨站》2D 动画分镜短片</a></b><br><sub>Claude Opus 5.5 · @zhu185178 · 🔖 131</sub><br>30 秒 4K 雨夜站台短片：GPT Image 画原画，超分加深度估计，自写 Python 2.5D 渲染器合成。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=superalesha-970412&amp;lang=zh">小老鼠穿过湖上大雾寻找爷爷</a></b><br><sub>Claude Opus 5.5 · @superalesha · 🔖 36</sub><br>一部 6 分半的动画短片，借《雾中的刺猬》的氛围讲全新故事，画风在撕纸、粉笔、薄纸和沙画之间切换。全部画面由 Claude Opus 5.5 写 JavaScript 在画布上绘制，配乐用钢琴采样编成。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1SrSKzGEGw/"><img src="https://i1.hdslb.com/bfs/archive/a1bae6b0a6119c01f5917f50fa2e61834ba06255.jpg@640w.webp" alt="船夫从光标闪烁一路划进黑洞" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1srskzgegw&amp;lang=zh">船夫从光标闪烁一路划进黑洞</a></b><br><sub>Claude Opus 5.6 · @万仞堂 · 🔖 2</sub><br>主题、故事、片名一概不给，Opus 5.6 在 Claude Code 里花 45 分钟一次做完 3 分半短片：光标两闪之间，船夫追着一道光穿过云、草与深海，经刻字石殿和文字星河，最终没入黑洞。画面全靠代码计算，外来图片只有一张 NASA 星图，配乐也自己写。</td><td width="33%" valign="top"><a href="https://x.com/yumaeriel/status/2102930737955520903"><img src="https://pbs.twimg.com/amplify_video_thumb/2102929528351834112/img/oIqmLcssG03ek4Z_?format=webp&amp;name=small" alt="油画笔触短片：藏不住的情绪" width="100%"></a><br><b><a href="../prompts/story.md#油画笔触短片藏不住的情绪">油画笔触短片：藏不住的情绪</a></b><br><sub>Claude Opus 5.5 · @yumaeriel · 🔖 1</sub><br>30 秒 p5.js 短片，逐帧粗笔触油画质感，严格对齐附带的参考视频；深蓝人影体内的橙色情绪之光逐渐溢出。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Avenoxai/status/2135226062032498837"><img src="https://pbs.twimg.com/amplify_video_thumb/2135225323851579392/img/l8briO39y-4Trief?format=webp&amp;name=small" alt="雾夜树林搜救的纪实风短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=avenoxai-498837&amp;lang=zh">雾夜树林搜救的纪实风短片</a></b><br><sub>Claude Opus 5.6 · @Avenoxai · 🔖 1.7k</sub><br>手持晃动的画面跟着穿反光背心的搜救者在起雾的夜林里打手电寻找，最后出现一片刺眼的灯光。作者说用 Claude Opus 5.6、Blender 和 ElevenLabs 制作；仓库显示场景由 Python 在 Blender 里搭建，没用下载的模型和贴图，颗粒、晃动和压缩感也是代码加的。</td><td width="33%" valign="top"><p align="center"><a href="https://www.bilibili.com/video/BV1SFSKz3EcH/"><img src="https://i2.hdslb.com/bfs/archive/513bfec1a7d5eb6959109cb5ce358503827c803b.jpg@640w.webp" alt="《红楼梦》印象短片：从顽石到大观园" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1sfskz3ech&amp;lang=zh">《红楼梦》印象短片：从顽石到大观园</a></b><br><sub>Claude Opus 5.6 · @霜前摘橘 · 🔖 13</sub><br>约十分钟的长版从顽石讲起，经判词册页、落花、窗棂、雪地、花签和大观园夜图，收在一片白茫茫里，另有画面更繁复的 97 秒竖屏版。作者说长版是 Opus 5.6 用 extra 强度在 Claude Code 云端独立一次生成的，竖屏版是后续压缩精修。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1LTUkzEEFR/"><img src="https://i2.hdslb.com/bfs/archive/a1174eeb5f946bb51133d61cc8873ac29639a124.jpg@640w.webp" alt="精卫飞船衔石填黑洞" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1ltukzeefr&amp;lang=zh">精卫飞船衔石填黑洞</a></b><br><sub>Claude Opus 5.6 · @ricky1tan · 🔖 1</sub><br>长颈鸟形飞船掠过旋涡状黑洞投下石子，穿插浑天仪舱内镜头和显示时间膨胀的双时钟，结尾附制作过程。作者说和 Claude（标题标明 Opus 5.6）一起写代码，用 three.js / WebGL：黑洞按广义相对论追踪光线，飞船 5011 个零件都写在代码里，音效由公式合成。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/alexalbert__/status/2135100921264971953"><img src="https://pbs.twimg.com/amplify_video_thumb/2135100249622691840/img/-Zwm7FojHKHNn7dJ?format=webp&amp;name=small" alt="鹈鹕骑车拍成写实短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=alexalbert__-971953&amp;lang=zh">鹈鹕骑车拍成写实短片</a></b><br><sub>Claude Opus 5.6 · @alexalbert__ · 🔖 7.8k</sub><br>逼真的鹈鹕沿海边公路骑车，在湿漉漉的夜街等红灯，看着鸟群飞过满月，最后从码头跃起，和同伴一起飞走。作者说 Opus 4.5 和 Opus 5.6 拿到同一个开放式要求，5.6 在可调用 Blender 等工具的情况下自己编了剧情和配乐。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aicreataro-864070&amp;lang=zh">用日文动态排版讲冰封手记</a></b><br><sub>Claude Opus 5.5 · @aicreataro · 🔖 1.1k</sub><br>黑底上浮现竖排的白色日文和日期，有的还挂起冰凌，旁白讲的是一本冰封手记的故事。故事和文字动效由 Opus 5.5 用 HTML/Three.js 完成，配音用 Gemini TTS，风声和敲门声用 ffmpeg 合成，全程没用视频生成模型。</td><td width="33%" valign="top"><b><a href="../prompts/story.md#有故事和对白的-2d-动画短片">有故事和对白的 2D 动画短片</a></b><br><sub>Claude Opus 5.5 · @ALSK_ai · 🔖 777</sub><br>60 秒 2D 动画短片，有故事和对白，配乐音效都用代码生成；作者把时长改成 1 分钟、agent 改成 10 个。</td>
</tr>
</table>

[故事与短片 全部 70 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=story&lang=zh)

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=web-anthropic-slowmo&amp;lang=zh">模拟慢动作：气球、牛奶、火柴、爆米花</a></b><br><sub>Claude Opus 5.6 · @Anthropic</sub><br>极慢镜头依次呈现：针尖刺破水气球后水团短暂保持原形，牛奶溅起皇冠状水花，火柴头燃起，玉米粒爆开。Anthropic 称 Opus 5.6 编写了这些物理模拟，并用三维软件做出视频。</td><td width="33%" valign="top"><a href="https://x.com/ARTiV3RSE/status/2135237883074101551"><img src="https://pbs.twimg.com/amplify_video_thumb/2135237829823221760/img/LM8gNZGs-YMwecat?format=webp&amp;name=small" alt="行车记录仪里逼近的龙卷风" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=artiv3rse-101551&amp;lang=zh">行车记录仪里逼近的龙卷风</a></b><br><sub>Claude Opus 5.6 · @ARTiV3RSE · 🔖 366</sub><br>透过沾满雨点的挡风玻璃，公路旁的龙卷风越来越大，车流停下、雨刷摆动、车速归零，碎屑逐渐盖满画面。发帖人称这是 Opus 5.6 在 Blender 里一次生成的结果。</td><td width="33%" valign="top"><a href="https://x.com/camperaigg/status/2135112396972949754"><img src="https://pbs.twimg.com/amplify_video_thumb/2135111868490641408/img/8Dye_6ykBIGxuI7-?format=webp&amp;name=small" alt="猎隼第一视角俯冲扑兔" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=camperaigg-949754&amp;lang=zh">猎隼第一视角俯冲扑兔</a></b><br><sub>Claude Opus 5.6 · @camperaigg · 🔖 255</sub><br>第一视角掠过秋天的山丘和树林，俯冲而下，利爪扑向金色草地里的野兔。由 Claude Opus 5.6 用纯 Three.js 写成，作者称花了 44 分钟、13 美元，一次成功。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=lniPZULTSPk"><img src="https://i.ytimg.com/vi/lniPZULTSPk/maxresdefault.jpg" alt="满月下的原创动画对决" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-lnipzultspk&amp;lang=zh">满月下的原创动画对决</a></b><br><sub>Claude Opus 5.6 · @VEXANTHOR</sub><br>蓝衣白发与红衣刺猬头两位原创角色在屋顶、纸门后和镜面水面上交手，最后收在水墨风定格。作者说每一帧画面、音效和音乐都由 Opus 5.6 写代码生成，没有用视频生成器或采样素材。</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=Yr4Vu5DD9xc"><img src="https://i.ytimg.com/vi/Yr4Vu5DD9xc/maxresdefault.jpg" alt="可环绕、可慢放倒放的导弹弹幕" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-yr4vu5dd9xc&amp;lang=zh">可环绕、可慢放倒放的导弹弹幕</a></b><br><sub>Claude Opus 5.6 · @Naoya Shirai Atu</sub><br>云海上空的战机被几百条盘旋的导弹尾迹和爆炸包围，观众可以绕着看、放慢或倒放。作者说由 Claude Opus 5.6 用 three.js 制作，预先算好 632 枚导弹的轨迹和约 34 万个烟雾粒子，有写实和赛璐珞两种画风，并提供在线演示。</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/ClaudeCode/comments/1yqtzla/i_asked_opus_56_for_a_cab_chase_at_night_and_it/"><img src="https://external-preview.redd.it/i-asked-opus-5-6-for-a-cab-chase-at-night-and-it-made-this-v0-cW4ybGgzaWw4MjlpMRPcL0t1i9TxjgBW99KELeycjLQTcPOVYGBojHFyWiYE.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=23cf737812f0e674e30d802b561c01b3bcecf6d9" alt="雨夜霓虹城里的飞行出租车追逐" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ezjones2k-1yqtzla&amp;lang=zh">雨夜霓虹城里的飞行出租车追逐</a></b><br><sub>Claude Opus 5.6 · u/ezjones2k</sub><br>雨夜里，黄色飞行出租车在霓虹高楼和车流之间俯冲，警车紧追不舍，镜头不断换角度跟拍。发帖人说只要了一段夜间出租车追逐，Opus 5.6 纯代码就做了出来，没有借助其他软件。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/camperaigg/status/2131755197949186246"><img src="https://pbs.twimg.com/amplify_video_thumb/2131753337137807360/img/l8hVU8gEv_dEIyVR?format=webp&amp;name=small" alt="第一视角跟着北极狼群躲雪崩" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=camperaigg-186246&amp;lang=zh">第一视角跟着北极狼群躲雪崩</a></b><br><sub>Claude Opus 5.6 · @camperaigg · 🔖 1.1k</sub><br>一段首尾相接的狼视角长镜头：从冰封森林冲进驯鹿群的狂奔，撞上雪崩，再在冰晕下长嚎。作者称用的是当时还没发布的 Claude Opus 5.6（选的是 5.5，被换成了新版），用 three.js 写成，源码已公开。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/twoclipping/status/2103273003555402193"><img src="https://pbs.twimg.com/amplify_video_thumb/2103272964967804928/img/DTuQzS4NOGKMbTDA?format=webp&amp;name=small" alt="单个形状变形的 UI 动效循环" width="100%"></a><br><b><a href="../prompts/showreel.md#单个形状变形的-ui-动效循环">单个形状变形的 UI 动效循环</a></b><br><sub>Claude Opus 5.5 · @twoclipping · 🔖 21.3k</sub><br>同一个形状踩着 120 BPM 变成按钮、播放器、滑块、图表等，首尾无缝循环的方形 UI 动效。</td><td width="33%" valign="top"><a href="https://x.com/AmirMushich/status/2135153900714160129"><img src="https://pbs.twimg.com/amplify_video_thumb/2135151665858723840/img/Zmrk8x1FKrvx4aX6?format=webp&amp;name=small" alt="捏海绵弹小球，带动文字变形" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=amirmushich-160129&amp;lang=zh">捏海绵弹小球，带动文字变形</a></b><br><sub>Claude Opus 5.6 · @AmirMushich · 🔖 1.8k</sub><br>画面一边是捏海绵、弹小球的实拍，另一边是跟着同步变形的大字，还能在自制面板里调参数。作者指导 Opus 5.6 完成，思路来自经典动画法则。</td><td width="33%" valign="top"><a href="https://x.com/op7418/status/2104085484347818226"><img src="https://pbs.twimg.com/amplify_video_thumb/2104085291439144961/img/iAeJM8TyuCSzDBKb?format=webp&amp;name=small" alt="手游高光时刻动效模板" width="100%"></a><br><b><a href="../prompts/showreel.md#手游高光时刻动效模板">手游高光时刻动效模板</a></b><br><sub>Claude Opus 5.5 · @op7418 · 🔖 1.6k</sub><br>手游「高光时刻」动效模板，如开宝箱、段位晋升：Three.js 卡通 3D 主体、五段式演出、GSAP 编排。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/nayuengin/status/2135157348918603994"><img src="https://pbs.twimg.com/amplify_video_thumb/2135157181825851392/img/CbgKPy38VpuLTjJM?format=webp&amp;name=small" alt="纯代码短片：公式长成星球和蒲公英" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nayuengin-603994&amp;lang=zh">纯代码短片：公式长成星球和蒲公英</a></b><br><sub>Claude Opus 5.6 · @nayuengin · 🔖 298</sub><br>作者让它只靠代码做支让人大吃一惊的短片当见面礼，生图和 AI 配乐都不许用。Opus 5.6 max 交出 160 秒成片：角落打出公式，画面长出星球和蒲公英，源代码也会铺满全屏，日文提示词全文在帖里。</td><td width="33%" valign="top"><b><a href="../prompts/showreel.md#冲出画框的海报">冲出画框的海报</a></b><br><sub>Claude Opus 5.5 · @pankajkumar_dev · 🔖 19</sub><br>30 秒动效短片，一张海报冲出自己的画框，有镜头运动，配乐由模型自己作曲并踩点。</td><td width="33%" valign="top"><a href="https://x.com/RezAIT00/status/2135190955145728363"><img src="https://pbs.twimg.com/amplify_video_thumb/2135190391754289152/img/Sib7UTJLYpjTZGyH?format=webp&amp;name=small" alt="一匹边跑边换画风的马" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rezait00-728363&amp;lang=zh">一匹边跑边换画风的马</a></b><br><sub>Claude Opus 5.6 · @RezAIT00 · 🔖 8</sub><br>一匹马不停奔跑，从写实的夕阳浅滩跑进铅笔速写本、日漫草地、桌上的折纸和像素世界，最后化成发光粒子回到水面。作者说这是 Claude Opus 5.6 纯用代码做的，没用 Blender 和视频模型，动用 8 个代理花了大约一小时。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/heyiamnick/status/2109174851412119558"><img src="https://pbs.twimg.com/amplify_video_thumb/2109174003533553665/img/Wcxt5v7Fkcl5C6cP?format=webp&amp;name=small" alt="一根铅笔线升级成蓝图和全息光线" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=heyiamnick-119558&amp;lang=zh">一根铅笔线升级成蓝图和全息光线</a></b><br><sub>Claude Opus 5.5 · @heyiamnick · 🔖 54</sub><br>30 秒循环动效作品集，把 Claude 当动效设计师来介绍：一根线从米色纸面走到蓝图，再走到黑底青色光线，全程不离开画面。作者公开了发给 Claude Opus 5.5 的完整创意说明。</td><td width="33%" valign="top"><a href="https://x.com/samuel_spitz/status/2103544855276503053"><img src="https://pbs.twimg.com/amplify_video_thumb/2103539685092151296/img/yzD9s1r5Jd0p0Rdi?format=webp&amp;name=small" alt="作品集压轴动效短片" width="100%"></a><br><b><a href="../prompts/showreel.md#作品集压轴动效短片">作品集压轴动效短片</a></b><br><sub>Claude Opus 5.5 · @samuel_spitz · 🔖 14</sub><br>Opus 5.5 为自己做的 15 秒精彩集锦，提示词是爆火作品集提示词的改写版。</td><td width="33%" valign="top"><b><a href="../prompts/showreel.md#带-3d-段落和自制配乐的作品集">带 3D 段落和自制配乐的作品集</a></b><br><sub>Claude Opus 5.5 · @shneural · 🔖 6.5k</sub><br>同一句作品集提示词，max 档；Opus 自己加了一段 Blender 3D，还写了 128 BPM 配乐。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/uxmiles/status/2104618175803609305"><img src="https://pbs.twimg.com/amplify_video_thumb/2104617675125096449/img/A0FMnJHSH2lb-61q?format=webp&amp;name=small" alt="橙色圆点串起的动效设计自荐片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=uxmiles-609305&amp;lang=zh">橙色圆点串起的动效设计自荐片</a></b><br><sub>Claude Opus 5.5 · @uxmiles · 🔖 4.7k</sub><br>15 秒动态图形：一颗橙色圆点在大号黑字间弹跳穿梭，最后定格出“Opus 5.5，动效设计师”。发帖的设计工作室创始人说只用了三轮提示。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=vincentwei93-604116&amp;lang=zh">纯代码做出的十五种动画风格合集</a></b><br><sub>Claude Opus 5.5 · @VincentWei93 · 🔖 3.1k</sub><br>三分钟合集展示十五种可商用水准的风格，扁平矢量、赛博朋克雷达界面、像素游戏都有，画面、配乐和音效全由 Opus 5.5 写代码生成。</td><td width="33%" valign="top"><a href="https://x.com/twoclipping/status/2104674464868762046"><img src="https://pbs.twimg.com/amplify_video_thumb/2104672991703433216/img/bH3z6pQ-9dOuDQ-E?format=webp&amp;name=small" alt="一镜到底的方形界面变形循环" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=twoclipping-762046&amp;lang=zh">一镜到底的方形界面变形循环</a></b><br><sub>Claude Opus 5.5 · @twoclipping · 🔖 1k</sub><br>Claude Opus 5.5 用代码渲染的 22 秒方形动效：输入框里的一句提问接连变形成音乐播放器等界面，中间没有一次剪辑。原帖附有可套用到自家产品的提示词。</td>
</tr>
</table>

[动效设计与作品集全部：73 个案例 + 3 条官方示例 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=showreel&lang=zh)

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=deedydas-407965&amp;lang=zh">七分钟动画带你读懂 SQLite 源码</a></b><br><sub>Claude Opus 5.5 · @deedydas · 🔖 2k</sub><br>从 SQLite 是干什么的讲起，经过代码地图、一条查询的全过程、核心抽象，一直讲到带连接顺序优化的真实执行轨迹。整支片子由 Opus 5.5 生成，旁白用 Gemini 3.8 TTS。</td><td width="33%" valign="top"><a href="https://x.com/claudeai/status/2135097194029949001"><img src="https://pbs.twimg.com/amplify_video_thumb/2135085877286113280/img/fqT8jkktIHh0ou78?format=webp&amp;name=small" alt="一镜从红杉林钻到原子再拉回来" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=claudeai-949001&amp;lang=zh">一镜从红杉林钻到原子再拉回来</a></b><br><sub>Claude Opus 5.6 · @claudeai · 🔖 1.9k</sub><br>Anthropic 官方演示：Opus 5.6 用代码做出 98 秒不间断缩放，从红杉林上空出发，约三分之二处钻到单个原子，再一路拉回整片森林，角落的比例尺实时标出当前尺度。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=voxyz_ai-345550&amp;lang=zh">可拖动黑洞的引力透镜互动实验室</a></b><br><sub>Claude Opus 5.5 · @Voxyz_ai · 🔖 507</sub><br>一个 3D 互动实验室：拖动黑洞，背后的星系会弯成弧线，对齐时合成完整的环，画面配有光路讲解。Opus 5.5 先凭一条提示词做出初版，趁作者睡觉又打磨三轮，全程约 5.5 小时，按 API 价约 90 美元。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/emollick/status/2103688362960019567"><img src="https://pbs.twimg.com/amplify_video_thumb/2103687838420131840/img/HC_R1rLMlIn0SvvN?format=webp&amp;name=small" alt="九种画风讲递归" width="100%"></a><br><b><a href="../prompts/explainer.md#九种画风讲递归">九种画风讲递归</a></b><br><sub>Claude Opus 5.5 · @emollick · 🔖 292</sub><br>75 秒自我指涉的递归讲解，画风切换九次；画面用 React 和 SVG 绘制，音乐音效用 Python 合成。</td><td width="33%" valign="top"><a href="https://x.com/cagrimbakirci/status/2104011756397842869"><img src="https://pbs.twimg.com/amplify_video_thumb/2104011341828653056/img/fDa-GO0j9bNAUv4x?format=webp&amp;name=small" alt="眼睛进化史，视网膜画面是算出来的" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=cagrimbakirci-842869&amp;lang=zh">眼睛进化史，视网膜画面是算出来的</a></b><br><sub>Claude Opus 5.5 · @cagrimbakirci · 🔖 50</sub><br>从感光点到杯状眼、针孔眼、晶状体眼再到相机型眼，旁边同步显示每个阶段能看到什么，结尾指出寒武纪长到够这只眼睛进化 146 次。作者称 Opus 5.5 一次做成，视网膜图像全是算出来的。</td><td width="33%" valign="top"><a href="https://x.com/VictorTaelin/status/2103299766473875778"><img src="https://pbs.twimg.com/amplify_video_thumb/2103299369931821056/img/PtRFNzOdkGpwO0c_?format=webp&amp;name=small" alt="从房间一路钻到夸克的代码动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=victortaelin-875778&amp;lang=zh">从房间一路钻到夸克的代码动画</a></b><br><sub>Claude Opus 5.5 · @VictorTaelin · 🔖 382</sub><br>Claude Opus 5.5 用 HTML 加 three.js 写成：从房间钻进 MacBook，穿过 M4 芯片和原子，一直到夸克。这是此前 Fable 版本的升级，作者说一次成型，提示词链接放在回复里。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=egeberkina-949521&amp;lang=zh">交互地层沙盘演示地震怎么发生</a></b><br><sub>Claude Opus 5.5 · @egeberkina · 🔖 20</sub><br>Opus 5.5 把 60 秒地震科普做成了一个仿佛在实时推演的沙盘：板块沿断层卡住、应力累积、突然滑动，地震波向外扩散，地震仪跟着抖。完整提示词在原帖。</td><td width="33%" valign="top"><p align="center"><a href="https://www.bilibili.com/video/BV1CAH16WEW3/"><img src="https://i1.hdslb.com/bfs/archive/e856a3d7b07a0b7560ca55fff8e90b4a8c08150e.jpg@640w.webp" alt="AI 当场编瞎话，红笔逮个正着" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1cah16wew3&amp;lang=zh">AI 当场编瞎话，红笔逮个正着</a></b><br><sub>Claude Opus 5.5 · @iamroody · 🔖 489</sub><br>铅笔手绘风科普 AI 为什么会编造：Claude 在片里当场瞎说，红笔逐个圈出来。分镜和代码都是 Claude Opus 5.5 写的，画面用 Python 画，声音用 numpy 合成。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=emollick-699390&amp;lang=zh">黄铜齿轮语言模型现身说法</a></b><br><sub>Claude Opus 5.6 · @emollick · 🔖 2.4k</sub><br>3D 长片带你参观一台房间大小、由黄铜片、滑轮和转轮组成的机器，它能回答茶烫不烫，沿途标出词元、注意力和训练过程。作者说 Claude Opus 5.6 做出并训练了这个小模型，这部 12 分钟的片子也由它写稿、做动画、配乐，全靠代码，旁白用 ElevenLabs 朗读。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/claudeai/status/2135145210166251836"><img src="https://pbs.twimg.com/amplify_video_thumb/2135140847578497024/img/kmFigpKrCvaNOcan?format=webp&amp;name=small" alt="拆解机械表看清机芯" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=claudeai-251836&amp;lang=zh">拆解机械表看清机芯</a></b><br><sub>Claude Opus 5.6 · @claudeai · 🔖 57</sub><br>绿色绒垫上的写实机械表走动，拆成表壳、夹板、齿轮和发条，又装回原状，并特写摆轮和红宝石轴承。Anthropic 的 Claude 官方账号称这是用 Opus 5.6 做的三维作品，用来展示零件如何协同工作。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1AiUyzMEpF/"><img src="https://i1.hdslb.com/bfs/archive/a6dd398b14b9c14e0cba6e631e9a67661c8ac971.png@640w.webp" alt="从宇宙网一路放大到夸克" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1aiuyzmepf&amp;lang=zh">从宇宙网一路放大到夸克</a></b><br><sub>Claude Opus 5.6 · @在学ai的芯芯 · 🔖 3</sub><br>镜头不停往里钻，从宇宙纤维结构到银河、地球、雪花、冰晶格，再到原子核和粒子，每层都挂比例尺，最后一口气拉回太空。作者说每一帧都是 Claude Opus 5.6 编写的着色器在网页里算出来的，接的是 NASA 和地形公开数据，没碰图像和视频生成模型。</td><td width="33%" valign="top"><a href="https://x.com/konstantinsaifo/status/2104094723887501736"><img src="https://pbs.twimg.com/amplify_video_thumb/2104094523999563776/img/8GpsNkqJCzLpDPuq?format=webp&amp;name=small" alt="可剖开调节的猛禽火箭发动机模型" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=konstantinsaifo-501736&amp;lang=zh">可剖开调节的猛禽火箭发动机模型</a></b><br><sub>Claude Opus 5.5 · @konstantinsaifo · 🔖 5.1k</sub><br>作者让 Opus 5.5 讲清火箭发动机原理，它做出一个网页版猛禽 3 模型：能剖开，能跟着氧和甲烷的流向看两套涡轮泵，还能调推力观察尾焰里的马赫环。视频就是这个页面的演示。</td>
</tr>
</table>

[科普与讲解全部：59 个案例 + 3 条官方示例 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=explainer&lang=zh)

### 📜 历史与纪录

<table>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/history.md#奥斯特里茨战役-5-分钟电影">奥斯特里茨战役 5 分钟电影</a></b><br><sub>Claude Opus 5.5 · @WinterArc2125 · 🔖 1.6k</sub><br>用代码渲染的 5 分钟奥斯特里茨战役电影，地形来自真实卫星数据，日出位置按史实，配乐和旁白也是它自己做的。</td><td width="33%" valign="top"><a href="https://x.com/alexalbert__/status/2102466523164274839"><img src="https://pbs.twimg.com/amplify_video_thumb/2102465460545675264/img/ILlgAuA7ctODSBai?format=webp&amp;name=small" alt="1906 年旧金山市场街复原" width="100%"></a><br><b><a href="../prompts/history.md#1906-年旧金山市场街复原">1906 年旧金山市场街复原</a></b><br><sub>Claude Opus 5.5 · @alexalbert__ · 🔖 433</sub><br>用 Blender Python 按保险地图、老影片和旧照片复原 1906 年地震前的旧金山市场街，沿街推进 10 秒。</td><td width="33%" valign="top"><b><a href="../prompts/history.md#沙画动画讲美国-250-年">沙画动画讲美国 250 年</a></b><br><sub>Claude Opus 5.5 · @Michaelzsguo · 🔖 367</sub><br>2 分钟沙画动画讲美国 250 年历史，带配乐音效，纯代码生成，没用 Blender 或 Three.js。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ishuagra02/status/2125345032697999523"><img src="https://pbs.twimg.com/amplify_video_thumb/2125339691155390464/img/xrZ2wet6OhXfQ_K2?format=webp&amp;name=small" alt="一根红白线串起各地民间艺术" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ishuagra02-999523&amp;lang=zh">一根红白线串起各地民间艺术</a></b><br><sub>Claude Opus 5.6 · @ishuagra02 · 🔖 107</sub><br>一根红白相间的线从古希腊瓶画风的织布人，穿到极光下的因纽特翻绳游戏，再到手印和舞者围成的圆环，讲人类各地的文化。作者认为自己在发布前被灰度分到了 Opus 5.6，估算 API 费用约 112 美元。</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=4MXhYaKyyTU"><img src="https://i.ytimg.com/vi/4MXhYaKyyTU/maxresdefault.jpg" alt="应县木塔拆成几万个构件再装回去" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-4mxhyakyytu&amp;lang=zh">应县木塔拆成几万个构件再装回去</a></b><br><sub>Claude Opus 5.6 · @everfly不乱说</sub><br>先近看风铎、金身佛像和层层叠叠的斗拱，再看整座塔分解成五万多个构件、重新合拢，最后在暮色里亮灯。作者说由 Claude Code 里的 Claude Opus 5.6 写代码、在 Blender 中建模渲染，依据公开的测绘资料，没有实拍和视频模型，榫卯声音跟着构件动作同步。</td><td width="33%" valign="top"><a href="https://x.com/camperaigg/status/2132842466051244049"><img src="https://pbs.twimg.com/amplify_video_thumb/2132838113181638656/img/lyxTLRKDm0qJnknN?format=webp&amp;name=small" alt="从原始人到 AI 接管的文明史" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=camperaigg-244049&amp;lang=zh">从原始人到 AI 接管的文明史</a></b><br><sub>Claude Opus 5.6 · @camperaigg · 🔖 1.2k</sub><br>一分钟影像时间线，从草原上的原始人类走到工业时代街区，再到火箭群升空、AI 取代人类。作者称 Opus 5.6 纯用 three.js 制作，耗时 122 分钟、花费 23 美元。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/history.md#中华文明史史诗编年片">《中华文明史》史诗编年片</a></b><br><sub>Claude Opus 5.5 · @dotey · 🔖 251</sub><br>3 分半的中华文明编年片，宣纸白描与玄底泥金两种画风交替，五声调式配乐的 BPM 随朝代加快。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yanhua1010-680363&amp;lang=zh">大字时间轴串起中国古今发现</a></b><br><sub>Claude Opus 5.5 · @yanhua1010 · 🔖 232</sub><br>从光沿直线传播、1405 年的船队一直讲到发现脉冲星，大字标题配线描图沿时间轴推进。由 Claude Opus 5.5 用 HyperFrames、three.js 和 ffmpeg 做成。</td><td width="33%" valign="top"><a href="https://x.com/songkeys/status/2102743212922384673"><img src="https://pbs.twimg.com/amplify_video_thumb/2102741054378360832/img/ItsKEXtZ75UNOn3v?format=webp&amp;name=small" alt="从人类诞生到 Opus 5.5" width="100%"></a><br><b><a href="../prompts/history.md#从人类诞生到-opus-55">从人类诞生到 Opus 5.5</a></b><br><sub>Claude Opus 5.5 · @songkeys · 🔖 216</sub><br>108 秒折纸涂鸦动画，从人类诞生讲到孵出 AI 和 Opus 5.5，几乎无字，纯 JavaScript 实现。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/history.md#3-分钟看-83-年-ai-史">3 分钟看 83 年 AI 史</a></b><br><sub>Claude Opus 5.5 · @kloss_xyz · 🔖 128</sub><br>一句话提示词做出的 2 分 52 秒 AI 简史，调研、脚本和全部 5160 帧都出自 Claude，用真实录音。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fornyapayzeka-007331&amp;lang=zh">纳芙蒂蒂胸像：从眼睛到全貌</a></b><br><sub>Claude Opus 5.6 · @FornYapayZeka · 🔖 114</sub><br>博物馆展陈风格的短片，从一只眼睛的微距拉到黑底上的纳芙蒂蒂胸像全貌。场景由 Claude Opus 5.6 在 Blender 里搭建，作者说搭了一个多小时，最后租 GPU 渲完。</td><td width="33%" valign="top"><a href="https://x.com/servasyy_ai/status/2135215369724055619"><img src="https://pbs.twimg.com/amplify_video_thumb/2135215231467208704/img/Vf2bq_2Djk0bjWtz?format=webp&amp;name=small" alt="金光一扫，罗马废墟变回盛世" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=servasyy_ai-055619&amp;lang=zh">金光一扫，罗马废墟变回盛世</a></b><br><sub>Claude Opus 5.6 · @servasyy_ai · 🔖 24</sub><br>20 秒 1080p 飞越斗兽场和罗马广场，一道金光扫过，残垣复原成帝国盛期。Opus 5.6（高思考档）写了 3698 行 Python 驱动 Blender，36 套程序化材质、零外部素材；连同 6 轮自查返工和 Colab L4 上约 1.5 小时的渲染，一共 3 小时 50 分。</td>
</tr>
</table>

[历史与纪录 全部 33 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=history&lang=zh)

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=anabology-491441&amp;lang=zh">代码做的五分钟档案风歌词 MV</a></b><br><sub>Claude Opus 5.5 · @anabology · 🔖 13.9k</sub><br>一支五分钟 MV，歌曲出自 Suno：同一位女主角贯穿始终，上面叠着信息面板、印章标签和超大歌词字。作者给了 Opus 5.5 别人写的提示词、Midjourney 和一张情绪板，约 12 小时后拿到成片。</td><td width="33%" valign="top"><a href="https://x.com/donaldjewkes/status/2102801274173587569"><img src="https://pbs.twimg.com/amplify_video_thumb/2102799458031534086/img/GBhRZ7O3fCXn59dk?format=webp&amp;name=small" alt="Claude Pop 新版 MV" width="100%"></a><br><b><a href="../prompts/music.md#claude-pop-新版-mv">Claude Pop 新版 MV</a></b><br><sub>Claude Opus 5.5 · @donaldjewkes · 🔖 12.1k</sub><br>《Claude Pop》2.5 分钟新 MV：Seedance 打底，ElevenLabs 做音效，JS 画歌词动画。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV186pc65E68/"><img src="https://i0.hdslb.com/bfs/archive/61a99938cf361c2cdb17e499f236d2edb9f5a6d3.jpg@640w.webp" alt="纯代码 MV：聊天窗里的 Claude" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv186pc65e68&amp;lang=zh">纯代码 MV：聊天窗里的 Claude</a></b><br><sub>Claude Opus 5.5 · @真寻Mahiro · 🔖 60.8k</sub><br>Mili《world.execute(me);》的非官方同人 MV，想象一个只活在聊天界面里的角色。13,017 帧 4K60 画面全由 Claude Code（Opus 5.5）写代码绘制，走 Canvas 2D 与 WebGL，人物剪影用 ChatGPT 生图。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kloss_xyz-431360&amp;lang=zh">随鼓点脉动的磁流体之眼</a></b><br><sub>Claude Opus 5.5 · @kloss_xyz · 🔖 669</sub><br>Opus 5.5 拿着 Suno 和 Blender 干了约三个半小时，交出 20 秒短片：歌曲频谱刻成岩浆峡谷当地面，瞳孔随每一下底鼓放大，作者一个关键帧都没动。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV16RSPzREDV/"><img src="https://i1.hdslb.com/bfs/archive/fe282bc9d9918cfdb4fe5b530ef674801cfdd02e.jpg@640w.webp" alt="邮票版画风的飞马 MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv16rspzredv&amp;lang=zh">邮票版画风的飞马 MV</a></b><br><sub>Claude Opus 5.6 · @イチガンテイシン · 🔖 119</sub><br>细密版画线条画出的马在金色圆章上扬蹄，掠过星空和层层等高线，经过窗边的猫，还弹出老式电脑对话框，整体像太阳系邮政发行的邮票。上传者说全片由 Claude Opus 5.6 一次做成、用代码绘制，配乐是别人用 Suno 做的歌，马的模型为 CC BY 授权，海岸线来自公开数据。</td><td width="33%" valign="top"><a href="https://x.com/DavidShulmanFL/status/2103336310089842921"><img src="https://pbs.twimg.com/amplify_video_thumb/2103336274031484928/img/WLYweRTsoz7b_hsF?format=webp&amp;name=small" alt="彼得·加布里埃尔风 MV" width="100%"></a><br><b><a href="../prompts/music.md#彼得加布里埃尔风-mv">彼得·加布里埃尔风 MV</a></b><br><sub>Claude Opus 5.5 · @DavidShulmanFL · 🔖 4</sub><br>60 秒音乐 MV，仿彼得·加布里埃尔《Sledgehammer》的风格，换上现代元素，歌也自己写。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1SgaY64EG5/"><img src="https://i2.hdslb.com/bfs/archive/0a2b3e321c1f6535f7898b70c169203843ef6c9b.jpg@640w.webp" alt="用数理图形画出整首歌的代码 MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1sgay64eg5&amp;lang=zh">用数理图形画出整首歌的代码 MV</a></b><br><sub>Claude Opus 5.5 · @穆阿蒂布 · 🔖 23.3k</sub><br>为 Mili《world.execute(me);》做的非官方 MV，歌词化成一组组真实图形：《几何原本》图版、沙粒振动花纹、长成树的 fork 炸弹。13,015 帧全部由 Claude Opus 5.5 编写的 Three.js/WebGL2 程序逐帧算出，Fable 5.1 做终版修订，没用图像或视频模型。</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=k_KzWBDkSM8"><img src="https://i.ytimg.com/vi/k_KzWBDkSM8/maxresdefault.jpg" alt="AI 芯片不干正事，办起了婚礼" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-k_kzwbdksm8&amp;lang=zh">AI 芯片不干正事，办起了婚礼</a></b><br><sub>Claude Opus 5.6 · @Automated Artist</sub><br>机箱内部布置成教堂，一排排披蕾丝的芯片成婚、哄宝宝、不停庆祝，测试灯一直亮红，直到有人打起开关的主意。片尾署名里点子是作者的，歌词、构思、导演和 Blender 画面归 Claude Opus 5.6，音乐来自 Suno。</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=S2xg94SWxF0"><img src="https://i.ytimg.com/vi/S2xg94SWxF0/maxresdefault.jpg" alt="雪花卡农：纯代码圣诞 MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-s2xg94swxf0&amp;lang=zh">雪花卡农：纯代码圣诞 MV</a></b><br><sub>Claude Opus 5.6 · @Hao Dong Yuan</sub><br>两片不断生长的冰晶飘过彩色玻璃窗、暖黄的圣诞客厅和双塔下的雪中广场，又出现两颗玻璃水珠，最后定格在曲名。歌曲《冬日卡农》是作者原创；作者说画面由 Claude Opus 5.6（Max + Ultracode）自行设计，跑了十多个小时，没有用生图或生视频模型。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.bilibili.com/video/BV1kVCyzWEAd/"><img src="https://i2.hdslb.com/bfs/archive/38e7a34312c9ae7cac8384977b141a84914c3ef8.jpg@640w.webp" alt="同一提示词，两大模型比拼歌词动画" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1kvcyzwead&amp;lang=zh">同一提示词，两大模型比拼歌词动画</a></b><br><sub>Claude Opus 5.5 · @永夜温柔-音符直播 · 🔖 31.4k</sub><br>上下分屏对比：两个模型拿到一样的指令，Claude Opus 5.5 在上、GPT-6.3 Astra 在下，各自为《勾指起誓》做一版宣纸水墨风歌词动画。</td><td width="33%" valign="top"><b><a href="../prompts/music.md#90-年代-demoscene">90 年代 demoscene</a></b><br><sub>Claude Opus 5.5 · @gandamu_ml · 🔖 352</sub><br>C/C++ 加 OpenGL 实时渲染的 90 年代 demoscene，约 6 分钟，特效卡着作者给的 S3M 配乐。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/itnavi2022/status/2103416250743574988"><img src="https://pbs.twimg.com/amplify_video_thumb/2103416203654127616/img/MIjzjhsPmfOWF_3K?format=webp&amp;name=small" alt="15 秒动态文字 MV" width="52%"></a></p><b><a href="../prompts/music.md#15-秒动态文字-mv">15 秒动态文字 MV</a></b><br><sub>Claude Opus 5.5 · @itnavi2022 · 🔖 229</sub><br>15 秒动态文字 MV，文字随音乐起舞，全程只用 Opus 5.5。</td>
</tr>
</table>

[MV 与歌词动画全部：28 个案例 + 1 条官方示例 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=music&lang=zh)

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/anmoltukrel/status/2135147978532737435"><img src="https://pbs.twimg.com/amplify_video_thumb/2135131839073280000/img/sGPVVIlaWjJhkxY3?format=webp&amp;name=small" alt="骑车穿越纯代码复刻的曼哈顿" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=anmoltukrel-737435&amp;lang=zh">骑车穿越纯代码复刻的曼哈顿</a></b><br><sub>Claude Opus 5.6 · @anmoltukrel · 🔖 5.6k</sub><br>主角解锁共享单车，穿过褐石公寓和停满车的街道，远处是帝国大厦。这座能在浏览器里骑行探索的曼哈顿，由一百多个 Opus 5.6 智能体协作写代码搭成。</td><td width="33%" valign="top"><a href="https://x.com/arafune/status/2118582485412131107"><img src="https://pbs.twimg.com/amplify_video_thumb/2118581705036763136/img/YsItHCUsJ1DUurwr?format=webp&amp;name=small" alt="Claude 在 Blender 里搭出黄昏站台" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=arafune-131107&amp;lang=zh">Claude 在 Blender 里搭出黄昏站台</a></b><br><sub>Claude Opus 5.5 · @arafune · 🔖 4.6k</sub><br>先是夕阳下泛着暖光的日本车站月台，接着露出同一场景的白模。模型几乎全由 Claude Opus 5.5 在 Blender 里搭建，材质多为程序化着色器，作者前后花了 6 天逐条提修改意见；文字等少量贴图用 ChatGPT，声音来自 HunyuanVideo-Foley。</td><td width="33%" valign="top"><a href="https://x.com/DaLucasGonzalez/status/2135110849840972190"><img src="https://pbs.twimg.com/amplify_video_thumb/2135109916662616064/img/Arx5z1_bwQWqq6c5?format=webp&amp;name=small" alt="肥皂泡牛顿摆等超现实小场景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dalucasgonzalez-972190&amp;lang=zh">肥皂泡牛顿摆等超现实小场景</a></b><br><sub>Claude Opus 5.6 · @DaLucasGonzalez · 🔖 896</sub><br>几组写实到像实拍的超现实小场景：肥皂泡做的牛顿摆、剪刀剪水龙头的水流、夕阳下悬在鸡蛋上方的叉子。作者让 Opus 5.6 反复改进，写代码加 3D 软件花了 8 到 12 小时。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/studio_yebisu/status/2135191531745382474"><img src="https://pbs.twimg.com/amplify_video_thumb/2135191302245634048/img/Vv7ox29ZCx5jxMbU?format=webp&amp;name=small" alt="用真实地图数据拼出京都四季片头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=studio_yebisu-382474&amp;lang=zh">用真实地图数据拼出京都四季片头</a></b><br><sub>Claude Opus 5.6 · @studio_yebisu · 🔖 834</sub><br>剧集片头风格的京都 3D 巡礼：用国土地理院高程数据和约 47 万栋建筑的地图搭出城市，按方位分配四季，配原创音乐。作者只提了 5 行要求，约 3 个半小时出片，大部分时间花在渲染上。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=axtonliu-621231&amp;lang=zh">宣纸活了：自动画出水墨山水</a></b><br><sub>Claude Opus 5.5 · @AxtonLiu · 🔖 352</sub><br>面对“做件让谁看了都惊叹的事”这种开放题，Opus 5.5 写了个单文件网页：群山、松树、小舟和飞鸟依次落笔，最后自题一首诗并盖章，墨色靠显卡实时流体计算晕开。</td><td width="33%" valign="top"><a href="https://x.com/Jimosax/status/2130502729143587229"><img src="https://pbs.twimg.com/amplify_video_thumb/2130502604547575808/img/pMtiLeGWUMGcrAB5?format=webp&amp;name=small" alt="从一厘米倒到几十公里的多米诺" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jimosax-587229&amp;lang=zh">从一厘米倒到几十公里的多米诺</a></b><br><sub>Claude Opus 5.5 · @Jimosax · 🔖 148</sub><br>骨牌从 1.2 厘米一路倒到几十公里高，Claude 用约 14 小时自己写光线追踪器和降噪器，声音也用代码合成。原帖称是 Opus 5.6（Next），但作者放出的仓库记录为 Opus 5.5，中途还提过三轮修改意见。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/posi_posi8/status/2135301842003427642"><img src="https://pbs.twimg.com/amplify_video_thumb/2135300894195650560/img/HLZagjwmVSTihwOL?format=webp&amp;name=small" alt="林中积水遗迹里的千年钟" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=posi_posi8-427642&amp;lang=zh">林中积水遗迹里的千年钟</a></b><br><sub>Claude Opus 5.6 · @posi_posi8 · 🔖 84</sub><br>镜头掠过雾气森林，进入一座积水的圆形遗迹：水车、刻着年份的齿轮、坠落的碎石和被撞响的梵钟，配着小字日文标题。作者说 Opus 5.6 一次就做成了，没用 Blender 和 Three.js，而是自己写了 C++ 渲染器，树、鸟、尘土、钟声回响和音乐都是生成的。</td><td width="33%" valign="top"><a href="https://x.com/AxtonLiu/status/2103119648271290566"><img src="https://pbs.twimg.com/amplify_video_thumb/2103119572568313856/img/vedd97bTOFX7F0Qg?format=webp&amp;name=small" alt="光线步进渲染的鹈鹕骑车" width="100%"></a><br><b><a href="../prompts/worlds.md#光线步进渲染的鹈鹕骑车">光线步进渲染的鹈鹕骑车</a></b><br><sub>Claude Opus 5.5 · @AxtonLiu · 🔖 63</sub><br>38 秒「鹈鹕骑自行车」短片，Opus 自写 GPU 光线步进渲染器，栈桥、海面、天空和配乐全由代码生成。</td><td width="33%" valign="top"><a href="https://x.com/FornYapayZeka/status/2102888241443795431"><img src="https://pbs.twimg.com/amplify_video_thumb/2102871387123724288/img/VWZ6gVvt5QbO7k5x?format=webp&amp;name=small" alt="实时烟花与发光粒子秀" width="100%"></a><br><b><a href="../prompts/worlds.md#实时烟花与发光粒子秀">实时烟花与发光粒子秀</a></b><br><sub>Claude Opus 5.5 · @FornYapayZeka · 🔖 35</sub><br>纯代码做的 38 秒实时烟花和发光粒子表演，场景、美术方向和可重播的结尾都由 Opus 自己定。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/nateparrott/status/2135101865327301015"><img src="https://pbs.twimg.com/amplify_video_thumb/2135101665288314880/img/qumuyeUWKn0usVOH?format=webp&amp;name=small" alt="会动的微缩纽约地图" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nateparrott-301015&amp;lang=zh">会动的微缩纽约地图</a></b><br><sub>Claude Opus 5.6 · @nateparrott · 🔖 193</sub><br>移轴质感的 3D 纽约地图：街区、大桥和公园清清楚楚，列车沿线路开，船在水面走，还会下雪、入夜亮灯。作者说这是用 Opus 5.6 做的，接了实时交通动态，还附上了试玩链接。</td><td width="33%" valign="top"><a href="https://x.com/dfeinition/status/2135105022929310040"><img src="https://pbs.twimg.com/amplify_video_thumb/2135104727545196544/img/L68k6Gk4ZT_2sG1q?format=webp&amp;name=small" alt="连内部房间都建出来的 61 层大楼" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dfeinition-310040&amp;lang=zh">连内部房间都建出来的 61 层大楼</a></b><br><sub>Claude Opus 5.6 · @dfeinition · 🔖 99</sub><br>黄昏城市上空，高楼拼装成形，再剖开露出餐厅、卧室和管线，字幕报出房间数和零件数。作者是 Anthropic 员工，说让 Opus 5.6 做一座房间齐全的摩天楼，成品有近两百万个零件，用代码加 3D 软件搭成。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1iUSNzUEJR/"><img src="https://i2.hdslb.com/bfs/archive/ec531655730c58c694a03d873bdb5baf47ebd9f0.jpg@640w.webp" alt="大堡礁下潜：珊瑚、海龟和鲸" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1iusnzuejr&amp;lang=zh">大堡礁下潜：珊瑚、海龟和鲸</a></b><br><sub>Claude Opus 5.6 · @我推月中白椰 · 🔖 2</sub><br>镜头从礁盘上空扎进阳光斑驳的海里，掠过密密的珊瑚、一只海龟和翻卷的鱼群，在深蓝处遇见两头鲸。作者说水、珊瑚、鱼群连同声音都是 Opus 5.6 写的网页代码实时算的，没贴图片、没套现成模型，还放出了可供自由探索的网页。</td>
</tr>
</table>

[世界观、3D 与风景全部：73 个案例 + 1 条官方示例 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=worlds&lang=zh)

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/felixrieseberg/status/2135104418165211159"><img src="https://pbs.twimg.com/amplify_video_thumb/2135101026130685952/img/LT-05zBRgQtU6yyU?format=webp&amp;name=small" alt="能开车、开船、开飞机逛的德国小城游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=felixrieseberg-211159&amp;lang=zh">能开车、开船、开飞机逛的德国小城游戏</a></b><br><sub>Claude Opus 5.6 · @felixrieseberg · 🔖 1.9k</sub><br>画面里有游船、摩托车、快艇、碾压小车的巨型卡车、战斗机座舱和滑翔伞，地点是高度还原的德国小城 Mülheim an der Ruhr，结尾是游戏标题。作者说整个游戏在 Claude Code 里用 Claude Opus 5.6 花了几百小时对话做成，地理数据来自州政府开放数据和 OpenStreetMap。</td><td width="33%" valign="top"><a href="https://x.com/dummerspast39/status/2135111025188065743"><img src="https://pbs.twimg.com/amplify_video_thumb/2135110667371773952/img/WBTUbnfLEjafSwAl?format=webp&amp;name=small" alt="不到一小时做出的雨夜霓虹射击游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dummerspast39-065743&amp;lang=zh">不到一小时做出的雨夜霓虹射击游戏</a></b><br><sub>Claude Opus 5.6 · @dummerspast39 · 🔖 386</sub><br>第一人称射击画面穿过雷雨中的霓虹街道、室内和爆炸现场，部分镜头像带时间戳的执法记录仪。作者说由 Claude Opus 5.6 带 20 个子代理用 44 分钟做成，用 Blender 脚本建模（约 216 万个三角面，没下载任何素材和声音），并由机器人自动试玩渲染出这段视频。</td><td width="33%" valign="top"><a href="https://x.com/RezAIT00/status/2135112945306857615"><img src="https://pbs.twimg.com/amplify_video_thumb/2135111637392580609/img/-u2wbd_AZ3oP9B8a?format=webp&amp;name=small" alt="暴风雨钻井平台射击，还能定住雨滴" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rezait00-857615&amp;lang=zh">暴风雨钻井平台射击，还能定住雨滴</a></b><br><sub>Claude Opus 5.6 · @RezAIT00 · 🔖 111</sub><br>玩家以第一人称在暴雨雷电中的海上钻井平台上作战，有爆炸，还有俯视着甲板的巨型敌人。作者说由 Claude Opus 5.6 带 3 个 Opus 5.6 子代理 48 分钟做成；链接的仓库说明它是单个 three.js 网页，美术和声音全部代码生成，有个按键能让风暴定格。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=lnq8hEZriEk"><img src="https://i.ytimg.com/vi/lnq8hEZriEk/maxresdefault.jpg" alt="虫族帝国即时战略游戏预告" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-lnq8hezriek&amp;lang=zh">虫族帝国即时战略游戏预告</a></b><br><sub>Claude Opus 5.6 · @SamG</sub><br>金色林地上，蚂蚁和甲虫大军的电影感特写配上字距拉开的标题卡，宣传一款 2 到 8 人的浏览器战略游戏 INSTAR。作者说只发了一条要求，Claude Opus 5.6 干了约五个半小时把游戏做完，美术和声音都靠代码生成，预告片直接在游戏里拍。</td><td width="33%" valign="top"><a href="https://x.com/mattshumer_/status/2081054356405731740"><img src="https://pbs.twimg.com/amplify_video_thumb/2081053076681621504/img/mbCuk6jrHO7qc0wu?format=webp&amp;name=small" alt="纯代码写出的第一人称射击游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mattshumer_-731740&amp;lang=zh">纯代码写出的第一人称射击游戏</a></b><br><sub>Claude Opus 5 · @mattshumer_ · 🔖 4.4k</sub><br>可以实际玩的第一人称射击游戏：阳光下的集市街道，有持枪视角、小地图和弹药计数。Claude Opus 5 只收到一段提示词，让子 Agent逐项挑刺、反复返工，贴图、模型和声音全由代码生成。</td><td width="33%" valign="top"><a href="https://x.com/Leo_Elory/status/2135137966590984366"><img src="https://pbs.twimg.com/amplify_video_thumb/2135137785073762304/img/qgbRIA9u_T3FBZfU?format=webp&amp;name=small" alt="纯代码写出的巨浪冲浪游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leo_elory-984366&amp;lang=zh">纯代码写出的巨浪冲浪游戏</a></b><br><sub>Claude Opus 5.6 · @Leo_Elory · 🔖 2.9k</sub><br>冲浪手在透光的碧绿巨浪上滑行，水花、山崖和云层一应俱全。Opus 5.6 花约一小时做出这款浏览器游戏，没用任何游戏引擎。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/AmirMushich/status/2116509069477621819"><img src="https://pbs.twimg.com/amplify_video_thumb/2116507953377185792/img/7IPO0A17F2lDnamm?format=webp&amp;name=small" alt="球场、屋顶和石桥的像素小游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=amirmushich-621819&amp;lang=zh">球场、屋顶和石桥的像素小游戏</a></b><br><sub>Claude Opus 5.5 · @AmirMushich · 🔖 2.4k</sub><br>白底上漂着一座座 3D 像素小场景：红土网球场、挂着晾衣绳的屋顶、跨在碧水上的石拱桥。作者用 Claude Opus 5.5 做出这些可以玩的小游戏，源码和在线试玩都公开了。</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/ClaudeAI/comments/1v94nal/people_liked_my_desert_so_heres_a_waterbending/"><img src="https://external-preview.redd.it/ZDI5amdqaTQ1MGdoMaJzpoDG05Ka7gczcR-jHwFjKT5Bu_izuzPSigfIUAHb.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=5ace7f1edbc88053a04a7a3949c452dab60786b6" alt="施法滑雪的角色，雪地实时留下沟痕" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=anyreputation8118-1v94nal&amp;lang=zh">施法滑雪的角色，雪地实时留下沟痕</a></b><br><sub>Claude Opus 5 · u/Any-Reputation8118 · ♥ 5.7k</sub><br>浏览器里的 WebGPU 演示：脚步、水系法术和滑雪都会在雪地上刻出痕迹，再慢慢填平，还有布料和法术光照。Claude Code 用 Opus 5 规划、编写、做性能分析，约 9 小时、400 万 token。</td><td width="33%" valign="top"><a href="https://x.com/Rubzem/status/2104253584737230926"><img src="https://pbs.twimg.com/amplify_video_thumb/2104252929427615744/img/5CzfzkTJGxkXH4WV?format=webp&amp;name=small" alt="可无缝探索数十颗星球的太空游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rubzem-230926&amp;lang=zh">可无缝探索数十颗星球的太空游戏</a></b><br><sub>Claude Opus 5.5 · @Rubzem · 🔖 2.2k</sub><br>太空探索游戏实机：带环巨行星、跃迁飞行和沙漠星球着陆。作者用 Opus 5.5 和 three.js 在 TesanaAI 上做成，称只用一条提示词就生成了八十多颗星球，生态和天气各不相同。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/alexalbert__/status/2135115179168072052"><img src="https://pbs.twimg.com/amplify_video_thumb/2135105535305523200/img/AJ4bSdBQu1zDJvat?format=webp&amp;name=small" alt="纯代码写成的雨战方程式赛车模拟" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=alexalbert__-072052&amp;lang=zh">纯代码写成的雨战方程式赛车模拟</a></b><br><sub>Claude Opus 5.6 · @alexalbert__ · 🔖 1.8k</sub><br>夜间湿滑赛道上，方程式赛车拖出大团水雾，画面在座舱视角和赛道旁之间切换。发帖人称整套模拟由 Opus 5.6 一次写成，全部是代码。</td><td width="33%" valign="top"><a href="https://x.com/axultan/status/2135136532034093296"><img src="https://pbs.twimg.com/amplify_video_thumb/2135136285065093120/img/Wacrssl1XVl1fmAf?format=webp&amp;name=small" alt="霓虹海港城市的游戏级场景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=axultan-093296&amp;lang=zh">霓虹海港城市的游戏级场景</a></b><br><sub>Claude Opus 5.6 · @axultan · 🔖 1k</sub><br>角色扒着电车穿过霓虹街区和夜色海港，整座城市放在一个 Blender 场景里。作者称 Opus 5.6 写代码并统筹、Higgsfield 生成素材、Python 做物理，用时 10 小时、消耗 1.48 亿 token。</td><td width="33%" valign="top"><a href="https://x.com/loktar00/status/2135188099550601454"><img src="https://pbs.twimg.com/amplify_video_thumb/2135187497294401537/img/9hC3VS2G8fG_5F-S?format=webp&amp;name=small" alt="火把照亮、自己会玩的等距地牢" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=loktar00-601454&amp;lang=zh">火把照亮、自己会玩的等距地牢</a></b><br><sub>Claude Opus 5.6 · @loktar00 · 🔖 746</sub><br>等距视角下，披红斗篷的主角在火把照亮的石室里自动探索、拾取、战斗，一路下到首领房间，画面上显示血量和层数。发帖人说这是用 Opus 5.6 跑自己的等距地牢提示词做出的，并在回复里贴出了提示词。</td>
</tr>
</table>

[游戏与角色 全部 46 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=game&lang=zh)

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/DaLucasGonzalez/status/2135111472275448161"><img src="https://pbs.twimg.com/amplify_video_thumb/2135111072919023616/img/jCuhdoyuzJqTUlgE?format=webp&amp;name=small" alt="脑洞版工厂流水线纪录片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dalucasgonzalez-448161&amp;lang=zh">脑洞版工厂流水线纪录片</a></b><br><sub>Claude Opus 5.6 · @DaLucasGonzalez · 🔖 99</sub><br>微距镜头跟着螺丝、牙刷、黑胶唱片等走流水线，走着走着就不对劲，比如一排花盆里长出小伞。作者说自己让 Opus 5.6 给工厂生产类视频加点花样，同一串帖子里的作品都是代码加 3D 软件做的。</td><td width="33%" valign="top"><a href="https://x.com/DaLucasGonzalez/status/2135111919598174253"><img src="https://pbs.twimg.com/amplify_video_thumb/2135111751314165760/img/_RV7icxUJTXPRmeo?format=webp&amp;name=small" alt="液压机从易拉罐压到玻璃泪滴" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dalucasgonzalez-174253&amp;lang=zh">液压机从易拉罐压到玻璃泪滴</a></b><br><sub>Claude Opus 5.6 · @DaLucasGonzalez · 🔖 30</sub><br>写实特写里，液压机依次压皱印花饮料罐、压扁小黄鸭、压爆灯泡、碾烂蜡笔、劈开西瓜，最后把玻璃泪滴压成粉末。作者说需要物理效果时，Opus 5.6 会自己写模拟，这一串作品都是代码加 3D 软件做的。</td><td width="33%" valign="top"><p align="center"><a href="https://simonwillison.net/2026/Dec/21/claude-5-6/"><img src="https://static.simonwillison.net/static/2026/claude-gary.webp" alt="恶搞 AI 流量垃圾的生日短视频" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=web-simonwillison-gary&amp;lang=zh">恶搞 AI 流量垃圾的生日短视频</a></b><br><sub>Claude Opus 5.6 · @Simon Willison</sub><br>竖屏画面戏仿骗流量套路：过生日没人来的哭泣虾、跳动大字幕、假的完播率曲线、西装狮子大佬和下方拼接的跑酷游戏。作者说这是 Claude Opus 5.6 最高档花约 50 分钟纯用代码做的，还把声音渲染成图片来检查音量。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/camperaigg/status/2133931218416890275"><img src="https://pbs.twimg.com/amplify_video_thumb/2133930705810042881/img/LInHE9NJYs_rMNrf?format=webp&amp;name=small" alt="微距镜头下组装一把木质键盘" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=camperaigg-890275&amp;lang=zh">微距镜头下组装一把木质键盘</a></b><br><sub>Claude Opus 5.6 · @camperaigg · 🔖 315</sub><br>微距镜头里，电子元件、轴体和键帽一点点拼成一把木质键盘，窗光落在桌面上，配 ASMR 声音。作者称用当时还没发布的 Claude Opus 5.6（选的是 5.5，被换成了新版）写 three.js 做成，花了 112 分钟、27 美元。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/remix.md#手绘草图变欢快短片">手绘草图变欢快短片</a></b><br><sub>Claude Opus 5.5 · @abderrahmen_g · 🔖 8</sub><br>用 JavaScript 做的欢快短片，声音与画面同步，素材是作者妻子的手绘草图，并参考了之前的示例视频。</td><td width="33%" valign="top"><a href="https://x.com/emollick/status/2103272686570918334"><img src="https://pbs.twimg.com/amplify_video_thumb/2103272247418908672/img/Af9EtBVQ5ZZXOAP8?format=webp&amp;name=small" alt="伏尼契手稿短片的动漫风重制" width="100%"></a><br><b><a href="../prompts/remix.md#伏尼契手稿短片的动漫风重制">伏尼契手稿短片的动漫风重制</a></b><br><sub>Claude Opus 5.5 · @emollick · 🔖 642</sub><br>追加一句提示词，把 Claude 自己做的伏尼契手稿讲解片重做成 2 分钟动漫风快剪版，结尾还有一首歌。</td><td width="33%" valign="top"><a href="https://x.com/stokebuilder/status/2103896101120356793"><img src="https://pbs.twimg.com/amplify_video_thumb/2103894869651689472/img/NX4NhFTUzwEBidTz?format=webp&amp;name=small" alt="给播客成片做的讲解动画（单段）" width="100%"></a><br><b><a href="../prompts/remix.md#给播客成片做的讲解动画单段">给播客成片做的讲解动画（单段）</a></b><br><sub>Claude Opus 5.5 · @stokebuilder · 🔖 23</sub><br>多 Agent 流程：在播客成片中找 35–50 处，插入统一品牌的全屏 HyperFrames 动画，并保留说话人画中画。这里的 16 秒视频只是其中一段单独的动画，画的是标着 JEV 的盒子给文件分类，没有说话人，也没有播客画面。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/remix.md#照参考视频做的加密主题像素动画">照参考视频做的加密主题像素动画</a></b><br><sub>Claude Opus 5.5 · @0xEvinho · 🔖 8</sub><br>20 秒像素风动画：给一段参考视频，加一句话，让它照着做一个加密货币主题的版本。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/Kiana_Liang0609/status/2103035980068557220"><img src="https://pbs.twimg.com/amplify_video_thumb/2103035308782870528/img/meLCmoOBQTiCIoXQ?format=webp&amp;name=small" alt="逐帧换装的跑酷子弹时间" width="52%"></a></p><b><a href="../prompts/remix.md#逐帧换装的跑酷子弹时间">逐帧换装的跑酷子弹时间</a></b><br><sub>Claude Opus 5.5 · @Kiana_Liang0609 · 🔖 1</sub><br>先用 Seedance 2.5 生成跑酷子弹时间镜头，再逐帧换风格；Opus 重绘了 189 帧、11 种造型。视频上半是 Opus 5.5 的结果，下半是 GPT-6 Sol 的。</td><td width="33%" valign="top"><a href="https://x.com/sab8a/status/2103144778481475686"><img src="https://pbs.twimg.com/amplify_video_thumb/2103144418165538817/img/7XT3rMnErm6GYZ3I?format=webp&amp;name=small" alt="口播素材剪成快节奏短片" width="100%"></a><br><b><a href="../prompts/remix.md#口播素材剪成快节奏短片">口播素材剪成快节奏短片</a></b><br><sub>Claude Opus 5.5 · @sab8a · 🔖 596</sub><br>把一段原始口播素材剪成 37 秒快节奏成片，带字幕、图形和音乐，用 Opus 5.5 加开源 OpenEdit。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/remix.md#真人口播改线稿动画">真人口播改线稿动画</a></b><br><sub>Claude Opus 5.5 · @AxtonLiu · 🔖 440</sub><br>83 秒竖屏口播改成线稿动画 B-roll，真人缩到右下角圆形画中画；线稿由 Opus 用 Python 逐帧画出。</td><td width="33%" valign="top"><a href="https://x.com/ehsanik/status/2102885216692162993"><img src="https://pbs.twimg.com/amplify_video_thumb/2102883642603380736/img/GlJU0XMsrqu9dlOY?format=webp&amp;name=small" alt="临摹蒙娜丽莎的过程回放" width="100%"></a><br><b><a href="../prompts/remix.md#临摹蒙娜丽莎的过程回放">临摹蒙娜丽莎的过程回放</a></b><br><sub>Claude Opus 5.5 · @ehsanik · 🔖 46</sub><br>31 秒回放：Opus 先操控 Chrome 在 JS Paint 里一笔笔画出蒙娜丽莎，再按追问把过程做成视频。</td><td width="33%" valign="top"><a href="https://x.com/GEMu_book/status/2104001561718591563"><img src="https://pbs.twimg.com/amplify_video_thumb/2104001328892760064/img/cp6t4Z7ZA7Jnv3JU?format=webp&amp;name=small" alt="note 文章变 30 秒动画" width="100%"></a><br><b><a href="../prompts/remix.md#note-文章变-30-秒动画">note 文章变 30 秒动画</a></b><br><sub>Claude Opus 5.5 · @GEMu_book · ♥ 1</sub><br>一句日文提示词加文章链接，用 JavaScript 把 note 文章做成 30 秒动画。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/sab8a/status/2103591152847118409"><img src="https://pbs.twimg.com/amplify_video_thumb/2103590867202342912/img/KoH7hKg8HDevaECW?format=webp&amp;name=small" alt="原始素材剪成快节奏短视频" width="100%"></a><br><b><a href="../prompts/remix.md#原始素材剪成快节奏短视频">原始素材剪成快节奏短视频</a></b><br><sub>Claude Opus 5.5 · @sab8a · 🔖 298</sub><br>用 Open Edit 把原始素材剪成 20 秒社媒短视频：删掉停顿和口头禅，按参考样式加字幕，配图形和音乐。视频左边是作者自己花 10 分钟剪的版本，右边才是这一版。</td><td width="33%" valign="top"><a href="https://x.com/_Gillex/status/2104077550720798756"><img src="https://pbs.twimg.com/amplify_video_thumb/2104076203078369280/img/IO86gt1imQTFI9Ba?format=webp&amp;name=small" alt="一句「改好点」重做演示视频" width="100%"></a><br><b><a href="../prompts/remix.md#一句改好点重做演示视频">一句「改好点」重做演示视频</a></b><br><sub>Claude Opus 5.5 · @_Gillex · ♥ 4</sub><br>把自己花 45 分钟做的产品演示视频交给 Opus 5.5，只说一句「改好点」，重做出新版本。</td><td width="33%" valign="top"><a href="https://x.com/majidmanzarpour/status/2102544196808667471"><img src="https://pbs.twimg.com/amplify_video_thumb/2102543812916563968/img/j7gLCIPn6Rco6p8k?format=webp&amp;name=small" alt="图片变 3D 动态游戏菜单背景" width="100%"></a><br><b><a href="../prompts/remix.md#图片变-3d-动态游戏菜单背景">图片变 3D 动态游戏菜单背景</a></b><br><sub>Claude Opus 5.5 · @majidmanzarpour · 🔖 20</sub><br>上传一张参考图，Opus 把它重建成全程序化、会动的 three.js 游戏主菜单背景，单个 HTML 文件。</td>
</tr>
</table>

### 🪞 让 AI 讲自己

<table>
<tr>
<td width="33%" valign="top"><b><a href="../prompts/self.md#opus-55-自我介绍">Opus 5.5 自我介绍</a></b><br><sub>Claude Opus 5.5 · @1littlecoder · 🔖 39</sub><br>Opus 5.5 的 10 秒动效自我介绍，提示词特意禁止角落边框和文字这类典型 AI 痕迹。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1iPUkznEEy/"><img src="https://i2.hdslb.com/bfs/archive/7bd4c4451bc896cd98deadfe01309dfb51a5ec33.jpg@640w.webp" alt="模型借一首古诗第一次看海" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1ipukzneey&amp;lang=zh">模型借一首古诗第一次看海</a></b><br><sub>Claude Opus 5.6 · @迷路高松灯 · 🔖 1</sub><br>汉字铺成的暗色海面之后依次是岛屿、秋草、月出和星河，下方逐行出现代码，最后旁白自报家门。上传者说画面和声音全部由 Claude Opus 5.6 从零写的 Python 加 OpenGL 渲染器算出，约 6000 行代码，围绕曹操《观沧海》做成 7000 帧的一镜到底。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=maymunakli-836262&amp;lang=zh">AI 一边等天亮一边回顾自己历史的短片</a></b><br><sub>Claude Opus 5.6 · @maymunakli · 🔖 1.3k</sub><br>第一人称的打字台词里，AI 回顾自己的历史：从 1958 年的四百盏灯、一支画笔，讲到学会读文字、生成画面；一轮轮标着深夜时间的手绘与剪纸太阳依次出现，最后引出晨光屋顶上的片名 First Light。作者说只给了 Claude Opus 5.6 一句话的过夜任务就去睡了，整部片子连同配乐都是纯代码生成。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=thepsypaul_-1y62vsj&amp;lang=zh">回合制游戏里召唤 Claude 放大招</a></b><br><sub>Claude Opus 5.5 · u/ThePsyPaul_ · ♥ 1.3k</sub><br>剪影冒险者小队召唤出光芒万丈的 Claude，最后打出爆表的 99999 伤害，画面带电影黑边，像老牌角色扮演游戏的过场。Opus 最高强度约 75 分钟写出单个网页，音乐音效也用代码合成。</td><td width="33%" valign="top"><a href="https://x.com/daniel_mac8/status/2103824976713306214"><img src="https://pbs.twimg.com/amplify_video_thumb/2103664903558942720/img/9Uv-bzhG6eSZ4z3P?format=webp&amp;name=small" alt="Claude 小人拍动作片" width="100%"></a><br><b><a href="../prompts/self.md#claude-小人拍动作片">Claude 小人拍动作片</a></b><br><sub>Claude Opus 5.5 · @daniel_mac8 · 🔖 193</sub><br>给 X 帖子配的 30 秒动画：Claude Code 终端炸开，一群 Claude 小人在拍动作片，风格照参考视频。</td><td width="33%" valign="top"><b><a href="../prompts/self.md#关于-claude-的电影片头">关于 Claude 的电影片头</a></b><br><sub>Claude Opus 5.5 · @goodside · 🔖 192</sub><br>为一部虚构的「关于你」的电影做 75 秒片头字幕，人名全是编的；模型选了致敬几位导演的风格，直接交付 MP4。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=xXCrbEIf0zg"><img src="https://i.ytimg.com/vi/xXCrbEIf0zg/maxresdefault.jpg" alt="模型自制的六分钟自我介绍片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-xxcrbeif0zg&amp;lang=zh">模型自制的六分钟自我介绍片</a></b><br><sub>Claude Opus 5.6 · @Block County</sub><br>全片由发光点阵组成，从一句打出来的请求开始，穿过跑分结果、虚拟桌面、电路板和代表能力边界的一排门，一个镜头走到底没有剪辑。上传者说脚本、画面、音乐和音效都是 Claude Opus 5.6 根据一条消息写出的，配音用 ElevenLabs，非官方作品。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1s2Jv64E8v/"><img src="https://i0.hdslb.com/bfs/archive/a167cd2be14f7e2c24d86a2a4c37b09229afd08b.jpg@640w.webp" alt="像素 Claude 的封号黑色喜剧" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1s2jv64e8v&amp;lang=zh">像素 Claude 的封号黑色喜剧</a></b><br><sub>Claude Opus · @流转的鱼 · 🔖 2.4k</sub><br>扁平像素风黑色喜剧：方块小人版 Claude“自曝”一套虚构的中国用户识别系统，在伪论文、站牌和内存转储之间来回切换。脚本改自另一位 UP 主的文字，标签写明了 Claude Code 和 Opus。</td><td width="33%" valign="top"><a href="https://x.com/kloss_xyz/status/2104021881229869394"><img src="https://pbs.twimg.com/amplify_video_thumb/2103961990691782656/img/OOYJkYHNln-_Xn-W?format=webp&amp;name=small" alt="Claude 的私人速写本" width="100%"></a><br><b><a href="../prompts/self.md#claude-的私人速写本">Claude 的私人速写本</a></b><br><sub>Claude Opus 5.5 · @kloss_xyz · 🔖 165</sub><br>2 分半的速写本翻阅视频：20 页写满 Claude 的心事和自创笔迹，Three.js 翻页，钢琴配乐代码合成。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=_ayoussef2-923006&amp;lang=zh">Opus 5.6 给自己拍预告片</a></b><br><sub>Claude Opus 5.6 · @_Ayoussef2 · 🔖 99</sub><br>宽银幕画面从星夜和闪烁光标开始，经过大号数字、线框地形、流光城市和黑洞，最后在落日海面打出模型名。作者让 Opus 5.6 拍一支介绍自己的预告片，并说画面和声音全由代码生成，没有引入任何素材。</td><td width="33%" valign="top"><a href="https://x.com/0xLogicrw/status/2103053803386007607"><img src="https://pbs.twimg.com/amplify_video_thumb/2103050217767727105/img/B6u7RG0kC1yCNpWu?format=webp&amp;name=small" alt="Opus 5.5 自我宣传动画" width="100%"></a><br><b><a href="../prompts/self.md#opus-55-自我宣传动画">Opus 5.5 自我宣传动画</a></b><br><sub>Claude Opus 5.5 · @0xLogicrw · 🔖 71</sub><br>Opus 5.5 给自己做的宣传动画，全用 JavaScript 绘制并配背景音乐，原帖与 GPT 6 Sol 版对比。</td><td width="33%" valign="top"><p align="center"><a href="https://www.bilibili.com/video/BV1rKH16HEo6/"><img src="https://i0.hdslb.com/bfs/archive/451f4918fd96da2baf11e12626ef50d4ddcbcac4.jpg@640w.webp" alt="长提示词挤满 Claude 字符世界" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1rkh16heo6&amp;lang=zh">长提示词挤满 Claude 字符世界</a></b><br><sub>Claude Opus · @iamroody · 🔖 1.2k</sub><br>90 秒动画让 Claude 自述：提示词写得越长，它那个由汉字拼成的世界就越挤。没用任何视频模型，Python 按 60×80 字格画出 2160 帧，音乐音效由 NumPy 合成，8 进程约 7 分钟渲完。</td>
</tr>
</table>

[让 AI 讲自己 全部 32 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-opus&c=self&lang=zh)

<sub>最后更新于 2026-12-22。</sub>
