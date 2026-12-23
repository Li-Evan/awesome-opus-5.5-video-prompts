# Gemini

[← 全部模型](../../README.zh-CN.md) · [English](../../models/gemini.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=gemini&lang=zh)

> Google 处理大任务的旗舰，官方称 3D、创意编程和动效设计更强。12 月 18 日发布的 Gemini Helium 更便宜，是 Gemini 智能体的默认模型，API 有免费层。

| | |
|---|---|
| **最新版本** | 4 Carbon |
| **发布时间** | 2026-11-10 |
| **状态** | 可用 |
| **厂商** | 谷歌 |
| **哪里能用** | Gemini 应用（需 Google AI Ultra）；搜索 AI 模式和 Antigravity（AI Pro 与 Ultra）；API 和 AI Studio（付费层） |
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

本站按官方写法写的语法示例，效果因次而异。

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

## 社区案例（15）

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/thtbee_/status/2113662031379464549"><img src="https://pbs.twimg.com/amplify_video_thumb/2113657347436576768/img/fMU6BCa9U2Dy315-?format=webp&amp;name=small" alt="水墨黑猫追着蝴蝶走进星夜" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=thtbee_-464549&amp;lang=zh">水墨黑猫追着蝴蝶走进星夜</a></b><br><sub>Gemini 4 · @thtbee_ · 🔖 402</sub><br>毛茸茸的水墨黑猫追着小蝴蝶走过白纸，蓝墨一晕，画面翻成带光环的夜空。Gemini 4 Carbon 用 Three.js 花 57 分钟做完，作者觉得声音偏嘈杂。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chetaslua-718647&amp;lang=zh">Gemini 内测版纯代码动效作品集</a></b><br><sub>Gemini 4 · @chetaslua · 🔖 82</sub><br>动态文字、旋转图形、着色器仪表盘和虹彩飘带在 15 秒里轮番登场。作者让代号 Krypton 的未发布 Gemini 版本用纯代码做一段“求职作品集”。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mengto-478619&amp;lang=zh">一句提示把网页做成暗调电影感动效</a></b><br><sub>Gemini 3.1 · @MengTo · 🔖 1.1k</sub><br>雅致的标题卡、游走的金色细线和旋转光环组成一段暗调电影感动效。作者说只用一个提示词，Gemini 3.1 Pro 就让一个 HTML 页面动了起来。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=cheerselflin-634996&amp;lang=zh">动态文字配粒子光环的宣传短片</a></b><br><sub>Gemini 4 · @cheerselflin · 🔖 227</sub><br>18 秒宣传片：白底逐字打出标语，接着文字穿过彩色粒子光环，旁边弹出社交帖子卡片。作者说 Gemini 4 凭一条提示词就生成了。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=iamemily2050-320012&amp;lang=zh">杂志排版风的动效原理演示短片</a></b><br><sub>Gemini 4 · @IamEmily2050 · 🔖 158</sub><br>版面像杂志一样密，用分层视差卡片和随声音跳动的频谱图演示动效原理。作者只用一句话让 Antigravity 里的 Gemini 4 Argon 做一条 45 秒的动效展示片，代码放在 GitHub 上。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leslienooteboom-563872&amp;lang=zh">复原被炸毁的考文垂大教堂</a></b><br><sub>Gemini 4 · @LeslieNooteboom · 🔖 17</sub><br>从城市屋顶俯瞰，叠出老照片和平面图，再走进复原后的中殿：高窗、长椅和吊灯。Gemini 4 Carbon 研究历史图纸和照片后，把这座被毁的大教堂重新建了出来。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/IamEmily2050/status/2120605361615073681"><img src="https://pbs.twimg.com/amplify_video_thumb/2120604980159959040/img/Zijz4TsaWKwHskw5?format=webp&amp;name=small" alt="月光沙龙里的无缝循环小提琴独奏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=iamemily2050-073681&amp;lang=zh">月光沙龙里的无缝循环小提琴独奏</a></b><br><sub>Gemini 4 · @IamEmily2050 · 🔖 41</sub><br>藏蓝长裙的琴手在月光下的巴黎沙龙里独奏，镜头在全身和弓弦特写之间切换。作者给 Gemini 4 Carbon 一份很长的提示词，要求用 Blender 建模、Three.js 渲染、真实琴音采样，做出三分钟无缝循环。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/fofrAI/status/2120188535152222407"><img src="https://pbs.twimg.com/amplify_video_thumb/2120186628467511296/img/S2-y1UYhSaQ1b3ap?format=webp&amp;name=small" alt="透光海面下的鱼群与蝠鲼" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fofrai-222407&amp;lang=zh">透光海面下的鱼群与蝠鲼</a></b><br><sub>Gemini 4 · @fofrAI · 🔖 180</sub><br>从水下仰望，阳光穿过起伏的水面，鱼群聚拢又散开，一只蝠鲼缓缓游来。画面由 Gemini 4 Carbon 自己写的 CUDA C++ 特效引擎渲染。</td><td width="33%" valign="top"><a href="https://x.com/PokeBenchTV/status/2123666452863472042"><img src="https://pbs.twimg.com/amplify_video_thumb/2123664331745185792/img/j6d5c1E6BkH43hQA?format=webp&amp;name=small" alt="穿过层层金环飞向黑洞" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=pokebenchtv-472042&amp;lang=zh">穿过层层金环飞向黑洞</a></b><br><sub>Gemini 4 · @PokeBenchTV · 🔖 1</sub><br>镜头掠过黑色石柱和旋转的金环，慢慢逼近被引力扭弯的吸积盘。作者只要求别用任何生成器、做点惊艳的东西，Gemini 4 Neon 花 24 分钟自写渲染引擎，按广义相对论模拟黑洞并合成配乐。</td><td width="33%" valign="top"><a href="https://x.com/Adidotdev/status/2120208990089175300"><img src="https://pbs.twimg.com/amplify_video_thumb/2120208900280782848/img/9FgucXXlRSSaAdAF?format=webp&amp;name=small" alt="白化珊瑚礁重新绽放色彩" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=adidotdev-175300&amp;lang=zh">白化珊瑚礁重新绽放色彩</a></b><br><sub>Gemini 4 · @Adidotdev · 🔖 3</sub><br>发白的礁石围着贝壳里的发光珍珠一点点染上颜色，鱼群涌入，最后镜头升出海面。Gemini 4 Carbon 用 Three.js 和 GLSL 写出这部 32 秒短片，连管弦配乐也是代码合成的。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=sunset_evm-812198&amp;lang=zh">边滚边奏乐的霓虹弹珠塔</a></b><br><sub>Gemini 4 · @sunset_evm · 🔖 1</sub><br>钢珠沿彩色管道盘旋而下，拨动小叶轮，再沿会发声的木琴台阶一路弹跳，最后坐升降机回到塔顶。Gemini 4 Carbon 在 swarm 模式下用单个 Three.js 文件做成。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=som_samantray-1ybi0lt&amp;lang=zh">纯网页代码做出雨夜霓虹小巷</a></b><br><sub>Gemini Neon · u/som_samantray · ♥ 751</sub><br>第一人称走过湿漉漉的霓虹小巷，叠着执法记录仪风格的界面，整段动画全靠代码做出。一群 Gemini Neon 智能体照着 Nano Banana 生成的概念图，用 HTML 和 JavaScript 复刻场景，大约一个半小时做到这个程度，帧率 60。</td><td width="33%" valign="top"><a href="https://x.com/thebuggeddev/status/2121637379090055185"><img src="https://pbs.twimg.com/amplify_video_thumb/2121635142943080448/img/cQ2vvWNxALYuQT1y?format=webp&amp;name=small" alt="给苔藓石巨人绑骨练招" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=thebuggeddev-055185&amp;lang=zh">给苔藓石巨人绑骨练招</a></b><br><sub>Gemini 4 · @thebuggeddev · 🔖 22</sub><br>苔藓石巨人在立石环绕的查看器里待机、出拳、砸地。作者只给了一个 Tripo 模型，Gemini 4 Carbon 在无界面 Blender 里绑了 66 根骨骼，自己写 IK 和布料解算，做出 8 段动画，战斗招式全是它自己想的。</td><td width="33%" valign="top"><a href="https://x.com/chetaslua/status/2116795545205543398"><img src="https://pbs.twimg.com/amplify_video_thumb/2116795195316719617/img/TNJfBKoY6zKWTR6i?format=webp&amp;name=small" alt="四款模型同题画鹈鹕骑自行车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chetaslua-543398&amp;lang=zh">四款模型同题画鹈鹕骑自行车</a></b><br><sub>Claude Fable · @chetaslua · 🔖 238</sub><br>2×2 分屏对比 Opus 5.5 High、Astra Max、Gemini 4 Carbon Max 和一个新的 Fable 版本做同一道“鹈鹕骑车”题，还放大了鸟喙和脚踏。作者认为 Fable 的细节和物理感最强。</td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/leaf_sanren/status/2127700121794359434"><img src="https://pbs.twimg.com/amplify_video_thumb/2127699813932343296/img/aui4r4PeVjbg_jzd?format=webp&amp;name=small" alt="机器人测试片段逐拍复刻成卡通" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leaf_sanren-359434&amp;lang=zh">机器人测试片段逐拍复刻成卡通</a></b><br><sub>Gemini 4 · @leaf_sanren · 🔖 303</sub><br>左边是带刀机器人攻击训练假人的参考片段，右边用代码重画成粗描边的美式搞笑卡通风，机位、站位和节奏都对得上。作者给了 Gemini 4 一套五步提示词，让它用 Canvas2D 和 HyperFrames 写出来。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
