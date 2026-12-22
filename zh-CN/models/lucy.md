# Lucy

[← 全部模型](../../README.zh-CN.md) · [English](../../models/lucy.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=lucy&lang=zh)

> Decart 的实时改视频模型。打字说要换什么、加什么、改成什么风格（可附参考图），它直接改实时的 720p 画面。

| | |
|---|---|
| **最新版本** | 2.6 |
| **发布时间** | 2026-11-05 |
| **状态** | 可用 |
| **厂商** | Decart |
| **哪里能用** | Decart API；新账号有免费额度 |
| **价格** | 实时 $0.02/秒（fast 模式 $0.04）；离线任务 $0.04/秒 |
| **单条时长** | 实时流式处理 |
| **分辨率** | 720p |
| **声音** | — |
| **输入方式** | 视频输入与编辑, 多参考素材 |

提示词增强默认开启；自锚定功能让长会话不容易跑偏。lucy-latest 指向 2.6。

## Lucy 提示词怎么写

**公式**

```text
[命令词] [改哪里] [改成什么]。The output will show [改后的结果]，[画面里原有的一两样东西]。
```

**要这样写**

- 开头用命令词：换人用 Substitute，换衣服用 Swap，换背景用 Set the background，另有 Add、Replace、Remove、Restyle；再写改哪里、改成什么。
- 写看得见的细节：颜色、材质、数量、位置。
- 提示词别太长：英文约 750 个字符，其他语言可能更少。
- 要改的目标保持在画面里，光线足、容易分辨。
- 给了参考图，也要写清取图里的什么、放到哪里。

**别这样写**

- 要求按顺序做一串动作，或在某一刻做出反应。
- 只靠氛围词、抽象词。

[官方提示指南 ↗](https://docs.platform.decart.ai/models/realtime/lucy-2.6-prompting) · [Lucy ↗](https://decart.ai/lucy)

<sub>最后更新于 2026-12-22。</sub>
