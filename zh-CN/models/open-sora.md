# Open-Sora

[← 全部模型](../../README.zh-CN.md) · [English](../../models/open-sora.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=open-sora&lang=zh)

> 潞晨科技开源的 11B 模型，支持文生和图生视频，训练代码一起公开。2025 年 3 月之后没有再出新模型。

| | |
|---|---|
| **最新版本** | 2.0 |
| **发布时间** | 2025-03-12 |
| **状态** | 可用 |
| **厂商** | 潞晨科技 |
| **哪里能用** | 代码和权重开源（Apache 2.0），自己部署 |
| **价格** | 免费 |
| **单条时长** | 约 5 秒 |
| **分辨率** | 256px 或 768px |
| **声音** | 无声 |
| **输入方式** | 纯文字、图生视频、视频输入与编辑 |

## Open-Sora 提示词怎么写

**公式**

```text
[主体及外貌]在[地点][做什么]。
[机位和运镜]。
[光线、色彩和氛围]。
```

**要这样写**

- 图生视频用 --cond_type i2v_head 加 --ref，这是它重点优化的用法。
- 纯文字生成可用先出图再出视频的 t2i2v 配置。
- 用 --motion-score 控制动作幅度（默认 4）。
- 加 --refine-prompt True 让 ChatGPT 扩写短提示词（需要 OpenAI 密钥）。
- 写完整的描述句，别只堆关键词（通用经验）。

**别这样写**

- 别指望有声音。
- 别指望生成远超 5 秒的长视频。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**一段完整描述：主体、动作、运镜，最后是光线和色彩。**

```text
A lone cyclist in a yellow raincoat rides along a wet coastal road at dawn; spray rises from the rear wheel and gulls lift off the guardrail. The camera tracks beside her at hub height, then rises slowly to show the grey sea. Soft overcast light, muted blues with one warm yellow accent.
```

**图生视频（i2v_head）：场景由图决定，文字只写怎么动。**

```text
The paper boat drifts slowly toward the camera, turning in the current, and small ripples spread behind it.
```

[官方提示指南 ↗](https://github.com/hpcaitech/Open-Sora#motion-score) · [Open-Sora ↗](https://github.com/hpcaitech/Open-Sora)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 嘉年华里忧郁的赛博朋克特写

一个半身镜头里同时写情绪、肢体语言、背景和轻微的摇移变焦。

```text
Imagine a cyberpunk close-up shot capturing the upper body of a character with an melancholic demeanor. The subject is gesturing with one hand while shaking the head, showcasing natural body language. The background features a vibrant carnival, complementing the character's pose. The lighting is dim and moody, emphasizing the contours of their face and upper body. The camera subtly pans or zooms, drawing attention to the harmony between expression, posture, and setting.
```

<details><summary>中文译文</summary>

```text
想象一个赛博朋克风格的特写镜头，拍摄一个神情忧郁的角色的上半身。主体一边摇头一边用一只手比划，展现自然的肢体语言。背景是热闹的嘉年华，衬托角色的姿态。光线昏暗、情绪浓重，突出脸部和上半身的轮廓。镜头轻微摇移或变焦，引导观众注意表情、姿态和环境之间的和谐。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L2) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

### 山路疾驰的红色跑车

汽车广告配方：主体与速度、车身反光、镜头摇移，最后写氛围和金色光线。

```text
A sleek red sports car speeds through a winding mountain road, its engine roaring against the backdrop of towering snow-capped peaks. The sunlight glints off the polished surface, creating dazzling reflections. The camera pans to capture the lush greenery surrounding the road. The atmosphere is exhilarating, with a cinematic style emphasizing speed and adventure. The lighting is golden, suggesting early morning or late afternoon.
```

<details><summary>中文译文</summary>

```text
一辆线条流畅的红色跑车在蜿蜒的山路上疾驰，引擎轰鸣，背景是高耸的雪峰。阳光在锃亮的车身上闪耀，形成炫目的反光。镜头摇移，拍下公路两旁郁郁葱葱的植被。氛围令人兴奋，电影感风格，强调速度与冒险。光线是金色的，像清晨或傍晚。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L3) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

### 保温灯下挤成一团的小鸡

用叽叽叫、互相依偎、稻草这些小细节撑起动物特写。

```text
A group of fluffy baby chicks huddle together under a heat lamp in a rustic barn. Their soft peeping fills the air as they nudge each other for warmth. The wooden floor beneath them is strewn with straw, and the gentle light creates a cozy, heartwarming atmosphere. The video captures their tiny, detailed movements in a close-up, realistic style.
```

<details><summary>中文译文</summary>

```text
一群毛茸茸的小鸡挤在乡村谷仓的保温灯下。它们互相依偎取暖，空气里满是轻柔的叽叽声。脚下的木地板铺着稻草，柔和的灯光营造出温馨暖心的氛围。视频以写实的特写风格记录它们细小入微的动作。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L4) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

### 黑白影像里空剧院的钢琴家

先定黑白胶片感，再用亮着的钢琴和破败的剧场做对比。

```text
A black-and-white film of a pianist playing in an empty theater. His fingers move deftly across the keys, the music echoing in the large, empty hall. Dust motes float in the air, caught in the faint light streaming through the high windows. The grand piano gleams under the spotlight, contrasting with the decaying seats and peeling walls. The atmosphere is haunting and nostalgic.
```

<details><summary>中文译文</summary>

```text
一部黑白影片：一位钢琴家在空荡荡的剧院里弹琴。他的手指在琴键上灵巧地移动，琴声在宽敞空旷的大厅里回荡。尘埃在空中漂浮，被高窗透进来的微光照亮。三角钢琴在聚光灯下闪着光泽，与破败的座椅和剥落的墙壁形成对比。氛围幽深而怀旧。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L5) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

### 发光蒸汽撞上石墙

一句话的特效素材：一种物质、一次撞击、一种消散方式。

```text
A wave of glowing steam crashes into a stone wall, the vapor hissing and swirling as it dissipates.
```

<details><summary>中文译文</summary>

```text
一股发光的蒸汽巨浪撞上石墙，水汽嘶嘶作响、打着旋消散开去。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L6) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

### 番茄在沙拉酱瀑布上冲浪

荒诞美食喜剧：点明冲浪板和地形，再要求夸张动作和 3D 动画感。

```text
A tomato surfing on a piece of lettuce down a waterfall of ranch dressing, with exaggerated surfing moves and creamy wave effects to highlight the 3D animated fun.
```

<details><summary>中文译文</summary>

```text
一个番茄踩着一片生菜，沿着牧场沙拉酱的瀑布冲浪，用夸张的冲浪动作和奶油般的浪花效果突出 3D 动画的趣味。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L7) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

### 街头长椅上拉小提琴的熊猫

一个表演者加一群有反应的观众，画面既有焦点又有背景动静。

```text
A cheerful panda on a bustling city street, casually playing a violin while sitting on a bench. People passing by stop to enjoy the impromptu performance, and a group of children dance around, clapping their hands to the upbeat tempo. The panda’s paws move swiftly, creating a lively tune that brings a sense of joy and energy to the urban scene.
```

<details><summary>中文译文</summary>

```text
热闹的城市街道上，一只开心的熊猫坐在长椅上，随意地拉着小提琴。路过的人停下来欣赏这场即兴表演，一群孩子围着跳舞，跟着欢快的节奏拍手。熊猫的爪子灵活地移动，拉出活泼的曲调，给城市街景带来欢乐和活力。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L8) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

### 异星山壁上的水晶城

三句话搭出一个世界：建筑结构、流动的光、光从哪里来。

```text
A shimmering, crystalline city built into the side of a massive mountain on a distant planet. Waterfalls of liquid light cascade down the cliffs, with hovering bridges connecting the structures. The entire city glows as it absorbs energy from the planet’s core.
```

<details><summary>中文译文</summary>

```text
一座闪着微光的水晶城市，建在遥远星球上一座巨大山峰的侧面。液态光形成的瀑布沿悬崖倾泻而下，悬浮桥梁连接着建筑。整座城市因吸收星球核心的能量而发光。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L9) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

### 农场泥塘里扑腾的猪

图生视频：先复述首帧内容，再加水花和涟漪制造运动。

```text
A plump pig wallows in a muddy pond on a rustic farm, its pink snout poking out as it snorts contentedly. The camera captures the pig's playful splashes, sending ripples through the water under the midday sun. Wooden fences and a red barn stand in the background, framed by rolling green hills. The pig's muddy coat glistens in the sunlight, showcasing the simple pleasures of its carefree life.
```

<details><summary>中文译文</summary>

```text
乡村农场里，一头圆滚滚的猪在泥塘里打滚，粉色的鼻子探出水面，满足地哼哼着。镜头捕捉猪嬉戏时溅起的水花，正午阳光下水面泛起一圈圈涟漪。背景里是木栅栏和一座红色谷仓，四周是起伏的青山。猪沾满泥巴的皮毛在阳光下发亮，展现了它无忧无虑生活中的简单快乐。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/i2v.csv?plain=1#L2) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

### 雪山公路上空的热气球

按远近组织的长描述：天上气球、下方积雪、用小车衬尺度的公路，最后写风格和光线。

```text
A vibrant scene of a snowy mountain landscape. The sky is filled with a multitude of colorful hot air balloons, each floating at different heights, creating a dynamic and lively atmosphere. The balloons are scattered across the sky, some closer to the viewer, others further away, adding depth to the scene.  Below, the mountainous terrain is blanketed in a thick layer of snow, with a few patches of bare earth visible here and there. The snow-covered mountains provide a stark contrast to the colorful balloons, enhancing the visual appeal of the scene.  In the foreground, a few cars can be seen driving along a winding road that cuts through the mountains. The cars are small compared to the vastness of the landscape, emphasizing the grandeur of the surroundings.  The overall style of the video is a mix of adventure and tranquility, with the hot air balloons adding a touch of whimsy to the otherwise serene mountain landscape. The video is likely shot during the day, as the lighting is bright and even, casting soft shadows on the snow-covered mountains.
```

<details><summary>中文译文</summary>

```text
一幅生机勃勃的雪山景象。天空中飘着许多五彩热气球，高度各不相同，画面灵动热闹。气球散布在天上，有的离观者近，有的远，增加了纵深。下方山地覆盖着厚厚的积雪，偶尔露出几块裸土。白雪皑皑的群山与彩色气球形成鲜明对比，更添视觉吸引力。前景中，几辆汽车行驶在穿山的蜿蜒公路上。汽车在辽阔的风景里显得很小，衬出四周的宏大。整体风格兼具冒险感与宁静感，热气球为原本静谧的山景添了一丝童趣。视频很可能拍摄于白天，光线明亮均匀，在雪山上投下柔和的阴影。
```

</details>

<sub>[Open-Sora v1.2 sample prompts](https://github.com/hpcaitech/Open-Sora/blob/17cce908b22283acc3c946816c81f46dd442a453/assets/texts/t2v_samples.txt?plain=1#L3) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/17cce908b22283acc3c946816c81f46dd442a453/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 林间湖泊由昼入夜的延时

把延时摄影写成三个连续画面，同时让湖和森林作为不变的背景。

```text
A serene night scene in a forested area. The first frame shows a tranquil lake reflecting the star-filled sky above. The second frame reveals a beautiful sunset, casting a warm glow over the landscape. The third frame showcases the night sky, filled with stars and a vibrant Milky Way galaxy. The video is a time-lapse, capturing the transition from day to night, with the lake and forest serving as a constant backdrop. The style of the video is naturalistic, emphasizing the beauty of the night sky and the peacefulness of the forest.
```

<details><summary>中文译文</summary>

```text
林间一个静谧的夜景。第一帧是宁静的湖面倒映着上方的繁星夜空。第二帧呈现美丽的日落，给大地洒上暖光。第三帧展示夜空，满天星斗和绚丽的银河。这是一段延时摄影，记录从白天到黑夜的过渡，湖泊和森林作为不变的背景。风格自然写实，突出夜空之美和森林的宁静。
```

</details>

<sub>[Open-Sora v1.2 sample prompts](https://github.com/hpcaitech/Open-Sora/blob/17cce908b22283acc3c946816c81f46dd442a453/assets/texts/t2v_samples.txt?plain=1#L10) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/17cce908b22283acc3c946816c81f46dd442a453/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 闪电中凭空现身的巫师

一句话里有触发事件、角色登场和一个动态细节，就足够拍出奇幻小瞬间。

```text
In a flash of lightning, a wizard appeared from thin air, his long robes billowing in the wind
```

<details><summary>中文译文</summary>

```text
一道闪电划过，一位巫师凭空出现，长袍在风中翻飞
```

</details>

<sub>[Open-Sora v1.2 sample prompts](https://github.com/hpcaitech/Open-Sora/blob/17cce908b22283acc3c946816c81f46dd442a453/assets/texts/t2v_short.txt?plain=1#L15) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/17cce908b22283acc3c946816c81f46dd442a453/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 一辆车穿越八种场景的分段提示词

用 |段号| 分段切换提示词：车的描述逐字重复，只换场景，最后开进太空（原命令还附了一段参考视频）。

```text
|0|a white jeep equipped with a roof rack driving on a dirt road in a coniferous forest.|2|a white jeep equipped with a roof rack driving on a dirt road in the desert.|4|a white jeep equipped with a roof rack driving on a dirt road in a mountain.|6|A white jeep equipped with a roof rack driving on a dirt road in a city.|8|a white jeep equipped with a roof rack driving on a dirt road on the surface of a river.|10|a white jeep equipped with a roof rack driving on a dirt road under the lake.|12|a white jeep equipped with a roof rack flying into the sky.|14|a white jeep equipped with a roof rack driving in the universe. Earth is the background.
```

<details><summary>中文译文</summary>

```text
|0|一辆装有车顶行李架的白色吉普车行驶在针叶林中的土路上。|2|一辆装有车顶行李架的白色吉普车行驶在沙漠中的土路上。|4|一辆装有车顶行李架的白色吉普车行驶在山中的土路上。|6|一辆装有车顶行李架的白色吉普车行驶在城市中的土路上。|8|一辆装有车顶行李架的白色吉普车行驶在河面上的土路上。|10|一辆装有车顶行李架的白色吉普车行驶在湖底的土路上。|12|一辆装有车顶行李架的白色吉普车飞上天空。|14|一辆装有车顶行李架的白色吉普车在宇宙中行驶。背景是地球。
```

</details>

<sub>[Open-Sora v1.2 sample prompts](https://github.com/hpcaitech/Open-Sora/blob/17cce908b22283acc3c946816c81f46dd442a453/docs/commands.md?plain=1#L80) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/17cce908b22283acc3c946816c81f46dd442a453/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（2）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yangyou1991-877195&amp;lang=zh">Open-Sora 1.2 混剪：野生动物、人像、霓虹城市</a></b><br><sub>Open-Sora 1.2 · @YangYou1991 · 🔖 12</sub><br>带水印的演示混剪：日落湖面、赤色海崖、老虎和小狗等动物、古装人像、3D 风的卷发女孩、霓虹城市、废墟高楼和林中的装甲人影。字卡依次点出任意画幅、720p、人像稳定等卖点，结尾给出 GitHub 地址。</td><td width="33%" valign="top"><a href="https://x.com/HPCAITech/status/1769905493684961788"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1769904895745052672/pu/img/FXmpyh-xjHti8Hjg?format=webp&amp;name=small" alt="提示词字卡配 Open-Sora 1.0 风景短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hpcaitech-961788&amp;lang=zh">提示词字卡配 Open-Sora 1.0 风景短片</a></b><br><sub>Open-Sora 1.0 · @HPCAITech · 🔖 3</sub><br>片子先用字卡打出提示词，再放生成结果：俯拍的礁石海岸、瀑布、雪谷上空的热气球、向日葵田、星空下的湖和夜晚车流。潞晨科技把它作为 Open-Sora 的生成效果发布，模型权重放在 GitHub 上。</td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
