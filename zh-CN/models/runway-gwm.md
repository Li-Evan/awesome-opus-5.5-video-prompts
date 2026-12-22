# Runway GWM Worlds（Runway GWM Worlds）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/runway-gwm.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=runway-gwm&lang=zh)

> Runway 实时世界模型的研究预览版：从一张图或一段视频开场，运行中用文字动作和台词指挥角色和场景。

| | |
|---|---|
| **最新版本** | Worlds 2 |
| **发布时间** | 2026-09-03 |
| **状态** | 预览 |
| **厂商** | Runway |
| **哪里能用** | 研究预览版，需向 Runway 申请 |
| **价格** | 未公布 |
| **单条时长** | 实时生成，没有预设时长 |
| **分辨率** | 720p，24 帧 |
| **声音** | 48kHz 音频，含对白 |
| **输入方式** | 纯文字, 图生视频, 视频输入与编辑 |

模板按官方介绍的组成部分整理，精确输入格式尚未公布。基于 GWM-1 的实时数字人已可通过 Runway API 使用。

## Runway GWM Worlds 提示词怎么写

**公式**

```text
场景：[环境、布局、材质、光线、环境声]。
角色：[名字]：[外貌和声线]。
规则：[重力和碰撞、能力、镜头视角]。
首帧：[图片]。
动作：
[开始]–[结束] 秒 [角色][做什么]。
[开始]–[结束] 秒 [角色]（台词）“[内容]”
[开始]–[结束] 秒 场景：[发生什么变化]。
```

**要这样写**

- 开头就定好规则：重力、能力、镜头视角。
- 每个动作写明给哪个角色或场景，时间可以重叠。
- 台词也当作一个带时间的动作来写。
- 用首帧或预填视频开场，暂不支持其他参考图。

**别这样写**

- 别猛甩镜头，转太快画面会崩。
- 别指望它长时间记住画面外的细节。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**先设定世界，再写时间上有重叠的动作和一句台词。**

```text
Scene: a small harbour at dusk, wet cobblestones, a wooden jetty, one lamp post; gulls and slapping water.
Subjects: Mara, a ferry keeper in a yellow raincoat with a calm, low voice. Biscuit, her small brown terrier.
Laws: Earth gravity; third-person camera following Mara.
First frame: [your image of the harbour].
Actions:
0–3s Mara looks up and waves.
2–6s Mara (speech) "Last ferry's in ten minutes, love."
5–8s Scene: rain starts and the lamp light shimmers on the stones.
```

[Runway GWM Worlds ↗](https://runway.com/research/introducing-gwm-worlds-2)

<sub>最后更新于 2026-12-22。</sub>
