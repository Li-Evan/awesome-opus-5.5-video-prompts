# Step-Video

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/step-video.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=step-video)

> StepFun's open 30B models for text-to-video (about 8 s) and image-to-video (about 4 s), with Chinese and English prompts. They need about 80 GB of GPU memory.

| | |
|---|---|
| **Latest** | T2V / TI2V |
| **Released** | 2025-03-17 |
| **Status** | Available |
| **By** | StepFun |
| **Where to use** | Open weights (MIT) on Hugging Face and GitHub |
| **Pricing** | Free |
| **Clip length** | About 8 s (T2V), 4 s (TI2V) |
| **Resolution** | 544x992 or 768x768 |
| **Sound** | None |
| **Inputs** | Text only, Image to video |

A Turbo T2V model needs only 10-15 steps. DiffSynth-Studio offers lower-memory ways to run it.

## How to prompt Step-Video

**Formula**

```text
[Quality words, e.g. stable picture, smooth motion], [subject and description] [action] in [environment], [camera movement], [video type], [style].
```

**Do**

- Use short, simple sentences and list subjects in order of importance.
- Keep to what can happen in 5 to 10 seconds.
- Write 'China' or 'Eastern artistic conception' for Chinese style and faces.
- Image-to-video: set motion_score (default 5); 2 keeps it steady, 10-20 moves much more.
- Name camera moves plainly: zoom in, orbit, tracking, rack focus.

**Avoid**

- Don't rely on exact counts such as 'ten puppies'.
- Don't ask for complex physics such as bouncing balls.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Vendor order: quality words, subject, action, setting, camera, video type, style.**

```text
Stable picture, smooth motion, realistic details. A white-haired calligrapher in a dark blue robe brushes a large character onto red paper in a quiet courtyard, ink soaking into the fibres, the camera slowly dollies in, documentary footage, soft natural light.
```

**Chinese image-to-video with motion_score 5; anime-style images work well.**

```text
镜头缓缓环绕，女孩抬起头笑了一下，风吹起她的发梢，动漫风格。
```

[Official guide ↗](https://github.com/stepfun-ai/Step-Video-T2V/tree/main/benchmark) · [Step-Video ↗](https://github.com/stepfun-ai/Step-Video-T2V)

## Copy-ready prompts from official sources

### One clean drive and jump shot

Ends by limiting the clip to a single shot attempt, which keeps a short video from cramming in more action.

```text
篮球运动员运球过人，跳起投篮，篮球飞入篮筐，运动员庆祝进球。画面只专注于这一个投篮动作。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L2) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### High-heat stir-fry from wok to plate

Food-video structure: ingredients, wok close-up, slow-motion seasoning, freeze on the finished dish.

```text
展示厨师用大火炒菜的场景，食材有青菜、红椒、肉片等。特写炒勺翻炒时食材的色泽与油光，锅边飘出热气。慢镜头展示淋酱油或调味料的瞬间，最后定格在一道色香味俱全的成品热炒盘。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L13) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### Golden Gate Bridge push-in, glide and pull-out

Chains a slow push-in, a pass under the deck and a pull-out into one camera path.

```text
从远处缓慢推近，金门大桥红色的雄伟桥身在晨雾或夕阳下格外显眼。桥下的海水缓缓流动，偶尔有帆船经过，镜头平稳地从桥底滑过，展现其宏伟的结构，直至镜头缓慢拉远，将桥梁与海湾景观尽收眼底。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L30) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### Lion stalks, then pounces

Writes behaviour in beats (walk, stop, stare, spring) so the hunt builds.

```text
一只狮子在广袤的草原上缓慢前行，阳光洒在它的鬃毛上。它停下脚步，盯着前方的猎物，随后突然跃起，飞奔向猎物。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L36) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### Walking on a desert that mirrors the stars

One impossible rule plus a cause and effect: each step makes the reflected stars ripple.

```text
无尽的沙漠中，地面像镜子一样清晰地倒映着星空，仿佛天地逆转。每当主角走过时，脚下的星星会如水纹般散开，营造出一种梦幻的效果。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L72) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### Morning street in one unbroken take

Asks explicitly for one continuous shot with no cuts and lists what should move inside it.

```text
一个平静的早晨，镜头从街道的一端缓慢地移动，捕捉行人、车辆的自然运动。行人穿过街道，咖啡店外有人交谈，所有细节都在同一个连续镜头中，毫无剪辑痕迹，观众仿佛亲历其中。（场景：城市街道）
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L106) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### Fast-cut gym montage

Directs the edit itself: rapid cuts between exercises, shoe close-ups and faces to build rhythm.

```text
镜头在每个锻炼动作间快速切换。举重、跑步机上的汗水飞溅、快速的俯卧撑，交替出现的短促镜头让观众感受到强烈的节奏和能量。画面在锻炼器材、运动鞋特写和人物表情之间不断切换，强化了紧张感。（场景：健身房锻炼）
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L108) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### Pool jump frozen mid-splash

Uses a freeze frame as the payoff so every droplet and the pose can be read.

```text
人物跳入泳池的瞬间，水花四溅，突然定格在空中。观众可以仔细欣赏每滴水珠和人物的姿势，定格画面让这一刻永恒。（场景：人物跳入水中的瞬间）
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L112) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### City square from day to night

Time-lapse prompt that names the sky colour sequence and the moment the lights come on.

```text
广场上的人群和交通快速流动，日落时天空的色彩从明亮到橙红再到深蓝。时间流逝，城市从白天进入夜晚，城市的灯光点亮，整个过程无缝连接，呈现出城市的活力。（场景：繁忙的城市广场）
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L113) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### First-person walk on a forest trail

Gets a handheld point of view by asking for branches brushing past, leaf sounds and natural camera sway.

```text
观众以第一人称视角走在森林的小径上，树枝从身边擦过，地上的落叶发出沙沙的声音。视角自然摇晃，仿佛观众自己正在行走，带来沉浸式的体验。（场景：穿越森林的小路）
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L114) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### 1950s sedan on a neon town street

The period look comes from consistent era details: car, neon signs, brickwork, costumes and sunset light.

```text
一辆经典的50年代轿车行驶在老式小镇街道上，夕阳照耀，橘黄色的光洒在复古的霓虹灯招牌和砖瓦建筑上，街边行人穿着复古服饰，背景有微微闪烁的霓虹灯。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L117) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### Graffiti comes alive behind passers-by

A follow shot in which the wall art keeps changing behind the walkers, an effect that needs no cut.

```text
街道两旁的墙上布满了涂鸦和壁画，行人走过时，涂鸦中的图案仿佛在他们背后活了过来。镜头跟随他们的步伐，墙上的艺术作品不断变化，呈现出一种街头与艺术交融的动态画面。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L125) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

<sub>Last updated 2026-12-22.</sub>
