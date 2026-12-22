# Gemini（Gemini）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/gemini.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=gemini&lang=zh)

> Google 处理大任务的旗舰，官方称 3D、创意编程和动效设计更强。12 月 18 日发布的 Gemini Helium 更便宜，是 Gemini 智能体的默认模型，API 有免费层。

| | |
|---|---|
| **最新版本** | 4 Carbon |
| **发布时间** | 2026-11-10 |
| **状态** | 可用 |
| **厂商** | 谷歌 |
| **哪里能用** | Gemini 应用、搜索 AI 模式和 Antigravity（需 Google AI Ultra）；API 和 AI Studio（付费层） |
| **价格** | 每百万 token：Carbon 输入 $4、输出 $20；Helium $1.50 / $7.50 |

## Gemini 提示词怎么写

**公式**

```text
## 输出要求
[时长] 秒、[尺寸]、[帧率] fps，用 [Three.js / canvas / Remotion]；给一个能直接运行的项目和渲染命令。
## 目标
[观众看完要带走什么]
## 分镜
- 0-[a] 秒：[…]
- [a]-[结尾] 秒：[…]
## 画面文字（原样）
"[…]"
## 画面风格
[从主题里取的配色、字体、光线、镜头]
## 检查
在 [t1]、[t2]、[t3] 秒截图，改掉重叠和被裁掉的文字再交付。
```

**要这样写**

- 尺寸、时长、帧率、技术栈直接写清楚，不用劝说式的话。
- 用 XML 标签或 Markdown 标题，从头到尾用一种；输出要求放开头。
- 附长脚本或素材时，资料放前面，要求放后面。
- 长代码任务把 max_output_tokens 设到至少 32,768，客户端超时至少 15 分钟。
- 配色从主题里找，再看截图把关；模型容易总做成那几种风格（出自 Google 的前端设计 Skill）。

**别这样写**

- 给 Carbon 传 temperature、top_p、top_k，会被直接忽略。
- 用“你是世界级动画师”这类话代替具体要求。
- 长脚本输出上限设太低；思考和输出共用这个额度。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**Markdown 标题分块，规则放最前，结构统一，并明确要细节。**

```text
## Output rules
12 s, 1920x1080, 30 fps, Three.js, one HTML file that plays on load.
## Goal
Show why most coasts get two high tides a day.
## Beats
- 0-3 s: Earth seen from above the North Pole, with a thin blue ocean around it.
- 3-7 s: the Moon appears; the ocean stretches into two bulges, one toward the Moon and one away.
- 7-12 s: Earth turns once; a tiny harbour passes through both bulges while a tide gauge draws two peaks.
## On-screen text (verbatim)
"Two bulges" / "Two high tides a day"
## Look
Deep navy, chalk-white labels, one warm orange for the harbour.
Build in as much detail as the idea can carry.
```

[官方提示指南 ↗](https://aistudio.google.com/docs/prompting-strategies) · [Gemini ↗](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)

## 社区案例（5）

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chetaslua-718647&amp;lang=zh">Gemini 内测版纯代码动效作品集</a></b><br><sub>Gemini 4 · @chetaslua · 🔖 82</sub><br>动态文字、旋转图形、着色器仪表盘和虹彩飘带在 15 秒里轮番登场。作者让代号 Krypton 的未发布 Gemini 版本用纯代码做一段“求职作品集”。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mengto-478619&amp;lang=zh">一句提示把网页做成暗调电影感动效</a></b><br><sub>Gemini 3.1 · @MengTo · 🔖 1.1k</sub><br>雅致的标题卡、游走的金色细线和旋转光环组成一段暗调电影感动效。作者说只用一个提示词，Gemini 3.1 Pro 就让一个 HTML 页面动了起来。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=cheerselflin-634996&amp;lang=zh">动态文字配粒子光环的宣传短片</a></b><br><sub>Gemini 4 · @cheerselflin · 🔖 227</sub><br>18 秒宣传片：白底逐字打出标语，接着文字穿过彩色粒子光环，旁边弹出社交帖子卡片。作者说 Gemini 4 凭一条提示词就生成了。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=iamemily2050-320012&amp;lang=zh">杂志排版风的动效原理演示短片</a></b><br><sub>Gemini 4 · @IamEmily2050 · 🔖 158</sub><br>版面像杂志一样密，用分层视差卡片和随声音跳动的频谱图演示动效原理。作者只用一句话让 Antigravity 里的 Gemini 4 Argon 做一条 45 秒的动效展示片，代码放在 GitHub 上。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/leaf_sanren/status/2127700121794359434"><img src="https://pbs.twimg.com/amplify_video_thumb/2127699813932343296/img/aui4r4PeVjbg_jzd.jpg" alt="机器人测试片段逐拍复刻成卡通" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leaf_sanren-359434&amp;lang=zh">机器人测试片段逐拍复刻成卡通</a></b><br><sub>Gemini 4 · @leaf_sanren · 🔖 303</sub><br>左边是带刀机器人攻击训练假人的参考片段，右边用代码重画成粗描边的美式搞笑卡通风，机位、站位和节奏都对得上。作者给了 Gemini 4 一套五步提示词，让它用 Canvas2D 和 HyperFrames 写出来。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
