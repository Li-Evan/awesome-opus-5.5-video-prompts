# CogVideoX（CogVideoX）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/cogvideox.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=cogvideox&lang=zh)

> 智谱开源的视频模型。1.5 版只有 5B；更早的 2B 更轻，但只能出 720x480、6 秒的视频。两者开省显存模式后普通显卡都能跑。更新的 CogVideoX-3 只能走 API，可以配音效。

| | |
|---|---|
| **最新版本** | 1.5 |
| **发布时间** | 2024-11-08 |
| **状态** | 可用 |
| **厂商** | 智谱 |
| **哪里能用** | 开源权重（GitHub、Hugging Face）；CogVideoX-3 走智谱 API |
| **价格** | 权重免费；CogVideoX-3 API 每条 1 元 |
| **单条时长** | 5 或 10 秒 |
| **分辨率** | 1360x768，16 帧 |
| **声音** | 开源版无声 |
| **输入方式** | 纯文字, 图生视频, 视频输入与编辑 |

CogVideoX-3（2025 年 7 月）最高 4K、30 或 60 帧。2B 权重是 Apache 2.0，5B 用 CogVideoX 自己的许可证。

## CogVideoX 提示词怎么写

**公式**

```text
（开源版请照这个结构用英文写）
[主体及外貌]在[地点][做什么]，[周围有什么]。
[光线和颜色]。
[视角和运镜]。
[风格]。
```

**要这样写**

- 先让大模型把一句话扩写成详细描述，仓库里有现成脚本。
- 开源模型只认英文。
- 长度控制在约 220 个 token 以内。
- 图生视频写能从这张图自然动起来的动作。

**别这样写**

- 图生视频别要求切镜头或换场景。
- 开源模型别直接写中文。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**开源版：一段完整的英文描述，动作按顺序写。**

```text
An orange tabby cat sits on a sunny windowsill beside a small pot of basil. It watches a sparrow outside, lifts one paw and taps the glass twice; the sparrow hops back along the ledge. Warm morning light falls across the cat's whiskers and the white window frame. The camera holds a close view at the cat's eye level, then moves slightly closer. Realistic, soft colours.
```

**CogVideoX-3（智谱 API）能用中文，写得短而具体就行。**

```text
雨天的石板小巷，一位老人撑着红伞慢慢走远，雨滴在水洼里荡开，镜头固定，电影感。
```

[官方提示指南 ↗](https://github.com/zai-org/CogVideo#prompt-optimization) · [CogVideoX ↗](https://github.com/zai-org/CogVideo)

## 官方公开、可直接复制的提示词

### 蝴蝶纷飞的花园、喷泉与木椅

按远近分层写场景：飞舞的蝴蝶、后面的喷泉、树荫下静止的木椅。

```text
A garden comes to life as a kaleidoscope of butterflies flutters amidst the blossoms, their delicate wings casting shadows on the petals below. In the background, a grand fountain cascades water with a gentle splendor, its rhythmic sound providing a soothing backdrop. Beneath the cool shade of a mature tree, a solitary wooden chair invites solitude and reflection, its smooth surface worn by the touch of countless visitors seeking a moment of tranquility in nature's embrace.
```

<details><summary>中文译文</summary>

```text
花园活了过来：万花筒般的蝴蝶在花丛中翩翩飞舞，纤薄的翅膀在下方花瓣上投下影子。背景里，一座宏伟的喷泉以轻柔的气势倾泻水流，有节奏的水声构成舒缓的衬底。一棵大树的阴凉下，一把孤零零的木椅邀人独处沉思，光滑的椅面被无数来此寻找片刻宁静的访客磨得发亮。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L5) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。</sub>

### 宇航员在火星上与外星人握手

先定一个清楚的核心动作（握手），再把火箭和天空摆在周围。

```text
A suited astronaut, with the red dust of Mars clinging to their boots, reaches out to shake hands with an alien being, their skin a shimmering blue, under the pink-tinged sky of the fourth planet. In the background, a sleek silver rocket, a beacon of human ingenuity, stands tall, its engines powered down, as the two representatives of different worlds exchange a historic greeting amidst the desolate beauty of the Martian landscape.
```

<details><summary>中文译文</summary>

```text
一名穿着宇航服的宇航员，靴子上沾着火星的红色尘土，在第四颗行星泛粉的天空下，伸手与一位皮肤闪着蓝光的外星生命握手。背景里，一枚光滑的银色火箭象征着人类的智慧，高高矗立，发动机已经熄火；两个世界的代表在荒凉而美丽的火星地貌中完成了历史性的问候。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L9) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。</sub>

### 夕阳海边作画的老人

用风吹银发、衬衫鼓起、茶冒热气这些细节，让坐着的人物也有动感。

```text
An elderly gentleman, with a serene expression, sits at the water's edge, a steaming cup of tea by his side. He is engrossed in his artwork, brush in hand, as he renders an oil painting on a canvas that's propped up against a small, weathered table. The sea breeze whispers through his silver hair, gently billowing his loose-fitting white shirt, while the salty air adds an intangible element to his masterpiece in progress. The scene is one of tranquility and inspiration, with the artist's canvas capturing the vibrant hues of the setting sun reflecting off the tranquil sea.
```

<details><summary>中文译文</summary>

```text
一位神情安详的老先生坐在水边，身旁放着一杯冒热气的茶。他手握画笔，全神贯注地在一块支在风化小桌上的画布上画油画。海风拂过他的银发，轻轻鼓起他宽松的白衬衫，咸咸的空气为这幅正在创作的杰作添上一丝无形的韵味。画面宁静而富有灵感，画布上捕捉着夕阳在平静海面上映出的绚丽色彩。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L11) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。</sub>

### 酒吧紫光里的沉思特写

人像短公式：有色主光、一个细微动作、虚化背景。

```text
In a dimly lit bar, purplish light bathes the face of a mature man, his eyes blinking thoughtfully as he ponders in close-up, the background artfully blurred to focus on his introspective expression, the ambiance of the bar a mere suggestion of shadows and soft lighting.
```

<details><summary>中文译文</summary>

```text
昏暗的酒吧里，紫色的光洒在一个成熟男人的脸上，他若有所思地眨着眼睛，特写镜头；背景被有意虚化，聚焦他内省的神情，酒吧的氛围只剩下若隐若现的阴影和柔光。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L13) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。</sub>

### 戴墨镜的金毛冲向镜头

用相对镜头的方式写运动：狗从远处跑来，在画面里越来越大。

```text
A golden retriever, sporting sleek black sunglasses, with its lengthy fur flowing in the breeze, sprints playfully across a rooftop terrace, recently refreshed by a light rain. The scene unfolds from a distance, the dog's energetic bounds growing larger as it approaches the camera, its tail wagging with unrestrained joy, while droplets of water glisten on the concrete behind it. The overcast sky provides a dramatic backdrop, emphasizing the vibrant golden coat of the canine as it dashes towards the viewer.
```

<details><summary>中文译文</summary>

```text
一只戴着时髦黑色墨镜的金毛寻回犬，长毛在风中飘动，在刚下过小雨的屋顶露台上欢快地奔跑。画面从远处开始，狗狗活力十足地蹦跳着冲向镜头、身影越来越大，尾巴尽情摇摆，身后的水泥地上水珠闪闪发亮。阴天的天空作为富有戏剧感的背景，衬得它金色的皮毛格外鲜亮。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L15) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。</sub>

### 柳岸湖面上的天鹅

用摇摆、滑行、涟漪这类轻柔动词拼出安静的自然镜头。

```text
On a brilliant sunny day, the lakeshore is lined with an array of willow trees, their slender branches swaying gently in the soft breeze. The tranquil surface of the lake reflects the clear blue sky, while several elegant swans glide gracefully through the still water, leaving behind delicate ripples that disturb the mirror-like quality of the lake. The scene is one of serene beauty, with the willows' greenery providing a picturesque frame for the peaceful avian visitors.
```

<details><summary>中文译文</summary>

```text
阳光灿烂的日子里，湖岸边排列着一行柳树，细长的枝条在微风中轻轻摇摆。平静的湖面映出清澈的蓝天，几只优雅的天鹅在静水中缓缓滑过，身后留下细细的涟漪，打破了镜面般的湖水。画面宁静优美，翠绿的柳树为这些安详的水鸟构成了一幅如画的边框。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L17) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。</sub>

### 昏暗婴儿房里哄睡的母亲

暖色夜灯和挂饰投影定下情绪；香味、嗓音这类描写在画面里是看不见的。

```text
A Chinese mother, draped in a soft, pastel-colored robe, gently rocks back and forth in a cozy rocking chair positioned in the tranquil setting of a nursery. The dimly lit bedroom is adorned with whimsical mobiles dangling from the ceiling, casting shadows that dance on the walls. Her baby, swaddled in a delicate, patterned blanket, rests against her chest, the child's earlier cries now replaced by contented coos as the mother's soothing voice lulls the little one to sleep. The scent of lavender fills the air, adding to the serene atmosphere, while a warm, orange glow from a nearby nightlight illuminates the scene with a gentle hue, capturing a moment of tender love and comfort.
```

<details><summary>中文译文</summary>

```text
一位中国母亲身披柔和粉彩色长袍，在婴儿房宁静角落的舒适摇椅里轻轻地前后摇晃。昏暗的卧室里，天花板上垂挂着童趣的旋转挂饰，在墙上投下跳动的影子。她的宝宝裹在精致的花纹毯子里，靠在她胸前，先前的哭声已变成满足的咿呀声，母亲轻柔的嗓音正哄着小家伙入睡。空气中弥漫着薰衣草香，增添了安宁气息，旁边夜灯暖橙色的光柔柔照亮画面，记录下一个温柔、有爱和安心的瞬间。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L19) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。</sub>

### 蓝地毯上航行的玩具船

点明地毯在扮演大海，室内静物就变成了一场冒险。

```text
A detailed wooden toy ship with intricately carved masts and sails is seen gliding smoothly over a plush, blue carpet that mimics the waves of the sea. The ship's hull is painted a rich brown, with tiny windows. The carpet, soft and textured, provides a perfect backdrop, resembling an oceanic expanse. Surrounding the ship are various other toys and children's items, hinting at a playful environment. The scene captures the innocence and imagination of childhood, with the toy ship's journey symbolizing endless adventures in a whimsical, indoor setting.
```

<details><summary>中文译文</summary>

```text
一艘精致的木制玩具船，桅杆和船帆雕刻繁复，在一块模仿海浪的厚绒蓝地毯上平稳滑行。船身漆成浓郁的棕色，开着小小的窗户。柔软有纹理的地毯是绝佳背景，好像一片海洋。船周围散落着各种其他玩具和儿童用品，暗示这是一个游戏环境。画面捕捉了童年的天真和想象力，玩具船的旅程象征着在这个奇幻室内场景里无尽的冒险。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L25) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。</sub>

### 喷画小鸟的街头艺术家

短提示词也把谁、穿什么、在哪、拿什么、做什么交代齐了。

```text
A street artist, clad in a worn-out denim jacket and a colorful bandana, stands before a vast concrete wall in the heart, holding a can of spray paint, spray-painting a colorful bird on a mottled wall.
```

<details><summary>中文译文</summary>

```text
一位街头艺术家穿着旧牛仔外套、戴着彩色头巾，站在市中心一面巨大的水泥墙前，手握喷漆罐，在斑驳的墙上喷画一只彩色的鸟。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L29) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。</sub>

<sub>最后更新于 2026-12-22。</sub>
