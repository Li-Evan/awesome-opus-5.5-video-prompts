# 提示词手法

[← 返回首页](../../README.zh-CN.md) · [English](../../guide/prompting.md) · **简体中文**

跨模型通用的写法，本库整理。各模型专有的语法看各自的模型页。

## 一个镜头，一句话讲清要什么

几秒钟的片段只装得下一个动作、一个运镜。像交代摄影师那样写：谁、在干什么、在哪、镜头怎么看、听到什么。塞两个动作，模型通常只做一个。

```text
[景别+角度]，[主体，带两三个具体细节] 正在 [一个动作]，地点 [场景、时间]。
运镜：[一个]。光线：[光源、质感]。画风：[胶片/风格]。声音：[环境声、音效、台词]。
```

## 景别

| 术语 | 画面里有什么 | 用在 |
|---|---|---|
| 大远景 | 环境为主，人很小 | 交代规模、孤独感、开场 |
| 全景 | 全身加环境 | 动作和走位 |
| 中景 | 腰以上 | 对话、口播 |
| 特写 | 脸或物体占满画面 | 情绪、产品细节 |
| 微距 | 纹理细节 | 食物、材质、解压 |
| 过肩 | 越过一人看另一人 | 对话 |

## 运镜

只点一个运镜，并给它速度。「镜头缓慢推近」是指令，「电影感运镜」只是愿望。

| 这样写 | 画面效果 | 什么时候用 |
|---|---|---|
| 缓慢推近 slow dolly in | 镜头走向主体 | 紧张、顿悟 |
| 拉远揭示 pull back reveal | 从局部拉到全景 | 揭晓、结尾 |
| 环绕 orbit | 绕主体转一圈 | 产品、高光时刻 |
| 跟拍 tracking shot | 跟着主体移动 | 走、跑、车 |
| 升镜 crane up | 从平视升到俯视 | 气势、告别 |
| 手持 handheld | 轻微自然晃动 | 纪实、UGC 真实感 |
| 穿越机 FPV | 高速穿过缝隙 | 旅行、动作、一镜到底 |
| 甩镜 whip pan | 快速横摇带模糊 | 节拍转场 |
| 希区柯克变焦 dolly zoom | 主体不动、背景拉伸 | 眩晕、震惊 |
| 固定机位 locked-off | 镜头不动 | 让动作说话；文字和人脸最稳 |

## 光线与色彩

| 这样写 | 感觉 |
|---|---|
| 黄金时刻，长影子 | 温暖、怀旧 |
| 阴天柔光 | 平静、真实、纪实 |
| 硬侧光，深阴影 | 黑色电影、戏剧张力 |
| 霓虹实景光，湿地反光 | 夜城、赛博 |
| 烛光摇曳 | 亲密、古典 |
| 青橙调色 | 商业大片 |
| 16mm 胶片、颗粒、光晕 | 复古电影 |

## 声音与台词

带原生声音的模型会照着声音描述做。台词写原话，点名谁说、用什么语气，长度要塞得进时长（大约每秒两三个英文词、三四个汉字）。环境声和音效分开列；不要配乐或字幕就直说。

```text
咖啡师抬头，带着笑意轻声说：“你今天又来早了。”
声音：咖啡机蒸汽声、窗外细雨。不要配乐，不要字幕。
```

## 让人物和产品前后一致

模型支持参考图就给图。纯文字时，每个镜头重复同一句身份描述（年龄、发型、衣服、一个特别细节），同一个东西始终用同一个词。

## 翻车了怎么改

| 症状 | 改法 |
|---|---|
| 所有事同时发生 | 只留一个动作，其余拆到下一个镜头 |
| 镜头不听话 | 只写一个运镜加速度，放在提示词前面 |
| 手、文字、Logo 崩坏 | 放大、让它静止；文字后期加 |
| 像素材库画面 | 加具体地点、时间、焦段和一个不完美细节 |
| 人物换脸 | 用参考图或首帧输入 |
| 台词错乱 | 缩短台词、加引号、点名说话人 |

## 各模型要点

- **[可灵](../models/kling.md)**: 先用一句话写清谁在哪做什么，再只补会改变画面的细节。
- **[Seedance](../models/seedance.md)**: 给每个素材分好工，再用整秒时间段写分镜。
- **[Muse Video](../models/muse-video.md)**: 一条约 10 秒只讲一件事；每个素材打 @ 标签并说明用途。
- **[Gemini Omni](../models/gemini-omni.md)**: 不想被切镜头，就写 single continuous shot, no scene cuts。
- **[Veo](../models/veo.md)**: 先写镜头，台词加引号，音效和环境声单独标出。
- **[万相](../models/wan.md)**: 先说清每个素材干什么用，再按时间段写带声音的分镜。
- **[海螺（MiniMax H3）](../models/hailuo.md)**: 写清谁做什么、镜头怎么动、能听到什么。
- **[PixVerse](../models/pixverse.md)**: 先写哪些全程不变，再写每个时间段发生什么。
- **[Vidu](../models/vidu.md)**: 按主体、场景、画风写，再用“大动态”“小动态”控制幅度。
- **[HappyHorse](../models/happyhorse.md)**: 用参考图时写 [Image 1]、[Image 2]，并说清每张图里是什么。
- **[Runway](../models/runway.md)**: 先写景别和运镜，再写谁、做什么、在哪。
- **[Grok Imagine](../models/grok-imagine.md)**: 文生视频写清运镜、光线和声音；图生视频写接下来发生什么。
- **[FLUX Video](../models/flux-video.md)**: 给每个参考分工，如“image 1 是那个女人，image 2 是海岸”。
- **[Luma Ray](../models/luma-ray.md)**: 改实拍时直接描述成片的样子，别下修改指令。
- **[Pika](../models/pika.md)**: 按镜头逐段写，环境声和配乐各单独写一行。
- **[Midjourney 视频](../models/midjourney-video.md)**: 只写怎么动，再选 --motion low 或 --motion high。
- **[Higgsfield Cinema Studio](../models/higgsfield.md)**: 画面风格在面板里选，提示词只写场景。
- **[Adobe Firefly 视频](../models/firefly.md)**: 按景别、人物、动作、地点、画风的顺序写。
- **[BACH](../models/bach.md)**: 写清发生什么、镜头怎么动；每个 @ 素材都说明用途。
- **[Utopai X](../models/utopai.md)**: 一段只做一件事：写清什么在变、镜头怎么动。
- **[Agnes Video](../models/agnes.md)**: 按主体、动作、镜头、风格、声音、不变项的顺序写。
- **[HiDream-O1-Video](../models/hidream-video.md)**: 手头有什么素材就选什么模式：纯文字、首帧、首尾帧或参考。
- **[P-Video](../models/p-video.md)**: 依次写主体、动作、地点、镜头、风格，最后用 Audio: 写声音。
- **[Boreal](../models/boreal.md)**: 写清主体、动作、镜头、声音；素材叫 Image 1、Video 1。
- **[Vivix W](../models/vivix.md)**: 先写谁、发生什么、怎么收尾，再写镜头和声音。
- **[SkyReels](../models/skyreels.md)**: 参考素材打上 @image1、@video1 标签，提示词里照着写。
- **[百度蒸汽机](../models/musesteamer.md)**: 用外形点明主体，写一个动作和运动幅度，最后写运镜。
- **[LTX](../models/ltx.md)**: 按事情发生的顺序写成一段话，声音也一起写进去。
- **[混元视频](../models/hunyuan.md)**: 先写主体、动作和场景，再补景别、运镜、光线和风格。
- **[MAGI](../models/magi.md)**: 先说谁、在哪、发生什么变化，再说镜头、节奏和声音；长视频按时间分镜。
- **[CogVideoX](../models/cogvideox.md)**: 开源版用英文写一段详细描述；图生视频只写画面怎么动。
- **[Open-Sora](../models/open-sora.md)**: 用一段细节丰富的话写一个场景；想更稳，就从一张图开始。
- **[Step-Video](../models/step-video.md)**: 按官方顺序写：画质词、主体、动作、环境、运镜、类型、风格。
- **[Kandinsky Video](../models/kandinsky.md)**: 写一段 5 秒的场景；台词用 &lt;S>…&lt;E> 包住，声音写进 &lt;AUDCAP>…&lt;ENDAUDCAP>。
- **[SANA-Video](../models/sana-video.md)**: 按镜头写画面和起始时间，台词放进 &lt;d>…&lt;/d>，最后写环境声和配乐。
- **[PAN](../models/pan.md)**: 先描述起始状态，再写每个动作和看得见的结果，一镜到底。
- **[MovieRoll](../models/movieroll.md)**: 一整段写完，固定或跟拍，动作写成能一直持续的。
- **[HyperFlow H3](../models/hyperflow.md)**: 一条提示词写全主体、动作、镜头、声音，别写负向词。
- **[Mochi](../models/mochi.md)**: 还在用的话，写写实画面、动作平缓些。
- **[Stable Video](../models/stable-video.md)**: 喂一个背景干净的单个运动物体；视角靠参数设置，不靠文字。
- **[HeyGen](../models/heygen.md)**: 台词用第一人称、写成平时说话的样子，再写明时长、横竖屏和画面风格。
- **[Synthesia](../models/synthesia.md)**: 要原样照念就用“导入脚本”，空一行就是一个新场景。
- **[OmniHuman](../models/omnihuman.md)**: 依次写运镜、情绪、说话还是唱歌、动作顺序、镜头最后停在哪。
- **[Tavus](../models/tavus.md)**: 系统提示词写清身份、性格和情绪应对、简短口语回复、明确边界。
- **[Viggle Remake](../models/viggle.md)**: 先改一帧当样子，再按六段格式描述成片。
- **[SenseNova-Realita](../models/sensenova-realita.md)**: 外观写进全局提示词，每段动作提示词只换动作。
- **[Genie](../models/genie.md)**: 用短句交代视角和场景，让运动有看得见的原因，触发条件写成“Rule:”行。
- **[Runway GWM Worlds](../models/runway-gwm.md)**: 先把世界设定好，再按时间给角色或场景下动作和台词。
- **[快乐生蚝](../models/happyoyster.md)**: 先给一张图开场，之后一次只提一个明确的改动。
- **[Odyssey-3](../models/odyssey.md)**: 开场把场景写细；中途指令写“现在是什么样”，别写动作过程。
- **[Lucy](../models/lucy.md)**: 先写命令词，再写改哪里、改成什么样。
- **[Atlas](../models/atlas.md)**: 提示词只写场景长什么样，别写运镜和修改要求；镜头路径另外设。
- **[Cosmos](../models/cosmos.md)**: 先用大白话描述，再用官方扩写器转成详细 JSON。
- **[Claude Opus](../models/claude-opus.md)**: 需求末尾加一句 "Make visuals look better."（官方建议），画面会更丰富。
- **[Claude Sonnet](../models/claude-sonnet.md)**: 思考强度先用 medium；改片时要求只做必要的最小改动。
- **[Claude Fable](../models/claude-fable.md)**: 先讲清片子拿来干什么，再要求它把所有场景做完才回复。
- **[GPT](../models/gpt.md)**: 写清每样东西怎么动，再让它检查帧与帧之间的动作。
- **[Gemini](../models/gemini.md)**: 尺寸、时长和规则放最前面，并明确要细节；它默认偏简略。
- **[Grok](../models/grok.md)**: 分镜编号、画面文字原样给出，再要几张静帧用来检查。
- **[DeepSeek](../models/deepseek.md)**: 附上参考截图，并要求每一帧只由时间决定。
- **[Kimi](../models/kimi.md)**: 附上草图或视频片段，并点名工具：Blender、Three.js 或 Godot。
- **[智谱 GLM](../models/glm.md)**: 写清目标、背景、限制和验收标准，让它先出计划。
- **[通义千问](../models/qwen.md)**: 把背景、目标、风格、受众和要交回的文件一项项填清。
- **[Hedra](../models/hedra.md)**: 台词交给音频，提示词只写谁在说、什么情绪、做什么动作、什么景别。
- **[Krea Realtime](../models/krea-realtime.md)**: 提示词写长、动作写清楚，生成途中再一点点改着引导。
- **[LongCat-Video](../models/longcat-video.md)**: 用中文或英文把场景写细；做长视频时，每一段再写下一个动作。
- **[Ovi](../models/ovi.md)**: 写一整段细描述，台词放进 &lt;S> &lt;E>，最后用 Audio: 写声音。

<sub>最后更新于 2026-12-22。</sub>
