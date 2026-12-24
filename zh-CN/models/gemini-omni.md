# Gemini Omni

[← 全部模型](../../README.zh-CN.md) · [English](../../models/gemini-omni.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=gemini-omni&lang=zh)

> 谷歌的视频模型，可以边聊边改画面。单次生成 3–15 秒有声视频，最长可续到 30 秒。

| | |
|---|---|
| **最新版本** | 1.2 Flash |
| **发布时间** | 2026-11-05 |
| **状态** | 可用 |
| **厂商** | 谷歌 |
| **哪里能用** | Gemini App、Flow、Google Vids；Gemini API（仅付费层） |
| **价格** | API $0.023/秒（360p）到 $0.209/秒（4K），720p 约 $0.07 |
| **单条时长** | 3–15 秒，可续到 30 秒 |
| **分辨率** | 360p、720p；1080p、4K 为放大输出 |
| **声音** | 对白、配乐、音效 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

欧洲经济区、瑞士和英国不能编辑或续写上传的视频。生成结果都带 SynthID 隐形水印。

## Gemini Omni 提示词怎么写

**公式**

```text
[景别和运镜]：[主体]在[地点][动作]。[光线和风格]。
[0-5s] [第一段]
[5-10s] [第二段]
声音：["台词"]，[环境声]，[配乐，或不要]。
Single continuous shot, no scene cuts.
（要多镜头就删掉上一行；整段最好译成英文提交）
```

**要这样写**

- 默认会切好几个镜头；要单镜头就写明一镜到底、不切镜。
- 改片指令写短一点，末尾加 Keep everything else the same。
- 想要什么声音要写出来，尤其是配乐。
- 节奏可以直接用话说，也可以用 [0-5s]、[5-10s] 这样的时间码。
- 招牌和画面文字要写明内容，并加引号。
- 用文字说明每张参考图、每段参考视频干什么用。

**别这样写**

- 改片指令别写太细，容易连没让改的地方也动了。
- 别再用 &lt;FIRST_FRAME>、&lt;IMAGE_REF_0> 这类旧标签。
- 要求精细时别用中文写，官方只完整支持英文。
- 别指望传音频做参考或改配音，目前都不支持。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**一镜到底，两个时间段，声音写清楚。**

```text
Low tracking shot following a red toy train around a breakfast table, morning side light, shallow depth of field. Single continuous shot, no scene cuts.
[0-5s] The train passes a cereal bowl as a spoon clinks against it.
[5-10s] It stops beside a mug and a child's hand taps it forward again.
Audio: small wheels on wood, a kettle hissing in the background, no music.
```

**对话改片：只提一处改动，其余保持原样。**

```text
Turn the afternoon into an overcast evening and switch on the street lamps. Keep everything else the same.
```

[官方提示指南 ↗](https://ai.google.dev/gemini-api/docs/omni#prompt-guide) · [Gemini Omni ↗](https://deepmind.google/models/gemini-omni/)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 晒太阳的虎斑猫一镜到底

开头就要求连续单镜头（否则 Omni 倾向切镜），末尾列出声音并写明不要对白。

```text
Continuous, unbroken handheld shot of a fluffy tabby cat sitting on a sunny windowsill, looking out into a leafy garden. The cat's tail twitches slowly, and its ears rotate slightly toward ambient noises. Sunbeams illuminate dust motes in the air. Sound design: Gentle breeze, distant bird chirps. No dialogue.
```

<details><summary>中文译文</summary>

```text
连续不间断的手持镜头：一只毛茸茸的虎斑猫坐在洒满阳光的窗台上，望向枝叶繁茂的花园。猫尾缓缓抽动，耳朵微微转向周围的声响。阳光照亮空气中的浮尘。声音设计：轻柔微风、远处鸟鸣。没有对白。
```

</details>

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#single-scene) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 时间码编排：走向发光之门

用方括号时间码给每 5 秒安排一个动作，不需要任何专门语法。

```text
[0-5s] A person is walking down a quiet street
[5-10s] They stop and turn around toward a glowing doorway
[10-15s] They start running into the portal
```

<details><summary>中文译文</summary>

```text
[0-5s] 一个人走在安静的街道上
[5-10s] 这人停下脚步，转身面向一扇发光的门
[10-15s] 这人跑了起来，冲进传送门
```

</details>

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#timing-events) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 纸飞机穿行热闹的图书馆

一镜到底跟拍一个移动目标，镜头路线自然清晰。

```text
A single unbroken tracking shot following a paper airplane gliding through a bustling library.
```

<details><summary>中文译文</summary>

```text
一个不间断的跟拍镜头，跟随一架纸飞机滑翔穿过熙熙攘攘的图书馆。
```

</details>

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#control-video-duration) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 把运动草图变成写实影像

只把草图当作运动指引，并明确要求成片里不能出现草图。

```text
turn this into realistic footage, using the drawing only as a guide for movement, do not show the drawing in the final video
```

<details><summary>中文译文</summary>

```text
把它变成写实影像，这幅图只用作动作参考，最终视频里不要出现这幅图
```

</details>

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#image-to-video-generation) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 日出森林过渡到星空雪夜

首尾两帧已给定，提示词只需点明两种状态并要求平滑的电影感过渡。

```text
A smooth cinematic transition from a lush green forest at sunrise to a snowy forest under a starry night sky.
```

<details><summary>中文译文</summary>

```text
从日出时分葱郁的绿色森林，平滑而富有电影感地过渡到星空下的积雪森林。
```

</details>

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#first-and-last-frame-interpolation) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 触碰镜面即泛起液体涟漪

把特效绑定到原片里的事件上：手一碰，镜面和手臂随之变化。

```text
When the person touches the mirror, make the mirror ripple beautifully like liquid, and the person's arm turns into reflective mirror material
```

<details><summary>中文译文</summary>

```text
当这个人触碰镜子时，让镜面像液体一样漾起优美的涟漪，同时这个人的手臂变成反光的镜面材质
```

</details>

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#edit-your-own-videos) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 新角色走进画面挥手

带参考图续写：说明让图中角色入画，以及做什么动作。

```text
Extend this video: have the character shown in the reference image enter the scene and wave.
```

<details><summary>中文译文</summary>

```text
续写这段视频：让参考图中的角色走进场景并挥手。
```

</details>

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#extending-with-reference-media) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 加一只跳上腿的猫，其余不变

官方推荐的精简编辑写法：只说要改什么，其余锁定不变，取代冗长描述。

```text
Add a cat that jumps onto his lap, he begins to pet it. Keep everything else the same.
```

<details><summary>中文译文</summary>

```text
添加一只跳到他腿上的猫，他开始抚摸它。其他一切保持不变。
```

</details>

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#prompts-for-editing) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 逐词切换的动态文字

动态文字写法：给出确切词句、每秒一词、每词换一种动画，并且不要对白。

```text
One word on the screen at a time: "did, you, know, that, Omni, can, do, awesome, text?" Each word appears for 1s with a different animated style. No dialogue.
```

<details><summary>中文译文</summary>

```text
屏幕上一次只出现一个词：“did, you, know, that, Omni, can, do, awesome, text?”每个词以不同的动画风格出现 1 秒。没有对白。
```

</details>

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#text-in-videos) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 路牌、店招和车牌上的清晰文字

逐个指定背景里每处文字载体的内容，避免招牌变成乱码。

```text
There is a street sign that says: "This is an AI generation by Omni", there is a storefront that says: "All you need AI", there's a car with the number plate: "OMNI1.2"
```

<details><summary>中文译文</summary>

```text
有一块写着“This is an AI generation by Omni”的街道标牌，有一家招牌写着“All you need AI”的店面，还有一辆车牌号为“OMNI1.2”的汽车
```

</details>

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#text-in-videos) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 快切展示稀有事物并配标签

填空式模板：每秒一个新事物，配欢快音乐和文字标签。

```text
Make a rapid fire video that shows a different rare [thing] every 1s, upbeat music, include text to label the thing.
```

<details><summary>中文译文</summary>

```text
制作一段快节奏视频，每 1 秒展示一种不同的稀有[事物]，配欢快音乐，并用文字标注该事物。
```

</details>

<sub>[Gemini API Omni docs](https://aistudio.google.com/docs/omni#meta-prompting) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 会说话的机器人一镜探索火星遗迹

完整的制作指令：按秒安排动作与台词，写明运镜规则和不许穿过岩石之类的物理约束。

```text
A cinematic, single unbroken continuous take of an expressive metallic exploration robot
    with glowing cyan optical sensors navigating an ancient Martian stone ruins chamber.
    Golden hour sunlight streams through cracked stone archways, illuminating floating dust motes.
    The robot walks forward from 10 meters away, stepping carefully on flagstone pavers,
    maneuvering deliberately around a foreground moss-covered boulder.
    At 4 seconds, the robot stops, turns toward the camera, gestures with its right hand,
    and speaks aloud in a friendly synthetic voice:
    "Initial telemetry confirms ancient ruins. Atmospheric sensors indicate stable pressure."
    The robot concludes speaking at 8.2 seconds, lowers its hand to its side, and gazes forward.
    Camera remains completely continuous: zero cuts, zero angle snaps, smooth forward tracking shot.
    Physical realism: Firm ground contact, physical weight, absolutely no walking through rocks.
```

<details><summary>中文译文</summary>

```text
一个电影感的单一不间断长镜头：一台富有表现力的金属探索机器人，光学传感器发出青色光芒，正穿行于一间古老的火星石砌遗迹厅堂。
黄金时刻的阳光从开裂的石拱门倾泻而入，照亮飘浮的尘埃。
机器人从 10 米外向前走来，小心地踩着石板铺地，
从容绕开前景中一块长满青苔的巨石。
第 4 秒，机器人停下，转向镜头，抬起右手做手势，
并用友好的合成嗓音开口说道：
“初步遥测确认这是古代遗迹。大气传感器显示气压稳定。”
机器人在第 8.2 秒说完，把手放回身侧，目视前方。
镜头全程完全连续：零剪辑、零机位跳变，平稳向前跟拍。
物理真实感：脚步稳稳踏地、有实在的重量感，绝不能穿过岩石。
```

</details>

<sub>[Gemini Cookbook agentic video notebook](https://github.com/google-gemini/cookbook/blob/3ea735d06232f83e2da82f73d3ace15be60074dd/examples/Autonomous_video_production_with_omni_and_agents.ipynb?plain=1#L339-L349) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 续写：机器人走向古老祭坛

续写时重申哪些必须保持一致、哪些物理规则必须成立，以对抗画面漂移。

```text
Extend this video seamlessly from the exact final frame in a single continuous camera take.
    The robot lowers its hand, maneuvers around a foreground boulder toward an ancient altar,
    and points to a glowing glyph.
    Maintain identical temple architecture, warm sunlight, robot design, and firm ground contact.
    Physical constraints: Steer around solid obstacles; never clip through rock.
    Background environment must remain rigid and static. Forward walking kinematics with traction.
```

<details><summary>中文译文</summary>

```text
从最后一帧起，用单一连续镜头无缝续写这段视频。
机器人放下手，绕过前景中的巨石走向一座古老祭坛，
指向一个发光的符文。
神殿建筑、温暖阳光和机器人造型保持完全一致，脚步始终踩实地面。
物理约束：绕开实体障碍物，绝不穿模进岩石。
背景环境必须固定不动。向前行走时脚下要抓地、不打滑。
```

</details>

<sub>[Gemini Cookbook agentic video notebook](https://github.com/google-gemini/cookbook/blob/3ea735d06232f83e2da82f73d3ace15be60074dd/examples/Autonomous_video_production_with_omni_and_agents.ipynb?plain=1#L611-L616) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 黏土定格讲解蛋白质折叠

两行写清主题、材质、限制（不出现手）和准确性要求；笔记本里配了高思考级别。

```text
    claymation explainer of protein folding, everything is made out of clay,
    no hands, stop motion, accurate
```

<details><summary>中文译文</summary>

```text
用黏土动画讲解蛋白质折叠，所有东西都用黏土做成，不出现手，定格动画，内容准确
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。 · [▶ 官方样片](https://storage.googleapis.com/generativeai-downloads/videos/omni_claymation_protein.mp4)</sub>

### 用 26 件奇特物品演示字母表

结构化需求：每个字母一件物品、配下三分之一字幕条、按帧控制节奏，并指定配乐。

```text
    The video shows items of the alphabet. An unusual item starting with each
    letter is shown sitting on a table (like a Capybara for C, disco globe for D
    and Lava Lamp for L). Show 3 to 5 letters at the same time, then move to the
    next group. All 26 letters must be represented by 26 items with matching lower
    thirds displaying the letter. Rapid fire, roughly 9 frames per item at 24FPS.
    Accompanied by calm smooth music.
```

<details><summary>中文译文</summary>

```text
视频展示字母表主题的物品。每个字母对应一件不寻常的物品，摆在桌上（比如 C 是水豚（Capybara）、D 是迪斯科球（disco globe）、L 是熔岩灯（Lava Lamp））。每次同时展示 3 到 5 个字母，然后换下一组。26 个字母必须用 26 件物品全部呈现，并配有显示该字母的对应下三分之一字幕条。快节奏切换，24FPS 下每件物品约 9 帧。配以舒缓流畅的音乐。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。 · [▶ 官方样片](https://storage.googleapis.com/generativeai-downloads/videos/omni_alphabet_stop_motion.mp4)</sub>

### 雪中女子撑开黄色雨伞

用方括号时间码把一个手持长镜头分成两个节拍。

```text
[0-3s] A continuous handheld shot of a woman in a red coat standing still on a snowy city sidewalk looking forward. [3-6s] She slowly opens a bright yellow umbrella as soft snowflakes fall around her.
```

<details><summary>中文译文</summary>

```text
[0-3s] 连续的手持镜头：一位穿红色外套的女子静静站在积雪的城市人行道上，目视前方。[3-6s] 她缓缓撑开一把亮黄色的伞，柔软的雪花在她身边飘落。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。 · [▶ 官方样片](https://storage.googleapis.com/generativeai-downloads/videos/omni_woman_walking_timing.mp4)</sub>

### 赛博朋克街角的竖屏霓虹雨

先写地点、光、倒影和飞行器，最后点明镜头类型；9:16 画幅同时在 API 调用里设置。

```text
    A futuristic cyberpunk street corner at night with glowing neon rain, reflections on
    wet pavement, and flying vehicles passing overhead. Cinematic vertical establishing shot.
```

<details><summary>中文译文</summary>

```text
夜晚一处未来感十足的赛博朋克街角，霓虹雨闪着光，湿漉路面上映着倒影，飞行器从头顶掠过。电影感的竖屏定场镜头。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。 · [▶ 官方样片](https://storage.googleapis.com/generativeai-downloads/videos/omni_cyberpunk_street_portrait.mp4)</sub>

### 营火旁的巫师帽小狗与护目镜猫头鹰

用自然语言按顺序指派四张参考图（两个角色、两件配饰），不需要特殊标签。

```text
    In a single unbroken scene around a twilight campfire in a forest, use the provided
    images as character and wardrobe references: the golden retriever puppy from the first
    reference image is wearing the starry blue wizard hat from the second reference image,
    and the brown owl from the third reference image is wearing the brass steampunk goggles
    from the fourth reference image. Both characters sit happily together as embers float
    into the evening sky. Do not use the reference images as literal starting frames.
```

<details><summary>中文译文</summary>

```text
在黄昏森林营火旁的一个不间断场景中，把所给图片用作角色和服装参考：第一张参考图里的金毛幼犬戴着第二张参考图里带星星的蓝色巫师帽，第三张参考图里的棕色猫头鹰戴着第四张参考图里的黄铜蒸汽朋克护目镜。两个角色开心地坐在一起，火星飘向夜空。不要把参考图直接用作起始帧。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 把参考图变成书房墙上的画

参考图生视频：把参考图当作新房间墙上的一幅画，并说明它不是首帧。

```text
A continuous handheld shot moving slowly through a cozy Victorian study with warm fireplace lighting. Hanging framed on the wooden wall is a painting depicting the exact scene from the reference image. Do not use the reference image as the literal starting frame.
```

<details><summary>中文译文</summary>

```text
一个连续的手持镜头缓缓穿过一间温馨的维多利亚风格书房，壁炉光线温暖。木墙上挂着一幅装框的画，画的正是参考图中的场景。不要把参考图直接用作起始帧。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 洞穴内的循环光影过渡

把同一张图同时作为首帧和尾帧传入，让光影变化可以循环。

```text
Use the first image as the starting frame and the second image as the ending frame for a smooth continuous looping light transition inside the cavern.
```

<details><summary>中文译文</summary>

```text
把第一张图片用作起始帧，第二张图片用作结束帧，在洞穴内做一段流畅连续、可循环的光影过渡。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 跑车减速，旅人在路边挥手

续写上一段视频，用参考图引入新角色，同时重申沿用完全相同的机位。

```text
[0-10s] The single continuous tracking shot continues unbroken from the exact same camera perspective behind the car. The silver sports car gently slows down near the shoulder of the road as the traveler from the reference image with her yellow backpack comes into view by the railing and waves cheerfully.
```

<details><summary>中文译文</summary>

```text
[0-10s] 同一个连续的跟拍镜头从车后方完全相同的机位不间断地延续。银色跑车在靠近路肩处缓缓减速，这时参考图中那位背着黄色背包的女旅人出现在护栏旁，开心地挥手。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 把车改成金属蓝

对话式编辑：只说要改的那一点，并要求其余保持不变。

```text
Change the car color to metallic blue. Keep everything else the same.
```

<details><summary>中文译文</summary>

```text
把车的颜色改成金属蓝。其他一切保持不变。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 每碰一次镜子就换画风

第二轮编辑按画面里的动作触发，而不是按时间码；第一段视频让她在 0:05、0:07、0:08、0:09 触碰镜子。

```text
The style of the video changes every time the person touches the mirror
```

<details><summary>中文译文</summary>

```text
每当这个人触碰镜子，视频的风格就改变一次
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。 · [▶ 官方样片](https://storage.googleapis.com/generativeai-downloads/videos/omni_mirror_reflection_turn2.mp4)</sub>

### 像素机器人举起灯笼

对生成的像素风静帧做图生视频：只要求动作和飘动的晶尘。

```text
Animate the robot raising its lantern high as shimmering crystal dust swirls gently around the cavern.
```

<details><summary>中文译文</summary>

```text
让机器人高高举起灯笼，闪着微光的晶尘在洞穴中轻轻旋舞。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。 · [▶ 官方样片](https://storage.googleapis.com/generativeai-downloads/videos/omni_robot_raising_lantern.mp4)</sub>

### 无人声无字幕的静谧营火

把不要的人声和画面文字直接写成 No 开头的否定句放进提示词。

```text
A peaceful campfire glowing softly in a misty forest at dusk. No dialogue or voiceover. No text overlay on screen.
```

<details><summary>中文译文</summary>

```text
暮色中薄雾笼罩的森林里，一堆营火静静散发着柔和的光。不要对白或旁白。画面上不要叠加任何文字。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。 · [▶ 官方样片](https://storage.googleapis.com/generativeai-downloads/videos/omni_campfire_misty_forest.mp4)</sub>

### 洞穴崩塌，巨龙苏醒

在已生成的像素画静帧基础上再来一轮：只写新事件，画风自动沿用。

```text
Everything shakes as the cavern crumbles and a dragon wakes up.
```

<details><summary>中文译文</summary>

```text
洞穴崩塌，一切都在震动，一条巨龙苏醒了。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/3ea735d06232f83e2da82f73d3ace15be60074dd/quickstarts/Get_started_Omni.ipynb?plain=1#L711) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 固定视角跟随银色跑车

用几种说法反复强调一镜到底并锁定视角，方便后续续写。

```text
[0-10s] Single unbroken continuous camera shot from a locked perspective gliding forward along a scenic coastal road at sunset. A sleek silver sports car cruises smoothly in front of the camera. Completely continuous unbroken take.
```

<details><summary>中文译文</summary>

```text
[0-10s] 单个不间断的连续镜头，视角固定，沿着日落时分风景优美的海岸公路向前滑行。一辆线条流畅的银色跑车在镜头前方平稳行驶。全程连续、一镜到底。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/3ea735d06232f83e2da82f73d3ace15be60074dd/quickstarts/Get_started_Omni.ipynb?plain=1#L1069) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 跑车在暮色中驶上海岸大桥

多轮续写以“延续镜头”开头，再写下一处转弯和光线变化。

```text
Continue the shot: the car turns smoothly onto a scenic coastal bridge at twilight as distant lighthouses begin to glow.
```

<details><summary>中文译文</summary>

```text
延续镜头：暮色中汽车平稳地转上一座风景优美的海岸大桥，远处的灯塔开始亮起。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/3ea735d06232f83e2da82f73d3ace15be60074dd/quickstarts/Get_started_Omni.ipynb?plain=1#L1107-L1108) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 摊开笔记本上滴答走动的怀表

产品级特写：一件精致物品、它的摆放面和一个细微动作，一镜完成。

```text
Continuous unbroken handheld shot of an ornate antique golden pocket watch resting on an open leather notebook, its second hand ticking smoothly forward.
```

<details><summary>中文译文</summary>

```text
连续不间断的手持镜头：一只华丽的复古金怀表静置在摊开的皮面笔记本上，秒针平稳地向前走动。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/3ea735d06232f83e2da82f73d3ace15be60074dd/quickstarts/Get_started_Omni.ipynb?plain=1#L1478) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 按时间点触镜，为换风格铺垫

精确写出每次触碰的时间点，方便下一轮让每次触碰都换一种风格。

```text
A person stands in front of a mirror. At 0:05, she touches the mirror then she does it again at 0:07, 0:08 and 0:09
```

<details><summary>中文译文</summary>

```text
一个人站在镜子前。在 0:05 时她触碰镜子，之后在 0:07、0:08 和 0:09 再次触碰
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/3ea735d06232f83e2da82f73d3ace15be60074dd/quickstarts/Get_started_Omni.ipynb?plain=1#L1663) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 打出的字浮上墙面又展成直线

让文字与人物互动：打字、文字弧形浮现，再由她伸手把字拉直。

```text
A head-on shot of a woman sitting at a desk behind a closed laptop against a pale green wall. She opens the laptop and begins typing on the keyboard. As she types the words 'This is Omni' appear in a curved formation on the wall above her head in a typewriter font. She then gets up from the chair at the desk and touches the writing so that the 'This is Omni' text unfolds into a straight line.
```

<details><summary>中文译文</summary>

```text
正面镜头：一名女子坐在书桌前，面前是一台合上的笔记本电脑，背后是浅绿色墙壁。她打开电脑开始敲键盘。随着她打字，“This is Omni”几个词以打字机字体呈弧形出现在她头顶上方的墙上。随后她从椅子上起身，触碰这行字，让“This is Omni”舒展成一条直线。
```

</details>

<sub>[Google Cloud GenMedia Creative Studio](https://github.com/GoogleCloudPlatform/genmedia-creative-studio/blob/7eca72ad249c02003d9f662c5ce7aea2a24db5e9/test/eap_omni_agent_platform.py#L134) · [Apache-2.0](https://github.com/GoogleCloudPlatform/genmedia-creative-studio/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 时间码编排：热身、冲刺到航拍

三个时间段最后切到航拍全景，时间轴同时就是分镜表。

```text
[0-5s] A runner stretches at the starting line in early morning mist
[5-10s] They sprint forward along the wet coastal road
[10-15s] Wide aerial shot as the sun breaks over the cliffs
```

<details><summary>中文译文</summary>

```text
[0-5s] 清晨薄雾中，一名跑者在起跑线上拉伸
[5-10s] 跑者沿着湿漉漉的海岸公路向前冲刺
[10-15s] 太阳越过悬崖升起时的航拍全景
```

</details>

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L362-L364) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 参考图画风下的赛博战士

只从参考图借画风，新的主体和动作用文字描述。

```text
A cybernetic warrior walking through a rain-soaked street in the painterly style of the reference image
```

<details><summary>中文译文</summary>

```text
一名赛博改造战士走过雨水浸透的街道，采用参考图的绘画风格
```

</details>

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L118) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 沿用参考视频运镜打光的大提琴手

参考视频提供运镜和打光，文字提供新的表演者。

```text
A cellist performing on stage with the expressive camera movement and lighting style of the reference video
```

<details><summary>中文译文</summary>

```text
一位大提琴手在舞台上演奏，沿用参考视频富有表现力的运镜和打光风格
```

</details>

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L126) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 水晶球无缝循环旋转

循环技巧：首尾帧传同一张图，再写一个持续进行的动作。

```text
A crystal orb spinning continuously in place
```

<details><summary>中文译文</summary>

```text
一颗水晶球在原地持续旋转
```

</details>

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L110) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 两帧之间从白天过渡到黑夜

用大白话说明每张图的角色，而不是用控制标签。

```text
Use the first image as the starting frame and the second image as the final frame, smoothly transitioning from day to night.
```

<details><summary>中文译文</summary>

```text
以第一张图为起始帧、第二张图为结束帧，从白天平滑过渡到夜晚。
```

</details>

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L413) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 三张参考图合成的棚拍走秀

按顺序分配参考图角色（人物、皮包、布景），并声明它们不是起始帧。

```text
A studio fashion sequence: the woman from the first image holds the leather bag from the second image while walking across the set shown in the third image. Use the given images as character, prop, and environment references rather than literal starting frames.
```

<details><summary>中文译文</summary>

```text
一段棚拍时装片段：第一张图中的女子拿着第二张图中的皮包，走过第三张图所示的布景。把这些图片当作角色、道具和环境参考，而不是直接用作起始帧。
```

</details>

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L414) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 小提琴手借用视频的运弓与构图

按素材分工：图片定人物，视频定动作和构图。

```text
The violinist shown in the reference image performs on a dimly lit stage using the bow movement and camera framing from the reference video.
```

<details><summary>中文译文</summary>

```text
参考图中的小提琴手在昏暗的舞台上演奏，沿用参考视频中的运弓动作和镜头构图。
```

</details>

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L415) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 按参考图把外套换成红色大衣

局部替换编辑：指向参考图里的物品，其余一律锁定。

```text
Replace the coat with the red coat from the reference image. Keep everything else the same.
```

<details><summary>中文译文</summary>

```text
把外套换成参考图中的红色外套。其他一切保持不变。
```

</details>

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L149) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 续写切到两人进站的全景

续写时说清是延续还是切镜，并点明仍是那两个角色。

```text
Cut to a wide shot showing the same two characters entering the station
```

<details><summary>中文译文</summary>

```text
切到广角镜头：还是那两个角色，走进车站
```

</details>

<sub>[Gemini Skills Omni guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/gemini-omni-flash-api/SKILL.md?plain=1#L395) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 太空鱼游历行星配地貌标题字

每颗行星套用同一套运镜，给每个标题指定材质，最后要求过渡不跳切。

```text
A 3D animated montage of a cute, bioluminescent cosmic space-fish with big expressive eyes and iridescent fins exploring the Solar System. On each planet, the camera slowly pushes in on the curious fish before zooming out to reveal the vast planetary landscape alongside bold 3D title text crafted from that planet's terrain: first floating over the red canyons of MARS (in chiseled, dusty red sandstone letters), then gliding through the golden rings of SATURN (in swirling amber cloud and glittering ice-crystal letters), and finally swimming through the deep blue storms of NEPTUNE (in wind-carved, frosted sapphire-ice letters), all rendered with rich volumetric lighting and cinematic 3D animation with smooth transitions and no jumps.
```

<details><summary>中文译文</summary>

```text
一段 3D 动画蒙太奇：一条可爱的发光太空鱼，长着灵动的大眼睛和虹彩鱼鳍，正在遨游太阳系。在每颗行星上，镜头先缓缓推向这条好奇的鱼，再拉远展现辽阔的行星地貌，以及用该星球地貌材质打造的粗体 3D 标题字：先漂浮在火星（MARS）的红色峡谷上空（凿刻出来、带尘土感的红砂岩字母），接着滑行穿过土星（SATURN）的金色光环（翻卷的琥珀色云团与闪亮冰晶字母），最后游过海王星（NEPTUNE）深蓝色的风暴（风蚀成形、结着霜的蓝宝石色冰字母），全程以丰富的体积光和电影感 3D 动画呈现，过渡流畅、没有跳切。
```

</details>

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L327) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 绕长椅运镜揭示男子面容

首尾帧已给定，文字只描述连接两者的运镜路径。

```text
The camera moves around the bench to reveal the man's face. One continuous shot with no cuts.
```

<details><summary>中文译文</summary>

```text
镜头绕过长椅移动，露出男子的脸。一个连续镜头，没有剪辑。
```

</details>

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L494) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 企鹅按参考视频连做三个动作

动作迁移：动作由参考视频提供，文字只说明表演者、画幅和时长。

```text
A penguin doing three movements back to back. 9:16 aspect ratio. 7 second video.
```

<details><summary>中文译文</summary>

```text
一只企鹅连续做三个动作。9:16 画幅。7 秒视频。
```

</details>

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L618) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 全息图表从笔记本周围升起

紧凑的产品镜头写法：台面、物体，以及从中升起的动态图形。

```text
A sleek laptop sits on a reflective white desk as clean 3D holographic bar charts and upward-trending line graphs rise into the air around it.
```

<details><summary>中文译文</summary>

```text
一台时尚的笔记本电脑放在反光的白色桌面上，简洁的 3D 全息柱状图和上扬的折线图在它周围升入空中。
```

</details>

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L678) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 开放命题：孤独机器人找到友情

刻意只给主题，剧情、场景和分镜全交给模型发挥。

```text
Create a video about a lonely robot who finds friendship in a most unexpected place.
```

<details><summary>中文译文</summary>

```text
制作一段视频，讲述一个孤独的机器人在最意想不到的地方找到友情。
```

</details>

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L722) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 带标签的饼干食材滑动巡览

写一个连续滑动运镜、每样食材标签的弹出与消失，以及定格收尾。

```text
Raw cookie ingredients beautifully laid out on a kitchen counter. The view glides smoothly from one ingredient to the next. As each individual ingredient fills the view, a sleek 3D text graphic pops up to label it. The sequence finishes by resting intimately on the rich textures and details of the final ingredient after the label disappears.
```

<details><summary>中文译文</summary>

```text
厨房台面上精心摆放着做饼干的生食材。画面从一种食材平滑地滑向下一种。每当某样食材占满画面，一个精致的 3D 文字图形弹出为它标注。最后标签消失，镜头停在最后一样食材上，贴近细看它丰富的质感和细节。
```

</details>

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L765) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 一次对小狗视频做三处改动

用几句短句一次列出多处精确替换：动物、配饰和道具。

```text
Change the dog to the cat. Remove the backpack and add a propeller hat. Change the tennis balls to balls of yarn.
```

<details><summary>中文译文</summary>

```text
把狗换成那只猫。去掉背包，加一顶螺旋桨帽。把网球换成毛线球。
```

</details>

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L967) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 续写：小狗跑进会议室打字

一句话续写下一个笑点，角色自然延续。

```text
The dog runs into a conference room and starts to type on a computer.
```

<details><summary>中文译文</summary>

```text
小狗跑进一间会议室，开始在电脑上打字。
```

</details>

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L1011) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 黏土动画讲解牛顿第一定律

讲解类指令：定材质、不出现手、口型同步，并指定要演示的物理瞬间。

```text
A claymation explainer of Newton's First Law of Motion, everything is made out of clay, no hands, stop motion, sync character's words to mouth movements, show a cute ball character moving and then being stopped by a wall
```

<details><summary>中文译文</summary>

```text
用黏土动画讲解牛顿第一运动定律，所有东西都用黏土制作，不出现手，定格动画，角色说的话要与口型同步，展示一个可爱的小球角色运动起来，然后被一堵墙挡停
```

</details>

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L1061) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 橘色小猫攀爬老橡树

爪子抠进树皮这样的细小物理细节，让手持一镜更可信。

```text
A fluffy ginger kitten carefully climbing the gnarled trunk of an old oak tree, tiny claws digging into the bark as it pulls itself higher in a single continuous handheld shot.
```

<details><summary>中文译文</summary>

```text
一只毛茸茸的橘色小猫小心翼翼地攀爬老橡树盘结的树干，小爪子抠进树皮，一点点把自己往上拽，单个连续的手持镜头。
```

</details>

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L1146) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 无人机掠过晨雾日出山谷

先写飞行画面路径，再单独一段声音设计叠加风、鸟鸣和配乐起伏，注明无对白。

```text
A sweeping cinematic drone shot flying low over a misty mountain valley at sunrise, gliding above a winding river and pine forest as golden light breaks over the distant peaks. Wisps of fog drift through the trees. Sound design: gentle wind, distant birdsong, and a soft orchestral swell. No dialogue.
```

<details><summary>中文译文</summary>

```text
一段舒展的电影感无人机镜头，在日出时分低空掠过雾气弥漫的山谷，滑过蜿蜒的河流和松林上空，金色阳光越过远处山峰洒下。缕缕薄雾在林间飘荡。声音设计：轻风、远处鸟鸣和柔和渐起的管弦乐。没有对白。
```

</details>

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb?plain=1#L1219) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 行李箱打开变身旅行贴纸广告

把产品动作按顺序串写：滚动、立起、拉开、打开、出字、贴纸弹出。

```text
A single continuous shot of a hard-shell suitcase rolling. It stops, stands vertically, unzips alongside and then opens in half. The wheels and shell stay solid. White bubbly retro text reading 'Omnicase' pops out of the center. Colorful travel stickers pop up around the text: a plane, palm tree, boat, city skyline, and a train.
```

<details><summary>中文译文</summary>

```text
一个连续镜头：硬壳行李箱向前滚动，停下后竖直立起，沿侧边拉开拉链，对半打开。轮子和箱壳保持完整不变形。白色泡泡复古字体的“Omnicase”从中央弹出。彩色旅行贴纸在文字周围冒出：飞机、棕榈树、轮船、城市天际线和火车。
```

</details>

<sub>[Google Cloud generative-ai Omni notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/2fae7332f040c7a418771c4cb8fefd13906dbbd7/vision/getting-started/gemini_omni_flash_video_gen.ipynb?plain=1#L408) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（35）

### 🚀 产品发布与广告

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=krevixai-640919&amp;lang=zh">黑手套凌空调出一杯咖啡</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 135 · <a href="https://x.com/KrevixAi/status/2098754302877577475">提示词 ↗</a></sub><br>纯黑背景里，戴黑手套的双手把飞溅的咖啡、牛奶和一团奶泡收进杯中，适合放在咖啡店官网。做法是把分镜图传进 Gemini Omni，提示词在帖子串里。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/Strength04_X/status/2078516405251801458"><img src="https://pbs.twimg.com/amplify_video_thumb/2078516364617412608/img/3ZkDsLc3WJdQHPwF?format=webp&amp;name=small" alt="按分镜板做出的平底锅广告" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=strength04_x-801458&amp;lang=zh">按分镜板做出的平底锅广告</a></b><br><sub>Gemini Omni · @Strength04_X · 🔖 772</sub><br>竖屏厨房广告：不粘锅特写、煎蛋、翻转露出锅底。先用 GPT Image 2 排出八格分镜板，再交给 Gemini Omni Flash 生成视频。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/Strength04_X/status/2094760813794111843"><img src="https://pbs.twimg.com/amplify_video_thumb/2094760684235988992/img/7mUMfjmVJ1sdE5XG?format=webp&amp;name=small" alt="水珠与椰壳飞溅的椰子水广告" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=strength04_x-111843&amp;lang=zh">水珠与椰壳飞溅的椰子水广告</a></b><br><sub>Gemini Omni 1.1 · @Strength04_X · 🔖 667</sub><br>冰镇瓶身、瓶盖、飞起的椰壳和水花组成一条竖屏饮料广告，按八个场景的分镜板规划。作者用 Nano Banana 2 和 Gemini Omni Flash 1.1 制作。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=krevixai-822040&amp;lang=zh">黑手套一挥，沙发一款款换场</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 345 · <a href="https://x.com/KrevixAi/status/2099935075093622827">提示词 ↗</a></sub><br>上传分镜图，用 Gemini Omni 生成第一人称家具广告：黑手套在暗色影棚里一挥换一款沙发，最后选中的那款落进布置好的客厅；提示词在回复里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/KrevixAi/status/2101930638022410525"><img src="https://pbs.twimg.com/amplify_video_thumb/2101930263722795009/img/2uKVaBLcYKHITR-W?format=webp&amp;name=small" alt="车模组装喷红，最后像真车亮相" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=krevixai-410525&amp;lang=zh">车模组装喷红，最后像真车亮相</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 265 · <a href="https://x.com/KrevixAi/status/2101930645320618466">提示词 ↗</a></sub><br>戴手套的手拼装一台车模，装发动机、刹车盘和大灯，把白车身喷成红色，最后在展台上像真车一样亮相，是给汽修店用的短视频模板。做法是把分镜图传进 Gemini Omni，再配上帖子串里的提示词。</td><td width="50%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Gorden_Sun/status/2118541880136991028"><img src="https://pbs.twimg.com/amplify_video_thumb/2118541472677150720/img/1FX7OzZ3ZzaaAHqZ?format=webp&amp;name=small" alt="下雪天在家包饺子" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gorden_sun-991028&amp;lang=zh">下雪天在家包饺子</a></b><br><sub>Gemini Omni 1.2 · @Gorden_Sun · 🔖 106</sub><br>柔和的动画风：下雪天女子在窗边揉面、包馅、下锅、装盘，做了一顿饺子。用 Gemini Omni 1.2 做的，作者认为有 Seedance 2.0 的九成水平，快很多也便宜很多，但审核很严。</td><td width="50%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/FlowbyGoogle/status/2085812758726262812"><img src="https://pbs.twimg.com/amplify_video_thumb/2085812238871605248/img/nCj0eSyVF1LxUWV4?format=webp&amp;name=small" alt="绿幕动作戏换成新角色场景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=flowbygoogle-262812&amp;lang=zh">绿幕动作戏换成新角色场景</a></b><br><sub>Gemini Omni · @FlowbyGoogle · 🔖 331</sub><br>Google Flow 官方给的两步做法：先把动作戏当绿幕表演生成出来，再让 Gemini Omni 沿用动作和运镜，换上新角色和走廊场景。帖子里给了改片提示词的开头。</td><td width="50%"></td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/ViralOps_/status/2120299717041004544"><img src="https://pbs.twimg.com/amplify_video_thumb/2120163342971285504/img/jePmrVMhMY3yR4K3?format=webp&amp;name=small" alt="卧室自拍碎碎念，手持晃动很真实" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=viralops_-004544&amp;lang=zh">卧室自拍碎碎念，手持晃动很真实</a></b><br><sub>Gemini Omni 1.2 · @ViralOps_ · 🔖 216 · <a href="https://x.com/ViralOps_/status/2120299717041004544">提示词 ↗</a></sub><br>在 Google Flow 里用 Gemini Omni Flash 1.2，把一张参考照片变成 15 秒竖屏自拍：女生吐槽自己消息删了又打、盯半天最后还是没发。原帖给了带时间段和台词的完整提示词。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/johnAGI168/status/2094291245879160940"><img src="https://pbs.twimg.com/amplify_video_thumb/2094290992283140096/img/MaogORzgUA2lkwi6?format=webp&amp;name=small" alt="换装自拍延时打卡中国地标" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=johnagi168-160940&amp;lang=zh">换装自拍延时打卡中国地标</a></b><br><sub>Gemini Omni 1.1 · @johnAGI168 · 🔖 142 · <a href="https://x.com/johnAGI168/status/2094291245879160940">提示词 ↗</a></sub><br>提示词要求上传的人物用 10 秒自拍延时打卡 20 处中国名胜，按节拍跳切，衣服跟着当地风格换。作者直言 Gemini Omni 1.1 Flash 的人脸一致性还不够好。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/fxmqs/status/2118686591594180730"><img src="https://pbs.twimg.com/amplify_video_thumb/2118686547251986432/img/-WvUb9ALVtoKKO9F?format=webp&amp;name=small" alt="千禧年西湖DV录像，双模型同题" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fxmqs-180730&amp;lang=zh">千禧年西湖DV录像，双模型同题</a></b><br><sub>Seedance 2.5 · @fxmqs · 🔖 17 · <a href="https://x.com/fxmqs/status/2118686591594180730">提示词 ↗</a></sub><br>同一段按秒写的提示词，上面是 Seedance 2.5，下面是 Gemini Omni 1.2 Flash：模仿2000年朋友用 Mini DV 随手拍女孩逛西湖。提示词把裙子、凉鞋和发夹在四段里锁得很死。</td><td width="50%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Tao100086/status/2130630939667787945"><img src="https://pbs.twimg.com/amplify_video_thumb/2130629589085130752/img/o2pTIRO2e7LCHrCy?format=webp&amp;name=small" alt="滚动网页看臊子面一步步做好" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tao100086-787945&amp;lang=zh">滚动网页看臊子面一步步做好</a></b><br><sub>Gemini Omni 1.2 · @Tao100086 · 🔖 702</sub><br>页面往下滚，面团甩成宽面，最后变成一碗山西油泼臊子面，思路借自一个走红的可颂网站。先让 Nano Banana 3 在同一机位画好 6 张图，Gemini Omni 1.2 Flash 接出 5 段变形视频，再拆帧绑到画布上随滚轮播放。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ozansihay-310798&amp;lang=zh">一词一屏的土耳其语动态文字</a></b><br><sub>Gemini Omni · @ozansihay · 🔖 1.6k · <a href="https://x.com/ozansihay/status/2061015300737310798">提示词 ↗</a></sub><br>每个土耳其语单词单独占一屏，换底色、换入场动画、配音效，连起来是一句介绍这个模型的话。给 Gemini Omni Flash 的完整提示词就在帖里。</td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/vladdubchak_x/status/2079607787475128622"><img src="https://pbs.twimg.com/amplify_video_thumb/2079599766594342912/img/X3cavUW2Ppw9Ae6v?format=webp&amp;name=small" alt="Vox 风纸片拼贴动画讲解" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vladdubchak_x-128622&amp;lang=zh">Vox 风纸片拼贴动画讲解</a></b><br><sub>Gemini Omni · @vladdubchak_x · 🔖 213</sub><br>几块剪纸画面并排动起来：跳台上的跳水者、凿开晶脉的矿工、被飞蛾环绕的提灯人。团队用自己开源的 Skill 调用 Gemini Omni 制作。</td><td width="50%" valign="top"><a href="https://x.com/enepty/status/2079459279552286905"><img src="https://pbs.twimg.com/amplify_video_thumb/2079459251907678208/img/IQVbiHOIrtLsSXwC?format=webp&amp;name=small" alt="剪纸风延时：炒饭摊从开火到爆满" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=enepty-286905&amp;lang=zh">剪纸风延时：炒饭摊从开火到爆满</a></b><br><sub>Gemini Omni · @enepty · 🔖 824 · <a href="https://x.com/enepty/status/2079459279552286905">提示词 ↗</a></sub><br>泛黄的地图纸上，贴纸风厨师炒起印尼炒饭，小摊搭好，人群顺着虚线路线涌来，很快坐满了。作者用 Gemini 生成，并公开了文字提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=krevixai-960664&amp;lang=zh">微距镜头看完整个补牙过程</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 80 · <a href="https://x.com/KrevixAi/status/2098824819420848303">提示词 ↗</a></sub><br>黑色背景里，牙钻清掉龋坏，针头挤入填充材料，抛光头给臼齿收尾。作者把分镜图传给 Gemini Omni 生成，按时间写的提示词放在回复里。</td><td width="50%" valign="top"><a href="https://x.com/LeeLinAI123/status/2082814797083545947"><img src="https://pbs.twimg.com/amplify_video_thumb/2082813562137804801/img/h9jfOQ1-NW_lgAjU?format=webp&amp;name=small" alt="埃菲尔铁塔照图纸逐块拼装" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leelinai123-545947&amp;lang=zh">埃菲尔铁塔照图纸逐块拼装</a></b><br><sub>Gemini Omni · @LeeLinAI123 · 🔖 23 · <a href="https://x.com/LeeLinAI123/status/2082814797083545947">提示词 ↗</a></sub><br>在一张复古工程图背景上，铁塔的格构支腿、平台和塔尖依次归位。用 Gemini Omni 以一张参考图当首帧生成，超长提示词把每个部件和装配顺序都列清楚了。</td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tanglele0318-092250&amp;lang=zh">配节气题字的烟雨自然短片</a></b><br><sub>Gemini Omni 1.2 · @tanglele0318 · 🔖 324</sub><br>带水珠的茶叶、风中枝条、暮色湖面上掠过的飞鸟，配节气题字。Opus 5.5 驱动的 Bot 调度 Google Flow：Nano Banana 2.1 出静帧，Omni 1.2 Flash 生视频，Lyria 配乐。</td><td width="50%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ozansihay/status/2085420070952649179"><img src="https://pbs.twimg.com/amplify_video_thumb/2085419634270851072/img/AG3fNuGcYtKaTg8F?format=webp&amp;name=small" alt="原始人恐龙演唱会：七个模型对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ozansihay-649179&amp;lang=zh">原始人恐龙演唱会：七个模型对比</a></b><br><sub>Seedance 2.5 · @ozansihay · 🔖 178 · <a href="https://x.com/ozansihay/status/2085420070952649179">提示词 ↗</a></sub><br>用同一条土耳其语提示词，让 FLUX 3、Seedance 2.0 和 2.5、MiniMax H3、Kling 3.0、Gemini Omni Flash、Grok Imagine 1.5 依次生成一场纪录片质感的原始人演唱会，恐龙就在附近走动。原帖附完整提示词。</td><td width="50%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kodama_aiojisan/status/2124344622327689338"><img src="https://pbs.twimg.com/amplify_video_thumb/2124331335510810624/img/Bd-g0bS7cvDJ3yiC?format=webp&amp;name=small" alt="Blender 画面变黄昏东京航拍" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kodama_aiojisan-689338&amp;lang=zh">Blender 画面变黄昏东京航拍</a></b><br><sub>Gemini Omni 1.2 · @kodama_aiojisan · 🔖 2.3k</sub><br>黄昏时分掠过亮灯高楼、飞向东京塔的航拍：先在 Colab 上用 Blender 渲染，再交给 Gemini Omni 1.2 Flash 生成，全程在 Antigravity 里完成。画面标注了日本 PLATEAU 城市模型。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/leaf_sanren/status/2126944249136730359"><img src="https://pbs.twimg.com/amplify_video_thumb/2126733066127499264/img/LyjNITzjS6Fc_fnj?format=webp&amp;name=small" alt="维港穿越机航拍的两版对比" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leaf_sanren-730359&amp;lang=zh">维港穿越机航拍的两版对比</a></b><br><sub>Gemini Omni · @leaf_sanren · 🔖 1.4k</sub><br>两条维港夜景航拍用同一套地图数据和 Colab 显卡：能看参考视频动态的 Antigravity 让镜头贴水疾飞再猛然拉升，只能抽帧看图的 Claude Code 版则又平又慢。Blender 预演再由 Gemini Omni 转成实拍质感，帖子给出相机参数和提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/jerrod_lew/status/2119026684443967902"><img src="https://pbs.twimg.com/amplify_video_thumb/2119026660788015104/img/uqKidWJ2pGSIEpPT?format=webp&amp;name=small" alt="高楼层层拼装，镜头猛推细节" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jerrod_lew-967902&amp;lang=zh">高楼层层拼装，镜头猛推细节</a></b><br><sub>Gemini Omni 1.2 · @jerrod_lew · 🔖 232 · <a href="https://x.com/jerrod_lew/status/2119026702282338443">提示词 ↗</a></sub><br>从一张上传的城市建筑图出发，大楼像分层组装一样往上长，镜头不时猛推到局部。用 Gemini Omni 1.2 Flash 生成，图片和提示词在评论区。</td><td width="50%" valign="top"><a href="https://x.com/XiaoKooeye/status/2085747183446630895"><img src="https://pbs.twimg.com/amplify_video_thumb/2085747104887296000/img/3w6DUV3WNpI-NsO0?format=webp&amp;name=small" alt="云做的女子在雪山之上荡秋千" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=xiaokooeye-630895&amp;lang=zh">云做的女子在雪山之上荡秋千</a></b><br><sub>Gemini Omni · @XiaoKooeye · 🔖 13 · <a href="https://x.com/XiaoKooeye/status/2085747240300339568">提示词 ↗</a></sub><br>由云雾塑成的女子坐在高悬雪峰之上的秋千上，捧住飘来的气泡，随后一只白鸟从她手中飞起，飞向太阳。创作者用 Gemini Omni 文生视频完成，提示词放在评论里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/MrDasCreates/status/2118899067816484872"><img src="https://pbs.twimg.com/media/HWfXVn7aYAA8r3X?format=webp&amp;name=small" alt="富士山日出快切旅行短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mrdascreates-484872&amp;lang=zh">富士山日出快切旅行短片</a></b><br><sub>Gemini Omni 1.2 · @MrDasCreates · 🔖 27</sub><br>富士山清晨的快切短片：红色宝塔、直通山峰的空荡老街、山顶被风卷起的雪。用 Gemini Omni 1.2 Flash 生成，回复里贴了要求 15 个一秒镜头的详细提示词。</td><td width="50%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/TechieBySA/status/2094066231997354159"><img src="https://pbs.twimg.com/media/HQ-eGSTXIAAEwom?format=webp&amp;name=small" alt="一针一线绣出世界名胜" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=techiebysa-354159&amp;lang=zh">一针一线绣出世界名胜</a></b><br><sub>Gemini Omni 1.1 · @TechieBySA · 🔖 247 · <a href="https://x.com/TechieBySA/status/2094066239760974233">提示词 ↗</a></sub><br>彩线在布面上一针针绣出埃菲尔铁塔、斗兽场等名胜，立体感很强。用 Gemini Omni Flash 1.1 生成，提示词在回复里。</td><td width="50%" valign="top"><a href="https://x.com/Strength04_X/status/2085930145374966138"><img src="https://pbs.twimg.com/amplify_video_thumb/2085929356984209408/img/n0G_b8-9K6cT0mK1?format=webp&amp;name=small" alt="一砖一瓦搭出带泳池的微缩农舍" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=strength04_x-966138&amp;lang=zh">一砖一瓦搭出带泳池的微缩农舍</a></b><br><sub>Gemini Omni · @Strength04_X · 🔖 1.3k · <a href="https://x.com/Strength04_X/status/2085930397666328858">提示词 ↗</a></sub><br>桌面微缩施工：抹灰砌砖、盖起红瓦农舍，最后泳池注满水。用 Nano Banana 2 搭配 Gemini Omni Flash 制作，提示词和流程在帖串里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Strength04_X/status/2086643354385944937"><img src="https://pbs.twimg.com/amplify_video_thumb/2086643004144828416/img/SVLu_dQVDmQ7ReY_?format=webp&amp;name=small" alt="树枝上一步步搭成迷你豪华树屋" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=strength04_x-944937&amp;lang=zh">树枝上一步步搭成迷你豪华树屋</a></b><br><sub>Gemini Omni Flash · @Strength04_X · 🔖 461 · <a href="https://x.com/Strength04_X/status/2086643633521041855">提示词 ↗</a></sub><br>树枝上一座迷你小木屋逐步成形：先是木框架和水平尺，再铺木瓦、刷外墙、点亮窗灯，手指像做模型一样摆放细节。静帧用 Nano Banana 2 生成，动画用 Gemini Omni Flash。</td><td width="50%" valign="top"><a href="https://x.com/Strength04_X/status/2088098956534493293"><img src="https://pbs.twimg.com/amplify_video_thumb/2088098330937278464/img/EdR_2LS4IA1NyWVq?format=webp&amp;name=small" alt="巨手在湖边搭出迷你小木屋" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=strength04_x-493293&amp;lang=zh">巨手在湖边搭出迷你小木屋</a></b><br><sub>Gemini Omni Flash · @Strength04_X · 🔖 182 · <a href="https://x.com/Strength04_X/status/2088099110641607165">提示词 ↗</a></sub><br>一双大手在水边小平台上搭木框架，最后建成带屋顶和露台的迷你小屋。Nano Banana 2 出图，再由 Gemini Omni Flash 做成视频。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Stellakjbk/status/2080664490132029518"><img src="https://pbs.twimg.com/amplify_video_thumb/2080662952865054720/img/bWTBoIdTVhwqMgqH?format=webp&amp;name=small" alt="胖橘猫追灰鼠的厨房闹剧" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=stellakjbk-029518&amp;lang=zh">胖橘猫追灰鼠的厨房闹剧</a></b><br><sub>Gemini Omni · @Stellakjbk · 🔖 31 · <a href="https://x.com/Stellakjbk/status/2080664490132029518">提示词 ↗</a></sub><br>原创角色的 3D 追逐闹剧：胖橘猫追着灰老鼠，一头扎进面粉袋，又踩上扫地机器人，一路闹到冰箱前。原帖附完整中文提示词，要求一个镜头侧面跟拍到底，上一个动作自然带出下一个。</td><td width="50%" valign="top"><a href="https://x.com/AiwithBloodline/status/2088227986881609877"><img src="https://pbs.twimg.com/amplify_video_thumb/2088227927632883712/img/-aRf1Zh0Nm3cuuJT?format=webp&amp;name=small" alt="纸上草莓一路变成一碗水果奶昔" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aiwithbloodline-609877&amp;lang=zh">纸上草莓一路变成一碗水果奶昔</a></b><br><sub>Gemini Omni · @AiwithBloodline · 🔖 26 · <a href="https://x.com/AiwithBloodline/status/2088227986881609877">提示词 ↗</a></sub><br>全程俯拍：先用手机拍下白纸上的一颗草莓，再往玻璃碗里加水果和牛奶，最后变成一碗点缀薄荷叶的粉色甜品。用 Gemini Omni Flash 按一套填空式提示词生成，玩法是铅笔画出来的东西变成真食物。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/Fujimoto_hina/status/2133142785008210064"><img src="https://pbs.twimg.com/amplify_video_thumb/2133142715680645121/img/WVkHZRswk-0MX6i8?format=webp&amp;name=small" alt="巨手用胶枪救活微缩瀑布" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fujimoto_hina-210064&amp;lang=zh">巨手用胶枪救活微缩瀑布</a></b><br><sub>Gemini Omni · @Fujimoto_hina · 🔖 13 · <a href="https://x.com/Fujimoto_hina/status/2133142785008210064">提示词 ↗</a></sub><br>微缩山村里，一只巨手用发光胶补上崖壁裂缝，瀑布随即重新奔涌，金色锦鲤跃出水面，小人们欢呼。用 Google Gemini 生成，帖里附了完整的 JSON 提示词。</td><td width="50%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/alexanderchen/status/2060322611586834518"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2060322564765835266/pu/img/k6qR2yVDOir5fUle?format=webp&amp;name=small" alt="屏幕里的小鸟跳到手心上" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alexanderchen-834518&amp;lang=zh">屏幕里的小鸟跳到手心上</a></b><br><sub>Gemini Omni · @alexanderchen · 🔖 701 · <a href="https://x.com/alexanderchen/status/2060322614506107225">提示词 ↗</a></sub><br>作者把一段视频交给 Gemini Omni：屏幕上是作者拍过的斑胸草雀照片，下方伸着一只手。模型让小鸟活过来，跳出画面落到手心上。提示词在回复串里。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/maxescu/status/2060431716934877264"><img src="https://pbs.twimg.com/amplify_video_thumb/2060430999583145984/img/51jEkujoJKWCrM9a?format=webp&amp;name=small" alt="一段候诊室视频的多种改法" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=maxescu-877264&amp;lang=zh">一段候诊室视频的多种改法</a></b><br><sub>Gemini Omni · @maxescu · 🔖 227</sub><br>上面是两人坐在候诊椅上的原片，下面是 Gemini Omni 的各种改法：换到窗边、长椅上，甚至变成桌上一张张拍立得。原片由 Seedance 2.0 生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/KrevixAi/status/2094338682324938835"><img src="https://pbs.twimg.com/amplify_video_thumb/2094338550841958400/img/MW0YK48BnI2b8SHX?format=webp&amp;name=small" alt="折纸展开，毛坯房变成客厅" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=krevixai-938835&amp;lang=zh">折纸展开，毛坯房变成客厅</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 187 · <a href="https://x.com/KrevixAi/status/2094338687169347822">提示词 ↗</a></sub><br>戴手套的手一拉，墙面像折纸一样层层展开，水泥毛坯房变成亮着灯带的客厅。把改造前后两张照片传进 Gemini Omni，提示词在帖子串里。</td><td width="50%" valign="top"><a href="https://x.com/alexanderchen/status/2057176690519089166"><img src="https://pbs.twimg.com/amplify_video_thumb/2057176000459612161/img/wTZ0HcgL_8PHxwbY?format=webp&amp;name=small" alt="手一碰，玻璃壶接连换材质" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alexanderchen-089166&amp;lang=zh">手一碰，玻璃壶接连换材质</a></b><br><sub>Gemini Omni · @alexanderchen · 🔖 165 · <a href="https://x.com/alexanderchen/status/2057176691903279524">提示词 ↗</a></sub><br>手一握住玻璃壶，Gemini Omni 就在形状和动作不变的情况下换掉它的材质。回复串里的提示词要求每秒换一种，最后变成带故障感的线框全息影像消失。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leaf_sanren-115170&amp;lang=zh">列宾名画里的浪花和人动起来了</a></b><br><sub>Gemini Omni · @leaf_sanren · 🔖 1.3k</sub><br>列宾名画《多自由啊》里笑着的两个人和翻涌的浪花动了起来，还带环境声。作者让 Antigravity 切出 4 张首帧，用 Google Flow 的 Omni 模型生成 360p 片段，FFmpeg 拼接后在 Colab 上超分到 1080p，只花了 32 个积分。</td><td width="50%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
