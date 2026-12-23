# PAN

[← 全部模型](../../README.zh-CN.md) · [English](../../models/pan.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=pan&lang=zh)

> 开源世界模型：给一段文字或一张首帧，推演你描述的动作会带来什么结果，最长 20 秒。

| | |
|---|---|
| **最新版本** | 2 |
| **发布时间** | 2026-11-10 |
| **状态** | 可用 |
| **厂商** | MBZUAI 基础模型研究院 |
| **哪里能用** | 开源权重，用 Diffusers、vLLM 或 FastVideo 自己部署 |
| **价格** | 免费（Apache 2.0） |
| **单条时长** | 最长 20 秒（默认约 10 秒） |
| **分辨率** | 1248x704，24 帧 |
| **声音** | 无声 |
| **输入方式** | 纯文字、图生视频 |

官方没有在线体验和 API，需要自己部署（Hugging Face 上有社区做的试用页 akhaliq/PAN2）；另有少步数的 FastPAN2 版本，速度更快。

## PAN 提示词怎么写

**公式**

```text
起始状态：[动作发生前的场景：物体、位置、光线、视角]。
动作：[谁]先[动作一]，再[动作二]。
结果：[每个动作之后看得见的变化]。
镜头：[固定 / 缓慢推近 / 向左摇]，一镜到底，[N] 秒。
```

**要这样写**

- 先交代变化前的样子，再写变化过程。
- 动作要接得上：先拿起水壶才能倒，放下了才能拿别的。
- 用官方改写器把大白话转成模型要读的 7 字段 JSON。
- 整段保持一个连续镜头。

**别这样写**

- 别要求切镜头或换场景。
- 别一口气排很多步：多步计划里约三分之二会漏掉某一步。
- 别指望手指级别的精细动作。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**给官方改写器的大白话输入。**

```text
A cook drops a tea bag into an empty white mug, then pours hot water from a steel kettle until the water turns amber. One continuous shot, 8 seconds, slow push-in during the pour.
```

**同一个想法手写成模型直接读取的 7 字段描述。**

```text
{"video_style":"Realistic live action, one continuous shot.","lighting":"Soft morning window light from the left.","perspective_view":"Eye-level close view of a kitchen counter.","subjects_lifecycle":[{"subject_id":"<|Subject1|>","display_name":"cook","subject_attribute":"adult hand and forearm in a grey sleeve"}],"init_frame_visual_description":"An empty white mug sits on a wooden counter beside a steel kettle with its spout toward the mug. A tea bag lies next to the mug.","events":[{"event_index":0,"time_range_sec":"0 to 3","event_description":"The cook drops the tea bag into the mug, its paper tag hanging over the rim.","camera_motion":[{"time_range_sec":"0 to 3","camera_motion":["static"]}],"contained_actions":[{"time_range_sec":"0 to 3","action":"<|Subject1|> picks up the tea bag and drops it into the mug."}]},{"event_index":1,"time_range_sec":"3 to 8","event_description":"The cook lifts the kettle and pours; steam rises and the water turns amber around the bag.","camera_motion":[{"time_range_sec":"3 to 8","camera_motion":["dolly_forward"]}],"contained_actions":[{"time_range_sec":"3 to 7","action":"<|Subject1|> tilts the kettle and fills the mug."},{"time_range_sec":"7 to 8","action":"<|Subject1|> sets the kettle back on the counter."}]}],"quality":{"video_quality":"Sharp, natural detail.","text_logos_overlays":null,"artifacts":null}}
```

[官方提示指南 ↗](https://github.com/ifm-ai/PAN2/tree/main/inference/pan-prompt-rewriter) · [PAN ↗](https://ifm.ai/pan/)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 跃入水中的游泳比赛（水上水下）

改写前的大白话原句：主体、动作、视角切换和节奏。

```text
A swimmer in his early 30s dives into the water, the view shifting between above and below as he powers through the race, water splashing rhythmically with each stroke.
```

<details><summary>中文译文</summary>

```text
一位 30 岁出头的游泳者跃入水中，他奋力游完赛程，视角在水上和水下之间切换，每一次划水都有节奏地溅起水花。
```

</details>

<sub>[PAN 2 example prompts](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/inference/prompts/examples.json#L4) · [Apache-2.0](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/LICENSE) · 提示词原样取自 examples.json：大白话原句和它们的结构化改写版。</sub>

### 游泳入水的结构化版本

同一句话扩写成一条 10 秒长镜头：按时间分事件、运镜和主体动作。

```text
{"video_style":"Realistic sports cinematography in one uninterrupted continuous shot.","lighting":"Direct morning sunlight from the pool's far side; bright surface reflections, natural skin color and blue-green underwater light with moving caustics.","perspective_view":"Low side three-quarter view from an adjacent empty lane, tracking right alongside the swimmer. The waterproof camera descends through the surface after entry, follows underwater, then rises above water while maintaining the same side and direction.","subjects_lifecycle":[{"subject_id":"<|Subject1|>","display_name":"Racing swimmer","subject_attribute":"Athletic man in his early 30s, clean-shaven, wearing a white silicone cap, dark racing goggles and navy knee-length racing jammers."}],"init_frame_visual_description":"The swimmer crouches on a white starting block at the left of an outdoor competition pool, facing right along his lane. His fingers curl over the block's front edge, hips raised and feet staggered. The low camera sits just above the water in the neighboring lane, framing his entire starting posture and several meters of clear water ahead. Blue-and-white lane ropes converge toward the distant end wall. Sunlight defines his shoulders and the matte fabric of his jammers; small surface ripples break the reflection of the pale pool deck, with a dark floor guide visible beneath them.","events":[{"event_index":0,"time_range_sec":"0 to 2.2","event_description":"He drives off the block, extends his arms beyond his head and enters fingertips first farther down the lane. His torso and pointed feet follow through the opening, leaving a brief upright splash behind him. He lengthens into a submerged glide as the camera follows right and descends through the rippling surface beside his entry trail.","camera_motion":[{"time_range_sec":"0 to 0.3","camera_motion":["static"]},{"time_range_sec":"0.3 to 1.5","camera_motion":["track_right"]},{"time_range_sec":"1.5 to 2.2","camera_motion":["track_right","dolly_down"]}],"contained_actions":[{"time_range_sec":"0.2 to 1.5","action":"<|Subject1|> pushes from the block, dives forward with arms extended and enters the water hands first, followed by torso and feet."},{"time_range_sec":"1.5 to 2.2","action":"<|Subject1|> glides underwater in a long streamlined shape, carrying forward momentum from the dive."}]},{"event_index":1,"time_range_sec":"2.2 to 5.8","event_description":"Seen fully underwater, he adds two compact dolphin kicks, then angles toward the surface. One arm separates into the first pull as his legs switch to a fast flutter kick. His head breaks the surface and he establishes front crawl; from below, alternating forearms press water backward while small bubbles trail his hands and shoulders. The floor guide passes beneath him as the camera matches his forward speed.","camera_motion":[{"time_range_sec":"2.2 to 5.8","camera_motion":["track_right"]}],"contained_actions":[{"time_range_sec":"2.2 to 3.5","action":"<|Subject1|> performs two dolphin kicks during the glide and directs his streamlined body upward."},{"time_range_sec":"3.5 to 5.8","action":"<|Subject1|> breaks out into front crawl, alternating underwater pulls and changing to a continuous flutter kick."}]},{"event_index":2,"time_range_sec":"5.8 to 10","event_description":"The camera rises through the waterline, revealing his recovering arms above the surface while keeping his advancing body at useful scale. He powers onward with alternating reaches and pulls, each hand entry producing a short splash in a regular rhythm. He rolls his head toward the camera for one breath, returns his face to the water and drives into the next strokes without slowing.","camera_motion":[{"time_range_sec":"5.8 to 6.6","camera_motion":["track_right","dolly_up"]},{"time_range_sec":"6.6 to 10","camera_motion":["track_right"]}],"contained_actions":[{"time_range_sec":"5.8 to 10","action":"<|Subject1|> races forward in front crawl with alternating arm recoveries and rhythmic hand entries, takes one side breath and returns his face to the water while maintaining his kick."}]}],"quality":{"video_quality":"Resolved athletic form and transparent water, with brief motion blur on fast hands and splashes.","text_logos_overlays":null,"artifacts":null}}
```

<details><summary>中文译文</summary>

```text
{"video_style":"写实体育摄影风格，一个不间断的连续长镜头。","lighting":"清晨阳光从泳池远端直射过来；水面反光明亮，肤色自然，水下是蓝绿色光线和晃动的水波光斑。","perspective_view":"从旁边空泳道低机位拍摄的侧面四分之三视角，与游泳者并排向右跟拍。防水摄像机在入水后潜到水下，在水下跟拍，再升出水面，始终保持同一侧、同一方向。","subjects_lifecycle":[{"subject_id":"<|Subject1|>","display_name":"竞速游泳运动员","subject_attribute":"30 岁出头的健壮男子，胡子刮得干净，戴白色硅胶泳帽、深色竞速泳镜，穿及膝的藏青色竞速泳裤。"}],"init_frame_visual_description":"游泳者蹲在室外比赛泳池左侧的白色出发台上，面朝右、顺着自己的泳道。手指扣住出发台前沿，臀部抬高，两脚前后错开。低机位摄像机就在旁边泳道的水面上方，框住他完整的出发姿势和前方几米清澈的水面。蓝白相间的泳道线向远处的池壁汇聚。阳光勾勒出他的肩膀和泳裤的哑光面料；细小的水波打碎了浅色池边平台的倒影，水下隐约可见深色的池底标线。","events":[{"event_index":0,"time_range_sec":"0 to 2.2","event_description":"他蹬离出发台，双臂伸过头顶，指尖先入水，落点在泳道更远处。躯干和绷直的双脚顺着同一个入水口钻入，身后留下一小簇短暂竖起的水花。他舒展身体，在水下滑行；摄像机向右跟随，沿着他的入水轨迹旁边穿过荡漾的水面下潜。","camera_motion":[{"time_range_sec":"0 to 0.3","camera_motion":["static"]},{"time_range_sec":"0.3 to 1.5","camera_motion":["track_right"]},{"time_range_sec":"1.5 to 2.2","camera_motion":["track_right","dolly_down"]}],"contained_actions":[{"time_range_sec":"0.2 to 1.5","action":"<|Subject1|> 蹬离出发台，双臂前伸向前扑入水中，手先入水，接着是躯干和双脚。"},{"time_range_sec":"1.5 to 2.2","action":"<|Subject1|> 以修长的流线型姿势在水下滑行，带着入水的前冲惯性。"}]},{"event_index":1,"time_range_sec":"2.2 to 5.8","event_description":"画面完全在水下：他做两次紧凑的海豚腿，然后朝水面斜向上游。一只手臂分出来做第一次划水，双腿同时换成快速的自由泳打腿。头部破水而出，进入自由泳节奏；从水下看，两条前臂交替向后压水，手和肩膀后面拖着细小的气泡。摄像机与他的前进速度保持一致，池底标线从他身下掠过。","camera_motion":[{"time_range_sec":"2.2 to 5.8","camera_motion":["track_right"]}],"contained_actions":[{"time_range_sec":"2.2 to 3.5","action":"<|Subject1|> 在滑行中做两次海豚腿，把流线型的身体引向上方。"},{"time_range_sec":"3.5 to 5.8","action":"<|Subject1|> 破水进入自由泳，水下交替划水，腿换成连续的自由泳打腿。"}]},{"event_index":2,"time_range_sec":"5.8 to 10","event_description":"摄像机穿过水线升起，露出水面上他移臂的动作，同时让他前进中的身体保持合适的大小。他交替伸手、划水，奋力向前，每次手入水都按稳定节奏溅起一小片水花。他把头转向摄像机换一口气，脸再埋回水里，毫不减速地继续划下去。","camera_motion":[{"time_range_sec":"5.8 to 6.6","camera_motion":["track_right","dolly_up"]},{"time_range_sec":"6.6 to 10","camera_motion":["track_right"]}],"contained_actions":[{"time_range_sec":"5.8 to 10","action":"<|Subject1|> 以自由泳向前冲刺，交替移臂、手有节奏地入水，侧头换一次气，再把脸埋回水里，同时保持打腿。"}]}],"quality":{"video_quality":"运动员身体形态清晰、水体通透，快速划动的手和水花带少量运动模糊。","text_logos_overlays":null,"artifacts":null}}
```

</details>

<sub>[PAN 2 example prompts](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/inference/prompts/examples.json#L5) · [Apache-2.0](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/LICENSE) · 提示词原样取自 examples.json：大白话原句和它们的结构化改写版。</sub>

### 第一人称看房：猫和小火车

20 秒一致性考题：离开画面的东西要留在原地，回头看还是原样。

```text
A continuous 20-second first-person walking tour of the warm house in the starting image, with lively, deliberate looking around. Walk forward immediately, turn left through the living-room arch and pass around the end of the cream sofa. A ginger tabby is chilling on the inner sofa cushion, breathing gently with an occasional small ear or tail-tip movement. A small physical model locomotive with two short carriages continuously travels clockwise around a fixed oval track on the floor in front of the fireplace. They are initially hidden by the sofa back and arch, and are naturally revealed as we enter; give both a clear view in the first eight seconds. Keep walking around the sofa and look right at the fireplace and painting. From eight to twelve seconds, walk forward, look up to the timber beam and back down. From twelve to sixteen seconds, move toward the tall windows and look across them, then return the gaze to the interior. From sixteen to twenty seconds, step backward to widen the same room and see the same lounging cat and still-circling train again. Keep the sofa, fireplace, windows and fixed track in the same places throughout, even while out of view. One unbroken shot at natural speed, with real walking parallax. Keep the early cat-and-train reveal at normal adult eye height, with the train readable below the fireplace in the same room view.
```

<details><summary>中文译文</summary>

```text
一段连续 20 秒的第一人称步行看房，从起始图片里那座温馨的房子开始，要生动、有意识地四处张望。立刻向前走，左转穿过客厅拱门，绕过米白色沙发的一端。一只橘色虎斑猫正懒洋洋地趴在沙发内侧坐垫上，轻轻呼吸，偶尔耳朵或尾尖微微一动。壁炉前的地板上，一台带两节短车厢的实体小模型火车沿固定的椭圆轨道不停地顺时针行驶。它们起初被沙发靠背和拱门挡住，进屋时自然露出来；要在前 8 秒内让两者都清楚可见。继续绕着沙发走，向右看向壁炉和画。第 8 到 12 秒，向前走，抬头看木梁再低下视线。第 12 到 16 秒，走向高窗，望过去，然后把视线收回室内。第 16 到 20 秒，向后退，让同一个房间更开阔，再次看到同一只趴着的猫和还在绕圈的火车。整个过程中，沙发、壁炉、窗户和固定轨道要保持在原位，即使不在视野里。一个不切镜的镜头，自然速度，带真实的行走视差。前段露出猫和火车时保持成年人正常视线高度，让火车在同一房间画面里、壁炉下方清晰可读。
```

</details>

<sub>[PAN 2 example prompts](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/inference/prompts/examples.json#L12) · [Apache-2.0](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/LICENSE) · 提示词原样取自 examples.json：大白话原句和它们的结构化改写版。</sub>

### 看房长镜头的结构化版本

给每个时间段加上运镜代码，并为猫和火车分别写动作轨。

```text
{"video_style":"Photorealistic first-person house tour at natural walking speed, one uninterrupted continuous 20-second shot with lively, deliberate looking around and real walking parallax.","lighting":"Soft daylight through tall windows illuminates cream walls, pale oak floors and linen upholstery; gentle warm interior light preserves distinct wood and fabric colors.","perspective_view":"Normal adult eye-height walking viewpoint matching the supplied starting frame. Connected movement through the left arch and around the sofa, with purposeful head turns and subtle footstep bob. Early cat-and-train reveal remains at eye height in a shared room view.","subjects_lifecycle":[{"subject_id":"<|Subject1|>","display_name":"Lounging ginger tabby","subject_attribute":"Small ginger tabby with darker stripes, curled comfortably on the cream sofa's inward-facing cushion; relaxed eyes and softly rising flank."},{"subject_id":"<|Subject2|>","display_name":"Model train","subject_attribute":"Small physical dark model locomotive pulling exactly two short carriages, coupled together on a fixed oval floor track in front of the fireplace; continuously travels clockwise as viewed from above."}],"init_frame_visual_description":"The starting view matches the supplied foyer image: a pale patterned rug fills the foreground on oak flooring, a wooden staircase with black railing rises just right of center, and a black lantern hangs overhead. The broad left arch frames the back of a cream sofa, its wooden end table and lamp, a pale fireplace with a landscape painting above, recessed shelves, a leafy tree and tall curtained windows. A timber beam crosses the living-room ceiling. A rear doorway reveals the kitchen; the right arch opens onto the dining table, with the dark glazed entry door at the far right. The sofa back and arch conceal its inward-facing cushion and the floor immediately before the fireplace.","events":[{"event_index":0,"time_range_sec":"0 to 8","event_description":"Walk forward immediately and turn left through the living-room arch. Round the sofa's near end through the clear aisle, revealing its inward-facing cushion and the hearth floor by about five seconds. The ginger tabby lounges on the cushion, breathing gently. Below the fireplace, the locomotive pulls its two carriages clockwise around the fixed oval: the coupled cars follow the curved rails and straighten along the long side. Keep walking around the sofa, turning the gaze right toward the fireplace and landscape painting. By eight seconds, both cat and moving train have a clear, comfortably scaled view together beneath the painting, without lowering the viewpoint. The walking route stays outside the rails.","camera_motion":[{"time_range_sec":"0 to 3","camera_motion":["dolly_forward","pan_left"]},{"time_range_sec":"3 to 8","camera_motion":["dolly_forward","pan_right"]}],"contained_actions":[{"time_range_sec":"0 to 8","action":"<|Subject1|> rests on the inner sofa cushion, initially occluded, then revealed with gentle breathing and a small ear twitch."},{"time_range_sec":"0 to 8","action":"<|Subject2|> continuously circles clockwise on the fixed hearth-floor oval, initially hidden, then clearly revealed; both coupled carriages follow the locomotive through each curve."}]},{"event_index":1,"time_range_sec":"8 to 12","event_description":"Continue forward along the clear passage beside the sofa, carrying the established room layout through the movement. Look up from the fireplace and painting to the timber ceiling beam, following its length briefly while walking, then lower the gaze back to the room at eye height. The beam shifts overhead with walking parallax. The cat remains on its cushion and the train keeps circling below, temporarily outside the upward framing.","camera_motion":[{"time_range_sec":"8 to 10","camera_motion":["dolly_forward","tilt_up"]},{"time_range_sec":"10 to 12","camera_motion":["dolly_forward","tilt_down"]}],"contained_actions":[{"time_range_sec":"8 to 12","action":"<|Subject1|> continues resting and breathing on the same cushion."},{"time_range_sec":"8 to 12","action":"<|Subject2|> maintains its clockwise circuit around the unchanged oval while the gaze lifts and returns."}]},{"event_index":2,"time_range_sec":"12 to 16","event_description":"From the same passage, walk toward the tall windows, turning left to look across the glazed panes and pale curtains. Daylight defines curtain folds and the leaves of the nearby tree as their spacing shifts with the approach. Before reaching the window-side furniture, turn the gaze right back into the living room, reconnecting the sofa with the fireplace and its floor track. The furnishings and track retain their original positions.","camera_motion":[{"time_range_sec":"12 to 14.5","camera_motion":["dolly_forward","pan_left"]},{"time_range_sec":"14.5 to 16","camera_motion":["pan_right"]}],"contained_actions":[{"time_range_sec":"12 to 16","action":"<|Subject1|> remains curled on the sofa, its flank rising and falling gently."},{"time_range_sec":"12 to 16","action":"<|Subject2|> continues clockwise, its two carriages following the same fixed rails throughout the windowward look."}]},{"event_index":3,"time_range_sec":"16 to 20","event_description":"With the gaze returned to the interior, take several short backward steps through the clear window-side aisle to widen the same room. Keep the sofa and fireplace together in frame, revealing the same lounging tabby and still-circling locomotive with both carriages again. The cat's tail tip makes a small flick against the cushion while the train rounds the oval's end and continues along the straight. The widening view retains the windows at the side and the painting above the hearth; movement remains continuous to the end.","camera_motion":[{"time_range_sec":"16 to 20","camera_motion":["dolly_backward"]}],"contained_actions":[{"time_range_sec":"16 to 20","action":"<|Subject1|> breathes gently in the same lounging position, briefly flicking its tail tip."},{"time_range_sec":"16 to 20","action":"<|Subject2|> remains visibly in motion clockwise, pulling both carriages around a curve and onto the straight without stopping."}]}],"quality":{"video_quality":"Resolved architectural detail, stable room geometry and subject forms, distinct linen, painted plaster and wood surfaces; natural motion blur during head turns.","text_logos_overlays":null,"artifacts":null}}
```

<details><summary>中文译文</summary>

```text
{"video_style":"照片级写实的第一人称看房，自然步行速度，一个不间断的 20 秒连续长镜头，有意识、生动地四处张望，带真实的行走视差。","lighting":"高窗透进的柔和日光照亮米白色墙壁、浅橡木地板和亚麻软包；温和的室内暖光让木头和布料的颜色分明。","perspective_view":"与给定起始帧一致的成年人正常视线高度步行视角。连贯地穿过左侧拱门、绕过沙发，带有目的地转头和轻微的脚步起伏。前段露出猫和小火车时，视线保持平视，两者在同一个房间画面里。","subjects_lifecycle":[{"subject_id":"<|Subject1|>","display_name":"懒洋洋趴着的橘色虎斑猫","subject_attribute":"一只带深色条纹的橘色小虎斑猫，舒服地蜷在米白色沙发朝内一侧的坐垫上；眼睛放松，腰侧随呼吸轻轻起伏。"},{"subject_id":"<|Subject2|>","display_name":"模型火车","subject_attribute":"一台小巧的深色实体模型火车头，拉着正好两节短车厢，连挂在壁炉前地板上固定的椭圆轨道上；从上方看一直顺时针行驶。"}],"init_frame_visual_description":"起始画面与给定的门厅图片一致：橡木地板上铺着浅色花纹地毯占满前景，画面中央偏右是一座带黑色栏杆的木楼梯，头顶挂着一盏黑色灯笼吊灯。左侧宽大的拱门框住一张米白色沙发的背面、它的木边几和台灯、一座上方挂着风景画的浅色壁炉、嵌入式层架、一棵枝叶茂盛的树和挂着长窗帘的高窗。客厅天花板横着一根木梁。后方门洞露出厨房；右侧拱门通向餐桌，最右边是深色的玻璃入户门。沙发靠背和拱门挡住了朝内的坐垫和壁炉正前方的地面。","events":[{"event_index":0,"time_range_sec":"0 to 8","event_description":"立刻向前走，左转穿过客厅拱门。沿空出的过道绕过沙发近端，大约到第 5 秒露出朝内的坐垫和壁炉前的地面。橘色虎斑猫懒懒地趴在坐垫上，轻轻呼吸。壁炉下方，火车头拉着两节车厢沿固定的椭圆轨道顺时针行驶：连挂的车厢沿弯道行进，到长边时拉直。继续绕着沙发走，视线向右转向壁炉和风景画。到第 8 秒时，猫和行驶中的火车同时清晰、大小合适地出现在画的下方，视线高度不降低。行走路线始终在轨道外。","camera_motion":[{"time_range_sec":"0 to 3","camera_motion":["dolly_forward","pan_left"]},{"time_range_sec":"3 to 8","camera_motion":["dolly_forward","pan_right"]}],"contained_actions":[{"time_range_sec":"0 to 8","action":"<|Subject1|> 趴在沙发内侧坐垫上，起初被挡住，露出后轻轻呼吸，耳朵微微一抖。"},{"time_range_sec":"0 to 8","action":"<|Subject2|> 在壁炉前地面的固定椭圆轨道上持续顺时针绕行，起初看不见，随后清晰露出；两节连挂车厢在每个弯道都跟着车头走。"}]},{"event_index":1,"time_range_sec":"8 to 12","event_description":"沿沙发旁畅通的过道继续向前，移动中保持已经建立的房间布局。视线从壁炉和画上移到木天花板梁，边走边沿着梁看一小段，再把视线降回平视高度看房间。梁随着行走视差在头顶移动。猫仍在坐垫上，火车在下面继续绕圈，暂时在仰视画面之外。","camera_motion":[{"time_range_sec":"8 to 10","camera_motion":["dolly_forward","tilt_up"]},{"time_range_sec":"10 to 12","camera_motion":["dolly_forward","tilt_down"]}],"contained_actions":[{"time_range_sec":"8 to 12","action":"<|Subject1|> 继续在同一个坐垫上休息、呼吸。"},{"time_range_sec":"8 to 12","action":"<|Subject2|> 在视线抬起又回来的过程中，一直沿原椭圆轨道顺时针行驶。"}]},{"event_index":2,"time_range_sec":"12 to 16","event_description":"从同一条过道走向高窗，向左转头望过玻璃窗格和浅色窗帘。靠近过程中，日光勾出窗帘褶皱和旁边树叶的轮廓，它们之间的间距随之变化。走到窗边家具之前，把视线向右转回客厅，重新把沙发、壁炉和地面轨道连起来。家具和轨道保持原来的位置。","camera_motion":[{"time_range_sec":"12 to 14.5","camera_motion":["dolly_forward","pan_left"]},{"time_range_sec":"14.5 to 16","camera_motion":["pan_right"]}],"contained_actions":[{"time_range_sec":"12 to 16","action":"<|Subject1|> 依旧蜷在沙发上，腰侧轻轻起伏。"},{"time_range_sec":"12 to 16","action":"<|Subject2|> 继续顺时针行驶，望向窗户的整个过程中两节车厢都沿同样的固定轨道走。"}]},{"event_index":3,"time_range_sec":"16 to 20","event_description":"视线回到室内后，沿靠窗的畅通过道向后退几小步，让同一个房间变得更开阔。沙发和壁炉一起保持在画面中，再次露出同一只趴着的虎斑猫和仍在绕圈的火车头及两节车厢。火车绕过椭圆轨道一端、继续驶上直道时，猫尾尖在坐垫上轻轻一甩。拉宽的视野保留侧面的窗户和壁炉上方的画；运动一直连续到结束。","camera_motion":[{"time_range_sec":"16 to 20","camera_motion":["dolly_backward"]}],"contained_actions":[{"time_range_sec":"16 to 20","action":"<|Subject1|> 以同样的趴姿轻轻呼吸，尾尖短暂一甩。"},{"time_range_sec":"16 to 20","action":"<|Subject2|> 一直看得见地顺时针行驶，拉着两节车厢过弯、上直道，不停顿。"}]}],"quality":{"video_quality":"建筑细节清晰，房间几何和主体形态稳定，亚麻、抹灰墙面和木头表面质感分明；转头时有自然的运动模糊。","text_logos_overlays":null,"artifacts":null}}
```

</details>

<sub>[PAN 2 example prompts](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/inference/prompts/examples.json#L13) · [Apache-2.0](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/LICENSE) · 提示词原样取自 examples.json：大白话原句和它们的结构化改写版。</sub>

## 社区案例（8）

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/IFM_AI/status/2123091364090982831"><img src="https://pbs.twimg.com/amplify_video_thumb/2123024462404866049/img/ZtZXv1G7J0_p18eA?format=webp&amp;name=small" alt="用一张照片推演攀岩路线" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ifm_ai-982831&amp;lang=zh">用一张照片推演攀岩路线</a></b><br><sub>PAN 2 · @IFM_AI · 🔖 5</sub><br>从一张室内岩壁照片出发，演示依次推演跃抓、交叉手和高抬脚，再换不同体型，还试了用户自己的爬法：先掉下来，换个方案再爬。IFM 称这是概念演示，所有攀爬画面都由 PAN 2 生成。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ifm_ai-410707&amp;lang=zh">牛奶、墨水和油分别滴进水里</a></b><br><sub>PAN 2 · @IFM_AI · 🔖 1</sub><br>滴管把三种液体分别滴进相同的试管，牛奶散成云雾、墨水下沉、油浮在水面，画面配有结果标注。IFM 用它展示 PAN 2 的物理模拟。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dialmair1-282017&amp;lang=zh">PAN 2 加物理引擎：抛球搬到月球会怎样</a></b><br><sub>PAN 2 · @Dialmair1 · ♥ 1</sub><br>男子在白墙前扔球，叠加曲线标出按物理应走的轨迹，应用随后展示月球重力下的抛球和两车碰撞测试。发帖人说，Arcadia 项目先让 PAN 2 从一张图生成几个版本，再由物理引擎把球重画到计算出的抛物线上。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/IFM_AI/status/2120199817909641368"><img src="https://pbs.twimg.com/amplify_video_thumb/2120193725146210306/img/gM4mi1_owYilUzm4?format=webp&amp;name=small" alt="抽哪块积木会塌，先让模型预演" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ifm_ai-641368&amp;lang=zh">抽哪块积木会塌，先让模型预演</a></b><br><sub>PAN 2 · @IFM_AI · 🔖 1</sub><br>一只手在积木塔上尝试抽不同的木块，PAN 2 预测的结果和实拍并排播放，包括倒塌的情况，展示动作一变结局就不同。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/IFM_AI/status/2120199816198459892"><img src="https://pbs.twimg.com/amplify_video_thumb/2120193725133627395/img/PuH8Gkw50hPv7CLd?format=webp&amp;name=small" alt="同一道浪，三个起身时机只有一个成功" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ifm_ai-459892&amp;lang=zh">同一道浪，三个起身时机只有一个成功</a></b><br><sub>PAN 2 · @IFM_AI · ♥ 25</sub><br>同一位冲浪者和同一道浪推演三次，分别在第 3、6、9 秒起身，只有第 6 秒那次顺利驾浪，第 9 秒那次被碎浪吞没。IFM 用同一张首帧让 PAN 2 生成三段，并加时间轴标出动作时刻。</td><td width="33%" valign="top"><a href="https://x.com/IFM_AI/status/2120199817469333974"><img src="https://pbs.twimg.com/amplify_video_thumb/2120193725242679298/img/LJqaZfexbT01TYpD?format=webp&amp;name=small" alt="镜头移开再回来，积木原样还在" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ifm_ai-333974&amp;lang=zh">镜头移开再回来，积木原样还在</a></b><br><sub>PAN 2 · @IFM_AI · 🔖 1</sub><br>小孩把红积木叠到蓝积木上，视线转向墙边的猫，再转回来时积木仍按原样叠着。IFM 用这段 PAN 2 画面说明物体移出视野后身份和顺序保持不变。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1q4sP6qEpK/"><img src="https://i0.hdslb.com/bfs/archive/27b56084edf10b9996650169937a8d2600ea6783.jpg@640w.webp" alt="PAN 2 实测：水鸟、骑士与滑雪机器人" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1q4sp6qepk&amp;lang=zh">PAN 2 实测：水鸟、骑士与滑雪机器人</a></b><br><sub>PAN 2 · @AIwood爱屋研究室 · 🔖 32</sub><br>ComfyUI 本地跑出的 PAN 2 原始片段：水边觅食的白鸟、身披板甲的骑士、踩滑雪板的机器人。作者觉得清晰度可以，但动作偏慢放，出片也极费时间。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/zhiyangx11/status/2120287388375400467"><img src="https://pbs.twimg.com/amplify_video_thumb/2120278886332387329/img/dBP_jTOj6U1BYQMl?format=webp&amp;name=small" alt="机械手把蓝衬衫叠得整整齐齐" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=zhiyangx11-400467&amp;lang=zh">机械手把蓝衬衫叠得整整齐齐</a></b><br><sub>PAN 2 · @zhiyangx11 · 🔖 53</sub><br>两只仿人机械手把一件蓝衬衫抚平，叠成方方正正的一小块。这段画面随 PAN 2 世界模型开源一起放出。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
