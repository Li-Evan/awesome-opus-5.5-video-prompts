# P-Video

[← 全部模型](../../README.zh-CN.md) · [English](../../models/p-video.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=p-video&lang=zh)

> Pruna 面向 API 调用的低价有声视频模型。2 版支持文字、图片、音频输入，最长 20 秒；2 Pro 基于 MiniMax H3。

| | |
|---|---|
| **最新版本** | 2 / 2 Pro |
| **发布时间** | 2026-09 |
| **状态** | 可用 |
| **厂商** | Pruna AI |
| **哪里能用** | Pruna API |
| **价格** | 2 版 720p $0.025/秒（草稿 $0.015）；2 Pro $0.01/秒起 |
| **单条时长** | 2 版 1–20 秒；2 Pro 5–15 秒 |
| **分辨率** | 2 版 720p/1080p；2 Pro 原生 480p/768p，可超分到 4K |
| **声音** | 自带声音；2 版还能用音频驱动 |
| **输入方式** | 纯文字、图生视频、多参考素材 |

默认开启提示词扩写。发布月份取自 Artificial Analysis 对 2 Pro 的记录。

## P-Video 提示词怎么写

**公式**

```text
[主体]在[环境]里[动作]。[景别和运镜]。[风格]。[光线和氛围]。Audio: [声音]。
```

**要这样写**

- 写齐主体、动作、环境、镜头、风格和氛围。
- 镜头写具体：角度、运动方式、速度。
- 像官方示例那样，最后用一句 Audio: 交代声音。

**别这样写**

- 提示词里前后矛盾。
- 说法含糊抽象，结果就难预料。

[官方提示指南 ↗](https://www.pruna.ai/blog/prompting-guide-vision) · [P-Video ↗](https://www.pruna.ai/p-video-2)

## 官方公开、可直接复制的提示词

### 霓虹夜城里的跑车漂移

一句话把主体、机位、路面细节和声音都交代了。

```text
A sports car drifting through a neon-lit city at night, cinematic aerial shot, wet asphalt reflections, engine roar and tire screech.
```

<details><summary>中文译文</summary>

```text
一辆跑车在霓虹闪烁的夜晚城市里漂移，电影感航拍，湿沥青路面的倒影，引擎轰鸣和轮胎尖叫。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-prompting.md?plain=1#L28) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 对着镜头说一句台词

台词放进引号，前后留停顿，口型更自然。

```text
A woman faces the camera and says "I'll be there in five." She pauses, delivers the line, then rests. Natural mouth motion, soft window light, camera holds steady.
```

<details><summary>中文译文</summary>

```text
一位女子面对镜头说 "I'll be there in five." 她先停一下，说出这句台词，然后停住。口型自然，柔和的窗光，镜头稳住不动。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-prompting.md?plain=1#L40) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 70 年代罗马小馆里的低语

定稿版写法：年代、灯光、胶片颗粒、走位、一句台词、运镜和声音全写上。

```text
A narrative film scene, 1970s Roman trattoria at night, warm tungsten, cigarette haze, Super-8 grain. A man and a woman in period clothes sit at a small table with wine. She leans in and quietly says, "Then we leave before sunrise." The camera slowly dollies around the table. Audio: Italian radio pop from a small speaker, plates, low room tone, her line clear and close.
```

<details><summary>中文译文</summary>

```text
一段剧情片场景：1970 年代罗马的小馆子，夜晚，暖黄钨丝灯，烟雾缭绕，超 8 胶片颗粒。穿着那个年代衣服的一男一女坐在一张小桌旁喝酒。她身子前倾，轻声说："Then we leave before sunrise." 镜头绕着桌子缓缓移动。声音：小音箱里的意大利流行电台、盘子碰撞、低低的环境声，她的台词清晰贴耳。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-pro-prompting.md?plain=1#L62) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 大西洋风暴里的守塔人

按顺序写节拍（贴近守塔人、巨浪拍来、拉远），再要求水体物理和尺度。

```text
A dramatic cinematic shot of an isolated lighthouse standing on a rocky cliff during an enormous Atlantic storm at dusk. The camera begins close to the lighthouse keeper standing outside near the railing as violent wind pulls at his coat. He turns toward the ocean just as a massive wave crashes against the cliff and sends water high above the lighthouse. The camera rapidly pulls back to reveal the scale of the storm. Photorealistic water physics, heavy rain, turbulent clouds, realistic human movement, and epic scale.
```

<details><summary>中文译文</summary>

```text
戏剧感电影镜头：黄昏时分大西洋超级风暴中，一座孤零零的灯塔立在礁岩悬崖上。镜头一开始贴近站在栏杆旁的守塔人，狂风撕扯着他的外套。他转身望向大海，正好一道巨浪拍上悬崖，水花高过灯塔。镜头迅速拉远，露出风暴的巨大规模。真实的水体物理、暴雨、翻滚的乌云、逼真的人物动作和史诗般的尺度。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-pro-prompting.md?plain=1#L70) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 摄影棚里冒热气的手冲壶

打草稿版：主体、场景加一个小动作就够。

```text
A matte stainless pour-over kettle sits on a seamless light-gray studio sweep. Thin steam rises from the spout.
```

<details><summary>中文译文</summary>

```text
一把哑光不锈钢手冲壶放在浅灰色无缝摄影背景上，壶嘴升起细细的热气。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-pro-prompting.md?plain=1#L56) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 意式咖啡机三段式空镜

开场、中段、收尾各写清什么不变、什么在动，最后落回产品角度。

```text
OPEN: hold on matte-black espresso machine on white marble bar, soft window daylight, steam wisps from portafilter, shallow depth of field, product hero framing.
MID: same machine, slow dolly push-in along the bar; steam curls upward; chrome portafilter catches a soft highlight; marble grain readable.
CLOSE: settle on same machine centered in frame, steam still rising, bokeh cafe window behind — match end product angle.
```

<details><summary>中文译文</summary>

```text
开场：定格在白色大理石吧台上的哑光黑意式咖啡机，柔和的窗外日光，手柄处飘出丝丝蒸汽，浅景深，产品主视觉构图。
中段：同一台机器，镜头沿吧台缓缓推近；蒸汽打着卷上升；镀铬手柄映出柔和高光；大理石纹理看得清。
收尾：同一台机器停在画面正中，蒸汽仍在升起，背后是虚化的咖啡馆窗户，停在结束时的产品角度。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/prompt-dramaturgy.md?plain=1#L62) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 门童走出电梯来到露台

每一段都点名同一个人，结尾定格姿势。

```text
OPEN: hold on bellhop in elevator, eye-level, brass reflections, jaw set.
MID: brass doors open; same bellhop walks forward in one shoulder-height track onto the terrace; coat catches wind; neon signs flicker once.
CLOSE: he stops facing camera, city lights soft behind him — match end pose.
```

<details><summary>中文译文</summary>

```text
开场：定住电梯里的门童，平视，黄铜反光，下巴绷紧。
中段：黄铜门打开；同一位门童在一个肩高跟拍镜头里走上露台；外套被风掀起；霓虹招牌闪一下。
收尾：他停下面对镜头，身后城市灯光柔和，停在结束姿势上。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/prompt-dramaturgy.md?plain=1#L52) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 视频换装：T 恤换成白衬衫

点名换哪件、列出保留项，最后强调其他都不动。

```text
Replace the olive-green t-shirt the woman is wearing with the white oxford button-down from the reference.
Preserve her face, hair, the earbuds case in her right hand, gestures, speech, studio, lighting, camera, and audio.
Only the top she is wearing should change; everything else stays as the source.
```

<details><summary>中文译文</summary>

```text
把这位女士身上的橄榄绿 T 恤换成参考图里的白色牛津纺衬衫。
保留她的脸、头发、右手里的耳机盒、手势、说话、影棚、灯光、机位和声音。
只换她穿的上衣，其他一切照原视频。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-replace-prompting.md?plain=1#L48) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 把手里的耳机盒换成多肉

手持物替换，用同样的“保留清单”写法。

```text
Replace the matte-black earbuds case in the woman's right hand with the terracotta succulent from the reference.
Preserve her face, hair, olive t-shirt, gestures, speech, studio, lighting, camera, and audio.
Only the object in her hand should change; everything else stays as the source.
```

<details><summary>中文译文</summary>

```text
把女士右手里的哑光黑耳机盒换成参考图里的陶土盆多肉。
保留她的脸、头发、橄榄绿 T 恤、手势、说话、影棚、灯光、机位和声音。
只换她手里的东西，其他一切照原视频。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-replace-prompting.md?plain=1#L56) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 只改 SUV 的车漆

“只改 X，其余保留”能守住玻璃、反光和运镜。

```text
Change only the SUV body paint to deep metallic red. Preserve the vehicle geometry, glass, trim, headlights, tires, reflections and shadows. Keep the environment, lighting and camera movement unchanged.
```

<details><summary>中文译文</summary>

```text
只把 SUV 的车漆改成深金属红。保留车身形状、玻璃、饰条、大灯、轮胎、反光和阴影。环境、光线和运镜都不变。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-edit-prompting.md?plain=1#L47) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/pruna-test/documentation-media/resolve/e44745686f3074edb2d05093df969af5b848047f/prompt_guide/p-video-edit/automotive/auto_colorway/output_compressed.mp4)</sub>

### 按参考图给车顶加行李箱

要求新加的部件在运镜中始终固定对齐。

```text
Add the roof cargo box shown in the first reference to the SUV. Match its shape, matte-black material and proportions. Keep it rigidly attached and correctly aligned to the vehicle roof throughout the camera movement. Preserve the vehicle body, windows, trim, wheels, environment and lighting.
```

<details><summary>中文译文</summary>

```text
给 SUV 装上第一张参考图里的车顶行李箱。形状、哑光黑材质和比例都要一致。在整段运镜中牢牢固定在车顶、位置对齐。车身、车窗、饰条、车轮、环境和光线保持不变。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-edit-prompting.md?plain=1#L59) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

## 社区案例（7）

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/PromptSin/status/2128819474954699169"><img src="https://pbs.twimg.com/amplify_video_thumb/2128819449449099264/img/o_eZ9o1JM25RZgq6?format=webp&amp;name=small" alt="老师傅亲手停下压了几十年橡叶的冲床" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=promptsin-699169&amp;lang=zh">老师傅亲手停下压了几十年橡叶的冲床</a></b><br><sub>P-Video 2 Pro · @PromptSin · 🔖 1</sub><br>车间里一台几十年只压橡叶图案的冲压机，某天早晨被最熟悉它的老师傅亲手停下。铜片和模具的微距镜头撑起叙事，用PrunaAI的P-Video-2-Pro制作。</td><td width="33%" valign="top"><a href="https://x.com/apilpirman/status/2130686707356119049"><img src="https://pbs.twimg.com/amplify_video_thumb/2130686622710861824/img/WB7lgRjSMAHXwOZs?format=webp&amp;name=small" alt="昭和风怪片：胡子枪手与发光眼巨兽对峙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=apilpirman-119049&amp;lang=zh">昭和风怪片：胡子枪手与发光眼巨兽对峙</a></b><br><sub>P-Video 2 Pro · @apilpirman · 🔖 1</sub><br>紫色暮色下，穿斑马纹西装、留翘胡子的持枪男子对上山后亮着眼睛的黑影，4:3画幅向日本老电影致意。用P-Video-2-Pro参考模型生成。</td><td width="33%" valign="top"><a href="https://x.com/teesjnr/status/2119891631767790043"><img src="https://pbs.twimg.com/amplify_video_thumb/2119890856266108928/img/cSfh9jtiblM-UdDO?format=webp&amp;name=small" alt="女子走进诡异的十三楼走廊" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=teesjnr-790043&amp;lang=zh">女子走进诡异的十三楼走廊</a></b><br><sub>P-Video 2 Pro · @teesjnr · 🔖 2</sub><br>电梯亮出数字 13，穿风衣的女子独自走进昏暗、像医院一样的走廊，是一段灵异悬疑小短片。用 Pruna P-Video-2-Pro 生成。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/apilpirman/status/2127338487716471118"><img src="https://pbs.twimg.com/amplify_video_thumb/2127338396783935488/img/tXftUGZIqKnQX734?format=webp&amp;name=small" alt="六张静帧拼出的和服夜樱场景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=apilpirman-471118&amp;lang=zh">六张静帧拼出的和服夜樱场景</a></b><br><sub>P-Video 2 Pro · @apilpirman · 🔖 1</sub><br>作者把6张静帧做成约23秒的场景：寺院屋檐、垂枝樱和穿和服的女子，静帧作为关键帧交给P-Video-2-Pro参考模型。</td><td width="33%" valign="top"><a href="https://x.com/PlangtonI/status/2128555463990268013"><img src="https://pbs.twimg.com/amplify_video_thumb/2128554750824370176/img/tzJdhp_7zaEiZdCI?format=webp&amp;name=small" alt="风雪城门下，骑士率先出征" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=plangtoni-268013&amp;lang=zh">风雪城门下，骑士率先出征</a></b><br><sub>P-Video 2 Pro · @PlangtonI · ♥ 13</sub><br>冰天雪地里，军队列阵、骑士穿过铁闸城门，又在残旗旁高举长剑，讲一个明知败局仍率先出击的故事。用PrunaAI的P-Video-2-Pro参考图模型制作。</td><td width="33%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=zeng_wt-913695&amp;lang=zh">烛光窗前的圣诞守候MV</a></b><br><sub>P-Video 2 Pro · @zeng_wt · ♥ 3</sub><br>一分钟的35毫米胶片感MV，讲圣诞夜守在窗边等待的心情。关键帧和静帧来自p-image-2，对口型演唱用P-Video-2-Pro-Avatar，氛围空镜用P-Video-2-Pro。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=lordartcry-513939&amp;lang=zh">电梯偶遇爆炸头，大爷也跟着潮了</a></b><br><sub>P-Video 2 Pro · @lordartcry · ♥ 17</sub><br>竖屏搞笑短片：大爷在电梯里被年轻人的超大爆炸头惊到，转眼自己也顶着雪白爆炸头、换上潮装一起亮相。用PrunaAI参考模型制作，带时间轴的提示词放在回复里。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
