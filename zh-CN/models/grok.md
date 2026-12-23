# Grok

[← 全部模型](../../README.zh-CN.md) · [English](../../models/grok.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=grok&lang=zh)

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

## 社区案例（5）

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/diegocabezas01/status/2102170004795899965"><img src="https://pbs.twimg.com/amplify_video_thumb/2102079613786632192/img/KsN_D3jOhFVTSdnO?format=webp&amp;name=small" alt="循环动画里的小机械臂码方块" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=diegocabezas01-899965&amp;lang=zh">循环动画里的小机械臂码方块</a></b><br><sub>Grok 4.7 · @diegocabezas01 · 🔖 7</sub><br>挂在导轨上的机械臂在木架上抓起彩色方块重新码放，画面是柔和的扁平插画风。Grok 4.7（xhigh 档）通过 Grok Build 命令行，在空文件夹里按一行提示词写出来。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Daniel_Farinax/status/2087897669067026888"><img src="https://pbs.twimg.com/amplify_video_thumb/2087896259831164928/img/yZ7VzdruNY4qUpql?format=webp&amp;name=small" alt="涡扇发动机爆炸图点火运转" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=daniel_farinax-026888&amp;lang=zh">涡扇发动机爆炸图点火运转</a></b><br><sub>Grok 4.6 · @Daniel_Farinax · 🔖 337</sub><br>涡扇发动机一级级拆开，风扇、压气机、涡轮依次分离，点火后泛起热光、转速上升、轰鸣作响。全部由 Grok 4.6 用 Three.js 程序化建模，没下载任何模型。</td><td width="33%" valign="top"><a href="https://x.com/Daniel_Farinax/status/2102108210928796066"><img src="https://pbs.twimg.com/amplify_video_thumb/2102106820223418369/img/znOQ6ulD1XtY5-tv?format=webp&amp;name=small" alt="运转中的金表层层拆开" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=daniel_farinax-796066&amp;lang=zh">运转中的金表层层拆开</a></b><br><sub>Grok 4.7 · @Daniel_Farinax · 🔖 12</sub><br>绿盘金表拆成表圈、日历环和一层层机板，再重新合拢，机芯全程照常走动。Grok 4.7 在 Grok Build 里从零生成。</td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/cherry_mx_reds/status/2102098340699668865"><img src="https://pbs.twimg.com/amplify_video_thumb/2102098154581561344/img/-z8RT2hxh93nFTKl?format=webp&amp;name=small" alt="Blender里的黄铜太阳系仪" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=cherry_mx_reds-668865&amp;lang=zh">Blender里的黄铜太阳系仪</a></b><br><sub>Grok 4.7 · @cherry_mx_reds · 🔖 114</sub><br>一台黄铜太阳系仪在深色台面上转动，发光的中心周围绕着几颗小球。题材由 Grok 4.7 自己决定，作者只要求做个十分钟左右能完成的东西，然后让它在 Blender 里实现。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/DannyLimanseta/status/2089023171672609084"><img src="https://pbs.twimg.com/amplify_video_thumb/2089020813244813312/img/t66s5TpjihaN8sg-?format=webp&amp;name=small" alt="喷火器横扫敌海的射击游戏原型" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dannylimanseta-609084&amp;lang=zh">喷火器横扫敌海的射击游戏原型</a></b><br><sub>Grok 4.6 · @DannyLimanseta · 🔖 171</sub><br>主角一人端枪喷火，顶住潮水般的敌群，远处巨怪和城堡压阵。游戏、界面、特效和音效由 Grok 4.6 用 Three.js 写成，角色模型则用 Meshy 生成。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
