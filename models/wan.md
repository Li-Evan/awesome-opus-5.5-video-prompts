# Wan

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/wan.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=wan)

> Alibaba's video line. HappyWan makes up to 45 s with sound from up to 70 references; the older Wan 2.2 weights are open (Apache 2.0).

| | |
|---|---|
| **Latest** | HappyWan |
| **Released** | 2026-12-07 |
| **Status** | Available |
| **By** | Alibaba |
| **Where to use** | HappyWan site, Alibaba Cloud Model Studio; open Wan 2.2 |
| **Pricing** | API $0.05 / $0.10 / $0.20 per s (480p/720p/1080p); Wan 2.2 free |
| **Clip length** | 2-45 s; Wan 2.2 about 5 s |
| **Resolution** | 480p-1080p, 4K on Prime; 2.2: 480p/720p |
| **Sound** | HappyWan: dialogue, music, SFX; 2.2 text/image modes silent |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

Model Studio also sells Wan 3.0 (up to 30 s) and the older Wan 2.7 (2–15 s, 720p or 1080p). Neither Wan 3.0 nor HappyWan has open weights; the newest open releases are Wan 2.2 and add-ons such as Wan-Animate-2. The HappyWan API also bills input video seconds.

## How to prompt Wan

**Formula**

```text
[Video type, main event, tone].
References: @Image1 is [who], keep [face and clothes]. @Audio1 is [who]'s voice.
Overall: [place, time, weather]; [characters]; [light, colour, texture]; [music and ambience]. No subtitles.
Shot 1 (0:00–[0:08]): [subject] [action]; [shot size, camera move]; [dialogue or sound].
Shot 2 ([0:08]–[0:15]): [what happens next].
```

**Do**

- Call files by upload order (@Image1, @Video1, @Audio1) and say what to keep or ignore.
- For long clips, write shots with connected time ranges, each with action, camera and sound.
- Write exact dialogue and who says it; say when music comes in or fades.
- State exclusions plainly: 'No subtitles', 'No BGM', 'no cuts'.
- Image-to-video: describe only motion and camera; 'fixed camera' holds it still.
- Running open Wan 2.2, turn on prompt extension (--use_prompt_extend).

**Avoid**

- Staying silent about speech or music you don't want; the model adds its own.
- Overfilling a time range; actions bunch up and speech speeds up.
- Renaming uploads in the prompt; keep their @ labels.
- Asking standard HappyWan for 4K or HDR; only Prime offers them.

### Syntax examples

Written for this list to show the syntax; results will vary.

**HappyWan structure: overview, references, overall setup, timed shots.**

```text
A 20-second quiet comedy: an old fisherman loses a staring contest with a pelican on a wooden pier.
References: @Image1 is the fisherman; keep his face and green knit hat.
Overall: overcast afternoon, grey-green sea, soft light, documentary look; waves and creaking boards. No subtitles, no BGM.
Shot 1 (0:00–0:07): fixed wide shot. The pelican lands beside his bucket.
Shot 2 (0:07–0:14): alternating close-ups. Neither one blinks.
Shot 3 (0:14–0:20): he sighs, hands over a fish and mutters, "Fine. You win."
```

**Chinese labels such as @图1 are accepted.**

```text
一支 12 秒的温情短片：清晨，奶奶在阳台给孙女扎辫子。
素材：@图1 是奶奶，保留她的脸和花围裙。
整体设定：老居民楼阳台，清晨侧光，暖色写实；有鸟叫和楼下早点摊的声音；不要字幕，无BGM。
分镜1（0:00–0:06）：固定机位中景，孙女坐在小板凳上，奶奶在身后梳头。
分镜2（0:06–0:12）：缓缓推近两人的手和红头绳，奶奶轻声说："别动，马上就好。"
```

[Official guide ↗](https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-prompt-guide) · [Wan ↗](https://www.happywan.cn/)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Tabby kitten in a school uniform

Motion transfer: the text only describes the new character's look and a plain background, because the motion comes from a driving video.

```text
人物外观描述：一只银灰色虎斑纹的小猫，拥有圆润的脸庞、竖立的耳朵和巨大的圆形眼睛。它身穿一套深蓝色的制服套装，包括一件带有金色纽扣的西装外套和一条百褶裙。外套里面搭配着白色衬衫，领口处系着一个红色的蝴蝶结，袖口露出白色的衬衫边缘。背景描述：背景为纯白色，光线均匀明亮，无其他杂物或装饰。
```

<details><summary>English translation</summary>

```text
Character appearance: a small cat with silver-grey tabby stripes, a round face, upright ears and huge round eyes. It wears a navy-blue uniform set: a blazer with gold buttons and a pleated skirt. Under the blazer is a white shirt with a red bow at the collar, and white shirt cuffs show at the sleeves. Background: pure white, evenly and brightly lit, with no other objects or decorations.
```

</details>

<sub>[Wan-Animate 2 repository](https://github.com/Wan-Video/Wan-Animate-2/blob/3ad2fef7d61d6200c9c653e0fe47be7616b323f3/examples/demo1/prompt.txt#L1) · [Apache-2.0](https://github.com/Wan-Video/Wan-Animate-2/blob/3ad2fef7d61d6200c9c653e0fe47be7616b323f3/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Music-driven classical dance with amplitude tags

A dance-model prompt reads like labels: genre, clarity, average and peak movement size, while a music track drives the timing.

```text
一个人正在跳舞，舞蹈种类是古典舞,图像清晰程度高,人物动作平均幅度中等,人物动作最大幅度中等。
```

<details><summary>English translation</summary>

```text
A person is dancing; the dance type is classical dance, image clarity is high, the average size of the person's movements is medium, and the maximum size of their movements is medium.
```

</details>

<sub>[Wan-Dancer repository](https://github.com/Wan-Video/Wan-Dancer/blob/e6c87a94ec733230dac15b924c015f6e6501e618/gen_video/prompt/%E5%8F%A4%E5%85%B8%E8%88%9E_local.txt#L1) · [Apache-2.0](https://github.com/Wan-Video/Wan-Dancer/blob/e6c87a94ec733230dac15b924c015f6e6501e618/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Puppy in sunglasses sprinting on grass

Video-to-video example: the puppy prompt from the text-to-video step above it, with black sunglasses added, run over that first clip (denoising strength 0.7).

```text
纪实摄影风格画面，一只活泼的小狗戴着黑色墨镜在绿茵茵的草地上迅速奔跑。小狗毛色棕黄，戴着黑色墨镜，两只耳朵立起，神情专注而欢快。阳光洒在它身上，使得毛发看上去格外柔软而闪亮。背景是一片开阔的草地，偶尔点缀着几朵野花，远处隐约可见蓝天和几片白云。透视感鲜明，捕捉小狗奔跑时的动感和四周草地的生机。中景侧面移动视角。
```

<details><summary>English translation</summary>

```text
Documentary-photography style: a lively puppy wearing black sunglasses runs fast across a lush green lawn. The puppy has a tan coat, wears black sunglasses, has both ears pricked up and looks focused and cheerful. Sunlight falls on it, making its fur look especially soft and shiny. Behind it is an open meadow dotted with a few wildflowers, with blue sky and a few white clouds faintly visible in the distance. Strong sense of perspective, capturing the energy of the puppy's run and the liveliness of the surrounding grass. Medium shot, tracking from the side.
```

</details>

<sub>[DiffSynth-Studio (ModelScope)](https://github.com/modelscope/DiffSynth-Studio/blob/7e0e5171c47404a6d1fc26f994253f7bd1adf2f3/examples/wanvideo/model_inference/Wan2.1-T2V-1.3B.py#L29) · [Apache-2.0](https://github.com/modelscope/DiffSynth-Studio/blob/7e0e5171c47404a6d1fc26f994253f7bd1adf2f3/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Astronaut rides a robot horse on Mars

States that the rider faces the camera, then layers ground, gait detail, sky and mood into one clear sci-fi image.

```text
一名宇航员身穿太空服，面朝镜头骑着一匹机械马在火星表面驰骋。红色的荒凉地表延伸至远方，点缀着巨大的陨石坑和奇特的岩石结构。机械马的步伐稳健，扬起微弱的尘埃，展现出未来科技与原始探索的完美结合。宇航员手持操控装置，目光坚定，仿佛正在开辟人类的新疆域。背景是深邃的宇宙和蔚蓝的地球，画面既科幻又充满希望，让人不禁畅想未来的星际生活。
```

<details><summary>English translation</summary>

```text
An astronaut in a spacesuit rides a mechanical horse toward the camera across the surface of Mars. The barren red ground stretches into the distance, dotted with huge craters and strange rock formations. The mechanical horse strides steadily, kicking up faint dust, a perfect blend of future technology and raw exploration. The astronaut holds a control device, eyes resolute, as if opening up a new frontier for humankind. In the background are deep space and the blue Earth; the image is both science fiction and full of hope, inviting daydreams of interstellar life.
```

</details>

<sub>[DiffSynth-Studio (ModelScope)](https://github.com/modelscope/DiffSynth-Studio/blob/7e0e5171c47404a6d1fc26f994253f7bd1adf2f3/examples/wanvideo/model_inference/Wan2.1-T2V-14B.py#L20) · [Apache-2.0](https://github.com/modelscope/DiffSynth-Studio/blob/7e0e5171c47404a6d1fc26f994253f7bd1adf2f3/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Pull back from a withered flower

With both end frames given, one short line only needs to name the move between them: a gradual pull-back.

```text
写实风格，一个女生手持枯萎的花站在花园中，镜头逐渐拉远，记录下花园的全貌。
```

<details><summary>English translation</summary>

```text
Realistic style: a girl holding a withered flower stands in a garden; the camera gradually pulls back to take in the whole garden.
```

</details>

<sub>[DiffSynth-Studio (ModelScope)](https://github.com/modelscope/DiffSynth-Studio/blob/7e0e5171c47404a6d1fc26f994253f7bd1adf2f3/examples/wanvideo/model_inference/Wan2.1-FLF2V-14B-720P.py#L28) · [Apache-2.0](https://github.com/modelscope/DiffSynth-Studio/blob/7e0e5171c47404a6d1fc26f994253f7bd1adf2f3/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Talking portrait with waving hands

Audio-driven portrait: the speech comes from the audio file, and the text only directs how much the body moves while talking.

```text
The person is speaking enthusiastically, with their hands continuously waving.
```

<sub>[FantasyTalking (Fantasy-AMAP, Alibaba)](https://github.com/Fantasy-AMAP/fantasy-talking/blob/8c2d0c9ce2441eb02b5cf1c10d23dbab5ce06677/README.md?plain=1#L61) · [Apache-2.0](https://github.com/Fantasy-AMAP/fantasy-talking/blob/8c2d0c9ce2441eb02b5cf1c10d23dbab5ce06677/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Six-beat beekeeping lesson for a frightened son

Repeats the full character description whenever people are on screen, so identity survives prompt switches; beat five is a macro cutaway with no people.

```text
{"prompts": ["A beekeeper in her 40s, with a calm and gentle demeanor, is working in a sunny meadow filled with wildflowers. She is wearing a full protective white bee suit with a mesh hood, which obscures her face. She is holding a wooden frame covered with a teeming, buzzing mass of honeybees, examining the health of the hive. The air is filled with the low, constant hum of the bees and the sweet, waxy smell of honey. Her movements are slow and deliberate, a peaceful dance with thousands of tiny creatures.", "A beekeeper in her 40s, with a calm demeanor and wearing a full protective white bee suit with a mesh hood, is inspecting a hive. A young boy, about 8 years old, wearing a full protective white bee suit with a mesh hood, which obscures his face, is standing at a safe distance. He is clearly terrified of the buzzing insects. He is the beekeeper's son, and today is his first, very reluctant, lesson in the family business.", "The beekeeper in her 40s, with a calm demeanor and wearing a full protective white bee suit with a mesh hood, sees her son, a young boy about 8 years old, wearing a full protective white bee suit with a mesh hood. She puts the bee-covered frame carefully back in the hive and walks over to him. She kneels down and speaks to him in a calm, reassuring voice through her veil, telling him that the bees can sense his fear and that the suit will protect him. She tries to soothe his panic with her gentle confidence.", "The beekeeper in her 40s, with a calm demeanor and wearing a full protective white bee suit with a mesh hood, takes her son, a young boy about 8 years old, wearing a full protective white bee suit with a mesh hood, by his gloved hand. She leads him slowly towards the hive. She takes out a frame that has only a few bees on it and holds it up for him to see. She points out the queen bee, and the boy, his fear momentarily replaced by curiosity, leans in for a closer, still-hesitant look.", "The camera moves in for an extreme close-up, macro shot of the honeycomb. The shot focuses on the perfect, hexagonal wax cells. Some cells are filled with glistening, golden honey, while others contain the small, white larvae of baby bees. A few worker bees are visible in sharp detail, their fuzzy bodies covered in yellow pollen. The shot is a mesmerizing look at the intricate, beautiful, and highly organized world of the bee colony. The beekeepers are not in the frame.", "The camera pulls back to a medium shot. The beekeeper in her 40s, with a calm demeanor and wearing a full protective white bee suit with a mesh hood, is showing her son, a young boy about 8 years old, wearing a full protective white bee suit with a mesh hood, how to use the smoker to puff cool smoke and calm the bees. The boy's terror has subsided, and he is now watching with focused, if still slightly nervous, attention. The first, difficult step in overcoming his fear has been taken."]}
```

<sub>[MemFlow (Kling Team research, built on Wan 2.1)](https://github.com/KlingAIResearch/MemFlow/blob/7ed514771f5add2af7cc60889e8310ce2b70ab1e/prompts/interactive_example.jsonl?plain=1#L1) · [Apache-2.0](https://github.com/KlingAIResearch/MemFlow/blob/7ed514771f5add2af7cc60889e8310ce2b70ab1e/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Cartoon mouse, cat and a cheese castle

A six-beat comic arc (setup, intruder, standoff, peak, twist, warm ending) that restates the setting and characters each time.

```text
{"prompts": ["A cartoon mouse with large ears and overalls is carefully stacking cheese blocks to build a castle on a kitchen floor. The kitchen is brightly colored and stylized. The castle is almost complete.", "The cartoon mouse building a cheese castle on the kitchen floor is interrupted by a sleek cartoon cat with a mischievous grin, who peeks around the corner of the kitchen counter. The cheese castle looks delicious.", "The cartoon mouse and the cartoon cat are on the kitchen floor. The mouse stands defensively in front of his cheese castle as the cat slowly saunters closer, licking its lips. The kitchen is bright.", "The cartoon mouse on the kitchen floor bravely squeaks at the cartoon cat, who is now towering over the cheese castle. The cat simply smirks and raises a paw.", "The cartoon mouse on the kitchen floor closes its eyes, expecting the worst, but the cartoon cat gently places a final, tiny block of cheese on the very top of the castle, completing it. The mouse opens its eyes in shock.", "The cartoon mouse and the cartoon cat sit side-by-side on the kitchen floor, admiring the now-complete cheese castle. The cat gives the mouse a friendly wink, and the mouse offers the cat a piece of cheese."]}
```

<sub>[MemFlow (Kling Team research, built on Wan 2.1)](https://github.com/KlingAIResearch/MemFlow/blob/7ed514771f5add2af7cc60889e8310ce2b70ab1e/prompts/interactive_benchmark.jsonl?plain=1#L8) · [Apache-2.0](https://github.com/KlingAIResearch/MemFlow/blob/7ed514771f5add2af7cc60889e8310ce2b70ab1e/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Five-shot castle wizard ritual outline

The short user-side input before recaptioning: global scene and style, then one action per numbered shot.

```text
Global scene: Medieval Castle Magic Ritual. Global style: Moonlit magic, medieval gothic. Shot 1: The wizard stands in the moonlit castle courtyard, surrounded by ancient oil lamps. Shot 2: The wizard raises the staff, its crystal tip emitting blue light. Shot 3: The crystal's light intensifies, forming a complex magical circle. Shot 4: The wizard plants the staff, cracks spreading across the ground. Shot 5: An energy vortex forms above as the staff illuminates the entire courtyard.
```

<sub>[MultiShotMaster (Kling Team research, built on Wan 2.1)](https://github.com/KlingAIResearch/MultiShotMaster/blob/1df812dda262639e4a3ca6e4a1da9000b0a8e124/infer_multishot_with_recaption_example.py#L66) · [Apache-2.0](https://github.com/KlingAIResearch/MultiShotMaster/blob/1df812dda262639e4a3ca6e4a1da9000b0a8e124/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Kitchen scene with woman and tabby cat

Defines numbered subjects once in a global caption, then writes each shot's action, background and camera with the same labels.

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

<sub>[MultiShotMaster (Kling Team research, built on Wan 2.1)](https://github.com/KlingAIResearch/MultiShotMaster/blob/1df812dda262639e4a3ca6e4a1da9000b0a8e124/toy_cases/toy_captions/test_case_4.json#L1-L8) · [Apache-2.0](https://github.com/KlingAIResearch/MultiShotMaster/blob/1df812dda262639e4a3ca6e4a1da9000b0a8e124/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Girl photographs her dog among daisies

A subject-to-video prompt that restates the reference images' colours and details so the model can match them.

```text
暖阳漫过草地，扎着双马尾、头戴绿色蝴蝶结、身穿浅绿色连衣裙的小女孩蹲在盛开的雏菊旁。她身旁一只棕白相间的狗狗吐着舌头，毛茸茸尾巴欢快摇晃。小女孩笑着举起黄红配色、带有蓝色按钮的玩具相机，将和狗狗的欢乐瞬间定格。
```

<details><summary>English translation</summary>

```text
Warm sunlight washes over the grass; a little girl with twin ponytails, a green bow and a light green dress crouches beside blooming daisies. Next to her, a brown-and-white dog hangs out its tongue, its fluffy tail wagging happily. Smiling, the girl raises a yellow-and-red toy camera with blue buttons to freeze the joyful moment with the dog.
```

</details>

<sub>[Phantom subject-to-video examples](https://github.com/Phantom-video/Phantom/blob/bd84b602dcc949e23c89cbbf266b6f5975f2f025/infer.sh#L6) · [Apache-2.0](https://github.com/Phantom-video/Phantom/blob/bd84b602dcc949e23c89cbbf266b6f5975f2f025/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Old man and girl stroll past snowy cottage

Scene, elder and child from three reference images are each described distinctly, then joined by one simple action.

```text
在被冰雪覆盖，周围盛开着粉色花朵，有蝴蝶飞舞，屋内透出暖黄色灯光的梦幻小屋场景下，一位头发灰白、穿着深绿色上衣的老人牵着梳着双丸子头、身着中式传统服饰、外披白色毛绒衣物的小女孩的手，缓缓前行，画面温馨宁静。
```

<details><summary>English translation</summary>

```text
In a dreamlike scene of a snow-covered cottage with pink flowers blooming around it, butterflies fluttering and warm yellow light glowing from inside, a grey-haired old man in a dark green top holds the hand of a little girl with double buns, traditional Chinese clothes and a white fluffy wrap, and they walk slowly forward; the mood is warm and peaceful.
```

</details>

<sub>[Phantom subject-to-video examples](https://github.com/Phantom-video/Phantom/blob/bd84b602dcc949e23c89cbbf266b6f5975f2f025/infer.sh#L18) · [Apache-2.0](https://github.com/Phantom-video/Phantom/blob/bd84b602dcc949e23c89cbbf266b6f5975f2f025/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Cartoon grandpa lifts a steaming cup

Names every referenced item with its colour and ends by restating the cartoon style.

```text
一位戴着黄色帽子、身穿黄色上衣配棕色背带的卡通老爷爷，在装饰有粉色和蓝色桌椅、悬挂着彩色吊灯且摆满彩色圆球装饰的清新卡通风格咖啡馆里，端起一只蓝色且冒着热气的咖啡杯，画面风格卡通、清新。
```

<details><summary>English translation</summary>

```text
A cartoon grandpa in a yellow hat and a yellow top with brown suspenders, in a fresh cartoon-style café with pink and blue tables and chairs, colorful hanging lamps and colorful ball decorations, picks up a steaming blue coffee cup; the visual style is cartoon and fresh.
```

</details>

<sub>[Phantom subject-to-video examples](https://github.com/Phantom-video/Phantom/blob/bd84b602dcc949e23c89cbbf266b6f5975f2f025/infer.sh#L46) · [Apache-2.0](https://github.com/Phantom-video/Phantom/blob/bd84b602dcc949e23c89cbbf266b6f5975f2f025/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Tiny sailboat fighting a storm

One subject, then storm details stacked around it, ending with a push-in and a close-up.

```text
狂风巨浪的大海，镜头缓缓推进，一艘渺小的帆船在汹涌的波涛中挣扎漂荡。海面上白沫翻滚，帆船时隐时现，仿佛随时可能被巨浪吞噬。天空乌云密布，雷声轰鸣，海鸥在空中盘旋尖叫。帆船上的人们紧紧抓住缆绳，努力保持平衡。画面风格写实，充满紧张和动感。近景特写，强调风浪的冲击力和帆船的摇晃
```

<details><summary>English translation</summary>

```text
A sea with raging winds and giant waves, the camera slowly pushes in, a tiny sailboat struggles and drifts among the surging swells. White foam churns across the surface, and the sailboat keeps vanishing and reappearing, as if it could be swallowed by a huge wave at any moment. The sky is thick with dark clouds, thunder rumbles, and seagulls circle and screech in the air. The people on the sailboat cling tightly to the ropes, struggling to keep their balance. Realistic visual style, full of tension and movement. Tight close-up, emphasizing the impact of the wind and waves and the rocking of the sailboat.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L6) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/txt2vid/out_video.mp4)</sub>

### Off-road radio call, extended from a first frame

Describes the man and the dusty car already in the first frame, then moves the camera to his face.

```text
纪实摄影风格，前景是一位中国越野爱好者坐在越野车上，手持车载电台正在进行通联。他五官清晰，表情专注，眼神坚定地望向前方。越野车停在户外，车身略显脏污，显示出经历过的艰难路况。镜头从车外缓缓拉近，最后定格在人物的面部特写上，展现出他的坚定与热情。中景到近景，动态镜头运镜。
```

<details><summary>English translation</summary>

```text
Documentary photography style, in the foreground a Chinese off-road enthusiast sits in an off-road vehicle, holding a vehicle-mounted radio and making radio contact. His facial features are distinct, his expression focused, his eyes gazing resolutely ahead. The off-road vehicle is parked outdoors, its body somewhat dirty, showing the rough road conditions it has been through. The camera slowly moves in from outside the vehicle and finally freezes on a close-up of his face, showing his determination and passion. Medium shot to medium close-up, dynamic camera movement.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_pipeline.sh#L3) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/firstframe/out_video.mp4)</sub>

### Golden phoenix over a neon city

Inpainting: the new creature is described in detail, then how the city below reacts to it.

```text
一只巨大的金色凤凰从繁华的城市上空展翅飞过，羽毛如火焰般璀璨，闪烁着温暖的光辉，翅膀雄伟地展开。凤凰高昂着头，目光炯炯，轻轻扇动翅膀，散发出淡淡的光芒。下方是熙熙攘攘的市中心，人群惊叹，车水马龙，红蓝两色的霓虹灯在夜空下闪烁。镜头俯视城市街道，捕捉这一壮丽的景象，营造出既神秘又辉煌的氛围。
```

<details><summary>English translation</summary>

```text
A giant golden phoenix spreads its wings and flies over a bustling city, its feathers as dazzling as flames, shimmering with a warm radiance, its wings majestically unfurled. The phoenix holds its head high, its eyes bright and piercing, gently beating its wings and giving off a faint glow. Below is a teeming city center, where the crowds gasp in awe, traffic streams endlessly, and red and blue neon lights flash beneath the night sky. The camera looks down on the city streets, capturing this magnificent sight and creating an atmosphere that is both mysterious and glorious.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L12) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/inpainting/out_video.mp4)</sub>

### Xi'an city wall rebuilt as ancient Chang'an

Outpainting that chains a transformation: style, drone view, a trigger moment, then a wide-to-close move.

```text
赛博朋克风格，无人机俯瞰视角下的现代西安城墙，镜头穿过永宁门时泛起金色涟漪，城墙砖块化作数据流重组为唐代长安城。周围的街道上流动的人群和飞驰的机械交通工具交织在一起，现代与古代的交融，城墙上的灯光闪烁，形成时空隧道的效果。全息投影技术展现历史变迁，粒子重组特效细腻逼真。大远景逐渐过渡到特写，聚焦于城门特效。
```

<details><summary>English translation</summary>

```text
Cyberpunk style, the modern Xi'an City Wall seen from a drone's bird's-eye view; as the camera passes through Yongning Gate, golden ripples spread, and the bricks of the wall turn into data streams that reassemble into the Tang-dynasty city of Chang'an. On the surrounding streets, flowing crowds and speeding mechanical vehicles interweave, a fusion of the modern and the ancient, and the lights on the city wall flicker, forming a time-tunnel effect. Holographic projection technology presents the changes of history, and the particle reassembly effects are delicate and lifelike. An extreme long shot gradually transitions to a close-up, focusing on the city gate effects.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L15) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/outpainting/out_video.mp4)</sub>

### Cherry tomato splashing into milk

Locks one instant with slow motion, red-on-white contrast, a plain backdrop and a top-down view.

```text
纪实摄影风格，一颗鲜红的小番茄缓缓落入盛着牛奶的玻璃杯中，溅起晶莹的水花。画面以慢镜头捕捉这一瞬间，水花在空中绽放，形成美丽的弧线。玻璃杯中的牛奶纯白，番茄的鲜红与之形成鲜明对比。背景简洁，突出主体。近景特写，垂直俯视视角，展现细节之美。
```

<details><summary>English translation</summary>

```text
Documentary photography style, a bright red cherry tomato slowly drops into a glass filled with milk, kicking up a glistening splash. The footage captures this instant in slow motion, the splash blooming in midair and forming beautiful arcs. The milk in the glass is pure white, and the bright red of the tomato stands in sharp contrast to it. A simple, clean background makes the subject stand out. Tight close-up, straight top-down view, showing the beauty of the details.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L21) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/flow/out_video.mp4)</sub>

### Colourising a smiling girl among autumn leaves

For colourising grey footage the prompt names every colour, from the yellow dress to the red leaves.

```text
镜头缓缓向右平移，身穿淡黄色坎肩长裙的长发女孩面对镜头露出灿烂的漏齿微笑。她的长发随风轻扬，眼神明亮而充满活力。背景是秋天红色和黄色的树叶，阳光透过树叶的缝隙洒下斑驳光影，营造出温馨自然的氛围。画面风格清新自然，仿佛夏日午后的一抹清凉。中景人像，强调自然光效和细腻的皮肤质感。
```

<details><summary>English translation</summary>

```text
The camera slowly trucks to the right as a long-haired girl in a pale yellow sleeveless long dress faces the camera and flashes a radiant, toothy smile. Her long hair lifts gently in the wind, and her eyes are bright and full of vitality. The background is red and yellow autumn leaves, with sunlight filtering through gaps in the foliage and casting dappled light and shadow, creating a warm, natural atmosphere. The visual style is fresh and natural, like a touch of coolness on a summer afternoon. Medium-shot portrait, emphasizing natural lighting effects and delicate skin texture.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L24) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/gray/out_video.mp4)</sub>

### Family party under the palm trees

A pose video drives the movement, so the text covers who is there, what each age group does and the light.

```text
在一个热带的庆祝派对上，一家人围坐在椰子树下的长桌旁。桌上摆满了异国风味的美食。长辈们愉悦地交谈，年轻人兴奋地举杯碰撞，孩子们在沙滩上欢乐奔跑。背景中是湛蓝的海洋和明亮的阳光，营造出轻松的气氛。镜头以动态中景捕捉每个开心的瞬间，温暖的阳光映照着他们幸福的面庞。
```

<details><summary>English translation</summary>

```text
At a tropical celebration party, a family sits around a long table under the coconut palms. The table is laden with exotic delicacies. The elders chat happily, the young people excitedly raise and clink their glasses, and the children run joyfully on the beach. In the background are the azure ocean and bright sunshine, creating a relaxed mood. The camera captures every happy moment in dynamic medium shots, with warm sunlight shining on their blissful faces.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L27) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/pose/out_video.mp4)</sub>

### Parent bird feeding its chick at the nest

Tells the actions as an ordered sequence with a fixed camera, which suits box-layout control.

```text
视频展示了一只成鸟在树枝上的巢中喂养它的幼鸟。成鸟在喂食的过程中，幼鸟张开嘴巴等待食物。随后，成鸟飞走，幼鸟继续等待。成鸟再次飞回，带回食物喂养幼鸟。整个视频的拍摄角度固定，聚焦于巢穴和鸟类的互动，背景是模糊的绿色植被，强调了鸟类的自然行为和生态环境。
```

<details><summary>English translation</summary>

```text
The video shows an adult bird feeding its young in a nest on a tree branch. As the adult bird feeds them, the young open their mouths, waiting for food. Then the adult bird flies away, and the young keep waiting. The adult bird flies back again, bringing food to feed the young. The camera angle is fixed throughout the video, focusing on the nest and the interaction between the birds, with a blurred background of green vegetation, highlighting the birds' natural behavior and ecological environment.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L33) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/layout/out_video.mp4)</sub>

### Silver-haired elf elder waving in a palace

With a reference face, the text restates the key looks and adds the setting and an orbiting camera.

```text
视频展示了一位长着尖耳朵的老人，他有一头银白色的长发和小胡子，穿着一件色彩斑斓的长袍，内搭金色衬衫，散发出神秘与智慧的气息。背景为一个华丽宫殿的内部，金碧辉煌。灯光明亮，照亮他脸上的神采奕奕。摄像机旋转动态拍摄，捕捉老人轻松挥手的动作。
```

<details><summary>English translation</summary>

```text
The video shows an old man with pointed ears. He has long silver-white hair and a small mustache, and wears a multicolored long robe over a golden shirt, exuding an air of mystery and wisdom. The background is the interior of an ornate palace, gleaming with golden magnificence. The lighting is bright, illuminating the glowing vitality on his face. The camera rotates in a dynamic shot, capturing the old man's relaxed wave.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L36) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/face/out_video.mp4)</sub>

### Swap in a lavender-haired rider on the grassland

Names the outfit, the 3D-model look and a fixed camera so the swapped-in rider blends in.

```text
视频展示了一个人在宽阔的草原上骑马。他有淡紫色长发，穿着传统服饰白上衣黑裤子，动画建模画风，看起来像是在进行某种户外活动或者是在进行某种表演。背景是壮观的山脉云的天空，给人一种宁静而广阔的感觉。整个视频的拍摄角度是固定的，重点展示了骑手和他的马。
```

<details><summary>English translation</summary>

```text
The video shows a person riding a horse on a wide grassland. He has long light purple hair and wears traditional attire, a white top and black trousers, in a 3D-modeled animation art style, and he appears to be engaged in some kind of outdoor activity or giving some kind of performance. The background is spectacular mountain ranges and a sky with clouds, giving a sense of tranquility and vastness. The camera angle is fixed throughout the video, focusing on the rider and his horse.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L45) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0.</sub>

### Oil-painting woman puts on heart sunglasses

One small, clear action with one new prop, kept in a classic oil-painting look with a locked camera.

```text
古典油画风格，背景是一条河边，画面中央一位成熟优雅的女人，穿着长裙坐在椅子上。她双手从怀里取出打开的红色心形墨镜戴上。固定机位。
```

<details><summary>English translation</summary>

```text
Classical oil painting style, the background is a riverside, in the center of the frame a mature, elegant woman in a long dress sits on a chair. With both hands she takes a pair of unfolded red heart-shaped sunglasses from her bosom and puts them on. Static camera.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L48) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/expand_anything/out_video.mp4)</sub>

### Group photo in a floating sky city

Depth-controlled restyle: the source video's depth fixes the composition while the text supplies a new world, mood and camera pull-back.

```text
一群年轻人在天空之城拍摄集体照。画面中，一对年轻情侣手牵手，轻声细语，相视而笑，周围是飞翔的彩色热气球和闪烁的星星，营造出浪漫的氛围。天空中，暖阳透过飘浮的云朵，洒下斑驳的光影。镜头以近景特写开始，随着情侣间的亲密互动，缓缓拉远。
```

<details><summary>English translation</summary>

```text
A group of young people take a group photo in a city in the sky. In the frame, a young couple hold hands, whisper and smile at each other, surrounded by flying colorful hot-air balloons and twinkling stars, creating a romantic mood. In the sky, warm sunlight filters through drifting clouds, casting dappled light and shadow. The shot starts as a tight close-up and slowly pulls back as the couple share their tender moment.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L18) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0.</sub>

### Neon drone skims Xi'an's ancient wall

Scribble-controlled video: the words add the color, surreal style and cut to brick texture that line art cannot express.

```text
画面中荧光色彩的无人机从极低空高速掠过超现实主义风格的西安古城墙，尘埃反射着阳光。镜头快速切换至城墙上的砖石特写，阳光温暖地洒落，勾勒出每一块砖块的细腻纹理。整体画质清晰华丽，运镜流畅如水。
```

<details><summary>English translation</summary>

```text
A drone in fluorescent colors skims at very low altitude and high speed over a surrealist version of Xi'an's ancient city wall, dust catching the sunlight. The shot quickly switches to a close-up of the bricks on the wall, warm sunlight falling on them and tracing the fine texture of every brick. Crisp, gorgeous image quality; camera movement as fluid as water.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L30) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0.</sub>

### Brown dog shaking its head on sofa

Image-to-video writing: one action for the subject, then what is already behind it and the light.

```text
一只棕色的狗摇着头，坐在舒适房间里的浅色沙发上。在狗的后面，架子上有一幅镶框的画，周围是粉红色的花朵。房间里柔和温暖的灯光营造出舒适的氛围。
```

<details><summary>English translation</summary>

```text
A brown dog shakes its head while sitting on a light-colored sofa in a cozy room. Behind the dog there is a framed picture on a shelf, surrounded by pink flowers. Soft, warm lighting in the room creates a comfortable mood.
```

</details>

<sub>[VideoX-Fun (Alibaba PAI)](https://github.com/aigc-apps/VideoX-Fun/blob/dca3c6db1c70bf3fda48064534695d6a4c6d11f7/examples/wan2.1_fun/predict_i2v.py#L113) · [Apache-2.0](https://github.com/aigc-apps/VideoX-Fun/blob/dca3c6db1c70bf3fda48064534695d6a4c6d11f7/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Swap the dog for a rabbit

Mask editing: the scene sentences match the dog example and only the subject and its action change, so the new animal fits the same room.

```text
一只棕色的兔子舔了一下它的舌头，坐在舒适房间里的浅色沙发上。在兔子的后面，架子上有一幅镶框的画，周围是粉红色的花朵。房间里柔和温暖的灯光营造出舒适的氛围。
```

<details><summary>English translation</summary>

```text
A brown rabbit gives a lick with its tongue while sitting on a light-colored sofa in a cozy room. Behind the rabbit there is a framed picture on a shelf, surrounded by pink flowers. Soft, warm lighting in the room creates a comfortable mood.
```

</details>

<sub>[VideoX-Fun (Alibaba PAI)](https://github.com/aigc-apps/VideoX-Fun/blob/dca3c6db1c70bf3fda48064534695d6a4c6d11f7/examples/wan2.2_vace_fun/predict_v2v_mask.py#L127) · [Apache-2.0](https://github.com/aigc-apps/VideoX-Fun/blob/dca3c6db1c70bf3fda48064534695d6a4c6d11f7/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### White dress twirling in a garden

Control-video dance: the driving clip sets the steps while the text dresses the dancer and fills the garden around her.

```text
在这个阳光明媚的户外花园里，美女身穿一袭及膝的白色无袖连衣裙，裙摆在她轻盈的舞姿中轻柔地摆动，宛如一只翩翩起舞的蝴蝶。阳光透过树叶间洒下斑驳的光影，映衬出她柔和的脸庞和清澈的眼眸，显得格外优雅。仿佛每一个动作都在诉说着青春与活力，她在草地上旋转，裙摆随之飞扬，仿佛整个花园都因她的舞动而欢愉。周围五彩缤纷的花朵在微风中摇曳，玫瑰、菊花、百合，各自释放出阵阵香气，营造出一种轻松而愉快的氛围。
```

<details><summary>English translation</summary>

```text
In this sunny outdoor garden, a beautiful woman wears a knee-length white sleeveless dress whose hem sways gently with her light dance steps, like a fluttering butterfly. Sunlight filters through the leaves in dappled patches, setting off her soft face and clear eyes and making her look especially elegant. As if every movement spoke of youth and vitality, she spins on the grass, her skirt flying, as though the whole garden rejoices in her dance. Colorful flowers around her sway in the breeze, roses, chrysanthemums and lilies each giving off waves of fragrance, creating a relaxed and cheerful mood.
```

</details>

<sub>[VideoX-Fun (Alibaba PAI)](https://github.com/aigc-apps/VideoX-Fun/blob/dca3c6db1c70bf3fda48064534695d6a4c6d11f7/examples/wan2.1_fun/predict_v2v_control.py#L116) · [Apache-2.0](https://github.com/aigc-apps/VideoX-Fun/blob/dca3c6db1c70bf3fda48064534695d6a4c6d11f7/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Poetic camera dance by the sea

Subject-to-video prompt written like a prose poem, with no audio input: two reference images are passed in and the text walks through each gesture with the camera in order.

```text
海风作曲，浪花打拍。她握着一台亮黄色相机，双臂如翼般舒展流转。双手托举相机，在胸前划出轻柔的圆弧，时而高举过肩，迎向天际的光晕，时而缓缓贴近心口，倾听快门低语般的节奏。紫色长发在风中扬起，拂过肩头，仿佛与镜头共舞。她的目光随取景框游走，每一次微倾与回旋，都让镜头掠过海天相接的边际、摇曳的花丛。最后，呼吸一凝，稳稳对准水中倒影，轻轻按下快门——将风、光与心动，悄然收藏。
```

<details><summary>English translation</summary>

```text
The sea breeze composes, the waves keep time. Holding a bright yellow camera, she sweeps her arms open like wings. Cradling the camera in both hands, she traces soft arcs in front of her chest, now raising it above her shoulder toward the glow on the horizon, now drawing it slowly close to her heart to hear the shutter's whispered rhythm. Long purple hair lifts in the wind and brushes her shoulders, as if dancing with the lens. Her gaze drifts with the viewfinder; each slight tilt and turn sends the lens across the line where sea meets sky and over the swaying flowers. At last she holds her breath, aims steadily at the reflection in the water and gently presses the shutter, quietly keeping the wind, the light and the flutter of her heart.
```

</details>

<sub>[VideoX-Fun (Alibaba PAI)](https://github.com/aigc-apps/VideoX-Fun/blob/dca3c6db1c70bf3fda48064534695d6a4c6d11f7/examples/wan2.2_vace_fun/predict_s2v.py#L127) · [Apache-2.0](https://github.com/aigc-apps/VideoX-Fun/blob/dca3c6db1c70bf3fda48064534695d6a4c6d11f7/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Little blue bird takes off (first and last frame)

With both end frames given, the text only describes the flight in between and the low camera angle.

```text
CG animation style, a small blue bird takes off from the ground, flapping its wings. The bird’s feathers are delicate, with a unique pattern on its chest. The background shows a blue sky with white clouds under bright sunshine. The camera follows the bird upward, capturing its flight and the vastness of the sky from a close-up, low-angle perspective.
```

<sub>[Wan 2.1 repository](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/README.md?plain=1#L433) · [Apache-2.0](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/LICENSE.txt) · Prompts copied unchanged from the README commands. Examples shared with Wan 2.2 are not repeated here. © the Wan team (Alibaba), Apache-2.0. · [▶ Sample clip](https://github.com/user-attachments/assets/d37c589f-4b0f-4aef-bbf8-be854bee78b2)</sub>

### Girl and a cartoon snake celebrate New Year

A multi-reference prompt that joins both subjects in one action, then adds festive props and light.

```text
在一个欢乐而充满节日气氛的场景中，穿着鲜艳红色春服的小女孩正与她的可爱卡通蛇嬉戏。她的春服上绣着金色吉祥图案，散发着喜庆的气息，脸上洋溢着灿烂的笑容。蛇身呈现出亮眼的绿色，形状圆润，宽大的眼睛让它显得既友善又幽默。小女孩欢快地用手轻轻抚摸着蛇的头部，共同享受着这温馨的时刻。周围五彩斑斓的灯笼和彩带装饰着环境，阳光透过洒在她们身上，营造出一个充满友爱与幸福的新年氛围。
```

<details><summary>English translation</summary>

```text
In a joyful scene filled with a festive atmosphere, a little girl in a bright red Spring Festival outfit is playing with her cute cartoon snake. Her Spring Festival outfit is embroidered with golden auspicious patterns, giving off a festive air, and her face is beaming with a radiant smile. The snake's body is an eye-catching green, round and plump in shape, and its wide eyes make it look both friendly and humorous. The little girl cheerfully and gently strokes the snake's head with her hand as they enjoy this heartwarming moment together. Colorful lanterns and ribbons decorate the surroundings, and sunlight streams through onto them, creating a New Year atmosphere full of affection and happiness.
```

</details>

<sub>[Wan 2.1 repository](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/README.md?plain=1#L518) · [Apache-2.0](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/LICENSE.txt) · Prompts copied unchanged from the README commands. Examples shared with Wan 2.2 are not repeated here. © the Wan team (Alibaba), Apache-2.0.</sub>

### Cat and dog baking a cake together

Gives each of two characters its own job, then closes with one line on the room and its light.

```text
A cat and a dog baking a cake together in a kitchen. The cat is carefully measuring flour, while the dog is stirring the batter with a wooden spoon. The kitchen is cozy, with sunlight streaming through the window.
```

<sub>[Wan 2.1 repository](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/README.md?plain=1#L248) · [Apache-2.0](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/LICENSE.txt) · Prompts copied unchanged from the README commands. Examples shared with Wan 2.2 are not repeated here. © the Wan team (Alibaba), Apache-2.0.</sub>

### Boxing cats under a stage spotlight

Subject, outfit, action and lighting in one sentence are enough for a quick text-to-video test.

```text
Two anthropomorphic cats in comfy boxing gear and bright gloves fight intensely on a spotlighted stage.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L147) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped). · [▶ Sample clip](https://github.com/user-attachments/assets/3fe3b273-2702-4297-855d-c040aebbc385)</sub>

### Cat in sunglasses on a surfboard

Image-to-video prompt that opens with the style, then covers subject, background, posture and shot size in order.

```text
Summer beach vacation style, a white cat wearing sunglasses sits on a surfboard. The fluffy-furred feline gazes directly at the camera with a relaxed expression. Blurred beach scenery forms the background featuring crystal-clear waters, distant green hills, and a blue sky dotted with white clouds. The cat assumes a naturally relaxed posture, as if savoring the sea breeze and warm sunlight. A close-up shot highlights the feline's intricate details and the refreshing atmosphere of the seaside.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L198) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped). · [▶ Sample clip](https://github.com/user-attachments/assets/0c9b1e36-6f3a-440b-8cb6-092a810c3136)</sub>

### Pose and audio driven singing

With an image, a pose video and an audio track doing the driving, the speech-to-video prompt only names the action.

```text
a person is singing
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L282) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Girl with two donkeys in tall grass

Wan's cinematic formula: lighting, shot size and composition tags first, then a concrete scene description.

```text
Edge lighting, medium close-up shot, daylight, left-heavy composition. A young girl around 11-12 years old sits in a field of tall grass, with two fluffy small donkeys standing behind her. She wears a simple floral dress with hair in twin braids, smiling innocently while cross-legged and gently touching wild flowers beside her. The sturdy donkeys have perked ears, curiously gazing toward the camera. Sunlight bathes the field, creating a warm natural atmosphere.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L54) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Overhead shot of a woman floating in dark water

Chinese tag preamble (time, light, angle, lens, colour), then a tilt-down that leads into the head turn.

```text
黎明，顶光，俯视角度拍摄，日光，长焦，中心构图，近景，高角度拍摄，荧光，柔光，冷色调，在昏暗的环境中，一个外国白人女子在水中仰面漂浮。俯拍近景镜头中，她有着棕色的短发，脸上有几颗雀斑。随着镜头下摇，她转过头来，面向右侧，水面上泛起一圈涟漪。虚化的背景一片漆黑，只有微弱的光线照亮了女子的脸庞和水面的一部分区域，水面呈现蓝色。女子穿着一件蓝色的吊带，肩膀裸露在外。
```

<details><summary>English translation</summary>

```text
Dawn, top light, shot from an overhead angle, daylight, telephoto lens, center composition, medium close-up, high-angle shot, fluorescent light, soft light, cool color tones, in a dim environment, a foreign white woman floats on her back in the water. In the overhead medium close-up, she has short brown hair and a few freckles on her face. As the camera tilts down, she turns her head to face the right, and a ring of ripples spreads across the water. The blurred background is pitch black, with only faint light illuminating the woman's face and part of the water's surface, which appears blue. The woman is wearing a blue camisole, her shoulders bare.
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L26) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Candlelit woman talking at a table

Over-the-shoulder firelight portrait that names hands, mouth and props so the gesture has something to act on.

```text
Right-heavy composition, warm colors, night time, firelight, over-the-shoulder angle. An eye-level close-up of a foreign woman indoors wearing brown clothes with colorful necklace and pink hat. She sits on a charcoal-gray chair, hands on black table, eyes looking left of camera while mouth moves and left hand gestures up/down. White candles with yellow flames sit on the table. Background shows black walls, with blurred black mesh shelf nearby and black crate containing dark items in front.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L56) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Two men struggle over a blue object

Image-to-video choreography: each camera move is tied to a change in what the people are doing.

```text
The camera captures two men fighting. They start lying on the ground, then the camera moves upward as they stand up. The camera shifts left, showing the man on the left holding a blue object while the man on the right tries to grab it, resulting in a fierce back-and-forth struggle.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L90) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Pull-back reveals two men on the stairs

Short image-to-video pattern: one camera move, one action, and who is on which side.

```text
The camera pulls back to show two foreign men walking up the stairs. The man on the left supports the man on the right with his right hand.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L95) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### A man's changing expressions while talking

For talking-head image-to-video, spell out the expression changes in order instead of describing the face.

```text
A man talks, his expression shifting from smiling to closing his eyes, reopening them, and finally smiling with closed eyes. His gestures are lively, making various hand motions while speaking.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L97) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Hand ruling a line on paper

Tutorial-style close-up: name the tool, the hand and the stroke so the motion stays physical.

```text
A close-up of someone measuring with a ruler and pen, drawing a straight line on paper with a black marker in their right hand.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L98) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Model car crossing a wooden board

Give the travel direction and the ground it crosses; the still image already supplies the look.

```text
A model car moves on a wooden board, traveling from right to left across grass and wooden structures.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L99) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Camera slides left, then pushes in on a breakwater

Two chained camera moves in a single sentence, with no static description at all.

```text
The camera moves left, then pushes forward to capture a person sitting on a breakwater.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L100) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Annoyed cat-eared girl with a folder

Sets the 2D style first and skips cinematic lighting tags, then lists outfit, the exact name on the badge, background and framing.

```text
二次元厚涂动漫插画，一个猫耳兽耳白人少女手持文件夹摇晃，神情略带不满。她深紫色长发，红色眼睛，身穿深灰色短裙和浅灰色上衣，腰间系着白色系带，胸前佩戴名牌，上面写着黑体中文"紫阳"。淡黄色调室内背景，隐约可见一些家具轮廓。少女头顶有一个粉色光圈。线条流畅的日系赛璐璐风格。近景半身略俯视视角。
```

<details><summary>English translation</summary>

```text
Anime illustration with thick painterly shading: a white girl with cat ears waves a folder in her hand, looking slightly annoyed. She has long deep-purple hair and red eyes, wears a dark grey short skirt and a light grey top with a white tie at the waist, and a name badge on her chest that reads “紫阳” (Ziyang) in bold Chinese type. A pale-yellow indoor background with faint outlines of furniture. A pink halo floats above her head. Clean-lined Japanese cel-shaded style. Close half-body shot from a slightly high angle.
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L28) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Laptop and hard drive on wood

Trajectory-controlled video: drawn paths decide what moves, so the text names the objects, how they connect and the lens.

```text
A laptop is placed on a wooden table. The silver laptop is connected to a small grey external hard drive and transfers data through a white USB-C cable. The video is shot with a downward close-up lens.
```

<sub>[Wan-Move repository](https://github.com/ali-vilab/Wan-Move/blob/80c58a7d2ad175fa82a4d57f79f2a1415317dcfa/README.md?plain=1#L173) · [Apache-2.0](https://github.com/ali-vilab/Wan-Move/blob/80c58a7d2ad175fa82a4d57f79f2a1415317dcfa/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (72)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ozansihay/status/2131705089270100352"><img src="https://pbs.twimg.com/amplify_video_thumb/2131704849204985857/img/dJajNILsbSv2nu-o?format=webp&amp;name=small" alt="Eighties Turkish sitcom with a green alien flatmate" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ozansihay-100352">Eighties Turkish sitcom with a green alien flatmate</a></b><br><sub>Wan HappyWan · @ozansihay · 🔖 1.8k</sub><br>In a 1980s-style student flat, a mustached young man and his green alien roommate trade lines over tea, complete with titles and laugh track. The creator says Astra 6.3 wrote it, designed cast and set with GPT Image and generated footage with HappyWan on fal.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tanluai-258070">75-second wuxia one-take driven by block previz</a></b><br><sub>Wan HappyWan · @TanLuAI · 🔖 1.3k</sub><br>GPT-6.3 Astra built a block-figure Blender previz, and HappyWan turned it, with eight character images, into a long take from a snowy courtyard to a cave. It was generated as 45- and 30-second passes, then retimed to about 81 seconds.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/TanLuAI/status/2133475248846884999"><img src="https://pbs.twimg.com/amplify_video_thumb/2133473853666103296/img/BHyD4Z2dyMxbDYFk?format=webp&amp;name=small" alt="Hanok banquet one-take threads past dozens of guests" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tanluai-884999">Hanok banquet one-take threads past dozens of guests</a></b><br><sub>Wan HappyWan · @TanLuAI · 🔖 661 · <a href="https://x.com/TanLuAI/status/2133475248846884999">prompt ↗</a></sub><br>An 82-second take joined from 45- and 37-second renders follows a woman in white down through a costumed gathering in a Korean wooden house to a restroom. A GPT-6.3 Astra previz and 17 reference assets guide HappyWan.</td><td width="50%" valign="top"><a href="https://x.com/VictorInFocus/status/2088029679341261198"><img src="https://pbs.twimg.com/amplify_video_thumb/2088023528402526208/img/ttNfGUjGbw9aVzSG?format=webp&amp;name=small" alt="Bright-suited men face off in the desert" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=victorinfocus-261198">Bright-suited men face off in the desert</a></b><br><sub>Wan 3.0 · @VictorInFocus · 🔖 163 · <a href="https://x.com/VictorInFocus/status/2088029683778486638">prompt ↗</a></sub><br>Four older men in pink, cream and rust outfits aim revolvers at each other under a wide blue sky, in a sun-bleached 1970s movie look. Made with Wan 3.0 from the creator&#x27;s earlier Midjourney V8.2 characters, with the prompt in a follow-up post.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/leaf_sanren/status/2130234591671910774"><img src="https://pbs.twimg.com/amplify_video_thumb/2130234475292565504/img/HOX-dw0EIRoK1WEC?format=webp&amp;name=small" alt="Boy swims through a rice field turned ocean" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leaf_sanren-910774">Boy swims through a rice field turned ocean</a></b><br><sub>Wan HappyWan · @leaf_sanren · 🔖 130</sub><br>A paddy becomes clear water full of goldfish, a boy dives in and an old farmer bags a golden fish, a rural-China twist on another creator&#x27;s prompt. HappyWan made the 36 seconds at 480p, upscaled to 1080p on Google Colab for 0.32 compute units.</td><td width="50%" valign="top"><a href="https://x.com/wtry1102/status/2130866509480395151"><img src="https://pbs.twimg.com/amplify_video_thumb/2130864743212879873/img/hYwTd-3nUrvE_YGk?format=webp&amp;name=small" alt="Two girls chat on a snowy anime street" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=wtry1102-395151">Two girls chat on a snowy anime street</a></b><br><sub>Wan HappyWan · @wtry1102 · 🔖 114</sub><br>Two girls in winter coats talk through a 45-second anime scene, cutting between close-ups and a low shot of their feet. Opus 5.5 in Claude Code planned script, shots and voices; HappyWan in CapCut generated it.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=henrydaubrez-892597">Girl meets a bird-masked keeper of glowing jars</a></b><br><sub>Wan HappyWan · @henrydaubrez · 🔖 85</sub><br>A girl with red curls meets a bird-masked figure carrying a cage of glowing jars, in a 45-second animation HappyWan made from the creator&#x27;s own assets. The post praises its lively performance but finds designs drifting more than with Seedance 2.5.</td><td width="50%" valign="top"><a href="https://x.com/LudovicCreator/status/2004484855925481899"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2004484833477525504/pu/img/25tAl81Yocfd78Ck?format=webp&amp;name=small" alt="Scarred pilgrim approaches a ruined cathedral" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ludoviccreator-481899">Scarred pilgrim approaches a ruined cathedral</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 50 · <a href="https://x.com/LudovicCreator/status/2004484855925481899">prompt ↗</a></sub><br>A 15-second gothic multi-shot made with WAN 2.6 on Krea: a cloaked pilgrim trudges through a foggy dead forest, the camera closes on a scarred face under the hood, then climbs over a ruined cathedral. The shot list is in the post.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=budget_stop9989-1qi6mzz">A retro sci-fi short with robots and Mars aurora</a></b><br><sub>Wan 2.2 · u/Budget_Stop9989 · ♥ 1.4k</sub><br>A 98-second sci-fi piece moves from a home robot to a lunar road sign and an aurora over Mars. Made on a 5070 Ti with Z-Image and Qwen Image Edit stills, Wan 2.2 motion, MMAudio effects and SeedVR2 upscaling.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/double_burger_2/status/2132734877330296964"><img src="https://pbs.twimg.com/amplify_video_thumb/2132727858015481856/img/bgX7TmevY8PViQqa?format=webp&amp;name=small" alt="Paint-wielding kid meets a giant white lion" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=double_burger_2-296964">Paint-wielding kid meets a giant white lion</a></b><br><sub>Wan HappyWan · @double_burger_2 · 🔖 204</sub><br>A 45-second stacked comparison of Kling 4.5 and HappyWan: a child with a long staff faces an enormous white lion while ribbons and waves of vivid paint sweep across a desert. The poster sees a big quality gap but shares no prompt.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/socialwithaayan/status/2092581849650593830"><img src="https://pbs.twimg.com/amplify_video_thumb/2092581821540380672/img/6pRIYTz9ReW5dzse?format=webp&amp;name=small" alt="Steampunk detective montage through fog and brass" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=socialwithaayan-593830">Steampunk detective montage through fog and brass</a></b><br><sub>Wan 3.0 · @socialwithaayan · 🔖 187 · <a href="https://x.com/socialwithaayan/status/2092581862179017214">prompt ↗</a></sub><br>A steampunk mystery runs from a foggy gaslit street past a giant clock face, a boiler room, a steam locomotive and a pocket watch to a hidden lab, where a mustached man stares into the lens. Made with wan3.0 on Qwen Create; the prompt is in a reply.</td><td width="50%" valign="top"><a href="https://x.com/LudovicCreator/status/2001948141038293226"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2001948118305136640/pu/img/HboqV-SoC7ndOPXp?format=webp&amp;name=small" alt="Lone desert wanderer gazes toward ancient ruins" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ludoviccreator-293226">Lone desert wanderer gazes toward ancient ruins</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 143 · <a href="https://x.com/LudovicCreator/status/2001948141038293226">prompt ↗</a></sub><br>A single Wan 2.6 prompt yields 15 seconds of several shots: a cloaked traveler trudging over dunes, a tearful low-angle face under the hood and a rising view of ruins at dusk. The full prompt is in the post.</td>
</tr>
</table>

[All in Stories and Short Films: 22 cases + 15 official samples →](https://li-evan.github.io/awesome-ai-video-prompts/?m=wan&c=story)

### ⚡ Action and VFX

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/mattshumer_/status/2130384945474335173"><img src="https://pbs.twimg.com/amplify_video_thumb/2130384718663237632/img/FCeTNllbs5PdUPoS?format=webp&amp;name=small" alt="Blender blockout turned into monster VFX battle" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mattshumer_-335173">Blender blockout turned into monster VFX battle</a></b><br><sub>Wan HappyWan · @mattshumer_ · 🔖 1.4k</sub><br>Finished shots of a winged eyeball beast, a sword-wielding skeleton and a tentacled creature over a city play above their Blender blockouts. Fable 5.2 staged the scenes through the Higgsfield MCP and animated them with HappyWan, generating for a couple of hours until ten takes passed.</td><td width="50%" valign="top"><a href="https://x.com/caravfxaigc/status/2129198755140468867"><img src="https://pbs.twimg.com/amplify_video_thumb/2129197614478577665/img/Ew2d2bxjEDCZXDPO?format=webp&amp;name=small" alt="Spiked kaiju and a lightning-wreathed giant amid explosions" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=caravfxaigc-468867">Spiked kaiju and a lightning-wreathed giant amid explosions</a></b><br><sub>Wan HappyWan · @caravfxaigc · 🔖 200 · <a href="https://x.com/caravfxaigc/status/2129200243413745795">prompt ↗</a></sub><br>Widescreen shots move between a spiked monster amid flames, a blast full of flying debris and a giant crackling with lightning. The creator tried HappyWan, then codenamed Black Falcon, on Renoise, praised its very first take and put the prompt in the comments.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Dani__oros/status/2084474998459396477"><img src="https://pbs.twimg.com/amplify_video_thumb/2084474303987474432/img/2GZ8LBxzIzHzoroJ?format=webp&amp;name=small" alt="Spear girl versus giant in three-model anime test" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dani__oros-396477">Spear girl versus giant in three-model anime test</a></b><br><sub>Wan 3.0 · @Dani__oros · 🔖 151 · <a href="https://x.com/Dani__oros/status/2084475003223896189">prompt ↗</a></sub><br>In a hand-drawn-look arena fight, a girl with a spear takes on a giant who rips slabs out of the floor. One seven-shot prompt, posted in the comments, was run on an early Wan 3.0, Seedance 2.0 and Seedance 2.5.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fellmentke-504970">Tiny scissors grow into giant shears against puppet assassins</a></b><br><sub>Wan 3.0 · @FellMentKE · 🔖 48 · <a href="https://x.com/FellMentKE/status/2092617578338504970">prompt ↗</a></sub><br>In a candlelit theater ringed with shadow-play screens, a woman breathes on small black scissors until they become huge shears and cuts down wooden assassins. Made with Wan 3.0 on Qwen Create from a five-shot timed prompt with a character reference.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=finiyang-424853">Spearman takes on hatted assassins in rainy bamboo</a></b><br><sub>Wan HappyWan · @FiniYang · 🔖 30</sub><br>A white-robed spear fighter faces assassins in straw hats under heavy rain, in a 25-second 21:9 wuxia sequence. HappyWan, then codenamed Black Falcon, generated it from text alone, with ten camera setups written out second by second.</td><td width="50%" valign="top"><a href="https://x.com/ZaraIrahh/status/2112051914213032430"><img src="https://pbs.twimg.com/amplify_video_thumb/2112051012680683521/img/eAplsmHk5emOwDEk?format=webp&amp;name=small" alt="Fire and Lightning Duel in Midnight Bamboo Grove" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=zarairahh-032430">Fire and Lightning Duel in Midnight Bamboo Grove</a></b><br><sub>Wan 3.0 · @ZaraIrahh · 🔖 22 · <a href="https://x.com/ZaraIrahh/status/2112051914213032430">prompt ↗</a></sub><br>A swordsman wreathed in orange flame and a horned foe crackling with violet current clash among tall bamboo in pouring rain. The Wan 3.0 prompt scripts the fight in short timestamped beats and rules out character names and dialogue.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/1971230761173828065"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1971230737773805568/pu/img/olicNY9HCjE-UHiJ?format=webp&amp;name=small" alt="Eight video models ride the same mountain road" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-828065">Eight video models ride the same mountain road</a></b><br><sub>Wan 2.5 · @HBCoop_ · 🔖 466 · <a href="https://x.com/HBCoop_/status/1971230761173828065">prompt ↗</a></sub><br>A grid of motorbike rides generated from one first-person racing prompt on Veo 3, Kling 2.5, PixVerse 5, Wan 2.5, Runway Gen-4, Luma Ray3, Hailuo 02 and Seedance Pro, with up to four tries each. The prompt is printed in the middle of the frame.</td><td width="50%" valign="top"><a href="https://x.com/ZaraIrahh/status/2096103896553001298"><img src="https://pbs.twimg.com/amplify_video_thumb/2096102696063549440/img/IIyrHveAnyQzBOJ1?format=webp&amp;name=small" alt="One-Take Brawl Wrecks a Chandelier-Lit Ballroom" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=zarairahh-001298">One-Take Brawl Wrecks a Chandelier-Lit Ballroom</a></b><br><sub>Wan 3.0 · @ZaraIrahh · 🔖 31 · <a href="https://x.com/ZaraIrahh/status/2096103896553001298">prompt ↗</a></sub><br>A woman in a pink cardigan trades blows with a much bigger man in a tactical vest as tables flip and glass flies in a hotel ballroom above the neon city. Wan 3.0 generated the 20-second long take on OpenArt from a prompt with timed beats.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/LudovicCreator/status/2016083608503525801"><img src="https://pbs.twimg.com/amplify_video_thumb/2016083529617088513/img/_-vY30DOul7jtYEJ?format=webp&amp;name=small" alt="Snowboarder leaps off a ridge into golden clouds" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ludoviccreator-525801">Snowboarder leaps off a ridge into golden clouds</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 24 · <a href="https://x.com/LudovicCreator/status/2016083608503525801">prompt ↗</a></sub><br>A five-shot Wan 2.6 sequence moves from a lone board on a windy peak through powder carving, an ice-edge close-up and a cliff spin to a quiet twilight stop. The labeled shot prompt is in the post.</td><td width="50%" valign="top"><a href="https://x.com/LudovicCreator/status/2046684194504351864"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2046684145896583168/pu/img/pbYuGpEOQbACdYNN?format=webp&amp;name=small" alt="Giant robot answers tanks with a missile barrage" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ludoviccreator-351864">Giant robot answers tanks with a missile barrage</a></b><br><sub>Wan 2.7 · @LudovicCreator · 🔖 21 · <a href="https://x.com/LudovicCreator/status/2046684194504351864">prompt ↗</a></sub><br>A 15-second Wan 2.7 shot: a towering machine wades into tank fire in a shattered city and unleashes missiles before the view pulls up over burning streets. The labeled prompt is in the post.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/laviniavelle/status/2121118690137743382"><img src="https://pbs.twimg.com/amplify_video_thumb/2121118522470461441/img/CmK3XQZ0JXz7-PxG?format=webp&amp;name=small" alt="Silver mech opens a portal in snowy pines" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=laviniavelle-743382">Silver mech opens a portal in snowy pines</a></b><br><sub>Wan 3.0 · @laviniavelle · 🔖 13 · <a href="https://x.com/laviniavelle/status/2121118690137743382">prompt ↗</a></sub><br>A boy and his golden retriever hide behind a rock as a silver mech walks past, takes a glowing red artifact and opens a swirling blue portal. The creator generated it in Flova using Wan 3.0 and posted the prompt.</td><td width="50%" valign="top"><a href="https://x.com/Goodmanprotocol/status/2134716332751135159"><img src="https://pbs.twimg.com/amplify_video_thumb/2134715996439244800/img/RvkLU7kxEIJYcMcd?format=webp&amp;name=small" alt="90s-style red and blue mechas duel in rain" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=goodmanprotocol-135159">90s-style red and blue mechas duel in rain</a></b><br><sub>Wan HappyWan · @Goodmanprotocol · 🔖 12 · <a href="https://x.com/Goodmanprotocol/status/2134716332751135159">prompt ↗</a></sub><br>A horned crimson mecha and a caped blue-and-white one trade blows in a drenched city under a full moon, cutting to the pilots between clashes. The creator ran a 45-second prompt, written scene by scene, on HappyWan inside Runway.</td>
</tr>
</table>

[All in Action and VFX: 19 cases + 2 official samples →](https://li-evan.github.io/awesome-ai-video-prompts/?m=wan&c=action)

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/AITalesNBH/status/2092352446676845016"><img src="https://pbs.twimg.com/amplify_video_thumb/2092352395539853312/img/iHj-5_6fcO_CjyWG?format=webp&amp;name=small" alt="British tourist&#x27;s street-food vlog in Mumbai" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aitalesnbh-845016">British tourist&#x27;s street-food vlog in Mumbai</a></b><br><sub>Wan 3.0 · @AITalesNBH · 🔖 140 · <a href="https://x.com/AITalesNBH/status/2092352451558924375">prompt ↗</a></sub><br>A handheld food vlog follows a British visitor chatting with a street cook over pav bhaji; made with Wan 3.0, with a two-reply prompt built so traveller, city and dish can be swapped.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/simonecanciello/status/2127898999416045731"><img src="https://pbs.twimg.com/amplify_video_thumb/2127898973893533696/img/baUFDpr71bLKJRc9?format=webp&amp;name=small" alt="Casual creator monologue with a wired earphone mic" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=simonecanciello-045731">Casual creator monologue with a wired earphone mic</a></b><br><sub>Wan 3.0 · @simonecanciello · 🔖 4.6k · <a href="https://x.com/simonecanciello/status/2127898999416045731">prompt ↗</a></sub><br>A woman in a knit sweater chats to the camera from an armchair, holding an earphone mic, in a 15-second selfie-style clip. It was built from one reference image with Wan 3.0 Prime for about a dollar, and the full prompt is in the post.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/twoclipping/status/2124837689786552462"><img src="https://pbs.twimg.com/amplify_video_thumb/2124837586149560320/img/5LFfvXb5a_DoHNqY?format=webp&amp;name=small" alt="Kitchen selfie chat generated from a character sheet" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=twoclipping-552462">Kitchen selfie chat generated from a character sheet</a></b><br><sub>Wan 3.0 · @twoclipping · 🔖 540</sub><br>An 11-second video-call style clip of a woman talking in her kitchen, made by Wan 3.0 Prime from a GPT Image 2 character sheet and a script for under two dollars.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/brestho/status/2130967099887796440"><img src="https://pbs.twimg.com/amplify_video_thumb/2130946638466441216/img/KdfAo-F_3z24yAzc?format=webp&amp;name=small" alt="Phone-selfie UGC clip with a swapped-in AI character" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=brestho-796440">Phone-selfie UGC clip with a swapped-in AI character</a></b><br><sub>Wan 4 · @brestho · 🔖 300 · <a href="https://x.com/brestho/status/2130967099887796440">prompt ↗</a></sub><br>A freckled woman peers down into a low front camera under ceiling lights, like an unedited phone clip. Nano Banana 3 generated the first frame from a reference sheet, then Wan 4 (HappyWan) swapped that character into a source video&#x27;s performance.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/seiiiiiiiiiiru/status/2130090319459016714"><img src="https://pbs.twimg.com/amplify_video_thumb/2130089295411281921/img/2gISwmGKjHh5f1PX?format=webp&amp;name=small" alt="Selfie Clip Driven by Pre-Generated AI Voice" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=seiiiiiiiiiiru-016714">Selfie Clip Driven by Pre-Generated AI Voice</a></b><br><sub>Wan · @seiiiiiiiiiiru · 🔖 75</sub><br>A young woman films herself in a sunlit room with a yellow tulip in a vase, in vertical selfie style. The creator generated the voice with SeedAudio first and built the HappyWan video around it, using Claude Opus 5.5 and Pika for the script-to-clip pipeline.</td><td width="50%" valign="top"><a href="https://www.reddit.com/r/Seedance_AI/comments/1vwymax/wan_30_head_to_head_comparison_on_prompt_with/"><img src="https://external-preview.redd.it/N2tma2hjZnZyYWxoMct-5mI15moaGJLoCrzFCsvH9SupiFhRRIJ9UmWZGuJU.png?format=pjpg&amp;auto=webp&amp;s=243274bd02da0be4aee089b33b3f03ec8fb19969" alt="Seoul summer home video: Wan 3.0 beside Seedance" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mementomori2344323-1vwymax">Seoul summer home video: Wan 3.0 beside Seedance</a></b><br><sub>Wan 3.0 · u/mementomori2344323 · ♥ 81 · <a href="https://www.reddit.com/r/Seedance_AI/comments/1vwymax/wan_30_head_to_head_comparison_on_prompt_with/">prompt ↗</a></sub><br>Side-by-side takes of a young man&#x27;s ordinary summer day in an old Seoul neighbourhood, with narrow alleys, a corner shop and a basketball. Wan 3.0 and Seedance 2.5 got the same long prompt, shared in the post.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Diplomeme/status/2092662950633123914"><img src="https://pbs.twimg.com/amplify_video_thumb/2092661168750133248/img/weBM5s0lpXS-gNA3?format=webp&amp;name=small" alt="Selfie food review inside a packed restaurant" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=diplomeme-123914">Selfie food review inside a packed restaurant</a></b><br><sub>Wan 3.0 · @Diplomeme · 🔖 21 · <a href="https://x.com/Diplomeme/status/2092662950633123914">prompt ↗</a></sub><br>A half-minute, handheld-phone review follows a young man from the crowd outside to his table, where he shows off the dish and reacts on camera. Generated with Wan 3.0 at 1080p.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/PrometheanAIX/status/2114378955180458476"><img src="https://pbs.twimg.com/amplify_video_thumb/2114372891852537856/img/JEUyIhj0vtdNrers?format=webp&amp;name=small" alt="Handheld Manhattan night out ending on a rooftop" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=prometheanaix-458476">Handheld Manhattan night out ending on a rooftop</a></b><br><sub>Wan 3.0 · @PrometheanAIX · 🔖 1 · <a href="https://x.com/PrometheanAIX/status/2114378955180458476">prompt ↗</a></sub><br>A 15-second, five-scene Wan 3 vlog: a couple stroll busy Manhattan streets and join friends for a rooftop toast, starting from a supplied first frame. The long prompt in the post fixes faces and outfits and rules out added music.</td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1mYd8BqELa/"><img src="https://i2.hdslb.com/bfs/archive/79d6c00ab5eb27bdb837c42b703f725476d37810.jpg@640w.webp" alt="Humanity&#x27;s flight dream told through close-up objects" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1myd8bqela">Humanity&#x27;s flight dream told through close-up objects</a></b><br><sub>Wan 2.7 · @冒牌行星 · 🔖 712</sub><br>A three-minute history short about reaching the sky, told through close-ups such as a feather dipped in ink, a tiny rocket held in hand and a camera beside a notebook. Made with Wan 2.7 in a collaboration with Tongyi Wanxiang.</td><td width="50%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ai_lifehack55/status/2117450061915578482"><img src="https://pbs.twimg.com/amplify_video_thumb/2117449754674417664/img/ego2_NDdp_fx5cE3?format=webp&amp;name=small" alt="Color Wakes Up a Monochrome Old Town" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ai_lifehack55-578482">Color Wakes Up a Monochrome Old Town</a></b><br><sub>Wan 3.0 · @ai_lifehack55 · 🔖 34 · <a href="https://x.com/ai_lifehack55/status/2117450061915578482">prompt ↗</a></sub><br>Each step a woman takes sends bands in her skirt&#x27;s three colors across a black-and-white old town. The same prompt plays twice: a tuned Wan 3.0 take first, then an untuned Seedance one.</td><td width="50%" valign="top"><a href="https://x.com/Rosey_watson/status/2125577915182301537"><img src="https://pbs.twimg.com/amplify_video_thumb/2125577722063720448/img/hnchp699PKFgPJL5?format=webp&amp;name=small" alt="Broomstick flight over Korean palaces and peaks" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rosey_watson-301537">Broomstick flight over Korean palaces and peaks</a></b><br><sub>Wan 3.0 · @Rosey_watson · 🔖 6 · <a href="https://x.com/Rosey_watson/status/2125577915182301537">prompt ↗</a></sub><br>A pink-haired woman in a yellow dress takes off from a palace courtyard and sweeps past tiled roofs, rocky pinnacles and a clear mountain lake. Generated with Wan 3.0 from a prompt split into five-second segments.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/churvikv/status/2115009555364975049"><img src="https://pbs.twimg.com/amplify_video_thumb/2115009204968620032/img/7l8g1eD4AVBw3o2Q?format=webp&amp;name=small" alt="FPV river flight ending at an autumn castle" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=churvikv-975049">FPV river flight ending at an autumn castle</a></b><br><sub>Wan 3.0 · @churvikv · 🔖 4 · <a href="https://x.com/churvikv/status/2115009555364975049">prompt ↗</a></sub><br>A 10-second FPV-style flight skims a turquoise river past autumn trees and rises to a storybook castle in shafts of sunlight. It was made on ImagineArt with Wan 3 and GPT Image 2.5 Flare, and the video prompt is in the post.</td><td width="50%" valign="top"><a href="https://x.com/MrDasCreates/status/2102339127123550354"><img src="https://pbs.twimg.com/amplify_video_thumb/2102337842068471808/img/J7Gj01VmzUu-WzOu?format=webp&amp;name=small" alt="An Anime Girl on a Sunset Sea Cliff" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mrdascreates-550354">An Anime Girl on a Sunset Sea Cliff</a></b><br><sub>Wan 3.0 · @MrDasCreates · 🔖 4 · <a href="https://x.com/MrDasCreates/status/2102339329024770341">prompt ↗</a></sub><br>Above a seaside village, a girl in a white dress stands at the cliff edge, then runs along the path as the camera circles and follows, ending on a huge sunset over the sea. Generated by Wan 3.0 on PixVerse, with the prompt in the replies.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2061494730417115402"><img src="https://pbs.twimg.com/amplify_video_thumb/2061494075141091328/img/W480mMydQ2Rv1UW5?format=webp&amp;name=small" alt="Pot boils over: four image-to-video models" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artificialanlys-115402">Pot boils over: four image-to-video models</a></b><br><sub>Cosmos 3 · @ArtificialAnlys · 🔖 1 · <a href="https://x.com/ArtificialAnlys/status/2061494730417115402">prompt ↗</a></sub><br>A four-up grid animates one kitchen still: in the Cosmos panel the pot foams over onto the lit burner, while LTX-2 Pro, Wan 2.2 and HunyuanVideo-1.5 handle it differently. Artificial Analysis made it from a shared start image and a one-line instruction for its image-to-video arena results.</td><td width="50%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Inshrah_ali_/status/2100809690850664865"><img src="https://pbs.twimg.com/amplify_video_thumb/2100809599503003648/img/TRRCs14lWqMQLiwP?format=webp&amp;name=small" alt="Neon-street gang brawl with a full game HUD" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=inshrah_ali_-664865">Neon-street gang brawl with a full game HUD</a></b><br><sub>Wan 3.0 · @Inshrah_ali_ · 🔖 20 · <a href="https://x.com/Inshrah_ali_/status/2100809690850664865">prompt ↗</a></sub><br>A third-person gang fight on a neon city street, framed like captured open-world gameplay with health and stamina bars, a minimap and mission text. Wan 3.0 made it from a prompt that places each interface element.</td><td width="50%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/1littlecoder/status/2000914574338613316"><img src="https://pbs.twimg.com/amplify_video_thumb/2000914387566215168/img/5zNBJo3Qc8z_r_XC?format=webp&amp;name=small" alt="Knitted knife slices a wool burger in half" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=1littlecoder-613316">Knitted knife slices a wool burger in half</a></b><br><sub>Wan 2.6 · @1littlecoder · 🔖 330 · <a href="https://x.com/1littlecoder/status/2000914576700006861">prompt ↗</a></sub><br>A knitted knife cuts a wool hamburger, revealing yarn layers of patty, tomato and lettuce, in a Wan 2.6 text-to-video ASMR clip. The prompt is shared in the thread.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/TaliaAariz/status/2093213718540636649"><img src="https://pbs.twimg.com/amplify_video_thumb/2093213500445265920/img/-1mTooxT_lWPlWnR?format=webp&amp;name=small" alt="Jeweled Creatures Unfold Into Stiletto Heels" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=taliaaariz-636649">Jeweled Creatures Unfold Into Stiletto Heels</a></b><br><sub>Wan 3.0 · @TaliaAariz · 🔖 39 · <a href="https://x.com/TaliaAariz/status/2093213718540636649">prompt ↗</a></sub><br>In a marble palace, a ruby snail, a sapphire dragonfly and an emerald beetle each reshape into a matching jeweled heel as a foot presses down. A CGI-style fashion piece made with Wan 3.0.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/iam_mian7/status/2111024524313706753"><img src="https://pbs.twimg.com/amplify_video_thumb/2111023309156716544/img/0y3UarWUoRpcBSVK?format=webp&amp;name=small" alt="Telekinetic Moviegoer Flings Rude Man Into Screen" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=iam_mian7-706753">Telekinetic Moviegoer Flings Rude Man Into Screen</a></b><br><sub>Wan 3.0 · @iam_mian7 · 🔖 32 · <a href="https://x.com/iam_mian7/status/2111024524313706753">prompt ↗</a></sub><br>A cinema-goer who rests his shoes on the seat ahead ignores a warning and is hurled by the telekinetic woman in front into the zombie film on screen. Wan 3.0 continued from a supplied first frame using a timed shot script.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/johnAGI168/status/2092858002193707473"><img src="https://pbs.twimg.com/amplify_video_thumb/2092857812128825344/img/5CD0vIkytHOA8rIp?format=webp&amp;name=small" alt="Desk Makeover Montage With One Locked Face" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=johnagi168-707473">Desk Makeover Montage With One Locked Face</a></b><br><sub>Wan 3.0 · @johnAGI168 · 🔖 155 · <a href="https://x.com/johnAGI168/status/2092858002193707473">prompt ↗</a></sub><br>A young woman keeps typing while her hairstyle, glasses, top and accessories switch on the beat in front of a fixed camera. Wan 3.0 works from one reference image and a long prompt that hides each cut inside a hand movement.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/TanLuAI/status/2096214239815823822"><img src="https://pbs.twimg.com/amplify_video_thumb/2096209593684938752/img/zMn3it9cI-tYG8ko?format=webp&amp;name=small" alt="Stop-motion outfit swaps cut from twenty-five stills" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tanluai-823822">Stop-motion outfit swaps cut from twenty-five stills</a></b><br><sub>Wan 3.0 · @TanLuAI · 🔖 39</sub><br>A model flips through looks to the beat, each set of items lined up above her. Only the four-second intro is generated video (Wan 3.0, first and last frames); Codex made the stills and edited them to the music.</td><td width="50%" valign="top"><a href="https://x.com/Rosey_watson/status/2122208493793153103"><img src="https://pbs.twimg.com/amplify_video_thumb/2122208408929529856/img/2L-VT1kwUhpueCgb?format=webp&amp;name=small" alt="Ghost climbs out of TV for ice cream" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rosey_watson-153103">Ghost climbs out of TV for ice cream</a></b><br><sub>Wan 3.0 · @Rosey_watson · 🔖 36 · <a href="https://x.com/Rosey_watson/status/2122208493793153103">prompt ↗</a></sub><br>A woman and her white Persian cat are snacking on the sofa when a skeletal ghost crawls from the screen, not to haunt them but to grab dessert, and ends up eating it inside the movie. Made with Wan 3.0 on BudgetPixel.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/iam_mian7/status/2112484546734346612"><img src="https://pbs.twimg.com/amplify_video_thumb/2112484369197572096/img/YwCwmWOxuOq-sXei?format=webp&amp;name=small" alt="Gothic queen transforms amid a swarm of pumpkins" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=iam_mian7-346612">Gothic queen transforms amid a swarm of pumpkins</a></b><br><sub>Wan 3.0 · @iam_mian7 · 🔖 33 · <a href="https://x.com/iam_mian7/status/2112484546734346612">prompt ↗</a></sub><br>A sorceress steps out of purple smoke at a haunted mansion, her black gown turning into molten feathers as floating jack-o&#x27;-lanterns and flames surround her. Wan 3.0 on BudgetPixel, from a timed scene-by-scene prompt.</td><td width="50%" valign="top"><a href="https://x.com/Just_sharon7/status/2049137646191137137"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2049137278908502016/pu/img/kAETTHLS3LcPSxRP?format=webp&amp;name=small" alt="Sorceress floats an unimpressed tabby cat" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=just_sharon7-137137">Sorceress floats an unimpressed tabby cat</a></b><br><sub>Wan 2.7 · @Just_sharon7 · 🔖 8 · <a href="https://x.com/Just_sharon7/status/2049137646191137137">prompt ↗</a></sub><br>A roughly 40-second Wan 2.7 challenge entry: a woman in a red leather jacket conjures a glowing orb and lifts a doubtful tabby into a slow-motion arc. The shot-by-shot prompts are in the post.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/riotboy2024/status/2092217560788000816"><img src="https://pbs.twimg.com/amplify_video_thumb/2092215626962190336/img/VSOTkTNsv8yUxFfS?format=webp&amp;name=small" alt="Four models, one hand-drawn chocolate bread prompt" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=riotboy2024-000816">Four models, one hand-drawn chocolate bread prompt</a></b><br><sub>Seedance 2.5 · @riotboy2024 · 🔖 1.7k · <a href="https://x.com/riotboy2024/status/2092217560788000816">prompt ↗</a></sub><br>One six-shot, hands-only baking brief in Korean is run on Grok, MiniMax H3, Seedance 2.5 and Wan 3.0. The creator ranks Seedance top, noting H3 returned live action and Wan added forbidden music.</td><td width="50%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2108689815399281035"><img src="https://pbs.twimg.com/amplify_video_thumb/2108689245472964608/img/ZWbzEVcPE8c7yNCq?format=webp&amp;name=small" alt="Four-model test: strawberry ice cream melting" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artificialanlys-281035">Four-model test: strawberry ice cream melting</a></b><br><sub>HiDream-O1-Video 1.0 · @ArtificialAnlys · ♥ 6 · <a href="https://x.com/ArtificialAnlys/status/2108689815399281035">prompt ↗</a></sub><br>From a still of strawberry ice cream topped with mint, the scoops slump in time-lapse into a glossy pink pool with fruit pieces showing. HiDream&#x27;s clip plays first, followed by Wan 3.0, MiniMax H3 Max and Dreamina Seedance 2.0. Artificial Analysis posted it as a sample from its video arena.</td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/Framer_X/status/2101324357108658433"><img src="https://pbs.twimg.com/amplify_video_thumb/2101323459963875328/img/YR5BGhcX9PjuAhLD?format=webp&amp;name=small" alt="One Clip Re-Shot From New Camera Angles" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=framer_x-658433">One Clip Re-Shot From New Camera Angles</a></b><br><sub>Wan 3.0 · @Framer_X · 🔖 876 · <a href="https://x.com/Framer_X/status/2101324362045411753">prompt ↗</a></sub><br>Wan 3.0 video editing recuts an anthropomorphic wolf&#x27;s street scene into new angles, from a tight close-up to a bird&#x27;s-eye view, while the action stays the same, stacked under the source clip for comparison.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/3DVR3/status/2130308922707997087"><img src="https://pbs.twimg.com/amplify_video_thumb/2130307674533449728/img/G-i8aXL7SUfWi8gS?format=webp&amp;name=small" alt="Blender previz repainted as photoreal sci-fi footage" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=3dvr3-997087">Blender previz repainted as photoreal sci-fi footage</a></b><br><sub>Wan 4.0 · @3DVR3 · 🔖 255</sub><br>A split screen pairs a rough Blender previz with its photoreal remake: a giant robot leaves its hangar and flies through space past a station and a black hole, before the view lands on a person in a VR headset in a small bedroom. Claude Opus 5.5 built the previz and Wan 4.0 video-to-video redrew it.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/simonecanciello/status/2125999824369528973"><img src="https://pbs.twimg.com/amplify_video_thumb/2125999509339611137/img/faaVxkQ6lVSdOIB1?format=webp&amp;name=small" alt="Shocked selfie reaction with a swappable AI character" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=simonecanciello-528973">Shocked selfie reaction with a swappable AI character</a></b><br><sub>Wan 3.0 · @simonecanciello · 🔖 1.1k · <a href="https://x.com/simonecanciello/status/2125999824369528973">prompt ↗</a></sub><br>A bespectacled woman gapes at the camera in a selfie reaction, shared with a recipe for recasting it: a GPT Image 2.6 character sheet plus Wan 3.0 Prime. The creator puts the cost near $0.20.</td><td width="50%" valign="top"><a href="https://x.com/leaf_sanren/status/2132460613477789805"><img src="https://pbs.twimg.com/amplify_video_thumb/2132455861369126912/img/MWPdqE-ZVLX0ns97?format=webp&amp;name=small" alt="Viral kitten clip remade with a white cat" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leaf_sanren-789805">Viral kitten clip remade with a white cat</a></b><br><sub>Wan HappyWan · @leaf_sanren · 🔖 331 · <a href="https://x.com/leaf_sanren/status/2132460613477789805">prompt ↗</a></sub><br>The viral original plays on the left while a white cat repeats its moves, framing and cuts on the right. Codex on GPT-6.3 broke the clip down, made two portraits from a cat photo and ran HappyWan&#x27;s edit mode, keeping the original sound.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/hulipanpan1/status/2133088103388631281"><img src="https://pbs.twimg.com/amplify_video_thumb/2133087344467337216/img/MrOrbgmFEGbpBLxR?format=webp&amp;name=small" alt="Viral clip recreated with the creator&#x27;s orange cat" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hulipanpan1-631281">Viral clip recreated with the creator&#x27;s orange cat</a></b><br><sub>Wan HappyWan · @hulipanpan1 · 🔖 188 · <a href="https://x.com/hulipanpan1/status/2133088103388631281">prompt ↗</a></sub><br>The creator&#x27;s orange tabby, with copies of itself, acts out a viral Douyin clip on white, keeping the original moves, camera and sound. GPT-6.3 Astra made two studio stills from pet photos and drove HappyWan&#x27;s edit mode for about $2; the full prompt is in the post.</td><td width="50%" valign="top"><a href="https://x.com/op7418/status/1949831628244525088"><img src="https://pbs.twimg.com/amplify_video_thumb/1949830554029080576/img/cFWJC69nl9UMLxgI?format=webp&amp;name=small" alt="Notes on an Image Direct the Animation" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=op7418-525088">Notes on an Image Direct the Animation</a></b><br><sub>Wan 2.2 · @op7418 · 🔖 93</sub><br>After a short cartoon example, numbered notes and arrows written onto a foggy pasture picture steer Wan 2.2: cows walk forward and a border collie appears. The creator was trying an annotation trick that had just caught on with Veo 3.</td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
