# Step-Video

[← 全部模型](../../README.zh-CN.md) · [English](../../models/step-video.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=step-video&lang=zh)

> 阶跃星辰开源的 30B 模型：文生视频约 8 秒，图生视频约 4 秒，中英文提示词都支持；大约需要 80GB 显存。

| | |
|---|---|
| **最新版本** | T2V / TI2V |
| **发布时间** | 2025-03-17 |
| **状态** | 可用 |
| **厂商** | 阶跃星辰 |
| **哪里能用** | MIT 开源权重（Hugging Face、GitHub） |
| **价格** | 免费 |
| **单条时长** | 文生约 8 秒，图生约 4 秒 |
| **分辨率** | 544x992 或 768x768 |
| **声音** | 无声 |
| **输入方式** | 纯文字、图生视频 |

另有 Turbo 版，10 到 15 步即可出片；DiffSynth-Studio 提供更省显存的跑法。

## Step-Video 提示词怎么写

**公式**

```text
[画质词，如画面稳定、动作流畅]，[主体及描述][做什么动作]，[环境描述]，[运镜方式]，[视频类型]，[视频风格]。
```

**要这样写**

- 用简短的句子，主体按重要程度排序。
- 只写 5 到 10 秒里能发生的事。
- 想要中国风和中国人面孔，就写“中国”“东方意境”。
- 图生视频调 motion_score（默认 5）：2 很稳，10 到 20 动得更多。
- 运镜直接写：推近、环绕、跟拍、焦点转移。

**别这样写**

- 别指望“十只小狗”这类数量能准。
- 别要复杂物理，比如弹跳的球。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**按官方顺序：画质词、主体、动作、环境、运镜、类型、风格。**

```text
Stable picture, smooth motion, realistic details. A white-haired calligrapher in a dark blue robe brushes a large character onto red paper in a quiet courtyard, ink soaking into the fibres, the camera slowly dollies in, documentary footage, soft natural light.
```

**中文图生视频，motion_score 设 5；动漫风格的图效果好。**

```text
镜头缓缓环绕，女孩抬起头笑了一下，风吹起她的发梢，动漫风格。
```

[官方提示指南 ↗](https://github.com/stepfun-ai/Step-Video-T2V/tree/main/benchmark) · [Step-Video ↗](https://github.com/stepfun-ai/Step-Video-T2V)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 一次运球过人加跳投

结尾限定只拍这一个投篮动作，避免几秒的视频塞进太多内容。

```text
篮球运动员运球过人，跳起投篮，篮球飞入篮筐，运动员庆祝进球。画面只专注于这一个投篮动作。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L2) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000001.mp4)</sub>

### 大火翻炒到装盘

美食视频结构：食材、炒勺特写、淋酱慢镜头、成品定格。

```text
展示厨师用大火炒菜的场景，食材有青菜、红椒、肉片等。特写炒勺翻炒时食材的色泽与油光，锅边飘出热气。慢镜头展示淋酱油或调味料的瞬间，最后定格在一道色香味俱全的成品热炒盘。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L13) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000012.mp4)</sub>

### 金门大桥推近、穿桥、拉远

把缓慢推近、桥下滑过、拉远全景连成一条运镜路线。

```text
从远处缓慢推近，金门大桥红色的雄伟桥身在晨雾或夕阳下格外显眼。桥下的海水缓缓流动，偶尔有帆船经过，镜头平稳地从桥底滑过，展现其宏伟的结构，直至镜头缓慢拉远，将桥梁与海湾景观尽收眼底。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L30) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000029.mp4)</sub>

### 雄狮潜行后扑击

按走、停、盯、扑分拍写行为，捕猎的张力才能一步步攒起来。

```text
一只狮子在广袤的草原上缓慢前行，阳光洒在它的鬃毛上。它停下脚步，盯着前方的猎物，随后突然跃起，飞奔向猎物。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L36) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000035.mp4)</sub>

### 踩在倒映星空的沙漠上

一条反常设定加一个因果：每走一步，脚下的星星像水纹一样散开。

```text
无尽的沙漠中，地面像镜子一样清晰地倒映着星空，仿佛天地逆转。每当主角走过时，脚下的星星会如水纹般散开，营造出一种梦幻的效果。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L72) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000071.mp4)</sub>

### 一镜到底的清晨街道

明确要求一个连续镜头、没有剪辑痕迹，并列出画面里该动的东西。

```text
一个平静的早晨，镜头从街道的一端缓慢地移动，捕捉行人、车辆的自然运动。行人穿过街道，咖啡店外有人交谈，所有细节都在同一个连续镜头中，毫无剪辑痕迹，观众仿佛亲历其中。（场景：城市街道）
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L106) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000105.mp4)</sub>

### 快切健身房蒙太奇

直接指挥剪辑：在器械、鞋子特写和表情之间快速切换，做出节奏感。

```text
镜头在每个锻炼动作间快速切换。举重、跑步机上的汗水飞溅、快速的俯卧撑，交替出现的短促镜头让观众感受到强烈的节奏和能量。画面在锻炼器材、运动鞋特写和人物表情之间不断切换，强化了紧张感。（场景：健身房锻炼）
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L108) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000107.mp4)</sub>

### 跳水水花瞬间定格

用定格做收尾，让每颗水珠和人物姿势都看得清。

```text
人物跳入泳池的瞬间，水花四溅，突然定格在空中。观众可以仔细欣赏每滴水珠和人物的姿势，定格画面让这一刻永恒。（场景：人物跳入水中的瞬间）
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L112) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000111.mp4)</sub>

### 城市广场从白天到黑夜的延时

延时写法：把天色变化顺序和亮灯时刻写出来。

```text
广场上的人群和交通快速流动，日落时天空的色彩从明亮到橙红再到深蓝。时间流逝，城市从白天进入夜晚，城市的灯光点亮，整个过程无缝连接，呈现出城市的活力。（场景：繁忙的城市广场）
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L113) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000112.mp4)</sub>

### 第一人称穿行林间小路

靠树枝擦身、落叶声和视角自然摇晃，拿到手持第一人称感。

```text
观众以第一人称视角走在森林的小径上，树枝从身边擦过，地上的落叶发出沙沙的声音。视角自然摇晃，仿佛观众自己正在行走，带来沉浸式的体验。（场景：穿越森林的小路）
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L114) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000113.mp4)</sub>

### 霓虹老街上的 50 年代轿车

年代感靠成套细节堆出来：车型、霓虹招牌、砖瓦、服装和夕阳。

```text
一辆经典的50年代轿车行驶在老式小镇街道上，夕阳照耀，橘黄色的光洒在复古的霓虹灯招牌和砖瓦建筑上，街边行人穿着复古服饰，背景有微微闪烁的霓虹灯。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L117) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000116.mp4)</sub>

### 墙上涂鸦在行人身后活过来

跟拍中让背景壁画不断变化，不用切镜头就有特效。

```text
街道两旁的墙上布满了涂鸦和壁画，行人走过时，涂鸦中的图案仿佛在他们背后活了过来。镜头跟随他们的步伐，墙上的艺术作品不断变化，呈现出一种街头与艺术交融的动态画面。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L125) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000124.mp4)</sub>

### 烛光下的法式摆盘

把美食短片写成三段：摆盘动作、慢镜头质感特写、明确的收尾画面。

```text
厨师细致地在餐盘上摆盘，精致的法式烤鸭或牛排，佐以红酒酱汁，背景是柔和的烛光。展示刀叉切开肉质的细节，慢镜头特写美食的纹理和酱汁流淌。结束于成品菜整齐摆放在白色瓷盘中。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L14) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。</sub>

### 从地面升空俯瞰天际线

一个连续运镜从起点写到终点，并说明升到不同高度时画面里出现什么。

```text
从地面仰视，镜头慢慢上升，上海环球金融中心的玻璃外墙在阳光下闪闪发光，随着镜头逐渐升高，周围的高楼和城市景观尽收眼底，最后镜头俯瞰整个上海天际线，展现现代都市的恢弘与繁华。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L32) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。</sub>

### 从挂灯笼到吃饺子的新年

用“接着、最后”串起多个动作，考验模型能否按顺序执行。

```text
一个小男孩穿着红色新衣，在家门口挂起灯笼，接着放下灯笼，转身奔向厨房，与家人一起包饺子。最后，他拿起一个煮好的饺子，开心地吃下。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L49) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。</sub>

### 笔下文字变成游戏世界

描述从文字到三维世界的渐变，让模型清楚起点、过程和结果。

```text
一位作家在书房里写作，他的想象化作游戏角色的冒险情境。文字渐渐变成三维世界，书中的故事与互动游戏场景逐步重叠，形成文学与游戏的交汇。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L66) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。</sub>

### 漂浮在空中的失重废墟

先设定被打破的物理规则，再分别写它对建筑、植物和居民的影响。

```text
天空中漂浮着破碎的城市废墟，建筑在失重的状态下缓慢旋转，植物从裂缝中生长出来，而城市的居民生活在这些漂浮的碎片上，仿佛重力已不再存在。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L71) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。</sub>

### 攀爬通向云端的倒流瀑布

把不可能的奇观和一个任务目标绑在一起，画面既有看点又有行动理由。

```text
一片广阔的湖泊上，瀑布从湖底向上飞流直上，逆着重力喷向天空，最终消失在无尽的云层中。主角必须攀登这奇异的倒置瀑布，寻找隐藏在瀑布尽头的秘密。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L74) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。</sub>

### 缓缓推进走进画中世界

一直推进到画里的运镜写法，并在末尾用括号标注场景。

```text
镜头从画廊的入口处缓慢推向墙上的一幅画，随着画面逐渐靠近，画的细节和质感开始显现。观众逐渐被吸引到画的世界中，仿佛走进了作品本身。（场景：画廊中的一幅画）
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L110) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。</sub>

### 透过树叶窥见赏花女孩

一句话控制构图：先写前景遮挡，再写后面若隐若现的主体。

```text
树叶挡住大部分画面，可以隐隐约约地看见一个女孩在花园里赏花。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L116) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。</sub>

### 表现主义的不安黄昏街道

不点流派名，用燃烧的天空、拉长的轮廓和凝重神情写出表现主义。

```text
黄昏时分，天空燃烧着橙红色的云朵，路人在昏暗的街道上快速行走，神情凝重。建筑物和树木的轮廓被夸张拉长，整个场景充满情绪化的张力，暗示着不安和焦虑的氛围。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L121) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。</sub>

### 空白房间里的独行者

用“没有多余装饰”加一个回声细节来写极简，避免模型往房间里堆东西。

```text
一个空旷的白色房间中，只有一个人缓缓走动，周围一切都极为简洁，没有多余的装饰。每一步都在回响，镜头专注于简单的线条和干净的背景，极简的动作与场景完美契合。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L126) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。</sub>

### 穿行于野兽派色彩森林

用反常的鲜艳色、强对比和不断增强的色彩，做出野兽派效果。

```text
一片色彩斑斓的森林中，鸟儿和动物以不合常理的亮丽色彩在奔跑和飞翔，树叶与天空的颜色对比强烈。一个人穿过森林，背景中的色彩不断增强，形成了大胆、粗放的视觉冲击。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L127) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。</sub>

### 环绕拍摄两人拳击

图生视频只需写动作和运镜；官方 README 用这条对比了 motion_score 2、5、20。

```text
两名男子在互相拳击，镜头环绕两人拍摄。
```

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_real/H/008.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 拉远揭示悬崖上的倒立

按步骤写肢体动作，再用拉远镜头揭示环境，制造反差。

```text
女子缓慢将双腿都伸直，然后将手臂也缓慢伸直，最终呈现出倒立的姿态，镜头缓慢拉远，展现出女子所处的环境为悬崖峭壁。
```

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_real/H/042.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 跟拍画笔混合两色颜料

按顺序写清过程、颜色和位置，再指定镜头跟随。

```text
画笔蘸取了一些棕色颜料涂抹至画板中央，又蘸取了一些红色颜料涂抹至画板中央，最后画笔将两种颜料进行混合，镜头跟随画笔拍摄。
```

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_real/H/136.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 行船中的两段连续摇镜

两个运镜依次进行，每个都写明要拍到什么。

```text
小船向前驶去，镜头先向左上方摇，拍摄左边房屋，再向右上方摇，拍摄右边房屋。
```

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_real/V/056.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 气泡一点点结成冰晶

按阶段和最终状态描述一个缓慢的物理变化。

```text
泡泡上逐渐开始结冰，出现像雪花一样的冰晶，散布在气泡表面并逐渐生长变大，直到整个气泡都被冻结。
```

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_real/V/082.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 跟随蓝球直到进洞

写清两颗球的因果关系，并告诉镜头跟哪一颗。

```text
男子戳杆击球，白球击打蓝球后停住，蓝球继续滚动最终入洞，镜头跟随蓝球直至其滚入洞内。
```

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_real/V/119.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 机械少女装配完成后眨眼

变化过程之后用一个小动作收尾，表示装配完成。

```text
女孩身上的机械结构逐渐被外壳和皮肤覆盖，最后完成时女孩眨眼。
```

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_ani/V/058.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 月落日升，光影随之变化

用天体移动和影子变化来表现时间流逝。

```text
花朵随风摇晃，空中的明月向左边落下，然后右边升上来一轮太阳，人物的影子随着光影变化。
```

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_ani/V/109.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 少女化作数据流消散

给特效指定从身体哪里开始、最后如何结束。

```text
少女的身体从腰部逐渐化作数据流，消失在画面中。
```

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_ani/V/076.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（3）

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=stepfun_ai-304740&amp;lang=zh">全球创作者用 Step-Video 接力 24 小时的短片</a></b><br><sub>Step-Video T2V · @StepFun_ai · 🔖 6</sub><br>一支创作者作品混剪，字幕多以“Imagine”开头：北极熊弹吉他、宇航员在月球上玩红球、一家人围桌吃饭、兵马俑前的古装长者、在城市上空跃起的海豚。片尾写明这是全球创作者用 Step-Video 经 24 小时接力做成的。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/StepFun_ai/status/1891524789442920741"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1891524253469794304/pu/img/VRC9Jz8AXwgWOa_z?format=webp&amp;name=small" alt="蓝色舞台芭蕾群舞长镜头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=stepfun_ai-920741&amp;lang=zh">蓝色舞台芭蕾群舞长镜头</a></b><br><sub>Step-Video T2V · @StepFun_ai · 🔖 38</sub><br>蓝色灯光的舞台上，穿白色舞裙的领舞在中间起舞，身后左右两排舞者整齐摆臂。这是阶跃星辰发布 Step-Video-T2V 时放出的 8 秒无声短片。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/StepFun_ai/status/1891527027624391148"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1891525794939416576/pu/img/jmyTctZpCwbtDq6K?format=webp&amp;name=small" alt="发光水花化作跃起的海豚" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=stepfun_ai-391148&amp;lang=zh">发光水花化作跃起的海豚</a></b><br><sub>Step-Video · @StepFun_ai · 🔖 8</sub><br>发光的水花在黑暗中聚成跃起的海豚，随后是海豚潜入清澈蓝水的画面。阶跃星辰开放 Step-Video-T2V 免费使用时发布。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
