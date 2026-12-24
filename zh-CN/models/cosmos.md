# Cosmos

[← 全部模型](../../README.zh-CN.md) · [English](../../models/cosmos.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=cosmos&lang=zh)

> 英伟达开源的全模态世界模型，能生成和理解视频、声音和机器人动作，主要用于机器人和自动驾驶；有 4B、16B、64B 三档。

| | |
|---|---|
| **最新版本** | 3 |
| **发布时间** | 2026-05 |
| **状态** | 可用 |
| **厂商** | 英伟达 |
| **哪里能用** | 开源权重（Hugging Face）和 NIM 容器；可在 build.nvidia.com 试用 |
| **价格** | 免费（OpenMDW-1.1 许可证） |
| **单条时长** | 5-400 帧（默认 189 帧，24 帧率下约 8 秒） |
| **分辨率** | 256p 到 720p |
| **声音** | 48kHz 立体声 |
| **输入方式** | 纯文字、图生视频、视频输入与编辑 |

三档分别是 Super 64B、Nano 16B、Edge 4B（2026 年 7 月加入）。

## Cosmos 提示词怎么写

**公式**

```text
[主体及外貌]在[地点][按顺序做什么]。
[景别]，[机位角度]，[运镜]。
[光线]和[风格]。
声音：[音效、环境声、人声]。
输出：[720p]、[16:9]、[5s]、[24 fps]。
```

**要这样写**

- 扩写成结构化 JSON 再生成，画质最好。
- 分辨率、画幅、时长、帧率直接写明。
- JSON 里给动作标时间（如 0:00-0:05），再按秒叙述一遍全片。
- 带上模型示例附带的负向提示词。

**别这样写**

- 别把生成结果当成物理上准确的仿真。
- 要求动作稳定时，别硬上长时长、高分辨率。
- 别指望被遮挡的物体再出现时一模一样。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**给官方扩写器的大白话输入，它会返回模型读取的 JSON。**

```text
A yellow warehouse robot with a single gripper arm lifts a blue plastic crate from a low pallet, turns, and sets it on a conveyor. Wide shot at eye level, static camera. Cool overhead warehouse lighting, realistic live action. Sound: motor whine, a soft thud as the crate lands, distant forklift beeps. Output: 720p, 16:9, 5s, 24 fps.
```

[官方提示指南 ↗](https://github.com/NVIDIA/cosmos-framework/blob/main/docs/prompt_upsampling.md) · [Cosmos ↗](https://research.nvidia.com/labs/cosmos-lab/cosmos3/)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 采砂作业航拍

从开场到最后一帧描述航拍纪录镜头，中途让推土机入画。

```text
The video opens with an aerial view of a large-scale sand mining construction operation, showcasing extensive piles of brown sand meticulously arranged in parallel rows. A central water channel, fed by a water pipe, flows through the middle of these sand heaps, creating ripples and movement as it cascades down. The surrounding area features dense green vegetation on the left, contrasting with the sandy terrain, while a body of water is visible in the background on the right. As the video progresses, a piece of heavy machinery, likely a bulldozer, enters the frame from the right, moving slowly along the edge of the sand piles. This machinery's presence indicates ongoing construction work in the operation. The final frame captures the same scene, with the water continuing its flow and the bulldozer still in motion, maintaining the dynamic yet steady pace of the construction activity.
```

<details><summary>中文译文</summary>

```text
视频以大型采砂施工作业的航拍开场，大片棕色砂堆整齐地排成平行的行列。一条由水管供水的中央水渠从砂堆间流过，水流倾泻而下，激起涟漪和动感。左侧是茂密的绿色植被，与砂质地面形成对比，右侧背景中能看到一片水域。随着视频推进，一台重型机械（很可能是推土机）从右侧进入画面，沿砂堆边缘缓慢移动，表明施工仍在进行。最后一帧呈现同样的场景，水继续流淌，推土机仍在移动，施工节奏活跃而平稳。
```

</details>

<sub>[Hugging Face Diffusers Cosmos examples](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/src/diffusers/pipelines/cosmos/pipeline_cosmos2_5_predict.py#L157) · [Apache-2.0](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 铸造车间浇注铁水（结构化 JSON）

每个元素单独成条，声音也写进去，固定机位拍出带声音的工业画面。

```text
{
  "subjects": [
    {
      "description": "A large industrial crucible (ladle) made of heavy steel, blackened and scorched from repeated use, with a wide rim tilted to pour. Its interior glows incandescent orange-yellow from the molten metal it contains.",
      "appearance_details": "Riveted metal body, reinforcement bands, heat-scarred exterior with rust and slag crust, bright emissive opening at the pouring lip",
      "relationship": "Primary source of the molten metal stream flowing into the mold below",
      "location": "Top-left of frame",
      "relative_size": "Large within frame",
      "orientation": "Tilted forward and downward, spout angled toward the mold",
      "pose": "Suspended and tipped for pouring",
      "action": "Pouring molten metal in a continuous stream",
      "state_changes": "No significant change; steady pour maintained throughout.",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 1,
      "number_of_arms": 0,
      "number_of_legs": 0
    },
    {
      "description": "A long vertical stream of molten metal flowing from the crucible to the mold, glowing with fierce orange, yellow, and near-white hues, throwing off a constant shower of sparks.",
      "appearance_details": "Liquid, ribbon-like stream with shimmering luminous surface, pulsing brightness, sparks arcing outward and falling in bright trails",
      "relationship": "Connects crucible to mold; central visual element of the scene",
      "location": "Center of frame, extending vertically",
      "relative_size": "Large within frame",
      "orientation": "Flowing downward",
      "pose": "Elongated vertical column of liquid metal",
      "action": "Cascading steadily into the mold with sparks scattering outward",
      "state_changes": "No significant change; continuous flow and sparking.",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 1,
      "number_of_arms": 0,
      "number_of_legs": 0
    },
    {
      "description": "A heavy industrial mold receiving the molten metal, its rim glowing from the intense heat as the liquid fills it.",
      "appearance_details": "Thick steel sides, scorched surfaces, incandescent pool forming at the top, splashes and sparks erupting on impact",
      "relationship": "Receiver of the molten stream from the crucible above",
      "location": "Lower center of frame",
      "relative_size": "Medium within frame",
      "orientation": "Facing upward to receive pour",
      "pose": "Stationary, fixed in place",
      "action": "Being filled with molten metal; emitting sparks at the impact point",
      "state_changes": "No significant change; fill level rises imperceptibly.",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 1,
      "number_of_arms": 0,
      "number_of_legs": 0
    }
  ],
  "background_setting": "The interior of a heavy steel mill or foundry, filled with industrial machinery: support girders, catwalks, overhead gantries, conveyor belts, pipes, and control equipment. The space is cavernous and dim, with silhouetted structures receding into the darkness, all bathed in the warm orange glow cast by the molten metal. Residual smoke and heat haze drift through the air.",
  "lighting": {
    "conditions": "Low ambient industrial lighting dominated by the intense incandescent glow of the molten metal",
    "direction": "Primary light source emanates from the pouring stream at center-left, radiating outward",
    "shadows": "Deep, long shadows cast behind machinery; harsh contrast between glowing foreground and dark background",
    "illumination_effect": "Dramatic chiaroscuro bathing the entire scene in warm orange and amber tones, with flickering highlights from sparks"
  },
  "aesthetics": {
    "composition": "Diagonal flow from upper-left crucible down to lower-center mold, with the glowing stream as the visual spine of the frame; dark industrial structures frame the scene",
    "color_scheme": "Dominant fiery oranges, yellows, and whites at the molten stream; deep blacks, charcoals, and rust browns in the surroundings",
    "mood_atmosphere": "Intense, powerful, industrial, dangerous, hypnotic",
    "patterns": ""
  },
  "cinematography": {
    "camera_motion": "Static",
    "framing": "Wide shot",
    "camera_angle": "Eye-level",
    "depth_of_field": "Deep",
    "focus": "Sharp focus on the molten stream and pouring point",
    "lens_focal_length": "Standard wide-angle, approximately 28-35mm equivalent"
  },
  "style_medium": "Live-action video",
  "artistic_style": "Realistic industrial documentary cinematography",
  "context": "Documentation of a steel mill casting operation where molten metal is poured from a ladle into a mold",
  "actions": [
    {
      "time": "0:00-0:05",
      "description": "The crucible steadily pours a glowing stream of molten metal into the mold below, with sparks continuously scattering outward from the impact point."
    }
  ],
  "text_and_signage_elements": [],
  "segments": [
    {
      "segment_index": 0,
      "time_range": "0:00-0:05",
      "description": "A wide static view of a foundry interior as a tilted crucible pours a continuous stream of incandescent molten metal into a waiting mold. Sparks fly in bright arcs around the pouring point, and the surrounding machinery is silhouetted and lit by the fiery glow.",
      "key_changes": "No significant changes; the pour and sparks continue uniformly throughout.",
      "camera": "Static locked-off shot with no movement"
    }
  ],
  "transitions": [],
  "temporal_caption": "From 0:00 to 0:05, the scene remains a continuous, steady industrial pour: molten metal flows from the tilted crucible at the upper left in a glowing vertical stream down into the mold at the lower center. Sparks burst outward constantly from the point where the metal strikes the mold, radiating in bright arcs. The surrounding machinery, conveyor belt system, and structural supports remain bathed in warm orange light throughout, with no change in camera position or in the progress of the pour.",
  "audio_description": "A low, constant roar of flowing molten metal dominates the soundscape, layered with crackling and hissing from sparks, the deep hum of industrial machinery, distant clanking of metal, and the faint whoosh of heat and air currents within the mill.",
  "resolution": {
    "W": 1280,
    "H": 720
  },
  "aspect_ratio": "16,9",
  "duration": "5s",
  "fps": 24
}
```

<details><summary>中文译文</summary>

```text
{
  "subjects": [
    {
      "description": "一个大型工业坩埚（钢水包），厚钢制成，反复使用后被熏黑烤焦，宽大的口沿倾斜着准备浇注。里面的熔融金属让内壁发出炽热的橙黄色光。",
      "appearance_details": "铆接金属外壳、加固箍带，外表受热损伤、结着锈和炉渣壳，浇注口处开口发出明亮的光",
      "relationship": "向下方模具浇注的熔融金属流的主要来源",
      "location": "画面左上",
      "relative_size": "在画面中占比大",
      "orientation": "向前下方倾斜，浇口对着模具",
      "pose": "悬吊着、倾斜成浇注姿态",
      "action": "以连续不断的一股浇出熔融金属",
      "state_changes": "无明显变化，全程稳定浇注。",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 1,
      "number_of_arms": 0,
      "number_of_legs": 0
    },
    {
      "description": "一道长长的竖直金属熔流从坩埚流向模具，发出炽烈的橙、黄和近乎白色的光，不断溅出火花。",
      "appearance_details": "液态缎带状的金属流，表面闪烁发亮，亮度脉动，火花呈弧线向外飞、拖着亮尾落下",
      "relationship": "连接坩埚和模具，是场景的视觉中心",
      "location": "画面中央，竖直延伸",
      "relative_size": "在画面中占比大",
      "orientation": "向下流动",
      "pose": "拉长的竖直液态金属柱",
      "action": "稳定地倾泻进模具，火花向四周散开",
      "state_changes": "无明显变化，持续流淌、冒火花。",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 1,
      "number_of_arms": 0,
      "number_of_legs": 0
    },
    {
      "description": "接住熔融金属的重型工业模具，液体注入时边缘被高温烧得发红",
      "appearance_details": "厚实的钢壁、焦黑的表面，顶部积起炽热的金属池，冲击处溅起液滴和火花",
      "relationship": "接住上方坩埚流下的熔融金属",
      "location": "画面中下部",
      "relative_size": "在画面中大小适中",
      "orientation": "开口朝上接料",
      "pose": "固定不动",
      "action": "正在被注入熔融金属，冲击点迸出火花",
      "state_changes": "无明显变化，液面几乎察觉不到地上升。",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 1,
      "number_of_arms": 0,
      "number_of_legs": 0
    }
  ],
  "background_setting": "重型钢铁厂或铸造车间内部，摆满工业设备：支撑钢梁、高架走道、头顶龙门架、传送带、管道和控制设备。空间高大昏暗，剪影般的结构向黑暗中延伸，全都笼罩在熔融金属投出的暖橙色光里。残余的烟和热浪在空气中飘动。",
  "lighting": {
    "conditions": "昏暗的工业环境光，主要靠熔融金属的炽热光芒照亮",
    "direction": "主光源是画面中左的浇注流，向外辐射",
    "shadows": "设备后方是又深又长的影子；发亮的前景和黑暗背景形成强烈反差",
    "illumination_effect": "强烈的明暗对照，整个场景浸在暖橙和琥珀色调里，火花带来闪烁高光"
  },
  "aesthetics": {
    "composition": "从左上的坩埚到中下方模具的对角线走势，发光的金属流是画面的视觉主干；黑暗的工业结构框住场景",
    "color_scheme": "金属流处是炽烈的橙、黄、白；周围是浓黑、炭灰和铁锈棕",
    "mood_atmosphere": "强烈、有力量、工业感、危险、让人看入迷",
    "patterns": ""
  },
  "cinematography": {
    "camera_motion": "固定机位",
    "framing": "远景广角",
    "camera_angle": "平视",
    "depth_of_field": "大景深",
    "focus": "焦点锐利地落在金属流和浇注点上",
    "lens_focal_length": "标准广角，约等效 28-35mm"
  },
  "style_medium": "实拍视频",
  "artistic_style": "写实的工业纪录片摄影风格",
  "context": "记录钢铁厂的一次铸造作业：把熔融金属从钢水包浇进模具",
  "actions": [
    {
      "time": "0:00-0:05",
      "description": "坩埚稳定地把一股发光的熔融金属浇进下方模具，冲击点不断向外迸出火花。"
    }
  ],
  "text_and_signage_elements": [],
  "segments": [
    {
      "segment_index": 0,
      "time_range": "0:00-0:05",
      "description": "车间内部的固定广角画面：倾斜的坩埚把一股连续的炽热金属浇进等待的模具。浇注点周围火花呈明亮弧线飞溅，周围的设备在火光中呈剪影。",
      "key_changes": "无明显变化，浇注和火花全程持续。",
      "camera": "锁定机位，完全不动"
    }
  ],
  "transitions": [],
  "temporal_caption": "0:00 到 0:05，画面一直是连续平稳的工业浇注：熔融金属从左上方倾斜的坩埚以一道发光的竖直流，落进中下方的模具。金属撞击模具处不断迸出火花，呈明亮弧线散开。周围的设备、传送带和支撑结构全程笼罩在暖橙色光里，机位和浇注进度都没有变化。",
  "audio_description": "熔融金属流动的低沉持续轰鸣是主要声音，夹杂火花的噼啪嘶嘶声、工业机械的低频嗡鸣、远处金属碰撞声，以及车间里热浪和气流的轻微呼呼声。",
  "resolution": {
    "W": 1280,
    "H": 720
  },
  "aspect_ratio": "16,9",
  "duration": "5s",
  "fps": 24
}
```

</details>

<sub>[NVIDIA Cosmos Framework example inputs](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/inputs/omni/t2v.json) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/LICENSE) · 提示词取自示例输入；JSON 输入文件只保留 prompt 字段的内容（已还原转义）。© 2026 NVIDIA Corporation & Affiliates，OpenMDW-1.1。</sub>

### 机械臂往玻璃杯倒液体

像写画面说明的视频改视频提示词：什么在动、什么不动、最后停在哪。

```text
A robotic arm, primarily white with black joints and cables, is shown in a clean, modern indoor setting with a white tabletop. The arm, equipped with a gripper holding a small, light green pitcher, is positioned above a clear glass containing a reddish-brown liquid and a spoon. The robotic arm is in the process of pouring a transparent liquid into the glass. To the left of the pitcher, there is an opened jar with a similar reddish-brown substance visible through its transparent body. In the background, a vase with white flowers and a brown couch are partially visible, adding to the contemporary ambiance. The lighting is bright, casting soft shadows on the table. The robotic arm's movements are smooth and controlled, demonstrating precision in its task. As the video progresses, the robotic arm completes the pour, leaving the glass half-filled with the reddish-brown liquid. The jar remains untouched throughout the sequence, and the spoon inside the glass remains stationary. The other robotic arm on the right side also stays stationary throughout the video. The final frame captures the robotic arm with the pitcher finishing the pour, with the glass now filled to a higher level, while the pitcher is slightly tilted but still held securely by the gripper.
```

<details><summary>中文译文</summary>

```text
一只以白色为主、带黑色关节和线缆的机械臂，出现在干净现代的室内，桌面是白色的。机械臂的夹爪握着一个浅绿色小壶，停在一只盛着红棕色液体、插着勺子的透明玻璃杯上方，正在把透明液体倒进杯里。小壶左侧有一个打开的罐子，透过罐身能看到类似的红棕色物质。背景里能看到一个插着白花的花瓶和一张棕色沙发的一部分，增添了现代氛围。光线明亮，在桌上投下柔和的影子。机械臂动作平稳可控，展现出操作的精准。随着视频推进，机械臂倒完，杯里留下半杯红棕色液体。罐子全程没被动过，杯里的勺子保持不动。右侧的另一只机械臂也全程静止。最后一帧是拿着小壶的机械臂刚倒完，杯里液面更高了，小壶略微倾斜，仍被夹爪稳稳握着。
```

</details>

<sub>[NVIDIA Cosmos Framework example inputs](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/inputs/omni/v2v.json) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/LICENSE) · 提示词取自示例输入；JSON 输入文件只保留 prompt 字段的内容（已还原转义）。© 2026 NVIDIA Corporation & Affiliates，OpenMDW-1.1。</sub>

### 落石急刹（一句话输入版）

Cosmos 的提示词扩写器会把这种大白话扩成结构化 JSON，就像行车记录仪落石那条。

```text
A car is driving fast. Rocks start falling from the mountains. The car makes a sudden stop.
```

<details><summary>中文译文</summary>

```text
一辆车开得很快。山上开始掉石头。车猛地刹停。
```

</details>

<sub>[NVIDIA Cosmos Framework example inputs](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/inputs/prompt_upsampler/prompts_i2v.txt#L1) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/LICENSE) · 提示词取自示例输入；JSON 输入文件只保留 prompt 字段的内容（已还原转义）。© 2026 NVIDIA Corporation & Affiliates，OpenMDW-1.1。</sub>

### 行车记录仪拍到落石急刹（结构化 JSON）

把首帧场景拆成主体、光线、镜头和分段动作，连声音都按秒写。

```text
{
    "subjects": [
      {
        "description": "A car (viewed from the driver's perspective/dashcam) traveling along a coastal mountain road. The vehicle's grey dashboard and windshield frame are visible at the bottom of the frame.",
        "appearance_details": "Grey/dark interior dashboard, windshield wipers visible, clean windshield providing clear view of the road ahead",
        "relationship": "Primary subject and point-of-view vehicle navigating the mountain road",
        "location": "Bottom foreground, providing the POV perspective",
        "relative_size": "Large within frame (dashboard occupies bottom portion)",
        "orientation": "Facing forward along the road direction",
        "pose": "",
        "action": "Driving fast along the curved coastal road, then making a sudden emergency stop",
        "state_changes": "Transitions from fast forward motion to abrupt deceleration and complete stop",
        "clothing": "",
        "expression": "",
        "gender": "",
        "age": "",
        "skin_tone_and_texture": "",
        "facial_features": "",
        "number_of_subjects": 1,
        "number_of_arms": 0,
        "number_of_legs": 0
      },
      {
        "description": "Falling rocks and debris from the steep rocky mountain cliff face, creating a landslide that tumbles down toward the road surface",
        "appearance_details": "Grey and brown angular rocks of various sizes, accompanied by dust and smaller debris, mixed with displaced green vegetation",
        "relationship": "Obstacle that forces the car to make an emergency stop",
        "location": "Center and center-right of frame, falling from the mountain cliff face toward the road",
        "relative_size": "Medium within frame, growing larger as rocks approach the road",
        "orientation": "Falling downward from the cliff face",
        "pose": "",
        "action": "Tumbling and cascading down the steep rocky mountainside toward the road",
        "state_changes": "Begins as small movement on the cliff face, escalates into a significant rockfall with dust cloud",
        "clothing": "",
        "expression": "",
        "gender": "",
        "age": "",
        "skin_tone_and_texture": "",
        "facial_features": "",
        "number_of_subjects": 0,
        "number_of_arms": 0,
        "number_of_legs": 0
      }
    ],
    "background_setting": "A dramatic coastal mountain highway carved along steep rocky cliffs. The road is a well-maintained two-lane highway with white dashed center lines, solid white edge lines, and raised reflective road markers. A metal guardrail runs along the right side protecting from a drop toward the ocean. The mountain rises steeply on the left with exposed grey and brown rock faces partially covered with lush green native vegetation including ferns and shrubs. The ocean is visible in the distance to the right under a partly cloudy blue sky. The road curves sharply to the left around the mountain headland.",
    "lighting": {
      "conditions": "Bright natural daylight with partly cloudy skies, strong ambient illumination",
      "direction": "Top-lit and slightly front-lit from the sun positioned high in the sky",
      "shadows": "Moderate shadows cast by the mountain cliff creating areas of shade on the road and vegetation, soft shadows from clouds",
      "illumination_effect": "Bright, clear visibility with good contrast between the sunlit road surface and shaded mountain areas, natural coastal light"
    },
    "aesthetics": {
      "composition": "Driver's POV/dashcam perspective with the road curving ahead as the central leading line, mountain dominating the upper-left portion, ocean visible to the right, dashboard framing the bottom",
      "color_scheme": "Dominant greens from vegetation, grey-brown rocky cliff faces, dark grey asphalt road with white markings, blue sky and ocean, yellow warning sign providing accent color",
      "mood_atmosphere": "Initially scenic and adventurous, transitioning to tense and dangerous as the landslide occurs",
      "patterns": "Repeating metal guardrail posts along the right side, dashed center line markings, layered rock strata on the cliff face"
    },
    "cinematography": {
      "camera_motion": "Forward-moving dashcam perspective with slight vibration from vehicle speed, sudden forward lurch during emergency braking",
      "framing": "Wide shot from driver's POV through windshield",
      "camera_angle": "Eye-level from driver's seated position",
      "depth_of_field": "Deep",
      "focus": "Road ahead and mountain cliff face in sharp focus",
      "lens_focal_length": "Wide-angle (approximately 28-35mm equivalent)"
    },
    "style_medium": "Live-action video",
    "artistic_style": "Realistic dashcam footage, dramatic documentary style",
    "context": "Dashcam footage capturing a dangerous landslide event on a coastal mountain highway, requiring emergency driving maneuver",
    "actions": [
      {
        "time": "0:00-0:03",
        "description": "The car drives fast along the winding coastal mountain road, approaching the left curve with the road rushing beneath"
      },
      {
        "time": "0:03-0:05",
        "description": "Rocks begin to dislodge from the steep cliff face ahead, tumbling down with increasing intensity as a landslide develops, dust rising from impacts"
      },
      {
        "time": "0:05-0:07",
        "description": "The car makes a sudden emergency stop, the camera lurching forward from the deceleration as rocks and debris continue falling onto the road ahead"
      }
    ],
    "text_and_signage_elements": [
      {
        "text": "Left curve arrow",
        "category": "scene_sign",
        "appearance": "Black arrow on yellow diamond-shaped warning sign, mounted on a metal pole",
        "spatial_temporal": "Left side of road, visible from 0:00 and passing by as car moves forward",
        "context": "Road warning sign indicating a sharp left curve ahead, standard highway signage"
      }
    ],
    "segments": [
      {
        "segment_index": 0,
        "time_range": "0:00-0:03",
        "description": "The car speeds along the scenic coastal mountain highway, navigating the curve. The road surface rushes beneath, white lines blur slightly from speed, and the mountain looms ahead.",
        "key_changes": "Road perspective shifts as car navigates the curve, passing the warning sign, guardrail moves in peripheral view",
        "camera": "Forward-moving dashcam with slight road vibration, steady forward momentum"
      },
      {
        "segment_index": 1,
        "time_range": "0:03-0:05",
        "description": "Rocks begin breaking loose from the cliff face ahead. Small stones first, then larger boulders cascade down the mountainside creating a growing dust cloud and debris field on and near the road.",
        "key_changes": "Mountain transitions from static backdrop to active hazard, dust cloud forms, debris appears on road surface ahead",
        "camera": "Still moving forward but beginning to slow, slight camera shake increases"
      },
      {
        "segment_index": 2,
        "time_range": "0:05-0:07",
        "description": "The car performs an emergency stop. The camera pitches forward from sudden braking force. The vehicle comes to a complete halt with the landslide debris visible on the road ahead, dust still settling.",
        "key_changes": "Rapid deceleration, camera lurches forward then settles, motion stops completely, dust and small rocks still visible falling",
        "camera": "Abrupt forward pitch from braking, then stabilizes to static as vehicle stops"
      }
    ],
    "transitions": [],
    "temporal_caption": "The video begins with a dashcam view of a car driving fast along a scenic coastal mountain road, the asphalt rushing beneath and a sharp left curve sign visible on the left. The car navigates the curve at speed with the steep rocky cliff towering above and the ocean visible to the right. Around the 3-second mark, small rocks begin to dislodge from the cliff face ahead, quickly escalating into a significant rockfall with larger boulders tumbling down the mountainside and a dust cloud forming. By second 5, the driver reacts with emergency braking - the camera lurches forward dramatically from the sudden deceleration. The car comes to a complete stop by second 6-7, with the road ahead partially blocked by fallen rocks and debris, dust still settling in the air around the landslide zone.",
    "audio_description": "Initially the sound of a car engine at moderate-high RPM and tire noise on asphalt with wind passing over the vehicle. Around second 3, the rumbling and cracking sounds of rocks breaking loose begin, growing louder with impacts of stones hitting the road surface and each other. Loud thuds and crashes as larger rocks land. At second 5, the sharp screech of tires braking hard on asphalt, followed by the settling sounds of smaller pebbles and dust, with distant rumbling of the remaining rockfall subsiding.",
    "resolution": {
      "W": 1280,
      "H": 720
    },
    "aspect_ratio": "16,9",
    "duration": "7s",
    "fps": 24
  }
```

<details><summary>中文译文</summary>

```text
{
  "subjects": [
    {
      "description": "一辆汽车（从司机视角/行车记录仪看）行驶在沿海山路上。画面底部能看到车内灰色仪表台和挡风玻璃边框。",
      "appearance_details": "灰色/深色内饰仪表台，能看到雨刮器，挡风玻璃干净，前方道路看得很清楚",
      "relationship": "主要主体，也是视角所在的车，正沿山路行驶",
      "location": "画面底部前景，提供第一人称视角",
      "relative_size": "在画面中占比大（仪表台占了下方一部分）",
      "orientation": "朝前，顺着道路方向",
      "pose": "",
      "action": "沿弯曲的海岸公路快速行驶，然后突然紧急刹车",
      "state_changes": "从快速前进变成急减速，直到完全停下",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 1,
      "number_of_arms": 0,
      "number_of_legs": 0
    },
    {
      "description": "陡峭岩石山崖上掉落的石块和碎屑，形成滑坡，朝路面滚下来",
      "appearance_details": "大小不一的灰色和棕色棱角石块，夹着尘土和小碎石，还混着被带下来的绿色植物",
      "relationship": "迫使汽车紧急刹车的障碍物",
      "location": "画面中部和中右侧，从山崖面朝道路掉落",
      "relative_size": "在画面中大小适中，石块越靠近路面显得越大",
      "orientation": "从崖面向下坠落",
      "pose": "",
      "action": "沿陡峭的岩石山坡翻滚、倾泻到路上",
      "state_changes": "开始只是崖面上的小动静，逐渐演变成扬起尘云的大落石",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 0,
      "number_of_arms": 0,
      "number_of_legs": 0
    }
  ],
  "background_setting": "一条沿陡峭岩壁开凿出来的壮观沿海山路。路是维护良好的双车道公路，有白色虚线中线、白色实线边线和凸起的反光道钉。右侧有金属护栏，挡住通向大海的陡坡。左边山体陡峭，露出的灰色和棕色岩面上部分覆盖着茂盛的本地绿植，包括蕨类和灌木。右边远处能看到大海，天空蓝色、多云。道路在山岬处向左急转。",
  "lighting": {
    "conditions": "明亮的自然日光，天空多云间晴，环境光充足",
    "direction": "太阳高挂，光从顶部打下，略带正面光",
    "shadows": "山崖投下中等强度的阴影，路面和植被有一部分在阴处，云层带来柔和阴影",
    "illumination_effect": "能见度高、通透，阳光照亮的路面和背阴的山体对比清楚，自然的海岸光线"
  },
  "aesthetics": {
    "composition": "司机视角/行车记录仪构图，弯向前方的道路是主引导线，山体占左上部分，右侧能看到大海，仪表台框住画面底部",
    "color_scheme": "以植被的绿色、灰棕色岩壁、带白线的深灰沥青路、蓝天大海为主，黄色警示牌作点缀色",
    "mood_atmosphere": "一开始风景好、有冒险感，落石发生后变得紧张危险",
    "patterns": "右侧重复出现的金属护栏立柱、虚线中线标记、崖面上层叠的岩层"
  },
  "cinematography": {
    "camera_motion": "向前行驶的行车记录仪视角，随车速轻微抖动，急刹时画面猛地前冲",
    "framing": "透过挡风玻璃的司机视角广角镜头",
    "camera_angle": "司机坐姿的平视高度",
    "depth_of_field": "大景深",
    "focus": "前方道路和山崖面清晰对焦",
    "lens_focal_length": "广角（约等效 28-35mm）"
  },
  "style_medium": "实拍视频",
  "artistic_style": "写实的行车记录仪画面，带戏剧感的纪实风格",
  "context": "行车记录仪拍下沿海山路上一次危险的滑坡，需要紧急避险驾驶",
  "actions": [
    {
      "time": "0:00-0:03",
      "description": "汽车沿蜿蜒的沿海山路快速行驶，驶向左弯道，路面从车下飞快掠过"
    },
    {
      "time": "0:03-0:05",
      "description": "前方陡崖开始掉石头，随着滑坡发展越滚越猛，落地处扬起尘土"
    },
    {
      "time": "0:05-0:07",
      "description": "汽车突然紧急刹车，急减速让镜头往前一冲，石块和碎屑还在继续落到前方路面上"
    }
  ],
  "text_and_signage_elements": [
    {
      "text": "左转弯箭头",
      "category": "scene_sign",
      "appearance": "黄色菱形警示牌上的黑色箭头，装在金属杆上",
      "spatial_temporal": "路左侧，从 0:00 起可见，随汽车前进从旁掠过",
      "context": "提示前方左急弯的道路警示牌，标准公路标志"
    }
  ],
  "segments": [
    {
      "segment_index": 0,
      "time_range": "0:00-0:03",
      "description": "汽车沿风景如画的沿海山路疾驰过弯。路面在车下飞掠，白线因车速略微模糊，山体在前方逼近。",
      "key_changes": "随汽车过弯，道路透视不断变化，掠过警示牌，护栏在视野边缘移动",
      "camera": "向前行驶的行车记录仪，路面带来轻微抖动，前进势头平稳"
    },
    {
      "segment_index": 1,
      "time_range": "0:03-0:05",
      "description": "前方崖面开始松动掉石。先是小石子，接着更大的石块顺着山坡滚落，在路上和路边形成越来越大的尘云和碎石带。",
      "key_changes": "山体从静止的背景变成眼前的危险，尘云升起，前方路面出现碎石",
      "camera": "车仍在前进但开始减速，画面抖动略微加强"
    },
    {
      "segment_index": 2,
      "time_range": "0:05-0:07",
      "description": "汽车紧急刹停。急刹的力让镜头向前一栽。车完全停下，前方路上能看到滑坡碎石，尘土还没落定。",
      "key_changes": "急剧减速，镜头猛地前冲后回稳，运动完全停止，尘土和小石子还在往下掉",
      "camera": "刹车时镜头猛地前倾，车停稳后画面静止"
    }
  ],
  "transitions": [],
  "temporal_caption": "视频开头是行车记录仪画面：一辆车沿风景优美的沿海山路快速行驶，沥青路面在车下掠过，左侧能看到急左弯警示牌。汽车高速过弯，陡峭的岩壁耸立在上方，右边能看到大海。大约第 3 秒，前方崖面开始掉下小石子，很快演变成大规模落石，更大的石块顺山坡滚下，尘云升起。第 5 秒司机紧急刹车，急减速让镜头猛地向前一冲。第 6-7 秒车完全停下，前方道路被落石和碎屑部分堵住，滑坡区域的尘土还在空中飘。",
  "audio_description": "一开始是发动机中高转速声、轮胎碾过沥青声和车顶掠过的风声。大约第 3 秒，石头松动的轰隆声和开裂声响起，石块砸到路面和互相撞击的声音越来越响。大石头落地发出沉闷的重响和撞击声。第 5 秒，轮胎急刹摩擦沥青发出尖锐啸叫，随后是小石子和尘土落定的声音，远处剩余落石的轰隆声逐渐平息。",
  "resolution": {
    "W": 1280,
    "H": 720
  },
  "aspect_ratio": "16,9",
  "duration": "7s",
  "fps": 24
}
```

</details>

<sub>[NVIDIA Cosmos repository (Cosmos 3 skills)](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/cosmos3-inference-generate-media/assets/prompts/image2video/car_driving.json) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/LICENSE) · 提示词原样取自 Cosmos 3 技能的素材文件。© 2026 NVIDIA Corporation & Affiliates，OpenMDW-1.1。 · [▶ 官方样片](https://huggingface.co/nvidia/Cosmos3-Super/resolve/db27758060060da6dce1ef468d6ff0f5275bb27d/assets/example_i2vs_output.mp4)</sub>

### 缓缓推向悬崖灯塔

只交代机位、阴天的海面和一个慢推目标，简单好控。

```text
Cinematic high-angle shot of a coastal lighthouse on a rugged cliff. The ocean ripples and shines under overcast light as the camera slowly zooms in on the red-roofed structure.
```

<details><summary>中文译文</summary>

```text
电影感的高角度镜头：崎岖悬崖上的一座海岸灯塔。阴天的光线下海面波光粼粼，镜头慢慢推向那座红顶建筑。
```

</details>

<sub>[NVIDIA Cosmos repository (Cosmos 3 skills)](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/cosmos3-inference-action/assets/prompts/lighthouse.txt) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/LICENSE) · 提示词原样取自 Cosmos 3 技能的素材文件。© 2026 NVIDIA Corporation & Affiliates，OpenMDW-1.1。</sub>

### 静水尽头的雾中山峰

按前景水面、丘陵、山峰的顺序写，层次一下就出来。

```text
A serene landscape video of a calm body of water in the foreground, leading up to rolling green pastoral hills and a prominent mountain peak partially shrouded in low-hanging fog under a moody, overcast gray sky.
```

<details><summary>中文译文</summary>

```text
一段宁静的风景视频：前景是平静的水面，往远处是起伏的绿色牧场丘陵和一座被低雾半遮的高耸山峰，天空阴沉灰暗、很有情绪。
```

</details>

<sub>[NVIDIA Cosmos repository (Cosmos 3 skills)](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/cosmos3-inference-action/assets/prompts/mountain.txt) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/LICENSE) · 提示词原样取自 Cosmos 3 技能的素材文件。© 2026 NVIDIA Corporation & Affiliates，OpenMDW-1.1。</sub>

### 黄昏露台与太阳能顶棚

把建筑部件一个个点名写清，结构更稳。

```text
An architectural video of a modern elevated terrace at twilight, characterized by a large, intricate white geometric canopy supporting integrated solar panels, slatted wooden benches, and a unique cylindrical wooden seating pod, overlooking a distant campus.
```

<details><summary>中文译文</summary>

```text
一段建筑视频：黄昏时分的现代高架露台，特点是一座撑着一体化太阳能板的大型白色几何顶棚、木条长椅和一个独特的圆筒形木质休息舱，远处可以俯瞰一片园区。
```

</details>

<sub>[NVIDIA Cosmos repository (Cosmos 3 skills)](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/cosmos3-inference-action/assets/prompts/solar.txt) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/LICENSE) · 提示词原样取自 Cosmos 3 技能的素材文件。© 2026 NVIDIA Corporation & Affiliates，OpenMDW-1.1。</sub>

### 载着货箱和人形机器人的牵引列车

工厂场景的数据提示词：写清货物、摆放方式和地面标线，移动画面依旧有序。

```text
A tugger train glides smoothly through the factory floor. Its trailers are filled with a mix of neatly arranged crates and humanoid robots, each securely positioned and ready for delivery. The robots, sleek and functional in design, sit upright alongside the crates, emphasizing their integration into the production process. The train moves along a marked path, highlighting the organized and efficient flow of materials and automation in the bustling environment. The crates appear carefully packed, and the robots’ purposeful placement suggests their importance in streamlining operations.
```

<details><summary>中文译文</summary>

```text
一列牵引小车平稳地驶过工厂车间。拖车上整齐地混装着板条箱和人形机器人，每个都固定妥当、随时可交付。机器人造型流畅实用，直立坐在板条箱旁，可见它们已经融入生产流程。小车沿着标线路径前进，展现出繁忙环境中物料与自动化的高效有序。板条箱看起来包装仔细，机器人的摆放也明显经过安排，说明它们对简化作业很重要。
```

</details>

<sub>[Cosmos Predict1 batch input examples](https://github.com/nvidia-cosmos/cosmos-predict1/blob/724daa1b2df5ec96bdf111bb947479d2216b3b08/assets/diffusion/batch_inputs/text2world.jsonl#L1) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-predict1/blob/724daa1b2df5ec96bdf111bb947479d2216b3b08/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 车载前视镜头里的罗马路口

驾驶数据写法：先固定机位（车载前视），再给路口各角安排地标。

```text
The video is captured from a camera mounted on a car. The camera is facing forward. The footage reveals a sunlit Roman 4-way intersection, where a small stone fountain occupies one corner. Opposite, a trattoria with checkered tablecloths on its outdoor tables sits in quiet elegance. The cobblestone streets gleam under the golden light, with a lone Vespa parked near the curb. The scene feels timeless and serene, framed by ancient buildings with fading pastel facades.
```

<details><summary>中文译文</summary>

```text
视频由安装在汽车上的摄像头拍摄。摄像头朝向前方。画面呈现一个洒满阳光的罗马十字路口，一角立着一座小石喷泉。对面一家小餐馆，户外餐桌铺着方格桌布，安静雅致。金色阳光下鹅卵石街道泛着光，路缘旁停着一辆孤零零的 Vespa 踏板车。整个场景宁静得像时间停住了，四周是淡彩外墙已经褪色的古老建筑。
```

</details>

<sub>[Cosmos Predict1 batch input examples](https://github.com/nvidia-cosmos/cosmos-predict1/blob/724daa1b2df5ec96bdf111bb947479d2216b3b08/assets/diffusion/batch_inputs/text2world_multiview.jsonl#L2) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-predict1/blob/724daa1b2df5ec96bdf111bb947479d2216b3b08/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 同一路口的左侧车载视角

同一路口的左视镜头提示词，展示多视角生成如何保持场景一致。

```text
The video is captured from a camera mounted on a car. The camera is facing to the left. The footage captures a narrow alleyway leading off the main road, lined with ivy-covered walls. A small gelateria sits on the corner, its colorful awning catching the sunlight. The quiet intersection feels steeped in history, with the soft sound of a distant fountain adding to the tranquil mood.
```

<details><summary>中文译文</summary>

```text
视频由安装在汽车上的摄像头拍摄。摄像头朝向左侧。画面捕捉到一条从主路岔出的窄巷，两旁墙上爬满常春藤。街角有一家小小的意式冰淇淋店，彩色遮阳篷迎着阳光。宁静的路口透着历史的沉淀，远处喷泉的轻柔水声更添静谧。
```

</details>

<sub>[Cosmos Predict1 batch input examples](https://github.com/nvidia-cosmos/cosmos-predict1/blob/724daa1b2df5ec96bdf111bb947479d2216b3b08/assets/diffusion/batch_inputs/text2world_multiview.jsonl#L2) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-predict1/blob/724daa1b2df5ec96bdf111bb947479d2216b3b08/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 夜间车站里缓缓前移的双层巴士

图生视频按时间线写（起初、随着推进、最后停下），用线路号指明唯一移动的那辆车。

```text
A nighttime city bus terminal gradually shifts from stillness to subtle movement. At first, multiple double-decker buses are parked under the glow of overhead lights, with a central bus labeled '87D' facing forward and stationary. As the video progresses, the bus in the middle moves ahead slowly, its headlights brightening the surrounding area and casting reflections onto adjacent vehicles. The motion creates space in the lineup, signaling activity within the otherwise quiet station. It then comes to a smooth stop, resuming its position in line. Overhead signage in Chinese characters remains illuminated, enhancing the vibrant, urban night scene.
```

<details><summary>中文译文</summary>

```text
夜间城市公交总站从静止渐渐转为细微的动态。起初，多辆双层巴士停在顶灯的光晕下，中间一辆标着“87D”的巴士车头朝前、静止不动。随着视频推进，中间的巴士缓缓向前移动，车灯照亮周围区域，在相邻车辆上投下反光。它这一动，停车队列里腾出了空当，原本安静的车站有了动静。随后它平稳停下，回到队列中的位置。上方的中文标识牌依然亮着，让这幅都市夜景更加鲜活。
```

</details>

<sub>[Cosmos Predict2 example prompts](https://github.com/nvidia-cosmos/cosmos-predict2/blob/661da4774b0ca41d082a0ecbeb47550bcf07e03f/assets/video2world/batch_example.json#L4) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-predict2/blob/661da4774b0ca41d082a0ecbeb47550bcf07e03f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 女工把颗粒舀进玻璃瓶

图生视频的续写提示词：输入是一张画面，用 “In the later moments” 说明它之后发生什么，细到下一只瓶子。

```text
In the later moments of the video, the female worker in the front, dressed in a white coat and hairnet, performs a repetitive yet precise task. She scoops golden granular material from a wide jar and steadily pours it into the next empty glass bottle on the conveyor belt. Her hand moves with practiced control as she aligns the scoop over each container, ensuring an even fill. The sequence highlights her focused attention and consistent motion, capturing the shift from preparation to active material handling as the production line advances bottle by bottle.
```

<details><summary>中文译文</summary>

```text
在视频的后段，前方那位身穿白大褂、戴发网的女工正在做一项重复而精细的工作。她从广口罐里舀起金色颗粒状物料，稳稳倒进传送带上的下一只空玻璃瓶。她手法娴熟而稳当，把勺子对准每个瓶口，确保装填均匀。这一段突出她的专注和动作的一致性，记录了生产线一瓶接一瓶推进时，从备料到动手装瓶的转变。
```

</details>

<sub>[Cosmos Predict2 example prompts](https://github.com/nvidia-cosmos/cosmos-predict2/blob/661da4774b0ca41d082a0ecbeb47550bcf07e03f/assets/video2world/batch_example.json#L14) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-predict2/blob/661da4774b0ca41d082a0ecbeb47550bcf07e03f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 阳光下扫过木地板的扫帚

靠阳光里的浮尘和扫帚、地板的声响，把一个日常小动作写得很生动。

```text
A well-worn broom sweeps across a dusty wooden floor, its bristles gathering crumbs and flecks of debris in swift, rhythmic strokes. Dust motes dance in the sunbeams filtering through the window, glowing momentarily before settling. The quiet swish of straw brushing wood is interrupted only by the occasional creak of old floorboards. With each pass, the floor grows cleaner, restoring a sense of quiet order to the humble room.
```

<details><summary>中文译文</summary>

```text
一把用旧的扫帚扫过满是灰尘的木地板，帚毛以利落而有节奏的动作聚拢面包屑和碎渣。灰尘在从窗户射入的阳光里飞舞，短暂发亮后落下。稻草刷过木头的轻微沙沙声，只偶尔被老地板的吱呀声打断。每扫一下，地面就更干净一分，这间朴素的房间重新归于安宁有序。
```

</details>

<sub>[Cosmos Predict2 example prompts](https://github.com/nvidia-cosmos/cosmos-predict2/blob/661da4774b0ca41d082a0ecbeb47550bcf07e03f/assets/text2world/batch_example.json#L3) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-predict2/blob/661da4774b0ca41d082a0ecbeb47550bcf07e03f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 四分屏机器人盖锅盖

逐格描述四分屏画面（包括不用的黑屏格），这是多视角机器人数据的写法。

```text
A multi-view video shows that a robot pick the lid and put it on the pot The video is split into four views: The top-left view shows the robotic arm from the left side, the top-right view shows it from the right side, the bottom-left view shows a first-person perspective from the robot's end-effector (gripper), and the bottom-right view is a black screen (inactive view). The robot pick the lid and put it on the pot
```

<details><summary>中文译文</summary>

```text
一段多视角视频显示，机器人拿起盖子把它放到锅上。视频分为四个视角：左上视角从左侧拍机械臂，右上视角从右侧拍，左下视角是机器人末端执行器（夹爪）的第一人称视角，右下视角是黑屏（未启用视角）。机器人拿起盖子把它放到锅上。
```

</details>

<sub>[Cosmos Predict2 example prompts](https://github.com/nvidia-cosmos/cosmos-predict2/blob/661da4774b0ca41d082a0ecbeb47550bcf07e03f/documentations/post-training_video2world_gr00t.md?plain=1#L160) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-predict2/blob/661da4774b0ca41d082a0ecbeb47550bcf07e03f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 现代厨房里机器人搬苹果

同一段抓苹果视频的多种改写之一：动作不变，换厨房、道具和光线。

```text
In a sleek, high-end kitchen flooded with warm, diffused LED lighting, a bi-manual robot precisely grasps a shiny red apple from the center of a granite countertop. Around it, a cast-iron pan, a chrome toaster, and a decorative plant sit neatly arranged. As the robot lifts the fruit, it pivots gracefully and places the apple into a ceramic fruit bowl resting near the sink, where soft steam rises from a recently used kettle.
```

<details><summary>中文译文</summary>

```text
在一间弥漫着温暖柔和 LED 光的高端现代厨房里，一台双臂机器人从花岗岩台面中央精准抓起一颗鲜亮的红苹果。周围整齐摆放着铸铁锅、镀铬烤面包机和一盆装饰植物。机器人举起苹果后优雅转身，把它放进水槽旁的陶瓷果盘，刚用过的水壶里还升起柔和的蒸汽。
```

</details>

<sub>[Cosmos Transfer1 robot augmentation example](https://github.com/nvidia-cosmos/cosmos-transfer1/blob/5005e823dbd478ad8e51f6bc28a913a13a994b5f/assets/robot_augmentation_example/example1/example1_prompts.json#L3) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-transfer1/blob/5005e823dbd478ad8e51f6bc28a913a13a994b5f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 赛博实验室版的抓苹果

把同一抓取动作换成科幻实验室：全息面板、霓虹边缘、扫描台，名词一一替换。

```text
In a cybernetic lab-style kitchen equipped with holographic UI panels and seamless surfaces, a bi-manual robot locks onto a synthetically grown apple using optical feedback and lifts it from a carbon-fiber counter. The space features neon edge lighting, a levitating induction pan, and a translucent data cube beside a smart herb pod. The robot repositions and places the apple onto a scanning platform embedded in the counter for nutrient analysis.
```

<details><summary>中文译文</summary>

```text
在一间配有全息界面面板和无缝表面的赛博实验室风格厨房里，一台双臂机器人借助光学反馈锁定一颗人工培育的苹果，从碳纤维台面上拿起。空间里有霓虹边缘灯光、一口悬浮的电磁锅，智能香草舱旁还有一个半透明数据方块。机器人调整位置，把苹果放到嵌入台面的扫描平台上做营养分析。
```

</details>

<sub>[Cosmos Transfer1 robot augmentation example](https://github.com/nvidia-cosmos/cosmos-transfer1/blob/5005e823dbd478ad8e51f6bc28a913a13a994b5f/assets/robot_augmentation_example/example1/example1_prompts.json#L7) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-transfer1/blob/5005e823dbd478ad8e51f6bc28a913a13a994b5f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（7）

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artificialanlys-040838&amp;lang=zh">暗房升镜头：同一提示词对比四个模型</a></b><br><sub>Cosmos 3 · @ArtificialAnlys · 🔖 1 · <a href="https://x.com/ArtificialAnlys/status/2061494728278040838">提示词 ↗</a></sub><br>红光暗房里男人查看底片，提示词要求镜头缓缓升起转为俯拍。Cosmos3-Super 与 LTX-2 Pro、Wan 2.2、HunyuanVideo-1.5 用同一条提示词并排对比。</td><td width="50%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/NVIDIAAI/status/2061309855563120837"><img src="https://pbs.twimg.com/amplify_video_thumb/2061309775070236672/img/UvzjGx6W0Udc2LxV?format=webp&amp;name=small" alt="一张图生成带声音的 F1 座舱追逐" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nvidiaai-120837&amp;lang=zh">一张图生成带声音的 F1 座舱追逐</a></b><br><sub>Cosmos 3 · @NVIDIAAI · 🔖 78 · <a href="https://x.com/NVIDIAAI/status/2061309855563120837">提示词 ↗</a></sub><br>镜头从座舱 Halo 护环后方看出去，追着前车掠过看台，穿过一串林间弯道。英伟达称画面和声音由 Cosmos 3 根据一张输入图和一句简短的运动描述生成。</td><td width="50%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/prithvijitch/status/2061316933367271860"><img src="https://pbs.twimg.com/amplify_video_thumb/2061316633369686016/img/ocpck_Kq3aV0sj-l?format=webp&amp;name=small" alt="模型先规划机械臂动作再生成画面" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=prithvijitch-271860&amp;lang=zh">模型先规划机械臂动作再生成画面</a></b><br><sub>Cosmos 3 · @prithvijitch · ♥ 3</sub><br>摆满玩具车和小人的桌面上，Cosmos 3 的推理模块先标出物体、规划机械臂从抽屉取积木的轨迹，再交给生成模块把动作画出来。</td><td width="50%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2061494730417115402"><img src="https://pbs.twimg.com/amplify_video_thumb/2061494075141091328/img/W480mMydQ2Rv1UW5?format=webp&amp;name=small" alt="沸水溢锅：四个图生视频模型同场对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artificialanlys-115402&amp;lang=zh">沸水溢锅：四个图生视频模型同场对比</a></b><br><sub>Cosmos 3 · @ArtificialAnlys · 🔖 1 · <a href="https://x.com/ArtificialAnlys/status/2061494730417115402">提示词 ↗</a></sub><br>四宫格把同一张厨房静图动起来：Cosmos 那格里锅中泡沫漫出、浇到点燃的灶眼上，LTX-2 Pro、Wan 2.2 和 HunyuanVideo-1.5 的处理各不相同。Artificial Analysis 用同一张首帧加一句指令制作，随图生视频榜单结果一起发布。</td><td width="50%" valign="top"><a href="https://x.com/NVIDIAAI/status/2061871999237161354"><img src="https://pbs.twimg.com/amplify_video_thumb/2061871925773914112/img/T79irX4Ja8goEB_6?format=webp&amp;name=small" alt="行车记录仪视角：海岸公路突发落石" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nvidiaai-161354&amp;lang=zh">行车记录仪视角：海岸公路突发落石</a></b><br><sub>Cosmos 3 · @NVIDIAAI · ♥ 8</sub><br>行车记录仪画面沿海边悬崖公路前进，经过落石警示牌后，前方石块和尘土倾泻到车道上。英伟达把它作为 Cosmos 3 音画同步生成的示例发布。</td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/zekun_hao/status/2061334037151781362"><img src="https://pbs.twimg.com/amplify_video_thumb/2061329899680567296/img/8szs618T5dIPXpiO?format=webp&amp;name=small" alt="沸锅溢出泡沫露出发光大字" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=zekun_hao-781362&amp;lang=zh">沸锅溢出泡沫露出发光大字</a></b><br><sub>Cosmos 3 · @zekun_hao · 🔖 8</sub><br>煤气灶上的锅沸腾溢出，泡沫顺着锅身淌下时，发绿光的 COSMOS3 字样亮了出来。发布者称自己牵头做了 Cosmos3-Super 的图生视频模型。</td><td width="50%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/NVIDIAAI/status/2117332458450702458"><img src="https://pbs.twimg.com/amplify_video_thumb/2117325843404120064/img/n7qVM59tISTisV_i?format=webp&amp;name=small" alt="深度视频变成写实机械手画面" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nvidiaai-702458&amp;lang=zh">深度视频变成写实机械手画面</a></b><br><sub>Cosmos 3 · @NVIDIAAI · 🔖 7</sub><br>机械臂和手的灰度深度画面与据此生成的彩色视频并排播放，是两段抓放玩具的动作，厨房风格、材质和玩具各不相同。NVIDIA 用它展示 Cosmos 给仿真画面换外观时，动作仍然跟着深度输入走。</td><td width="50%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
