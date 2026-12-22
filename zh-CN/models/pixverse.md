# PixVerse（PixVerse）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/pixverse.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=pixverse&lang=zh)

> 爱诗科技的模型。V7 能生成 3–60 秒有声视频（60 秒模式是测试版），最高 2K，时间点可以写到 0.1 秒。

| | |
|---|---|
| **最新版本** | V7 |
| **发布时间** | 2026-12-15 |
| **状态** | 可用 |
| **厂商** | 爱诗科技 |
| **哪里能用** | PixVerse 网页和手机 App；PixVerse API |
| **价格** | API $0.036/秒（480p）到 $0.267/秒（2K），720p 为 $0.071 |
| **单条时长** | 3–60 秒（60 秒为测试版） |
| **分辨率** | 480p、720p、1080p、2K |
| **声音** | 对白、配乐、音效，支持多种语言 |
| **输入方式** | 纯文字, 图生视频, 多参考素材, 视频输入与编辑 |

PixVerse 另有实时世界模型 R2（2026-09-22），用提示词和 WASD 键操控。官方提示词指南写的是 V7 预览版。V7 带参考视频时，输入和输出时长都计费。

## PixVerse 提示词怎么写

**公式**

```text
生成一条[时长]秒、[画幅]的[风格]视频：[一句话创意]。
@image1 是[谁或什么]，保留[特征]。[人物、道具、地点]全程不变。
0–[3] 秒：[动作和运镜]。
[3]–[7] 秒：[动作和运镜]。
声音：[台词、音效、配乐，或不要]。
不要出现：[几条硬性要求]。
```

**要这样写**

- 顺序：时长画幅和一句话创意、参考素材、固定的人和物、时间段、镜头、声音、排除项。
- 各时间段加起来要等于总时长。
- 要一镜到底，就按同一条运镜路线分阶段写，别写成多个镜头。
- 改片时写明哪些必须保留、唯一要换的是什么。
- 每个主体单独配一张参考图（@image1、@image2）。
- 说话含糊时把台词改短，一句配一个动作。

**别这样写**

- 别指望时间点精确到帧，它只起引导作用。
- 别罗列一长串缺陷词，直接描述想要的画面。
- 人物别太多，容易串脸。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**时间段加起来正好 12 秒，产品单独配参考图。**

```text
Create a 12-second, 9:16 photoreal ad: a ceramic mug survives a very clumsy morning.
Use @image1 for the mug; keep its shape, glaze and handle. Same wooden table and window light throughout.
0–4 s: a sleepy man's elbow nudges the mug toward the edge; low close-up.
4–8 s: the mug teeters as the camera arcs around it.
8–12 s: he catches it and breathes out; hold on the mug, handle toward the camera.
Sound: chair creak, ceramic scrape, a relieved laugh. No music, no added text.
```

**短片按时间段逐段安排。**

```text
一段 8 秒、16:9 的写实短片：快递小哥在楼下接住一只从阳台掉下来的纸风车。
0–3 秒：仰拍阳台，风车被风吹落。
3–6 秒：镜头跟着风车打转下落。
6–8 秒：小哥伸手接住，抬头笑了一下。
声音：风声和电动车提示音，没有配乐，不要字幕。
```

[官方提示指南 ↗](https://pixverse.ai/en/blog/pixverse-v7-prompt-guide) · [PixVerse ↗](https://pixverse.ai/)

## 官方公开、可直接复制的提示词

### 太空漂浮的猫宇航员

最小的文生视频写法：主体、身份、地点一行说完。

```text
A cat astronaut floating in space
```

<details><summary>中文译文</summary>

```text
一只漂浮在太空中的猫宇航员
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/README.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 高山湖泊缓慢环绕航拍

一个运镜加一个地点；示例用 PixVerse V7 生成 1080p、12 秒、21:9。

```text
A slow aerial orbit around an alpine lake
```

<details><summary>中文译文</summary>

```text
环绕一座高山湖泊的缓慢航拍
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/references/video-models.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 雨夜公交站的孤独等待

把情绪落成一个运镜、一处有光的场景和一句氛围（写给 Seedance）。

```text
Slow dolly-in on a girl waiting alone at a rainy bus stop at night. Neon reflections in the rain; the long wait feels lonely.
```

<details><summary>中文译文</summary>

```text
缓慢推近一个在雨夜公交站独自等车的女孩。雨中霓虹倒影；漫长的等待透着孤单。
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/seedance-vibe-creating.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 续写片段：卡车坠落司机跳车

续写视频：用 @video1 指代原片段，只说接下来发生什么（Seedance）。

```text
Continue @video1: the truck falls and the driver jumps out.
```

<details><summary>中文译文</summary>

```text
接着 @video1 往下拍：卡车坠落，司机跳了出来。
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/seedance-prompt-optimize.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 动作来自视频、声音来自音频

每个参考各司其职：图片定长相、视频定动作、音频定声音（PixVerse V7）。

```text
@image1 follows the movement in @video1 and speaks with @audio1
```

<details><summary>中文译文</summary>

```text
@image1 跟着 @video1 里的动作，用 @audio1 的声音说话
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/references/video-reference.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 把午后光线改成日落

改视频：用一句祈使句只说一处改动。

```text
Turn the afternoon light into a sunset
```

<details><summary>中文译文</summary>

```text
把午后的光线变成日落
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/edit-video.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 镜头拉远揭示整张海报

给设计好的海报做动效：只描述揭示它的运动。

```text
Camera slowly pulls back revealing the full poster
```

<details><summary>中文译文</summary>

```text
摄影机缓缓拉远，露出整张海报
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/workflows/mondo-poster-to-video-pipeline.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 丝网海报逐层上色

直接动画化印刷过程，让颜色一层层出现。

```text
Screen-print colors appear one layer at a time
```

<details><summary>中文译文</summary>

```text
丝网印刷的颜色一层一层地出现
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/workflows/mondo-poster-to-video-pipeline.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 科幻海报上的霓虹脉动与薄雾

海报本体不动，只加两处微小运动让它活起来。

```text
Neon accents pulse subtly; atmospheric haze drifts
```

<details><summary>中文译文</summary>

```text
霓虹点缀轻轻脉动；雾气缓缓飘移
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/workflows/mondo-poster-to-video-pipeline.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 模板：替换视频中的一个元素

写明旧元素和新元素，并说清哪些动作和运镜必须保留（Seedance）。

```text
Strictly edit @video1, replacing [old feature] with [new feature]; preserve the requested action and camera.
```

<details><summary>中文译文</summary>

```text
严格编辑 @video1，把[原有特征]替换为[新特征]；保留指定的动作和镜头。
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/seedance-prompt-optimize.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 模板：给视频添加元素

写清加什么、加在哪里或何时、哪些内容保持不变（Seedance）。

```text
In @video1, add [element] at [requested place/time]; preserve [unchanged content].
```

<details><summary>中文译文</summary>

```text
在 @video1 中，于[指定位置/时间]加入[元素]；保持[不变的内容]。
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/seedance-prompt-optimize.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

## 社区案例（7）

### 🎬 叙事短片与电影感

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/yangleiocx3/status/2132754511789756522"><img src="https://pbs.twimg.com/amplify_video_thumb/2132753229003796481/img/4_xJaVo9J5Mb1Oyw.jpg" alt="十二幅水墨画拍成武侠短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yangleiocx3-756522&amp;lang=zh">十二幅水墨画拍成武侠短片</a></b><br><sub>PixVerse 7 · @yangleiocx3 · 🔖 12</sub><br>泼墨江湖里一老一少、一缕红绸，全片就一句两个字的话，相隔六十年各说一次。作者用十二幅水墨画作素材，靠 PixVerse V7 做出 32 秒短片，结尾人声直接用模型生成的。</td><td width="33%" valign="top"><a href="https://x.com/lb1800/status/2132666328704340224"><img src="https://pbs.twimg.com/amplify_video_thumb/2132664843509669888/img/nR3sF4h5Z4MNK_X4.jpg" alt="一个长镜头讲完母子半生" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=lb1800-340224&amp;lang=zh">一个长镜头讲完母子半生</a></b><br><sub>PixVerse 7 · @lb1800 · 🔖 16</sub><br>秋日操场上，男孩在母亲身边一点点长大，最后只剩一位老人独自站着，全程没有一句台词。PixVerse V7 一次生成 60 秒一镜到底动画，约 20 分钟出片，完整提示词放在评论区。</td><td width="33%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/byMirum/status/2133223379981258974"><img src="https://pbs.twimg.com/amplify_video_thumb/2133222213729796096/img/DUXPiLCx2Fl0hpeU.jpg" alt="小船旁海怪一个吞一个" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bymirum-258974&amp;lang=zh">小船旁海怪一个吞一个</a></b><br><sub>PixVerse 7 · @byMirum · 🔖 112</sub><br>暴风海面上，鲨鱼先被大章鱼怪抓走，章鱼怪又进了海蛇嘴里，最后巨鲸把它们一口吞下；小船始终没挪窝，雾里还有一个家伙正盯着它。作者在 PixVerse V7 提示词里按秒标出每只怪物的登场时间。</td><td width="33%" valign="top"><a href="https://x.com/ChatGptAstra/status/2132786932635627568"><img src="https://pbs.twimg.com/amplify_video_thumb/2132785008058552320/img/u01KQewx70BnaYLw.jpg" alt="雨夜小巷里雨伞对长刀的打斗" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chatgptastra-627568&amp;lang=zh">雨夜小巷里雨伞对长刀的打斗</a></b><br><sub>PixVerse 7 · @ChatGptAstra · 🔖 34</sub><br>潮湿的小巷里，一男一女持械过招，镜头几次换角度。作者说只用一段提示词加一张参考图，PixVerse V7 约 6 分钟就生成了这段 30 秒打戏。</td><td width="33%"></td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Pluvio9yte/status/2132658235547251051"><img src="https://pbs.twimg.com/amplify_video_thumb/2132658205671215104/img/NK4lD8djJRqrL8Bq.jpg" alt="一张人像生成海岸旅拍短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=pluvio9yte-251051&amp;lang=zh">一张人像生成海岸旅拍短片</a></b><br><sub>PixVerse 7 · @Pluvio9yte · 🔖 8</sub><br>女生从白天的海崖一路走到入夜的水边，长相和衣服基本没变。作者把 9 个分镜、台词和环境声写进一条提示词，配一张人像参考，用 PixVerse V7 出了 20 秒 1080p 成片，约 5 分钟、320 积分。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/monami_ai01/status/2132761549840462226"><img src="https://pbs.twimg.com/amplify_video_thumb/2132761492189765632/img/rJYCTZ87_p3dGOr3.jpg" alt="一个滑板少年连换九种画风" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=monami_ai01-462226&amp;lang=zh">一个滑板少年连换九种画风</a></b><br><sub>PixVerse 7 · @monami_ai01 · 🔖 50</sub><br>穿红外套的滑手一路不停，画面从动漫切到写实，再变成霓虹线框。作者说 PixVerse V7 在一次 60 秒生成里换了九种画风，价格是每秒 0.14 美元。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/checheluna3/status/2132741409426010358"><img src="https://pbs.twimg.com/amplify_video_thumb/2132741353373368320/img/mH2s7X0CGoS33MLx.jpg" alt="僵尸发型师做出完美发型" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=checheluna3-010358&amp;lang=zh">僵尸发型师做出完美发型</a></b><br><sub>PixVerse 7 · @checheluna3 · 🔖 295</sub><br>顾客让一位僵尸发型师洗头做造型，手艺意外地好，最后两人来了张圣诞自拍。竖屏视频用 PixVerse V7 生成，提示词思路受另一位创作者启发。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
