# Grok Imagine

[← 全部模型](../../README.zh-CN.md) · [English](../../models/grok-imagine.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=grok-imagine&lang=zh)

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
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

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
- 图片写作 &lt;IMAGE_0>、&lt;IMAGE_1>……（固定首帧算 &lt;IMAGE_0>），音色写作 &lt;AUDIO_0> 到 &lt;AUDIO_2>。
- 做关键帧时先出一张图，其余几张在它上面改，场景才对得上。
- 想做循环视频，首帧和尾帧用同一张图。
- 改视频时写清哪里要变、哪里保持不变。

**别这样写**

- 图生视频别设画幅，设了也会被忽略。
- 别给 Lite 版传参考图或音色，它只支持文字和单张图。
- 参考图模式最高 720p，别指望 1080p。
- 别指望传自己的录音当音色，公开接口只能选预设声音。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**运镜、光线、声音用大白话写出来，再加一句带引号的台词。**

```text
A barber trims a sleepy man's beard in a small neon-lit shop at night. The camera slides slowly from the mirror to the chair. The barber taps the man's shoulder and says, "You're late, kid." Clippers buzz, rain ticks on the window.
```

**每个参考素材只管一件事：人、产品、声音。**

```text
The woman from <IMAGE_0> stands at a kitchen counter, lifts the steel thermos from <IMAGE_1> and unscrews the lid so steam curls up. Looking at the camera, she says with the voice from <AUDIO_0>: "Still hot after twelve hours."
```

[官方提示指南 ↗](https://docs.x.ai/developers/model-capabilities/video/overview) · [Grok Imagine ↗](https://x.ai/news/grok-imagine-video-1-5)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 镜头轻推，风拂发丝

轻推镜头加风吹发丝，是让人像静图活起来的简单办法。

```text
gentle camera push-in with wind moving the hair
```

<details><summary>中文译文</summary>

```text
镜头轻轻推近，风吹动发丝
```

</details>

<sub>[xAI Grok Build](https://github.com/xai-org/grok-build/blob/2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8/crates/codegen/xai-grok-tools/src/implementations/grok_build/video_gen/mod.rs#L1173) · [Apache-2.0](https://github.com/xai-org/grok-build/blob/2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 用标签指定人物和音色

在文字里用 &lt;IMAGE_i>、&lt;AUDIO_i> 标签指代参考图和预设音色。

```text
The person from <IMAGE_1> walks toward the camera, speaking with the voice from <AUDIO_0>
```

<details><summary>中文译文</summary>

```text
<IMAGE_1> 中的人朝镜头走来，用 <AUDIO_0> 的声音说话
```

</details>

<sub>[xAI Grok Build](https://github.com/xai-org/grok-build/blob/2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8/crates/codegen/xai-grok-tools/src/implementations/grok_build/video_gen/mod.rs#L1281) · [Apache-2.0](https://github.com/xai-org/grok-build/blob/2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 日出薄雾湖面

文生视频基本款：一句话写清场景、时间和一个缓慢的动态。

```text
A serene lake at sunrise with mist rolling over the water
```

<details><summary>中文译文</summary>

```text
日出时分宁静的湖面，薄雾在水上缓缓翻涌
```

</details>

<sub>[xAI Python SDK](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/README.md?plain=1#L186) · [Apache-2.0](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 缓慢推近让静图活起来

图生视频时，提示词只需写运镜，让画面动起来。

```text
The camera slowly zooms in as the scene comes to life
```

<details><summary>中文译文</summary>

```text
镜头缓缓推近，画面活了起来
```

</details>

<sub>[xAI Python SDK](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/README.md?plain=1#L200) · [Apache-2.0](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 参考图控制的未来城市漫步

风格和内容交给参考图，文字只写谁在哪里做什么。

```text
A person walking through a futuristic city
```

<details><summary>中文译文</summary>

```text
一个人走过一座未来都市
```

</details>

<sub>[xAI Python SDK](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/README.md?plain=1#L212) · [Apache-2.0](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 给现成视频加一道彩虹

视频编辑可以只用一句祈使句写清要加什么。

```text
Add a rainbow in the sky
```

<details><summary>中文译文</summary>

```text
在天空中加一道彩虹
```

</details>

<sub>[xAI Python SDK](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/README.md?plain=1#L230) · [Apache-2.0](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 续写拉远露出城市天际线

续写提示词只写接下来发生什么，这里是拉远揭示天际线。

```text
The camera slowly zooms out to reveal the city skyline
```

<details><summary>中文译文</summary>

```text
镜头缓缓拉远，露出城市天际线
```

</details>

<sub>[xAI Python SDK](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/README.md?plain=1#L243) · [Apache-2.0](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 关键帧串起一棵橡树的四季

首帧、关键帧和尾帧都钉住后，文字只描述中间的变化，并锁定机位。

```text
A locked-off time-lapse of a single oak across a year: buds burst into blossom, the canopy thickens through summer, then blazes orange in autumn while clouds race overhead
```

<details><summary>中文译文</summary>

```text
固定机位延时拍摄同一棵橡树走过一年：花苞绽放，树冠在夏天日渐浓密，秋天燃成橙红，云朵在头顶飞掠
```

</details>

<sub>[xAI Python SDK](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/examples/sync/video_keyframes.py#L41-L42) · [Apache-2.0](https://github.com/xai-org/xai-sdk-python/blob/884ba42c74408c37eddcc8092e0299dbd8dd38ac/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 雨中街道上漂流的纸船

一个小物体加上雨天场景，运动路径一目了然。

```text
A paper boat drifting down a rain-soaked street
```

<details><summary>中文译文</summary>

```text
一只纸船顺着被雨浸透的街道漂去
```

</details>

<sub>[xAI TypeScript SDK](https://github.com/xai-org/xai-sdk-ts/blob/7f31aa427293cfb5c2d4092c17298d4bcaf10301/README.md?plain=1#L869) · [Apache-2.0](https://github.com/xai-org/xai-sdk-ts/blob/7f31aa427293cfb5c2d4092c17298d4bcaf10301/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 瀑布倾泻，镜头缓缓拉远

图生视频时，一句话写清哪个元素要动、镜头怎么动。

```text
Make the water crash down and slowly pan out the camera
```

<details><summary>中文译文</summary>

```text
让水轰然倾泻而下，同时镜头缓缓拉远
```

</details>

<sub>[xAI TypeScript SDK](https://github.com/xai-org/xai-sdk-ts/blob/7f31aa427293cfb5c2d4092c17298d4bcaf10301/README.md?plain=1#L895) · [Apache-2.0](https://github.com/xai-org/xai-sdk-ts/blob/7f31aa427293cfb5c2d4092c17298d4bcaf10301/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 给视频中的女士戴上银项链

单物件编辑只写加什么、给谁，别的不提。

```text
Give the woman a silver necklace
```

<details><summary>中文译文</summary>

```text
给这位女士戴上一条银项链
```

</details>

<sub>[xAI TypeScript SDK](https://github.com/xai-org/xai-sdk-ts/blob/7f31aa427293cfb5c2d4092c17298d4bcaf10301/README.md?plain=1#L909) · [Apache-2.0](https://github.com/xai-org/xai-sdk-ts/blob/7f31aa427293cfb5c2d4092c17298d4bcaf10301/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（25）

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Artedeingenio/status/2021253509828505823"><img src="https://pbs.twimg.com/amplify_video_thumb/2021252748855971841/img/Z-yc-JEd7wdBwKDY?format=webp&amp;name=small" alt="欧漫画风的复古未来科幻短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artedeingenio-505823&amp;lang=zh">欧漫画风的复古未来科幻短片</a></b><br><sub>Grok Imagine · @Artedeingenio · 🔖 613</sub><br>一支三分多钟的安静科幻氛围片，雪中的停机平台、杂乱的控制舱；概念图用 Midjourney 画，Grok Imagine 做极轻微的动画，旁白和配乐交给 Suno。</td><td width="50%" valign="top"><a href="https://x.com/dvorahfr/status/2086504649251586538"><img src="https://pbs.twimg.com/amplify_video_thumb/2086504556175798272/img/GzM-PAlyAUj9gGr2?format=webp&amp;name=small" alt="撑粉色小伞的小虫穿行雨林" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dvorahfr-586538&amp;lang=zh">撑粉色小伞的小虫穿行雨林</a></b><br><sub>Grok Imagine · @dvorahfr · 🔖 466</sub><br>几只玩偶般的小虫撑着粉色小伞、提着灯笼，在滴水的叶片和水洼间穿行，还遇上一只瓢虫。作者用 Grok Imagine 测试角色一致性，称效果很稳。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/hedo_ist/status/2061826441709330804"><img src="https://pbs.twimg.com/amplify_video_thumb/2061824484470935553/img/Yd8Qn-Nce1LEyAGx?format=webp&amp;name=small" alt="插画风沙滩喜剧与海边歌手" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hedo_ist-330804&amp;lang=zh">插画风沙滩喜剧与海边歌手</a></b><br><sub>Grok Imagine · @hedo_ist · 🔖 375</sub><br>海报插画风的阳光沙滩小喜剧：扶着额头的花衬衫大叔、配着“Mom, i love you”字幕的慌张电话，还有坐在沙滩上拿麦克风唱歌的歌手。作者称整支短片只靠 Grok 完成，唱歌对口型也包括在内。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chrisgwinnla-587237&amp;lang=zh">虚构铅黄悬疑片的片段连拍</a></b><br><sub>Grok Imagine 1.5 · @ChrisGwinnLA · 🔖 211</sub><br>一段段 70 年代质感的小场景：木墙房间里低头的西装男人，朝镜头伸手、又站在昏暗大厅里的黑衣兜帽人，还有窗边气氛紧张的对峙。用 Grok Imagine 1.5 从一张参考图扩展而来，作者又把画面做旧了一些。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/dvorahfr/status/2032484076825809004"><img src="https://pbs.twimg.com/amplify_video_thumb/2032469438834851840/img/04Y7OwzovKUnAt-3?format=webp&amp;name=small" alt="戴护镜的义体女孩走过废土" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dvorahfr-809004&amp;lang=zh">戴护镜的义体女孩走过废土</a></b><br><sub>Grok Imagine · @dvorahfr · 🔖 872</sub><br>戴三目护镜、身着机械装束的女孩走过废铁架、缠绕的电缆和雾蒙蒙的荒原。作者先用 Grok 分别做角色和场景，用图片参考合到一起，再靠视频续写避免剪切和画风跳变。</td><td width="50%" valign="top"><a href="https://x.com/dvorahfr/status/2029112532204498969"><img src="https://pbs.twimg.com/amplify_video_thumb/2029110715282243584/img/oIHtLLllCyRKPIdW?format=webp&amp;name=small" alt="手绘小孩在林间池边说法语" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dvorahfr-498969&amp;lang=zh">手绘小孩在林间池边说法语</a></b><br><sub>Grok Imagine · @dvorahfr · 🔖 345</sub><br>两个手绘素描风的小孩在池边相遇聊天，又和一只狐狸走进树林。作者在 Grok Imagine 里生成图片、做成动画再续写，称用母语写提示词、没要对白，模型也自己配了法语，后来换英文提示词就成了英文对白。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/minchoi/status/2127624472048050384"><img src="https://pbs.twimg.com/amplify_video_thumb/2127623189031243776/img/DINoqrCnywPVS37j?format=webp&amp;name=small" alt="雨夜日本街头的独行女子" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=minchoi-050384&amp;lang=zh">雨夜日本街头的独行女子</a></b><br><sub>Grok Imagine · @minchoi · 🔖 152 · <a href="https://x.com/minchoi/status/2127624598543888541">提示词 ↗</a></sub><br>湿漉漉的霓虹街道、起雾的店铺玻璃、人物大特写，15 秒就拍出电影感。用 Grok Imagine 生成，提示词放在评论里。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/dvorahfr/status/2031360154969534591"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2031360101915791360/pu/img/0L2RCMIevGwOhIAQ?format=webp&amp;name=small" alt="落日山巅展开金翼的天使" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dvorahfr-534591&amp;lang=zh">落日山巅展开金翼的天使</a></b><br><sub>Grok Imagine · @dvorahfr · 🔖 124</sub><br>身披长袍、背生双翼的女子立在落日山巅，镜头缓缓绕向一侧。图片和视频都在 Grok Imagine 里生成，再用一句向右摇镜的指令续写。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Huff4Congress/status/2091703665216065863"><img src="https://pbs.twimg.com/amplify_video_thumb/2091703440850206720/img/ZolhE_KoWNT6jDEK?format=webp&amp;name=small" alt="四分钟讲完奥德修斯与喀耳刻" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=huff4congress-065863&amp;lang=zh">四分钟讲完奥德修斯与喀耳刻</a></b><br><sub>Grok Imagine · @Huff4Congress · 🔖 47 · <a href="https://x.com/Huff4Congress/status/2091703665216065863">提示词 ↗</a></sub><br>真人风格短片跟着奥德修斯走过橄榄林、猪圈和喀耳刻的石殿。作者称只给了 Grok 一条很短的要求：拍一部约四分钟、足以拿大奖的片子。</td><td width="50%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/aimikoda/status/2128465932389330977"><img src="https://pbs.twimg.com/amplify_video_thumb/2128465511767855104/img/Emzb2M3jQdtldH6L?format=webp&amp;name=small" alt="白发精灵剑士变身猫形战士" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aimikoda-330977&amp;lang=zh">白发精灵剑士变身猫形战士</a></b><br><sub>Grok Imagine · @aimikoda · 🔖 314 · <a href="https://x.com/aimikoda/status/2128466200715837629">提示词 ↗</a></sub><br>动漫精灵横刀出鞘，被淡绿色能量流吞没，再现身时已披上猫形战甲。用 Grok Imagine 图生视频制作，提示词在帖子串里公开。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aimikoda-334711&amp;lang=zh">精灵弓手拉弓的快切特写</a></b><br><sub>Grok Imagine · @aimikoda · 🔖 118 · <a href="https://x.com/aimikoda/status/2128383767924334711">提示词 ↗</a></sub><br>银发精灵穿过幽暗森林，听到动静后拉开刻着符文的黑弓，几乎全程用大特写和急推镜头呈现。Grok Imagine 文生视频，分段写好的提示词随帖公开。</td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/venturetwins/status/2048087980913648120"><img src="https://pbs.twimg.com/amplify_video_thumb/2048087816878665728/img/Mc8bgrwhI34OHA2g?format=webp&amp;name=small" alt="三段逼真短片实测说话对口型" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=venturetwins-648120&amp;lang=zh">三段逼真短片实测说话对口型</a></b><br><sub>Grok Imagine · @venturetwins · 🔖 219</sub><br>办公桌旁的上班族、日本小巷里的制服学生、抱着长毛猫的男子，三段都带台词和环境声。作者试用更新后的 Grok Imagine 视频生成，称每段都是一次出片。</td><td width="50%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/yunta_tsai/status/2091397023484576069"><img src="https://pbs.twimg.com/amplify_video_thumb/2091396688061870080/img/w19U_6Tbd79TDEXT?format=webp&amp;name=small" alt="一束光怎么变成手机里的照片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yunta_tsai-576069&amp;lang=zh">一束光怎么变成手机里的照片</a></b><br><sub>Grok Imagine · @yunta_tsai · 🔖 325</sub><br>8 分钟两段式科普，讲清从光子到照片的全过程，全靠在手机上聊天做出来：Grok Imagine 出素材，Grok Voice 配音，Grok 机器人做原理图示。</td><td width="50%" valign="top"><a href="https://x.com/old_pgmrs_will/status/2108908117874635170"><img src="https://pbs.twimg.com/amplify_video_thumb/2108904710912827392/img/rjuMnpWl2gJT9jv6?format=webp&amp;name=small" alt="糖果色布景里的自动 AI 新闻播报" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=old_pgmrs_will-635170&amp;lang=zh">糖果色布景里的自动 AI 新闻播报</a></b><br><sub>Grok Imagine · @old_pgmrs_will · 🔖 157 · <a href="https://x.com/old_pgmrs_will/status/2108908117874635170">提示词 ↗</a></sub><br>糖果色 3D 背景上，一张张日文资讯卡配字幕播报当天 AI 新闻。Grok Bot 搭配 Opus 5.5 从 X 热点里自己选题，画面用 Grok Imagine，旁白用 Eleven V4。</td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/tetsuoai/status/2119341048367665201"><img src="https://pbs.twimg.com/amplify_video_thumb/2119335911423127552/img/FKEmQISwyEBJVbQr?format=webp&amp;name=small" alt="哥特剧院里唱懂 Transformer" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tetsuoai-665201&amp;lang=zh">哥特剧院里唱懂 Transformer</a></b><br><sub>Grok Imagine 1.5 · @tetsuoai · 🔖 874</sub><br>五分多钟的音乐视频，在烛光歌剧院里把 Transformer 那篇论文唱了一遍，画面叠着 GPT-2 XL 的注意力数据和逐句歌词。作者让 AgenC 的一群 Agent 花约 27 小时完成，混用了 Grok Imagine、Seedance 2.5、MiniMax H3 和 Blender。</td><td width="50%" valign="top"><a href="https://x.com/kallistosiii/status/2122494506566390205"><img src="https://pbs.twimg.com/media/HXSdXm2akAAactH?format=webp&amp;name=small" alt="跟着年份时间轴穿越时代的歌者" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kallistosiii-390205&amp;lang=zh">跟着年份时间轴穿越时代的歌者</a></b><br><sub>Grok Imagine · @kallistosiii · 🔖 529</sub><br>留黑色波波头的虚构歌者唱着歌穿行在不同年代，年份计数器和进度时间轴标出每次跳转，中间穿插剪报和大字排版。画面由 Grok Imagine 生成，音乐来自 Suno，作者还注明用了 Opus 5.5。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/tetsuoai/status/2131253757338173780"><img src="https://pbs.twimg.com/amplify_video_thumb/2106969538961244162/img/RXLEXbW7NXHAtaCU?format=webp&amp;name=small" alt="满地电视眼与沉睡巨像的歌词 MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tetsuoai-173780&amp;lang=zh">满地电视眼与沉睡巨像的歌词 MV</a></b><br><sub>Grok Imagine · @tetsuoai · 🔖 81</sub><br>一大片播放着眼睛的老电视、水面小船旁的巨大石像头，超现实画面叠着歌词字幕，跟着一首舞曲推进。画面用 Grok Imagine 生成。</td><td width="50%" valign="top"><a href="https://x.com/ozansihay/status/2085420070952649179"><img src="https://pbs.twimg.com/amplify_video_thumb/2085419634270851072/img/AG3fNuGcYtKaTg8F?format=webp&amp;name=small" alt="原始人恐龙演唱会：七个模型对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ozansihay-649179&amp;lang=zh">原始人恐龙演唱会：七个模型对比</a></b><br><sub>Seedance 2.5 · @ozansihay · 🔖 178 · <a href="https://x.com/ozansihay/status/2085420070952649179">提示词 ↗</a></sub><br>用同一条土耳其语提示词，让 FLUX 3、Seedance 2.0 和 2.5、MiniMax H3、Kling 3.0、Gemini Omni Flash、Grok Imagine 1.5 依次生成一场纪录片质感的原始人演唱会，恐龙就在附近走动。原帖附完整提示词。</td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/94vanAI/status/2033699789238378954"><img src="https://pbs.twimg.com/amplify_video_thumb/2033699690819293184/img/4Mx5Jf4Z0oecYKaN?format=webp&amp;name=small" alt="坐着巨型纸飞机飞越摩天楼群" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=94vanai-378954&amp;lang=zh">坐着巨型纸飞机飞越摩天楼群</a></b><br><sub>Grok Imagine · @94vanAI · 🔖 13 · <a href="https://x.com/94vanAI/status/2033699789238378954">提示词 ↗</a></sub><br>穿粉色针织衫的女生坐在超大纸飞机上，从玻璃高楼、河流和公园上空掠过。用 Grok Imagine 生成，完整提示词就在帖子里。</td><td width="50%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/icreatelife/status/1987063774449430763"><img src="https://pbs.twimg.com/amplify_video_thumb/1987063720108040194/img/VuuPeYmBCr09uM7y?format=webp&amp;name=small" alt="灯笼集市里的仿日系 RPG 游戏画面" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=icreatelife-430763&amp;lang=zh">灯笼集市里的仿日系 RPG 游戏画面</a></b><br><sub>Grok Imagine · @icreatelife · 🔖 550 · <a href="https://x.com/icreatelife/status/1987063774449430763">提示词 ↗</a></sub><br>第三人称镜头跟着金发少女穿过挤满人的集市，斜射光柱下血条、小地图一应俱全。作者用 Grok Imagine 文生视频做出来，完整提示词就在帖里。</td><td width="50%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Artedeingenio/status/1990446754022490519"><img src="https://pbs.twimg.com/amplify_video_thumb/1990446364761747456/img/6DSQuoQNrXSals7r?format=webp&amp;name=small" alt="九十年代动漫风的做饭解压片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artedeingenio-490519&amp;lang=zh">九十年代动漫风的做饭解压片</a></b><br><sub>Grok Imagine · @Artedeingenio · 🔖 206</sub><br>年轻女子揉面、煎蛋、切面包，一组柔和的手绘风画面。用 Grok Imagine 做出九十年代动画的线条质感，配着轻轻的厨房声响。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/dvorahfr/status/2107161388367938035"><img src="https://pbs.twimg.com/amplify_video_thumb/2107161243219853313/img/WTEPjK-Jc-6C0I2G?format=webp&amp;name=small" alt="地面视角看小毛鸡抢虫子" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dvorahfr-938035&amp;lang=zh">地面视角看小毛鸡抢虫子</a></b><br><sub>Grok Imagine · @dvorahfr · 🔖 12 · <a href="https://x.com/dvorahfr/status/2107161388367938035">提示词 ↗</a></sub><br>圆滚滚的 3D 小鸡先撞见一条大红蚯蚓，两只小鸡为它掐架，结果虫子被老鹰抓走，最后它们沿土路追蜻蜓，全程贴地拍摄。作者从一句简短提示词起步，在 Grok Imagine 里约一小时做完。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/riotboy2024/status/2092217560788000816"><img src="https://pbs.twimg.com/amplify_video_thumb/2092215626962190336/img/VSOTkTNsv8yUxFfS?format=webp&amp;name=small" alt="四款模型同题做手绘巧克力面包" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=riotboy2024-000816&amp;lang=zh">四款模型同题做手绘巧克力面包</a></b><br><sub>Seedance 2.5 · @riotboy2024 · 🔖 1.7k · <a href="https://x.com/riotboy2024/status/2092217560788000816">提示词 ↗</a></sub><br>同一段只拍双手的六镜头烘焙提示词，分别交给 Grok、MiniMax H3、Seedance 2.5 和 Wan 3.0。作者认为 Seedance 最好，并指出 H3 跑成了实拍、Wan 擅自加了配乐。</td><td width="50%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kaolti/status/2084650873880219929"><img src="https://pbs.twimg.com/amplify_video_thumb/2084650558820958208/img/VD2Xne_hTMHoyI7n?format=webp&amp;name=small" alt="蒙版划开甲虫世界的另一种画风" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kaolti-219929&amp;lang=zh">蒙版划开甲虫世界的另一种画风</a></b><br><sub>Grok Imagine · @kaolti · 🔖 672</sub><br>仿官网首屏里，一道发光的撕裂状蒙版扫过微距自然画面，露出换了画风的同一场景。用 Grok Imagine 出画面、Kling O1 改风格，再配合 Fable 搭起来。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/KnightWorlds/status/2115786168985870531"><img src="https://pbs.twimg.com/amplify_video_thumb/2115785431933444096/img/l60Q96XKSFOROJno?format=webp&amp;name=small" alt="镜头在静止的骑士册封油画里游走" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=knightworlds-870531&amp;lang=zh">镜头在静止的骑士册封油画里游走</a></b><br><sub>Grok Imagine · @KnightWorlds · 🔖 16 · <a href="https://x.com/KnightWorlds/status/2115786168985870531">提示词 ↗</a></sub><br>一幅女王册封跪地骑士的古典油画变成静止的立体场景，镜头推进去绕着看。作者把画上传给 Grok Imagine，公开的提示词要求画中一切不动、只动视角。</td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
