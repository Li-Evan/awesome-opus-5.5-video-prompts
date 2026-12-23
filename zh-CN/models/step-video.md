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

## 社区案例（2）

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

<sub>最后更新于 2026-12-22。</sub>
