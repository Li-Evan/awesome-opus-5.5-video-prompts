# SANA-Video

[← 全部模型](../../README.zh-CN.md) · [English](../../models/sana-video.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=sana-video&lang=zh)

> 英伟达开源模型，文字直接生成 5 到 15 秒、带对白、音效和配乐的多镜头视频，单张 46 到 80GB 显存的显卡就能跑。

| | |
|---|---|
| **最新版本** | 2.5 |
| **发布时间** | 2026-12-07 |
| **状态** | 可用 |
| **厂商** | 英伟达 |
| **哪里能用** | 开源权重（Hugging Face、GitHub），有在线 Demo；生成 5 秒约需 46GB 显存 |
| **价格** | 免费，但不同组件许可证不同 |
| **单条时长** | 5、10 或 15 秒 |
| **分辨率** | 1344x768，24 帧 |
| **声音** | 对白、音效、音乐（32kHz 立体声） |
| **输入方式** | 纯文字 |

基础版和少步版权重都是 Apache 2.0，但运行时要下载的音频 VAE 来自 MiniMax H3，它的许可证不覆盖美国、欧盟、英国和韩国。

## SANA-Video 提示词怎么写

**公式**

```text
integrated_multimodal_description: [Shot 1] [用英文写风格、景别、人物和地点]. [说话人和声线] (S1) says: <d>[Chinese] [中文台词]</d> [Shot 2] At 00:05.000, the camera cuts to [新画面和动作].

overall_soundscape: [环境声和动作声]

non_diegetic_music: [配乐；没有就写 N/A]
```

**要这样写**

- 按顺序写三段带标签的内容，段与段之间空一行。
- 后面的镜头用时间开头，比如“At 00:05.000, the camera cuts to”。
- 每个说话人写明声线和编号（S1、S2），台词放进 &lt;d>[Chinese] …&lt;/d> 或 &lt;d>[English] …&lt;/d>。
- 台词是中文时，画面描述也用英文写。
- 只有一句想法时，交给自带的大模型改写器扩写。

**别这样写**

- 别不经改写直接丢一句话进去。
- 人多的场面别指望文字和手脚不出错。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**两个 5 秒镜头、两个说话人，最后是环境声和配乐。**

```text
integrated_multimodal_description: [Shot 1] Realistic live action, a medium shot of a small bicycle repair shop in late afternoon light. A woman mechanic in a grease-stained green apron spins the rear wheel of an upside-down red bike and watches the rim wobble; in a calm, low voice (S1) she says: <d>[English] Still wobbling. Hand me the spoke key.</d> [Shot 2] At 00:05.000, the camera cuts to a close-up of a boy's hand holding up a small silver tool, and the boy asks in a high, eager voice (S2): <d>[English] This one?</d> No subtitles or captions appear on screen.

overall_soundscape: A ticking freewheel, tools clinking on the bench, a bus passing outside.

non_diegetic_music: N/A
```

[官方提示指南 ↗](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5#prompt-format) · [SANA-Video ↗](https://nvlabs.github.io/Sana/Video25/)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 关键词开头的逆光森林人像

开头用逗号列出光线和构图关键词，后面再用完整句子写人物。

```text
Evening, backlight, side lighting, soft light, high contrast, mid-shot, centered composition, clean solo shot, warm color. A young Caucasian man stands in a forest, golden light glimmers on his hair as sunlight filters through the leaves. He wears a light shirt, wind gently blowing his hair and collar, light dances across his face with his movements. The background is blurred, with dappled light and soft tree shadows in the distance. The camera focuses on his lifted gaze, clear and emotional.
```

<details><summary>中文译文</summary>

```text
傍晚，逆光，侧光，柔光，高对比，中景，居中构图，干净的单人镜头，暖色调。一名年轻白人男子站在森林里，阳光透过树叶洒下，金色光线在他发间闪烁。他穿着浅色衬衫，风轻轻吹动他的头发和衣领，光影随着他的动作在脸上舞动。背景虚化，远处是斑驳的光和柔和的树影。镜头聚焦在他抬起的目光上，清澈而动情。
```

</details>

<sub>[Hugging Face Diffusers SANA-Video docs](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/docs/source/en/api/pipelines/sana_video.md?plain=1#L156) · [Apache-2.0](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 后厨里主厨和副厨一问一答

两个镜头、切换带时间点；台词放进 &lt;d> 标签，并绑定说话人和嗓音。

```text
integrated_multimodal_description: [Shot 1] Live-action, photorealistic, a medium shot frames a busy restaurant kitchen with steel counters and copper pans, where a head chef in his fifties with a white chef's jacket and a neat grey beard tastes a sauce from a wooden spoon, and the head chef with a deep, gravelly voice (S1) says: <d>[English] Almost there. It needs a pinch more salt.</d> The camera holds a static shot. [Shot 2] At 00:05.000, the camera cuts to a medium close-up of a young sous chef in her twenties with a black bandana, who stirs the pan and nods, and the young woman with a quick, confident voice (S2) says: <d>[English] Got it, chef. Plating it now.</d> Flames flicker on the stove behind her. Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed.

overall_soundscape: Pans sizzling softly on a hot stove, plates and utensils clinking, a gas burner hissing and the low murmur of a busy kitchen.

non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 真人实拍，照片级写实，中景拍摄一间忙碌的餐厅后厨，不锈钢台面和铜锅；一位五十多岁、穿白色厨师服、灰胡子修得整齐的主厨用木勺尝酱汁，主厨用低沉沙哑的嗓音（S1）说：<d>[English] Almost there. It needs a pinch more salt.</d>（快好了，再加一小撮盐。）镜头固定不动。[Shot 2] 在 00:05.000，镜头切到一位二十多岁、系黑色头巾的年轻副厨的中近景，她一边搅锅一边点头，这位年轻女子用利落自信的声音（S2）说：<d>[English] Got it, chef. Plating it now.</d>（明白，主厨，这就装盘。）她身后的炉灶上火苗跳动。视频中任何地方都不要把对白显示成字幕。场景里本来就有的文字可以保留。

overall_soundscape: 锅在热灶上轻轻滋滋作响，盘子和餐具叮当碰撞，燃气灶嘶嘶声，以及忙碌厨房的低声嘈杂。

non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 model card gallery](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md?code=true#L102) · [Apache-2.0](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md) · 提示词原样取自模型卡画廊里的代码块。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T05_g20052.mp4)</sub>

### 雾中水乡乘船过桥

15 秒三镜头的中文对白：先用无人说话的全景交代环境，再让两人各说一句。

```text
integrated_multimodal_description: [Shot 1] Live-action, photorealistic, a wide shot frames a quiet Chinese water town on a misty morning, white walls and black tiled roofs along a narrow canal, a small wooden boat gliding toward an old stone arch bridge. No one speaks, and the camera slowly moves forward along the water. [Shot 2] At 00:05.000, the camera cuts to a medium shot of the boatwoman, a Chinese woman in her forties with a blue printed headscarf and a blue cotton jacket, who pushes a long wooden oar at the back of the boat, and the woman with a clear, friendly voice (S1) says: <d>[Chinese] 坐稳了，要过桥了。</d> [Shot 3] At 00:10.000, the camera cuts to a medium close-up of the passenger, a young Chinese woman in her twenties with long black hair and a beige coat, who looks up at the bridge passing overhead, and the young woman with a soft, amazed voice (S2) says: <d>[Chinese] 这里真美，像画一样。</d> Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed.

overall_soundscape: A wooden oar creaking and dipping into calm water, small ripples lapping against the boat, birds singing in the mist and distant footsteps on a stone bridge.

non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 真人实拍，照片级写实，全景拍摄雾气蒙蒙的早晨里一座安静的中国水乡，白墙黑瓦沿着狭窄的河道，一只小木船向一座古老的石拱桥滑去。没有人说话，镜头沿水面缓缓向前移动。[Shot 2] 在 00:05.000，镜头切到船娘的中景：一位四十多岁、包蓝印花头巾、穿蓝色布衣的中国女子在船尾摇着长长的木橹，她用清亮亲切的声音（S1）说：<d>[Chinese] 坐稳了，要过桥了。</d> [Shot 3] 在 00:10.000，镜头切到乘客的中近景：一位二十多岁、黑色长发、穿米色外套的年轻中国女子，抬头看着桥从头顶掠过，这位年轻女子用轻柔惊叹的声音（S2）说：<d>[Chinese] 这里真美，像画一样。</d> 视频中任何地方都不要把对白显示成字幕。场景里本来就有的文字可以保留。

overall_soundscape: 木橹吱呀作响、划入平静水面，细小水波拍打船身，鸟儿在雾中鸣唱，远处石桥上传来脚步声。

non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 model card gallery](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md?code=true#L114) · [Apache-2.0](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md) · 提示词原样取自模型卡画廊里的代码块。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_Z04_g21042.mp4)</sub>

### 小龙宝宝第一次起飞

三拍弧线（尝试、下决心、起飞），每拍一个镜头、最多一句话。

```text
integrated_multimodal_description: [Shot 1] 3D animated, Pixar-style, a wide shot frames a grassy cliff edge above a green valley at sunrise, where a small round baby dragon with bright green scales, tiny wings and big golden eyes flaps its wings hard but only hops a little off the ground. No one speaks. [Shot 2] At 00:05.000, the camera cuts to a close-up of the little dragon as it takes a deep breath and narrows its eyes, and the little dragon with a small, determined voice (S1) says: <d>[English] I can do this.</d> [Shot 3] At 00:10.000, the shot cuts to a wide shot as the little dragon runs, leaps off the cliff and soars over the valley with its wings spread wide, and the little dragon (S1) shouts with joy: <d>[English] I'm flying!</d> Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed.

overall_soundscape: A soft morning breeze, small wings flapping hard, little feet thudding on the grass and a big rush of wind as the dragon takes off.

non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 3D 动画，皮克斯风格，全景拍摄日出时分绿色山谷上方长满青草的悬崖边，一只圆滚滚的小龙宝宝，亮绿色鳞片、小翅膀、金色大眼睛，使劲拍翅膀却只能离地蹦一小下。没有人说话。[Shot 2] 在 00:05.000，镜头切到小龙的特写，它深吸一口气、眯起眼睛，小龙用细小而坚定的声音（S1）说：<d>[English] I can do this.</d>（我能行。）[Shot 3] 在 00:10.000，镜头切到全景，小龙助跑、跃下悬崖，展开翅膀翱翔在山谷上空，小龙（S1）开心地大喊：<d>[English] I'm flying!</d>（我飞起来啦！）视频中任何地方都不要把对白显示成字幕。场景里本来就有的文字可以保留。

overall_soundscape: 轻柔的晨风，小翅膀用力扑扇，小脚丫踩在草地上的咚咚声，起飞时一阵强劲的风声。

non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 model card gallery](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md?code=true#L126) · [Apache-2.0](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md) · 提示词原样取自模型卡画廊里的代码块。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T28_s7028.mp4)</sub>

### 黄昏天台上的约定（动画）

两镜头动画对话：先定画风，再给每个说话人写外貌和嗓音。

```text
integrated_multimodal_description: [Shot 1] 2D anime style, hand-drawn cel animation, a medium shot frames a school rooftop at sunset, the sky glowing orange and pink and cherry blossom petals drifting past. A high school girl with short black hair and a sailor uniform leans on the railing, turns to her friend and, with a bright, youthful voice (S1), says: <d>[English] Promise we'll still be friends next year.</d> [Shot 2] At 00:05.000, the camera cuts to a close-up of her friend, a boy with messy brown hair and a dark school blazer, who grins as the wind ruffles his hair, and the boy with a warm, cheerful voice (S2) replies: <d>[English] Of course. That's a promise.</d> Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed.

overall_soundscape: A gentle evening breeze, cicadas buzzing in the distance, a school bell ringing far away and petals rustling across the rooftop.

non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 2D 日式动画风格，手绘赛璐璐动画，中景拍摄日落时分的学校天台，天空橙粉相映，樱花花瓣飘过。一个黑色短发、穿水手服的高中女生靠在栏杆上，转向朋友，用明亮年轻的声音（S1）说：<d>[English] Promise we'll still be friends next year.</d>（说好了，明年我们还是朋友。）[Shot 2] 在 00:05.000，镜头切到她朋友的特写：一个棕色乱发、穿深色校服西装外套的男生，风吹乱了他的头发，他咧嘴一笑，男生用温暖开朗的声音（S2）回答：<d>[English] Of course. That's a promise.</d>（当然，一言为定。）视频中任何地方都不要把对白显示成字幕。场景里本来就有的文字可以保留。

overall_soundscape: 傍晚的微风，远处的蝉鸣，远远传来的放学铃声，花瓣在天台上沙沙掠过。

non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 model card gallery](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md?code=true#L138) · [Apache-2.0](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md) · 提示词原样取自模型卡画廊里的代码块。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T14_g20144.mp4)</sub>

### 彩色烟雾环绕中的女子

短提示词配方：主体、特效、光线，再写景别和焦点。

```text
A woman surrounded by swirling smoke of vibrant colors, warm light bathing her figure. Medium shot, soft focus.
```

<details><summary>中文译文</summary>

```text
一名女子周身缭绕着彩色烟雾，暖光洒在她身上。中景，柔焦。
```

</details>

<sub>[SANA-Video and LongSANA sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/video_prompts_samples.txt?plain=1#L2) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 船甲板上回眸的动画少女

先定风格，再依次写主体、背景和构图，三句话搞定。

```text
Japanese animated film style, a young woman standing on a ship's deck, looking back at the camera with a serene expression. The background shows the ocean and sky stretching out behind her. Medium shot focusing on her profile.
```

<details><summary>中文译文</summary>

```text
日本动画电影风格，一位年轻女子站在船甲板上，回头看向镜头，神情恬静。背景是她身后延展开的海天。中景，聚焦她的侧脸。
```

</details>

<sub>[SANA-Video and LongSANA sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/video_prompts_samples.txt?plain=1#L4) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 东京小巷里冲向镜头的粉色小猪

朝镜头冲来的动作加上 “Close-up, dynamic shot”，两句话就有冲击力。

```text
A lively pink pig running swiftly towards the camera in a bustling Tokyo alleyway, surrounded by neon lights and signs. Close-up, dynamic shot.
```

<details><summary>中文译文</summary>

```text
一头活泼的粉色小猪在热闹的东京小巷里朝镜头飞奔过来，周围是霓虹灯和招牌。特写，动感镜头。
```

</details>

<sub>[SANA-Video and LongSANA sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/video_prompts_samples.txt?plain=1#L8) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 穿牛仔裤的玩具机器人漫步南极

用穿着、步态、表情和广角尺度，把反差组合写得具体可信。

```text
A toy robot in blue jeans and a white t-shirt leisurely walking in Antarctica as the sun sets beautifully. The robot has a friendly expression, moving with smooth steps. Wide shot capturing the vast icy landscape and colorful sky.
```

<details><summary>中文译文</summary>

```text
一个穿蓝色牛仔裤和白色 T 恤的玩具机器人在南极悠闲地散步，身后是美丽的日落。机器人表情友好，步伐平稳。远景镜头，展现辽阔的冰原和绚丽的天空。
```

</details>

<sub>[SANA-Video and LongSANA sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/video_prompts_samples.txt?plain=1#L10) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 蓝天下的日用品之雨

超现实点子配清晰的运镜：先鸟瞰，再缓缓下摇到一件落地的物品。

```text
A surreal and dreamlike sequence where thousands of random everyday objects fall from a clear blue sky against a vast open landscape. Objects such as umbrellas, bicycles, books, and toys descend gracefully, creating a chaotic yet harmonious rain of items. The camera captures this magical scene from a bird's-eye view, slowly tilting down to focus on a single object landing softly on the ground. The objects vary in size, shape, and color, adding vibrant detail to the composition. The video maintains a continuous flow of falling objects throughout, emphasizing their natural motion and the serene beauty of the moment.
```

<details><summary>中文译文</summary>

```text
一段超现实、梦幻般的画面：成千上万件各式日常物品从晴朗蓝天落向辽阔的旷野。雨伞、自行车、书本、玩具等优雅地下落，形成一场杂乱又和谐的物品之雨。镜头以鸟瞰视角拍下这奇幻一幕，缓缓下摇，聚焦一件轻轻落地的物品。这些物品大小、形状、颜色各异，为构图增添鲜活细节。视频从头到尾保持物品持续下落，突出它们自然的运动和此刻的静美。
```

</details>

<sub>[SANA-Video and LongSANA sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/longsana_val.txt?plain=1#L4) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 弯角棕牛慢动作飞奔

图生视频：低角度加慢动作，让奔牛几乎像腾空。

```text
A majestic brown cow with large curved horns gallops across a dusty field under a clear blue sky. The cow's powerful strides kick up clouds of dust, creating a dynamic sense of motion. The camera captures the animal from a low angle, emphasizing its imposing presence against the vast, open landscape. The sunlight highlights the cow's glossy coat, adding depth and vibrancy to the scene. A slow-motion effect enhances the fluidity of the cow's movement, making it appear almost airborne.
```

<details><summary>中文译文</summary>

```text
一头长着巨大弯角的雄健棕牛在晴朗蓝天下飞奔过尘土飞扬的田野。牛有力的步伐扬起团团尘土，动感十足。镜头从低角度拍摄，用辽阔的旷野衬出它威风的身姿。阳光照亮它油亮的皮毛，为画面增添层次与鲜活。慢动作让牛的动作更加流畅，几乎像腾空飞起。
```

</details>

<sub>[SANA-Video and LongSANA sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sample_i2v.txt?plain=1#L2) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 夕阳下喷火的霸王龙

单个固定镜头：力量感全靠主体；声音和音乐各有单独字段。

```text
integrated_multimodal_description: [Shot 1] Cinematic, live-action, a close-up shot frames a Tyrannosaurus rex roaring fiercely against a dramatic sunset backdrop with rolling hills and scattered clouds. The dinosaur's mouth is agape as flames erupt from its jaws, sparks fly, and its eyes glow with intense prehistoric power. The camera holds a static shot to capture the raw energy and epic action of the moment. overall_soundscape: A deep, guttural roar fills the air as flames roar and crackle violently from the dinosaur's jaws. Sparks hiss and pop against the wind, accompanied by the distant rumble of thunder and the ambient whoosh of fire. non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 电影感，真人实拍，特写：一头霸王龙在戏剧性的日落背景前凶猛咆哮，背景是起伏的丘陵和零散的云。恐龙张着大嘴，口中喷出火焰，火花四溅，眼睛闪着强烈的史前力量。镜头固定不动，捕捉这一刻原始的能量和史诗感。overall_soundscape: 低沉、发自喉咙深处的吼声充满空气，火焰从恐龙口中猛烈喷出、噼啪作响。火花在风中嘶嘶爆裂，伴着远处的雷声和火焰的呼啸。non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo.txt?plain=1#L1) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · 提示词原样复制，每条对应示例文件里的一行。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/t2av/case_0195_ours.mp4)</sub>

### 小行星带里的飞船缠斗

用蓝、红两色区分双方飞船，并写明运镜幅度和速度。

```text
integrated_multimodal_description: [Shot 1] 3D CG, cinematic, a medium-wide shot captures a dynamic space battle between two sleek futuristic spacecraft amidst a field of asteroids with a distant planet in the background. The leading ship, emitting bright blue exhaust, maneuvers skillfully and fires blue energy beams at adversaries. The trailing ship, with red glowing thrusters, retaliates with red laser shots, creating a vivid display of light and motion. Explosions and debris fly as the ships weave through the asteroid field, their engines roaring with power. The camera tracks the action with large amplitude at fast speed to emphasize the high-speed combat. overall_soundscape: The roaring of powerful engines dominates the scene, punctuated by the sharp crackle of blue and red energy beams firing, the metallic clatter of debris flying, and the deep rumble of distant explosions. non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 3D CG，电影感，中全景拍摄一场激烈的太空战：两艘造型流畅的未来飞船穿行在小行星带中，背景是一颗遥远的行星。领头的飞船喷着亮蓝色尾焰，灵活机动，向对手发射蓝色能量束。后面的飞船带红色发光推进器，用红色激光还击，形成绚丽的光与动。两艘船在小行星带中穿梭，爆炸和碎片飞溅，引擎轰鸣。镜头大幅度、高速跟拍，突出高速缠斗。overall_soundscape: 强劲引擎的轰鸣主导全场，间或蓝色和红色能量束发射的尖锐爆裂声、飞散碎片的金属撞击声和远处爆炸的低沉隆隆声。non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo.txt?plain=1#L2) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · 提示词原样复制，每条对应示例文件里的一行。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/t2av/case_0172_ours.mp4)</sub>

### 火圈中旋转的舞者慢动作

交代拍摄器材、机位高度和速度（斯坦尼康、臀部高度、慢动作）。

```text
integrated_multimodal_description: [Shot 1] Live-action, cinematic, a medium-wide shot at dusk frames a cobblestone square illuminated by flickering torches casting intense orange flames. A dancer wearing a golden bodysuit and a flowing skirt performs graceful spins, her metal belt enhancing her fluid movements. Fire rings create spiraling patterns in the air around her. A steadicam captures her dance in slow motion at hip height, casting dramatic shadows on the ground. overall_soundscape: The crackle of torches and the rhythmic whoosh of fire rings fill the air, accompanied by the soft thud of cobblestones and the swish of the dancer's flowing skirt. non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 真人实拍，电影感，中全景拍摄黄昏时分一座鹅卵石广场，摇曳的火把投下浓烈的橙色火光。一名身穿金色紧身衣和飘逸长裙的舞者优雅旋转，金属腰带让动作更显流畅。火圈在她周围的空中划出螺旋图案。斯坦尼康在臀部高度以慢动作拍下她的舞蹈，在地面投下戏剧性的影子。overall_soundscape: 火把噼啪声和火圈有节奏的呼啸充满空气，伴着脚步踩在鹅卵石上的轻响和舞者长裙的沙沙声。non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo.txt?plain=1#L3) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · 提示词原样复制，每条对应示例文件里的一行。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/t2av/case_0004_ours.mp4)</sub>

### 小机器人问什么是花

一问一答分在切换前后两个镜头，两种嗓音分别描述。

```text
integrated_multimodal_description: [Shot 1] 3D animated, Pixar-style, a medium shot frames a sunny backyard garden full of colorful flowers, where a small round white robot with big glowing blue eyes kneels beside a little girl of about seven with red pigtails and green overalls. The robot points one metal finger at a tiny yellow flower, and the little robot with a gentle, curious, slightly electronic voice (S1) asks: <d>[English] What is this? It's so small.</d> [Shot 2] At 00:05.000, the camera cuts to a close-up of the little girl, who smiles widely, and the little girl with a sweet, high voice (S2) replies: <d>[English] It's a flower. Be gentle, it's alive.</d> Butterflies flutter in the soft-focus background. Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed. overall_soundscape: Birds chirping in a sunny garden, bees buzzing softly around the flowers, the faint whir and click of the robot's motors and leaves rustling in a light breeze. non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 3D 动画，皮克斯风格，中景拍摄阳光明媚、开满彩色花朵的后院花园，一个圆圆的白色小机器人，蓝色大眼睛发着光，跪在一个约七岁、扎红色双马尾、穿绿色背带裤的小女孩身边。机器人用一根金属手指指着一朵小黄花，小机器人用温柔好奇、略带电子感的声音（S1）问：<d>[English] What is this? It's so small.</d>（这是什么？好小呀。）[Shot 2] 在 00:05.000，镜头切到小女孩的特写，她开心地笑起来，小女孩用甜美清脆的声音（S2）回答：<d>[English] It's a flower. Be gentle, it's alive.</d>（这是花。轻一点，它是活的。）背景虚焦处蝴蝶翩翩飞舞。视频中任何地方都不要把对白显示成字幕。场景里本来就有的文字可以保留。overall_soundscape: 阳光花园里鸟儿啁啾，蜜蜂在花间轻轻嗡嗡，机器人马达微弱的呼呼和咔嗒声，树叶在微风中沙沙作响。non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo_10s.txt?plain=1#L3) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · 提示词原样复制，每条对应示例文件里的一行。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T03_g20032.mp4)</sub>

### 风暴来临时点亮灯塔的守塔人

15 秒三镜头：从塔外到灯室再到人脸，每次切换都标时间。

```text
integrated_multimodal_description: [Shot 1] Live-action, photorealistic, a wide shot frames a white stone lighthouse on a rocky cliff at dusk, dark waves crashing against the rocks below and storm clouds rolling in over the sea. No one speaks, and the camera slowly pushes in toward the lighthouse. [Shot 2] At 00:05.000, the camera cuts to a medium shot inside the lamp room, where an old lighthouse keeper in his seventies with a thick white beard and a dark blue wool sweater turns a brass crank beside the great glass lens, and the old man with a deep, rough voice (S1) mutters: <d>[English] Steady now. Almost there.</d> [Shot 3] At 00:10.000, the shot cuts to a medium close-up of the keeper as the lamp flares to life and its bright beam sweeps out across the dark sea, the warm light passing over his face, and the old man (S1) smiles and says quietly: <d>[English] There. Now the ships can see us.</d> Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed. overall_soundscape: Waves crashing on the rocks, a strong sea wind howling around the tower, the creak and click of a brass crank and a low ship's horn far away. non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 真人实拍，照片级写实，全景拍摄黄昏时分岩石悬崖上的一座白色石砌灯塔，深色海浪拍打着下方礁石，风暴云从海上压来。没有人说话，镜头缓缓推向灯塔。[Shot 2] 在 00:05.000，镜头切到灯室内的中景：一位七十多岁、白胡子浓密、穿深蓝色羊毛衫的老守塔人在巨大的玻璃透镜旁转动黄铜摇柄，老人用低沉粗哑的声音（S1）嘀咕：<d>[English] Steady now. Almost there.</d>（稳住，快好了。）[Shot 3] 在 00:10.000，镜头切到守塔人的中近景，灯光亮起，明亮的光束扫过漆黑的海面，暖光掠过他的脸，老人（S1）微笑着轻声说：<d>[English] There. Now the ships can see us.</d>（好了，现在船能看见我们了。）视频中任何地方都不要把对白显示成字幕。场景里本来就有的文字可以保留。overall_soundscape: 海浪撞击礁石，强劲海风绕着塔身呼啸，黄铜摇柄吱呀咔嗒，远处一声低沉的船笛。non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo_15s.txt?plain=1#L1) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · 提示词原样复制，每条对应示例文件里的一行。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T22_s6022.mp4)</sub>

## 社区案例（3）

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/xieenze_jr/status/1972865626399285693"><img src="https://pbs.twimg.com/amplify_video_thumb/1972865558258630656/img/JkzdEUOmu9o962vA?format=webp&amp;name=small" alt="沙漠里三枚火箭齐齐升空" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=xieenze_jr-285693&amp;lang=zh">沙漠里三枚火箭齐齐升空</a></b><br><sub>SANA-Video · @xieenze_jr · 🔖 65</sub><br>三枚火箭在橙色烟尘与火焰中同时升空，旁边停着卡车，远处是群山。这是 SANA-Video 发布时放出的样片。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=xieenze_jr-364373&amp;lang=zh">SANA-Video 2.5 发布样片：对白、分镜、音效</a></b><br><sub>SANA-Video 2.5 · @xieenze_jr · 🔖 282</sub><br>74 秒样片依次展示实拍感、动漫和 3D 画风下的对白，一只小飞龙的三镜头故事，恐龙、太空战、爆炸等带音效的片段，最后给出速度数据。这条样片随版本发布一起放出，项目页写明各片段及声音均由 SANA-Video 2.5 生成。</td><td width="33%" valign="top"><a href="https://x.com/xieenze_jr/status/2080515566964760764"><img src="https://pbs.twimg.com/amplify_video_thumb/2080515508412256256/img/VrM-zPyQocfD_b7H?format=webp&amp;name=small" alt="SANA-Video 2.0 混剪：从瓶中村庄到爆米花" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=xieenze_jr-760764&amp;lang=zh">SANA-Video 2.0 混剪：从瓶中村庄到爆米花</a></b><br><sub>SANA-Video 2.0 · @xieenze_jr · 🔖 219</sub><br>24 秒混剪从风浪中封着小村庄的玻璃瓶，切到雪屋上空的烟花、骑自行车的鱼、翱翔的鹰和炸开的爆米花，最后拼成多宫格。Enze Xie 用它发布采用混合注意力设计的 SANA-Video 2.0。</td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
