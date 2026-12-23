# CogVideoX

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
| **输入方式** | 纯文字、图生视频、视频输入与编辑 |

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

本站按官方写法写的语法示例，效果因次而异。

**开源版：一段完整的英文描述，动作按顺序写。**

```text
An orange tabby cat sits on a sunny windowsill beside a small pot of basil. It watches a sparrow outside, lifts one paw and taps the glass twice; the sparrow hops back along the ledge. Warm morning light falls across the cat's whiskers and the white window frame. The camera holds a close view at the cat's eye level, then moves slightly closer. Realistic, soft colours.
```

**CogVideoX-3（智谱 API）能用中文，写得短而具体就行。**

```text
雨天的石板小巷，一位老人撑着红伞慢慢走远，雨滴在水洼里荡开，镜头固定，电影感。
```

[官方提示指南 ↗](https://github.com/zai-org/CogVideo#prompt-optimization) · [CogVideoX ↗](https://github.com/zai-org/CogVideo)

<a id="official-prompts"></a>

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

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L5) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/cf5953ea-96d3-48fd-9907-c4708752c714)</sub>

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

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L9) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/c182f606-8f8c-421d-b414-8487070fcfcb)</sub>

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

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L11) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/7db2bbce-194d-434d-a605-350254b6c298)</sub>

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

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L13) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/62b01046-8cab-44cc-bd45-4d965bb615ec)</sub>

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

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L15) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/d78e552a-4b3f-4b81-ac3f-3898079554f6)</sub>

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

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L17) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/30894f12-c741-44a2-9e6e-ddcacc231e5b)</sub>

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

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L19) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/926575ca-7150-435b-a0ff-4900a963297b)</sub>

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

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L25) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/ea3af39a-3160-4999-90ec-2f7863c5b0e9)</sub>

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

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L29) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/941d6661-6a8d-4a1b-b912-59606f0b2841)</sub>

### 暴雨中奔向家的男孩

用天气撑起一个故事节拍：孩子的努力、雨的动势、远处温暖的家作为目标（原文里的“闪电”“雷鸣”本来就是中文）。

```text
A small boy, head bowed and determination etched on his face, sprints through the torrential downpour as闪电 crackles and 雷鸣 rumbles in the distance. The relentless rain pounds the ground, creating a chaotic dance of water droplets that mirror the Dramatic sky's anger. In the far background, the silhouette of a cozy home beckons, a faint beacon of safety and warmth amidst the fierce weather. The scene is one of perseverance and the unyielding spirit of a child braving the elements.
```

<details><summary>中文译文</summary>

```text
一个小男孩低着头，脸上写满决心，冒着倾盆大雨奔跑，远处闪电噼啪、雷鸣滚滚。大雨无情地砸在地上，水花四处飞舞，像是在呼应天空的怒气。远处，一座温馨小屋的剪影在召唤他，像风雨里一盏微弱的灯，让人感到安全和温暖。这一幕讲的是坚持，是一个孩子迎着风雨不肯服输的劲头。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L7) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。</sub>

### 卡通星空下登顶的宇航员

有意混搭风格（卡通星空配写实场景），并指定点缀色。

```text
An astronaut stands triumphantly at the peak of a towering mountain. Panorama of rugged peaks and valleys. Very futuristic vibe and animated aesthetic. Highlights of purple and golden colors in the scene. The sky is looks like an animated/cartoonish dream of galaxies, nebulae, stars, planets, moons, but the remainder of the scene is mostly realistic.
```

<details><summary>中文译文</summary>

```text
一名宇航员昂然站在高耸山峰之巅。群峰与山谷的全景。极具未来感的氛围与动画美学。画面点缀紫色与金色。天空像是动画/卡通般的梦境，布满星系、星云、恒星、行星和卫星，但其余场景大体写实。
```

</details>

<sub>[Hugging Face Diffusers CogVideoX examples](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/src/diffusers/pipelines/cogvideo/pipeline_cogvideox_fun_control.py#L63) · [Apache-2.0](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 暮色中海鸥盘旋的海浪

风景提示词把运动分层（海浪、闪光、海鸥），从全景一路写到特写。

```text
A vast, shimmering ocean flows gracefully under a twilight sky, its waves undulating in a mesmerizing dance of blues and greens. The surface glints with the last rays of the setting sun, casting golden highlights that ripple across the water. Seagulls soar above, their cries blending with the gentle roar of the waves. The horizon stretches infinitely, where the ocean meets the sky in a seamless blend of hues. Close-ups reveal the intricate patterns of the waves, capturing the fluidity and dynamic beauty of the sea in motion.
```

<details><summary>中文译文</summary>

```text
暮色天空下，广阔而波光粼粼的大海优雅地流动，蓝绿交织的海浪如一场迷人的舞蹈起伏翻涌。海面映着夕阳最后的光线闪烁，金色高光在水面荡漾。海鸥在上空翱翔，叫声与海浪轻柔的轰鸣交融。地平线无尽延展，海与天在色彩中浑然一体。特写展现海浪精细的纹理，捕捉大海流动中的灵动与美。
```

</details>

<sub>[Hugging Face Diffusers CogVideoX examples](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/docs/source/en/training/cogvideox.md?plain=1#L243) · [Apache-2.0](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 从六个词扩写出的海滩女子

CogVideoX 演示里把 “a girl is on the beach” 扩写成长描述的范例：先写穿着和场景，再用 Moments later、Then、Finally 推进。

```text
A radiant woman stands on a deserted beach, arms outstretched, wearing a beige trench coat, white blouse, light blue jeans, and chic boots, against a backdrop of soft sky and sea. Moments later, she is seen mid-twirl, arms exuberant, with the lighting suggesting dawn or dusk. Then, she runs along the beach, her attire complemented by an off-white scarf and black ankle boots, the tranquil sea behind her. Finally, she holds a paper airplane, her pose reflecting joy and freedom, with the ocean's gentle waves and the sky's soft pastel hues enhancing the serene ambiance.
```

<details><summary>中文译文</summary>

```text
一位容光焕发的女子站在空无一人的海滩上，张开双臂，身穿米色风衣、白色衬衫、浅蓝牛仔裤和时髦短靴，背景是柔和的天空与大海。片刻之后，她正转圈到一半，双臂欢快扬起，光线像是黎明或黄昏。接着她沿着海滩奔跑，装束配上米白色围巾和黑色踝靴，身后是宁静的大海。最后她手持一架纸飞机，姿态透着喜悦与自由，轻柔的海浪和天空淡淡的粉彩色调让氛围更显恬静。
```

</details>

<sub>[CogVideo Gradio demo prompt-enhancer examples](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/inference/gradio_composite_demo/app.py#L189) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 复古白色 SUV 扬尘爬山路

先把机位固定在车后，再围着这个视角写土路、树和天空。

```text
The camera follows behind a white vintage SUV with a black roof rack as it speeds up a steep dirt road surrounded by pine trees on a steep mountain slope, dust kicks up from it’s tires, the sunlight shines on the SUV as it speeds along the dirt road, casting a warm glow over the scene. The dirt road curves gently into the distance, with no other cars or vehicles in sight. The trees on either side of the road are redwoods, with patches of greenery scattered throughout. The car is seen from the rear following the curve with ease, making it seem as if it is on a rugged drive through the rugged terrain. The dirt road itself is surrounded by steep hills and mountains, with a clear blue sky above with wispy clouds.
```

<details><summary>中文译文</summary>

```text
镜头跟在一辆带黑色车顶行李架的白色复古 SUV 后面，它沿着陡峭山坡上松树环绕的土路飞快爬升，车轮扬起尘土，阳光照在飞驰的 SUV 上，给整个画面镀上暖光。土路缓缓弯向远方，看不到其他车辆。路两旁是红杉，夹杂着一片片绿植。从车后方看去，车子轻松过弯，像是在崎岖地形上越野。土路周围是陡峭的丘陵和群山，上方是飘着薄云的清澈蓝天。
```

</details>

<sub>[CogVideoX-2b model card](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/README.md?code=true#L70) · [Apache-2.0](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/LICENSE) · 提示词原样取自 CogVideoX-2b 模型卡（只去掉一条开头的空格）；GitHub 画廊里已收录的不再重复。© 智谱 AI，Apache-2.0。 · [▶ 官方样片](https://github.com/user-attachments/assets/9de41efd-d4d1-4095-aeda-246dd834e91d)</sub>

### 废墟城市里小女孩的特写

一句交代废墟，剩下全写脸和眼神，特写的情绪就出来了。

```text
In the haunting backdrop of a war-torn city, where ruins and crumbled walls tell a story of devastation, a poignant close-up frames a young girl. Her face is smudged with ash, a silent testament to the chaos around her. Her eyes glistening with a mix of sorrow and resilience, capturing the raw emotion of a world that has lost its innocence to the ravages of conflict.
```

<details><summary>中文译文</summary>

```text
在一座饱受战火的城市里，废墟和残垣讲述着毁灭的故事，一个动人的特写对准了一个小女孩。她脸上沾着灰烬，无声地见证着周围的混乱。她的眼里闪着悲伤与坚韧，定格下一个在战争中失去纯真的世界最真实的情绪。
```

</details>

<sub>[CogVideoX-2b model card](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/README.md?code=true#L82) · [Apache-2.0](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/LICENSE) · 提示词原样取自 CogVideoX-2b 模型卡（只去掉一条开头的空格）；GitHub 画廊里已收录的不再重复。© 智谱 AI，Apache-2.0。 · [▶ 官方样片](https://github.com/user-attachments/assets/938529c4-91ae-4f60-b96b-3c3947fa63cb)</sub>

### 竹林里弹吉他的熊猫

主角、小观众、光线、背景，各用一句话交代清楚。

```text
A panda, dressed in a small, red jacket and a tiny hat, sits on a wooden stool in a serene bamboo forest. The panda's fluffy paws strum a miniature acoustic guitar, producing soft, melodic tunes. Nearby, a few other pandas gather, watching curiously and some clapping in rhythm. Sunlight filters through the tall bamboo, casting a gentle glow on the scene. The panda's face is expressive, showing concentration and joy as it plays. The background includes a small, flowing stream and vibrant green foliage, enhancing the peaceful and magical atmosphere of this unique musical performance.
```

<details><summary>中文译文</summary>

```text
一只穿着红色小外套、戴着小帽子的熊猫坐在宁静竹林里的木凳上。它毛茸茸的爪子拨弄一把迷你木吉他，弹出轻柔悦耳的旋律。旁边几只熊猫围过来好奇地看，有的还跟着节奏拍手。阳光从高高的竹子间洒下，给画面蒙上柔和的光。熊猫表情生动，弹奏时显得专注又开心。背景里有一条小溪和鲜绿的枝叶，让这场独特的演奏更显宁静又梦幻。
```

</details>

<sub>[CogVideoX-2b model card](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/README.md?code=true#L222) · [Apache-2.0](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/LICENSE) · 提示词原样取自 CogVideoX-2b 模型卡（只去掉一条开头的空格）；GitHub 画廊里已收录的不再重复。© 智谱 AI，Apache-2.0。</sub>

## 社区案例（3）

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/Kijaidesign/status/1857450536091484527"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1857450163788206081/pu/img/hsdPDhqefk7bcmA3?format=webp&amp;name=small" alt="单图环绕秋日河畔小木屋" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kijaidesign-484527&amp;lang=zh">单图环绕秋日河畔小木屋</a></b><br><sub>CogVideoX 1.5 · @Kijaidesign · 🔖 178</sub><br>一张金秋林间河畔小屋的静图，变成 8 秒竖屏环绕镜头。用 CogVideoX 1.5 图生视频加 DimensionX 环绕 LoRA 制作，底图是作者早前用 Lumina 生成的。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/RisingSayak/status/1884916047779893398"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1884914947278417920/pu/img/5UE-EMnHyd4gq5ar?format=webp&amp;name=small" alt="微调出的压扁、崩塌和切开特效" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=risingsayak-893398&amp;lang=zh">微调出的压扁、崩塌和切开特效</a></b><br><sub>CogVideoX · @RisingSayak · 🔖 57</sub><br>作者用小数据集微调 CogVideoX 做特效：液压机压扁汉堡、刀切开红杯子露出蛋糕层，还有物体崩散和爆燃。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ingi_erlingsson/status/1881751662135746954"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1881748995384430592/pu/img/Yz8XCDZmK5AY5wiv?format=webp&amp;name=small" alt="粗糙草稿动画变成实拍质感画面" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ingi_erlingsson-746954&amp;lang=zh">粗糙草稿动画变成实拍质感画面</a></b><br><sub>CogVideoX · @ingi_erlingsson · 🔖 33</sub><br>左边是在实拍素材上粗略摆出的动作草稿，右边是 NoiseWarp 配 CogVideoX 在 ComfyUI 里生成的结果：手、翻滚的汽车、水上的笑脸球都照着草稿动。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
