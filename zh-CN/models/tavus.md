# Tavus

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
| **输入方式** | 纯文字、图生视频、多参考素材 |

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

本站按官方写法写的语法示例，效果因次而异。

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

## 社区案例（4）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/tavus/status/2098478822425546784"><img src="https://pbs.twimg.com/amplify_video_thumb/2098474881407234048/img/fZj_hv6m03Y_1NvA?format=webp&amp;name=small" alt="一张图做出的卡通数字人 Charlie" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tavus-546784&amp;lang=zh">一张图做出的卡通数字人 Charlie</a></b><br><sub>Tavus Phoenix-4.5 · @tavus · 🔖 59</sub><br>复古桌面窗口里，3D 卡通男孩 Charlie 对着镜头说话，切成日漫、黏土等画风，再带出一批卡通、动漫和动物角色。Tavus 称 Phoenix-4.5 只要一张图就能做出可以实时对话的角色。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tavus-152627&amp;lang=zh">Image-to-Replica：一张图变成能聊天的人</a></b><br><sub>Tavus Phoenix-4 · @tavus · 🔖 833</sub><br>动效发布片先演示上传头像、挑声音，再铺开一批视频通话窗口，里面有卡通、插画和写实角色。Tavus 称吉祥物或 AI 设计的脸，只要一张图就能做成能对话的数字人，走的是同一套 Phoenix-4 流程。</td><td width="33%"></td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/tavus/status/2115896850117226680"><img src="https://pbs.twimg.com/amplify_video_thumb/2115893348070457344/img/6gHS16LnbloumyMl?format=webp&amp;name=small" alt="一句话生成的角色挨个自我介绍" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tavus-226680&amp;lang=zh">一句话生成的角色挨个自我介绍</a></b><br><sub>Tavus · @tavus · 🔖 14</sub><br>卡通主持人欢迎四位新角色：语言老师、日漫风面试教练、酒店前台和入职向导，画风各不相同，挨个介绍自己的工作。Tavus 称这些角色在 Face Studio 里只靠文字描述生成，没有拍任何人，还能实时对话。</td><td width="33%" valign="top"><a href="https://x.com/tavus/status/2105704783185375402"><img src="https://pbs.twimg.com/amplify_video_thumb/2105704554277011456/img/Dc16oatgzqaFk1A4?format=webp&amp;name=small" alt="Griffin 看着手里的魔方实时指导" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tavus-375402&amp;lang=zh">Griffin 看着手里的魔方实时指导</a></b><br><sub>Tavus Griffin · @tavus · 🔖 524</sub><br>男人对着笔记本拧魔方，视频窗口里的 AI 教练盯着他手上的魔方一步步口头指挥，部分片段两倍速播放。Tavus 称这位教练是 Griffin 模型，能边说边看，他停下来思考时就安静等着。</td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
