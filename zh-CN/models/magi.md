# MAGI

[← 全部模型](../../README.zh-CN.md) · [English](../../models/magi.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=magi&lang=zh)

> Sand.ai 的音视频模型，可用文字、图片、视频、音频作参考，生成最长 30 秒带声音的视频。早先的预览版权重已开源，MAGI-2 目前只能在线用。

| | |
|---|---|
| **最新版本** | MAGI-2 |
| **发布时间** | 2026-11-24 |
| **状态** | 可用 |
| **厂商** | Sand.ai |
| **哪里能用** | Sand.ai API 和在线体验页；开源预览版需要 8 张 Hopper 架构显卡 |
| **价格** | 每秒 0.08 美元；预览版权重免费 |
| **单条时长** | 4-30 秒（开源预览版固定 10 秒） |
| **分辨率** | 1080p，25 帧 |
| **声音** | 对白、音乐、音效 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

Sand.ai 表示会开源 MAGI-2 权重，但没给时间。

## MAGI 提示词怎么写

**公式**

```text
参考素材：@Image1 是[什么]。
总述：[一两句话：主体、场景、发生什么、风格、时长、画幅]。
镜头 1 | 0–[a] 秒 | [标题]：[已经在发生的动作、运镜]。
镜头 2 | [a]–[b] 秒 | [标题]：第 [a] 秒硬切到[新画面和动作]。
全程：[要保持一致的东西、声音和音乐]。
```

**要这样写**

- 参考素材按上传顺序称呼（@Image1、@Video1），说明各自用途。
- 长视频给每个镜头标时间段，加起来等于总时长。
- 画面文字加引号；台词写明说话人并加引号。
- 说清怎么拍：手持、固定机位、航拍等。
- 结尾写全程要保持的东西：服装、场景、环境声。

**别这样写**

- 别写互相打架的要求，比如又固定机位又环绕。
- 分镜时间别重叠，也别留空档。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**按时间分镜、写明硬切，台词加引号，最后一句锁定前后一致。**

```text
A warm, handheld night-market comedy, 12 seconds, with street noise and light plucked music.
Shot 1 | 0–4 seconds | The order: A delivery rider in a yellow helmet stops at a scallion-pancake stall. The vendor, an older man with a towel on his shoulder, flips a golden pancake.
Shot 2 | 4–8 seconds | The mix-up: At 4 seconds, hard cut to a close-up as the rider, helmet still on, tries to take a bite and bumps the visor with the pancake.
Shot 3 | 8–12 seconds | Payoff: At 8 seconds, hard cut to a medium shot. The rider flips up the visor and chews happily. The vendor says, "That one's three yuan." The rider, mouth full: "Worth it."
Same stall, same lantern light and same yellow helmet in every shot.
```

**一张参考图、写明用途，做一个干净的产品镜头。**

```text
@Image1 is the product: a grey vintage camera. A 6-second square (1:1) product shot: the camera from @Image1 rests on a linen cloth while soft morning light slides across it from left to right, and the view pushes in slowly toward its lens. Quiet room tone, then one soft shutter click at the end.
```

[官方提示指南 ↗](https://sand.ai/resource/magi-2-prompt-guide/) · [MAGI ↗](https://sand.ai/blog/magi-2/)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 动画少女走出森林看见大海

完整制作单式提示词：总体描述、角色与场景资料库、按秒分镜和对齐画面的声音时间轴。

```text
# global_caption

core_caption:A 10-second continuous animated sequence following a young girl from a dark, mist-filled forest to a sudden, bright clearing overlooking a vast ocean, shifting the emotional tone from mysterious tension to liberated relief.
format_and_structure:10-second Japanese anime-style narrative short. Features a linear chronological progression with a smooth environmental transition and one deliberate camera cut near the climax to emphasize emotional release.
narrative_and_emotional_design:The emotional arc is entirely visual and atmospheric, progressing from solitary, quiet movement in a confined, oppressive space to overwhelming awe, ending in peaceful relief in an expansive, bright environment.
visual_design:2D Japanese anime film aesthetic (8K high-definition finish). Begins with deep, desaturated greens, low-key lighting, wet textures, and volumetric mist. Progresses smoothly to bright, high-contrast cyan, brilliant sunlight, and a soft, hazy atmospheric perspective.
audio_design:Completely ambient and naturalistic. Driven by diegetic sounds: crunching footsteps on wet stones, rustling leaves, transitioning to swelling ocean waves, strong sea wind, and a subtle human breath. No dialogue or background music.

continuity_requirements:Strictly maintain the 2D Japanese anime aesthetic; do not shift to 3D CGI or photorealistic live-action styles. | Lock the character's identity and outfit: dark hair, light-colored coat, dark skirt, brown boots, and simple canvas backpack. | Ensure precise volume retention and anatomical consistency of the character's limbs during walking motions; prevent structural morphing. | Maintain spatial continuity of the background; do not let trees or ocean waves pop or warp into existence.

# reference_bank

## reference_bank1

reference_identifier:ref_girl
reference_type:character
label:Young Japanese Girl
role:Primary protagonist traversing the environment
description:A young female character in a 2D anime style, seen initially from behind, carrying a backpack.
appearance_or_design:Shoulder-length dark brown/black hair, wearing a loose light-colored coat, a dark mid-length skirt, brown boots, and a simple light-colored canvas backpack.

## reference_bank2

reference_identifier:ref_forest
reference_type:setting
label:Deep Forest Path
role:Starting environment providing a confined, mysterious atmosphere
description:A dense, dark woodland with a rocky, uneven path.
appearance_or_design:Towering pine and cedar trees, deep green hues, moss-covered rocks, wet stones reflecting faint light, scattered fallen leaves, and volumetric ground mist.

## reference_bank3

reference_identifier:ref_ocean
reference_type:setting
label:Vast Ocean
role:Climactic environment providing visual and emotional release
description:An expansive, bright coastal view suddenly revealed at the edge of the forest.
appearance_or_design:Bright blue water stretching to a distant horizon, sparkling surface reflections from intense sunlight, white crashing waves, and a clear blue sky.

# shot_timeline

## shot_timeline1

shot_identifier:shot_01_forest_to_ocean_reveal

time_range_seconds:0.0 | 8.0
scene_reference_identifier:ref_forest
shot_caption:Starting from the exact framing of the input image, the camera steadily follows the girl from behind as she walks down the damp, rocky path. As she progresses, the canopy thins and the dark green environment gradually brightens, revealing patches of blue sky. The wind picks up, blowing her hair and coat backwards. She slows her pace and raises her arm to push aside a dense layer of foreground branches. As the foliage parts, the camera pushes smoothly past her shoulder to reveal a vast, sparkling blue ocean. The sudden influx of intense sunlight heavily backlights her silhouette, and her body language freezes in awe.
camera_lighting_and_composition:Smooth, stabilized follow-camera from a mid-level behind the subject, seamlessly pushing forward. Lighting begins as low-key volumetric lighting (dark greens, cyan shadows) and dynamically transitions into high-key, blooming sunlight from the front-center as the ocean is revealed, creating strong spatial depth.
motion_and_physical_logic:Articulated bipedal walking gait with realistic weight transfer on the wet, uneven stones; her coat and skirt hem sway naturally with her momentum. From 3.0s, frontal wind introduces secondary motion to her hair and clothing. At 5.0s, strict arm kinematics are used to push aside rigid foreground foliage, preventing hand distortion. The ocean surface exhibits high-fidelity fluid dynamics with rolling waves.

reference_identifiers:ref_girl | ref_forest | ref_ocean

audio_event_identifiers:audio_footsteps | audio_wind_buildup | audio_branch_sweep | audio_ocean_waves

## shot_timeline2

shot_identifier:shot_02_profile_relief

time_range_seconds:8.0 | 10.0
scene_reference_identifier:ref_ocean
shot_caption:Cut to a 2/3 front-profile medium close-up of the girl. Bright sunlight illuminates her face. She closes her eyes, takes a deep breath, and her shoulders visibly drop as a subtle, soft smile forms on her lips. Her hair and collar flutter wildly yet beautifully in the strong sea breeze. The camera slowly pans sideways to the expansive ocean, leaving her face and filling the frame with the bright sky and gentle waves.
camera_lighting_and_composition:Medium close-up shifting to a slow lateral pan. Soft, diffused sunlight wraps around the subject's face, casting natural anime-style cel shading on her neck. High contrast between the foreground subject and the bright, airy ocean background.
motion_and_physical_logic:Facial micro-kinematics: eyelids closing smoothly, chest expanding steadily with an inhale, and shoulders dropping under gravity to signify relaxation. High-frequency fluid dynamics applied to hair strands and fabric reacting continuously to a sustained directional wind.

reference_identifiers:ref_girl | ref_ocean

audio_event_identifiers:audio_ocean_waves | audio_deep_breath | audio_seagulls

# audio_event_timeline

## audio_event_timeline1

audio_event_identifier:audio_footsteps
event_type:foley

time_range_seconds:0.0 | 5.0
source_reference_identifier:ref_girl
audio_caption:Rhythmic, slightly hurried crunching footsteps on wet stones and damp leaves, accompanied by subtle fabric rustling.
synchronization_note:Sync perfectly with the girl's walking cadence; fade out as her pace slows.

## audio_event_timeline2

audio_event_identifier:audio_wind_buildup
event_type:ambient

time_range_seconds:3.0 | 8.0
source_reference_identifier:ref_forest
audio_caption:A rising, whistling wind rustling through dense pine needles, growing progressively louder.
synchronization_note:Volume increases linearly alongside the visual brightening of the scene.

## audio_event_timeline3

audio_event_identifier:audio_branch_sweep
event_type:foley

time_range_seconds:5.0 | 6.5
source_reference_identifier:ref_girl
audio_caption:The distinct, sharp brushing and snapping sound of stiff leaves and branches being pushed aside.
synchronization_note:Sync precisely with the girl's hand contacting and moving the foreground foliage.

## audio_event_timeline4

audio_event_identifier:audio_ocean_waves
event_type:ambient

time_range_seconds:4.0 | 10.0
source_reference_identifier:ref_ocean
audio_caption:Distant muffled waves that suddenly swell into a loud, expansive, and rhythmic crashing of sea surf.
synchronization_note:Low-pass filter off and dramatic volume spike exactly at 6.0s when the ocean visually dominates the frame.

## audio_event_timeline5

audio_event_identifier:audio_deep_breath
event_type:foley

time_range_seconds:8.0 | 9.5
source_reference_identifier:ref_girl
audio_caption:A soft, deliberate human inhale and quiet, relieved exhale.
synchronization_note:Sync with the expansion of the character's chest and dropping shoulders in the close-up.

## audio_event_timeline6

audio_event_identifier:audio_seagulls
event_type:ambient

time_range_seconds:8.5 | 10.0
source_reference_identifier:ref_ocean
audio_caption:The faint, echoing cries of seagulls soaring over the water.
synchronization_note:Introduce seamlessly during the camera pan away from the girl.

generation_requirements:Lock the starting frame perfectly to the provided input image, preserving the exact lighting, framing, and character posture. | Do not use cheap transitions such as flash-to-white, sudden crossfades, or teleportation; the transition from forest to ocean must be achieved spatially through character movement and camera push-in. | Ensure zero generation of modern elements: no cars, buildings, smartphones, or text. | Strictly enforce 2D anime physics; avoid realistic fleshy textures or 3D video game rendering styles. | Maintain strict structural rigidity of the character's face and limbs during the cut at 8.0s; do not allow facial features to warp or slide.
```

<details><summary>中文译文</summary>

```text
# global_caption

core_caption:一段 10 秒的连续动画序列：跟着一个小女孩从昏暗、雾气弥漫的森林走到一片突然开阔明亮、可以俯瞰无垠大海的地方，情绪基调从神秘紧张转为如释重负。
format_and_structure:10 秒日式动画风格叙事短片。时间线性推进，环境过渡平滑，在接近高潮处做一次有意的镜头切换，强调情绪释放。
narrative_and_emotional_design:情绪弧线完全靠视觉和氛围来呈现：从封闭压抑空间里孤独、安静的移动，推进到令人震撼的敬畏，最后在开阔明亮的环境里归于平静的释然。
visual_design:2D 日本动画电影美学（8K 高清成片质感）。开场是深沉低饱和的绿色、低调布光、湿润的质感和体积雾。随后平滑过渡到明亮高对比的青蓝色、耀眼的阳光和柔和朦胧的空气透视。
audio_design:全部是环境声和自然声。以画内声为主：踩在湿石头上的脚步声、树叶沙沙声，逐渐过渡为越来越大的海浪声、强劲的海风和一声轻微的人类呼吸。没有对白，也没有背景音乐。

continuity_requirements:严格保持 2D 日本动画美学；不要偏向 3D CGI 或照片级真人风格。 | 锁定角色的身份和服装：深色头发、浅色外套、深色裙子、棕色靴子和简单的帆布背包。 | 走路时确保角色四肢的体积保持一致、解剖结构稳定；防止结构变形。 | 保持背景的空间连续性；不要让树木或海浪凭空出现或扭曲。

# reference_bank

## reference_bank1

reference_identifier:ref_girl
reference_type:character
label:日本小女孩
role:穿行于环境中的主角
description:一个 2D 动画风格的年轻女性角色，一开始从背后看到她，背着背包。
appearance_or_design:齐肩的深棕色/黑色头发，身穿宽松的浅色外套、深色中长裙、棕色靴子，背一个简单的浅色帆布背包。

## reference_bank2

reference_identifier:ref_forest
reference_type:setting
label:密林小径
role:起始环境，提供封闭、神秘的氛围
description:一片浓密昏暗的林地，有一条石头多、高低不平的小路。
appearance_or_design:高耸的松树和雪松，深绿色调，长满苔藓的岩石，反射着微光的湿石头，散落的落叶，以及体积感的地面薄雾。

## reference_bank3

reference_identifier:ref_ocean
reference_type:setting
label:无垠大海
role:高潮环境，带来视觉和情绪上的释放
description:在森林边缘突然展现出来的一片开阔明亮的海岸景色。
appearance_or_design:湛蓝的海水一直延伸到远处的地平线，强烈阳光下波光粼粼的水面，翻涌的白色浪花和晴朗的蓝天。

# shot_timeline

## shot_timeline1

shot_identifier:shot_01_forest_to_ocean_reveal

time_range_seconds:0.0 | 8.0
scene_reference_identifier:ref_forest
shot_caption:从输入图像的原始构图开始，镜头稳稳地从背后跟着小女孩走在潮湿多石的小路上。随着她往前走，树冠逐渐稀疏，深绿色的环境慢慢变亮，露出一块块蓝天。风变大了，把她的头发和外套向后吹起。她放慢脚步，抬起手臂拨开前景里一层浓密的树枝。枝叶分开时，镜头从她肩侧平滑向前推过，露出一片辽阔、波光粼粼的蓝色大海。突然涌入的强烈阳光给她的剪影打上很强的逆光，她的身体语言凝固在惊叹中。
camera_lighting_and_composition:平稳的跟拍镜头，位于主体身后中等高度，无缝向前推进。光线开始是低调的体积光（深绿色、青色阴影），随着大海显露，动态过渡为来自正前方、带光晕的高调阳光，营造出强烈的空间纵深。
motion_and_physical_logic:关节分明的双足步态，在潮湿不平的石头上有真实的重心转移；外套和裙摆随她的动势自然摆动。从 3.0 秒起，迎面的风给她的头发和衣服带来次级运动。5.0 秒时，用严格的手臂运动学拨开硬挺的前景枝叶，避免手部变形。海面呈现高保真的流体动态和翻滚的波浪。

reference_identifiers:ref_girl | ref_forest | ref_ocean

audio_event_identifiers:audio_footsteps | audio_wind_buildup | audio_branch_sweep | audio_ocean_waves

## shot_timeline2

shot_identifier:shot_02_profile_relief

time_range_seconds:8.0 | 10.0
scene_reference_identifier:ref_ocean
shot_caption:切到小女孩三分之二侧面的中近景。明亮的阳光照亮她的脸。她闭上眼睛，深吸一口气，肩膀明显放松下沉，嘴角浮起一个浅浅的、温柔的微笑。她的头发和衣领在强劲的海风中肆意而好看地飞舞。镜头缓缓横移向开阔的大海，离开她的脸，让明亮的天空和轻柔的海浪填满画面。
camera_lighting_and_composition:中近景转为缓慢的横向摇移。柔和的漫射阳光包裹住主体的脸，在她的脖子上投下自然的动画风格赛璐璐阴影。前景主体与明亮通透的海洋背景形成高对比。
motion_and_physical_logic:面部微动作：眼皮平滑合上，吸气时胸口稳定扩张，肩膀在重力作用下落下，表示放松。发丝和衣料在持续定向风的作用下不断做出高频的流体动态反应。

reference_identifiers:ref_girl | ref_ocean

audio_event_identifiers:audio_ocean_waves | audio_deep_breath | audio_seagulls

# audio_event_timeline

## audio_event_timeline1

audio_event_identifier:audio_footsteps
event_type:foley

time_range_seconds:0.0 | 5.0
source_reference_identifier:ref_girl
audio_caption:踩在湿石头和潮湿落叶上的脚步声，有节奏、略显急促，伴着轻微的衣料摩擦声。
synchronization_note:与小女孩走路的步频完全同步；随着她放慢脚步逐渐淡出。

## audio_event_timeline2

audio_event_identifier:audio_wind_buildup
event_type:ambient

time_range_seconds:3.0 | 8.0
source_reference_identifier:ref_forest
audio_caption:风穿过浓密松针的呼啸声渐起，越来越大。
synchronization_note:音量随场景视觉变亮线性增大。

## audio_event_timeline3

audio_event_identifier:audio_branch_sweep
event_type:foley

time_range_seconds:5.0 | 6.5
source_reference_identifier:ref_girl
audio_caption:硬挺的树叶和树枝被拨开时清晰、干脆的刮擦声和折断声。
synchronization_note:精确对上小女孩的手接触并拨动前景枝叶的时刻。

## audio_event_timeline4

audio_event_identifier:audio_ocean_waves
event_type:ambient

time_range_seconds:4.0 | 10.0
source_reference_identifier:ref_ocean
audio_caption:远处闷闷的海浪声，突然涨成响亮、开阔、有节奏的拍岸浪声。
synchronization_note:正好在 6.0 秒大海占据画面时，关掉低通滤波，音量骤然拉高。

## audio_event_timeline5

audio_event_identifier:audio_deep_breath
event_type:foley

time_range_seconds:8.0 | 9.5
source_reference_identifier:ref_girl
audio_caption:一声轻柔、刻意的吸气，和一声安静、放松的呼气。
synchronization_note:与特写中角色胸口扩张、肩膀下沉同步。

## audio_event_timeline6

audio_event_identifier:audio_seagulls
event_type:ambient

time_range_seconds:8.5 | 10.0
source_reference_identifier:ref_ocean
audio_caption:海鸥在水面上空翱翔，传来微弱、带回声的叫声。
synchronization_note:在镜头摇离小女孩的过程中自然引入。

generation_requirements:把起始帧严丝合缝地锁定在提供的输入图像上，保留原样的光线、构图和角色姿势。 | 不要用廉价的转场，比如闪白、突然叠化或瞬移；从森林到大海的过渡必须靠角色移动和镜头推进在空间里完成。 | 确保完全不出现现代元素：没有汽车、建筑、智能手机或文字。 | 严格执行 2D 动画物理规则；避免写实的肉感质地或 3D 电子游戏渲染风格。 | 在 8.0 秒的切换中，角色的脸和四肢结构必须保持稳固；不允许五官扭曲或滑移。
```

</details>

<sub>[MAGI-2 preview sample prompts](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/assets/sample_000.txt) · [Apache-2.0](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/LICENSE) · 每条提示词就是一个完整的示例文件，原样复制。</sub>

### 黏土小人找红球

先锁定角色比例和定格动画的运动规则，再写五个节拍和对应拟音。

```text
# global_caption

core_caption:A 10-second stop-motion style 3D clay animation where a small clay figure searches a cozy room for a lost red ball, eventually finding it at his feet, beginning with a close-up of an empty clay plate.
format_and_structure:A continuous narrative short film with dynamic camera tracking and precise framing adjustments, mimicking the tactile, staccato motion of handmade stop-motion animation.
narrative_and_emotional_design:Warm, innocent, and lighthearted. The emotional arc progresses from sudden surprise, to clumsy searching, mild disappointment, and finally joyful relief.
visual_design:The starting state establishes a tactile 3D claymation aesthetic featuring a white-rimmed clay plate on a terracotta surface, illuminated by a warm yellow lamp. The environment features pastel blue walls, a wooden floor, and soft volumetric lighting. The materials display handmade imperfections, such as subtle thumbprints, minor dents, and uneven edges.
audio_design:Cheerful, warm ukulele and xylophone background music, layered with animated Foley including clay footsteps, soft thuds of interacting objects, a rolling ball, and a short, expressive character gasp. No dialogue.

continuity_requirements:Strictly maintain the lighting, color, and texture of the starting plate and terracotta surface throughout the initial camera movement. | The clay figure must maintain consistent proportions: a large round head, small body, black dot eyes, yellow knit vest, blue shorts, and red shoes. | Character movements must exhibit rigid, stiff-jointed articulation typical of stop-motion, completely avoiding fluid CGI morphing or limb stretching. | The physical volume of the red ball and blue button must remain constant when handled.

# reference_bank

## reference_bank1

reference_identifier:empty_plate_and_surface
reference_type:object
label:Starting Empty Plate
role:The visual anchor and starting point of the scene.
description:A shallow, white/light-blue tinted clay plate resting on a larger terracotta-colored clay base.
appearance_or_design:Features heavy tactile clay textures, subtle indentations, slightly uneven edges, illuminated by a warm yellow light source from the upper left.

## reference_bank2

reference_identifier:clay_figure
reference_type:character
label:Clay Figure
role:The main protagonist searching for the ball.
description:A clumsy but cute anthropomorphic clay character with exaggerated proportions.
appearance_or_design:Round head, small body, short limbs, black dot eyes, small nose, simple mouth. Wears a textured yellow knit-style clay vest, blue shorts, and red shoes. Surface has visible fingerprint textures.

## reference_bank3

reference_identifier:red_ball
reference_type:object
label:Red Ball
role:The lost object being searched for.
description:A small, perfectly spherical clay ball.
appearance_or_design:Bright red clay material with subtle matte finish and slight surface imperfections.

## reference_bank4

reference_identifier:blue_button
reference_type:object
label:Blue Button
role:A misleading object found during the search.
description:A flat, round object resembling a clothing button.
appearance_or_design:Pastel blue clay sculpted to look like a button with thread holes in the center.

## reference_bank5

reference_identifier:room_environment
reference_type:setting
label:Cozy Clay Room
role:The physical space where the action occurs.
description:A warm, miniature-style room constructed of clay.
appearance_or_design:Features textured wooden floorboards, pastel blue walls, a small bookshelf filled with colorful clay books, and a warm yellow desk lamp casting soft shadows.

# shot_timeline

## shot_timeline1

shot_identifier:shot_01_discovery

time_range_seconds:0.0 | 2.0
scene_reference_identifier:room_environment
shot_caption:The camera tilts up from the empty plate to reveal the clay figure reacting with surprise.
camera_lighting_and_composition:Starts perfectly locked on the input image's composition of the plate and warm light. The camera smoothly tilts up and slightly pulls back to reveal the figure standing by the table. Volumetric warm light remains consistent.
motion_and_physical_logic:The figure looks down at the plate. His black dot eyes widen, his clay mouth shifts into a small 'O' shape, and he rapidly brings his stubby hands to his cheeks. His upper body leans backward in a rigid, startle response, shifting his center of gravity without deforming his legs.

reference_identifiers:empty_plate_and_surface | clay_figure | room_environment

audio_event_identifiers:bgm_track | sfx_gasp

## shot_timeline2

shot_identifier:shot_02_search

time_range_seconds:2.0 | 5.0
scene_reference_identifier:room_environment
shot_caption:The camera follows the figure as he searches the room and clumsily interacts with a book.
camera_lighting_and_composition:The camera tracks backward and pans laterally, maintaining a medium shot as it follows the figure's trajectory toward the bookshelf.
motion_and_physical_logic:The figure waddles with a clumsy, side-to-side weight transfer. He crouches near the bookshelf, his joints articulating stiffly. His hand accidentally collides with a clay book, causing it to tip outward. He rapidly darts his hands forward to push the book upright, demonstrating tactile weight-bearing physics.

reference_identifiers:clay_figure | room_environment

audio_event_identifiers:bgm_track | sfx_footsteps | sfx_book_thud

## shot_timeline3

shot_identifier:shot_03_false_hope

time_range_seconds:5.0 | 7.0
scene_reference_identifier:room_environment
shot_caption:A close-up of the figure's face as he finds the blue button and looks disappointed.
camera_lighting_and_composition:The camera swiftly pushes in for a close-up on the figure's face and upper torso, focusing on his facial features and the object in his hands.
motion_and_physical_logic:Holding the blue button, his wide sculpted smile smoothly transitions downward into a frown. His clay eyelids perform a single blink, and he executes a rigid shrug by lifting his shoulders straight up and down. He places the button back down out of frame.

reference_identifiers:clay_figure | blue_button | room_environment

audio_event_identifiers:bgm_track

## shot_timeline4

shot_identifier:shot_04_found_it

time_range_seconds:7.0 | 9.0
scene_reference_identifier:room_environment
shot_caption:The camera pulls back as the figure turns, spots the rolling red ball, and excitedly picks it up.
camera_lighting_and_composition:The camera pulls back to a medium-wide shot to capture the floor space. The warm desk lamp creates long, soft shadows across the wooden texture.
motion_and_physical_logic:The figure pivots on his heel. The red ball rolls smoothly across the floorboards, obeying friction, and bumps gently against his red shoe. He raises both arms, performs a stiff-legged hop that briefly suspends him in the air, and bends rapidly at the waist to scoop up the ball.

reference_identifiers:clay_figure | red_ball | room_environment

audio_event_identifiers:bgm_track | sfx_ball_roll | sfx_hop_thud

## shot_timeline5

shot_identifier:shot_05_happy_ending

time_range_seconds:9.0 | 10.0
scene_reference_identifier:room_environment
shot_caption:The figure sits on the floor hugging the ball, smiling warmly as the camera pushes in.
camera_lighting_and_composition:A slow, stabilizing push-in toward the seated figure. The warm yellow lamp light wraps around his face, highlighting the fingerprint textures.
motion_and_physical_logic:The figure drops into a seated position on the floor, crossing his short legs. He hugs the red ball tightly to his chest. His mouth forms a wide, contented smile, and his body settles into a static, happy pose with subtle simulated breathing.

reference_identifiers:clay_figure | red_ball | room_environment

audio_event_identifiers:bgm_track

# audio_event_timeline

## audio_event_timeline1

audio_event_identifier:bgm_track
event_type:music

time_range_seconds:0.0 | 10.0
source_reference_identifier:room_environment
audio_caption:A cheerful, warm, and relaxing instrumental track featuring a ukulele and xylophone playing an upbeat, childish melody.
synchronization_note:Plays consistently throughout the video to establish a lighthearted tone.

## audio_event_timeline2

audio_event_identifier:sfx_gasp
event_type:sound effect

time_range_seconds:1.0 | 1.5
source_reference_identifier:clay_figure
audio_caption:A short, cute, and sharp intake of breath indicating surprise.
synchronization_note:Sync exactly with the figure's eyes widening and leaning back from the plate.

## audio_event_timeline3

audio_event_identifier:sfx_footsteps
event_type:sound effect

time_range_seconds:2.0 | 4.0
source_reference_identifier:clay_figure
audio_caption:Light, rhythmic pitter-patter of solid clay feet walking on hollow wooden floorboards.
synchronization_note:Sync with the figure's waddling steps as he moves from the table to the bookshelf.

## audio_event_timeline4

audio_event_identifier:sfx_book_thud
event_type:sound effect

time_range_seconds:4.2 | 4.8
source_reference_identifier:room_environment
audio_caption:A soft, muffled thud of a heavy clay object hitting another clay surface, followed by a sliding friction sound.
synchronization_note:Sync with the book tipping over and the figure's hands catching and pushing it back.

## audio_event_timeline5

audio_event_identifier:sfx_ball_roll
event_type:sound effect

time_range_seconds:7.0 | 7.5
source_reference_identifier:red_ball
audio_caption:A continuous, slightly uneven rolling sound of a heavy clay sphere moving across wood, ending with a gentle tap.
synchronization_note:Sync with the red ball entering the frame and hitting the figure's shoe.

## audio_event_timeline6

audio_event_identifier:sfx_hop_thud
event_type:sound effect

time_range_seconds:8.0 | 8.5
source_reference_identifier:clay_figure
audio_caption:A double tap of clay landing on wood, followed by a slight rustling sound.
synchronization_note:Sync with the figure's stiff-legged hop and landing.

generation_requirements:The initial frame's composition, including the empty plate and warm yellow lighting, is the absolute baseline and must not be altered; camera movement must logically originate from this exact viewpoint. | Enforce a strict 3D claymation aesthetic; surfaces must feature distinct handmade textures like thumbprints, press marks, and slight irregularities. | Motion must simulate physical stop-motion animation, incorporating precise joint articulation, cause-and-effect weight distribution, and a subtle step-by-step staccato rhythm rather than perfectly smooth CGI fluidity. | Under no circumstances should the character's limbs stretch, morph, or exhibit organic flesh-like distortion during movement. | Do not introduce photorealistic textures, sleek plastic surfaces, glowing particle effects, or any modern electronic devices into the environment.
```

<details><summary>中文译文</summary>

```text
# global_caption

core_caption:一段 10 秒的定格风格 3D 黏土动画：一个小黏土人在温馨的房间里寻找丢失的红球，最后发现它就在自己脚边，开场是一个空黏土盘子的特写。
format_and_structure:一部连续叙事短片，带动态跟拍和精确的构图调整，模仿手工定格动画那种有触感、一顿一顿的运动。
narrative_and_emotional_design:温暖、天真、轻松。情绪从突然惊讶，到笨手笨脚地寻找，再到轻微的失落，最后是开心的释然。
visual_design:起始画面确立了有触感的 3D 黏土动画美学：一个白边黏土盘子放在陶土色的台面上，由暖黄色的灯照亮。环境是粉蓝色墙壁、木地板和柔和的体积光。材质带有手工瑕疵，比如淡淡的指纹、小凹痕和不规整的边缘。
audio_design:欢快温暖的尤克里里和木琴背景音乐，叠加动画拟音，包括黏土脚步声、物体碰撞的闷响、滚球声和一声短促而生动的角色惊呼。没有对白。

continuity_requirements:在最初的镜头运动中，严格保持起始盘子和陶土台面的光线、颜色和质感。 | 黏土人必须保持一致的比例：又大又圆的头、小小的身体、黑点眼睛、黄色针织背心、蓝色短裤和红色鞋子。 | 角色动作必须表现出定格动画典型的僵硬、关节式的运动，完全避免 CGI 式的流畅变形或四肢拉伸。 | 红球和蓝纽扣在被拿起时，实体体积必须保持不变。

# reference_bank

## reference_bank1

reference_identifier:empty_plate_and_surface
reference_type:object
label:起始的空盘子
role:场景的视觉锚点和起点。
description:一个浅浅的、白色/淡蓝色调的黏土盘子，放在一块更大的陶土色黏土底座上。
appearance_or_design:厚实的黏土触感纹理，细微的凹痕，略不规整的边缘，被左上方的暖黄色光源照亮。

## reference_bank2

reference_identifier:clay_figure
reference_type:character
label:黏土人
role:寻找红球的主角。
description:一个笨拙但可爱的拟人黏土角色，比例夸张。
appearance_or_design:圆脑袋、小身体、短胳膊短腿、黑点眼睛、小鼻子、简单的嘴巴。身穿有质感的黄色针织风黏土背心、蓝色短裤和红色鞋子。表面能看到指纹纹理。

## reference_bank3

reference_identifier:red_ball
reference_type:object
label:红球
role:要找的丢失物品。
description:一个小小的、浑圆的黏土球。
appearance_or_design:亮红色黏土材质，带细微的哑光表面和轻微的表面瑕疵。

## reference_bank4

reference_identifier:blue_button
reference_type:object
label:蓝纽扣
role:寻找途中发现的干扰物。
description:一个扁平的圆形物体，像衣服纽扣。
appearance_or_design:粉蓝色黏土捏成的纽扣形状，中间有穿线孔。

## reference_bank5

reference_identifier:room_environment
reference_type:setting
label:温馨的黏土房间
role:动作发生的实体空间。
description:一个用黏土搭成的暖色微缩风房间。
appearance_or_design:有纹理的木地板、粉蓝色墙壁、一个摆满彩色黏土书的小书架，以及一盏投下柔和阴影的暖黄色台灯。

# shot_timeline

## shot_timeline1

shot_identifier:shot_01_discovery

time_range_seconds:0.0 | 2.0
scene_reference_identifier:room_environment
shot_caption:镜头从空盘子向上摇，露出吃了一惊的黏土人。
camera_lighting_and_composition:开头完全锁定在输入图像中盘子和暖光的构图上。镜头平滑上摇并稍微后拉，露出站在桌边的黏土人。体积暖光保持一致。
motion_and_physical_logic:黏土人低头看着盘子。黑点眼睛睁大，黏土嘴巴变成小小的“O”形，两只粗短的手飞快地捂到脸颊上。上半身向后一仰，做出僵硬的惊吓反应，重心移动而腿部不变形。

reference_identifiers:empty_plate_and_surface | clay_figure | room_environment

audio_event_identifiers:bgm_track | sfx_gasp

## shot_timeline2

shot_identifier:shot_02_search

time_range_seconds:2.0 | 5.0
scene_reference_identifier:room_environment
shot_caption:镜头跟着黏土人在房间里找东西，他笨手笨脚地碰到了一本书。
camera_lighting_and_composition:镜头向后移并横向摇动，跟着他走向书架的路线，保持中景。
motion_and_physical_logic:黏土人左右摇晃、笨拙地转移重心走着。他在书架旁蹲下，关节僵硬地活动。手不小心撞到一本黏土书，书向外倒。他赶紧伸手把书扶正，表现出有触感、有承重的物理效果。

reference_identifiers:clay_figure | room_environment

audio_event_identifiers:bgm_track | sfx_footsteps | sfx_book_thud

## shot_timeline3

shot_identifier:shot_03_false_hope

time_range_seconds:5.0 | 7.0
scene_reference_identifier:room_environment
shot_caption:黏土人脸部特写：他找到了蓝纽扣，一脸失望。
camera_lighting_and_composition:镜头迅速推近到黏土人的脸和上半身特写，聚焦在他的表情和手里的东西上。
motion_and_physical_logic:他拿着蓝纽扣，原本咧开的黏土笑容平滑地垮成了撇嘴。黏土眼皮眨了一下，然后僵硬地耸肩，肩膀直上直下地抬起又放下。他把纽扣放回画面外。

reference_identifiers:clay_figure | blue_button | room_environment

audio_event_identifiers:bgm_track

## shot_timeline4

shot_identifier:shot_04_found_it

time_range_seconds:7.0 | 9.0
scene_reference_identifier:room_environment
shot_caption:镜头后拉，黏土人转过身，发现滚过来的红球，兴奋地捡了起来。
camera_lighting_and_composition:镜头后拉到中全景，把地面空间收进画面。暖色台灯在木纹上投下长长的柔和阴影。
motion_and_physical_logic:黏土人以脚跟为轴转身。红球在地板上顺畅地滚来，符合摩擦力规律，轻轻撞上他的红鞋。他举起双臂，腿绷直地蹦了一下，短暂离地，然后迅速弯腰把球捞起来。

reference_identifiers:clay_figure | red_ball | room_environment

audio_event_identifiers:bgm_track | sfx_ball_roll | sfx_hop_thud

## shot_timeline5

shot_identifier:shot_05_happy_ending

time_range_seconds:9.0 | 10.0
scene_reference_identifier:room_environment
shot_caption:黏土人坐在地板上抱着球，温暖地笑着，镜头推近。
camera_lighting_and_composition:缓慢、稳定地向坐着的黏土人推近。暖黄色灯光包裹着他的脸，突出指纹纹理。
motion_and_physical_logic:黏土人一屁股坐到地板上，盘起短腿。他把红球紧紧抱在胸前。嘴巴咧成一个大大的满足笑容，身体定格成安静开心的姿势，带着细微的模拟呼吸。

reference_identifiers:clay_figure | red_ball | room_environment

audio_event_identifiers:bgm_track

# audio_event_timeline

## audio_event_timeline1

audio_event_identifier:bgm_track
event_type:music

time_range_seconds:0.0 | 10.0
source_reference_identifier:room_environment
audio_caption:一段欢快、温暖、放松的纯音乐，尤克里里和木琴演奏轻快童趣的旋律。
synchronization_note:全片持续播放，奠定轻松的基调。

## audio_event_timeline2

audio_event_identifier:sfx_gasp
event_type:sound effect

time_range_seconds:1.0 | 1.5
source_reference_identifier:clay_figure
audio_caption:一声短促、可爱、清脆的吸气，表示惊讶。
synchronization_note:精确对上黏土人睁大眼睛、从盘子前后仰的时刻。

## audio_event_timeline3

audio_event_identifier:sfx_footsteps
event_type:sound effect

time_range_seconds:2.0 | 4.0
source_reference_identifier:clay_figure
audio_caption:实心黏土脚走在空心木地板上，轻快有节奏的啪嗒声。
synchronization_note:与黏土人从桌边摇摇摆摆走向书架的步伐同步。

## audio_event_timeline4

audio_event_identifier:sfx_book_thud
event_type:sound effect

time_range_seconds:4.2 | 4.8
source_reference_identifier:room_environment
audio_caption:沉甸甸的黏土物体撞上另一块黏土表面的轻闷响，随后是滑动摩擦声。
synchronization_note:与书倒下、黏土人双手接住并推回同步。

## audio_event_timeline5

audio_event_identifier:sfx_ball_roll
event_type:sound effect

time_range_seconds:7.0 | 7.5
source_reference_identifier:red_ball
audio_caption:沉甸甸的黏土球滚过木地板，连续而略不均匀的滚动声，以一声轻碰结束。
synchronization_note:与红球进入画面、撞上黏土人的鞋同步。

## audio_event_timeline6

audio_event_identifier:sfx_hop_thud
event_type:sound effect

time_range_seconds:8.0 | 8.5
source_reference_identifier:clay_figure
audio_caption:黏土落在木头上的两下轻响，随后是细微的摩擦声。
synchronization_note:与黏土人绷腿跳起和落地同步。

generation_requirements:起始帧的构图（包括空盘子和暖黄色灯光）是绝对基准，不得改动；镜头运动必须从这个确切视角合理地起步。 | 执行严格的 3D 黏土动画美学；表面必须有清晰的手工质感，比如指纹、按压痕和轻微的不规整。 | 运动必须模拟实体定格动画，包含精确的关节活动、有因果关系的重量分配，以及细微的一步一顿的节奏，而不是完美流畅的 CGI 动感。 | 任何情况下，角色的四肢在运动中都不得拉伸、变形或出现有机血肉式的扭曲。 | 不要在环境里引入照片级写实质感、光滑的塑料表面、发光粒子特效或任何现代电子设备。
```

</details>

<sub>[MAGI-2 preview sample prompts](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/assets/sample_001.txt) · [Apache-2.0](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/LICENSE) · 每条提示词就是一个完整的示例文件，原样复制。</sub>

### 咖啡师放下杯子说一句话

JSON 写法：固定不变的和随时间变化的分开写，动作、运镜、台词都带时间码。

```text
{
  "global_layer": {
    "context": "A single continuous take inside a small corner cafe on a rainy afternoon.",
    "description": "A barista lowers a cup onto a saucer and speaks one line to the customer while the camera pushes in.",
    "aesthetics": {
      "style": "naturalistic documentary cinematography",
      "contrast": "low to moderate with open shadow detail",
      "saturation": "restrained true-to-life saturation",
      "color_scheme": "warm amber interior against cool grey window light",
      "mood_atmosphere": "calm and unhurried"
    },
    "audio_baseline": {
      "ambience": "steady rain against glass, low espresso machine hum, occasional cup clatter",
      "dialogue": {
        "language": "English",
        "speaker_tags": ["<subject 1>"]
      }
    },
    "objects_static": [
      {
        "object_id": "<object 1>",
        "description": "a white ceramic cup resting on a matching saucer",
        "shape_and_color": "rounded white cup holding a pale crema surface",
        "texture": "smooth glazed ceramic",
        "relative_size": "small, about one third the width of the barista's hand",
        "position": "on the wooden counter in the lower right third of frame",
        "orientation": "handle turned toward the customer"
      }
    ],
    "video_metadata": {
      "duration": 10.0,
      "aspect_ratio": "16:9"
    },
    "lighting_baseline": {
      "conditions": "soft overcast daylight through a large window with warm pendant fill",
      "direction": "key from the window at camera left, warm fill from overhead pendants",
      "shadows": "soft edged with retained detail",
      "source_consistency": "window and pendant sources hold the same intensity and color for the full clip"
    },
    "environment_baseline": {
      "background_setting": "a small cafe interior with a wooden counter, shelves of stacked cups, and a rain streaked window behind"
    },
    "alive_subjects_static": [
      {
        "subject_id": "<subject 1>",
        "description": "a barista working behind the counter",
        "position": "behind the counter at frame center",
        "orientation": "facing camera, angled slightly to frame right",
        "visual_attributes": {
          "gender": "female",
          "ethnicity": "East Asian",
          "age_group": "late twenties",
          "facial_features": "round face, dark eyes, hair tied back in a low bun",
          "clothing": "dark green apron over a white shirt with rolled sleeves",
          "appearance_details": "a thin silver ring on the right hand"
        }
      }
    ],
    "camera_cinematography": {
      "overall_camera_style": "single continuous slow push-in on a stabilized head",
      "default_depth_of_field": "shallow, the barista sharp and the shelves softly separated",
      "lens_focal_length": "50mm"
    }
  },
  "dynamic_layer": {
    "timeline_segments": [
      {
        "segment_basic_info": {
          "timestamp_range": "00:00.0-00:05.0",
          "segment_description": "The barista lowers the cup onto the saucer with both hands and releases it, and the camera begins a slow push-in.",
          "active_background": "rain runs down the window behind her in continuous vertical streaks",
          "camera_delta": {
            "focus": "held on the barista's hands and face",
            "camera_position": "chest height, one meter back from the counter edge",
            "composition": "medium shot, barista at center, cup in the lower right third",
            "camera_movement": {
              "type": "push-in",
              "direction": "forward along the lens axis",
              "intensity": "slow and even"
            }
          }
        },
        "objects": [
          {
            "object_id": "<object 1>",
            "timestamp": "00:00.0-00:05.0",
            "number_of_objects": 1,
            "dynamic_state": {
              "state_change": "the cup travels from her hands down onto the saucer and comes to rest level and full",
              "motion_detail": "a short controlled descent that settles without a wobble, the crema surface swaying once and flattening"
            },
            "spatial_position": {
              "location": "on the counter in the lower right third",
              "relative_size": "small",
              "orientation": "handle turned toward the customer"
            }
          }
        ],
        "alive_subjects": [
          {
            "subject_id": "<subject 1>",
            "timestamp": "00:00.0-00:05.0",
            "number_of_subjects": 1,
            "spatial_position": {
              "location": "behind the counter at frame center",
              "relative_size": "upper body fills the central third",
              "orientation": "facing camera, shoulders square to the counter"
            },
            "action": {
              "primary_action": "setting the cup down and releasing it",
              "body_configuration": "both elbows tucked close, forearms lowering together, spine upright",
              "motion_detail": "fingers open away from the cup one at a time, hands withdraw to the counter edge and rest there",
              "interaction": "both hands hold the saucer rim, then leave it fully supported on the counter",
              "facial_expression": "eyes down on the cup, mouth relaxed"
            }
          }
        ],
        "text_render": [],
        "causal_events": [
          {
            "event_id": "event 1",
            "timestamp_range": "00:02.4-00:04.0",
            "trigger": "the barista releases the saucer",
            "effect_outcome": "the cup stays level on the counter and a thin ribbon of steam rises straight from the surface",
            "physics": "the saucer takes the full weight of the cup and the liquid surface returns to level"
          }
        ],
        "audio": {
          "dialogue_lines": [],
          "ambience_deltas": [
            {
              "timestamp_range": "00:00.0-00:05.0",
              "ambience": "rain and machine hum hold steady under a soft ceramic contact at the moment of placement"
            }
          ],
          "special_audio_events": [
            {
              "timestamp": "00:02.4",
              "sound_description": "a short soft ceramic tap as the cup meets the saucer",
              "visual_sync": "matches the frame where the cup base settles"
            }
          ]
        }
      },
      {
        "segment_basic_info": {
          "timestamp_range": "00:05.0-00:10.0",
          "segment_description": "The barista lifts her gaze to the customer, speaks one line, and holds a small closing smile as the push-in settles.",
          "active_background": "rain continues down the window at the same rate",
          "camera_delta": {
            "focus": "shifts from the cup to the barista's eyes and holds",
            "camera_position": "chest height, now half a meter from the counter edge",
            "composition": "medium close-up, barista at center, cup still visible in the lower right corner",
            "camera_movement": {
              "type": "push-in",
              "direction": "forward along the lens axis, decelerating to a stop",
              "intensity": "slowing to rest by the final second"
            }
          }
        },
        "objects": [
          {
            "object_id": "<object 1>",
            "timestamp": "00:05.0-00:10.0",
            "number_of_objects": 1,
            "dynamic_state": {
              "state_change": "the cup remains at rest on the saucer, still full",
              "motion_detail": "only the steam moves, drifting upward and thinning"
            },
            "spatial_position": {
              "location": "on the counter in the lower right corner",
              "relative_size": "small",
              "orientation": "handle turned toward the customer"
            }
          }
        ],
        "alive_subjects": [
          {
            "subject_id": "<subject 1>",
            "timestamp": "00:05.0-00:10.0",
            "number_of_subjects": 1,
            "spatial_position": {
              "location": "behind the counter at frame center",
              "relative_size": "head and shoulders fill the central half",
              "orientation": "facing camera directly"
            },
            "action": {
              "primary_action": "looking up and speaking one line, then holding still",
              "body_configuration": "chin lifts, shoulders stay level, hands rest on the counter edge",
              "motion_detail": "gaze rises to camera, lips articulate the line, then the mouth closes into a small smile that holds",
              "interaction": "addresses the customer standing at the counter off camera",
              "facial_expression": "attentive, warming into a brief smile"
            }
          }
        ],
        "text_render": [],
        "causal_events": [],
        "audio": {
          "dialogue_lines": [
            {
              "timestamp": "00:05.6-00:07.4",
              "speaker": "<subject 1>",
              "text": "Careful, it's still very hot.",
              "delivery": "warm and low, unhurried, close to the microphone"
            }
          ],
          "ambience_deltas": [
            {
              "timestamp_range": "00:07.4-00:10.0",
              "ambience": "the machine hum drops away and the rain remains alone under the final hold"
            }
          ],
          "special_audio_events": []
        }
      }
    ]
  }
}
```

<details><summary>中文译文</summary>

```text
{
  "global_layer": {
    "context": "雨天下午，一家小咖啡馆角落里的一个连续长镜头。",
    "description": "一位咖啡师把杯子放到杯碟上，对顾客说一句话，同时镜头向前推近。",
    "aesthetics": {
      "style": "自然主义纪实摄影",
      "contrast": "低到中等反差，暗部细节通透",
      "saturation": "克制、忠实于现实的饱和度",
      "color_scheme": "温暖的琥珀色室内对比冷灰色的窗光",
      "mood_atmosphere": "平静、从容"
    },
    "audio_baseline": {
      "ambience": "雨点持续敲打玻璃，意式咖啡机低沉的嗡鸣，偶尔的杯子碰撞声",
      "dialogue": {
        "language": "英语",
        "speaker_tags": ["<subject 1>"]
      }
    },
    "objects_static": [
      {
        "object_id": "<object 1>",
        "description": "放在配套杯碟上的白色陶瓷杯",
        "shape_and_color": "圆润的白色杯子，盛着浅色油脂层（crema）",
        "texture": "光滑的上釉陶瓷",
        "relative_size": "小，大约是咖啡师手掌宽度的三分之一",
        "position": "画面右下三分之一处的木质吧台上",
        "orientation": "杯柄朝向顾客"
      }
    ],
    "video_metadata": {
      "duration": 10.0,
      "aspect_ratio": "16:9"
    },
    "lighting_baseline": {
      "conditions": "从大窗户透进来的柔和阴天光，加暖色吊灯补光",
      "direction": "主光来自画面左侧的窗户，暖色补光来自头顶吊灯",
      "shadows": "边缘柔和，保留细节",
      "source_consistency": "窗光和吊灯光源整段保持相同的强度和颜色"
    },
    "environment_baseline": {
      "background_setting": "小咖啡馆内部：木质吧台、摞着杯子的层架，后面是一扇挂着雨痕的窗户"
    },
    "alive_subjects_static": [
      {
        "subject_id": "<subject 1>",
        "description": "在吧台后面工作的咖啡师",
        "position": "画面中央的吧台后面",
        "orientation": "面向镜头，身体略向画面右侧偏",
        "visual_attributes": {
          "gender": "女性",
          "ethnicity": "东亚人",
          "age_group": "二十七八岁",
          "facial_features": "圆脸，深色眼睛，头发在脑后扎成低发髻",
          "clothing": "白衬衫（袖子挽起）外系深绿色围裙",
          "appearance_details": "右手戴一枚细银戒指"
        }
      }
    ],
    "camera_cinematography": {
      "overall_camera_style": "稳定云台上的单一连续缓慢推近",
      "default_depth_of_field": "浅景深，咖啡师清晰，层架柔和虚化分离",
      "lens_focal_length": "50mm"
    }
  },
  "dynamic_layer": {
    "timeline_segments": [
      {
        "segment_basic_info": {
          "timestamp_range": "00:00.0-00:05.0",
          "segment_description": "咖啡师双手把杯子放到杯碟上并松开，镜头开始缓慢推近。",
          "active_background": "雨水在她身后的窗户上连续成竖条往下淌",
          "camera_delta": {
            "focus": "保持对焦在咖啡师的手和脸上",
            "camera_position": "胸口高度，距吧台边缘一米",
            "composition": "中景，咖啡师居中，杯子在右下三分之一处",
            "camera_movement": {
              "type": "推近",
              "direction": "沿镜头光轴向前",
              "intensity": "缓慢而均匀"
            }
          }
        },
        "objects": [
          {
            "object_id": "<object 1>",
            "timestamp": "00:00.0-00:05.0",
            "number_of_objects": 1,
            "dynamic_state": {
              "state_change": "杯子从她手中落到杯碟上，平稳、满杯地停住",
              "motion_detail": "短促而克制地下落，落稳时不晃动，油脂层荡一下后归于平整"
            },
            "spatial_position": {
              "location": "吧台右下三分之一处",
              "relative_size": "小",
              "orientation": "杯柄朝向顾客"
            }
          }
        ],
        "alive_subjects": [
          {
            "subject_id": "<subject 1>",
            "timestamp": "00:00.0-00:05.0",
            "number_of_subjects": 1,
            "spatial_position": {
              "location": "画面中央的吧台后面",
              "relative_size": "上半身占据中间三分之一",
              "orientation": "面向镜头，肩膀与吧台平行"
            },
            "action": {
              "primary_action": "放下杯子并松手",
              "body_configuration": "两肘收拢贴近身体，前臂一起下放，脊背挺直",
              "motion_detail": "手指一根根从杯子上松开，双手收回到吧台边缘停住",
              "interaction": "双手握住杯碟边沿，然后松开，让它完全稳放在吧台上",
              "facial_expression": "眼睛看着杯子，嘴角放松"
            }
          }
        ],
        "text_render": [],
        "causal_events": [
          {
            "event_id": "event 1",
            "timestamp_range": "00:02.4-00:04.0",
            "trigger": "咖啡师松开杯碟",
            "effect_outcome": "杯子在吧台上保持水平，一缕细细的热气从表面笔直升起",
            "physics": "杯碟承住杯子的全部重量，液面回到水平"
          }
        ],
        "audio": {
          "dialogue_lines": [],
          "ambience_deltas": [
            {
              "timestamp_range": "00:00.0-00:05.0",
              "ambience": "雨声和机器嗡鸣保持平稳，放杯瞬间底下有一声轻轻的陶瓷触碰"
            }
          ],
          "special_audio_events": [
            {
              "timestamp": "00:02.4",
              "sound_description": "杯子碰到杯碟时一声短促轻柔的陶瓷轻响",
              "visual_sync": "对上杯底落稳的那一帧"
            }
          ]
        }
      },
      {
        "segment_basic_info": {
          "timestamp_range": "00:05.0-00:10.0",
          "segment_description": "咖啡师抬眼看向顾客，说一句话，推镜停稳时保持一个浅浅的收尾微笑。",
          "active_background": "雨水以同样的速度继续顺着窗户往下流",
          "camera_delta": {
            "focus": "焦点从杯子移到咖啡师的眼睛并保持",
            "camera_position": "胸口高度，现在距吧台边缘半米",
            "composition": "中近景，咖啡师居中，杯子仍在右下角可见",
            "camera_movement": {
              "type": "推近",
              "direction": "沿镜头光轴向前，逐渐减速到停止",
              "intensity": "到最后一秒慢慢停住"
            }
          }
        },
        "objects": [
          {
            "object_id": "<object 1>",
            "timestamp": "00:05.0-00:10.0",
            "number_of_objects": 1,
            "dynamic_state": {
              "state_change": "杯子在杯碟上保持不动，依然是满的",
              "motion_detail": "只有热气在动，向上飘散变淡"
            },
            "spatial_position": {
              "location": "吧台右下角",
              "relative_size": "小",
              "orientation": "杯柄朝向顾客"
            }
          }
        ],
        "alive_subjects": [
          {
            "subject_id": "<subject 1>",
            "timestamp": "00:05.0-00:10.0",
            "number_of_subjects": 1,
            "spatial_position": {
              "location": "画面中央的吧台后面",
              "relative_size": "头和肩膀占据中间一半画面",
              "orientation": "正面对着镜头"
            },
            "action": {
              "primary_action": "抬头说一句话，然后静止",
              "body_configuration": "下巴抬起，肩膀保持水平，手搭在吧台边缘",
              "motion_detail": "视线抬向镜头，嘴唇清楚地说出台词，然后嘴巴合成一个浅浅的微笑并保持",
              "interaction": "对着画面外站在吧台前的顾客说话",
              "facial_expression": "专注，逐渐暖成一个短暂的微笑"
            }
          }
        ],
        "text_render": [],
        "causal_events": [],
        "audio": {
          "dialogue_lines": [
            {
              "timestamp": "00:05.6-00:07.4",
              "speaker": "<subject 1>",
              "text": "Careful, it's still very hot.（小心，还很烫。）",
              "delivery": "温和低声、不急不缓，贴近麦克风"
            }
          ],
          "ambience_deltas": [
            {
              "timestamp_range": "00:07.4-00:10.0",
              "ambience": "机器嗡鸣退去，最后的定格里只剩雨声"
            }
          ],
          "special_audio_events": []
        }
      }
    ]
  }
}
```

</details>

<sub>[MAGI-2 preview sample prompts](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/assets/sample_enhanced_t2v.json) · [Apache-2.0](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/LICENSE) · 每条提示词就是一个完整的示例文件，原样复制。</sub>

## 社区案例（13）

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/MiraMusic_AI/status/2126907369246642185"><img src="https://pbs.twimg.com/amplify_video_thumb/2126906942442676224/img/DKLlvefApxdPGZbX?format=webp&amp;name=small" alt="夜城高处开场的电影感动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=miramusic_ai-642185&amp;lang=zh">夜城高处开场的电影感动画</a></b><br><sub>MAGI 2 · @MiraMusic_AI · 🔖 158</sub><br>两分多钟的动画开场：少女先站在高处俯瞰夜城，随后在有大鱼缸的房间里打电话谈一单送货委托。约三小时做完，Niji8 出图、MAGI-2 生成视频、Suno 配乐，用 Three.js 和 Blender 做预演、Atlas 稳定背景，花费约 3000 日元。</td><td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=HzD6VKU6dCs"><img src="https://i.ytimg.com/vi/HzD6VKU6dCs/maxresdefault.jpg" alt="撞了900次的假人，没人看时才动" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-hzd6vku6dcs&amp;lang=zh">撞了900次的假人，没人看时才动</a></b><br><sub>MAGI 2 · @Second Take Studio</sub><br>一个被撞毁又修好900次的碰撞测试假人，只在没人看的时候才会动，直到新假人到来。视频由MAGI-2生成，静帧来自多个图像模型，配音音效用ElevenLabs，歌曲用Suno。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/AiNamanari33743/status/2127776478335299608"><img src="https://pbs.twimg.com/amplify_video_thumb/2127775824090894337/img/euan5qD131RkBAJA?format=webp&amp;name=small" alt="把动画少女合成进 3D 夕阳电车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ainamanari33743-299608&amp;lang=zh">把动画少女合成进 3D 夕阳电车</a></b><br><sub>MAGI 2 · @AiNamanari33743 · 🔖 73</sub><br>夕阳下，少女穿过通勤电车车厢；镜头切到车外，列车在高架线上飞驰；随后她站在车门边回头望来。车厢用 Gemini 4 Neon 通过 Blender MCP 建模，再把 MAGI-2 生成的动画融进去。</td><td width="50%" valign="top"><a href="https://x.com/oggii_0/status/2125791629982437711"><img src="https://pbs.twimg.com/amplify_video_thumb/2125791576421269504/img/dH8RXyOWVysRpVZx?format=webp&amp;name=small" alt="雨夜和风怪谈：盲剑客与红伞少女" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=oggii_0-437711&amp;lang=zh">雨夜和风怪谈：盲剑客与红伞少女</a></b><br><sub>MAGI 2 · @oggii_0 · 🔖 40 · <a href="https://x.com/oggii_0/status/2125791629982437711">提示词 ↗</a></sub><br>雨夜的日式村落里，撑红伞的少女、长着枯枝般肢体的黑影和盲眼剑客先后登场，15秒二维手绘动画还带反转结尾。帖子里给了完整提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/gillesguerraz/status/2126620061158834414"><img src="https://pbs.twimg.com/amplify_video_thumb/2126619777787424768/img/_oh8mFBPHf4Uigug?format=webp&amp;name=small" alt="圣诞老人做心理咨询，一镜到底破防" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gillesguerraz-834414&amp;lang=zh">圣诞老人做心理咨询，一镜到底破防</a></b><br><sub>MAGI 2 · @gillesguerraz · 🔖 23 · <a href="https://x.com/gillesguerraz/status/2126620061158834414">提示词 ↗</a></sub><br>白胡子圣诞老人坐在心理诊室里，聊到礼物没拆就进了垃圾桶，情绪一点点垮掉，全程固定特写。作者把同一份按秒写的表演提示词分别交给 MAGI-2 和 Seedance 2.5，觉得前者演得更好。</td><td width="50%" valign="top"><a href="https://x.com/Ciri_ai/status/2125795679201304780"><img src="https://pbs.twimg.com/amplify_video_thumb/2125795597865406464/img/URNAdtAMQymfKsJQ?format=webp&amp;name=small" alt="雨中巴黎女子淡定化解街头小意外" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ciri_ai-304780&amp;lang=zh">雨中巴黎女子淡定化解街头小意外</a></b><br><sub>MAGI 2 · @Ciri_ai · 🔖 63</sub><br>穿黑色长大衣的女子端着咖啡走在巴黎雨中，不慌不忙地把一个个街头小状况摆平。用 Higgsfield 上的 MAGI-2 按角色设定图和详细提示生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=RVFfVqMv_nc"><img src="https://i.ytimg.com/vi/RVFfVqMv_nc/maxresdefault.jpg" alt="话痨浣熊和臭脸小豹的丛林冒险" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-rvffvqmv_nc&amp;lang=zh">话痨浣熊和臭脸小豹的丛林冒险</a></b><br><sub>MAGI 2 · @MSGF FILMS</sub><br>三分钟的3D动画短片：话多的浣熊和闷闷不乐的小美洲豹要赶在天亮前穿过丛林。画面用Higgsfield上的MAGI-2生成，图片、配音和音乐也在同一平台完成。</td><td width="50%" valign="top"><a href="https://x.com/caravfxaigc/status/2125872332745134469"><img src="https://pbs.twimg.com/amplify_video_thumb/2125869767735279616/img/mOjaG4qP8otu6lpD?format=webp&amp;name=small" alt="同一套电影分镜，四款模型横评" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=caravfxaigc-134469&amp;lang=zh">同一套电影分镜，四款模型横评</a></b><br><sub>Seedance 2.5 · @caravfxaigc · 🔖 51 · <a href="https://x.com/caravfxaigc/status/2125874889987096639">提示词 ↗</a></sub><br>作者拿 PJ Accetturo 公开的 30 秒分镜提示词和参考图，分别在 Seedance 2.5、Wan 3、Seedance 2.5 Flash、MAGI-2 上复跑并附点评，还放了原版当对照。30 秒的 API 价格从约 15.3 美元到 2.4 美元不等。</td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/tsukuyomi2021/status/2125787327113105863"><img src="https://pbs.twimg.com/amplify_video_thumb/2125787247442296832/img/ssnfnwJzuk_FjPcA?format=webp&amp;name=small" alt="Q版单板滑雪手30秒一次成片" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tsukuyomi2021-105863&amp;lang=zh">Q版单板滑雪手30秒一次成片</a></b><br><sub>MAGI 2 · @tsukuyomi2021 · 🔖 8</sub><br>从大眼睛特写切到雪山上的腾空和刻滑，Q版滑雪手形象前后一致。作者没画分镜，只靠一段长提示词一次生成约30秒，提示词里只要音效，配乐后期用Suno补上。</td><td width="50%"></td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Ciri_ai/status/2125844812167569730"><img src="https://pbs.twimg.com/amplify_video_thumb/2125844410609131520/img/XBRo93sGpqWsy7ab?format=webp&amp;name=small" alt="雪天手持家庭录像，边走边唠" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ciri_ai-569730&amp;lang=zh">雪天手持家庭录像，边走边唠</a></b><br><sub>MAGI 2 · @Ciri_ai · 🔖 63 · <a href="https://x.com/Ciri_ai/status/2125844812167569730">提示词 ↗</a></sub><br>戴红色毛线帽的年轻女孩端着热饮走在积雪的街上，跟拿镜头的人说笑，后来在栅栏柱上发现一只不知谁落下的红手套。用 Higgsfield 上的 MAGI-2 按带台词的 30 秒提示词生成。</td><td width="50%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ICO_AIvideo/status/2129007964480819435"><img src="https://pbs.twimg.com/amplify_video_thumb/2129005075448332288/img/QrB3i8qi82_zNZ7O?format=webp&amp;name=small" alt="动画少年自己讲解这段怎么做的" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ico_aivideo-819435&amp;lang=zh">动画少年自己讲解这段怎么做的</a></b><br><sub>MAGI 2 · @ICO_AIvideo · 🔖 1.2k</sub><br>让机器人修理铺测试片段里的少年出镜讲制作过程：把参考图和台词交给 MAGI-2 生成，再用 Seed Audio 1.5 重做配音和音效，这次还顺带试了 ElevenLabs。</td><td width="50%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=cuH4DU_isXM"><img src="https://i.ytimg.com/vi/cuH4DU_isXM/maxresdefault.jpg" alt="Blender白模变身一镜到底动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-cuh4du_isxm&amp;lang=zh">Blender白模变身一镜到底动画</a></b><br><sub>MAGI 2 · @Aillusory</sub><br>作者把几个圆柱、盒子搭出的简陋Blender白模，用MAGI-2变成一段12秒不切镜的动画集市场景，还把白模、按颜色标注的参考图和成片放在一起展示。</td><td width="50%" valign="top"><a href="https://x.com/GeekCatX/status/2126273955061538886"><img src="https://pbs.twimg.com/amplify_video_thumb/2126273811813457920/img/Jv-pIg3upIn-FtKp?format=webp&amp;name=small" alt="白模表演视频换成真人女生" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=geekcatx-538886&amp;lang=zh">白模表演视频换成真人女生</a></b><br><sub>MAGI 2 · @GeekCatX · 🔖 201</sub><br>三栏对比：绿幕前的白模做表情和手势，旁边是 Seedance 2.5 和 MAGI-2 把同一段表演换成粉衣女生的结果。动作表情都跟得上，作者认为 MAGI-2 的脸部一致性稍好。</td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
