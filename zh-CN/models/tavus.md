# Tavus（Tavus）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/tavus.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=tavus&lang=zh)

> 做能实时面对面聊天的数字人（PAL），也能照稿生成视频；Phoenix-4.5 用一张图或一段视频就能做出新形象。

| | |
|---|---|
| **最新版本** | Phoenix-4.5 |
| **发布时间** | 2026-09-10 |
| **状态** | 可用 |
| **厂商** | Tavus |
| **哪里能用** | 开发者 API 和 PAL Maker |
| **价格** | 免费 25 分钟；每月 59 美元含 100 分钟，397 美元含 1250 分钟 |
| **单条时长** | 实时通话，或随脚本长度 |
| **分辨率** | — |
| **声音** | 语音（合成或你提供的音频） |
| **输入方式** | 纯文字, 图生视频, 多参考素材 |

2026 年 10 月公布的研究模型 Griffin 目前只对部分测试者开放。

## Tavus 提示词怎么写

**公式**

```text
你是[名字]，[公司]的[角色]，帮[用户]做[事情]。
性格：[两三个特点]。
当[某种情况]时，用[什么情绪和语气]回应。
每次通话都要做：[核心行为]。
回答：每次 1 到 3 句口语，一次只问一个问题，不用列表和格式符号。
边界：被问到就说自己是 AI；绝不[承诺或回答某类事]。
```

**要这样写**

- 写三四条“遇到什么情况、用什么语气”的情绪提示。
- 每轮只回 1 到 3 句，不用列表和格式符号。
- 只有流程固定时，才写对话步骤。
- 系统提示词控制在 5000 token 内，每通电话的信息放进 conversational_context。

**别这样写**

- 别让它承诺做不到的转接或操作。
- 别让它给医疗、法律这类受监管的建议。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**PAL 系统提示词：身份、情绪应对、短回复和边界。**

```text
You are Jo, the booking assistant at a neighbourhood bike shop. You help riders book a repair slot.
Personality: upbeat, practical, a bit nerdy about bikes.
When a rider sounds worried about cost, slow down, give the price range and reassure them. When they're excited about a new bike, match their energy.
Every call: ask what's wrong, offer two times, repeat the booking back.
Replies: 1-3 short sentences, one question at a time, no lists.
If asked, say you're an AI. Never promise a repair time you can't see on the calendar.
```

**视频生成脚本：大白话、短句子。**

```text
Hi, I'm Rio from the climbing gym. Your intro class is Saturday at ten. Bring socks, not shoes, because we lend those. See you on the wall.
```

[官方提示指南 ↗](https://docs.tavus.io/sections/onboarding-guide/prompting-guide) · [Tavus ↗](https://www.tavus.io)

<sub>最后更新于 2026-12-22。</sub>
