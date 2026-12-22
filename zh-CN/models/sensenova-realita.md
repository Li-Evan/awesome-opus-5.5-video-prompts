# SenseNova-Realita

[← 全部模型](../../README.zh-CN.md) · [English](../../models/sensenova-realita.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=sensenova-realita&lang=zh)

> 商汤的实时数字人模型。给一张参考图，就能实时生成会说话的人物，可用文字、音频或参考音色驱动，中途还能换动作。

| | |
|---|---|
| **最新版本** | 1.0 |
| **发布时间** | 2026-12 |
| **状态** | 可用 |
| **厂商** | 商汤 |
| **哪里能用** | 代码和权重开放（GitHub、Hugging Face） |
| **价格** | 权重免费，自行部署 |
| **单条时长** | 连续生成，最长 24 小时 |
| **分辨率** | 768p 或 544p，24 fps |
| **声音** | 生成说话声，口型对得上 |
| **输入方式** | 图生视频, 多参考素材 |

代码为 Apache 2.0；权重沿用 MiniMax H3 社区许可（美国、欧盟、英国、韩国需经 MiniMax 授权）。LightX2V 实测中，4 张（544p）或 8 张（768p）RTX 5090 能实时生成；用 FP8 预设时，两个带音频输入的模式单卡也能跑。

## SenseNova-Realita 提示词怎么写

**公式**

```text
global_text: <Subject 1> 是[身份、衣着、构图、光线、背景]。
motion_text: [Shot 1] Static Shot. <Subject 1>，[同样的外观]。[一个动作]并保持住。[不说话 / 说一句台词]，面向镜头。
```

**要这样写**

- 身份、外观、构图、光线、背景写进 global_text，那里不写动作。
- 每段 motion_text 只换动作和台词，其余原样保留。
- 幅度大、轮廓清楚的双臂上身动作最稳。
- 快速换姿势按 17 帧一段切；说话手势用约 3.5 秒一段。

**别这样写**

- 写“像拿着一把剑”这类话，模型常常真画出一把剑。
- 构图或宽袖把手和手肘挡住。

[官方提示指南 ↗](https://github.com/OpenSenseNova/SenseNova-Realita/blob/main/docs/prompt_switching.md) · [SenseNova-Realita ↗](https://www.sensenova.ai/realita)

<sub>最后更新于 2026-12-22。</sub>
