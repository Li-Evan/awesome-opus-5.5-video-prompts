# Kandinsky Video

[← 全部模型](../../README.zh-CN.md) · [English](../../models/kandinsky.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=kandinsky&lang=zh)

> MIT 协议开源，用文字或图片生成 5 秒带对白、口型同步和音效的视频。3B 的 Lite 版 16GB 显卡就能跑。

| | |
|---|---|
| **最新版本** | 6.0 |
| **发布时间** | 2026-10-06 |
| **状态** | 可用 |
| **厂商** | Kandinsky Lab |
| **哪里能用** | 代码和权重 MIT 开源；支持 Diffusers、ComfyUI，有 Hugging Face 在线体验 |
| **价格** | 免费 |
| **单条时长** | 5 秒 |
| **分辨率** | 480x864，可超分到 1080p |
| **声音** | 对口型台词、音效、音乐 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

2026 年 11 月 26 日发布的 Kandinsky 6.5 能在官网和 API 上用，可以做更长的 2K 视频，但没有开放权重。官方没有单独的提示词指南，这里的格式来自仓库里的提示词改写器。

## Kandinsky Video 提示词怎么写

**公式**

```text
[景别]：[地点]里的[主体及外貌]。镜头[固定不动 / 缓慢推近]。
[5 秒内的动作，一个接一个]。[说话人]说：<S>[原话]<E>
[光线和画面风格]。
<AUDCAP>[一句话写声音：音效、环境声、音乐]。<ENDAUDCAP>
```

**要这样写**

- 写成一段 180 到 300 词：景别、外貌、按顺序的动作、光线。
- 运镜只用一句话交代，比如“镜头固定不动。”
- 台词格式：说话人 + 动词 + &lt;S>原话&lt;E>。
- 声音只写在末尾的 AUDCAP 里，画面描述里不提声音。
- 引号只用来写要出现在画面里的文字。

**别这样写**

- 别写“氛围”“感觉”“情绪”，只写看得见的东西。
- 别堆“4K、杰作”之类的画质标签。
- 别往 5 秒里塞太多动作。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**带声音的文生视频，按仓库里改写器的格式写。**

```text
Medium close-up of a middle-aged baker with a short grey beard and a flour-dusted brown apron over a navy shirt, standing at a wooden counter in a small bakery before sunrise. The camera is static. Behind him, racks of round loaves cool under a brass lamp, and a window shows a pale blue street. His rolled sleeves show forearms dusted with flour, and a few crumbs dot the counter beside a wooden scale. He lifts a crusty sourdough loaf with both hands, turns it so the scored top faces the lens, then taps the underside twice with his knuckle and raises his eyebrows. He leans slightly toward the lens and says, <S>Hear that? It's ready.<E> He sets the loaf on a linen cloth, brushes flour off his fingers and gives a small nod, keeping his eyes on the bread. Steam drifts from a loaf on the nearest rack. Warm lamplight falls from the left across his face and the crust, with cool morning light from the window on the right; natural documentary style with true-to-life colours.
<AUDCAP>Two hollow taps on crust, a low oven fan and a few birds outside the window.<ENDAUDCAP>
```

**图生视频：人和场景图里已经有了，只写变化。**

```text
The girl in the picture pinches one end of her red ribbon and pulls it loose, letting her hair fall over her shoulders. The camera slowly pushes in. She smiles and says, <S>Finally.<E>
<AUDCAP>A light breeze and distant wind chimes.<ENDAUDCAP>
```

[Kandinsky Video ↗](https://kandinskylab.ai/en/models/)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 黄金时刻策马雪峰的宇航员

送进工作流“提示词扩写”节点的原始提示词：主体与服装、动作细节、低角度、天空配色，最后是风格词。

```text
A heroic astronaut in a sleek, futuristic white-and-silver space suit with reflective visor down, galloping on a majestic black stallion through rugged, snow-capped mountain peaks at golden hour. The horse’s mane flows wildly as it leaps over a rocky ridge, kicking up dust, while the astronaut grips the reins tightly, their suit subtly illuminated by the warm glow of the setting sun. Dramatic low-angle shot, with vast misty valleys below and a sky shifting from deep orange to twilight purple. Cinematic lighting, hyper-detailed, with a sense of epic adventure and sci-fi wonder.
```

<details><summary>中文译文</summary>

```text
一位英勇的宇航员身穿流线型、未来感十足的白银色宇航服，反光面罩放下，骑着一匹雄壮的黑色骏马，在黄金时刻穿越崎岖的雪峰。马儿跃过岩脊、扬起尘土，鬃毛狂舞，宇航员紧握缰绳，宇航服被夕阳暖光微微照亮。戏剧性的低角度镜头，下方是雾气弥漫的辽阔山谷，天空从深橙渐变为暮紫。电影级布光，超精细细节，充满史诗冒险与科幻奇观之感。
```

</details>

<sub>[Kandinsky 5 ComfyUI workflow](https://github.com/kandinskylab/kandinsky-5/blob/3a74261b957df0446c1969c5cedf8bbb07969ac2/comfyui/kandinsky5_lite_T2V.json#L268) · [MIT](https://github.com/kandinskylab/kandinsky-5/blob/3a74261b957df0446c1969c5cedf8bbb07969ac2/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 霓虹城市上空引雷的石头武士

先写画面，再用 Audio 一段列全声音，最后明确不要对白和文字。

```text
cinematic shot: a giant stone samurai on a stormy cliff above a neon city opens glowing golden eyes and raises a katana. Blue lightning strikes the blade, creating a massive shockwave through the clouds. The camera rapidly pulls back from a low angle. Photorealistic, epic scale, dark blue and gold lighting, rain, sparks, volumetric lightning, blockbuster quality. Audio: heavy rain, deep thunder, metallic sword hum, rising brass and choir, electrical crackle, perfectly synchronized lightning impact, sub-bass shockwave. No dialogue, text, or logos.
```

<details><summary>中文译文</summary>

```text
电影感镜头：一尊巨大的石头武士矗立在霓虹城市上方风暴笼罩的悬崖上，睁开发着金光的眼睛，举起武士刀。蓝色闪电劈中刀刃，在云层中激起巨大的冲击波。镜头从低角度快速后拉。照片级写实，史诗级规模，深蓝与金色光效，雨、火花、体积闪电，大片质感。音频：大雨、深沉雷声、金属刀鸣、渐强的铜管与合唱、电流噼啪声、与画面完美同步的雷击冲击声、超低音冲击波。不要对白、文字或标志。
```

</details>

<sub>[Kandinsky 6.0 examples](https://huggingface.co/kandinskylab/FastKandinsky-6.0-Pro-NVPF4-QAD/blob/4b242f55cf823b25c5812d70fd9a36c6d445e318/README.md?code=true#L66) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · 提示词原样复制。001-002 来自 Hugging Face 模型卡（同样标注 MIT），003-006 来自 GitHub 仓库。002 在模型卡示例代码里分多行书写，这里已拼接。</sub>

### 金币堆上醒来的红龙

图生视频：写画面接下来发生什么，配一个缓慢推近和对应音效。

```text
cinematic shot: a red dragon wakes on a mound of gold coins in a sunlit cave, slowly unfolds its wings and lowers its head toward the glowing stream below. Coins slide and clink down the pile as the dragon shifts its weight. The camera slowly pushes in toward the dragon's eyes. Photorealistic, fantasy, warm golden light, drifting dust motes, lush cave flowers. Audio: deep rumbling breath, leathery wing flaps, clinking coins, trickling water, distant echoing roar. No dialogue, text, or logos.
```

<details><summary>中文译文</summary>

```text
电影感镜头：一条红龙在阳光照入的洞穴里从金币堆上醒来，缓缓展开翅膀，低头朝向下方发光的溪流。龙挪动身体时，金币顺着钱堆滑落、叮当作响。镜头缓缓推向龙的眼睛。照片级写实，奇幻风格，温暖的金色光线，飘浮的尘埃，茂盛的洞穴花朵。音频：低沉轰鸣的呼吸、皮质翅膀扑动、金币碰撞声、潺潺水声、远处回荡的龙吼。不要对白、文字或标志。
```

</details>

<sub>[Kandinsky 6.0 examples](https://huggingface.co/kandinskylab/Kandinsky-6.0-Pro-distill-5s-Diffusers/blob/80d5e6c7f646c5f512b684e2da0765618d805894/README.md?code=true#L94) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · 提示词原样复制。001-002 来自 Hugging Face 模型卡（同样标注 MIT），003-006 来自 GitHub 仓库。002 在模型卡示例代码里分多行书写，这里已拼接。</sub>

### 雨林里互相梳羽的两只金刚鹦鹉

工作流里另配一条声音描述：响亮的鹦鹉叫声、羽毛和树叶的沙沙声、热闹的雨林环境音和远处的鸟鸣虫声。

```text
Two scarlet macaws with brilliant red, yellow and blue feathers perch on a mossy branch in a lush tropical rainforest. One spreads its wings wide and flaps them, then both turn their heads and gently preen each other. Bright sunlight streams through the dense green canopy, lighting up the saturated plumage and the glistening wet leaves, while vivid orange and magenta tropical flowers bloom around the branch. Vibrant colors, sharp detail, cinematic nature documentary shot with shallow depth of field.
```

<details><summary>中文译文</summary>

```text
两只羽色鲜艳的绯红金刚鹦鹉，红、黄、蓝三色羽毛，栖在茂密热带雨林里一根长满青苔的树枝上。其中一只张开双翅扑扇，然后两只都转过头，轻轻为对方梳理羽毛。明亮的阳光穿过浓密的绿色树冠，照亮饱和的羽色和湿润闪光的叶子，树枝周围开着鲜艳的橙色和洋红色热带花朵。色彩鲜明，细节锐利，电影感自然纪录片镜头，浅景深。
```

</details>

<sub>[Kandinsky 6.0 examples](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/comfyui/example_workflows/Kandinsky%206.0%20Text%20to%20Video%2BAudio.json#L107) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · 提示词原样复制。001-002 来自 Hugging Face 模型卡（同样标注 MIT），003-006 来自 GitHub 仓库。002 在模型卡示例代码里分多行书写，这里已拼接。</sub>

### 女子说一句话后转头看窗外

台词放进 &lt;S>…&lt;E>；另配声音描述：清晰自然的女声、安静的室内环境音、不要音乐。

```text
A cinematic close-up of a young adult woman in soft daylight. She looks into the camera and clearly says <S>Look there!<E>, her lips moving naturally with the words. After finishing the line, she smoothly turns her head to look toward the window beside her. Her hair moves naturally with the turn. She finishes with a warm smile, looking out of the window. Clearly visible, relaxed movement. Static camera, continuous shot.
```

<details><summary>中文译文</summary>

```text
一个电影感特写：柔和日光下的一位年轻成年女性。她看向镜头，清楚地说 <S>Look there!<E>（看那儿！），嘴唇随台词自然开合。说完后，她流畅地转头望向身旁的窗户，头发随转头自然摆动。最后她望着窗外，露出温暖的笑容。动作清晰可见、放松自然。固定机位，连续镜头。
```

</details>

<sub>[Kandinsky 6.0 examples](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/comfyui/example_workflows/Kandinsky%206.0%20Image%20to%20Video%2BAudio.json#L107) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · 提示词原样复制。001-002 来自 Hugging Face 模型卡（同样标注 MIT），003-006 来自 GitHub 仓库。002 在模型卡示例代码里分多行书写，这里已拼接。</sub>

### 猫转头对镜头打招呼

最小的开口说话模板：先写动作链，再把台词包进 &lt;S>…&lt;E>。

```text
A cat is lying on a mat, turns toward the camera, opens its mouth and says <S>Hello<E>
```

<details><summary>中文译文</summary>

```text
一只猫趴在垫子上，转头看向镜头，张嘴说 <S>Hello<E>（你好）
```

</details>

<sub>[Kandinsky 6.0 examples](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/README.md?plain=1#L65) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · 提示词原样复制。001-002 来自 Hugging Face 模型卡（同样标注 MIT），003-006 来自 GitHub 仓库。002 在模型卡示例代码里分多行书写，这里已拼接。</sub>

### 在首尾两帧之间走向门口

给了首尾两张图，提示词只要说清两帧之间怎么动。

```text
The person walks toward the doorway.
```

<details><summary>中文译文</summary>

```text
这个人朝门口走去。
```

</details>

<sub>[Kandinsky 6.0 examples](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/docs/generation_modes.md?plain=1#L86) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · 提示词原样复制。001-002 来自 Hugging Face 模型卡（同样标注 MIT），003-006 来自 GitHub 仓库。002 在模型卡示例代码里分多行书写，这里已拼接。</sub>

### 泳池边戴墨镜的猫救生员

动物、配饰、职业三要素拼出的一句话喜剧。

```text
A cat wearing sunglasses and working as a lifeguard at a pool.
```

<details><summary>中文译文</summary>

```text
一只戴墨镜的猫在泳池边当救生员。
```

</details>

<sub>[KandinskyVideo repository README](https://github.com/ai-forever/KandinskyVideo/blob/914eac1e5bd87c31eec8d2205199bf54b790e0f1/README.md?plain=1#L46) · [Apache-2.0](https://github.com/ai-forever/KandinskyVideo/blob/914eac1e5bd87c31eec8d2205199bf54b790e0f1/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（5）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kandinskylab_ai-055345&amp;lang=zh">Kandinsky 6.0 带声音的发布混剪</a></b><br><sub>Kandinsky Video 6.0 · @kandinskylab_ai · 🔖 34</sub><br>竖屏混剪：背后有飞碟和恐龙的新闻记者、理发的刺猬、在猫群前跳舞的老鼠、打鼓的巴哥和唱歌的贵宾犬、盖房子的积木小人、沙漠里的奔跑自拍，结尾打出 Kandinsky 6.0 Video 标题。Kandinsky Lab 发这条片子宣布开源 3B 的 Lite 和 29B 的 Pro 两个模型，称能生成带同步声音的视频。</td><td width="33%" valign="top"><a href="https://x.com/kandinskylab_ai/status/1990186903921184940"><img src="https://pbs.twimg.com/amplify_video_thumb/1990186571635544064/img/mZtRa2R1a6orCVD_?format=webp&amp;name=small" alt="水晶马摆件缓缓转身" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kandinskylab_ai-184940&amp;lang=zh">水晶马摆件缓缓转身</a></b><br><sub>Kandinsky Video 5.0 Lite · @kandinskylab_ai · 🔖 1</sub><br>这里播放的是白色底座上的水晶马摆件缓缓转身。Kandinsky Lab 把它和另一段熔岩喷涌的片段一起发出，作为 Kandinsky 5.0 Video Lite 图生视频模型的两条 5 秒演示。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kandinskylab_ai-276088&amp;lang=zh">沙漠单车与民族服装：Kandinsky 开源混剪</a></b><br><sub>Kandinsky Video 5.0 Pro · @kandinskylab_ai · 🔖 5</sub><br>沙漠里的山地车、穿民族服装微笑的女子等片段，和介绍物理表现、提示词理解的文字卡交替出现。这是 Kandinsky Lab 开源 19B 模型时放出的片子，该模型支持文生和图生 10 秒高清视频。</td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=9YiXoYVuCGA"><img src="https://i.ytimg.com/vi/9YiXoYVuCGA/maxresdefault.jpg" alt="雨中动画小故事：Kandinsky 等三模型对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-9yixoyvucga&amp;lang=zh">雨中动画小故事：Kandinsky 等三模型对比</a></b><br><sub>Kandinsky Video 6.0 Pro · @momus</sub><br>三个模型从同样的起始画面生成同一组动画镜头：穿黄雨衣的女孩在雨中走上石阶、仰头淋雨、把一盆小苗放上窗台。Wan 2.2、Kandinsky 6.0 Pro 和 MiniMax H3 先依次播放，最后并排对比，画面上标着模型名。作者 momus 说三者用的是相近的提示词。</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=zshO2oy_s1w"><img src="https://i.ytimg.com/vi/zshO2oy_s1w/maxresdefault.jpg" alt="月球车故事：四个开源模型同题对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-zsho2oy_s1w&amp;lang=zh">月球车故事：四个开源模型同题对比</a></b><br><sub>Kandinsky Video 6.0 Lite · @Applied AI Notes</sub><br>四宫格画面里，宇航员驾着发光月球车驶过月面，在火箭旁停车下来，右下角一格是 Kandinsky 6.0 Lite。作者 Applied AI Notes 说，各模型都从自己上一场的尾帧接着生成下一场，统一为 720p、无声。</td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
