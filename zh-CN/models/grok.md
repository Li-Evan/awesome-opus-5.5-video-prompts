# Grok

[← 全部模型](../../README.zh-CN.md) · [English](../../models/grok.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=grok&lang=zh)

> SpaceXSI（原 xAI）写代码、做长任务的主力模型。它靠写代码做视频，直接生成视频要用 Grok Imagine。输出每百万 token 只要 $6，比 Claude、GPT、Gemini 的旗舰便宜很多。

| | |
|---|---|
| **最新版本** | 4.7 |
| **发布时间** | 2026-09-21 |
| **状态** | 可用 |
| **厂商** | SpaceXSI（xAI） |
| **哪里能用** | Cursor、Grok Build（默认模型，所有套餐可用）、API grok-4.7 |
| **价格** | 每百万 token 输入 $2、输出 $6；输入超过 200K 时为 $4 / $12 |

## Grok 提示词怎么写

**公式**

```text
用 [Remotion / canvas / Manim] 给 [观众] 做一条 [时长] 秒、[尺寸]、[帧率] fps 的视频。
分镜：
1. 0-[a] 秒：[动作]
2. [a]-[b] 秒：[动作]
3. [b]-[结尾] 秒：[动作和最后一帧]
画面文字（一字不改）："[…]"
风格：[配色、字体、动效]
交付：项目文件、渲染命令，以及第 [t1]、[t2] 秒的静帧。
交付前检查静帧里有没有重叠和被截断的文字。
```

**要这样写**

- 每次请求都写明 reasoning.effort（默认 high）；难的 3D、物理场景试 xhigh。
- 长代码用流式输出，单次请求超时至少给 900 秒。
- 用 Responses API，并把加密的推理内容传回去，后续改片才能接着之前的思路。
- 按官方建议，temperature 保持在 0.7、top_p 保持在 0.95 左右。
- 在 Grok Build 里装上 Remotion 官方插件来搭视频项目。

**别这样写**

- 指望 Grok 4.7 直接给视频文件；它只输出文字，直接生成视频要用 Grok Imagine。
- 把状态为 incomplete 的回复当成写完的代码；它其实被截断了。
- 多轮改片还用 Chat Completions 接口，上一轮的推理传不过去。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**分镜编号，屏幕上只放一个写准的公式，并要两张静帧核对。**

```text
Build a 10 s, 1280x720, 30 fps video in Manim for high-school students.
Beats:
1. 0-3 s: a unit circle; a radius starts turning.
2. 3-8 s: the height of the radius tip traces a sine wave to the right.
3. 8-10 s: bracket one full period; hold.
On-screen text, word for word: "height = sin(angle)"
Style: dark slate background, chalk-yellow curve.
Deliver the script, the render command, and stills at 2 s and 9 s.
```

[官方提示指南 ↗](https://docs.grok.com/developers/model-capabilities/text/best-practices) · [Grok ↗](https://spacexsi.com/news/grok-4-7)

## 社区案例（11）

### ✨ 动效设计与作品集

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/diegocabezas01/status/2102170004795899965"><img src="https://pbs.twimg.com/amplify_video_thumb/2102079613786632192/img/KsN_D3jOhFVTSdnO?format=webp&amp;name=small" alt="循环动画里的小机械臂码方块" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=diegocabezas01-899965&amp;lang=zh">循环动画里的小机械臂码方块</a></b><br><sub>Grok 4.7 · @diegocabezas01 · 🔖 7 · <a href="https://x.com/diegocabezas01/status/2102170004795899965">提示词 ↗</a></sub><br>挂在导轨上的机械臂在木架上抓起彩色方块重新码放，画面是柔和的扁平插画风。Grok 4.7（xhigh 档）通过 Grok Build 命令行，在空文件夹里按一行提示词写出来。</td><td width="50%" valign="top"><a href="https://x.com/old_pgmrs_will/status/2104615096337289339"><img src="https://pbs.twimg.com/amplify_video_thumb/2104614603019952128/img/OspFX502xXQRLIZX?format=webp&amp;name=small" alt="纯代码粒子动效，收尾亮出发光标题" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=old_pgmrs_will-289339&amp;lang=zh">纯代码粒子动效，收尾亮出发光标题</a></b><br><sub>Grok 4.7 · @old_pgmrs_will · 🔖 4</sub><br>字母、占位文字、小方块和一颗红球在黑色空间里飘过，最后亮出发光的标题。作者没用视频生成模型，让 Grok 4.7 直接用 Three.js 写出了这段动效。</td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Daniel_Farinax/status/2087897669067026888"><img src="https://pbs.twimg.com/amplify_video_thumb/2087896259831164928/img/yZ7VzdruNY4qUpql?format=webp&amp;name=small" alt="涡扇发动机爆炸图点火运转" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=daniel_farinax-026888&amp;lang=zh">涡扇发动机爆炸图点火运转</a></b><br><sub>Grok 4.6 · @Daniel_Farinax · 🔖 337</sub><br>涡扇发动机一级级拆开，风扇、压气机、涡轮依次分离，点火后泛起热光、转速上升、轰鸣作响。全部由 Grok 4.6 用 Three.js 程序化建模，没下载任何模型。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=xfreeze-874592&amp;lang=zh">从细胞一路钻进 DNA 的三维旅程</a></b><br><sub>Grok 4.7 · @XFreeze · 🔖 36</sub><br>视角从半透明的细胞一路推进到串珠状的链条，最后停在彩色的 DNA 双螺旋上。场景和转场由 Grok 4.7 在 Grok Build 里完成，它还自己录好视频，用 Telegram 发给了作者。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Daniel_Farinax/status/2102108210928796066"><img src="https://pbs.twimg.com/amplify_video_thumb/2102106820223418369/img/znOQ6ulD1XtY5-tv?format=webp&amp;name=small" alt="运转中的金表层层拆开" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=daniel_farinax-796066&amp;lang=zh">运转中的金表层层拆开</a></b><br><sub>Grok 4.7 · @Daniel_Farinax · 🔖 12</sub><br>绿盘金表拆成表圈、日历环和一层层机板，再重新合拢，机芯全程照常走动。Grok 4.7 在 Grok Build 里从零生成。</td><td width="50%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/cb_doge/status/2102955587218886827"><img src="https://pbs.twimg.com/amplify_video_thumb/2102955496852656128/img/SeUYmcw69bFtzzXY?format=webp&amp;name=small" alt="用 Blender 建出猛禽火箭发动机模型" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cb_doge-886827&amp;lang=zh">用 Blender 建出猛禽火箭发动机模型</a></b><br><sub>Grok 4.7 · @cb_doge · 🔖 255</sub><br>猛禽火箭发动机的三维模型在深色展台上转动，顶部标签可以切换版本。作者用 Grok 4.7 配合 Blender 做出来，说目前还是粗糙的早期版本。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/cherry_mx_reds/status/2102098340699668865"><img src="https://pbs.twimg.com/amplify_video_thumb/2102098154581561344/img/-z8RT2hxh93nFTKl?format=webp&amp;name=small" alt="Blender里的黄铜太阳系仪" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cherry_mx_reds-668865&amp;lang=zh">Blender里的黄铜太阳系仪</a></b><br><sub>Grok 4.7 · @cherry_mx_reds · 🔖 114</sub><br>一台黄铜太阳系仪在深色台面上转动，发光的中心周围绕着几颗小球。题材由 Grok 4.7 自己决定，作者只要求做个十分钟左右能完成的东西，然后让它在 Blender 里实现。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kr0der/status/2102071585104650686"><img src="https://pbs.twimg.com/amplify_video_thumb/2102071559838109697/img/wKDjR8AeKcuI0A6T?format=webp&amp;name=small" alt="Blender 里从零搭出的金门大桥" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kr0der-650686&amp;lang=zh">Blender 里从零搭出的金门大桥</a></b><br><sub>Grok 4.7 · @kr0der · 🔖 15 · <a href="https://x.com/kr0der/status/2102071585104650686">提示词 ↗</a></sub><br>镜头从桥塔下方、桥面和海面远处打量这座红色悬索桥。Grok 4.7 通过 Blender MCP 用 17 分钟建好模型，没下载任何网格或贴图，还自己出了这段视频。</td><td width="50%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/DannyLimanseta/status/2089023171672609084"><img src="https://pbs.twimg.com/amplify_video_thumb/2089020813244813312/img/t66s5TpjihaN8sg-?format=webp&amp;name=small" alt="喷火器横扫敌海的射击游戏原型" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dannylimanseta-609084&amp;lang=zh">喷火器横扫敌海的射击游戏原型</a></b><br><sub>Grok 4.6 · @DannyLimanseta · 🔖 171</sub><br>主角一人端枪喷火，顶住潮水般的敌群，远处巨怪和城堡压阵。游戏、界面、特效和音效由 Grok 4.6 用 Three.js 写成，角色模型则用 Meshy 生成。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=buildfastwithai-515259&amp;lang=zh">一次生成的纸偶格斗小游戏</a></b><br><sub>Grok 4.7 · @BuildFastWithAI · 🔖 2 · <a href="https://x.com/BuildFastWithAI/status/2102363369194094822">提示词 ↗</a></sub><br>两个折纸质感的斗士在挂着条幅的暗色舞台上对打，伤害数字不停弹出。作者给 Grok 4.7 配上自家的 Three.js 技能，再加一条参照《街头霸王》写的提示词，让它一次从零做出来，两样都放在回复里。</td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/RookieRicardoR/status/2102181308395073632"><img src="https://pbs.twimg.com/amplify_video_thumb/2102180666221965312/img/QtSuJ-T6ZXOs20TA?format=webp&amp;name=small" alt="SVG 鹈鹕沿着海边公路蹬单车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rookiericardor-073632&amp;lang=zh">SVG 鹈鹕沿着海边公路蹬单车</a></b><br><sub>Grok 4.7 · @RookieRicardoR · 🔖 2 · <a href="https://x.com/RookieRicardoR/status/2102181308395073632">提示词 ↗</a></sub><br>白鹈鹕蹬着绿色自行车沿海边前行，头顶大太阳，整幅画是扁平风格的 SVG。作者在 Cursor 里用 Grok 4.7 Xhigh 做动画并让它自动录屏保存，提示词写在原帖里。</td><td width="50%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
