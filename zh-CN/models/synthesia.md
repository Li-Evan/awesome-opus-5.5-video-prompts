# Synthesia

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
| **输入方式** | 纯文字、多参考素材 |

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

本站按官方写法写的语法示例，效果因次而异。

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

## 社区案例（5）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/synthesiaIO/status/2098023689669300281"><img src="https://pbs.twimg.com/amplify_video_thumb/2098023430863925255/img/o-93taZOfCw-VUAj?format=webp&amp;name=small" alt="Express-3 发布片：讲解员当场变卡通科学家" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=synthesiaio-300281&amp;lang=zh">Express-3 发布片：讲解员当场变卡通科学家</a></b><br><sub>Synthesia Express-3 · @synthesiaIO · 🔖 63</sub><br>木墙办公室里的讲解员变成实验室里的 3D 卡通科学家，另一位讲解员换了几身衣服，最后在 Avatar Builder 里按一句描述生成青蓝色毛怪吉祥物。Synthesia 用它发布 Express-3，并称它也能按提示词或预设做风格化角色。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/synthesiaIO/status/2122335099211620492"><img src="https://pbs.twimg.com/amplify_video_thumb/2122334887487164416/img/hKL266lAUmRfBsvk?format=webp&amp;name=small" alt="风暴帆船与美人鱼开场的入职短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=synthesiaio-620492&amp;lang=zh">风暴帆船与美人鱼开场的入职短片</a></b><br><sub>Synthesia Syren · @synthesiaIO · 🔖 1</sub><br>雾海礁石上的美人鱼、云雾中的黑色船影、风雨里昏暗的甲板和办公室里的两名同事，都出现在这支电影感的新员工入职片里。Synthesia 用自家 AI 视频智能体 Syren 制作。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/synthesiaIO/status/2109643938097430746"><img src="https://pbs.twimg.com/amplify_video_thumb/2109643882367438849/img/64i_l8vhZzAaOPUl?format=webp&amp;name=small" alt="Syren 混剪：从电视购物到像素格斗" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=synthesiaio-430746&amp;lang=zh">Syren 混剪：从电视购物到像素格斗</a></b><br><sub>Synthesia Syren · @synthesiaIO · 🔖 13</sub><br>混剪从马卡龙色的电视购物主持人、1940 年代黑白电台播音员，一路切到动态大字、雨夜霓虹街、播客对谈和像素风选角界面。Synthesia 称整条视频都由按提示词做视频的工具 Syren 生成。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/synthesiaIO/status/2123047303376155044"><img src="https://pbs.twimg.com/amplify_video_thumb/2123047241858351104/img/0uCjRrbEM1Y8zTJt?format=webp&amp;name=small" alt="同一座灯塔，Syren 的十种动画风格" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=synthesiaio-155044&amp;lang=zh">同一座灯塔，Syren 的十种动画风格</a></b><br><sub>Synthesia Syren · @synthesiaIO · 🔖 2</sub><br>竖屏卡片里灯塔、帆船和落日不变，依次换成黏土、蓝图、合成波霓虹、剪纸、热成像、字符画、孔版印刷、赛璐璐动画、液态铬和皮影风。Synthesia 称各版本之间只改了对画风的描述。</td><td width="33%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/vriparbelli/status/2108557441529229803"><img src="https://pbs.twimg.com/amplify_video_thumb/2108556450561716224/img/umR3MgrSAscSO5gg?format=webp&amp;name=small" alt="黏土风小人分步讲解抹茶" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=vriparbelli-229803&amp;lang=zh">黏土风小人分步讲解抹茶</a></b><br><sub>Synthesia Syren · @vriparbelli · 🔖 1</sub><br>系着围裙的黏土风小人依次讲抹茶的好处、要用的器具和打抹茶的步骤，暖色微缩场景上叠着文字标签。这是用 Synthesia 视频智能体 Syren 做的示例。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
