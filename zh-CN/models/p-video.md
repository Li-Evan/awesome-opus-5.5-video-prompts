# P-Video

[← 全部模型](../../README.zh-CN.md) · [English](../../models/p-video.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=p-video&lang=zh)

> Pruna 面向 API 调用的低价有声视频模型。2 版支持文字、图片、音频输入，最长 20 秒；2 Pro 基于 MiniMax H3。

| | |
|---|---|
| **最新版本** | 2 / 2 Pro |
| **发布时间** | 2026-09 |
| **状态** | 可用 |
| **厂商** | Pruna AI |
| **哪里能用** | Pruna API |
| **价格** | 2 版 720p $0.025/秒（草稿 $0.015）；2 Pro $0.01/秒起 |
| **单条时长** | 2 版 1–20 秒；2 Pro 5–15 秒 |
| **分辨率** | 2 版 720p/1080p；2 Pro 原生 480p/768p，可超分到 4K |
| **声音** | 自带声音；2 版还能用音频驱动 |
| **输入方式** | 纯文字, 图生视频, 多参考素材 |

默认开启提示词扩写。发布月份取自 Artificial Analysis 对 2 Pro 的记录。

## P-Video 提示词怎么写

**公式**

```text
[主体]在[环境]里[动作]。[景别和运镜]。[风格]。[光线和氛围]。Audio: [声音]。
```

**要这样写**

- 写齐主体、动作、环境、镜头、风格和氛围。
- 镜头写具体：角度、运动方式、速度。
- 像官方示例那样，最后用一句 Audio: 交代声音。

**别这样写**

- 提示词里前后矛盾。
- 说法含糊抽象，结果就难预料。

[官方提示指南 ↗](https://www.pruna.ai/blog/prompting-guide-vision) · [P-Video ↗](https://www.pruna.ai/p-video-2)

<sub>最后更新于 2026-12-22。</sub>
