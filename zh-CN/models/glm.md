# 智谱 GLM（GLM）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/glm.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=glm&lang=zh)

> 智谱称它能写代码做视频、剪视频、做游戏、建 3D 模型。它能看图看视频，但有时要想很久才给出结果。

| | |
|---|---|
| **最新版本** | 5.4 |
| **发布时间** | 2026-11-23 |
| **状态** | 可用 |
| **厂商** | 智谱 |
| **哪里能用** | Z.ai API（glm-5.4）和 GLM Coding Plan；5.4 权重尚未开放 |
| **价格** | 每百万 token 输入 $1.4、输出 $4.4；Coding Plan 每月 $18 起 |

## 智谱 GLM 提示词怎么写

**公式**

```text
目标：[要什么视频、用来干什么]
背景：[观众、播放场合、现有素材或代码]
限制：[时长] 秒，[尺寸]，[帧率] fps，[SVG / Three.js / Remotion]，画面文字原样为 "[…]"，[配色]
先给计划，再动手。
分镜：
0-[a] 秒：[…]
[a]-[结尾] 秒：[…]
验收：一条命令能渲染出 MP4，文字完整显示，[你自己的检查项]。
```

**要这样写**

- 把目标、背景、限制和“做到什么算完成”都给全（智谱的编程 Agent 指南）。
- 多场景的片子，先让它写镜头计划，再写代码。
- 官方推荐 temperature 1、top_p 0.95、reasoning_effort max。
- 参考图、参考视频都可以直接给它。
- 尺寸、帧率、风格这类长期规定放进项目配置文件，不用每次重写。

**别这样写**

- 指望难场景很快出结果；它可能陷进很长的思考。
- 想关掉思考；GLM-5.4 只能开着思考。
- 多场景动画只给一句话（通用经验）。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**按智谱建议的“目标、背景、限制、验收标准”来写，先计划后动手。**

```text
Goal: a 30 s explainer on why bridges have expansion joints.
Context: loops on a screen at a city open day, no sound.
Constraints: 1920x1080, 30 fps, SVG animation in one HTML file, labels readable from 3 m.
Plan first, then build.
Beats:
0-8 s: a steel bridge on a cold morning; a gap shows at the joint.
8-20 s: the sun climbs; the deck grows longer and the gap almost closes.
20-26 s: a second bridge with no joint; its deck buckles.
26-30 s: the two side by side.
Text: "Heat makes steel longer" / "The gap gives it room"
Done when: every label stays up at least 3 s and the loop restarts without a jump.
```

[官方提示指南 ↗](https://docs.z.ai/devpack/resources/best-practice) · [GLM ↗](https://docs.z.ai/guides/llm/glm-5.4)

<sub>最后更新于 2026-12-22。</sub>
