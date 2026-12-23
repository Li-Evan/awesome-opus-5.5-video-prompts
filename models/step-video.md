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

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### One clean drive and jump shot

Ends by limiting the clip to a single shot attempt, which keeps a short video from cramming in more action.

```text
篮球运动员运球过人，跳起投篮，篮球飞入篮筐，运动员庆祝进球。画面只专注于这一个投篮动作。
```

<details><summary>English translation</summary>

```text
A basketball player dribbles past a defender, jumps and shoots, the ball flies into the hoop, and the player celebrates the score. The video focuses solely on this one shooting action.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L2) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000001.mp4)</sub>

### High-heat stir-fry from wok to plate

Food-video structure: ingredients, wok close-up, slow-motion seasoning, freeze on the finished dish.

```text
展示厨师用大火炒菜的场景，食材有青菜、红椒、肉片等。特写炒勺翻炒时食材的色泽与油光，锅边飘出热气。慢镜头展示淋酱油或调味料的瞬间，最后定格在一道色香味俱全的成品热炒盘。
```

<details><summary>English translation</summary>

```text
Show a scene of a chef stir-frying over high heat, with ingredients including green vegetables, red peppers, sliced meat and more. Close-up on the color and glossy oil sheen of the ingredients as the wok ladle tosses them, with steam drifting up from the rim of the wok. Slow motion shows the moment soy sauce or seasoning is drizzled in, finally ending on a freeze-frame of a finished plate of hot stir-fry with perfect color, aroma and flavor.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L13) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000012.mp4)</sub>

### Golden Gate Bridge push-in, glide and pull-out

Chains a slow push-in, a pass under the deck and a pull-out into one camera path.

```text
从远处缓慢推近，金门大桥红色的雄伟桥身在晨雾或夕阳下格外显眼。桥下的海水缓缓流动，偶尔有帆船经过，镜头平稳地从桥底滑过，展现其宏伟的结构，直至镜头缓慢拉远，将桥梁与海湾景观尽收眼底。
```

<details><summary>English translation</summary>

```text
A slow push-in from far away; the majestic red structure of the Golden Gate Bridge stands out strikingly in the morning mist or the setting sun. The seawater beneath the bridge flows gently, with the occasional sailboat passing by, and the camera glides smoothly past the underside of the bridge, revealing its magnificent structure, until the camera slowly pulls back, taking in the whole view of the bridge and the bay.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L30) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000029.mp4)</sub>

### Lion stalks, then pounces

Writes behaviour in beats (walk, stop, stare, spring) so the hunt builds.

```text
一只狮子在广袤的草原上缓慢前行，阳光洒在它的鬃毛上。它停下脚步，盯着前方的猎物，随后突然跃起，飞奔向猎物。
```

<details><summary>English translation</summary>

```text
A lion walks slowly across a vast grassland, sunlight spilling over its mane. It stops and stares at the prey ahead, then suddenly leaps up and races toward the prey.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L36) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000035.mp4)</sub>

### Walking on a desert that mirrors the stars

One impossible rule plus a cause and effect: each step makes the reflected stars ripple.

```text
无尽的沙漠中，地面像镜子一样清晰地倒映着星空，仿佛天地逆转。每当主角走过时，脚下的星星会如水纹般散开，营造出一种梦幻的效果。
```

<details><summary>English translation</summary>

```text
In an endless desert, the ground clearly reflects the starry sky like a mirror, as if heaven and earth had been flipped. Whenever the protagonist walks by, the stars underfoot spread out like ripples on water, creating a dreamlike effect.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L72) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000071.mp4)</sub>

### Morning street in one unbroken take

Asks explicitly for one continuous shot with no cuts and lists what should move inside it.

```text
一个平静的早晨，镜头从街道的一端缓慢地移动，捕捉行人、车辆的自然运动。行人穿过街道，咖啡店外有人交谈，所有细节都在同一个连续镜头中，毫无剪辑痕迹，观众仿佛亲历其中。（场景：城市街道）
```

<details><summary>English translation</summary>

```text
On a calm morning, the camera moves slowly from one end of the street, capturing the natural movement of pedestrians and vehicles. Pedestrians cross the street, people chat outside a coffee shop, and every detail is contained in one continuous shot, with no trace of editing, as if the viewer were experiencing it firsthand. (Scene: city street)
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L106) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000105.mp4)</sub>

### Fast-cut gym montage

Directs the edit itself: rapid cuts between exercises, shoe close-ups and faces to build rhythm.

```text
镜头在每个锻炼动作间快速切换。举重、跑步机上的汗水飞溅、快速的俯卧撑，交替出现的短促镜头让观众感受到强烈的节奏和能量。画面在锻炼器材、运动鞋特写和人物表情之间不断切换，强化了紧张感。（场景：健身房锻炼）
```

<details><summary>English translation</summary>

```text
The camera cuts rapidly between each exercise movement. Weightlifting, sweat flying on the treadmill, fast push-ups; the alternating short, quick shots let the viewer feel an intense rhythm and energy. The picture keeps switching between workout equipment, close-ups of sneakers and facial expressions, heightening the sense of tension. (Scene: gym workout)
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L108) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000107.mp4)</sub>

### Pool jump frozen mid-splash

Uses a freeze frame as the payoff so every droplet and the pose can be read.

```text
人物跳入泳池的瞬间，水花四溅，突然定格在空中。观众可以仔细欣赏每滴水珠和人物的姿势，定格画面让这一刻永恒。（场景：人物跳入水中的瞬间）
```

<details><summary>English translation</summary>

```text
The instant a person jumps into a swimming pool, water splashes in all directions and suddenly freezes in midair. The viewer can closely admire every droplet and the person's pose, and the freeze-frame makes this moment eternal. (Scene: the moment a person jumps into the water)
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L112) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000111.mp4)</sub>

### City square from day to night

Time-lapse prompt that names the sky colour sequence and the moment the lights come on.

```text
广场上的人群和交通快速流动，日落时天空的色彩从明亮到橙红再到深蓝。时间流逝，城市从白天进入夜晚，城市的灯光点亮，整个过程无缝连接，呈现出城市的活力。（场景：繁忙的城市广场）
```

<details><summary>English translation</summary>

```text
Crowds and traffic in the square flow rapidly, and at sunset the colors of the sky shift from bright to orange-red and then to deep blue. Time passes, the city goes from day into night, the city lights come on, and the whole process connects seamlessly, showing the city's vitality. (Scene: busy city square)
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L113) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000112.mp4)</sub>

### First-person walk on a forest trail

Gets a handheld point of view by asking for branches brushing past, leaf sounds and natural camera sway.

```text
观众以第一人称视角走在森林的小径上，树枝从身边擦过，地上的落叶发出沙沙的声音。视角自然摇晃，仿佛观众自己正在行走，带来沉浸式的体验。（场景：穿越森林的小路）
```

<details><summary>English translation</summary>

```text
The viewer walks along a forest trail from a first-person perspective, branches brushing past, fallen leaves on the ground rustling. The view sways naturally, as if the viewer were the one walking, delivering an immersive experience. (Scene: a small path through the forest)
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L114) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000113.mp4)</sub>

### 1950s sedan on a neon town street

The period look comes from consistent era details: car, neon signs, brickwork, costumes and sunset light.

```text
一辆经典的50年代轿车行驶在老式小镇街道上，夕阳照耀，橘黄色的光洒在复古的霓虹灯招牌和砖瓦建筑上，街边行人穿着复古服饰，背景有微微闪烁的霓虹灯。
```

<details><summary>English translation</summary>

```text
A classic 1950s sedan drives along the street of an old-fashioned small town, the setting sun shining, orange-yellow light spilling over retro neon signs and brick-and-tile buildings, passersby on the street dressed in vintage clothing, with faintly flickering neon lights in the background.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L117) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000116.mp4)</sub>

### Graffiti comes alive behind passers-by

A follow shot in which the wall art keeps changing behind the walkers, an effect that needs no cut.

```text
街道两旁的墙上布满了涂鸦和壁画，行人走过时，涂鸦中的图案仿佛在他们背后活了过来。镜头跟随他们的步伐，墙上的艺术作品不断变化，呈现出一种街头与艺术交融的动态画面。
```

<details><summary>English translation</summary>

```text
The walls on both sides of the street are covered with graffiti and murals, and as pedestrians walk by, the designs in the graffiti seem to come to life behind them. The camera follows their steps, the artworks on the walls keep changing, presenting a dynamic picture of the street and art blending together.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L125) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000124.mp4)</sub>

### Chef plates a candlelit French dish

Structures a food spot as plating action, slow-motion texture close-ups and a named final frame.

```text
厨师细致地在餐盘上摆盘，精致的法式烤鸭或牛排，佐以红酒酱汁，背景是柔和的烛光。展示刀叉切开肉质的细节，慢镜头特写美食的纹理和酱汁流淌。结束于成品菜整齐摆放在白色瓷盘中。
```

<details><summary>English translation</summary>

```text
A chef carefully plates a dish: refined French roast duck or steak with red wine sauce, soft candlelight in the background. Show the detail of a knife and fork cutting into the meat, with slow-motion close-ups of the food's texture and the flowing sauce. End on the finished dish neatly arranged on a white porcelain plate.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L14) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### Rising camera from street to skyline

One continuous camera move described from start to end point, with what enters the frame at each height.

```text
从地面仰视，镜头慢慢上升，上海环球金融中心的玻璃外墙在阳光下闪闪发光，随着镜头逐渐升高，周围的高楼和城市景观尽收眼底，最后镜头俯瞰整个上海天际线，展现现代都市的恢弘与繁华。
```

<details><summary>English translation</summary>

```text
Looking up from the ground, the camera slowly rises as the glass facade of the Shanghai World Financial Center glitters in the sun; as it climbs, the surrounding towers and cityscape come into view, and finally the camera looks down over the whole Shanghai skyline, showing the grandeur and bustle of a modern metropolis.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L32) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### New Year morning from lantern to dumplings

Chains several actions with ordering words (then, finally) to test whether a model follows the sequence.

```text
一个小男孩穿着红色新衣，在家门口挂起灯笼，接着放下灯笼，转身奔向厨房，与家人一起包饺子。最后，他拿起一个煮好的饺子，开心地吃下。
```

<details><summary>English translation</summary>

```text
A little boy in new red clothes hangs a lantern by the front door, then puts the lantern down, turns and runs to the kitchen to make dumplings with his family. Finally, he picks up a cooked dumpling and happily eats it.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L49) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### Writer's words turn into game world

Describes a gradual change from words to a 3D world, giving the model a clear before, during and after.

```text
一位作家在书房里写作，他的想象化作游戏角色的冒险情境。文字渐渐变成三维世界，书中的故事与互动游戏场景逐步重叠，形成文学与游戏的交汇。
```

<details><summary>English translation</summary>

```text
A writer works in his study, and his imagination turns into the adventures of game characters. The words gradually become a 3D world, and the story in the book overlaps step by step with interactive game scenes, where literature meets gaming.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L66) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### Weightless city ruins drifting in sky

Builds a surreal world by stating the broken physics rule and showing its effect on buildings, plants and people.

```text
天空中漂浮着破碎的城市废墟，建筑在失重的状态下缓慢旋转，植物从裂缝中生长出来，而城市的居民生活在这些漂浮的碎片上，仿佛重力已不再存在。
```

<details><summary>English translation</summary>

```text
Shattered city ruins float in the sky; buildings slowly rotate in weightlessness, plants grow out of the cracks, and the city's residents live on these floating fragments as if gravity no longer existed.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L71) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### Climbing an upside-down waterfall to clouds

Pairs an impossible image with a quest goal, so the shot has both spectacle and a reason to move.

```text
一片广阔的湖泊上，瀑布从湖底向上飞流直上，逆着重力喷向天空，最终消失在无尽的云层中。主角必须攀登这奇异的倒置瀑布，寻找隐藏在瀑布尽头的秘密。
```

<details><summary>English translation</summary>

```text
On a vast lake, a waterfall shoots upward from the lake bed, spraying into the sky against gravity and finally vanishing into endless clouds. The protagonist must climb this strange inverted waterfall to find the secret hidden at its end.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L74) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### Slow push into a gallery painting

A dolly-in that ends inside the picture, with the scene tagged in parentheses at the end.

```text
镜头从画廊的入口处缓慢推向墙上的一幅画，随着画面逐渐靠近，画的细节和质感开始显现。观众逐渐被吸引到画的世界中，仿佛走进了作品本身。（场景：画廊中的一幅画）
```

<details><summary>English translation</summary>

```text
The camera slowly pushes from the gallery entrance toward a painting on the wall; as it draws closer, the painting's details and texture emerge. The viewer is gradually drawn into the world of the painting, as if walking into the work itself. (Scene: a painting in a gallery)
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L110) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### Girl glimpsed through leaves in garden

One sentence controls composition: a foreground occluder first, then the subject only partly visible behind it.

```text
树叶挡住大部分画面，可以隐隐约约地看见一个女孩在花园里赏花。
```

<details><summary>English translation</summary>

```text
Leaves block most of the frame; a girl admiring flowers in a garden can be faintly seen.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L116) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### Expressionist dusk street full of unease

Conveys expressionism through concrete cues (burning sky, stretched outlines, grave faces) without naming the movement.

```text
黄昏时分，天空燃烧着橙红色的云朵，路人在昏暗的街道上快速行走，神情凝重。建筑物和树木的轮廓被夸张拉长，整个场景充满情绪化的张力，暗示着不安和焦虑的氛围。
```

<details><summary>English translation</summary>

```text
At dusk the sky burns with orange-red clouds; passers-by hurry along a dim street with grave expressions. The outlines of buildings and trees are exaggeratedly stretched, and the whole scene is charged with emotional tension, hinting at unease and anxiety.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L121) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### Lone walker in an empty white room

States minimalism as what is absent plus one sound cue, so the model does not fill the room with props.

```text
一个空旷的白色房间中，只有一个人缓缓走动，周围一切都极为简洁，没有多余的装饰。每一步都在回响，镜头专注于简单的线条和干净的背景，极简的动作与场景完美契合。
```

<details><summary>English translation</summary>

```text
In an empty white room only one person walks slowly; everything around is extremely plain, with no extra decoration. Every step echoes, the camera focuses on simple lines and a clean background, and the minimal movement fits the setting perfectly.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L126) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### Walking through a wildly colored forest

Asks for fauvist colour by describing unnatural hues, strong contrast and colours that intensify over time.

```text
一片色彩斑斓的森林中，鸟儿和动物以不合常理的亮丽色彩在奔跑和飞翔，树叶与天空的颜色对比强烈。一个人穿过森林，背景中的色彩不断增强，形成了大胆、粗放的视觉冲击。
```

<details><summary>English translation</summary>

```text
In a brightly colored forest, birds and animals run and fly in implausibly vivid hues, and the leaves contrast strongly with the sky. A person walks through the forest as the background colors keep intensifying, creating a bold, raw visual impact.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L127) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each.</sub>

### Camera orbits two men boxing

Image-to-video prompts need only motion and camera; the README reuses this one to compare motion_score 2, 5 and 20.

```text
两名男子在互相拳击，镜头环绕两人拍摄。
```

<details><summary>English translation</summary>

```text
Two men are boxing each other, with the camera orbiting around them.
```

</details>

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_real/H/008.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Handstand reveal pulling back to cliff

Orders the body movements step by step, then uses a pull-back to reveal the setting as a surprise.

```text
女子缓慢将双腿都伸直，然后将手臂也缓慢伸直，最终呈现出倒立的姿态，镜头缓慢拉远，展现出女子所处的环境为悬崖峭壁。
```

<details><summary>English translation</summary>

```text
The woman slowly straightens both legs, then slowly straightens her arms, ending in a handstand; the camera slowly pulls back to reveal that she is on a sheer cliff.
```

</details>

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_real/H/042.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Camera follows brush mixing two paints

Writes a precise process in order, naming colours and position, then assigns a follow camera.

```text
画笔蘸取了一些棕色颜料涂抹至画板中央，又蘸取了一些红色颜料涂抹至画板中央，最后画笔将两种颜料进行混合，镜头跟随画笔拍摄。
```

<details><summary>English translation</summary>

```text
A brush picks up some brown paint and applies it to the centre of the board, then picks up some red paint and applies it to the centre, and finally mixes the two paints, with the camera following the brush.
```

</details>

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_real/H/136.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Boat ride with two sequential camera pans

Two camera moves in sequence, each tied to what it should frame.

```text
小船向前驶去，镜头先向左上方摇，拍摄左边房屋，再向右上方摇，拍摄右边房屋。
```

<details><summary>English translation</summary>

```text
A small boat moves forward; the camera first pans up-left to film the house on the left, then pans up-right to film the house on the right.
```

</details>

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_real/V/056.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Soap bubble freezing crystal by crystal

Describes a slow physical change by its stages and its end state.

```text
泡泡上逐渐开始结冰，出现像雪花一样的冰晶，散布在气泡表面并逐渐生长变大，直到整个气泡都被冻结。
```

<details><summary>English translation</summary>

```text
Ice gradually starts to form on the bubble; snowflake-like crystals appear, spread across its surface and slowly grow until the whole bubble is frozen.
```

</details>

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_real/V/082.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Billiard shot followed into the pocket

Spells out cause and effect between two balls and tells the camera which one to follow.

```text
男子戳杆击球，白球击打蓝球后停住，蓝球继续滚动最终入洞，镜头跟随蓝球直至其滚入洞内。
```

<details><summary>English translation</summary>

```text
A man strikes with his cue; the white ball hits the blue ball and stops, the blue ball keeps rolling into the pocket, and the camera follows the blue ball until it drops in.
```

</details>

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_real/V/119.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Android girl assembles then blinks

A transformation followed by one small action that signals it has finished.

```text
女孩身上的机械结构逐渐被外壳和皮肤覆盖，最后完成时女孩眨眼。
```

<details><summary>English translation</summary>

```text
The mechanical structure on the girl's body is gradually covered by casing and skin, and when it is complete the girl blinks.
```

</details>

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_ani/V/058.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Moonset to sunrise shifting the shadows

Shows passing time through movements in the sky and the matching change in shadows.

```text
花朵随风摇晃，空中的明月向左边落下，然后右边升上来一轮太阳，人物的影子随着光影变化。
```

<details><summary>English translation</summary>

```text
Flowers sway in the wind; the bright moon in the sky sets to the left, then a sun rises on the right, and the character's shadow changes with the light.
```

</details>

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_ani/V/109.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Girl dissolves into streaming data

Gives a visual effect a starting point on the body and a clear ending.

```text
少女的身体从腰部逐渐化作数据流，消失在画面中。
```

<details><summary>English translation</summary>

```text
Starting from the waist, the girl's body gradually turns into a data stream and vanishes from the frame.
```

</details>

<sub>[Step-Video-TI2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/benchmark/Step-Video-TI2V-Eval/ti2v_eval_ani/V/076.txt?plain=1#L1) · [MIT](https://github.com/stepfun-ai/Step-Video-TI2V/blob/27f252d14eece208fcf3d13b5faf3e048047046f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (3)

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=stepfun_ai-304740">Global creators&#x27; 24-hour Step-Video relay film</a></b><br><sub>Step-Video T2V · @StepFun_ai · 🔖 6</sub><br>A montage of creator clips under captions that start with &#x27;Imagine&#x27;: a polar bear strumming a guitar, an astronaut playing with a red ball on the moon, a family dinner, a robed elder before terracotta warriors and dolphins leaping over a city. The end card says global creators made it with Step-Video in a 24-hour relay.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/StepFun_ai/status/1891524789442920741"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1891524253469794304/pu/img/VRC9Jz8AXwgWOa_z?format=webp&amp;name=small" alt="Blue-lit corps de ballet in one take" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=stepfun_ai-920741">Blue-lit corps de ballet in one take</a></b><br><sub>Step-Video T2V · @StepFun_ai · 🔖 38</sub><br>A lead ballerina in a white tutu dances on a blue-lit stage while two symmetrical rows of dancers move their arms in unison behind her. StepFun posted this silent 8-second clip to introduce Step-Video-T2V.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/StepFun_ai/status/1891527027624391148"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1891525794939416576/pu/img/jmyTctZpCwbtDq6K?format=webp&amp;name=small" alt="Glowing water takes the shape of a dolphin" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=stepfun_ai-391148">Glowing water takes the shape of a dolphin</a></b><br><sub>Step-Video · @StepFun_ai · 🔖 8</sub><br>A luminous splash forms a leaping dolphin against black, followed by a dolphin diving through clear blue water. StepFun shared the footage when it opened free access to Step-Video-T2V.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
