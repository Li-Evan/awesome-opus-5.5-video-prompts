# 万相（Wan）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/wan.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=wan&lang=zh)

> 阿里的视频模型。HappyWan 最多带 70 个参考素材，一次生成最长 45 秒的有声视频；较早的 Wan 2.2 开放权重（Apache 2.0），可自己部署。

| | |
|---|---|
| **最新版本** | HappyWan |
| **发布时间** | 2026-12-07 |
| **状态** | 可用 |
| **厂商** | 阿里巴巴 |
| **哪里能用** | HappyWan 官网、阿里云百炼；Wan 2.2 开源 |
| **价格** | 百炼北京 ¥0.3 / 0.6 / 1.2 每秒（480p/720p/1080p）；Wan 2.2 免费自部署 |
| **单条时长** | 2–45 秒；Wan 2.2 约 5 秒 |
| **分辨率** | 480p–1080p，Prime 版到 4K；2.2 为 480p/720p |
| **声音** | HappyWan 有对白、配乐、音效；2.2 文生/图生视频无声 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

百炼上还有 Wan 3.0（最长 30 秒）和较早的 Wan 2.7（2–15 秒，720p 或 1080p）。Wan 3.0 和 HappyWan 都没开放权重；最新的开源版本是 Wan 2.2 及 Wan-Animate-2 等衍生模型。HappyWan API 的输入视频时长也计费。

## 万相 提示词怎么写

**公式**

```text
[视频类型、主要事件、整体调子]。
素材：@图1 是[角色]，保留[长相、服装]；@音频1 是[角色]的声音。
整体设定：[地点、时间、天气]；[人物]；[光线、色彩、质感]；[配乐和环境声]。不要字幕。
分镜1（0:00–[0:08]）：[主体][动作]；[景别、运镜]；[台词或声音]。
分镜2（[0:08]–[0:15]）：[接下来发生什么]。
```

**要这样写**

- 素材按上传顺序叫 @图1、@视频1、@音频1，写清保留什么、忽略什么。
- 长视频按首尾相接的时间段写分镜，每段写动作、镜头和声音。
- 台词逐字写出并指明谁说；配乐什么时候进、什么时候淡出也写清。
- 要排除就直说：“不要字幕”“无BGM”“不要切镜”。
- 图生视频只写怎么动、怎么运镜；想让镜头不动就写“固定机位”。
- 本地跑 Wan 2.2 时打开提示词扩写（--use_prompt_extend）。

**别这样写**

- 不想要台词或配乐就要写明，否则模型会自己加。
- 别在一个时间段里塞太多，动作会挤、语速会变快。
- 别在提示词里给素材另起名字，一直用 @图1 这类标签。
- 标准版 HappyWan 出不了 4K 或 HDR，要用 Prime 版。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**HappyWan 写法：概要、素材、整体设定、分镜。**

```text
A 20-second quiet comedy: an old fisherman loses a staring contest with a pelican on a wooden pier.
References: @Image1 is the fisherman; keep his face and green knit hat.
Overall: overcast afternoon, grey-green sea, soft light, documentary look; waves and creaking boards. No subtitles, no BGM.
Shot 1 (0:00–0:07): fixed wide shot. The pelican lands beside his bucket.
Shot 2 (0:07–0:14): alternating close-ups. Neither one blinks.
Shot 3 (0:14–0:20): he sighs, hands over a fish and mutters, "Fine. You win."
```

**中文可直接用 @图1 指代素材。**

```text
一支 12 秒的温情短片：清晨，奶奶在阳台给孙女扎辫子。
素材：@图1 是奶奶，保留她的脸和花围裙。
整体设定：老居民楼阳台，清晨侧光，暖色写实；有鸟叫和楼下早点摊的声音；不要字幕，无BGM。
分镜1（0:00–0:06）：固定机位中景，孙女坐在小板凳上，奶奶在身后梳头。
分镜2（0:06–0:12）：缓缓推近两人的手和红头绳，奶奶轻声说："别动，马上就好。"
```

[官方提示指南 ↗](https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-prompt-guide) · [Wan ↗](https://www.happywan.cn/)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 穿制服套装的虎斑小猫

动作迁移的写法：动作来自驱动视频，文字只写新角色长相和纯色背景。

```text
人物外观描述：一只银灰色虎斑纹的小猫，拥有圆润的脸庞、竖立的耳朵和巨大的圆形眼睛。它身穿一套深蓝色的制服套装，包括一件带有金色纽扣的西装外套和一条百褶裙。外套里面搭配着白色衬衫，领口处系着一个红色的蝴蝶结，袖口露出白色的衬衫边缘。背景描述：背景为纯白色，光线均匀明亮，无其他杂物或装饰。
```

<sub>[Wan-Animate 2 repository](https://github.com/Wan-Video/Wan-Animate-2/blob/3ad2fef7d61d6200c9c653e0fe47be7616b323f3/examples/demo1/prompt.txt#L1) · [Apache-2.0](https://github.com/Wan-Video/Wan-Animate-2/blob/3ad2fef7d61d6200c9c653e0fe47be7616b323f3/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 带动作幅度标签的古典舞

舞蹈模型的提示词像打标签：舞种、清晰度、动作平均和最大幅度，节奏交给音乐。

```text
一个人正在跳舞，舞蹈种类是古典舞,图像清晰程度高,人物动作平均幅度中等,人物动作最大幅度中等。
```

<sub>[Wan-Dancer repository](https://github.com/Wan-Video/Wan-Dancer/blob/e6c87a94ec733230dac15b924c015f6e6501e618/gen_video/prompt/%E5%8F%A4%E5%85%B8%E8%88%9E_local.txt#L1) · [Apache-2.0](https://github.com/Wan-Video/Wan-Dancer/blob/e6c87a94ec733230dac15b924c015f6e6501e618/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 戴墨镜的小狗草地狂奔

视频生视频示例：在上一步的小狗提示词里加上黑色墨镜，用第一段视频做底再生成（重绘强度 0.7）。

```text
纪实摄影风格画面，一只活泼的小狗戴着黑色墨镜在绿茵茵的草地上迅速奔跑。小狗毛色棕黄，戴着黑色墨镜，两只耳朵立起，神情专注而欢快。阳光洒在它身上，使得毛发看上去格外柔软而闪亮。背景是一片开阔的草地，偶尔点缀着几朵野花，远处隐约可见蓝天和几片白云。透视感鲜明，捕捉小狗奔跑时的动感和四周草地的生机。中景侧面移动视角。
```

<sub>[DiffSynth-Studio (ModelScope)](https://github.com/modelscope/DiffSynth-Studio/blob/7e0e5171c47404a6d1fc26f994253f7bd1adf2f3/examples/wanvideo/model_inference/Wan2.1-T2V-1.3B.py#L29) · [Apache-2.0](https://github.com/modelscope/DiffSynth-Studio/blob/7e0e5171c47404a6d1fc26f994253f7bd1adf2f3/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 宇航员在火星上骑机械马

先说骑手面朝镜头，再一层层加地表、步伐细节、天空和情绪。

```text
一名宇航员身穿太空服，面朝镜头骑着一匹机械马在火星表面驰骋。红色的荒凉地表延伸至远方，点缀着巨大的陨石坑和奇特的岩石结构。机械马的步伐稳健，扬起微弱的尘埃，展现出未来科技与原始探索的完美结合。宇航员手持操控装置，目光坚定，仿佛正在开辟人类的新疆域。背景是深邃的宇宙和蔚蓝的地球，画面既科幻又充满希望，让人不禁畅想未来的星际生活。
```

<sub>[DiffSynth-Studio (ModelScope)](https://github.com/modelscope/DiffSynth-Studio/blob/7e0e5171c47404a6d1fc26f994253f7bd1adf2f3/examples/wanvideo/model_inference/Wan2.1-T2V-14B.py#L20) · [Apache-2.0](https://github.com/modelscope/DiffSynth-Studio/blob/7e0e5171c47404a6d1fc26f994253f7bd1adf2f3/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 从枯花拉远到整座花园

首尾帧已给定，一句话只需说明两帧之间怎么走：镜头慢慢拉远。

```text
写实风格，一个女生手持枯萎的花站在花园中，镜头逐渐拉远，记录下花园的全貌。
```

<sub>[DiffSynth-Studio (ModelScope)](https://github.com/modelscope/DiffSynth-Studio/blob/7e0e5171c47404a6d1fc26f994253f7bd1adf2f3/examples/wanvideo/model_inference/Wan2.1-FLF2V-14B-720P.py#L28) · [Apache-2.0](https://github.com/modelscope/DiffSynth-Studio/blob/7e0e5171c47404a6d1fc26f994253f7bd1adf2f3/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 手舞足蹈讲话的数字人

音频驱动数字人：台词来自音频，文字只管说话时身体动得多大。

```text
The person is speaking enthusiastically, with their hands continuously waving.
```

<details><summary>中文译文</summary>

```text
这个人热情洋溢地说着话，双手不停挥动。
```

</details>

<sub>[FantasyTalking (Fantasy-AMAP, Alibaba)](https://github.com/Fantasy-AMAP/fantasy-talking/blob/8c2d0c9ce2441eb02b5cf1c10d23dbab5ce06677/README.md?plain=1#L61) · [Apache-2.0](https://github.com/Fantasy-AMAP/fantasy-talking/blob/8c2d0c9ce2441eb02b5cf1c10d23dbab5ce06677/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 六段式母子养蜂初体验

凡是有人物的片段都完整重复人物描述，切换提示词后角色不走样；第五段是没有人物的微距插入镜头。

```text
{"prompts": ["A beekeeper in her 40s, with a calm and gentle demeanor, is working in a sunny meadow filled with wildflowers. She is wearing a full protective white bee suit with a mesh hood, which obscures her face. She is holding a wooden frame covered with a teeming, buzzing mass of honeybees, examining the health of the hive. The air is filled with the low, constant hum of the bees and the sweet, waxy smell of honey. Her movements are slow and deliberate, a peaceful dance with thousands of tiny creatures.", "A beekeeper in her 40s, with a calm demeanor and wearing a full protective white bee suit with a mesh hood, is inspecting a hive. A young boy, about 8 years old, wearing a full protective white bee suit with a mesh hood, which obscures his face, is standing at a safe distance. He is clearly terrified of the buzzing insects. He is the beekeeper's son, and today is his first, very reluctant, lesson in the family business.", "The beekeeper in her 40s, with a calm demeanor and wearing a full protective white bee suit with a mesh hood, sees her son, a young boy about 8 years old, wearing a full protective white bee suit with a mesh hood. She puts the bee-covered frame carefully back in the hive and walks over to him. She kneels down and speaks to him in a calm, reassuring voice through her veil, telling him that the bees can sense his fear and that the suit will protect him. She tries to soothe his panic with her gentle confidence.", "The beekeeper in her 40s, with a calm demeanor and wearing a full protective white bee suit with a mesh hood, takes her son, a young boy about 8 years old, wearing a full protective white bee suit with a mesh hood, by his gloved hand. She leads him slowly towards the hive. She takes out a frame that has only a few bees on it and holds it up for him to see. She points out the queen bee, and the boy, his fear momentarily replaced by curiosity, leans in for a closer, still-hesitant look.", "The camera moves in for an extreme close-up, macro shot of the honeycomb. The shot focuses on the perfect, hexagonal wax cells. Some cells are filled with glistening, golden honey, while others contain the small, white larvae of baby bees. A few worker bees are visible in sharp detail, their fuzzy bodies covered in yellow pollen. The shot is a mesmerizing look at the intricate, beautiful, and highly organized world of the bee colony. The beekeepers are not in the frame.", "The camera pulls back to a medium shot. The beekeeper in her 40s, with a calm demeanor and wearing a full protective white bee suit with a mesh hood, is showing her son, a young boy about 8 years old, wearing a full protective white bee suit with a mesh hood, how to use the smoker to puff cool smoke and calm the bees. The boy's terror has subsided, and he is now watching with focused, if still slightly nervous, attention. The first, difficult step in overcoming his fear has been taken."]}
```

<details><summary>中文译文</summary>

```text
{"prompts": ["一位四十多岁、气质沉静温和的养蜂人，在开满野花、阳光明媚的草地上劳作。她穿着带网纱兜帽的全套白色防蜂服，兜帽遮住了她的脸。她捧着一个爬满嗡嗡蜜蜂的木质巢框，检查蜂群的健康状况。空气里满是蜜蜂持续的低鸣和蜂蜜甜润的蜡香。她的动作缓慢而从容，像是在与成千上万的小生命跳一支宁静的舞。", "一位四十多岁、神情沉静、身穿带网纱兜帽全套白色防蜂服的养蜂人正在检查蜂箱。一个约八岁的小男孩穿着带网纱兜帽的全套白色防蜂服，兜帽遮住了他的脸，站在安全距离之外。他显然很怕这些嗡嗡叫的虫子。他是养蜂人的儿子，今天是他第一次、极不情愿地学这门家传手艺。", "那位四十多岁、神情沉静、身穿带网纱兜帽全套白色防蜂服的养蜂人看见了儿子，一个约八岁、同样穿着带网纱兜帽全套白色防蜂服的小男孩。她把爬满蜜蜂的巢框小心放回蜂箱，走到他身边。她蹲下来，隔着面纱用平静安抚的声音对他说，蜜蜂能感觉到他的害怕，防蜂服会保护他。她想用温柔的自信抚平他的慌张。", "那位四十多岁、神情沉静、身穿带网纱兜帽全套白色防蜂服的养蜂人，牵起儿子（约八岁、同样穿着带网纱兜帽全套白色防蜂服的小男孩）戴手套的手，慢慢把他带向蜂箱。她抽出一个只有几只蜜蜂的巢框举给他看。她指出蜂王，男孩的恐惧一时被好奇取代，带着一丝迟疑凑近细看。", "镜头推近到蜂巢的大特写微距画面。焦点落在完美的六边形蜂蜡巢房上。有些巢房里盛满晶亮的金色蜂蜜，另一些里面是细小的白色蜜蜂幼虫。几只工蜂清晰可见，毛茸茸的身体沾着黄色花粉。这个镜头让人着迷地看到蜂群精巧、美丽、高度有序的世界。画面里没有养蜂人。", "镜头拉回中景。那位四十多岁、神情沉静、身穿带网纱兜帽全套白色防蜂服的养蜂人，正在教儿子（约八岁、同样穿着带网纱兜帽全套白色防蜂服的小男孩）用喷烟器喷出凉烟让蜜蜂平静下来。男孩的恐惧已经消退，他正专注地看着，虽然仍有一点紧张。克服恐惧艰难的第一步已经迈出。"]}
```

</details>

<sub>[MemFlow (Kling Team research, built on Wan 2.1)](https://github.com/KlingAIResearch/MemFlow/blob/7ed514771f5add2af7cc60889e8310ce2b70ab1e/prompts/interactive_example.jsonl?plain=1#L1) · [Apache-2.0](https://github.com/KlingAIResearch/MemFlow/blob/7ed514771f5add2af7cc60889e8310ce2b70ab1e/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 卡通老鼠与猫的奶酪城堡

六段讲完一个小喜剧：铺垫、闯入、对峙、高潮、反转、温情收尾，每段都重申场景和角色。

```text
{"prompts": ["A cartoon mouse with large ears and overalls is carefully stacking cheese blocks to build a castle on a kitchen floor. The kitchen is brightly colored and stylized. The castle is almost complete.", "The cartoon mouse building a cheese castle on the kitchen floor is interrupted by a sleek cartoon cat with a mischievous grin, who peeks around the corner of the kitchen counter. The cheese castle looks delicious.", "The cartoon mouse and the cartoon cat are on the kitchen floor. The mouse stands defensively in front of his cheese castle as the cat slowly saunters closer, licking its lips. The kitchen is bright.", "The cartoon mouse on the kitchen floor bravely squeaks at the cartoon cat, who is now towering over the cheese castle. The cat simply smirks and raises a paw.", "The cartoon mouse on the kitchen floor closes its eyes, expecting the worst, but the cartoon cat gently places a final, tiny block of cheese on the very top of the castle, completing it. The mouse opens its eyes in shock.", "The cartoon mouse and the cartoon cat sit side-by-side on the kitchen floor, admiring the now-complete cheese castle. The cat gives the mouse a friendly wink, and the mouse offers the cat a piece of cheese."]}
```

<details><summary>中文译文</summary>

```text
{"prompts": ["一只长着大耳朵、穿背带裤的卡通老鼠，正在厨房地板上小心地用奶酪块搭城堡。厨房色彩明快、风格化。城堡快要搭好了。", "正在厨房地板上搭奶酪城堡的卡通老鼠被打断了：一只身形修长、咧嘴坏笑的卡通猫从厨房台面拐角探出头来。奶酪城堡看起来很好吃。", "卡通老鼠和卡通猫在厨房地板上。猫慢悠悠地凑近、舔着嘴唇，老鼠挡在奶酪城堡前严阵以待。厨房很明亮。", "厨房地板上的卡通老鼠鼓起勇气对卡通猫吱吱叫，猫此刻已高高俯视着奶酪城堡。猫只是得意一笑，抬起了爪子。", "厨房地板上的卡通老鼠闭上眼睛，做好了最坏的打算，卡通猫却轻轻把最后一小块奶酪放到城堡最顶上，替它完工。老鼠睁开眼，大吃一惊。", "卡通老鼠和卡通猫并排坐在厨房地板上，欣赏终于完工的奶酪城堡。猫友好地朝老鼠眨眨眼，老鼠递给猫一块奶酪。"]}
```

</details>

<sub>[MemFlow (Kling Team research, built on Wan 2.1)](https://github.com/KlingAIResearch/MemFlow/blob/7ed514771f5add2af7cc60889e8310ce2b70ab1e/prompts/interactive_benchmark.jsonl?plain=1#L8) · [Apache-2.0](https://github.com/KlingAIResearch/MemFlow/blob/7ed514771f5add2af7cc60889e8310ce2b70ab1e/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 五镜头城堡巫师仪式

改写前的用户简版输入：先给全局场景和风格，再让每个编号镜头只写一个动作。

```text
Global scene: Medieval Castle Magic Ritual. Global style: Moonlit magic, medieval gothic. Shot 1: The wizard stands in the moonlit castle courtyard, surrounded by ancient oil lamps. Shot 2: The wizard raises the staff, its crystal tip emitting blue light. Shot 3: The crystal's light intensifies, forming a complex magical circle. Shot 4: The wizard plants the staff, cracks spreading across the ground. Shot 5: An energy vortex forms above as the staff illuminates the entire courtyard.
```

<details><summary>中文译文</summary>

```text
全局场景：中世纪城堡的魔法仪式。整体风格：月光下的魔法、中世纪哥特。镜头 1：巫师站在月光照耀的城堡庭院里，周围摆着古老的油灯。镜头 2：巫师举起法杖，杖顶水晶发出蓝光。镜头 3：水晶的光越来越强，形成复杂的魔法阵。镜头 4：巫师将法杖插入地面，裂纹向四周蔓延。镜头 5：上空形成能量漩涡，法杖照亮整个庭院。
```

</details>

<sub>[MultiShotMaster (Kling Team research, built on Wan 2.1)](https://github.com/KlingAIResearch/MultiShotMaster/blob/1df812dda262639e4a3ca6e4a1da9000b0a8e124/infer_multishot_with_recaption_example.py#L66) · [Apache-2.0](https://github.com/KlingAIResearch/MultiShotMaster/blob/1df812dda262639e4a3ca6e4a1da9000b0a8e124/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 厨房里的女子与橘猫五镜头

全局描述里把主体编号定义一次，之后每个镜头都用同一编号写动作、背景和机位。

```text
{
    "global_caption": "Subject 1: A woman with shoulder-length brown hair wears a red, white, and black horizontally striped shirt and a dark skirt. Subject 2: A fluffy orange tabby cat with bright amber eyes, pink nose, and distinctive dark stripes across its round, chubby face. The whole scene takes place in a retro-style kitchen with patterned wallpaper and white cabinets. The visual style is modern television production, featuring clear imagery and naturalistic representation.",
    "shot0": "Subject 1 walks into the kitchen from the left, holding plates. She places a plate on the counter by the sink, then picks up food from it with a focused expression. The retro-style kitchen background includes a stove with pots, a sink with dishes, and patterned wallpaper. The camera is static, capturing Subject 1 from a side angle as she performs her actions.",
    "shot1": "Subject 1 is standing and moving slightly in a retro-style kitchen, holding a plate and appearing to be washing or handling dishes near the sink. She then moves towards a counter by the window, placing an item down. The background features patterned wallpaper, white cabinets, and a window revealing an outdoor fire escape. The camera remains static, providing a medium shot of Subject 1 and the kitchen.",
    "shot2": "Subject 1 is looking down with a focused and slightly smile expression. The background reveals a retro-style kitchen featuring white cabinets and patterned wallpaper. The camera remains static, capturing Subject 1 in a medium close-up shot.",
    "shot3": "Subject 2 is sitting on the ground, looking up at the camera. The camera is static, providing a close-up, overhead view of Subject 2. The background shows a patterned floor and the base of a white cabinet, consistent with a retro-style kitchen.",
    "shot4": "Subject 1 is crouching on the ground and petting Subject 2. Subject 1 is looking at Subject 2 and smiling. The background shows the body of a white cabinet, consistent with a retro-style kitchen. The camera remains static, providing a close-up view of Subject 1 and Subject 2."
}
```

<details><summary>中文译文</summary>

```text
{
    "global_caption": "主体 1：一位齐肩棕发的女子，穿红白黑横条纹上衣和深色裙子。主体 2：一只毛茸茸的橘色虎斑猫，琥珀色眼睛明亮，粉鼻子，圆胖的脸上有醒目的深色条纹。整个场景发生在一间复古风格的厨房，有花纹壁纸和白色橱柜。视觉风格是现代电视制作，画面清晰，呈现自然写实。",
    "shot0": "主体 1 端着盘子从左侧走进厨房。她把一个盘子放在水槽边的台面上，然后神情专注地从盘里拿起食物。复古厨房的背景里有放着锅的炉灶、堆着碗碟的水槽和花纹壁纸。镜头固定，从侧面拍下主体 1 的动作。",
    "shot1": "主体 1 站在复古厨房里微微走动，手里拿着盘子，像是在水槽边洗碗或收拾碗碟。接着她走向窗边的台面，把一样东西放下。背景是花纹壁纸、白色橱柜，以及一扇能看到室外防火梯的窗户。镜头保持固定，给出主体 1 与厨房的中景。",
    "shot2": "主体 1 低头，神情专注、略带笑意。背景是有白色橱柜和花纹壁纸的复古厨房。镜头保持固定，以中近景拍摄主体 1。",
    "shot3": "主体 2 坐在地上，抬头看着镜头。镜头固定，俯拍主体 2 的特写。背景是花纹地板和白色橱柜的底部，与复古厨房一致。",
    "shot4": "主体 1 蹲在地上抚摸主体 2。主体 1 看着主体 2 微笑。背景是白色橱柜的柜身，与复古厨房一致。镜头保持固定，给出主体 1 和主体 2 的特写。"
}
```

</details>

<sub>[MultiShotMaster (Kling Team research, built on Wan 2.1)](https://github.com/KlingAIResearch/MultiShotMaster/blob/1df812dda262639e4a3ca6e4a1da9000b0a8e124/toy_cases/toy_captions/test_case_4.json#L1-L8) · [Apache-2.0](https://github.com/KlingAIResearch/MultiShotMaster/blob/1df812dda262639e4a3ca6e4a1da9000b0a8e124/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 雏菊旁给狗狗拍照

主体参考生视频：把参考图里的颜色和细节在文字里再写一遍，方便模型对上。

```text
暖阳漫过草地，扎着双马尾、头戴绿色蝴蝶结、身穿浅绿色连衣裙的小女孩蹲在盛开的雏菊旁。她身旁一只棕白相间的狗狗吐着舌头，毛茸茸尾巴欢快摇晃。小女孩笑着举起黄红配色、带有蓝色按钮的玩具相机，将和狗狗的欢乐瞬间定格。
```

<sub>[Phantom subject-to-video examples](https://github.com/Phantom-video/Phantom/blob/bd84b602dcc949e23c89cbbf266b6f5975f2f025/infer.sh#L6) · [Apache-2.0](https://github.com/Phantom-video/Phantom/blob/bd84b602dcc949e23c89cbbf266b6f5975f2f025/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 老人牵小女孩走过雪中小屋

场景、老人、女孩三张参考图分别描述清楚，再用一个简单动作连起来。

```text
在被冰雪覆盖，周围盛开着粉色花朵，有蝴蝶飞舞，屋内透出暖黄色灯光的梦幻小屋场景下，一位头发灰白、穿着深绿色上衣的老人牵着梳着双丸子头、身着中式传统服饰、外披白色毛绒衣物的小女孩的手，缓缓前行，画面温馨宁静。
```

<sub>[Phantom subject-to-video examples](https://github.com/Phantom-video/Phantom/blob/bd84b602dcc949e23c89cbbf266b6f5975f2f025/infer.sh#L18) · [Apache-2.0](https://github.com/Phantom-video/Phantom/blob/bd84b602dcc949e23c89cbbf266b6f5975f2f025/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 卡通爷爷端起热咖啡

每个参考物都带颜色写出来，结尾再重申卡通画风。

```text
一位戴着黄色帽子、身穿黄色上衣配棕色背带的卡通老爷爷，在装饰有粉色和蓝色桌椅、悬挂着彩色吊灯且摆满彩色圆球装饰的清新卡通风格咖啡馆里，端起一只蓝色且冒着热气的咖啡杯，画面风格卡通、清新。
```

<sub>[Phantom subject-to-video examples](https://github.com/Phantom-video/Phantom/blob/bd84b602dcc949e23c89cbbf266b6f5975f2f025/infer.sh#L46) · [Apache-2.0](https://github.com/Phantom-video/Phantom/blob/bd84b602dcc949e23c89cbbf266b6f5975f2f025/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 怒海里挣扎的小帆船

先立一个主体，再堆风暴细节，最后指定推镜头和近景收尾。

```text
狂风巨浪的大海，镜头缓缓推进，一艘渺小的帆船在汹涌的波涛中挣扎漂荡。海面上白沫翻滚，帆船时隐时现，仿佛随时可能被巨浪吞噬。天空乌云密布，雷声轰鸣，海鸥在空中盘旋尖叫。帆船上的人们紧紧抓住缆绳，努力保持平衡。画面风格写实，充满紧张和动感。近景特写，强调风浪的冲击力和帆船的摇晃
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L6) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/txt2vid/out_video.mp4)</sub>

### 从首帧续拍：越野车上的电台通联

先描述首帧里已有的人和蒙尘的车，再让镜头推到面部特写。

```text
纪实摄影风格，前景是一位中国越野爱好者坐在越野车上，手持车载电台正在进行通联。他五官清晰，表情专注，眼神坚定地望向前方。越野车停在户外，车身略显脏污，显示出经历过的艰难路况。镜头从车外缓缓拉近，最后定格在人物的面部特写上，展现出他的坚定与热情。中景到近景，动态镜头运镜。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_pipeline.sh#L3) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/firstframe/out_video.mp4)</sub>

### 金凤凰掠过霓虹城市

局部重绘：先把新加的凤凰写细，再写下面城市和人群的反应。

```text
一只巨大的金色凤凰从繁华的城市上空展翅飞过，羽毛如火焰般璀璨，闪烁着温暖的光辉，翅膀雄伟地展开。凤凰高昂着头，目光炯炯，轻轻扇动翅膀，散发出淡淡的光芒。下方是熙熙攘攘的市中心，人群惊叹，车水马龙，红蓝两色的霓虹灯在夜空下闪烁。镜头俯视城市街道，捕捉这一壮丽的景象，营造出既神秘又辉煌的氛围。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L12) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/inpainting/out_video.mp4)</sub>

### 西安城墙化作数据流重组长安城

画面外扩里串起变化：定风格、无人机俯瞰、穿门触发，再从大远景推到特写。

```text
赛博朋克风格，无人机俯瞰视角下的现代西安城墙，镜头穿过永宁门时泛起金色涟漪，城墙砖块化作数据流重组为唐代长安城。周围的街道上流动的人群和飞驰的机械交通工具交织在一起，现代与古代的交融，城墙上的灯光闪烁，形成时空隧道的效果。全息投影技术展现历史变迁，粒子重组特效细腻逼真。大远景逐渐过渡到特写，聚焦于城门特效。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L15) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/outpainting/out_video.mp4)</sub>

### 小番茄落进牛奶的慢镜头

用慢镜头、红白反差、干净背景和垂直俯拍锁住一个瞬间。

```text
纪实摄影风格，一颗鲜红的小番茄缓缓落入盛着牛奶的玻璃杯中，溅起晶莹的水花。画面以慢镜头捕捉这一瞬间，水花在空中绽放，形成美丽的弧线。玻璃杯中的牛奶纯白，番茄的鲜红与之形成鲜明对比。背景简洁，突出主体。近景特写，垂直俯视视角，展现细节之美。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L21) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/flow/out_video.mp4)</sub>

### 给灰度视频上色：秋叶前的长发女孩

给灰度视频上色时，把每样东西的颜色都写出来，从黄裙子到红叶。

```text
镜头缓缓向右平移，身穿淡黄色坎肩长裙的长发女孩面对镜头露出灿烂的漏齿微笑。她的长发随风轻扬，眼神明亮而充满活力。背景是秋天红色和黄色的树叶，阳光透过树叶的缝隙洒下斑驳光影，营造出温馨自然的氛围。画面风格清新自然，仿佛夏日午后的一抹清凉。中景人像，强调自然光效和细腻的皮肤质感。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L24) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/gray/out_video.mp4)</sub>

### 椰树下的家庭庆祝派对

动作由姿态视频控制，文字只写有哪些人、各年龄段在干什么和光线。

```text
在一个热带的庆祝派对上，一家人围坐在椰子树下的长桌旁。桌上摆满了异国风味的美食。长辈们愉悦地交谈，年轻人兴奋地举杯碰撞，孩子们在沙滩上欢乐奔跑。背景中是湛蓝的海洋和明亮的阳光，营造出轻松的气氛。镜头以动态中景捕捉每个开心的瞬间，温暖的阳光映照着他们幸福的面庞。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L27) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/pose/out_video.mp4)</sub>

### 成鸟回巢喂雏鸟

按先后顺序讲动作、机位固定，适合用方框轨迹控制的场景。

```text
视频展示了一只成鸟在树枝上的巢中喂养它的幼鸟。成鸟在喂食的过程中，幼鸟张开嘴巴等待食物。随后，成鸟飞走，幼鸟继续等待。成鸟再次飞回，带回食物喂养幼鸟。整个视频的拍摄角度固定，聚焦于巢穴和鸟类的互动，背景是模糊的绿色植被，强调了鸟类的自然行为和生态环境。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L33) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/layout/out_video.mp4)</sub>

### 宫殿里挥手的银发精灵老人

有人脸参考图时，文字重申关键外貌，再补场景和环绕运镜。

```text
视频展示了一位长着尖耳朵的老人，他有一头银白色的长发和小胡子，穿着一件色彩斑斓的长袍，内搭金色衬衫，散发出神秘与智慧的气息。背景为一个华丽宫殿的内部，金碧辉煌。灯光明亮，照亮他脸上的神采奕奕。摄像机旋转动态拍摄，捕捉老人轻松挥手的动作。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L36) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/face/out_video.mp4)</sub>

### 换上草原骑马的淡紫长发骑手

写明服装、建模画风和固定机位，让换进来的角色融进原画面。

```text
视频展示了一个人在宽阔的草原上骑马。他有淡紫色长发，穿着传统服饰白上衣黑裤子，动画建模画风，看起来像是在进行某种户外活动或者是在进行某种表演。背景是壮观的山脉云的天空，给人一种宁静而广阔的感觉。整个视频的拍摄角度是固定的，重点展示了骑手和他的马。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L45) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。</sub>

### 油画女士戴上红心墨镜

一个清楚的小动作加一件新道具，保持古典油画风和固定机位。

```text
古典油画风格，背景是一条河边，画面中央一位成熟优雅的女人，穿着长裙坐在椅子上。她双手从怀里取出打开的红色心形墨镜戴上。固定机位。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L48) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/expand_anything/out_video.mp4)</sub>

### 天空之城里的合影

深度控制改画面：构图由原视频深度图锁定，文字给出新世界、氛围和拉远运镜。

```text
一群年轻人在天空之城拍摄集体照。画面中，一对年轻情侣手牵手，轻声细语，相视而笑，周围是飞翔的彩色热气球和闪烁的星星，营造出浪漫的氛围。天空中，暖阳透过飘浮的云朵，洒下斑驳的光影。镜头以近景特写开始，随着情侣间的亲密互动，缓缓拉远。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L18) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。</sub>

### 荧光无人机掠过西安城墙

线稿控制视频：颜色、超现实画风和切到砖纹的特写，都靠文字补上线稿给不了的信息。

```text
画面中荧光色彩的无人机从极低空高速掠过超现实主义风格的西安古城墙，尘埃反射着阳光。镜头快速切换至城墙上的砖石特写，阳光温暖地洒落，勾勒出每一块砖块的细腻纹理。整体画质清晰华丽，运镜流畅如水。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L30) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。</sub>

### 沙发上摇头的棕色小狗

图生视频写法：主体只给一个动作，再交代身后已有的陈设和灯光。

```text
一只棕色的狗摇着头，坐在舒适房间里的浅色沙发上。在狗的后面，架子上有一幅镶框的画，周围是粉红色的花朵。房间里柔和温暖的灯光营造出舒适的氛围。
```

<sub>[VideoX-Fun (Alibaba PAI)](https://github.com/aigc-apps/VideoX-Fun/blob/dca3c6db1c70bf3fda48064534695d6a4c6d11f7/examples/wan2.1_fun/predict_i2v.py#L113) · [Apache-2.0](https://github.com/aigc-apps/VideoX-Fun/blob/dca3c6db1c70bf3fda48064534695d6a4c6d11f7/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 用蒙版把小狗换成兔子

蒙版替换：场景句子和小狗版一样，只换主体和动作，新动物就能融进原房间。

```text
一只棕色的兔子舔了一下它的舌头，坐在舒适房间里的浅色沙发上。在兔子的后面，架子上有一幅镶框的画，周围是粉红色的花朵。房间里柔和温暖的灯光营造出舒适的氛围。
```

<sub>[VideoX-Fun (Alibaba PAI)](https://github.com/aigc-apps/VideoX-Fun/blob/dca3c6db1c70bf3fda48064534695d6a4c6d11f7/examples/wan2.2_vace_fun/predict_v2v_mask.py#L127) · [Apache-2.0](https://github.com/aigc-apps/VideoX-Fun/blob/dca3c6db1c70bf3fda48064534695d6a4c6d11f7/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 花园里白裙旋舞

控制视频跳舞：步子由控制视频决定，文字负责给人物穿衣、把花园填满。

```text
在这个阳光明媚的户外花园里，美女身穿一袭及膝的白色无袖连衣裙，裙摆在她轻盈的舞姿中轻柔地摆动，宛如一只翩翩起舞的蝴蝶。阳光透过树叶间洒下斑驳的光影，映衬出她柔和的脸庞和清澈的眼眸，显得格外优雅。仿佛每一个动作都在诉说着青春与活力，她在草地上旋转，裙摆随之飞扬，仿佛整个花园都因她的舞动而欢愉。周围五彩缤纷的花朵在微风中摇曳，玫瑰、菊花、百合，各自释放出阵阵香气，营造出一种轻松而愉快的氛围。
```

<sub>[VideoX-Fun (Alibaba PAI)](https://github.com/aigc-apps/VideoX-Fun/blob/dca3c6db1c70bf3fda48064534695d6a4c6d11f7/examples/wan2.1_fun/predict_v2v_control.py#L116) · [Apache-2.0](https://github.com/aigc-apps/VideoX-Fun/blob/dca3c6db1c70bf3fda48064534695d6a4c6d11f7/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 海边举相机的诗意舞步

主体参考生视频（脚本名里的 s2v 指 subject-to-video，没有音频输入）：传两张参考图，文字像散文诗一样按顺序写清拿相机的每个动作。

```text
海风作曲，浪花打拍。她握着一台亮黄色相机，双臂如翼般舒展流转。双手托举相机，在胸前划出轻柔的圆弧，时而高举过肩，迎向天际的光晕，时而缓缓贴近心口，倾听快门低语般的节奏。紫色长发在风中扬起，拂过肩头，仿佛与镜头共舞。她的目光随取景框游走，每一次微倾与回旋，都让镜头掠过海天相接的边际、摇曳的花丛。最后，呼吸一凝，稳稳对准水中倒影，轻轻按下快门——将风、光与心动，悄然收藏。
```

<sub>[VideoX-Fun (Alibaba PAI)](https://github.com/aigc-apps/VideoX-Fun/blob/dca3c6db1c70bf3fda48064534695d6a4c6d11f7/examples/wan2.2_vace_fun/predict_s2v.py#L127) · [Apache-2.0](https://github.com/aigc-apps/VideoX-Fun/blob/dca3c6db1c70bf3fda48064534695d6a4c6d11f7/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 小蓝鸟起飞（首尾帧）

首尾两帧已经给定，文字只写中间怎么飞和仰拍机位。

```text
CG animation style, a small blue bird takes off from the ground, flapping its wings. The bird’s feathers are delicate, with a unique pattern on its chest. The background shows a blue sky with white clouds under bright sunshine. The camera follows the bird upward, capturing its flight and the vastness of the sky from a close-up, low-angle perspective.
```

<details><summary>中文译文</summary>

```text
CG 动画风格，一只蓝色小鸟从地面起飞，扇动翅膀。小鸟羽毛细腻，胸前有独特花纹。背景是蓝天白云，阳光明媚。镜头跟着小鸟向上移动，用近景仰视角拍下它的飞翔和天空的辽阔。
```

</details>

<sub>[Wan 2.1 repository](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/README.md?plain=1#L433) · [Apache-2.0](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/LICENSE.txt) · 提示词原样取自 README 里的命令；和 Wan 2.2 重复的示例不再收录。© Wan 团队（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://github.com/user-attachments/assets/d37c589f-4b0f-4aef-bbf8-be854bee78b2)</sub>

### 穿红春服的女孩和卡通蛇过年

多张参考图时，把两个主体串进同一个动作，再加节日布置和光线。

```text
在一个欢乐而充满节日气氛的场景中，穿着鲜艳红色春服的小女孩正与她的可爱卡通蛇嬉戏。她的春服上绣着金色吉祥图案，散发着喜庆的气息，脸上洋溢着灿烂的笑容。蛇身呈现出亮眼的绿色，形状圆润，宽大的眼睛让它显得既友善又幽默。小女孩欢快地用手轻轻抚摸着蛇的头部，共同享受着这温馨的时刻。周围五彩斑斓的灯笼和彩带装饰着环境，阳光透过洒在她们身上，营造出一个充满友爱与幸福的新年氛围。
```

<sub>[Wan 2.1 repository](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/README.md?plain=1#L518) · [Apache-2.0](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/LICENSE.txt) · 提示词原样取自 README 里的命令；和 Wan 2.2 重复的示例不再收录。© Wan 团队（阿里巴巴），Apache-2.0。</sub>

### 猫狗搭档一起烤蛋糕

给两个角色各分一件活儿，最后一句交代房间和光线。

```text
A cat and a dog baking a cake together in a kitchen. The cat is carefully measuring flour, while the dog is stirring the batter with a wooden spoon. The kitchen is cozy, with sunlight streaming through the window.
```

<details><summary>中文译文</summary>

```text
厨房里，一只猫和一只狗一起烤蛋糕。猫仔细地量着面粉，狗用木勺搅拌面糊。厨房很温馨，阳光从窗户照进来。
```

</details>

<sub>[Wan 2.1 repository](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/README.md?plain=1#L248) · [Apache-2.0](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/LICENSE.txt) · 提示词原样取自 README 里的命令；和 Wan 2.2 重复的示例不再收录。© Wan 团队（阿里巴巴），Apache-2.0。</sub>

### 聚光灯下的拳击猫

一句话交代主体、穿着、动作和灯光，就够跑一次文生视频。

```text
Two anthropomorphic cats in comfy boxing gear and bright gloves fight intensely on a spotlighted stage.
```

<details><summary>中文译文</summary>

```text
两只拟人化的猫穿着舒适的拳击装备、戴着亮色拳套，在打着聚光灯的舞台上激烈对打。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L147) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。 · [▶ 官方样片](https://github.com/user-attachments/assets/3fe3b273-2702-4297-855d-c040aebbc385)</sub>

### 冲浪板上戴墨镜的猫

图生视频写法：开头先定风格，再依次写主体、背景、姿态和景别。

```text
Summer beach vacation style, a white cat wearing sunglasses sits on a surfboard. The fluffy-furred feline gazes directly at the camera with a relaxed expression. Blurred beach scenery forms the background featuring crystal-clear waters, distant green hills, and a blue sky dotted with white clouds. The cat assumes a naturally relaxed posture, as if savoring the sea breeze and warm sunlight. A close-up shot highlights the feline's intricate details and the refreshing atmosphere of the seaside.
```

<details><summary>中文译文</summary>

```text
夏日海滩度假风格，一只戴墨镜的白猫坐在冲浪板上。毛茸茸的猫咪直视镜头，神情放松。模糊的海滩景色构成背景：清澈见底的海水、远处的青山，以及点缀着白云的蓝天。猫咪姿态自然放松，仿佛在享受海风和暖阳。近景特写突出猫咪的细节和海边清爽的氛围。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L198) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。 · [▶ 官方样片](https://github.com/user-attachments/assets/0c9b1e36-6f3a-440b-8cb6-092a810c3136)</sub>

### 姿态视频和音频驱动的唱歌

有参考图、姿态视频和音频一起驱动时，提示词只需点出动作。

```text
a person is singing
```

<details><summary>中文译文</summary>

```text
一个人在唱歌
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L282) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 高草地里的小女孩和两头小毛驴

Wan 的电影感写法：先排光线、景别、构图标签，再写具体画面。

```text
Edge lighting, medium close-up shot, daylight, left-heavy composition. A young girl around 11-12 years old sits in a field of tall grass, with two fluffy small donkeys standing behind her. She wears a simple floral dress with hair in twin braids, smiling innocently while cross-legged and gently touching wild flowers beside her. The sturdy donkeys have perked ears, curiously gazing toward the camera. Sunlight bathes the field, creating a warm natural atmosphere.
```

<details><summary>中文译文</summary>

```text
边缘光，中近景，日光，左侧重构图。一个约 11、12 岁的小女孩坐在高草丛生的田野里，身后站着两头毛茸茸的小毛驴。她穿着简单的碎花裙子，头发扎成两条麻花辫，盘腿坐着，天真地笑着，轻轻抚摸身边的野花。健壮的小毛驴竖着耳朵，好奇地望向镜头。阳光洒满田野，营造出温暖自然的氛围。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L54) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 俯拍暗水中仰面漂浮的女子

中文标签开头（时间、光源、角度、镜头、色调），再用下摇镜头带出转头动作。

```text
黎明，顶光，俯视角度拍摄，日光，长焦，中心构图，近景，高角度拍摄，荧光，柔光，冷色调，在昏暗的环境中，一个外国白人女子在水中仰面漂浮。俯拍近景镜头中，她有着棕色的短发，脸上有几颗雀斑。随着镜头下摇，她转过头来，面向右侧，水面上泛起一圈涟漪。虚化的背景一片漆黑，只有微弱的光线照亮了女子的脸庞和水面的一部分区域，水面呈现蓝色。女子穿着一件蓝色的吊带，肩膀裸露在外。
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L26) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 烛光桌前说话的女子

过肩火光人像：把手、嘴和道具逐一写出来，动作才有落点。

```text
Right-heavy composition, warm colors, night time, firelight, over-the-shoulder angle. An eye-level close-up of a foreign woman indoors wearing brown clothes with colorful necklace and pink hat. She sits on a charcoal-gray chair, hands on black table, eyes looking left of camera while mouth moves and left hand gestures up/down. White candles with yellow flames sit on the table. Background shows black walls, with blurred black mesh shelf nearby and black crate containing dark items in front.
```

<details><summary>中文译文</summary>

```text
右侧重构图，暖色调，夜晚，火光，过肩角度。室内一位外国女子的平视特写，她穿棕色衣服，戴彩色项链和粉色帽子。她坐在深灰色椅子上，双手放在黑色桌子上，眼睛看向镜头左侧，嘴巴在动，左手上下比划。桌上放着几支燃着黄色火焰的白蜡烛。背景是黑色墙壁，附近是虚化的黑色网状架子，前面是装着深色物品的黑色箱子。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L56) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 两个男人争抢蓝色物件

图生视频的调度写法：每一次运镜都对应人物的一个动作变化。

```text
The camera captures two men fighting. They start lying on the ground, then the camera moves upward as they stand up. The camera shifts left, showing the man on the left holding a blue object while the man on the right tries to grab it, resulting in a fierce back-and-forth struggle.
```

<details><summary>中文译文</summary>

```text
镜头拍摄两个男人打斗。他们一开始躺在地上，随后镜头向上移动，拍他们站起来。镜头向左移，左边的男人拿着一个蓝色的东西，右边的男人试图去抢，两人激烈地来回争夺。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L90) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 后拉露出楼梯上的两个男人

图生视频短句套路：一个运镜、一个动作，再点明谁在左谁在右。

```text
The camera pulls back to show two foreign men walking up the stairs. The man on the left supports the man on the right with his right hand.
```

<details><summary>中文译文</summary>

```text
镜头后拉，露出两个正在上楼梯的外国男人。左边的男人用右手搀扶着右边的男人。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L95) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 说话男子的表情变化

让人像开口说话时，按顺序写表情变化，不用描述长相。

```text
A man talks, his expression shifting from smiling to closing his eyes, reopening them, and finally smiling with closed eyes. His gestures are lively, making various hand motions while speaking.
```

<details><summary>中文译文</summary>

```text
一个男人在说话，表情从微笑变成闭眼，又睁开眼睛，最后闭着眼微笑。他手势活跃，说话时做出各种手部动作。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L97) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 用尺子在纸上画线的手

教学类特写：点名工具、用哪只手、画什么线，动作才不会飘。

```text
A close-up of someone measuring with a ruler and pen, drawing a straight line on paper with a black marker in their right hand.
```

<details><summary>中文译文</summary>

```text
特写：有人用尺子和笔测量，右手用黑色记号笔在纸上画出一条直线。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L98) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 驶过木板的模型车

只交代移动方向和经过的地面即可，画面质感由首帧图提供。

```text
A model car moves on a wooden board, traveling from right to left across grass and wooden structures.
```

<details><summary>中文译文</summary>

```text
一辆模型车在木板上移动，从右向左驶过草地和木制结构。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L99) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 左移后推近防波堤上的人

一句话串起两个运镜，完全不写静态场景。

```text
The camera moves left, then pushes forward to capture a person sitting on a breakwater.
```

<details><summary>中文译文</summary>

```text
镜头左移，然后向前推进，拍到一个坐在防波堤上的人。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L100) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 拿文件夹的不高兴猫耳娘

先定二次元画风、不套电影打光词，再写服装、名牌上的确切字样、背景和景别。

```text
二次元厚涂动漫插画，一个猫耳兽耳白人少女手持文件夹摇晃，神情略带不满。她深紫色长发，红色眼睛，身穿深灰色短裙和浅灰色上衣，腰间系着白色系带，胸前佩戴名牌，上面写着黑体中文"紫阳"。淡黄色调室内背景，隐约可见一些家具轮廓。少女头顶有一个粉色光圈。线条流畅的日系赛璐璐风格。近景半身略俯视视角。
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L28) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 木桌上的笔记本和移动硬盘

轨迹控制视频：什么怎么动由画的轨迹决定，文字只写物体、连接关系和镜头。

```text
A laptop is placed on a wooden table. The silver laptop is connected to a small grey external hard drive and transfers data through a white USB-C cable. The video is shot with a downward close-up lens.
```

<details><summary>中文译文</summary>

```text
一台笔记本电脑放在木桌上。银色笔记本连着一个灰色小移动硬盘，通过一根白色 USB-C 线传输数据。视频用俯拍特写镜头拍摄。
```

</details>

<sub>[Wan-Move repository](https://github.com/ali-vilab/Wan-Move/blob/80c58a7d2ad175fa82a4d57f79f2a1415317dcfa/README.md?plain=1#L173) · [Apache-2.0](https://github.com/ali-vilab/Wan-Move/blob/80c58a7d2ad175fa82a4d57f79f2a1415317dcfa/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（72）

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ozansihay/status/2131705089270100352"><img src="https://pbs.twimg.com/amplify_video_thumb/2131704849204985857/img/dJajNILsbSv2nu-o?format=webp&amp;name=small" alt="八十年代土耳其情景剧：外星室友" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ozansihay-100352&amp;lang=zh">八十年代土耳其情景剧：外星室友</a></b><br><sub>Wan HappyWan · @ozansihay · 🔖 1.8k</sub><br>八十年代的学生出租屋里，小胡子男生和绿皮肤外星室友就着红茶斗嘴，片头、配乐、观众笑声一样不缺。作者只给了设定，让 Astra 6.3 自己写剧本，用 GPT Image 做角色和场景，再经 fal 用 HappyWan 生成视频。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tanluai-258070&amp;lang=zh">白模预演驱动的 75 秒古风一镜到底</a></b><br><sub>Wan HappyWan · @TanLuAI · 🔖 1.3k</sub><br>先让 GPT-6.3 Astra 在 Blender 里用方块小人做预演，再把预演和 8 张角色图交给 HappyWan，从雪中庭院一镜走进山洞。分 45 秒和 30 秒两段生成，调速后约 81 秒。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/TanLuAI/status/2133475248846884999"><img src="https://pbs.twimg.com/amplify_video_thumb/2133473853666103296/img/BHyD4Z2dyMxbDYFk?format=webp&amp;name=small" alt="韩屋晚宴长镜头，穿过满堂宾客" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tanluai-884999&amp;lang=zh">韩屋晚宴长镜头，穿过满堂宾客</a></b><br><sub>Wan HappyWan · @TanLuAI · 🔖 661 · <a href="https://x.com/TanLuAI/status/2133475248846884999">提示词 ↗</a></sub><br>45 秒和 37 秒两段拼成的 82 秒长镜头：白衣女子下楼穿过传统韩屋里的古装晚宴，一路走进洗手间。GPT-6.3 Astra 做白模预演，连同 17 份参考素材交给 HappyWan 生成。</td><td width="50%" valign="top"><a href="https://x.com/VictorInFocus/status/2088029679341261198"><img src="https://pbs.twimg.com/amplify_video_thumb/2088023528402526208/img/ttNfGUjGbw9aVzSG?format=webp&amp;name=small" alt="四个彩色西装男的沙漠对峙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=victorinfocus-261198&amp;lang=zh">四个彩色西装男的沙漠对峙</a></b><br><sub>Wan 3.0 · @VictorInFocus · 🔖 163 · <a href="https://x.com/VictorInFocus/status/2088029683778486638">提示词 ↗</a></sub><br>开阔蓝天下，四个穿粉色、米白、铁锈色衣服的中老年男人举枪互指，像晒褪了色的七十年代电影。用 Wan 3.0 生成，人物来自作者此前用 Midjourney V8.2 出的图，提示词在下一条帖子里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/leaf_sanren/status/2130234591671910774"><img src="https://pbs.twimg.com/amplify_video_thumb/2130234475292565504/img/HOX-dw0EIRoK1WEC?format=webp&amp;name=small" alt="稻田变成水下世界，男孩潜入" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leaf_sanren-910774&amp;lang=zh">稻田变成水下世界，男孩潜入</a></b><br><sub>Wan HappyWan · @leaf_sanren · 🔖 130</sub><br>稻田变成满是金鱼的清水世界，男孩潜入水中，老农把一条金鱼装进鱼篓；创意改编自另一位作者分享的提示词。36 秒画面由 HappyWan 按 480p 生成，再用 Google Colab 超分到 1080p，只花 0.32 个算力单元。</td><td width="50%" valign="top"><a href="https://x.com/wtry1102/status/2130866509480395151"><img src="https://pbs.twimg.com/amplify_video_thumb/2130864743212879873/img/hYwTd-3nUrvE_YGk?format=webp&amp;name=small" alt="雪天街头两个女孩的动画对话" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=wtry1102-395151&amp;lang=zh">雪天街头两个女孩的动画对话</a></b><br><sub>Wan HappyWan · @wtry1102 · 🔖 114</sub><br>两个裹着冬装的女孩在 45 秒动画里聊天，有表情特写，也有贴地拍脚步的镜头。剧本、分镜和声音用 Claude Code 里的 Opus 5.5 设计，画面由 CapCut 里的 HappyWan 生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=henrydaubrez-892597&amp;lang=zh">红发女孩遇上背着发光瓶子的鸟面人</a></b><br><sub>Wan HappyWan · @henrydaubrez · 🔖 85</sub><br>红卷发女孩遇上背着一笼发光瓶子的鸟面怪人，这段 45 秒动画是作者拿自己的素材让 HappyWan 生成的。原帖夸它动作和表演很有生气，但角色设定比 Seedance 2.5 容易走样。</td><td width="50%" valign="top"><a href="https://x.com/LudovicCreator/status/2004484855925481899"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2004484833477525504/pu/img/25tAl81Yocfd78Ck?format=webp&amp;name=small" alt="带疤朝圣者走向废墟大教堂" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ludoviccreator-481899&amp;lang=zh">带疤朝圣者走向废墟大教堂</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 50 · <a href="https://x.com/LudovicCreator/status/2004484855925481899">提示词 ↗</a></sub><br>在 Krea 上用 WAN 2.6 生成的 15 秒哥特短片：斗篷朝圣者穿过大雾里的枯树林，兜帽下露出一张带伤疤的脸，最后镜头升高俯瞰残破的大教堂。分镜提示词在原帖。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=budget_stop9989-1qi6mzz&amp;lang=zh">机器人、月球路牌与火星极光</a></b><br><sub>Wan 2.2 · u/Budget_Stop9989 · ♥ 1.4k</sub><br>98 秒科幻短片，从家用机器人到月球上的路牌，再到火星上空的极光。在一张 5070 Ti 上完成：Z-Image 和 Qwen Image Edit 出图改图，Wan 2.2 做动画，MMAudio 配音效，SeedVR2 超分。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/double_burger_2/status/2132734877330296964"><img src="https://pbs.twimg.com/amplify_video_thumb/2132727858015481856/img/bgX7TmevY8PViQqa?format=webp&amp;name=small" alt="挥舞彩色颜料的孩子与白色巨狮" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=double_burger_2-296964&amp;lang=zh">挥舞彩色颜料的孩子与白色巨狮</a></b><br><sub>Wan HappyWan · @double_burger_2 · 🔖 204</sub><br>45 秒上下对比，Kling 4.5 和 HappyWan 演同一个场面：手持长杆的孩子面对巨大的白狮，彩色颜料像绸带和海浪一样扫过沙漠。作者认为两者差距很大，但没公开提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/socialwithaayan/status/2092581849650593830"><img src="https://pbs.twimg.com/amplify_video_thumb/2092581821540380672/img/6pRIYTz9ReW5dzse?format=webp&amp;name=small" alt="雾气与黄铜里的蒸汽朋克侦探" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=socialwithaayan-593830&amp;lang=zh">雾气与黄铜里的蒸汽朋克侦探</a></b><br><sub>Wan 3.0 · @socialwithaayan · 🔖 187 · <a href="https://x.com/socialwithaayan/status/2092581862179017214">提示词 ↗</a></sub><br>蒸汽朋克悬疑短片：从雾气弥漫的煤气灯街道出发，经过大钟表盘、锅炉房、蒸汽机车和一块怀表，最后走进秘密实验室，一个小胡子男人直盯镜头。作者在 Qwen Create 上用 wan3.0 生成，提示词在回复里。</td><td width="50%" valign="top"><a href="https://x.com/LudovicCreator/status/2001948141038293226"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2001948118305136640/pu/img/HboqV-SoC7ndOPXp?format=webp&amp;name=small" alt="荒漠独行者走向远处的古城废墟" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ludoviccreator-293226&amp;lang=zh">荒漠独行者走向远处的古城废墟</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 143 · <a href="https://x.com/LudovicCreator/status/2001948141038293226">提示词 ↗</a></sub><br>一条提示词让 Wan 2.6 拍出 15 秒多镜头：披斗篷的旅人踩着沙丘前行，仰拍兜帽下带泪的脸，最后镜头升起，黄昏里露出废墟。完整提示词就在原帖。</td>
</tr>
</table>

[故事与短片全部：22 个案例 + 15 条官方示例 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=wan&c=story&lang=zh)

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/mattshumer_/status/2130384945474335173"><img src="https://pbs.twimg.com/amplify_video_thumb/2130384718663237632/img/FCeTNllbs5PdUPoS?format=webp&amp;name=small" alt="Blender 白模生成怪兽大战特效" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mattshumer_-335173&amp;lang=zh">Blender 白模生成怪兽大战特效</a></b><br><sub>Wan HappyWan · @mattshumer_ · 🔖 1.4k</sub><br>成片里有带翼巨眼怪、持剑骷髅和城市上空的触手巨兽，下方对照各自的 Blender 白模。作者让 Fable 5.2 通过 Higgsfield MCP 在 Blender 里排镜头、用 HappyWan 生成，跑几个小时攒够十条满意的版本，再亲自挑一条。</td><td width="50%" valign="top"><a href="https://x.com/caravfxaigc/status/2129198755140468867"><img src="https://pbs.twimg.com/amplify_video_thumb/2129197614478577665/img/Ew2d2bxjEDCZXDPO?format=webp&amp;name=small" alt="火海中的尖刺巨兽与闪电巨人" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=caravfxaigc-468867&amp;lang=zh">火海中的尖刺巨兽与闪电巨人</a></b><br><sub>Wan HappyWan · @caravfxaigc · 🔖 200 · <a href="https://x.com/caravfxaigc/status/2129200243413745795">提示词 ↗</a></sub><br>宽银幕画面里，火海中的带刺巨兽、飞石四溅的爆炸和缠着闪电的巨人轮番出场。作者在 Renoise 上试用当时代号 Black Falcon 的 HappyWan，称第一次生成就很惊艳，提示词放在评论区。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Dani__oros/status/2084474998459396477"><img src="https://pbs.twimg.com/amplify_video_thumb/2084474303987474432/img/2GZ8LBxzIzHzoroJ?format=webp&amp;name=small" alt="长枪少女战巨汉的三模型对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dani__oros-396477&amp;lang=zh">长枪少女战巨汉的三模型对比</a></b><br><sub>Wan 3.0 · @Dani__oros · 🔖 151 · <a href="https://x.com/Dani__oros/status/2084475003223896189">提示词 ↗</a></sub><br>手绘动画风的竞技场打斗：持长枪的少女迎战能掀起地砖石板的巨汉。作者把同一份七镜头提示词分别交给抢先体验的 Wan 3.0、Seedance 2.0 和 2.5，提示词在评论里。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fellmentke-504970&amp;lang=zh">小剪刀化作巨剪横扫木偶刺客</a></b><br><sub>Wan 3.0 · @FellMentKE · 🔖 48 · <a href="https://x.com/FellMentKE/status/2092617578338504970">提示词 ↗</a></sub><br>烛光戏台四周挂着皮影幕布，女主角对着黑铁小剪刀吹一口气，剪刀变成巨剪，随即斩向成群的木偶刺客。用 Qwen Create 上的 Wan 3.0 生成，提示词按时间写了五个镜头，还配了角色参考图。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=finiyang-424853&amp;lang=zh">雨夜竹林白衣枪客独战刺客</a></b><br><sub>Wan HappyWan · @FiniYang · 🔖 30</sub><br>暴雨竹林中，白衣枪客独自迎战一群戴斗笠的刺客，25 秒 21:9 武侠打戏。用当时代号 Black Falcon 的 HappyWan 纯文字生成，提示词按秒写了 10 个机位。</td><td width="50%" valign="top"><a href="https://x.com/ZaraIrahh/status/2112051914213032430"><img src="https://pbs.twimg.com/amplify_video_thumb/2112051012680683521/img/eAplsmHk5emOwDEk?format=webp&amp;name=small" alt="午夜雨竹林里的火雷决斗" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=zarairahh-032430&amp;lang=zh">午夜雨竹林里的火雷决斗</a></b><br><sub>Wan 3.0 · @ZaraIrahh · 🔖 22 · <a href="https://x.com/ZaraIrahh/status/2112051914213032430">提示词 ↗</a></sub><br>暴雨中的竹林里，周身烈焰的剑客对上满身紫电的带角对手。提示词按时间段逐段写分镜，并要求不出现角色名和台词。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/1971230761173828065"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1971230737773805568/pu/img/olicNY9HCjE-UHiJ?format=webp&amp;name=small" alt="八个视频模型比拼山路飙车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-828065&amp;lang=zh">八个视频模型比拼山路飙车</a></b><br><sub>Wan 2.5 · @HBCoop_ · 🔖 466 · <a href="https://x.com/HBCoop_/status/1971230761173828065">提示词 ↗</a></sub><br>九宫格里是同一句第一视角飙车提示词跑出的摩托画面（Seedance 那格变成了跟拍视角），分别来自 Wan 2.5、可灵 2.5、Luma Ray3、Veo 3、Seedance Pro、Hailuo 02、Runway Gen-4 和 PixVerse 5，每个最多跑 4 次。提示词就印在画面正中。</td><td width="50%" valign="top"><a href="https://x.com/ZaraIrahh/status/2096103896553001298"><img src="https://pbs.twimg.com/amplify_video_thumb/2096102696063549440/img/IIyrHveAnyQzBOJ1?format=webp&amp;name=small" alt="水晶吊灯下的宴会厅长镜头打斗" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=zarairahh-001298&amp;lang=zh">水晶吊灯下的宴会厅长镜头打斗</a></b><br><sub>Wan 3.0 · @ZaraIrahh · 🔖 31 · <a href="https://x.com/ZaraIrahh/status/2096103896553001298">提示词 ↗</a></sub><br>粉色开衫女子在能望见霓虹夜景的酒店宴会厅里，和穿战术背心的壮汉贴身缠斗，桌翻杯碎。用 OpenArt 上的 Wan 3.0 按分段时间轴生成，20 秒一镜到底。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/LudovicCreator/status/2016083608503525801"><img src="https://pbs.twimg.com/amplify_video_thumb/2016083529617088513/img/_-vY30DOul7jtYEJ?format=webp&amp;name=small" alt="单板滑手冲下雪脊跃向金色云海" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ludoviccreator-525801&amp;lang=zh">单板滑手冲下雪脊跃向金色云海</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 24 · <a href="https://x.com/LudovicCreator/status/2016083608503525801">提示词 ↗</a></sub><br>Wan 2.6 的五镜头滑雪短片：雪脊上立着的滑板、冲开粉雪、板刃切过冰面的特写、跳崖空中转体，最后在暮色林间停下喘气。分镜提示词在原帖。</td><td width="50%" valign="top"><a href="https://x.com/LudovicCreator/status/2046684194504351864"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2046684145896583168/pu/img/pbYuGpEOQbACdYNN?format=webp&amp;name=small" alt="巨型机器人在废墟城市对轰坦克群" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ludoviccreator-351864&amp;lang=zh">巨型机器人在废墟城市对轰坦克群</a></b><br><sub>Wan 2.7 · @LudovicCreator · 🔖 21 · <a href="https://x.com/LudovicCreator/status/2046684194504351864">提示词 ↗</a></sub><br>15 秒的 Wan 2.7 大场面：巨大机器人顶着坦克炮火走过残破城区，发射导弹还击，最后镜头升空拉远，俯瞰燃烧的街道。分项提示词在原帖。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/laviniavelle/status/2121118690137743382"><img src="https://pbs.twimg.com/amplify_video_thumb/2121118522470461441/img/CmK3XQZ0JXz7-PxG?format=webp&amp;name=small" alt="雪松林里机甲开启蓝色传送门" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=laviniavelle-743382&amp;lang=zh">雪松林里机甲开启蓝色传送门</a></b><br><sub>Wan 3.0 · @laviniavelle · 🔖 13 · <a href="https://x.com/laviniavelle/status/2121118690137743382">提示词 ↗</a></sub><br>男孩和金毛躲在石头后面，看银色机甲走过、拾起发红光的物件，开出一道旋转的蓝色传送门。作者在 Flova 上用 Wan 3.0 生成，提示词在帖子里。</td><td width="50%" valign="top"><a href="https://x.com/Goodmanprotocol/status/2134716332751135159"><img src="https://pbs.twimg.com/amplify_video_thumb/2134715996439244800/img/RvkLU7kxEIJYcMcd?format=webp&amp;name=small" alt="90 年代动画风红蓝机甲雨夜对决" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=goodmanprotocol-135159&amp;lang=zh">90 年代动画风红蓝机甲雨夜对决</a></b><br><sub>Wan HappyWan · @Goodmanprotocol · 🔖 12 · <a href="https://x.com/Goodmanprotocol/status/2134716332751135159">提示词 ↗</a></sub><br>带角的暗红机甲和披着披风的蓝白机甲在满月下的雨城里对砍，交锋之间切到驾驶员特写。作者在 Runway 里用 HappyWan 跑一份分场写好的 45 秒提示词。</td>
</tr>
</table>

[动作与特效全部：19 个案例 + 2 条官方示例 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=wan&c=action&lang=zh)

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/AITalesNBH/status/2092352446676845016"><img src="https://pbs.twimg.com/amplify_video_thumb/2092352395539853312/img/iHj-5_6fcO_CjyWG?format=webp&amp;name=small" alt="英国游客在孟买吃街头小吃" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aitalesnbh-845016&amp;lang=zh">英国游客在孟买吃街头小吃</a></b><br><sub>Wan 3.0 · @AITalesNBH · 🔖 140 · <a href="https://x.com/AITalesNBH/status/2092352451558924375">提示词 ↗</a></sub><br>手持拍摄的美食 Vlog：一个英国游客在孟买街头看摊主现做 pav bhaji（蔬菜咖喱配黄油面包），边吃边聊。用 Wan 3.0 生成，提示词分两条发在回复里，游客、城市和菜品都能换。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/simonecanciello/status/2127898999416045731"><img src="https://pbs.twimg.com/amplify_video_thumb/2127898973893533696/img/baUFDpr71bLKJRc9?format=webp&amp;name=small" alt="捏着耳机麦闲聊的竖屏口播" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=simonecanciello-045731&amp;lang=zh">捏着耳机麦闲聊的竖屏口播</a></b><br><sub>Wan 3.0 · @simonecanciello · 🔖 4.6k · <a href="https://x.com/simonecanciello/status/2127898999416045731">提示词 ↗</a></sub><br>穿针织衫的女生窝在扶手椅里，捏着耳机麦对镜头聊天，是一条 15 秒的自拍口播。用一张参考图加 Wan 3.0 Prime 生成，花费约 1 美元，完整提示词就在帖子里。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/twoclipping/status/2124837689786552462"><img src="https://pbs.twimg.com/amplify_video_thumb/2124837586149560320/img/5LFfvXb5a_DoHNqY?format=webp&amp;name=small" alt="一张设定图做出厨房自拍口播" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=twoclipping-552462&amp;lang=zh">一张设定图做出厨房自拍口播</a></b><br><sub>Wan 3.0 · @twoclipping · 🔖 540</sub><br>11 秒视频通话风口播：女子在厨房对着镜头聊天。先用 GPT Image 2 做角色设定图，再连脚本交给 Wan 3.0 Prime，总价不到 2 美元。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/brestho/status/2130967099887796440"><img src="https://pbs.twimg.com/amplify_video_thumb/2130946638466441216/img/KdfAo-F_3z24yAzc?format=webp&amp;name=small" alt="换入 AI 角色的原生感手机自拍" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=brestho-796440&amp;lang=zh">换入 AI 角色的原生感手机自拍</a></b><br><sub>Wan 4 · @brestho · 🔖 300 · <a href="https://x.com/brestho/status/2130967099887796440">提示词 ↗</a></sub><br>长雀斑的女生低头看着从下往上拍的前置镜头，背后是天花板灯，像一段没修过的手机自拍。先用 Nano Banana 3 按角色参考图做首帧，再用 Wan 4（HappyWan）把这个角色换进一段源视频的表演里。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/seiiiiiiiiiiru/status/2130090319459016714"><img src="https://pbs.twimg.com/amplify_video_thumb/2130089295411281921/img/2gISwmGKjHh5f1PX?format=webp&amp;name=small" alt="先生成语音再驱动的自拍视频" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=seiiiiiiiiiiru-016714&amp;lang=zh">先生成语音再驱动的自拍视频</a></b><br><sub>Wan · @seiiiiiiiiiiru · 🔖 75</sub><br>竖屏自拍里，年轻女子在洒满阳光的房间出镜，屋里插着一枝黄色郁金香。作者先用 SeedAudio 1.5 生成语音，再让 HappyWan 照着音频出视频，脚本到成片的流程交给 Claude Opus 5.5 和 Pika。</td><td width="50%" valign="top"><a href="https://www.reddit.com/r/Seedance_AI/comments/1vwymax/wan_30_head_to_head_comparison_on_prompt_with/"><img src="https://external-preview.redd.it/N2tma2hjZnZyYWxoMct-5mI15moaGJLoCrzFCsvH9SupiFhRRIJ9UmWZGuJU.png?format=pjpg&amp;auto=webp&amp;s=243274bd02da0be4aee089b33b3f03ec8fb19969" alt="首尔夏日随手拍，两个模型同题对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mementomori2344323-1vwymax&amp;lang=zh">首尔夏日随手拍，两个模型同题对比</a></b><br><sub>Wan 3.0 · u/mementomori2344323 · ♥ 81 · <a href="https://www.reddit.com/r/Seedance_AI/comments/1vwymax/wan_30_head_to_head_comparison_on_prompt_with/">提示词 ↗</a></sub><br>左右对照：首尔老街区里一个年轻人平常的夏日，有窄巷、小卖部和一个篮球。Wan 3.0 和 Seedance 2.5 用同一段长提示词生成，提示词就在原帖里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Diplomeme/status/2092662950633123914"><img src="https://pbs.twimg.com/amplify_video_thumb/2092661168750133248/img/weBM5s0lpXS-gNA3?format=webp&amp;name=small" alt="爆火餐厅里的自拍探店全程" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=diplomeme-123914&amp;lang=zh">爆火餐厅里的自拍探店全程</a></b><br><sub>Wan 3.0 · @Diplomeme · 🔖 21 · <a href="https://x.com/Diplomeme/status/2092662950633123914">提示词 ↗</a></sub><br>半分钟手机自拍风探店：年轻博主从门口人群拍到落座，把端上来的菜推到镜头前点评。用 Wan 3.0（1080P）生成。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/PrometheanAIX/status/2114378955180458476"><img src="https://pbs.twimg.com/amplify_video_thumb/2114372891852537856/img/JEUyIhj0vtdNrers?format=webp&amp;name=small" alt="手持跟拍曼哈顿夜游，终点是天台" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=prometheanaix-458476&amp;lang=zh">手持跟拍曼哈顿夜游，终点是天台</a></b><br><sub>Wan 3.0 · @PrometheanAIX · 🔖 1 · <a href="https://x.com/PrometheanAIX/status/2114378955180458476">提示词 ↗</a></sub><br>15 秒五场景的 Wan 3 夜游短片：一对男女穿过曼哈顿热闹的街头，上天台和朋友碰杯，以指定图片做首帧。原帖长提示词锁定了长相和穿搭，还要求不配乐。</td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1mYd8BqELa/"><img src="https://i2.hdslb.com/bfs/archive/79d6c00ab5eb27bdb837c42b703f725476d37810.jpg@640w.webp" alt="用手边小物讲人类飞天梦" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1myd8bqela&amp;lang=zh">用手边小物讲人类飞天梦</a></b><br><sub>Wan 2.7 · @冒牌行星 · 🔖 712</sub><br>三分多钟的历史短片，用墨盘里的羽毛、指间的小火箭、笔记本旁的相机这些特写，讲人类上天的千年执念；与通义万相合作，用 Wan 2.7 制作。</td><td width="50%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ai_lifehack55/status/2117450061915578482"><img src="https://pbs.twimg.com/amplify_video_thumb/2117449754674417664/img/ego2_NDdp_fx5cE3?format=webp&amp;name=small" alt="脚步唤醒黑白古城里的色彩" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ai_lifehack55-578482&amp;lang=zh">脚步唤醒黑白古城里的色彩</a></b><br><sub>Wan 3.0 · @ai_lifehack55 · 🔖 34 · <a href="https://x.com/ai_lifehack55/status/2117450061915578482">提示词 ↗</a></sub><br>女人每走一步，和裙子同色的三道色带就从脚下铺开，给黑白古城上色。同一套提示词放了两遍，前半段是调过的 Wan 3.0，后半段是没调过的 Seedance。</td><td width="50%" valign="top"><a href="https://x.com/Rosey_watson/status/2125577915182301537"><img src="https://pbs.twimg.com/amplify_video_thumb/2125577722063720448/img/hnchp699PKFgPJL5?format=webp&amp;name=small" alt="骑扫帚飞越韩国宫殿与山湖" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rosey_watson-301537&amp;lang=zh">骑扫帚飞越韩国宫殿与山湖</a></b><br><sub>Wan 3.0 · @Rosey_watson · 🔖 6 · <a href="https://x.com/Rosey_watson/status/2125577915182301537">提示词 ↗</a></sub><br>粉发黄裙的女子从宫殿庭院起飞，掠过瓦顶、奇峰和清澈山湖。Wan 3.0 生成，提示词按每 5 秒一段安排。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/churvikv/status/2115009555364975049"><img src="https://pbs.twimg.com/amplify_video_thumb/2115009204968620032/img/7l8g1eD4AVBw3o2Q?format=webp&amp;name=small" alt="贴着河面穿越到秋色中的城堡" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=churvikv-975049&amp;lang=zh">贴着河面穿越到秋色中的城堡</a></b><br><sub>Wan 3.0 · @churvikv · 🔖 4 · <a href="https://x.com/churvikv/status/2115009555364975049">提示词 ↗</a></sub><br>10 秒穿越机视角：贴着碧绿河水掠过秋天的树林，再抬升到洒满阳光的童话城堡。用 Wan 3 和 GPT Image 2.5 Flare 在 ImagineArt 上制作，视频提示词在原帖里。</td><td width="50%" valign="top"><a href="https://x.com/MrDasCreates/status/2102339127123550354"><img src="https://pbs.twimg.com/amplify_video_thumb/2102337842068471808/img/J7Gj01VmzUu-WzOu?format=webp&amp;name=small" alt="夕阳海崖上的动画少女" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mrdascreates-550354&amp;lang=zh">夕阳海崖上的动画少女</a></b><br><sub>Wan 3.0 · @MrDasCreates · 🔖 4 · <a href="https://x.com/MrDasCreates/status/2102339329024770341">提示词 ↗</a></sub><br>白裙少女迎风站在俯瞰海边村庄的山崖上，随后沿小路奔跑，镜头环绕跟拍，最后停在夕阳铺满海面的大远景。用 PixVerse 上的 Wan 3.0 生成，提示词在回复里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2061494730417115402"><img src="https://pbs.twimg.com/amplify_video_thumb/2061494075141091328/img/W480mMydQ2Rv1UW5?format=webp&amp;name=small" alt="沸水溢锅：四个图生视频模型同场对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artificialanlys-115402&amp;lang=zh">沸水溢锅：四个图生视频模型同场对比</a></b><br><sub>Cosmos 3 · @ArtificialAnlys · 🔖 1 · <a href="https://x.com/ArtificialAnlys/status/2061494730417115402">提示词 ↗</a></sub><br>四宫格把同一张厨房静图动起来：Cosmos 那格里锅中泡沫漫出、浇到点燃的灶眼上，LTX-2 Pro、Wan 2.2 和 HunyuanVideo-1.5 的处理各不相同。Artificial Analysis 用同一张首帧加一句指令制作，随图生视频榜单结果一起发布。</td><td width="50%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Inshrah_ali_/status/2100809690850664865"><img src="https://pbs.twimg.com/amplify_video_thumb/2100809599503003648/img/TRRCs14lWqMQLiwP?format=webp&amp;name=small" alt="霓虹街头帮派混战，带全套游戏界面" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=inshrah_ali_-664865&amp;lang=zh">霓虹街头帮派混战，带全套游戏界面</a></b><br><sub>Wan 3.0 · @Inshrah_ali_ · 🔖 20 · <a href="https://x.com/Inshrah_ali_/status/2100809690850664865">提示词 ↗</a></sub><br>霓虹街头的第三人称帮派群架，做得像开放世界游戏的实机录屏：血条、体力条、小地图、任务提示一样不少。提示词逐一指定了界面元素的位置，由 Wan 3.0 生成。</td><td width="50%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/1littlecoder/status/2000914574338613316"><img src="https://pbs.twimg.com/amplify_video_thumb/2000914387566215168/img/5zNBJo3Qc8z_r_XC?format=webp&amp;name=small" alt="针织刀切开毛线汉堡" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=1littlecoder-613316&amp;lang=zh">针织刀切开毛线汉堡</a></b><br><sub>Wan 2.6 · @1littlecoder · 🔖 330 · <a href="https://x.com/1littlecoder/status/2000914576700006861">提示词 ↗</a></sub><br>针织刀切开毛线汉堡，肉饼、番茄、生菜一层层露出来。这是 Wan 2.6 纯文字生成的 ASMR 小片，提示词在回复里。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/TaliaAariz/status/2093213718540636649"><img src="https://pbs.twimg.com/amplify_video_thumb/2093213500445265920/img/-1mTooxT_lWPlWnR?format=webp&amp;name=small" alt="珠宝小动物一踩就变高跟鞋" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=taliaaariz-636649&amp;lang=zh">珠宝小动物一踩就变高跟鞋</a></b><br><sub>Wan 3.0 · @TaliaAariz · 🔖 39 · <a href="https://x.com/TaliaAariz/status/2093213718540636649">提示词 ↗</a></sub><br>大理石宫殿里，红宝石蜗牛、蓝宝石蜻蜓和祖母绿甲虫被脚一踩，依次变成同色系的珠宝高跟鞋。用 Wan 3.0 生成的时装 CG 短片。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/iam_mian7/status/2111024524313706753"><img src="https://pbs.twimg.com/amplify_video_thumb/2111023309156716544/img/0y3UarWUoRpcBSVK?format=webp&amp;name=small" alt="念力女生把踢椅背男扔进丧尸片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=iam_mian7-706753&amp;lang=zh">念力女生把踢椅背男扔进丧尸片</a></b><br><sub>Wan 3.0 · @iam_mian7 · 🔖 32 · <a href="https://x.com/iam_mian7/status/2111024524313706753">提示词 ↗</a></sub><br>电影院里男人把鞋搭在前排椅背上，提醒了也不收，被前排女生用念力甩进银幕上的丧尸片。用 Wan 3.0 从一张首帧图往下生成，分镜按秒写。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/johnAGI168/status/2092858002193707473"><img src="https://pbs.twimg.com/amplify_video_thumb/2092857812128825344/img/5CD0vIkytHOA8rIp?format=webp&amp;name=small" alt="工位卡点变装，脸始终是同一张" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=johnagi168-707473&amp;lang=zh">工位卡点变装，脸始终是同一张</a></b><br><sub>Wan 3.0 · @johnAGI168 · 🔖 155 · <a href="https://x.com/johnAGI168/status/2092858002193707473">提示词 ↗</a></sub><br>女生一直在工位上敲键盘，发型、眼镜、上衣和配饰跟着节拍不断切换，机位纹丝不动。Wan 3.0 只用一张参考图，靠长提示词把剪辑点藏进手部动作。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/TanLuAI/status/2096214239815823822"><img src="https://pbs.twimg.com/amplify_video_thumb/2096209593684938752/img/zMn3it9cI-tYG8ko?format=webp&amp;name=small" alt="25 张静图剪出的定格换装" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tanluai-823822&amp;lang=zh">25 张静图剪出的定格换装</a></b><br><sub>Wan 3.0 · @TanLuAI · 🔖 39</sub><br>女生踩着节拍不断换装，每套单品排在画面上方。只有开头 4 秒用 Wan 3.0 首尾帧生成视频，后面是 Codex 生成的静图按节奏剪成的定格效果。</td><td width="50%" valign="top"><a href="https://x.com/Rosey_watson/status/2122208493793153103"><img src="https://pbs.twimg.com/amplify_video_thumb/2122208408929529856/img/2L-VT1kwUhpueCgb?format=webp&amp;name=small" alt="电视里爬出个鬼，只为抢口冰淇淋" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rosey_watson-153103&amp;lang=zh">电视里爬出个鬼，只为抢口冰淇淋</a></b><br><sub>Wan 3.0 · @Rosey_watson · 🔖 36 · <a href="https://x.com/Rosey_watson/status/2122208493793153103">提示词 ↗</a></sub><br>女孩和白色波斯猫窝在沙发上吃冰淇淋，电视里突然爬出个骷髅鬼，不是来吓人的，而是来抢甜点，最后还钻回剧情里吃得很香。用 BudgetPixel 上的 Wan 3.0 生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/iam_mian7/status/2112484546734346612"><img src="https://pbs.twimg.com/amplify_video_thumb/2112484369197572096/img/YwCwmWOxuOq-sXei?format=webp&amp;name=small" alt="哥特女王在漫天南瓜灯中变身" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=iam_mian7-346612&amp;lang=zh">哥特女王在漫天南瓜灯中变身</a></b><br><sub>Wan 3.0 · @iam_mian7 · 🔖 33 · <a href="https://x.com/iam_mian7/status/2112484546734346612">提示词 ↗</a></sub><br>女巫从紫色烟雾中现身古堡，黑色长裙化作熔岩纹羽衣，漫天南瓜灯和火焰将她环绕。用 BudgetPixel 上的 Wan 3.0 按时间段分场提示词生成。</td><td width="50%" valign="top"><a href="https://x.com/Just_sharon7/status/2049137646191137137"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2049137278908502016/pu/img/kAETTHLS3LcPSxRP?format=webp&amp;name=small" alt="红衣女子施法让虎斑猫飘起来" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=just_sharon7-137137&amp;lang=zh">红衣女子施法让虎斑猫飘起来</a></b><br><sub>Wan 2.7 · @Just_sharon7 · 🔖 8 · <a href="https://x.com/Just_sharon7/status/2049137646191137137">提示词 ↗</a></sub><br>约 40 秒的 Wan 2.7 挑战作品：穿红皮衣的女子掌心凝出光球，把一脸不屑的虎斑猫慢动作托到半空。分镜头提示词写在原帖里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/riotboy2024/status/2092217560788000816"><img src="https://pbs.twimg.com/amplify_video_thumb/2092215626962190336/img/VSOTkTNsv8yUxFfS?format=webp&amp;name=small" alt="四款模型同题做手绘巧克力面包" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=riotboy2024-000816&amp;lang=zh">四款模型同题做手绘巧克力面包</a></b><br><sub>Seedance 2.5 · @riotboy2024 · 🔖 1.7k · <a href="https://x.com/riotboy2024/status/2092217560788000816">提示词 ↗</a></sub><br>同一段只拍双手的六镜头烘焙提示词，分别交给 Grok、MiniMax H3、Seedance 2.5 和 Wan 3.0。作者认为 Seedance 最好，并指出 H3 跑成了实拍、Wan 擅自加了配乐。</td><td width="50%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2108689815399281035"><img src="https://pbs.twimg.com/amplify_video_thumb/2108689245472964608/img/ZWbzEVcPE8c7yNCq?format=webp&amp;name=small" alt="玻璃碗里的草莓冰淇淋融化（四模型对比）" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artificialanlys-281035&amp;lang=zh">玻璃碗里的草莓冰淇淋融化（四模型对比）</a></b><br><sub>HiDream-O1-Video 1.0 · @ArtificialAnlys · ♥ 6 · <a href="https://x.com/ArtificialAnlys/status/2108689815399281035">提示词 ↗</a></sub><br>从一张带薄荷叶的草莓冰淇淋照片开始，冰淇淋球像延时拍摄一样化开，变成一碗发亮的粉色液体，草莓碎块露在里面。先放 HiDream 的结果，后面是 Wan 3.0、MiniMax H3 Max 和 Dreamina Seedance 2.0。由 Artificial Analysis 发布。</td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/Framer_X/status/2101324357108658433"><img src="https://pbs.twimg.com/amplify_video_thumb/2101323459963875328/img/YR5BGhcX9PjuAhLD?format=webp&amp;name=small" alt="同一段动作换机位重拍" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=framer_x-658433&amp;lang=zh">同一段动作换机位重拍</a></b><br><sub>Wan 3.0 · @Framer_X · 🔖 876 · <a href="https://x.com/Framer_X/status/2101324362045411753">提示词 ↗</a></sub><br>用 Wan 3.0 的视频编辑功能，给一段拟人狼的街头动画换上近景、侧面、俯视等新机位，动作保持不变，并和原片上下对照。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/3DVR3/status/2130308922707997087"><img src="https://pbs.twimg.com/amplify_video_thumb/2130307674533449728/img/G-i8aXL7SUfWi8gS?format=webp&amp;name=small" alt="Blender 灰模预演重绘成写实科幻" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=3dvr3-997087&amp;lang=zh">Blender 灰模预演重绘成写实科幻</a></b><br><sub>Wan 4.0 · @3DVR3 · 🔖 255</sub><br>上下分屏对照，上面是 Blender 粗模预演，下面是写实版：巨型机器人冲出机库，飞过空间站和黑洞，最后画面落到小卧室里一个戴 VR 头显的人身上。预演由 Claude Opus 5.5 做，再用 Wan 4.0 视频转视频重绘。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/simonecanciello/status/2125999824369528973"><img src="https://pbs.twimg.com/amplify_video_thumb/2125999509339611137/img/faaVxkQ6lVSdOIB1?format=webp&amp;name=small" alt="惊讶自拍反应片段，主角可替换" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=simonecanciello-528973&amp;lang=zh">惊讶自拍反应片段，主角可替换</a></b><br><sub>Wan 3.0 · @simonecanciello · 🔖 1.1k · <a href="https://x.com/simonecanciello/status/2125999824369528973">提示词 ↗</a></sub><br>戴眼镜的女生对着自拍镜头一脸惊讶。配套做法是先用 GPT Image 2.6 画角色设定图，再让 Wan 3.0 Prime 把视频里的人换成自己的 AI 角色，作者说花费约 0.2 美元。</td><td width="50%" valign="top"><a href="https://x.com/leaf_sanren/status/2132460613477789805"><img src="https://pbs.twimg.com/amplify_video_thumb/2132455861369126912/img/MWPdqE-ZVLX0ns97?format=webp&amp;name=small" alt="爆款猫咪视频原样换成另一只猫" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leaf_sanren-789805&amp;lang=zh">爆款猫咪视频原样换成另一只猫</a></b><br><sub>Wan HappyWan · @leaf_sanren · 🔖 331 · <a href="https://x.com/leaf_sanren/status/2132460613477789805">提示词 ↗</a></sub><br>左边是爆款原片，右边换成一只白猫，动作、运镜和剪辑点照搬。用 Codex 里的 GPT-6.3 拆解原片、按猫照做两张定妆照，再调 HappyWan 编辑模式出片，保留原声。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/hulipanpan1/status/2133088103388631281"><img src="https://pbs.twimg.com/amplify_video_thumb/2133087344467337216/img/MrOrbgmFEGbpBLxR?format=webp&amp;name=small" alt="用自家橘猫翻拍爆款视频" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hulipanpan1-631281&amp;lang=zh">用自家橘猫翻拍爆款视频</a></b><br><sub>Wan HappyWan · @hulipanpan1 · 🔖 188 · <a href="https://x.com/hulipanpan1/status/2133088103388631281">提示词 ↗</a></sub><br>自家橘猫连同分身在白底上翻拍一条抖音爆款，动作、运镜和原声都照搬。用 GPT-6.3 Astra 根据生活照做两张定妆照，再调 HappyWan 编辑模式生成，花了约 2 美元，完整提示词在帖里。</td><td width="50%" valign="top"><a href="https://x.com/op7418/status/1949831628244525088"><img src="https://pbs.twimg.com/amplify_video_thumb/1949830554029080576/img/cFWJC69nl9UMLxgI?format=webp&amp;name=small" alt="图上写指令，牛群边牧照着动" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=op7418-525088&amp;lang=zh">图上写指令，牛群边牧照着动</a></b><br><sub>Wan 2.2 · @op7418 · 🔖 93</sub><br>先是一段粉色背景的卡通示例，接着是写了编号指令和箭头的雾中牧场图，Wan 2.2 照着让牛往前走、边牧跑出来。作者是在试 Veo 3 刚流行起来的图上标注玩法。</td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
