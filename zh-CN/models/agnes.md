# Agnes Video

[← 全部模型](../../README.zh-CN.md) · [English](../../models/agnes.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=agnes&lang=zh)

> 新加坡 Sapiens Technology 旗下 Agnes AI 的视频模型。3.0 预览版只支持文生视频，最长 15 秒、1080p、带声音；2.5 还支持首尾帧和参考素材。

| | |
|---|---|
| **最新版本** | 3.0 Preview |
| **发布时间** | 2026-12 |
| **状态** | 预览 |
| **厂商** | Agnes AI |
| **哪里能用** | Agnes 开放平台 API |
| **价格** | API：3.0 为 $0.08/秒；2.5 为 $0.025/秒起 |
| **单条时长** | 3.0 最长 15 秒；2.5 为 4–12 秒 |
| **分辨率** | 3.0 为 1080p；2.5 为 720p–2K |
| **声音** | 带声音 |
| **输入方式** | 纯文字, 图生视频, 多参考素材 |

据 Artificial Analysis 记录，3.0 基于 MiniMax H3，2.5 基于 LTX-2.5。提示词指南针对 2.5。

## Agnes Video 提示词怎么写

**公式**

```text
[主体和场景]。[动作与变化]。镜头：[运镜或景别]。风格：[光线、颜色、氛围]。声音：[环境声或动作声]。保持[不能变的部分]。
```

**要这样写**

- 按顺序写：主体和场景、动作、镜头、风格、声音、要保持不变的部分。
- 运镜或景别写明白：推、摇、跟拍、固定机位。
- 参考模式里点名每个素材和用途，如 Use <Picture 1> as the character reference。

**别这样写**

- 只传素材，不说怎么用。

[官方提示指南 ↗](https://wiki.agnes-ai.com/en/docs/agnes-video-25) · [Agnes Video ↗](https://platform.agnes-ai.com)

<sub>最后更新于 2026-12-22。</sub>
