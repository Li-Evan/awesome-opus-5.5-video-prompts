# Grok Imagine（Grok Imagine）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/grok-imagine.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=grok-imagine&lang=zh)

> 用文字、图片、最多 14 张参考图或预设音色生成 1 到 15 秒的有声视频，Lite 版最便宜。改视频和续写还得用旧版模型。

| | |
|---|---|
| **最新版本** | 1.5 / 1.5 Lite |
| **发布时间** | 2026-06-16 |
| **状态** | 可用 |
| **厂商** | SpaceXSI（xAI） |
| **哪里能用** | grok.com/imagine、Grok App、xAI API |
| **价格** | API 按秒计费：1.5 版 0.08–0.25 美元，Lite 版 0.02–0.14 美元 |
| **单条时长** | 1–15 秒 |
| **分辨率** | 480p–1080p；参考图模式最高 720p |
| **声音** | 对口型台词、音效和环境声，可关闭 |
| **输入方式** | 纯文字, 图生视频, 多参考素材, 视频输入与编辑 |

改视频和续写要用旧版 grok-imagine-video（最高 720p）。xAI 的文档现在署名 SpaceXSI。

## Grok Imagine 提示词怎么写

**公式**

```text
[景别]：[主体] 在 [地点] [动作]。镜头[怎么动]。[光线]。
声音：[环境声、音效]。[谁] 说：“[台词]”
参考图写法：<IMAGE_0> 里的[人]拿着 <IMAGE_1> 里的[东西][动作]，用 <AUDIO_0> 的声音说：“[台词]”
```

**要这样写**

- 文生视频除了动作，把运镜、光线和声音也写上。
- 参考图多时，每张只给一个角色、一个固定位置，人别太多，道具别动。
- 图片写作 <IMAGE_0>、<IMAGE_1>……（固定首帧算 <IMAGE_0>），音色写作 <AUDIO_0> 到 <AUDIO_2>。
- 做关键帧时先出一张图，其余几张在它上面改，场景才对得上。
- 想做循环视频，首帧和尾帧用同一张图。
- 改视频时写清哪里要变、哪里保持不变。

**别这样写**

- 图生视频别设画幅，设了也会被忽略。
- 别给 Lite 版传参考图或音色，它只支持文字和单张图。
- 参考图模式最高 720p，别指望 1080p。
- 别指望传自己的录音当音色，公开接口只能选预设声音。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**运镜、光线、声音用大白话写出来，再加一句带引号的台词。**

```text
A barber trims a sleepy man's beard in a small neon-lit shop at night. The camera slides slowly from the mirror to the chair. The barber taps the man's shoulder and says, "You're late, kid." Clippers buzz, rain ticks on the window.
```

**每个参考素材只管一件事：人、产品、声音。**

```text
The woman from <IMAGE_0> stands at a kitchen counter, lifts the steel thermos from <IMAGE_1> and unscrews the lid so steam curls up. Looking at the camera, she says with the voice from <AUDIO_0>: "Still hot after twelve hours."
```

[官方提示指南 ↗](https://docs.x.ai/developers/model-capabilities/video/overview) · [Grok Imagine ↗](https://x.ai/news/grok-imagine-video-1-5)

## 社区案例（8）

### 🎬 叙事短片与电影感

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/dvorahfr/status/2029112532204498969"><img src="https://pbs.twimg.com/amplify_video_thumb/2029110715282243584/img/oIHtLLllCyRKPIdW.jpg" alt="手绘小孩在林间池边说法语" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dvorahfr-498969&amp;lang=zh">手绘小孩在林间池边说法语</a></b><br><sub>Grok Imagine · @dvorahfr · 🔖 345</sub><br>两个手绘素描风的小孩在池边相遇聊天，又和一只狐狸走进树林。作者在 Grok Imagine 里生成图片、做成动画再续写，称用母语写提示词、没要对白，模型也自己配了法语，后来换英文提示词就成了英文对白。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/dvorahfr/status/2031360154969534591"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2031360101915791360/pu/img/0L2RCMIevGwOhIAQ.jpg" alt="落日山巅展开金翼的天使" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dvorahfr-534591&amp;lang=zh">落日山巅展开金翼的天使</a></b><br><sub>Grok Imagine · @dvorahfr · 🔖 124</sub><br>身披长袍、背生双翼的女子立在落日山巅，镜头缓缓绕向一侧。图片和视频都在 Grok Imagine 里生成，再用一句向右摇镜的指令续写。</td><td width="33%" valign="top"><a href="https://x.com/Huff4Congress/status/2091703665216065863"><img src="https://pbs.twimg.com/amplify_video_thumb/2091703440850206720/img/ZolhE_KoWNT6jDEK.jpg" alt="四分钟讲完奥德修斯与喀耳刻" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=huff4congress-065863&amp;lang=zh">四分钟讲完奥德修斯与喀耳刻</a></b><br><sub>Grok Imagine · @Huff4Congress · 🔖 47</sub><br>真人风格短片跟着奥德修斯走过橄榄林、猪圈和喀耳刻的石殿。作者称只给了 Grok 一条很短的要求：拍一部约四分钟、足以拿大奖的片子。</td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/aimikoda/status/2128465932389330977"><img src="https://pbs.twimg.com/amplify_video_thumb/2128465511767855104/img/Emzb2M3jQdtldH6L.jpg" alt="白发精灵剑士变身猫形战士" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aimikoda-330977&amp;lang=zh">白发精灵剑士变身猫形战士</a></b><br><sub>Grok Imagine · @aimikoda · 🔖 314</sub><br>动漫精灵横刀出鞘，被淡绿色能量流吞没，再现身时已披上猫形战甲。用 Grok Imagine 图生视频制作，提示词在帖子串里公开。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aimikoda-334711&amp;lang=zh">精灵弓手拉弓的快切特写</a></b><br><sub>Grok Imagine · @aimikoda · 🔖 118</sub><br>银发精灵穿过幽暗森林，听到动静后拉开刻着符文的黑弓，几乎全程用大特写和急推镜头呈现。Grok Imagine 文生视频，分段写好的提示词随帖公开。</td><td width="33%"></td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/venturetwins/status/2048087980913648120"><img src="https://pbs.twimg.com/amplify_video_thumb/2048087816878665728/img/Mc8bgrwhI34OHA2g.jpg" alt="三段逼真短片实测说话对口型" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=venturetwins-648120&amp;lang=zh">三段逼真短片实测说话对口型</a></b><br><sub>Grok Imagine · @venturetwins · 🔖 219</sub><br>办公桌旁的上班族、日本小巷里的制服学生、抱着长毛猫的男子，三段都带台词和环境声。作者试用更新后的 Grok Imagine 视频生成，称每段都是一次出片。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/dvorahfr/status/2107161388367938035"><img src="https://pbs.twimg.com/amplify_video_thumb/2107161243219853313/img/WTEPjK-Jc-6C0I2G.jpg" alt="地面视角看暴躁小毛鸡" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dvorahfr-938035&amp;lang=zh">地面视角看暴躁小毛鸡</a></b><br><sub>Grok Imagine · @dvorahfr · 🔖 12</sub><br>圆滚滚的 3D 小鸡昂首阔步，跟黄色小对手掐架，又和飞过的蜻蜓对峙，全程贴地拍摄。作者从一句简短提示词起步，在 Grok Imagine 里约一小时做完。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/KnightWorlds/status/2115786168985870531"><img src="https://pbs.twimg.com/amplify_video_thumb/2115785431933444096/img/l60Q96XKSFOROJno.jpg" alt="镜头在静止的骑士册封油画里游走" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=knightworlds-870531&amp;lang=zh">镜头在静止的骑士册封油画里游走</a></b><br><sub>Grok Imagine · @KnightWorlds · 🔖 16</sub><br>一幅女王册封跪地骑士的古典油画变成静止的立体场景，镜头推进去绕着看。作者把画上传给 Grok Imagine，公开的提示词要求画中一切不动、只动视角。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
