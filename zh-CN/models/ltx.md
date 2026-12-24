# LTX

[← 全部模型](../../README.zh-CN.md) · [English](../../models/ltx.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=ltx&lang=zh)

> 开源权重模型，画面和声音一起生成，文字、图片、音频、视频都能当输入。另有一套做画面修改、配音和 HDR 的控制插件。

| | |
|---|---|
| **最新版本** | 2.5 |
| **发布时间** | 2026-08-11 |
| **状态** | 可用 |
| **厂商** | Lightricks |
| **哪里能用** | Hugging Face 申请下载权重（显存 32GB 起）、LTX API、ComfyUI |
| **价格** | 年营收 1000 万美元以下可免费用权重；API 每秒 0.09-0.39 美元 |
| **单条时长** | 6-20 秒（API） |
| **分辨率** | 720p 到 4K |
| **声音** | 对白、音乐、环境声 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

只有 Fast 档在 720p/1080p、24-25 帧时能出 20 秒，Pro 档最长 10 秒。

## LTX 提示词怎么写

**公式**

```text
[地点]里的[主体及可见细节]，[景别和画风]。
[光线、色调和质感]。
[主体]先[第一个动作]，接着[下一个动作]，[用身体反应表现情绪]。
镜头[怎么动、什么时候动]，最后停在[画面内容]。
[环境声或音乐]。[说话人]用[语言或口音]说：“[台词]”。
```

**要这样写**

- 写成连贯的一段话，4 到 8 句（英文用现在时）。
- 情绪用身体动作表现：咬紧下巴、慢慢呼气。
- 台词放进引号，注明语言或口音；停顿写成具体动作。
- 多镜头控制在 2 到 4 个，写明怎么切，每次重新点明人物。
- 交代切镜时声音怎么延续。

**别这样写**

- 别套用其他模型的标签写法。
- 别指望画面里的文字能写对。
- 别要混乱剧烈的物理运动，容易出怪画面。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**单个连续镜头：动作按顺序写，情绪靠呼气和笑来表现，声音和台词放最后。**

```text
Close shot of an old potter at a spinning wheel in a sunlit workshop, clay dust hanging in the window light. Her wet thumbs press into the centre of the clay and a bowl opens, its walls rising slowly between her hands. She stops the wheel, tilts her head, lets out a long breath and smiles. The camera drifts in from the side and settles on the rim of the bowl and her muddy fingers. We hear the wheel slow to a stop and sparrows outside; she says quietly in English with a soft Irish accent, "There you are."
```

**三个镜头，写明硬切；切过去时重新点明人物，声音一直延续。**

```text
Wide shot of a night laundromat, cold fluorescent light on pale green tiles. A young man in a green hoodie sits on a plastic chair, watching a washer tumble. Hard cut to a close-up of the same young man in the green hoodie as the machine stops; he frowns and leans forward. "Come on," he mutters. Hard cut to the washer door swinging open: one red sock lies on top of a pile of pink shirts. The hum of the dryers carries on across every cut, then a single beep.
```

[官方提示指南 ↗](https://docs.ltx.io/api-documentation/implementation-guides/prompting-guide) · [LTX ↗](https://ltx.io/model/ltx-2-5)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 驴子踩冲浪板从熔岩滑到冰湖

为首尾帧插值而写：点明起点世界、终点世界，以及两者之间要平滑过渡。

```text
A donkey gracefully rides a surfboard, going from a fiery volcanic wave to a frozen, icy landscape. Initially, the dark brown donkey stands on a surfboard amidst a wave of lava, the intense orange flames illuminating its silhouette. The camera maintains a medium shot, slightly angled, capturing the donkey's determined expression. The scene shifts smoothly to a wide shot of the donkey on the same surfboard, now gliding across a frozen lake with scattered ice floes and snow-covered rocks. The lighting changes to a bright, clear winter day. The donkey's expression remains calm; its movement is smooth and controlled. The video is computer-generated imagery.
```

<details><summary>中文译文</summary>

```text
一头驴优雅地踩着冲浪板，从炽热的火山巨浪滑进冰天雪地。开始时，深棕色的驴站在熔岩浪中的冲浪板上，浓烈的橙色火焰映出它的轮廓。镜头保持略带角度的中景，捕捉驴子坚定的表情。画面平滑过渡到远景：同一头驴仍踩着那块冲浪板，如今滑过漂着碎冰、岸边是积雪岩石的冰湖。光线变成明亮晴朗的冬日。驴子表情依旧平静，动作流畅而稳健。画面为电脑生成影像。
```

</details>

<sub>[ComfyUI-LTXVideo example workflows](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/08f892eace7a20ea441440f320dfa92f6d2abf5f/example_workflows/low_level/ltxvideo-frame-interpolation.json#L1087) · [Apache-2.0](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/08f892eace7a20ea441440f320dfa92f6d2abf5f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 黑猩猩走路、吃东西、躺下

长视频分段提示：用 | 分开三个短动作，让同一主体依次完成。

```text
a chimpanzee walks in the jungle |
a chimpanzee stops and eats a snack |
a chimpanzee lays on the ground
```

<details><summary>中文译文</summary>

```text
一只黑猩猩在丛林里走 |
一只黑猩猩停下来吃零食 |
一只黑猩猩躺在地上
```

</details>

<sub>[ComfyUI-LTXVideo example workflows](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/08f892eace7a20ea441440f320dfa92f6d2abf5f/example_workflows/ltxv-13b-i2v-long-multi-prompt.json#L2845) · [Apache-2.0](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/08f892eace7a20ea441440f320dfa92f6d2abf5f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 雪地里呼出白气的红狐

图生视频提示词补上静图里看不出的感官细节：呼出的白气、雪的静默、冰下的水声。

```text
A red fox moving gracefully, its russet coat vibrant against the white landscape, leaving perfect star-shaped prints behind as steam rises from its breath in the crisp winter air. The scene is wrapped in snow-muffled silence, broken only by the gentle murmur of water still flowing beneath the ice.
```

<details><summary>中文译文</summary>

```text
一只红狐优雅地走动，赤褐色的皮毛在白色大地上格外鲜艳，身后留下完美的星形脚印，呼出的气息在清冽的冬日空气里升腾成白雾。整个场景被积雪吸去了声音，只剩冰面下流水的轻声低语。
```

</details>

<sub>[ComfyUI-LTXVideo example workflows](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/08f892eace7a20ea441440f320dfa92f6d2abf5f/example_workflows/low_level/ltxvideo-i2v-distilled.json#L327) · [Apache-2.0](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/08f892eace7a20ea441440f320dfa92f6d2abf5f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 大猩猩走进来给了个拥抱

图生视频可以只写新增内容：一句话引入新角色，并说清它对画面里的人做什么。

```text
gorilla enters the scene and hugs the man
```

<details><summary>中文译文</summary>

```text
一只大猩猩走进画面，拥抱了那个男人
```

</details>

<sub>[ComfyUI-LTXVideo example workflows](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/08f892eace7a20ea441440f320dfa92f6d2abf5f/example_workflows/13b-distilled/ltxv-13b-dist-i2v-base.json#L1146) · [Apache-2.0](https://github.com/Lightricks/ComfyUI-LTXVideo/blob/08f892eace7a20ea441440f320dfa92f6d2abf5f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 宇航员在月球上破壳而出

低重力扬尘、前景与星空的视差、缓慢推镜都写清楚，超现实题材也有电影质感。

```text
An astronaut hatches from a fragile egg on the surface of the Moon, the shell cracking and peeling apart in gentle low-gravity motion. Fine lunar dust lifts and drifts outward with each movement, floating in slow arcs before settling back onto the ground. The astronaut pushes free in a deliberate, weightless motion, small fragments of the egg tumbling and spinning through the air. In the background, the deep darkness of space subtly shifts as stars glide with the camera's movement, emphasizing vast depth and scale. The camera performs a smooth, cinematic slow push-in, with natural parallax between the foreground dust, the astronaut, and the distant starfield. Ultra-realistic detail, physically accurate low-gravity motion, cinematic lighting, and a breath-taking, movie-like shot.
```

<details><summary>中文译文</summary>

```text
月球表面，一名宇航员从一枚易碎的蛋中破壳而出，蛋壳在低重力下缓缓裂开、剥落。每个动作都扬起细细的月尘，向外飘散，划出缓慢的弧线后落回地面。宇航员以从容的失重动作挣脱出来，细小的蛋壳碎片在空中翻滚旋转。背景里，随着镜头移动，深邃的太空微微变化，星星随之滑动，凸显出辽阔的纵深与尺度。镜头做一个平滑的电影感慢推，前景的尘埃、宇航员和远处星野之间有自然的视差。超写实细节、符合物理的低重力运动、电影级布光，如大片般令人屏息的一镜。
```

</details>

<sub>[Hugging Face Diffusers LTX-2 docs](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/docs/source/en/api/pipelines/ltx2.md?plain=1#L390) · [Apache-2.0](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 晴天公路切到雪中山路

用 “And then the camera switch to” 串起两段描述，直白地要求片中切换场景。

```text
The video depicts a long, straight highway stretching into the distance, flanked by metal guardrails. The road is divided into multiple lanes, with a few vehicles visible in the far distance. The surrounding landscape features dry, grassy fields on one side and rolling hills on the other. The sky is mostly clear with a few scattered clouds, suggesting a bright, sunny day. And then the camera switch to a winding mountain road covered in snow, with a single vehicle traveling along it. The road is flanked by steep, rocky cliffs and sparse vegetation. The landscape is characterized by rugged terrain and a river visible in the distance. The scene captures the solitude and beauty of a winter drive through a mountainous region.
```

<details><summary>中文译文</summary>

```text
画面是一条笔直的长公路伸向远方，两侧是金属护栏。路面分为多条车道，远处能看到几辆车。周围的地貌，一侧是干燥的草地，另一侧是起伏的丘陵。天空基本晴朗，飘着几朵云，看得出是个阳光明媚的日子。然后镜头切换到一条被雪覆盖的蜿蜒山路，只有一辆车在行驶。道路两侧是陡峭的岩壁和稀疏的植被。地形崎岖，远处能看到一条河。画面呈现出冬日穿行山区的孤寂与壮美。
```

</details>

<sub>[Hugging Face Diffusers LTX-2 docs](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/docs/source/en/api/pipelines/ltx2.md?plain=1#L314) · [Apache-2.0](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 夜里离开停着的车，上台阶敲门

先用一句话概括，再用分号按顺序写出每个动作节拍，最后交代镜头停在哪里。

```text
A woman walks away from a white Jeep parked on a city street at night, then ascends a staircase and knocks on a door. The woman, wearing a dark jacket and jeans, walks away from the Jeep parked on the left side of the street, her back to the camera; she walks at a steady pace, her arms swinging slightly by her sides; the street is dimly lit, with streetlights casting pools of light on the wet pavement; a man in a dark jacket and jeans walks past the Jeep in the opposite direction; the camera follows the woman from behind as she walks up a set of stairs towards a building with a green door; she reaches the top of the stairs and turns left, continuing to walk towards the building; she reaches the door and knocks on it with her right hand; the camera remains stationary, focused on the doorway; the scene is captured in real-life footage.
```

<details><summary>中文译文</summary>

```text
夜里，一名女子从停在城市街道上的一辆白色吉普车旁走开，随后走上楼梯去敲门。她穿深色外套和牛仔裤，背对镜头，从停在街道左侧的吉普车旁走开；她步速平稳，双臂在身侧微微摆动；街道光线昏暗，路灯在湿漉漉的路面上投下一团团光晕；一名穿深色外套和牛仔裤的男子朝相反方向从吉普车旁走过；镜头从身后跟着她走上一段台阶，走向一栋绿色大门的建筑；她走到台阶顶端向左转，继续朝建筑走去；她来到门前，用右手敲门；镜头静止不动，对着门口；画面为实拍影像。
```

</details>

<sub>[LTX-Video repository README](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/README.md?plain=1#L35) · [Apache-2.0](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 老式转盘电话前的黯然通话

靠具体道具和双手传情绪（哪只手拿听筒、酒杯、戒指），房间只用一个画外光源。

```text
A man in a dimly lit room talks on a vintage telephone, hangs up, and looks down with a sad expression. He holds the black rotary phone to his right ear with his right hand, his left hand holding a rocks glass with amber liquid. He wears a brown suit jacket over a white shirt, and a gold ring on his left ring finger. His short hair is neatly combed, and he has light skin with visible wrinkles around his eyes. The camera remains stationary, focused on his face and upper body. The room is dark, lit only by a warm light source off-screen to the left, casting shadows on the wall behind him. The scene appears to be from a movie.
```

<details><summary>中文译文</summary>

```text
昏暗房间里，一名男子用老式电话通话，挂断后神情悲伤地低下头。他右手把黑色转盘电话听筒贴在右耳边，左手端着一只盛着琥珀色液体的威士忌杯。他身穿棕色西装外套和白衬衫，左手无名指戴着一枚金戒指。短发梳得整齐，肤色较浅，眼角有明显的皱纹。镜头静止，对准他的面部和上半身。房间很暗，只有画面左侧画外的一盏暖光照明，在他身后的墙上投下阴影。这一幕像是出自一部电影。
```

</details>

<sub>[LTX-Video repository README](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/README.md?plain=1#L36) · [Apache-2.0](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 狱警打开牢门露出桌边两人

一个固定镜头里调度三个人：逐一给出服装、位置和朝向，连机位都写准。

```text
A prison guard unlocks and opens a cell door to reveal a young man sitting at a table with a woman. The guard, wearing a dark blue uniform with a badge on his left chest, unlocks the cell door with a key held in his right hand and pulls it open; he has short brown hair, light skin, and a neutral expression. The young man, wearing a black and white striped shirt, sits at a table covered with a white tablecloth, facing the woman; he has short brown hair, light skin, and a neutral expression. The woman, wearing a dark blue shirt, sits opposite the young man, her face turned towards him; she has short blonde hair and light skin. The camera remains stationary, capturing the scene from a medium distance, positioned slightly to the right of the guard. The room is dimly lit, with a single light fixture illuminating the table and the two figures. The walls are made of large, grey concrete blocks, and a metal door is visible in the background. The scene is captured in real-life footage.
```

<details><summary>中文译文</summary>

```text
一名狱警开锁打开牢门，露出坐在桌边的一名年轻男子和一名女子。狱警身穿深蓝色制服，左胸佩戴徽章，右手拿钥匙开锁，把牢门拉开；他留着棕色短发，肤色较浅，表情平静。年轻男子身穿黑白条纹衬衫，坐在铺着白色桌布的桌边，面朝女子；他留着棕色短发，肤色较浅，表情平静。女子身穿深蓝色衬衫，坐在年轻男子对面，脸朝着他；她留着金色短发，肤色较浅。镜头静止，从中景距离拍摄，位置略偏狱警右侧。房间光线昏暗，只有一盏灯照亮桌子和两个人。墙壁由大块灰色混凝土砌成，背景中能看到一扇金属门。画面为实拍影像。
```

</details>

<sub>[LTX-Video repository README](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/README.md?plain=1#L36) · [Apache-2.0](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 边走边说，随后切到门口大喊

在一条提示词里要求切镜：先跟拍第一个人，再切到第二个人的特写。

```text
A woman with short brown hair, wearing a maroon sleeveless top and a silver necklace, walks through a room while talking, then a woman with pink hair and a white shirt appears in the doorway and yells. The first woman walks from left to right, her expression serious; she has light skin and her eyebrows are slightly furrowed. The second woman stands in the doorway, her mouth open in a yell; she has light skin and her eyes are wide. The room is dimly lit, with a bookshelf visible in the background. The camera follows the first woman as she walks, then cuts to a close-up of the second woman's face. The scene is captured in real-life footage.
```

<details><summary>中文译文</summary>

```text
一名棕色短发的女子穿着栗色无袖上衣、戴着银项链，一边说话一边穿过房间，接着一名粉色头发、穿白衬衫的女子出现在门口大喊。第一个女子从左走到右，表情严肃；她肤色较浅，眉头微蹙。第二个女子站在门口，张嘴大喊；她肤色较浅，眼睛睁得很大。房间光线昏暗，背景里能看到一个书架。镜头跟随第一个女子走动，然后切到第二个女子脸部的特写。画面为实拍影像。
```

</details>

<sub>[LTX-Video repository README](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/README.md?plain=1#L38) · [Apache-2.0](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 两名警察走进昏暗房间

写明进门先后、略低的固定机位和低调布光，气氛一开始就定住。

```text
Two police officers in dark blue uniforms and matching hats enter a dimly lit room through a doorway on the left side of the frame. The first officer, with short brown hair and a mustache, steps inside first, followed by his partner, who has a shaved head and a goatee. Both officers have serious expressions and maintain a steady pace as they move deeper into the room. The camera remains stationary, capturing them from a slightly low angle as they enter. The room has exposed brick walls and a corrugated metal ceiling, with a barred window visible in the background. The lighting is low-key, casting shadows on the officers' faces and emphasizing the grim atmosphere. The scene appears to be from a film or television show.
```

<details><summary>中文译文</summary>

```text
两名身穿深蓝色制服、头戴配套帽子的警察，从画面左侧的门口走进一间昏暗的房间。第一个警察留着棕色短发和小胡子，先走进来，后面跟着他的搭档，剃着光头、留着山羊胡。两人表情严肃，迈着稳定的步子往房间深处走。镜头静止，从略低的角度拍他们进门。房间是裸露的砖墙和波纹铁皮天花板，背景里有一扇装着铁栏的窗户。低调布光，警察脸上投下阴影，强化了肃杀的气氛。这一幕像是出自电影或电视剧。
```

</details>

<sub>[LTX-Video repository README](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/README.md?plain=1#L38) · [Apache-2.0](https://github.com/Lightricks/LTX-Video/blob/07a483104cd7c1b037aa657da6f454f5c03ce855/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 对镜头夸“最好用的工具”

先描述画面，再按顺序写声音和台词，连两句话之间的吸鼻声都写上。

```text
A medium close-up shot features a Caucasian man with a beard, wearing a green and white baseball cap without any letters on the front, and a light blue shirt over a white t-shirt. He is positioned in the center of the frame, looking intently directly at the camera, his eyes focused on camera. His facial expression is one of deep concentration, with his brow slightly raised. As he looks straight at the camera, a quick sniff sound is heard, and then he speaks with a deep male voice and a satisfied tone, saying, 'I think it's so good.' The camera remains static throughout, maintaining a shallow depth of field, which keeps the man in sharp focus while the background is softly blurred, showing a beige wall behind him. After a brief pause, another short, audible sniff is heard. The man then continues to speak, his voice maintaining the same quality, as he states, 'So good. So good.' He elaborates further, emphasizing his point with a final statement, 'This got to be, it's got to be the best tool I've ever seen.'
```

<details><summary>中文译文</summary>

```text
中近景：一个留胡子的白人男子，戴一顶正面没有任何字样的绿白相间棒球帽，白 T 恤外面套一件浅蓝衬衫。他位于画面中央，专注地直视镜头，眼睛盯着镜头。神情非常专注，眉毛微微挑起。他直视镜头时，传来一声很快的吸鼻声，然后他用低沉的男声、满意的语气说：'I think it's so good.' 全程镜头固定，浅景深，人物清晰、背景柔和虚化，身后能看到一面米色墙。停顿片刻后又传来一声短促清楚的吸鼻声。接着他用同样的声音继续说：'So good. So good.' 他进一步强调，最后说：'This got to be, it's got to be the best tool I've ever seen.'
```

</details>

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/README.md?plain=1#L59) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · 提示词原样取自 README 和 LTX-2 训练器的示例配置（YAML 折行已合并）。© Lightricks，Apache-2.0，这是代码仓库的许可证；模型权重另有许可证。</sub>

### 在家办公的书桌一角

先写动作，再写光线，最后单独一句把所有声音列出来。

```text
A woman with long brown hair sits at a wooden desk in a cozy home office, typing on a laptop while occasionally glancing at notes beside her. Soft natural light streams through a large window, casting warm shadows across the room. She pauses to take a sip from a ceramic mug, then continues working with focused concentration. The audio captures the gentle clicking of keyboard keys, the soft rustle of papers, and ambient room tone with occasional distant bird chirps from outside.
```

<details><summary>中文译文</summary>

```text
一位棕色长发的女子坐在温馨家庭办公室的木书桌前，敲着笔记本电脑，偶尔瞄一眼旁边的笔记。柔和的自然光从大窗户照进来，在房间里投下暖色的影子。她停下来端起陶瓷马克杯喝了一口，然后继续专心工作。声音里有轻轻的键盘敲击声、纸张的沙沙声、房间的环境底噪，偶尔传来窗外远处的鸟鸣。
```

</details>

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/t2v_lora.yaml#L201) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · 提示词原样取自 README 和 LTX-2 训练器的示例配置（YAML 折行已合并）。© Lightricks，Apache-2.0，这是代码仓库的许可证；模型权重另有许可证。</sub>

### 厨师用镊子摆盘

精细的手部动作，配上对得上的后厨声音。

```text
A chef in a white uniform stands in a professional kitchen, carefully plating a gourmet dish with precise movements. Steam rises from freshly cooked vegetables as he arranges them with tweezers. The stainless steel surfaces gleam under bright overhead lights, and various pots simmer on the stove behind him. The audio features the sizzling of pans, the clinking of utensils against plates, and the ambient hum of kitchen ventilation.
```

<details><summary>中文译文</summary>

```text
一位穿白色厨师服的厨师站在专业厨房里，动作精准地给一道精致菜肴摆盘。他用镊子摆放刚出锅的蔬菜，热气升腾。不锈钢台面在明亮的顶灯下发亮，身后灶台上几口锅正小火炖着。声音里有煎锅的滋滋声、餐具碰盘子的叮当声和厨房排风扇的嗡嗡声。
```

</details>

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/t2v_lora.yaml#L208) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · 提示词原样取自 README 和 LTX-2 训练器的示例配置（YAML 折行已合并）。© Lightricks，Apache-2.0，这是代码仓库的许可证；模型权重另有许可证。</sub>

### 晴天公园里的小路漫步

舒缓连续的动作，加上一层层户外声音；仓库里用来验证视频到视频训练。

```text
A man in a casual blue jacket walks along a winding path through a lush green park on a bright sunny afternoon. Tall oak trees line the pathway, their leaves rustling gently in the breeze. Dappled sunlight creates shifting patterns on the ground as he strolls at a relaxed pace, occasionally looking up at the scenery around him. The audio captures footsteps on gravel, birds singing in the trees, distant children playing, and the soft whisper of wind through the foliage.
```

<details><summary>中文译文</summary>

```text
一个穿蓝色休闲夹克的男人，在晴朗的午后沿着郁郁葱葱的公园里一条蜿蜒小路走着。高大的橡树立在路两旁，树叶在微风里轻轻作响。阳光透过树叶在地上投下晃动的光斑，他悠闲地走着，偶尔抬头看看周围的风景。声音里有踩在碎石路上的脚步声、树上的鸟叫、远处孩子的嬉闹和风吹树叶的沙沙声。
```

</details>

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/v2v_ic_lora.yaml#L221) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · 提示词原样取自 README 和 LTX-2 训练器的示例配置（YAML 折行已合并）。© Lightricks，Apache-2.0，这是代码仓库的许可证；模型权重另有许可证。</sub>

### 窗台上盯着小鸟的橘猫

耳朵抖动这类小动作让静坐的猫活起来，声音保持轻柔。

```text
A fluffy orange tabby cat sits perfectly still on a wooden windowsill, its green eyes intently tracking small birds hopping on a branch just outside the glass. The cat's ears twitch and rotate, following every movement. Warm afternoon light illuminates its fur, creating a soft golden glow. Behind the cat, a cozy living room with a bookshelf and houseplants is visible. The audio features gentle purring, occasional soft meows, muffled bird chirps through the window, and quiet ambient room sounds.
```

<details><summary>中文译文</summary>

```text
一只毛茸茸的橘色虎斑猫一动不动地坐在木窗台上，绿眼睛紧盯着玻璃外树枝上蹦跳的小鸟。猫耳朵不时抖动、转向，跟着小鸟的每一个动作。午后暖光照在它的毛上，泛出柔和的金色。猫身后是一间有书架和绿植的温馨客厅。声音里有轻轻的呼噜声、偶尔的小声喵叫、隔着窗户闷闷的鸟鸣和安静的室内环境声。
```

</details>

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/v2v_ic_lora.yaml#L232) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · 提示词原样取自 README 和 LTX-2 训练器的示例配置（YAML 折行已合并）。© Lightricks，Apache-2.0，这是代码仓库的许可证；模型权重另有许可证。</sub>

### 暖光录音室里弹吉他的音乐人

音频驱动视频的训练示例：声音由音频文件给出，文字只写手部动作、台灯暖光和录音室陈设。

```text
A musician plays an acoustic guitar in a dimly lit recording studio, fingers moving across the fretboard with practiced ease. The warm amber light from a desk lamp illuminates the wooden guitar body. Sound-absorbing panels line the walls, and a microphone stands nearby on a boom arm.
```

<details><summary>中文译文</summary>

```text
一位音乐人在光线昏暗的录音室里弹奏木吉他，手指在指板上娴熟地移动。台灯温暖的琥珀色光照亮木质琴身。墙上铺着吸音板，旁边的悬臂支架上立着一支麦克风。
```

</details>

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/a2v_lora.yaml#L211) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · 提示词原样取自 README 和 LTX-2 训练器的示例配置（YAML 折行已合并）。© Lightricks，Apache-2.0，这是代码仓库的许可证；模型权重另有许可证。</sub>

### 黄昏细雨中的鹅卵石老街

音频驱动的风景只写雨造成的画面（积水、涟漪、砖墙反光），而不写声音本身。

```text
Rain falls steadily on a cobblestone street in a European town at dusk. Puddles form between the stones, creating ripples as new drops land. Old brick buildings line both sides of the narrow street, their facades glistening with moisture under warm streetlights.
```

<details><summary>中文译文</summary>

```text
黄昏时分，雨不停地落在一座欧洲小镇的鹅卵石街道上。石缝间积起水洼，新的雨滴落下，荡开一圈圈涟漪。窄街两侧是老旧的砖楼，外墙在暖黄路灯下泛着湿润的光。
```

</details>

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/a2v_lora.yaml#L219) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · 提示词原样取自 README 和 LTX-2 训练器的示例配置（YAML 折行已合并）。© Lightricks，Apache-2.0，这是代码仓库的许可证；模型权重另有许可证。</sub>

### 一刀切开：盆栽原来是蛋糕

特效 LoRA 先写触发词 CAKEIFY，再用一句话写动作：刀切下去发现物体是蛋糕。

```text
CAKEIFY a person using a knife to cut a cake shaped like potted plant
```

<details><summary>中文译文</summary>

```text
CAKEIFY 一个人用刀切开一个盆栽造型的蛋糕
```

</details>

<sub>[LTX-Video-Trainer effect LoRA configs](https://github.com/Lightricks/LTX-Video-Trainer/blob/e055182fa36dba6f48eb0919aef09d277da30fbd/configs/ltxv_13b_lora_cakeify.yaml#L54) · [Apache-2.0](https://github.com/Lightricks/LTX-Video-Trainer/blob/e055182fa36dba6f48eb0919aef09d277da30fbd/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 双手捏扁热气球造型的解压玩具

触发词 SQUISH 加一个简单的物体名，就能得到挤压解压效果。

```text
SQUISH two hands squeezing a squeezable object that is shaped like a hot air balloon
```

<details><summary>中文译文</summary>

```text
SQUISH 两只手挤压一个热气球造型、可以捏扁的物体
```

</details>

<sub>[LTX-Video-Trainer effect LoRA configs](https://github.com/Lightricks/LTX-Video-Trainer/blob/e055182fa36dba6f48eb0919aef09d277da30fbd/configs/ltxv_13b_lora_squish.yaml#L55) · [Apache-2.0](https://github.com/Lightricks/LTX-Video-Trainer/blob/e055182fa36dba6f48eb0919aef09d277da30fbd/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（19）

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1uxxfzo/i_love_ltx23_cant_believe_we_have_free_things/"><img src="https://external-preview.redd.it/d2x0djI1cTE0a2RoMa7lnxwvVO0pW-tWmBwp-5ZRKCHCTYOzRxaambNqFodh.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=264e0a0ee128c65663dde40b56f7a1f7628e116e" alt="复古油画风的餐馆、扶梯与酒馆" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=beautiful_egg6188-1uxxfzo&amp;lang=zh">复古油画风的餐馆、扶梯与酒馆</a></b><br><sub>LTX 2.3 · u/Beautiful_Egg6188 · ♥ 1.7k</sub><br>女人在热闹的餐馆里发呆、乘扶梯、在昏暗酒馆里抽烟，画面是温暖的油画质感。静帧用 Krea 2 加作者自训的 LoRA 生成，再用 LTX 2.3 以 18 帧、720p 做成视频。</td><td width="50%" valign="top"><a href="https://x.com/BrentLynch/status/2076146539857313804"><img src="https://pbs.twimg.com/amplify_video_thumb/2076145518389190656/img/EbEZSWs0o6yE1aXk?format=webp&amp;name=small" alt="女战士安慰冒烟的骷髅巨怪" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=brentlynch-313804&amp;lang=zh">女战士安慰冒烟的骷髅巨怪</a></b><br><sub>LTX 2.3 · @BrentLynch · 🔖 138 · <a href="https://x.com/BrentLynch/status/2076146539857313804">提示词 ↗</a></sub><br>岩石峡谷里，冒烟的骷髅巨怪凑近发问，气氛从阴森转成伤感的安慰，像 80 年代的实物特效奇幻片。用 GPT Image 2 做首帧、LTX 2.3 生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tanzim31-1qflmgy&amp;lang=zh">霓虹雨夜达卡的女特工故事</a></b><br><sub>LTX 2 · u/tanzim31 · ♥ 357</sub><br>插画风画面跟着一位神秘女子穿过湿漉漉的街道和天台。用 LTX-2 在 12GB 的 RTX 3060 上生成，每段 8 秒带声音约 12 分钟，文生视频和 Midjourney 静帧图生视频混着用。</td><td width="50%" valign="top"><p align="center"><a href="https://www.reddit.com/r/StableDiffusion/comments/1uz6nza/in_love_with_how_simple_the_process_is_ltx23krea2/"><img src="https://external-preview.redd.it/NzhuNDhxcjJ1dGRoMcF5K-rBEOBDqgc09W81q8UWUJa81cfc2W44DJs-aiab.png?width=320&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=98c202862e314140984949203c532f761a26ebf7" alt="油画质感女生的居家夜晚" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=beautiful_egg6188-1uz6nza&amp;lang=zh">油画质感女生的居家夜晚</a></b><br><sub>LTX 2.3 · u/Beautiful_Egg6188 · ♥ 1.8k</sub><br>油画质感的黑发女生在暖色室内灯光下端着饮料、做饭、看手机，半分钟的短片由 LTX 2.3 配合 Krea 2 做成。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=d_studioproject-684644&amp;lang=zh">微缩小镇里的巨人女生：LTX 2.5 功能宣传</a></b><br><sub>LTX 2.5 · @D_studioproject · 🔖 160</sub><br>LTX 2.5 的功能宣传片：戴帽子的女生先在棚里翻报纸，再变成巨人站在粉彩小镇里、躺在泳池中被小人拉绳捆住，大字标题介绍多镜头、HDR 和 8K。作者用 LTX 2.5 制作，并说一条提示词就能写出带切镜、对白和声音的整段戏。</td><td width="50%" valign="top"><a href="https://x.com/EugenioFierro3/status/1983946989462040613"><img src="https://pbs.twimg.com/amplify_video_thumb/1983946747635253248/img/AZApgmOiJQdPs4T4?format=webp&amp;name=small" alt="女指挥官在战场上鼓舞残部" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=eugeniofierro3-040613&amp;lang=zh">女指挥官在战场上鼓舞残部</a></b><br><sub>LTX 2 · @EugenioFierro3 · 🔖 29 · <a href="https://x.com/EugenioFierro3/status/1983946989462040613">提示词 ↗</a></sub><br>穿外骨骼、满脸尘土的女指挥官对着疲惫的士兵喊话动员，镜头随后拉到举着红色战旗的大军。用 LTX-2 Fast 生成，帖子给出了含台词、运镜和声音设计的完整提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=zshO2oy_s1w"><img src="https://i.ytimg.com/vi/zshO2oy_s1w/maxresdefault.jpg" alt="月球车故事：四个开源模型同题对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-zsho2oy_s1w&amp;lang=zh">月球车故事：四个开源模型同题对比</a></b><br><sub>Kandinsky Video 6.0 Lite · @Applied AI Notes</sub><br>四宫格画面里，宇航员驾着发光月球车驶过月面，在火箭旁停车下来，右下角一格是 Kandinsky 6.0 Lite。作者 Applied AI Notes 说，各模型都从自己上一场的尾帧接着生成下一场，统一为 720p、无声。</td><td width="50%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/wilzap/status/2106854902035083328"><img src="https://pbs.twimg.com/amplify_video_thumb/2106854075832602625/img/lkRNHT7xJHvUaHoo?format=webp&amp;name=small" alt="狐狸和熊猫在红鸟居前过招" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=wilzap-083328&amp;lang=zh">狐狸和熊猫在红鸟居前过招</a></b><br><sub>LTX 2.5 · @wilzap · 🔖 3</sub><br>红色鸟居间，穿蓝衣的狐狸和穿红衣的熊猫像功夫片一样过招。作者先在 Blender 里做 3D 参考，再配提示词交给 LTX 2.5，觉得这样出来的效果更好。</td><td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/1997700238828568730"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1997700182079574016/pu/img/3WgOmHUz5ujEFJiF?format=webp&amp;name=small" alt="八个模型同拍流星雨大逃亡" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-568730&amp;lang=zh">八个模型同拍流星雨大逃亡</a></b><br><sub>Veo 3.1 · @HBCoop_ · 🔖 322 · <a href="https://x.com/HBCoop_/status/1997700238828568730">提示词 ↗</a></sub><br>父女俩在郊区街道上狂奔，头顶流星划过。同一份分栏提示词分别跑 Veo 3.1、Sora 2 Pro、可灵 2.6、Ray3、Wan 2.5、Hailuo 2.3、LTX-2 Pro 和 Seedance Pro，各抽 4 次挑最好的，没声音的用 Mirelo 和 ElevenLabs 补音效。</td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1qae922/ltx2_i2v_isnt_perfect_but_its_still_awesome_my/"><img src="https://external-preview.redd.it/cXpvZnQwemd4c2NnMZwB9rY3vv_wVvyDyHFnqKF8-61C7a8m8Asg44S7FFSI.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=35696019bc1fd15bc2644ffe787f71a1e210d909" alt="16G 显存本地跑出的对口型短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yanokusnir-1qae922&amp;lang=zh">16G 显存本地跑出的对口型短片</a></b><br><sub>LTX 2 · u/yanokusnir · ♥ 2.6k</sub><br>本地用 LTX-2 跑的一组图生视频：对视的情侣、抽雪茄的猪老大、对着镜子自拍聊天的两个女生等，首帧都用 Z-Image Turbo 生成。作者公开了 ComfyUI 工作流，以及让 16G 显卡正常出片的启动设置。</td><td width="50%" valign="top"><a href="https://x.com/nakazakifam/status/2111929310256984210"><img src="https://pbs.twimg.com/amplify_video_thumb/2111929028416331776/img/uAfNsYzKkYz83nHl?format=webp&amp;name=small" alt="数字人视频播客穿插测试对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nakazakifam-984210&amp;lang=zh">数字人视频播客穿插测试对比</a></b><br><sub>LTX 2.3 · @nakazakifam · 🔖 370</sub><br>白衣主持人对着话筒聊天，画面插入对比图、测试编号和大字标题。这档双数字人节目由 Opus 5.5 串起 LTX-2.3、GPT-Image-2.5 和语音合成；作者说视线和脸部一致性有点难控。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/nakazakifam/status/2115421296662036905"><img src="https://pbs.twimg.com/amplify_video_thumb/2115408391342370816/img/kWbKehDkPBgrZ9Z2?format=webp&amp;name=small" alt="两个 AI 主播的多语言视频播客" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nakazakifam-036905&amp;lang=zh">两个 AI 主播的多语言视频播客</a></b><br><sub>LTX 2.3 · @nakazakifam · 🔖 183</sub><br>两个 AI 生成的女主播对着麦克风聊 AI 虚拟人能不能赚钱，中途切换英语、韩语和西班牙语，画面叠数据卡。GPT-Image-2.5 出图、LTX-2.3 对口型、ElevenLabs 配音，Opus 5.5 写稿剪辑。</td><td width="50%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/AmirMushich/status/2098464881498370090"><img src="https://pbs.twimg.com/amplify_video_thumb/2098459847088103424/img/8Q85Yp1K30Liqsz0?format=webp&amp;name=small" alt="用 AI 视频做转场的汽车选配网页" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=amirmushich-370090&amp;lang=zh">用 AI 视频做转场的汽车选配网页</a></b><br><sub>LTX · @AmirMushich · 🔖 598 · <a href="https://github.com/amirmushichge/veyra-interactive-car/blob/v1.0.0/docs/RECREATE.md">提示词 ↗</a></sub><br>汽车展示网页里，换车漆、开前盖、剥开看底盘电池都是顺滑的视频过渡。作者让编程助手接入 LTX API 生成转场，车色和轮毂用 GPT Images 2.5 做，全程没建 3D 模型，并附上代码仓库和建站提示词。</td><td width="50%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/taku_studio/status/2120487739800068571"><img src="https://pbs.twimg.com/amplify_video_thumb/2120487637438148608/img/kDT5mMsEWcjkLuX1?format=webp&amp;name=small" alt="撕纸拼贴风歌舞 MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=taku_studio-068571&amp;lang=zh">撕纸拼贴风歌舞 MV</a></b><br><sub>LTX 2.5 · @taku_studio · 🔖 36</sub><br>女子在层层撕纸背景前起舞，多语歌词和剪纸人物铺满画面，其中一幕是几只手在桌上摆图片卡。图像出自 Midjourney，视频用 LTX-2.5 和 Blender，歌曲由 Suno 生成，作词和剪辑交给 Claude Opus 5.5 与 Fable 5.2。</td><td width="50%" valign="top"><a href="https://x.com/deadsun_0/status/2088358218862899247"><img src="https://pbs.twimg.com/amplify_video_thumb/2088350412898222080/img/HIVG6q-ZzSwB5ZBx?format=webp&amp;name=small" alt="红衣女歌手在暖光舞台献唱" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=deadsun_0-899247&amp;lang=zh">红衣女歌手在暖光舞台献唱</a></b><br><sub>LTX 2.5 · @deadsun_0 · 🔖 1.1k</sub><br>穿红色高领衫的女歌手对着麦克风演唱的近景，歌由 MiniMax Music 3 生成，画面由 LTX 2.5 生成。两样都在一张 RTX 3060 上本地免费跑完。</td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2061494730417115402"><img src="https://pbs.twimg.com/amplify_video_thumb/2061494075141091328/img/W480mMydQ2Rv1UW5?format=webp&amp;name=small" alt="沸水溢锅：四个图生视频模型同场对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artificialanlys-115402&amp;lang=zh">沸水溢锅：四个图生视频模型同场对比</a></b><br><sub>Cosmos 3 · @ArtificialAnlys · 🔖 1 · <a href="https://x.com/ArtificialAnlys/status/2061494730417115402">提示词 ↗</a></sub><br>四宫格把同一张厨房静图动起来：Cosmos 那格里锅中泡沫漫出、浇到点燃的灶眼上，LTX-2 Pro、Wan 2.2 和 HunyuanVideo-1.5 的处理各不相同。Artificial Analysis 用同一张首帧加一句指令制作，随图生视频榜单结果一起发布。</td><td width="50%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/AmirMushich/status/2131449211287666918"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2131449162738589696/pu/img/SE6odu0oYtJ2LBrU?format=webp&amp;name=small" alt="AI 生成的火焰变成网页游戏爆炸" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=amirmushich-666918&amp;lang=zh">AI 生成的火焰变成网页游戏爆炸</a></b><br><sub>LTX 2.5 · @AmirMushich · 🔖 89</sub><br>浏览器里的第一人称射击游戏，爆炸特效来自几秒钟的 LTX 2.5 火焰视频：Claude 把素材切成还能照亮场景的 3D 精灵图，两次生成约花 1 美元，帖子里附提示词。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alexfredo87-894104&amp;lang=zh">用 AI 视频深度图驱动游戏面部</a></b><br><sub>LTX 2 · @alexfredo87 · 🔖 706</sub><br>开发者用 LTX 2 这类 AI 生成说话的表情视频，再提取深度图去推动面具顶点，让游戏角色的脸随台词动起来；作者称在一体机 VR 里效果不错。</td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://www.reddit.com/r/comfyui/comments/1tw6zsc/ltx23_union_control_lora_8gb_vram/"><img src="https://external-preview.redd.it/cWg1cXRxNWduNTVoMWQfDSZOYwKhGzpnJzlg3K_BLpWxpbYHVM5rYw5-u4eq.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=cd6c2beb07d640ddb79fe17d6135510ba5ccd396" alt="拿毛巾比划，变成丛林耍蛇人" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bigboss_97-1tw6zsc&amp;lang=zh">拿毛巾比划，变成丛林耍蛇人</a></b><br><sub>LTX 2.3 · u/big-boss_97 · ♥ 602</sub><br>男人在家拿卷起的毛巾比划，LTX-2.3 把同样的动作变成丛林里摆弄大蛇。参考图用 Nano Banana 生成，在 8GB 显存的 RTX 4070 上约跑 900 秒。</td><td width="50%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
