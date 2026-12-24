# Veo

[← 全部模型](../../README.zh-CN.md) · [English](../../models/veo.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=veo&lang=zh)

> 谷歌上一代主力模型：4、6 或 8 秒带同步声音的视频，最高 4K。Google Cloud 上仍正式可用，但 Gemini API 里已换成 Gemini Omni。

| | |
|---|---|
| **最新版本** | 3.1 |
| **发布时间** | 2025-10-15 |
| **状态** | 可用 |
| **厂商** | 谷歌 |
| **哪里能用** | Google Cloud API；Flow 里有 Veo 3.1 Lite |
| **价格** | 带声音 720p：Lite $0.05/秒，Fast $0.10，Standard $0.40 |
| **单条时长** | 4、6 或 8 秒 |
| **分辨率** | 720p、1080p、4K（Lite 无 4K） |
| **声音** | 对白、音效、环境声 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

2025-11-17 起在 Google Cloud 正式可用，最早 2027-05-04 退役；Lite 仍是预览版。Gemini API 的 Veo 3.1 预览版已于 2026-10-22 下线。Flow 里 Veo 只剩 3.1 Lite，与 Omni Flash 1.2 并列。

## Veo 提示词怎么写

**公式**

```text
[景别、角度、运镜、镜头特点]：[主体]在[环境]里[动作]。[风格和氛围]。
[说话人] says, "[台词]".
SFX: [音效].
Ambient noise: [环境底噪].
（整段译成英文提交）
```

**要这样写**

- 按“镜头、主体、动作、环境、风格”的顺序写。
- 用镜头术语：dolly（推轨）、tracking（跟拍）、aerial（航拍）、POV（第一人称）、low angle（低机位）。
- 台词放引号里，音效标 SFX:，环境声标 Ambient noise:。
- 直接描述想要的画面，少写“不要有什么”。
- 8 秒内可以用 [00:00-00:02] 这样的时间码逐镜安排。
- 要控制过渡，就给首帧和尾帧，写清中间怎么运镜、听到什么。

**别这样写**

- 负面提示词框里别写 no、don't，直接列要排除的东西。
- 别用英文以外的语言写提示词。
- 别在一条里排超过 8 秒的剧情，想更长就用续写。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**先写镜头，台词加引号，声音单独标注。**

```text
Low-angle tracking shot, 35mm look: a young drummer carries a snare drum down a rain-soaked alley, neon reflections in the puddles, moody blue and amber. He stops under an awning and says, "We're late again."
SFX: one crisp rimshot.
Ambient noise: steady rain and distant traffic.
```

**8 秒内用时间码分三镜。**

```text
[00:00-00:02] Extreme close-up: thread slips through the eye of a needle.
[00:02-00:05] The camera pulls back to a tailor's hands stitching a navy lapel.
[00:05-00:08] Wide shot of the small shop at night, one lamp on. SFX: scissors snip.
```

[官方提示指南 ↗](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1) · [Veo ↗](https://deepmind.google/models/veo/)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 两人借火光低语解读神秘图画

台词用引号嵌进动作描述里，每句都对应说话人和说话方式。

```text
A close up of two people staring at a cryptic drawing on a wall, torchlight flickering.
A man murmurs, 'This must be it. That's the secret code.' The woman looks at him and whispering excitedly, 'What did you find?'
```

<details><summary>中文译文</summary>

```text
两个人盯着墙上一幅神秘图画的特写，火把光摇曳。
一个男人低声说：“肯定就是它。这就是那个秘密代码。”女人看着他，兴奋地小声问：“你发现了什么？”
```

</details>

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#dialogue) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 无人机追拍夕阳下的红色敞篷车

第一行定下无人机跟拍构图，第二行单独加上提速和引擎声这一拍。

```text
Drone shot following a classic red convertible driven by a man along a winding coastal road at sunset, waves crashing against the rocks below.
The convertible accelerates fast and the engine roars loudly.
```

<details><summary>中文译文</summary>

```text
无人机跟拍一辆经典红色敞篷车，一名男子驾车沿着日落时分蜿蜒的海岸公路行驶，下方海浪拍打着礁石。
敞篷车猛然加速，引擎轰鸣。
```

</details>

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#realism) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 定格动画小机器人照料发光蘑菇园

一句话就够：动画媒介、角色、任务和场景都点到了。

```text
A whimsical stop-motion animation of a tiny robot tending to a garden of glowing mushrooms on a miniature planet.
```

<details><summary>中文译文</summary>

```text
一段奇趣的定格动画：一个小机器人在一颗微型星球上照料一座发光蘑菇花园。
```

</details>

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#style) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 节奏明快的竖屏披萨制作蒙太奇

按镜头顺序列出做饼步骤，再指定配乐和节奏强度；示例代码用 9:16 生成。

```text
A montage of pizza making: a chef tossing and flattening the floury dough, ladling rich red tomato sauce in a spiral, sprinkling mozzarella cheese and pepperoni, and a final shot of the bubbling golden-brown pizza, upbeat electronic music with a rhythmical beat is playing, high energy professional video.
```

<details><summary>中文译文</summary>

```text
制作披萨的蒙太奇：厨师抛甩、摊开撒了面粉的面团，舀起浓郁的红番茄酱一圈圈淋上去，撒上马苏里拉奶酪和意式辣香肠，最后一个镜头是冒着泡、金黄焦香的披萨；配节奏感强的欢快电子乐，整体是高能量的专业视频风格。
```

</details>

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#aspect-ratio) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 日落时分无人机俯冲进大峡谷

把航拍动作分阶段写（缓慢靠近、加速、俯冲、飞入峡谷），镜头层层推进。

```text
A stunning drone view of the Grand Canyon during a flamboyant sunset that highlights the canyon's colors. The drone slowly flies towards the sun then accelerates, dives and flies inside the canyon.
```

<details><summary>中文译文</summary>

```text
一段壮丽的大峡谷航拍，绚烂的日落映出峡谷的色彩。无人机先缓缓飞向太阳，然后加速、俯冲，飞进峡谷内部。
```

</details>

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#resolution) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 身着火烈鸟高定走过碧绿潟湖

礼服、人物和墨镜由参考图提供，提示词负责走位、拉远运镜和氛围。

```text
The video opens with a medium, eye-level shot of a beautiful woman with dark hair and warm brown eyes. She wears a magnificent, high-fashion flamingo dress with layers of pink and fuchsia feathers, complemented by whimsical pink, heart-shaped sunglasses. She walks with serene confidence through the crystal-clear, shallow turquoise water of a sun-drenched lagoon. The camera slowly pulls back to a medium-wide shot, revealing the breathtaking scene as the dress's long train glides and floats gracefully on the water's surface behind her. The cinematic, dreamlike atmosphere is enhanced by the vibrant colors of the dress against the serene, minimalist landscape, capturing a moment of pure elegance and high-fashion fantasy.
```

<details><summary>中文译文</summary>

```text
视频开场是一个中景平视镜头：一位深色头发、暖棕色眼睛的美丽女子。她穿着一件华丽的高定火烈鸟礼服，缀着层层叠叠的粉色和紫红色羽毛，配一副俏皮的粉色心形墨镜。她从容自信地走在阳光洒满的潟湖里，脚下是清澈见底的浅碧绿色海水。镜头缓缓拉远到中全景，令人屏息的画面展开：礼服的长拖尾在她身后的水面上优雅地漂浮、滑行。礼服的鲜艳色彩衬着宁静极简的风景，让电影感的梦幻氛围更浓，定格下一个纯粹优雅的高定时装幻想瞬间。
```

</details>

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#reference-images) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 秋千上的幽灵隐入浓雾

首尾帧定住起点和终点，提示词讲清她在两者之间如何消失。

```text
A cinematic, haunting video. A ghostly woman with long white hair and a flowing dress swings gently on a rope swing beneath a massive, gnarled tree in a foggy, moonlit clearing. The fog thickens and swirls around her, and she slowly fades away, vanishing completely. The empty swing is left swaying rhythmically on its own in the eerie silence.
```

<details><summary>中文译文</summary>

```text
一段电影感十足、阴森诡异的视频。雾气弥漫、月光洒落的林间空地上，立着一棵巨大虬曲的老树，一位白色长发、长裙飘逸的幽灵女子在树下的绳索秋千上轻轻荡着。浓雾越来越厚，在她周围翻卷，她慢慢淡去，直至完全消失。空荡荡的秋千在诡异的寂静中独自一下一下地晃着。
```

</details>

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#using-first-and-last-video-frames) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 续写镜头：蝴蝶与小狗相遇

续写提示词接着原片结尾（蝴蝶飞进花园）往下写下一拍。

```text
Track the butterfly into the garden as it lands on an orange origami flower. A fluffy white puppy runs up and gently pats the flower.
```

<details><summary>中文译文</summary>

```text
跟随蝴蝶进入花园，看它停落在一朵橙色折纸花上。一只毛茸茸的白色小狗跑过来，轻轻拍了拍那朵花。
```

</details>

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#extending-veo-videos) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 徒步者发现树干上的新鲜爪痕

剧本式写声音：说话人标签、括号里的表演提示，最后列出环境音。

```text
A wide shot of a misty Pacific Northwest forest. Two exhausted hikers, a man and a woman, push through ferns when the man stops abruptly, staring at a tree. Close-up: Fresh, deep claw marks are gouged into the tree's bark. Man: (Hand on his hunting knife) "That's no ordinary bear." Woman: (Voice tight with fear, scanning the woods) "Then what is it?" A rough bark, snapping twigs, footsteps on the damp earth. A lone bird chirps.
```

<details><summary>中文译文</summary>

```text
雾气弥漫的太平洋西北地区森林广角镜头。两名精疲力竭的徒步者，一男一女，拨开蕨丛前行，男人突然停下，盯着一棵树。特写：树皮上刻着新鲜而深的爪痕。男人：（手按在猎刀上）“那可不是普通的熊。”女人：（声音因恐惧而发紧，扫视树林）“那会是什么？”一声粗哑的吼叫，树枝折断声，潮湿泥土上的脚步声。一只鸟孤零零地啼叫。
```

</details>

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#audio) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 剪纸动画里的禁书问答

一个画风、两个角色名、每人一句台词，就能写出反转。

```text
Paper Cut-Out Animation. New Librarian: "Where do you keep the forbidden books?" Old Curator: "We don't. They keep us."
```

<details><summary>中文译文</summary>

```text
剪纸动画。新来的图书管理员：“你们把禁书放在哪儿？”老馆长：“我们不收藏它们。是它们收藏着我们。”
```

</details>

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#audio) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 石水槽里乘浪的迷你冲浪者

从微缩静帧生成视频：写明什么在动（浪、水龙头、冲浪者），再加一个缓慢摇镜。

```text
A surreal, cinematic macro video. Tiny surfers ride perpetual, rolling waves inside a stone bathroom sink. A running vintage brass faucet generates the endless surf. The camera slowly pans across the whimsical, sunlit scene as the miniature figures expertly carve the turquoise water.
```

<details><summary>中文译文</summary>

```text
超现实、电影感的微距视频。迷你冲浪者在石制浴室水槽里乘着永不停歇的翻卷浪花。一只开着的复古黄铜水龙头制造出无尽的浪涌。镜头缓缓摇过这片阳光洒落、充满奇趣的场景，小人们娴熟地在碧蓝水面上划出浪线。
```

</details>

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#use-reference-images) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 穿公主装的卡通鮟鱇鱼

给了鱼和服装两张参考图，提示词只需说明怎么组合、怎么动。

```text
Create a silly cartoon version of the fish wearing the costume, swimming and waving the wand around.
```

<details><summary>中文译文</summary>

```text
做一个滑稽的卡通版本：这条鱼穿着这套服装，游来游去、挥舞着魔杖。
```

</details>

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#use-reference-images) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 逐项标注要素的冰锥融化特写

教学式写法：用括号逐项标出构图、主体、环境、氛围、运镜和动作。

```text
Close up shot (composition) of melting icicles (subject) on a frozen rock wall (context) with cool blue tones (ambiance), zoomed in (camera motion) maintaining close-up detail of water drips (action).
```

<details><summary>中文译文</summary>

```text
近景（构图）：结冰岩壁（环境）上正在融化的冰锥（主体），冷蓝色调（氛围），推近（运镜），保持水滴细节的特写（动作）。
```

</details>

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#icicles) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 绿色霓虹下拨转盘电话的绝望男子

把平淡需求改写得很细：补上服装、道具、光源、推轨、景深和情绪。

```text
A close-up cinematic shot follows a desperate man in a weathered green trench coat as he dials a rotary phone mounted on a gritty brick wall, bathed in the eerie glow of a green neon sign. The camera dollies in, revealing the tension in his jaw and the desperation etched on his face as he struggles to make the call. The shallow depth of field focuses on his furrowed brow and the black rotary phone, blurring the background into a sea of neon colors and indistinct shadows, creating a sense of urgency and isolation.
```

<details><summary>中文译文</summary>

```text
电影感近景镜头跟着一个穿旧绿色风衣的绝望男子：他拨着挂在粗糙砖墙上的转盘电话，整个人笼在绿色霓虹招牌诡异的光里。镜头推近，露出他紧绷的下颌和写了满脸的绝望，他正艰难地把这通电话拨出去。浅景深聚焦在他紧锁的眉头和黑色转盘电话上，背景虚化成一片霓虹色彩和模糊暗影，营造出紧迫与孤立感。
```

</details>

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#man-on-the-phone) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 长着雪豹皮毛的小兽在卡通雪林蹦跳

把一句话角色设想扩展出环境、动作、情绪和目标基调。

```text
Create a short 3D animated scene in a joyful cartoon style. A cute creature with snow leopard-like fur, large expressive eyes, and a friendly, rounded form happily prances through a whimsical winter forest. The scene should feature rounded, snow-covered trees, gentle falling snowflakes, and warm sunlight filtering through the branches. The creature's bouncy movements and wide smile should convey pure delight. Aim for an upbeat, heartwarming tone with bright, cheerful colors and playful animation.
```

<details><summary>中文译文</summary>

```text
以欢快的卡通风格制作一个简短的 3D 动画场景。一只长着雪豹般皮毛、大眼睛灵动、体态圆润友善的可爱小兽，在一片奇趣的冬日森林里开心地蹦跳。场景中应有圆润的覆雪树木、轻柔飘落的雪花，以及透过树枝洒下的暖阳。小兽弹跳的动作和灿烂笑容要传达纯粹的喜悦。整体基调欢快暖心，色彩明亮，动画俏皮。
```

</details>

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#snow-leopard) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 竖屏雨林瀑布与舒缓运镜

9:16 竖屏需求：写清要逼真呈现什么、捕捉什么、镜头怎么动以及情绪。

```text
Create a video highlighting the smooth motion of a majestic Hawaiian waterfall within a lush rainforest. Focus on realistic water flow, detailed foliage, and natural lighting to convey tranquility. Capture the rushing water, misty atmosphere, and dappled sunlight filtering through the dense canopy. Use smooth, cinematic camera movements to showcase the waterfall and its surroundings. Aim for a peaceful, realistic tone, transporting the viewer to the serene beauty of the Hawaiian rainforest.
```

<details><summary>中文译文</summary>

```text
制作一段视频，呈现茂密雨林中一道壮丽的夏威夷瀑布，突出水流顺畅的动感。注重逼真的水流、细腻的枝叶和自然光线，传达宁静感。捕捉奔涌的水流、氤氲水雾，以及透过浓密树冠洒下的斑驳阳光。用平滑、电影感的运镜展现瀑布及周围环境。追求平和写实的基调，把观众带入夏威夷雨林的静谧之美。
```

</details>

<sub>[Gemini API Veo docs](https://aistudio.google.com/docs/veo#aspect-ratios) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 花园小矮人唱流行歌

最短的文生视频写法：一句话交代谁、发出什么声音、在哪儿（笔记本里用 16:9、6 秒、开启音频生成）。

```text
a garden gnome singing a pop song in a whimsical outdoor garden
```

<details><summary>中文译文</summary>

```text
一个花园小矮人在充满童趣的户外花园里唱流行歌
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_video_generation.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 陶轮上做碗时的一句赞叹

在 remarks 后用冒号写出台词，让动作镜头里带上一句人声；用 Veo 3.1 Fast 生成 9:16 带音频的视频。

```text
sculpting a bowl on a pottery wheel while the person sculpting remarks: wow, I love this one
```

<details><summary>中文译文</summary>

```text
在陶轮上塑一只碗，塑碗的人一边说：哇，这个我太喜欢了
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_video_generation.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 白色转椅旋转中变成紫色

把变色绑在一次 360 度旋转上，变化有清楚的起点、过程和终点（Veo 3.1 Lite）。

```text
A sleek, modern white swivel chair begins to rotate smoothly in a full 360-degree circle. As it spins, a vibrant purple glow gradually washes over the fabric, transitioning the chair from pure white to a deep royal purple by the time it completes its rotation.
```

<details><summary>中文译文</summary>

```text
一把造型流畅、现代的白色转椅开始平稳地旋转整整 360 度。旋转过程中，鲜亮的紫色光晕逐渐漫过布面，到转完一圈时，椅子已从纯白变成浓郁的皇家紫。
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_video_generation.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 花田拉远配俏皮音乐

图生视频：静帧已经给了场景，提示词只要求运镜和音乐。

```text
zoom out of the flower field, play whimsical music
```

<details><summary>中文译文</summary>

```text
从花田拉远镜头，播放俏皮的音乐
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_video_generation.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 一杯牛奶放到饼干盘旁

首尾帧控制：只有饼干和饼干加牛奶两张图作为两端，文字只描述中间发生的动作。

```text
a hand reaches in and places a glass of milk next to the plate of cookies
```

<details><summary>中文译文</summary>

```text
一只手伸进画面，把一杯牛奶放在装饼干的盘子旁边
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_advanced_controls.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 花栗鼠爬下树坐到兔子身边

在两张森林画面之间插帧：写清角色、移动路径和最终位置。

```text
the chipmunk climbs down the tree to sit next to the rabbit
```

<details><summary>中文译文</summary>

```text
花栗鼠爬下树，坐到兔子旁边
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_advanced_controls.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 蝴蝶飞来停在花上

视频续写：只描述现有片段接下来发生什么（给一段红花视频续 7 秒）。

```text
a butterfly flies in and lands on the flower
```

<details><summary>中文译文</summary>

```text
一只蝴蝶飞进画面，落在花上
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_advanced_controls.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 两人边喝咖啡边聊天

用两张人物参考图保持两人形象一致，文字补上场景、动作和聊天话题。

```text
a woman and a man drinking a cup of coffee in a cafe, chatting about the new restaurant around the block
```

<details><summary>中文译文</summary>

```text
一位女士和一位男士在咖啡馆里喝咖啡，聊着附近新开的那家餐厅
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_reference_to_video.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 柯基跳上沙发看书

只用一张场景参考图锁定客厅，文字引入新角色和一连串动作。

```text
a Corgi walks around in a living room, then jumps on the couch and starts reading a book on the coffee table
```

<details><summary>中文译文</summary>

```text
一只柯基犬在客厅里走来走去，然后跳上沙发，开始看茶几上的一本书
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_reference_to_video.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 把插花花瓶放上餐桌

用商品参考图让花瓶在被人端进来、放下的过程中保持一致。

```text
a person walks in carrying a vase full of flowers and places the vase on a kitchen table
```

<details><summary>中文译文</summary>

```text
一个人捧着插满鲜花的花瓶走进来，把花瓶放在厨房的餐桌上
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_reference_to_video.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 女子推着蓝色行李箱穿过花田

把场景、商品、人物三类参考图合在一起，再用景别把它们框进同一画面。

```text
a wide shot of a woman wheeling a blue suitcase through a flower field
```

<details><summary>中文译文</summary>

```text
全景镜头：一位女士拖着蓝色行李箱穿过花田
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_reference_to_video.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 带机械猫头鹰的萨满肖像

高密度主体描写：皮肤、服装、道具和随身伙伴一起把角色定得非常具体。

```text
"A hyper-realistic, cinematic portrait of a wise, androgynous shaman of
indeterminate age. Their weathered skin is etched with intricate, bioluminescent
circuit-like tattoos that pulse with a soft, cyan light. They are draped in
ceremonial robes woven from dark moss and shimmering, metallic fiber-optic
threads. In one hand, they hold a gnarled wooden staff entwined with glowing
energy conduits and topped with a floating, crystalline artifact. Perched on
their shoulder is a small, mechanical owl with holographic wings and camera-lens
eyes that blink with a soft, red light. Their expression is serene and ancient,
eyes holding a deep, knowing look"
```

<details><summary>中文译文</summary>

```text
“一幅超写实、电影感的肖像：一位年龄难辨、雌雄莫辨的智慧萨满。饱经风霜的皮肤上蚀刻着繁复的、生物发光的电路状纹身，随柔和的青色光芒脉动。身披用深色苔藓和闪着微光的金属光纤丝线织成的仪式长袍。一只手握着一根盘结的木杖，杖身缠绕着发光的能量导管，顶端悬浮着一件水晶圣物。肩头栖着一只小巧的机械猫头鹰，长着全息翅膀，镜头般的眼睛闪着柔和的红光。神情宁静而古老，眼中是深邃、了然的目光”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#subject) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 戴手套的手取出藏在书脊里的芯片

按顺序写动作和情绪转折：小心切开、取出芯片，再由画外一声吱呀把平静变成警觉。

```text
"A gloved hand carefully slices open the spine of an ancient, leather-bound book
with a scalpel. The hand then delicately extracts a tiny, metallic data chip
hidden within the binding. The character's eyes, previously focused and calm,
widen in a flash of alarm as a floorboard creaks off-screen. They quickly palm
the chip, their head snapping up to scan the dimly lit room, their body tense
and listening for any other sound"
```

<details><summary>中文译文</summary>

```text
“一只戴着手套的手用手术刀小心地划开一本古老皮面书的书脊，随后轻巧地取出藏在装订里的一枚微小的金属数据芯片。角色原本专注而平静的双眼，在画面外地板吱呀一响时骤然睁大，闪过惊觉。他们迅速把芯片攥进手心，猛地抬头扫视昏暗的房间，身体紧绷，侧耳听着任何别的动静”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#action) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 巨型发光蘑菇的雨夜街道

一个场景搭出世界观：地点、光源、倒影，以及仅有的几种声音。

```text
"The scene is a rain-slicked, crumbling street in a forgotten city, shrouded in
perpetual twilight. Giant, bioluminescent mushrooms have sprouted from the
cracked asphalt, casting an eerie, pulsating green and purple glow onto the
decaying facades of skeletal skyscrapers. A gentle, constant rain creates
shimmering reflections in the puddles below, and the only sounds are the soft
patter of rain and a low, otherworldly hum from the glowing fungi"
```

<details><summary>中文译文</summary>

```text
“场景是一座被遗忘之城里被雨水浸得发亮、残破崩塌的街道，笼罩在永无止境的暮色中。巨大的发光蘑菇从开裂的沥青中冒出，在骨架般摩天楼的破败外墙上投下诡异、脉动的绿紫色光芒。绵绵细雨在下方的水洼里映出粼粼倒影，唯一的声音是轻柔的雨声，和发光菌群发出的低沉、异世界般的嗡鸣”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#scene-or-context) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 俯瞰树篱迷宫

开头先点明机位，再加一个跳色细节（红外套），让视线有落点。

```text
"A bird's-eye view of a vast, intricate maze made of high green hedges. A lone
figure in a red coat is visible, moving through the labyrinthine paths below"
```

<details><summary>中文译文</summary>

```text
“鸟瞰一座由高大绿篱组成的巨大而复杂的迷宫。一个身穿红色外套的孤独身影清晰可见，正沿着下方迷宫般的小径移动”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#camera-angles) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 缓慢推近古老罗盘

把变焦从起始构图写到结束构图，运镜就有明确的终点。

```text
"A slow, dramatic zoom in on a mysterious, ancient compass lying on a dusty map.
The camera starts wide, showing the map and a flickering candle, then smoothly
zooms in until the intricate, glowing symbols on the compass face fill the
entire frame"
```

<details><summary>中文译文</summary>

```text
“缓慢而富有戏剧性地推近一只躺在落满灰尘的地图上的神秘古老罗盘。镜头起初是全景，展现地图和一支摇曳的蜡烛，然后平稳推近，直到罗盘表面繁复发光的符号填满整个画面”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#camera-movements) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 从弹壳移焦到目击者

移焦写法：点明前景物体、后景人物，以及焦点转移的方向。

```text
"A medium shot of a detective's hand in the foreground, holding a single, spent
bullet casing. The camera then performs a slow rack focus, shifting from the
casing to reveal the anxious face of a witness in the background, now in sharp
focus"
```

<details><summary>中文译文</summary>

```text
“中景：前景中一位侦探的手，捏着一枚用过的弹壳。随后镜头缓慢移焦，焦点从弹壳转向背景中一位目击者焦虑的脸，使其清晰入焦”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#lens-and-optical-effects) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 城市天际线日夜延时

先声明机位固定，再列出随时间变化的东西：太阳、影子、城市灯火和车流。

```text
"A time-lapse of a bustling city skyline as day transitions to night. The camera
is static. Watch as the sun sets, casting long shadows, and the city lights
begin to twinkle on, with streaks of car headlights moving along the streets
below"
```

<details><summary>中文译文</summary>

```text
“繁忙城市天际线从白昼过渡到黑夜的延时摄影。镜头固定不动。看着太阳落下、投下长长的影子，城市灯火开始点点亮起，下方街道上车灯拉出一道道光带”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#temporal-elements) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 侦探审问冒汗的线人

两个角色的台词都写在冒号后，再点名仅有的环境声来营造紧张感。

```text
"A medium shot in a dimly lit interrogation room. The seasoned detective says:
Your story has holes. The nervous informant, sweating under a single bare bulb,
replies: I'm telling you everything I know. The only other sounds are the slow,
rhythmic ticking of a wall clock and the faint sound of rain against the window"
```

<details><summary>中文译文</summary>

```text
“昏暗审讯室里的中景。经验丰富的侦探说：你的说法漏洞百出。紧张的线人在一盏光秃秃的灯泡下直冒汗，答道：我知道的全告诉你了。除此之外，只有墙上时钟缓慢而有节奏的滴答声，和雨打在窗上的微弱声响”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#audio) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 原地跳切换装

跳切效果：写清哪些保持不变（背景、构图、光线），哪些每次切换都变。

```text
"A person sitting in the same position but wearing different outfits, with sharp
jump cuts between each outfit change. The background should stay static and the
person should reappear instantly in the new outfit, creating a fast-paced,
rhythmic jump cut effect. The lighting and framing should remain consistent to
emphasize the sudden changes"
```

<details><summary>中文译文</summary>

```text
“一个人坐在同一个位置，却穿着不同的服装，每次换装之间用利落的跳切。背景应保持静止，人物应瞬间换上新装重新出现，营造快节奏、有韵律的跳切效果。打光和构图应保持一致，以突出这些突然的变化”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#cinematic-terms) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 强风中的风格化橡树

配上负向提示词 urban background, man-made structures, dark, stormy, or threatening atmosphere：直接列出不想要的东西，不要写 no 或 don't。

```text
Generate a short, stylized animation of a large, solitary oak tree with leaves blowing vigorously in a strong wind. The tree should have a slightly exaggerated, whimsical form, with dynamic, flowing branches. The leaves should display a variety of autumn colors, swirling and dancing in the wind. The animation should feature a gentle, atmospheric soundtrack and use a warm, inviting color palette.
```

<details><summary>中文译文</summary>

```text
生成一段简短的风格化动画：一棵高大孤立的橡树，树叶在强风中剧烈翻飞。树形应略带夸张、童趣，枝条灵动飘逸。树叶应呈现丰富的秋色，在风中旋转起舞。动画应配以轻柔、有氛围感的配乐，采用温暖宜人的色调。
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#negative-prompts) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 历史学者在巴黎档案馆寻找线索

可复用的角色与声音描述：原样粘贴进每个场景提示词并使用同一个 seed（三场中的第 1 场）。

```text
"A medium shot, with the camera slowly dollying forward in a dimly lit, grand
Parisian archive. Dust motes dance in a single beam of light from a high window.
Clara, a historian in her early 30s, with observant, dark brown
eyes that hold a quiet intensity. She has chin-length, black hair styled in a
classic bob. She is dressed in a sophisticated, dark navy-blue
wool coat, with a silk scarf patterned with subtle gold and cream designs tied
around her neck. She stands before a large, ancient wooden table, carefully
turning the fragile, yellowed page of a massive, leather-bound book. Her
expression is one of deep concentration. In a voice that is crisp
and clear, with a thoughtful, analytical tone and a standard American
accent, Clara says: It has to be here"
```

<details><summary>中文译文</summary>

```text
“中景，镜头缓缓向前推进，身处一间光线昏暗、宏伟的巴黎档案馆。尘埃在高窗透下的一束光中飞舞。克拉拉，一位三十出头的历史学者，一双观察敏锐的深棕色眼睛带着沉静的力度。她留着下巴长度的黑发，剪成经典波波头。她穿着考究的深藏青色羊毛大衣，颈间系着一条带有淡雅金色与米色花纹的丝巾。她站在一张巨大的古老木桌前，小心地翻动一本厚重皮面书脆弱泛黄的书页。她的神情全神贯注。她用清脆清晰、带着思索与分析口吻的标准美式口音说道：它一定就在这里”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/best-practice#achieve-character-and-voice-consistency) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 无人机式升起展现辽阔风景

图生视频：首帧图（向日葵田前的蓝色皮卡）已经定好主体和风格，提示词只写运镜。

```text
"A sweeping drone-like aerial view starting from ground level and rising to
reveal the entire landscape in epic proportions"
```

<details><summary>中文译文</summary>

```text
“一段扫掠式的无人机视角航拍，从地面高度起步，不断升起，以史诗般的尺度展现整片风景”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/best-practice#direct-camera-movement) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 雨滴落在红玫瑰花瓣上

大特写刻意把画面收到极小：一滴水、一片花瓣，外加一个细小反应——花瓣轻颤。

```text
"An extreme close-up of a single, glistening drop of rain as it lands on the
petal of a vibrant red rose, causing the petal to tremble slightly"
```

<details><summary>中文译文</summary>

```text
“一滴晶莹的雨珠落在鲜艳红玫瑰花瓣上的大特写，花瓣随之轻轻颤动”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#camera-angles) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 夜晚咖啡馆里的女子与柔美散景

先点名浅景深，再写清哪里清晰、哪里化成散景。

```text
A cinematic close-up portrait of a woman sitting in a café at night, with a very
shallow depth of field. Her face is in sharp focus, while the city lights
outside the window behind her are transformed into soft, beautiful bokeh circles
```

<details><summary>中文译文</summary>

```text
一幅电影感近景肖像：一位女子夜晚坐在咖啡馆里，景深极浅。她的脸清晰锐利，身后窗外的城市灯火则化作柔和漂亮的散景光斑
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#lens-and-optical-effects) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 悬崖边的滑动变焦

不仅点名运镜效果，还写出观感：背景急速远离。

```text
vertigo effect (dolly zoom) on a character standing at the edge of a cliff, the background rushing away.
```

<details><summary>中文译文</summary>

```text
对站在悬崖边的角色使用眩晕效果（滑动变焦），背景急速远离。
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#lens-and-optical-effects) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 棕褐色调的 1920 年代街景

一句话定下年代质感：时代、色调、颗粒感和服装就够了。

```text
"A vintage 1920s street scene, sepia toned, film grain, with characters in
period attire"
```

<details><summary>中文译文</summary>

```text
“复古的 1920 年代街景，棕褐色调，胶片颗粒感，人物身着当时的服装”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#artistic-style) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 玫瑰花苞在镜头前缓缓绽放

锁定机位，只要渐进变化，并提醒变化要细微。

```text
"A close-up of a single red rose bud, its petals tightly closed. The camera
remains static as the flower slowly and gracefully unfurls over the course of
the shot, revealing its vibrant inner layers. The evolution is subtle, showing a
clear but gradual change"
```

<details><summary>中文译文</summary>

```text
“一朵花瓣紧闭的红玫瑰花苞特写。镜头保持静止，花苞在整个镜头过程中缓慢而优雅地绽开，露出鲜艳的内层花瓣。变化很细微，却能看出清晰、渐进的过程”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#temporal-elements) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 低角度拍摄的忧郁男子

官方把啰嗦想法改写后的推荐写法：两句话交代景别、主体、光线和情绪。

```text
Low-angle close-up shot of a man with a somber expression. The scene is dimly lit, conveying a melancholic mood
```

<details><summary>中文译文</summary>

```text
低角度近景拍摄一位神情忧郁的男子。场景光线昏暗，传达出伤感的情绪
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/best-practice#use-clear-and-specific-prompts) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 黑色电影雨夜穿行霓虹城市

短视频一次只写一个时刻：这是把侦探故事拆成三条提示词后的第 2 段。

```text
a car driving through a neon-lit city at night, with rain streaking across the windshield, in a film noir style
```

<details><summary>中文译文</summary>

```text
一辆汽车在夜晚穿行于霓虹闪烁的城市，雨水划过挡风玻璃，黑色电影风格
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/best-practice#focus-short-videos-on-a-single-scene) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 历史学者克拉拉站在黄昏的巴黎桥上

三场中的第 2 场：逐字重复角色与声音描述，只换地点、动作和台词。

```text
"A wide shot of the Pont des Arts in Paris at twilight, the sky a mix of deep
blue and soft orange. The lights of the city are beginning to twinkle on along
the Seine. Clara, a historian in her early 30s, with observant,
dark brown eyes that hold a quiet intensity. She has chin-length, black hair
styled in a classic bob. She is dressed in a sophisticated, dark
navy-blue wool coat, with a silk scarf patterned with subtle gold and cream
designs tied around her neck. She leans against the railing, looking out at the
water, a small, triumphant smile on her face. She pulls a folded, old map from
her coat pocket and looks down at it. In a voice that is crisp and
clear, with a thoughtful, analytical tone and a standard American
accent, Clara says: I knew it. The path starts from here"
```

<details><summary>中文译文</summary>

```text
“黄昏时分巴黎艺术桥的广角镜头，天空交织着深蓝与柔和的橙色。塞纳河沿岸的城市灯火正开始点点亮起。克拉拉，一位三十出头的历史学者，一双观察敏锐的深棕色眼睛带着沉静的力度。她留着下巴长度的黑发，剪成经典波波头。她穿着考究的深藏青色羊毛大衣，颈间系着一条带有淡雅金色与米色花纹的丝巾。她倚着栏杆望向水面，脸上带着一丝得意的浅笑。她从大衣口袋里掏出一张折起的旧地图，低头端详。她用清脆清晰、带着思索与分析口吻的标准美式口音说道：我就知道。路从这里开始”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/best-practice#achieve-character-and-voice-consistency) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

## 社区案例（47）

### 🚀 产品发布与广告

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Fujimoto_hina/status/2094644333882540334"><img src="https://pbs.twimg.com/amplify_video_thumb/2094644292270833664/img/kwce1ZBq_0-eQPIY?format=webp&amp;name=small" alt="土豆一路变成薯片的广告" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fujimoto_hina-540334&amp;lang=zh">土豆一路变成薯片的广告</a></b><br><sub>Veo 3.1 · @Fujimoto_hina · 🔖 241 · <a href="https://x.com/Fujimoto_hina/status/2094644333882540334">提示词 ↗</a></sub><br>土豆从朝阳下的泥土里蹦出来，半空中自己切片，最后变成一碗金黄薯片。这是 Veo 3.1 做的 10 秒广告片，帖子里附了按时间码写的 JSON 提示词。</td><td width="50%" valign="top"><a href="https://x.com/Fujimoto_hina/status/2107732918932328800"><img src="https://pbs.twimg.com/amplify_video_thumb/2107732874346778624/img/pr_vawTPmc1DqeoX?format=webp&amp;name=small" alt="微缩工匠围着巨型香蕉做冰淇淋" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fujimoto_hina-328800&amp;lang=zh">微缩工匠围着巨型香蕉做冰淇淋</a></b><br><sub>Veo 3.1 · @Fujimoto_hina · 🔖 42</sub><br>微缩景观风的美食广告：几厘米高的小工匠架梯子、拉绳索，在黑色岩石上处理一根巨型香蕉。一份 JSON 提示词让 Veo 3.1 生成这 10 秒。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Salmaaboukarr/status/1946929763030839573"><img src="https://pbs.twimg.com/amplify_video_thumb/1946929304631148544/img/DXl36UhsSdVGji9W?format=webp&amp;name=small" alt="透明行李箱灌满黄烟后变成黄色" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=salmaaboukarr-839573&amp;lang=zh">透明行李箱灌满黄烟后变成黄色</a></b><br><sub>Veo 3 · @Salmaaboukarr · 🔖 2.4k · <a href="https://x.com/Salmaaboukarr/status/1946929765232886097">提示词 ↗</a></sub><br>纯白棚拍、顶上一盏柔光灯，黄色烟雾在透明拉杆箱里翻涌，最后箱体变成实心的黄色，余烟向四周散开。这是作者用 Veo 3 做的产品广告测试，提示词放在帖子下面。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chillaikalan__-824452&amp;lang=zh">粉色磨砂盐罐和浆果逐件拼装成型</a></b><br><sub>Veo 3.1 · @ChillaiKalan__ · 🔖 550 · <a href="https://x.com/ChillaiKalan__/status/2029019321364824452">提示词 ↗</a></sub><br>机位固定不动，装粉色磨砂盐的玻璃罐、盖子、浆果、白花和绿叶依次进到红色背景的反光台面上，最后拼成完整的产品图。用 Nano Banana Pro 加 Veo 3.1 制作，原帖附分步提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Fujimoto_hina/status/2104102096882802907"><img src="https://pbs.twimg.com/amplify_video_thumb/2104102062703476736/img/5g4PeZF8g0hUfUfX?format=webp&amp;name=small" alt="红心火龙果变雪葩的微距广告" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fujimoto_hina-802907&amp;lang=zh">红心火龙果变雪葩的微距广告</a></b><br><sub>Veo 3.1 · @Fujimoto_hina · 🔖 72 · <a href="https://x.com/Fujimoto_hina/status/2104102096882802907">提示词 ↗</a></sub><br>十秒美食广告：红心火龙果切开、汁水飞溅，在冒着冷气的搅拌桶里凝成雪葩，最后挖起一球。原帖给出了完整的 JSON 提示词。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1zrjdzSERR/"><img src="https://i1.hdslb.com/bfs/archive/c2462525b82c0e088bc14c5d346bd0a7d974c472.jpg@640w.webp" alt="一支香水广告里的半生回忆" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1zrjdzserr&amp;lang=zh">一支香水广告里的半生回忆</a></b><br><sub>Veo 3 · @AI小玩家Tom · 🔖 885</sub><br>用一对恋人的回忆拍香水广告，在落叶里穿梭于学生时代和白头之年。作者说做了一天，Veo 3 花掉 125 美元。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Fujimoto_hina/status/2094803500488372359"><img src="https://pbs.twimg.com/amplify_video_thumb/2094803438379184128/img/YNSmgwsvvJgccIN6?format=webp&amp;name=small" alt="可可果一路变成巧克力的广告短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fujimoto_hina-372359&amp;lang=zh">可可果一路变成巧克力的广告短片</a></b><br><sub>Veo 3.1 · @Fujimoto_hina · 🔖 58 · <a href="https://x.com/Fujimoto_hina/status/2094803500488372359">提示词 ↗</a></sub><br>Veo 3.1 生成的 10 秒食品广告：从挂着雨珠的可可果，到漩涡里的可可豆和融化的巧克力，最后一只手拿起成品。</td><td width="50%" valign="top"><a href="https://x.com/Strength04_X/status/2008521548555235749"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2008521230706704384/pu/img/HG5m7h_bW0L0IwW_?format=webp&amp;name=small" alt="种子长成苹果树再变果汁盒" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=strength04_x-235749&amp;lang=zh">种子长成苹果树再变果汁盒</a></b><br><sub>Veo 3.1 · @Strength04_X · 🔖 16 · <a href="https://x.com/Strength04_X/status/2008521548555235749">提示词 ↗</a></sub><br>延时摄影式的广告创意：一粒种子生根，长成挂满果子的苹果树，最后定格为落果中间的一盒果汁。原帖给了完整 JSON 提示词，并把同一提示词的 Veo 3.1 和 Sora 2 Pro 结果放在一起。</td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Diesol/status/1980922041131028515"><img src="https://pbs.twimg.com/amplify_video_thumb/1980921278333685760/img/Tch2vadqzktnj-aG?format=webp&amp;name=small" alt="一张图长出的小机器人短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=diesol-028515&amp;lang=zh">一张图长出的小机器人短片</a></b><br><sub>Veo 3.1 · @Diesol · 🔖 1k</sub><br>动画短片《Bloom》讲一个小机器人的经历，近两分钟，全部从一张主角图长出来：作者用 Veo 3.1 配合 Scenebuilder 和插入功能续拍场景、添加新镜头。</td><td width="50%" valign="top"><a href="https://x.com/CoffeeVectors/status/1945508252659187884"><img src="https://pbs.twimg.com/amplify_video_thumb/1945508160883539968/img/sPs0_sLVseOIodgA?format=webp&amp;name=small" alt="青蛙船员边走边聊带你逛飞船" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=coffeevectors-187884&amp;lang=zh">青蛙船员边走边聊带你逛飞船</a></b><br><sub>Veo 3 · @CoffeeVectors · 🔖 804</sub><br>一只青蛙船员在灯光闪亮的飞船里边走边对镜头聊天。作者用 Midjourney 出图、Veo 3 生成三段视频，再在 Premiere Pro 里接成一段连续走位。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1QDjKz8Esc/"><img src="https://i1.hdslb.com/bfs/archive/f258091e9afa0db0f2fdce322e20dec26ee0d616.jpg@640w.webp" alt="熔岩、火星、战场上再来一次" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1qdjkz8esc&amp;lang=zh">熔岩、火星、战场上再来一次</a></b><br><sub>Veo 3 · @DiDi_OK · 🔖 501</sub><br>画面在熔岩荒原、火星和战场之间跳转，每个主角都决定从头再来。作者用 Veo 3 做的一次叙事尝试。</td><td width="50%" valign="top"><a href="https://x.com/ai_for_success/status/1966017715803664695"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1966017682337370112/pu/img/52s5clrgZB_mQ8QW?format=webp&amp;name=small" alt="用 JSON 分镜拍超跑开门点火" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ai_for_success-664695&amp;lang=zh">用 JSON 分镜拍超跑开门点火</a></b><br><sub>Veo 3 · @ai_for_success · 🔖 336 · <a href="https://x.com/ai_for_success/status/1966017715803664695">提示词 ↗</a></sub><br>男子走向白色超跑，车门向上掀起，他坐进去按下启动键，四个机位依次切换。用 Veo 3 图生视频完成，完整的结构化提示词就在帖子里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/azed_ai/status/1966509746107871273"><img src="https://pbs.twimg.com/amplify_video_thumb/1966509694790606848/img/42rMq1pIM3SPw3Rq?format=webp&amp;name=small" alt="霓虹高空公寓里隔空划出光波涟漪" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=azed_ai-871273&amp;lang=zh">霓虹高空公寓里隔空划出光波涟漪</a></b><br><sub>Veo 3 · @azed_ai · 🔖 249 · <a href="https://x.com/azed_ai/status/1966509746107871273">提示词 ↗</a></sub><br>身穿利落居家服的人在俯瞰赛博都市的玻璃公寓里隔空一点，光环层层扩散。帖子里公开了完整的 Veo 3 JSON 提示词。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV14zHBzdEBA/"><img src="https://i2.hdslb.com/bfs/archive/2f508be74e08b69926317930f04c2948c8249f61.jpg@640w.webp" alt="《黑屋》科幻短片追问现实真假" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv14zhbzdeba&amp;lang=zh">《黑屋》科幻短片追问现实真假</a></b><br><sub>Veo 3 · @DiDi_OK · 🔖 2.8k</sub><br>画面在写着 BLACKROOM 的卡片、演播室对谈和熔岩旁的防护服身影间切换，追问现实到底存不存在。改编自陈楸帆作品，用 Veo 3 为 AI 影像大赛制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=iamemily2050-589314&amp;lang=zh">黑衣女子托起一道金色光弧</a></b><br><sub>Veo 3 · @IamEmily2050 · 🔖 194 · <a href="https://x.com/IamEmily2050/status/1968877704876589314">提示词 ↗</a></sub><br>漆黑舞台上浮着微尘，身穿黑色长裙的女子把一道发光的新月弧托过头顶。用 Gemini 应用里的 Veo 3 Fast 跑 JSON 提示词生成。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1BRbPzAEER/"><img src="https://i0.hdslb.com/bfs/archive/67bebe85cfbebcecbb0f88bd8f690693f31fec08.jpg@640w.webp" alt="垓下残阵里的霸王别姬" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1brbpzaeer&amp;lang=zh">垓下残阵里的霸王别姬</a></b><br><sub>Veo 3 · @CyberWavee · 🔖 707</sub><br>重现项羽和虞姬的最后一夜，从垓下残局切到火光里的军帐。一个人用 Veo 3、Midjourney 和 Minimax 音频花三天做完。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1ybJ6zWE5J/"><img src="https://i0.hdslb.com/bfs/archive/49cfca3f8af86d04f0be3c4a1ecd6398e03a0737.jpg@640w.webp" alt="沙漠列车上的西部科幻枪手" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1ybj6zwe5j&amp;lang=zh">沙漠列车上的西部科幻枪手</a></b><br><sub>Veo 3 · @AI-Talk · 🔖 701</sub><br>红色荒漠列车上的一段西部科幻小故事。画面、声音和口型全由 Flow 里的 Veo 3 生成，大约花了两小时。</td><td width="50%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1uokcfm/perfect_code/"><img src="https://external-preview.redd.it/eXc3NGtsOWJwaWJoMfFqSFnfMsK0tUGBI7DPPDFVpl-_C9Bo0ZhVv_O1uLlA.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=cd1b7ada4f5b66df50dde08cc37b030fa51d895a" alt="照角色设定图拍的仿生人短剧" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=interestingheat866-1uokcfm&amp;lang=zh">照角色设定图拍的仿生人短剧</a></b><br><sub>Veo · u/Interesting-Heat-866 · ♥ 93</sub><br>三分多钟的仿生人科幻短片，角色和场景先在 ChatGPT 里画成设定图，再交给 Veo 生成。原帖记录了 Veo 在哪些地方不照设定图走。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1q9w0vh/my_first_cartoon_made_in_veo3/"><img src="https://external-preview.redd.it/MmJvaGJpb3U0cGNnMbJvGQqH7EEQrEhcGFEc9EhSBLlmHLF2ZJGxhJBnlIug.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=6cd9908da74254bc0c80aa58a2c523afd9c9be05" alt="摇滚手上拳台，单挑劫金库的壮汉" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=johnnysbacklinks-1q9w0vh&amp;lang=zh">摇滚手上拳台，单挑劫金库的壮汉</a></b><br><sub>Veo 3 · u/johnnysbacklinks · ♥ 46</sub><br>电视新闻里光头壮汉开皮卡拉走银行金库，漫画版 Eddie Van Halen 练拳上台迎战，最后靠弹吉他放倒对手、成了英雄。约两分半的漫画风短片，是作者用 Veo 3 做的第一部卡通。</td><td width="50%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1puvewj/the_planet_that_doesnt_let_go_veo_31/"><img src="https://external-preview.redd.it/aWYxbnkwejFmNzlnMdPZFYEPKWGAlnt2PMwcFkv25pz2zMcTGfMeasdaBjKV.png?format=pjpg&amp;auto=webp&amp;s=78d0d770110a197d065f436eb6de637617666e82" alt="复古驾驶舱里的宇航员与风暴海面" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rkascope-1puvewj&amp;lang=zh">复古驾驶舱里的宇航员与风暴海面</a></b><br><sub>Veo 3.1 · u/RKAScope · ♥ 28</sub><br>近四分钟的科幻短片：宇航员在布满仪表、磨损斑驳的驾驶舱里操作，外面是群山下灰浪翻滚的海面。用 Veo 3.1 生成，作者坦言画面不错，但故事没讲清楚。</td>
</tr>
</table>

[故事与短片全部：13 个案例 + 19 条官方示例 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=veo&c=story&lang=zh)

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/CoffeeVectors/status/1948082017070936509"><img src="https://pbs.twimg.com/amplify_video_thumb/1948081892420358144/img/PxmYb14A8ehQIgi4?format=webp&amp;name=small" alt="机械面甲层层打开露出人脸" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=coffeevectors-936509&amp;lang=zh">机械面甲层层打开露出人脸</a></b><br><sub>Veo 3 · @CoffeeVectors · 🔖 515 · <a href="https://x.com/CoffeeVectors/status/1948082017070936509">提示词 ↗</a></sub><br>用 Midjourney 出图，再让 Veo 3 动起来：精密金属面具分层滑开，露出底下的脸，最后化作华丽项饰。作者分享了主提示词和反向提示词。</td><td width="50%" valign="top"><a href="https://x.com/azed_ai/status/1969079543286939993"><img src="https://pbs.twimg.com/amplify_video_thumb/1969079489583071233/img/Mt68z8g9bYD5Npz_?format=webp&amp;name=small" alt="极光下的小队惊醒冰原巨兽" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=azed_ai-939993&amp;lang=zh">极光下的小队惊醒冰原巨兽</a></b><br><sub>Veo 3 · @azed_ai · 🔖 72 · <a href="https://x.com/azed_ai/status/1969079543286939993">提示词 ↗</a></sub><br>士兵穿过布满残骸的冰脊，发现巨兽盘踞在损毁的机甲运输车旁，红眼睁开后兽群猛冲，小队四散应战。用 Veo 3 在 Gemini 应用生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1t3e88q/the_dinosaur_i_made_using_veo3/"><img src="https://external-preview.redd.it/cDJmYWlrcXZwM3pnMfPiAa4u8h7oRfAx81ifqdQ2WHXxaxxi5-IEYUNV3E3f.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=9a9e1335d2fb7618b017911618e3f175d2b1abdc" alt="霸王龙撕扯雨林中的坠毁直升机" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gasdelicious5453-1t3e88q&amp;lang=zh">霸王龙撕扯雨林中的坠毁直升机</a></b><br><sub>Veo 3 · u/GasDelicious5453 · ♥ 42</sub><br>大雨中的丛林里，霸王龙踩踏撕咬一架起火坠毁的直升机，宽银幕画面，用 Veo 3 生成。</td><td width="50%" valign="top"><a href="https://x.com/heyglif/status/1947035392496238817"><img src="https://pbs.twimg.com/amplify_video_thumb/1947033507596775424/img/jCRRdHFBBcBGHMb8?format=webp&amp;name=small" alt="敲击燃烧键盘的双手微距" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=heyglif-238817&amp;lang=zh">敲击燃烧键盘的双手微距</a></b><br><sub>Veo 3 · @heyglif · 🔖 458 · <a href="https://x.com/heyglif/status/1947035392496238817">提示词 ↗</a></sub><br>沾满烟灰的双手在键盘上敲击，每按一下键帽就燃起、冒烟、再冷却成暗红。焦距、胶片颗粒、光线和动作全写进一份给 Veo 3 的 JSON 提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/1997700238828568730"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1997700182079574016/pu/img/3WgOmHUz5ujEFJiF?format=webp&amp;name=small" alt="八个模型同拍流星雨大逃亡" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-568730&amp;lang=zh">八个模型同拍流星雨大逃亡</a></b><br><sub>Veo 3.1 · @HBCoop_ · 🔖 322 · <a href="https://x.com/HBCoop_/status/1997700238828568730">提示词 ↗</a></sub><br>父女俩在郊区街道上狂奔，头顶流星划过。同一份分栏提示词分别跑 Veo 3.1、Sora 2 Pro、可灵 2.6、Ray3、Wan 2.5、Hailuo 2.3、LTX-2 Pro 和 Seedance Pro，各抽 4 次挑最好的，没声音的用 Mirelo 和 ElevenLabs 补音效。</td><td width="50%" valign="top"><a href="https://x.com/CharaspowerAI/status/1970163711185649943"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1970163682039431171/pu/img/vfmWcckcdBK4AvuV?format=webp&amp;name=small" alt="慌张蜜蜂狂飙穿过大学走廊" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=charaspowerai-649943&amp;lang=zh">慌张蜜蜂狂飙穿过大学走廊</a></b><br><sub>Veo 3 · @CharaspowerAI · 🔖 232 · <a href="https://x.com/CharaspowerAI/status/1970163711185649943">提示词 ↗</a></sub><br>镜头紧贴在一只大蜜蜂身后，它在学校走廊里狂飞，两旁学生在鱼眼镜头下糊成一片。提示词以 JSON 结构给出，在 Leonardo 平台上用 Veo 3 生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1xaJHzzE4K/"><img src="https://i2.hdslb.com/bfs/archive/54dbdbacda3e0bd2dbdc9289967f9ddab2190f9c.jpg@640w.webp" alt="黑色闪电席卷城市的灾难片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1xajhzze4k&amp;lang=zh">黑色闪电席卷城市的灾难片</a></b><br><sub>Veo 3 · @黑色闪电-第七区 · 🔖 388</sub><br>灾难短片：带电的黑色异物漫过城市，一家人守着电视看新闻。从画面到口型都由 Flow 里的 Veo 3 完成，约花四小时。</td><td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/1971230761173828065"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1971230737773805568/pu/img/olicNY9HCjE-UHiJ?format=webp&amp;name=small" alt="八个视频模型比拼山路飙车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-828065&amp;lang=zh">八个视频模型比拼山路飙车</a></b><br><sub>Wan 2.5 · @HBCoop_ · 🔖 466 · <a href="https://x.com/HBCoop_/status/1971230761173828065">提示词 ↗</a></sub><br>九宫格里是同一句第一视角飙车提示词跑出的摩托画面（Seedance 那格变成了跟拍视角），分别来自 Wan 2.5、可灵 2.5、Luma Ray3、Veo 3、Seedance Pro、Hailuo 02、Runway Gen-4 和 PixVerse 5，每个最多跑 4 次。提示词就印在画面正中。</td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/IamEmily2050/status/1940631726507938275"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1940631694110810113/pu/img/c67vr_F6Dgklap5a?format=webp&amp;name=small" alt="雪怪在森林里举自拍杆拍 Vlog" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=iamemily2050-938275&amp;lang=zh">雪怪在森林里举自拍杆拍 Vlog</a></b><br><sub>Veo 3 · @IamEmily2050 · 🔖 1.2k · <a href="https://x.com/IamEmily2050/status/1940631726507938275">提示词 ↗</a></sub><br>一只毛茸茸的白色雪怪穿着宽大 T 恤，举着自拍杆对镜头说个不停，最后一声尖叫。由 Veo 3 Fast 生成，提示词用 JSON 分别写清镜头、主体、场景和光线。</td><td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/1995206291120087487"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1995206269234274304/pu/img/xmokgYtF2Uylm73e?format=webp&amp;name=small" alt="霓虹房间里开播的游戏主播" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-087487&amp;lang=zh">霓虹房间里开播的游戏主播</a></b><br><sub>Veo 3.1 · @HBCoop_ · 🔖 314 · <a href="https://x.com/HBCoop_/status/1995206291120087487">提示词 ↗</a></sub><br>霓虹灯房间里，女主播握着手柄大笑、凑近镜头，旁边聊天框和在线人数一直在动。角色参考来自 Midjourney，经 Nano Banana Pro 出图，再用 Flow 里的 Veo 3.1 生成，提示词完整公开。</td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/xiaoying_eth/status/1982730004791251394"><img src="https://pbs.twimg.com/amplify_video_thumb/1982726234158084096/img/dJv01dmWZGIp_8Nq?format=webp&amp;name=small" alt="油画世界和街头采访样片集" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=xiaoying_eth-251394&amp;lang=zh">油画世界和街头采访样片集</a></b><br><sub>Veo 3.1 · @xiaoying_eth · 🔖 171 · <a href="https://x.com/xiaoying_eth/status/1982730004791251394">提示词 ↗</a></sub><br>一组 Veo 3.1 实测样片：星光油画海面里游泳的人、蓝色丛林里的豹子、中国街头采访。帖子串里附了 8 个例子的提示词。</td><td width="50%"></td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/servasyy_ai/status/2000155538680901952"><img src="https://pbs.twimg.com/amplify_video_thumb/2000154975859773440/img/9lpOoHRKu-9gaX4_?format=webp&amp;name=small" alt="古代旅人一路走到长安" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=servasyy_ai-901952&amp;lang=zh">古代旅人一路走到长安</a></b><br><sub>Veo 3 · @servasyy_ai · 🔖 58</sub><br>带英文字幕的丝路短片：从金字塔下的驼队出发，经过巴比伦空中花园和印度集市，最后抵达挂着灯笼的长安城门。画面先用 Nano Banana 出图，再让 Veo 3 做成几段动画拼起来，原图提示词有公开。</td><td width="50%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1qxteq0/kore/"><img src="https://external-preview.redd.it/bmoxa2dvOTVzeGhnMTpw-_PZi0s4P9hKLn7NokDht5nPScoDaID0GKVLZO-L.png?format=pjpg&amp;auto=webp&amp;s=2318608219ac404c0a7bfd390d249563b1b900b8" alt="戴面具的都市人一路舞进雨林" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ranaviv-1qxteq0&amp;lang=zh">戴面具的都市人一路舞进雨林</a></b><br><sub>Veo 3.1 · u/RanAviv · ♥ 28</sub><br>一群戴面具、插羽毛的都市角色，从复古客厅一路跳进堆着音箱、生着篝火的夜间雨林。作者先用自建的 AI Studio 工具加 Nano Banana Pro 逐帧做图改图，定稿后交给 Veo 3.1 生成动态，最后在 Premiere 剪辑。</td><td width="50%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1r4pf9w/testing_google_veos_consistency_1960s_fossestyle/"><img src="https://external-preview.redd.it/eGVvenBmeG1uaGpnMYx5L7rzV2Xr8fQlLduVSx5Ir3hOibRMbJdMJC7ku9k5.png?format=pjpg&amp;auto=webp&amp;s=950f1f3cf4d199fe6e335291f9d98753f0781abd" alt="六十年代餐厅里端着酒盘的高冷舞" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vegetablesky5543-1r4pf9w&amp;lang=zh">六十年代餐厅里端着酒盘的高冷舞</a></b><br><sub>Veo · u/Vegetable-Sky5543 · ♥ 27</sub><br>复古的曼哈顿餐厅里，抽烟的西装男和穿芥末黄短裙的女服务生摆出僵硬又有棱角的舞姿，她手里那盘酒始终端得稳稳的。作者用 Veo 测试角色和道具能不能保持一致。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1r4jfgg/testing_veo_3_consistency_with_rapid_dance/"><img src="https://external-preview.redd.it/dmExcTdkN3NkZ2pnMT_BLOtE65wSaS43Wb9UiiMtlbewPyy3BgH0Ad9vMTzu.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=038357c54696dae44adf58cd3569c4fb7fc69a77" alt="逆光下的白衣啦啦队齐舞" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vegetablesky5543-1r4jfgg&amp;lang=zh">逆光下的白衣啦啦队齐舞</a></b><br><sub>Veo 3 · u/Vegetable-Sky5543 · ♥ 51 · <a href="https://www.reddit.com/r/VEO3/comments/1r4jfgg/testing_veo_3_consistency_with_rapid_dance/">提示词 ↗</a></sub><br>一群白衣舞者在雾气逆光里快速齐舞变队形，用来测试 Veo 3 在剧烈动作下能否保持人物一致。原帖给了一句话提示词，配乐来自 Suno。</td><td width="50%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/venturetwins/status/1992725268855968071"><img src="https://pbs.twimg.com/amplify_video_thumb/1992725046331371520/img/KBidKuGzUdxRcQFo?format=webp&amp;name=small" alt="首尾帧做出室内改造延时" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=venturetwins-968071&amp;lang=zh">首尾帧做出室内改造延时</a></b><br><sub>Veo 3.1 · @venturetwins · 🔖 1.8k</sub><br>快放画面里，工人一点点在空房间里搭起树屋阁楼等新布置。先用 Nano Banana Pro 在空房照片上画出成品，再把前后两张图交给 Veo 3.1 当首尾帧，补出施工过程。</td><td width="50%" valign="top"><a href="https://x.com/MayorKingAI/status/1940545714393940344"><img src="https://pbs.twimg.com/amplify_video_thumb/1940545661172371456/img/if5_qOh7ZtKPBP6c?format=webp&amp;name=small" alt="一镜从小吃摊穿进热闹街机厅" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mayorkingai-940344&amp;lang=zh">一镜从小吃摊穿进热闹街机厅</a></b><br><sub>Veo 3 · @MayorKingAI · 🔖 929 · <a href="https://x.com/MayorKingAI/status/1940545726775546277">提示词 ↗</a></sub><br>8 秒一镜到底，镜头从热气腾腾的夜市小摊一路冲进街机厅，途中经过一个唱歌的女孩。用 Veo 3 Fast 生成，提示词在回复里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1BHe8zJE81/"><img src="https://i2.hdslb.com/bfs/archive/4998dc6e8472d561c2e6130e894b9eeeea493ff4.jpg@640w.webp" alt="从老酒楼到原始部落的幻想饭局" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1bhe8zje81&amp;lang=zh">从老酒楼到原始部落的幻想饭局</a></b><br><sub>Veo 3 · @Delevin2002的创意工坊 · 🔖 1.6k</sub><br>一幕换一个世界开饭：中式老酒楼、冒火的机器人工坊、部落营地的烤肉。用 Veo 3 制作。</td><td width="50%" valign="top"><a href="https://x.com/KanaWorks_AI/status/1968937683415408677"><img src="https://pbs.twimg.com/amplify_video_thumb/1968935212735414273/img/lNXUMJxK8ywjqEEC?format=webp&amp;name=small" alt="六个模型同画星空天马群" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kanaworks_ai-408677&amp;lang=zh">六个模型同画星空天马群</a></b><br><sub>Luma Ray 3 · @KanaWorks_AI · 🔖 37 · <a href="https://x.com/KanaWorks_AI/status/1968937683415408677">提示词 ↗</a></sub><br>白色天马群踏着发光的海面冲向星空，分别由 Ray3、可灵 2.1、Hailuo 02、Veo 3、Runway Gen-4 和 Seedance Pro 1 用同一提示词、同一首帧生成，各跑 5 次只放最好的一条。</td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://www.reddit.com/r/VEO3/comments/1tvscbc/nano_banana_pro_veo_31_is_a_ridiculously_good/"><img src="https://external-preview.redd.it/bmFtem04MGUzMzVoMYJyBBLfqx7fn2RBn9AWUxJtR9-ZxTAYob00bKwZzx36.png?width=320&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=88b569aea81380c6beac4b24bd38d31816971883" alt="一张设定图生出的面甲战士" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=wazirai-1tvscbc&amp;lang=zh">一张设定图生出的面甲战士</a></b><br><sub>Veo 3.1 · u/Wazir-AI · ♥ 45</sub><br>戴头盔、面甲像骷髅的战士立在寒雾中。视频把每一步摆在一起：三视图角色设定、首帧尾帧，最后是 Veo 3.1 的成片。</td><td width="50%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/GeminiApp/status/1978573611293446333"><img src="https://pbs.twimg.com/amplify_video_thumb/1978571541538656256/img/W22ESD8frQw9BAKY?format=webp&amp;name=small" alt="黑熊骑山地车穿越松林" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=geminiapp-446333&amp;lang=zh">黑熊骑山地车穿越松林</a></b><br><sub>Veo 3.1 · @GeminiApp · 🔖 384 · <a href="https://x.com/GeminiApp/status/1978573620508303677">提示词 ↗</a></sub><br>黑熊骑着山地车沿金色松林小道冲下来，镜头追拍又切到近景。Gemini 官方在帖子串里拆解提示词，示范怎么在 Veo 3.1 提示词里补细节和运镜。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1QFeRz6EGC/"><img src="https://i0.hdslb.com/bfs/archive/537942b5ed28d795d4c153fe8666b35618251d22.jpg@640w.webp" alt="用食材做成的瓶子和杯子倒饮料" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1qferz6egc&amp;lang=zh">用食材做成的瓶子和杯子倒饮料</a></b><br><sub>Veo 3 · @Delevin2002的创意工坊 · 🔖 319</sub><br>解压倒饮料：瓶子和杯子都用饮料原料捏成，苦瓜、夹心饼干、仙人掌轮番登场。用 Veo 3 制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/IamEmily2050/status/1941717275628724371"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1941717257475751936/pu/img/q9d0JOMsOf7cLESe?format=webp&amp;name=small" alt="女生眨眼比爪爪，像素小人跟着学" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=iamemily2050-724371&amp;lang=zh">女生眨眼比爪爪，像素小人跟着学</a></b><br><sub>Veo 3 · @IamEmily2050 · 🔖 289 · <a href="https://x.com/IamEmily2050/status/1941717275628724371">提示词 ↗</a></sub><br>穿白衬衫黑领带的女生比出爪爪手势并眨眼，角落冒出红脸蛋的像素小家伙跟着模仿。用 Veo 3 Fast 按 JSON 提示词生成，台词和音效都写在里面。</td><td width="50%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/MartinNebelong/status/1945128949438197784"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1945128597372432384/pu/img/b8oBAiuvTzgTXO6T?format=webp&amp;name=small" alt="一张速写跳进各种新场景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=martinnebelong-197784&amp;lang=zh">一张速写跳进各种新场景</a></b><br><sub>Veo 3 · @MartinNebelong · 🔖 1.5k</sub><br>三个人物的随手速写，一会儿变成舞台灯光下的真人，一会儿上了时代广场大屏。作者用 Veo 3 图生视频，套一个简短模板让画面第一帧就切到新场景，速写人物仍是主角。</td><td width="50%" valign="top"><a href="https://x.com/venturetwins/status/1948771505783144641"><img src="https://pbs.twimg.com/amplify_video_thumb/1948770476287041536/img/oWGQXBa20mIFIJp4?format=webp&amp;name=small" alt="首帧写好指令，黑豹和小黑猫照着演" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=venturetwins-144641&amp;lang=zh">首帧写好指令，黑豹和小黑猫照着演</a></b><br><sub>Veo 3 · @venturetwins · 🔖 2.1k · <a href="https://x.com/venturetwins/status/1948771505783144641">提示词 ↗</a></sub><br>门铃摄像头视角的夜间门廊上，一只小黑猫跑来跳到黑豹背上，两只一起离开，全照着写在首帧上的步骤走。文字提示词只让 Veo 3 马上擦掉那些字，再按顺序执行。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/songguoxiansen/status/1983460352248422535"><img src="https://pbs.twimg.com/amplify_video_thumb/1983460218739851264/img/HMwnJbji7ASiu5BO?format=webp&amp;name=small" alt="一张三联图拆成三个汽车镜头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=songguoxiansen-422535&amp;lang=zh">一张三联图拆成三个汽车镜头</a></b><br><sub>Veo 3.1 · @songguoxiansen · 🔖 48 · <a href="https://x.com/songguoxiansen/status/1983460352248422535">提示词 ↗</a></sub><br>上中下三联图（后视镜里的脸、倚着黑色野马的男子、车尾）被 Veo 3.1 拆成几段两三秒的镜头，总长 8 秒。帖子附简短提示词，开头那帧拼图后期剪掉即可。</td><td width="50%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
