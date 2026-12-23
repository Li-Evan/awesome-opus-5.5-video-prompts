# PixVerse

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
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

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

本站按官方写法写的语法示例，效果因次而异。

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

<a id="official-prompts"></a>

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

### 让猫跳参考视频里的舞

给每个参考素材分配单一职责，并说明只取它的动作和节奏。

```text
The cat from @image1 performs the dance from @video1. Take only the movement and rhythm from @video1.
```

<details><summary>中文译文</summary>

```text
@image1 里的猫跳 @video1 里的舞蹈。只从 @video1 取动作和节奏。
```

</details>

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L55) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 纸船在离荷叶一线处停住

不只写“漂过去停下”，而是写出精确的结束状态：还隔着一线水。

```text
Fixed camera. The orange paper boat drifts toward the lotus leaf, gradually slowing. When it stops, a thin line of bright water still separates its bow from the edge of the leaf.
```

<details><summary>中文译文</summary>

```text
固定机位。橙色纸船朝荷叶漂去，逐渐减速。停下时，船头与叶缘之间仍隔着一线发亮的水面。
```

</details>

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L120) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 红色出租车旁的三镜头告别

带时间的镜头标签、一致的人物特征、台词语气和音乐提示，把模糊的告别写成 15 秒戏。

```text
15 seconds, 21:9 widescreen, realistic drama.
In soft daylight, a young man and woman talk across the open door of a red taxi.
A slow, gentle piano melody plays throughout.

shot1 | 0–4 s
Medium shot over the man's shoulder. He stands at frame left with his back to the camera, in a dark blue sweater. The woman, in a camel coat, looks down at the ground. Distant street noise fades.
She frowns slightly and says softly in English, "I don't want to get hurt again."

shot2 | 4–8.5 s
Cut to a reverse medium-wide shot. She reaches her right hand past the open door, and he takes it gently in his left.
He looks at her face and answers in English, calm and warm, "You won't, I promise."

shot3 | 8.5–15 s
Cut to a wider shot from the same side. They still hold hands. She walks toward frame right, and their arms stretch as the distance grows.
She looks back once, lets go, and exits past the right edge.
His hand drops to his side. The camera slowly pushes in on him as he watches her leave. The piano fades on his still face.
```

<details><summary>中文译文</summary>

```text
15 秒，21:9 宽银幕，写实剧情。
柔和日光下，一对年轻男女隔着一辆红色出租车敞开的车门交谈。
舒缓轻柔的钢琴旋律贯穿全程。

shot1 | 0–4 秒
越过男子肩膀的中景。他背对镜头站在画面左侧，穿深蓝色毛衣。穿驼色大衣的女子低头看着地面。远处街道的噪音渐弱。
她微微皱眉，用英语轻声说：“我不想再受伤了。”

shot2 | 4–8.5 秒
切到反打中远景。她的右手越过敞开的车门伸出，他用左手轻轻握住。
他看着她的脸，用英语平静而温暖地回答：“不会的，我保证。”

shot3 | 8.5–15 秒
切到同侧的更广镜头。两人仍牵着手。她向画面右侧走去，距离拉开，手臂随之伸直。
她回头看了一眼，松开手，从右侧出画。
他的手垂回身侧。镜头缓缓推近，他目送她离开。钢琴声在他静止的脸上渐隐。
```

</details>

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L129-L144) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 盘龙石柱昼夜一镜延时

写明一镜到底、只用时间段不标镜头号，延时就保持为单个镜头。

```text
12 seconds, 16:9, realistic day-to-night timelapse, one continuous take. Fixed low angle, unchanged framing.

0–4 s: A pale stone pillar carved with a coiling dragon stands slightly right of center against a deep red wall. Clouds race past and the daylight warms.
4–8 s: The clouds turn pink, then orange-purple. The pillar and wall darken as the sky fades to deep blue.
8–12 s: Warm light rises from below. The dragon reappears and casts a wide shadow on the wall. Hold on the lit carving against the night sky.
```

<details><summary>中文译文</summary>

```text
12 秒，16:9，写实的昼夜延时摄影，一镜到底。固定低角度，构图不变。

0–4 秒：一根盘龙雕刻的浅色石柱立在画面中心偏右，背靠深红色墙面。云朵飞掠而过，日光渐暖。
4–8 秒：云层先变粉，再转橙紫。天空褪成深蓝，石柱和墙面随之变暗。
8–12 秒：暖光自下方升起。盘龙重新显现，在墙上投下大片影子。定格在夜空下被照亮的雕刻上。
```

</details>

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L153-L157) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 面色平静，指尖捏皱信纸

让表情不动、只改一个小动作，演出暗藏的情绪。

```text
Her expression stays calm, but her fingertips slowly tighten, creasing the letter.
```

<details><summary>中文译文</summary>

```text
她神情依旧平静，指尖却慢慢收紧，把信纸捏出了褶皱。
```

</details>

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L72) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 翻过照片露出白色灯塔

把观众看到的和角色看到的分开写，来安排一次揭示。

```text
The back of the photo faces the camera. He freezes, then turns it to reveal a white lighthouse.
```

<details><summary>中文译文</summary>

```text
照片背面朝向镜头。他愣住了，随后把照片翻过来，露出一座白色灯塔。
```

</details>

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L79) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 穿过拱门弧移上升

复合运镜要写清镜头往哪走、朝哪看、主体停在画面哪里。

```text
Past the arch, the camera arcs right and rises while turning left to keep the red sail centered.
```

<details><summary>中文译文</summary>

```text
穿过拱门后，镜头向右弧移并升起，同时向左转，让红帆始终居中。
```

</details>

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L85) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 窄光束依次扫过徽记

用光源、路径和宽度定义移动光，并写出某一刻哪里亮、哪里暗。

```text
A narrow beam from the upper right sweeps left to right. When the middle emblem is lit, the left is dark again and the right is not yet lit.
```

<details><summary>中文译文</summary>

```text
一道来自右上方的窄光束从左向右扫过。中间的徽记被照亮时，左侧已重归黑暗，右侧还没亮起。
```

</details>

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L88) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 抛接雪克壶的精确卡点

连续动作归为一个时间段，关键声响精确到 0.1 秒。

```text
0–2.4 s: he tosses, catches, and lowers the shaker. 2.4 s: its base hits the bar with a crisp knock.
```

<details><summary>中文译文</summary>

```text
0–2.4 秒：他抛起、接住并放下雪克壶。2.4 秒：壶底清脆地磕在吧台上。
```

</details>

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L93) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 有重量感的提箱动作

重量感来自起步前的滞后和停下后继续晃动的部分。

```text
The handle pulls taut before the case leaves the ground. When he stops, the tag swings on, then settles.
```

<details><summary>中文译文</summary>

```text
箱子离地前，提手先绷紧。他停下时，行李牌仍在继续晃动，随后才静止。
```

</details>

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L95) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 街上横幅依次扬起

让物体依次反应，把看不见的力呈现出来。

```text
The nearest banner lifts first, then the next, down the street. When the farthest rises, the nearest has fallen.
```

<details><summary>中文译文</summary>

```text
最近的横幅先扬起，接着是下一面，沿街依次传开。当最远的那面扬起时，最近的已经落下。
```

</details>

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L101) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 霜花成形、停留、融化

用三个时间段写成形、停留、消散，并交代留下什么。

```text
0–2 s: a frost flower forms. 2–5 s: it holds. 5–7 s: it melts, leaving a thin wet trail.
```

<details><summary>中文译文</summary>

```text
0–2 秒：一朵霜花成形。2–5 秒：保持不变。5–7 秒：融化，留下一道细细的水痕。
```

</details>

<sub>[PixVerse V7 prompting skill](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/skills/capabilities/pixverse-v7-prompting/SKILL.md?plain=1#L102) · [MIT](https://github.com/PixVerseAI/skills/blob/e58a7dee1eb9fe1f8a980c669e935bccdcbb12a6/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（13）

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=allaaisling-784678&amp;lang=zh">发光圆环与藏满飞行器的机库</a></b><br><sub>PixVerse 7 · @AllaAisling · 🔖 75</sub><br>一分钟科幻悬疑短片：失联80年后，她看见窗里出现一只手；发光圆环、机械爪和整墙被收藏的飞行器接连登场。用PixVerse V7制作。</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=3oIooeXxnFw"><img src="https://i.ytimg.com/vi/3oIooeXxnFw/maxresdefault.jpg" alt="斗拱机关世界里的跨画风冒险" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-3oiooexxnfw&amp;lang=zh">斗拱机关世界里的跨画风冒险</a></b><br><sub>PixVerse 7 · @lucia-AIGC</sub><br>原创奇幻冒险：斗拱榫卯化作巨型机关世界，解谜追逐之间，真人、3D动画和描金二维画风来回切换。作者Lucia Lu用抢先体验版的PixVerse V7制作。</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=l1NnXqz6Z1Q"><img src="https://i.ytimg.com/vi/l1NnXqz6Z1Q/maxresdefault.jpg" alt="蓝月亮：月球兄妹的星际乡愁" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-l1nnxqz6z1q&amp;lang=zh">蓝月亮：月球兄妹的星际乡愁</a></b><br><sub>PixVerse 7 · @青山飞尘</sub><br>短片借一个AI的视角，讲人类向深空迁徙中一对普通兄妹的离别与思乡：在月球出生的孩子，哪里才算家？用PixVerse V7制作。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/AmirMushich/status/2133691358560858497"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2133691312889049088/pu/img/YGIGfqSz47NLuxoG?format=webp&amp;name=small" alt="一只瓷鸟串起七种情绪变化" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=amirmushich-858497&amp;lang=zh">一只瓷鸟串起七种情绪变化</a></b><br><sub>PixVerse 7 · @AmirMushich · 🔖 8</sub><br>同一位女子一分钟内经历七种情绪，场景风格跟着变，有水彩晕染、剧场座椅腾空，一只小瓷鸟始终在场。作者用PixVerse V7展示情绪变化中脸部依然一致。</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=nnGY6NfQlTc"><img src="https://i.ytimg.com/vi/nnGY6NfQlTc/hqdefault.jpg" alt="立体书纸偶的无声爱情故事" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-nngy6nfqltc&amp;lang=zh">立体书纸偶的无声爱情故事</a></b><br><sub>PixVerse 7 · @Midvx77</sub><br>无对白的立体书短片，跟着一对恋人走过四季直到白头，一条绯红丝带书签串起回忆。用PixVerse V7制作，作者附了项目画布链接。</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=xWk9zcWs2ss"><img src="https://i.ytimg.com/vi/xWk9zcWs2ss/maxresdefault.jpg" alt="冷色调黑色电影风金库劫案" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-xwk9zcws2ss&amp;lang=zh">冷色调黑色电影风金库劫案</a></b><br><sub>PixVerse 6 · @AI VIDEOS</sub><br>三人限时金库劫案的冷调惊悚短片，气质致敬电影《盗火线》。首帧用Nano Banana出图，PixVerse V6生成动态，旁白用ElevenLabs，Filmora剪辑。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1ALxc6GEBp/"><img src="https://i0.hdslb.com/bfs/archive/8fc114510faf6a5d908b397709c6630018918f63.jpg@640w.webp" alt="被红衣女人缠到天亮的一夜" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1alxc6gebp&amp;lang=zh">被红衣女人缠到天亮的一夜</a></b><br><sub>PixVerse · @TACO两面性 · 🔖 436</sub><br>约六分钟的恐怖短片，讲被红衣女人缠上的一夜，画面大多藏在暗处。用 PixVerse 制作。</td><td width="33%" valign="top"><a href="https://x.com/cfryant/status/2132875384622399779"><img src="https://pbs.twimg.com/amplify_video_thumb/2132874502098882560/img/FTj9tcGQ354W7ulj?format=webp&amp;name=small" alt="60秒一镜到底的复古对话戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=cfryant-399779&amp;lang=zh">60秒一镜到底的复古对话戏</a></b><br><sub>PixVerse 7 · @cfryant · 🔖 5</sub><br>镜头跟着几位西装人物从人头攒动的大厅走进办公室，60秒一镜到底还带对白。作者首测PixVerse V7，在fal上跑720p花了4.26美元，并提醒台词塞太多容易念错。</td><td width="33%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ChatGptAstra/status/2132786932635627568"><img src="https://pbs.twimg.com/amplify_video_thumb/2132785008058552320/img/u01KQewx70BnaYLw?format=webp&amp;name=small" alt="雨夜小巷里雨伞对长刀的打斗" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chatgptastra-627568&amp;lang=zh">雨夜小巷里雨伞对长刀的打斗</a></b><br><sub>PixVerse 7 · @ChatGptAstra · 🔖 34</sub><br>潮湿的小巷里，一男一女持械过招，镜头几次换角度。作者说只用一段提示词加一张参考图，PixVerse V7 约 6 分钟就生成了这段 30 秒打戏。</td><td width="33%" valign="top"><a href="https://x.com/HBCoop_/status/1971230761173828065"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1971230737773805568/pu/img/olicNY9HCjE-UHiJ?format=webp&amp;name=small" alt="八个视频模型比拼山路飙车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hbcoop_-828065&amp;lang=zh">八个视频模型比拼山路飙车</a></b><br><sub>Wan 2.5 · @HBCoop_ · 🔖 466</sub><br>九宫格里是同一句第一视角飙车提示词跑出的摩托画面（Seedance 那格变成了跟拍视角），分别来自 Wan 2.5、可灵 2.5、Luma Ray3、Veo 3、Seedance Pro、Hailuo 02、Runway Gen-4 和 PixVerse 5，每个最多跑 4 次。提示词就印在画面正中。</td><td width="33%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/monami_ai01/status/2132761549840462226"><img src="https://pbs.twimg.com/amplify_video_thumb/2132761492189765632/img/rJYCTZ87_p3dGOr3?format=webp&amp;name=small" alt="一个滑板少年连换九种画风" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=monami_ai01-462226&amp;lang=zh">一个滑板少年连换九种画风</a></b><br><sub>PixVerse 7 · @monami_ai01 · 🔖 50</sub><br>穿红外套的滑手一路不停，画面从动漫切到写实，再变成霓虹线框。作者说 PixVerse V7 在一次 60 秒生成里换了九种画风，价格是每秒 0.14 美元。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/checheluna3/status/2132741409426010358"><img src="https://pbs.twimg.com/amplify_video_thumb/2132741353373368320/img/mH2s7X0CGoS33MLx?format=webp&amp;name=small" alt="僵尸发型师做出完美发型" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=checheluna3-010358&amp;lang=zh">僵尸发型师做出完美发型</a></b><br><sub>PixVerse 7 · @checheluna3 · 🔖 295</sub><br>顾客让一位僵尸发型师洗头做造型，手艺意外地好，最后两人来了张圣诞自拍。竖屏视频用 PixVerse V7 生成，提示词思路受另一位创作者启发。</td><td width="33%" valign="top"><a href="https://x.com/aziz4ai/status/1962750851623116913"><img src="https://pbs.twimg.com/amplify_video_thumb/1962750687948713984/img/t1721uvCQziJTWkd?format=webp&amp;name=small" alt="一只黑盘一镜换遍各色美食" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aziz4ai-116913&amp;lang=zh">一只黑盘一镜换遍各色美食</a></b><br><sub>PixVerse 5 · @aziz4ai · 🔖 270</sub><br>先让 Nano Banana 固定同一只黑盘、只换菜品，再用 PixVerse V5 的转场把静图连成一个俯拍长镜，步骤和提示词写在串推里。</td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
