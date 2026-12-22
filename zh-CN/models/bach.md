# BACH

[← 全部模型](../../README.zh-CN.md) · [English](../../models/bach.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=bach&lang=zh)

> Video Rebirth 的有声视频模型。按文字或首尾帧生成 5–16 秒，带参考素材最长 30 秒，还能改现成视频。

| | |
|---|---|
| **最新版本** | 1.0 Pro |
| **发布时间** | 2026-10 |
| **状态** | 可用 |
| **厂商** | Video Rebirth |
| **哪里能用** | bach.art 网站和 API |
| **价格** | API 每秒 $0.03 / $0.12 / $0.24（480p/1080p/4K） |
| **单条时长** | 5–16 秒；参考生成 4–30 秒 |
| **分辨率** | 480p、1080p、4K |
| **声音** | 原生声音，默认开启 |
| **输入方式** | 纯文字, 图生视频, 多参考素材, 视频输入与编辑 |

Bach-1.0-Pro、-Ads、-Film 参数相同，只是画面风格不同。参考视频的时长也计费。所附提示词指南写于 1.0 Pro 发布之前。

## BACH 提示词怎么写

**公式**

```text
[场景]里，[主体][动作]。镜头：[运镜]。风格：[画面风格]。
```

**要这样写**

- 写清主体、动作、场景、镜头和风格。
- 给了首帧图，重点写要变的部分：动作、镜头、环境。
- 用 @Image1、@Video1、@Audio1 指代素材，写清它们之间的关系。

**别这样写**

- 复述首帧图里已经有的细节。
- 只罗列素材，不说各自干什么用。

[官方提示指南 ↗](https://www.videorebirth.com/blog/bach-image-to-video-prompt-guide) · [BACH ↗](https://www.videorebirth.com/bach)

<sub>最后更新于 2026-12-22。</sub>
