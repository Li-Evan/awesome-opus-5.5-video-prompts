# Synthesia（Synthesia）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/synthesia.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=synthesia&lang=zh)

> 把稿子或一句需求做成数字人讲解视频，有 240 多个现成形象、140 多种语言；Syren 助手还能按提示词做动态图形和电影感短片。

| | |
|---|---|
| **最新版本** | Express-3 |
| **发布时间** | 2026-07-15 |
| **状态** | 可用 |
| **厂商** | Synthesia |
| **哪里能用** | synthesia.io 网页版、API、ChatGPT 和 Claude 连接器 |
| **价格** | 免费版每月 500 积分；Starter 每月 19 美元，Pro 89 美元 |
| **单条时长** | 单场景最长 5 分钟，整片最长 4 小时 |
| **分辨率** | 1080p |
| **声音** | AI 配音、背景音乐 |
| **输入方式** | 纯文字, 多参考素材 |

## Synthesia 提示词怎么写

**公式**

```text
Syren 提示词：
给[受众]做一条[时长]的[16:9 / 9:16 / 1:1]视频，讲[主题]。
看完观众能[做到什么]。
语气：[语气]。风格：[动态图形 / 电影感 / 卡通 / 数字人出镜]。
必须包含：[关键信息]。

导入脚本：
[第一个场景的台词]

[第二个场景的台词]
```

**要这样写**

- “导入脚本”一字不改；场景之间按两次 Shift+Enter。
- 数字和单位按读法写全，比如“mg”写成“milligrams”。
- 人名、品牌读不准就用发音工具修。
- 提示词里写明时长；成片语言跟提示词一致。
- 在 Syren 里用 [warmly]、[short pause] 这类方括号提示语气和停顿。

**别这样写**

- 别把几个话题塞进一个场景（通用经验）。
- 别依赖手势标签，只有旧款形象支持。
- Syren 里的对话别超过两个人。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**导入脚本：两处空行把它分成三个场景。**

```text
Welcome to the night shift. Before you clock in, check three things: your badge, your radio and your torch.

If the radio is flat, swap the battery at the desk. Do not borrow one from a colleague's locker.

Questions? Ask Dana at the front desk, or message the safety channel.
```

**Syren 提示词：时长、画幅、内容、语气、画面和声音。**

```text
A 60-second square (1:1) video for café staff about allergen labels. Explain the three coloured stickers, where each one goes and what to tell a guest who asks. Calm, friendly tone. Clean motion graphics on an off-white background, a casual stock presenter, no music.
```

[官方提示指南 ↗](https://docs.synthesia.io/docs/script) · [Synthesia ↗](https://www.synthesia.io)

<sub>最后更新于 2026-12-22。</sub>
