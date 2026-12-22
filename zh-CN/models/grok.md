# Grok（Grok）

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

本列表按官方写法写的语法示例，效果因次而异。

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

<sub>最后更新于 2026-12-22。</sub>
