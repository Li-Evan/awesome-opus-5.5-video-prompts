# Boreal

[← 全部模型](../../README.zh-CN.md) · [English](../../models/boreal.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=boreal&lang=zh)

> Creatify 主打广告的视频模型，在 MiniMax H3 上做后训练。按文字、首尾帧或参考素材生成 1–15 秒有声视频。

| | |
|---|---|
| **最新版本** | H3 |
| **发布时间** | 2026-09-28 |
| **状态** | 可用 |
| **厂商** | Creatify |
| **哪里能用** | Creatify 平台和 API |
| **价格** | 每秒 $0.04 / $0.12 / $0.26（768p/1088p/2K） |
| **单条时长** | 1–15 秒（默认 10 秒） |
| **分辨率** | 768p、1088p、2K |
| **声音** | 有对白和音效 |
| **输入方式** | 纯文字, 图生视频, 多参考素材 |

旧版 Boreal 在 720p 下最长 60 秒，每秒约 1 美分。走 API 时，只要带参考图或参考视频，价格约为原来的 4 倍。

## Boreal 提示词怎么写

**公式**

```text
[主体][动作]。镜头：[运镜]。[说话人]说“[台词]”。声音：[音效]。
```

**要这样写**

- 写清主体、动作、镜头，以及台词和声音。
- 用参考素材时按类型和顺序称呼：Image 1、Video 1、Audio 1。
- 默认按广告风格改写提示词；做别的内容，把 prompt_enhancement 设成 general 或 none。

[官方提示指南 ↗](https://docs.creatify.ai/api-documentation/boreal/model-boreal-h3) · [Boreal ↗](https://labs.creatify.ai/models/boreal-h3)

<sub>最后更新于 2026-12-22。</sub>
