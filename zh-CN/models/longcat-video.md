# LongCat-Video

[← 全部模型](../../README.zh-CN.md) · [English](../../models/longcat-video.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=longcat-video&lang=zh)

> 美团开源的 136 亿参数视频模型：用文字或图片生成视频，还能一段段往下接，接到几分钟。另有 Avatar 版，给一段声音就能让人物说话或唱歌。

| | |
|---|---|
| **最新版本** | Base + Avatar 1.6 |
| **发布时间** | 2026-11-15 |
| **状态** | 可用 |
| **厂商** | 美团 |
| **哪里能用** | 权重在 Hugging Face 和 ModelScope 公开下载，用 GitHub 代码自己部署 |
| **价格** | 免费（MIT 许可） |
| **单条时长** | 每段约 6 秒，可连着接到约 5 分钟；美团称 Avatar 1.6 能超过 10 分钟 |
| **分辨率** | 先出 480p、15 帧，再精修到 720p、30 帧；Avatar 版为 480p 或 720p |
| **声音** | 基础模型无声；Avatar 版用你给的说话或唱歌音频 |
| **输入方式** | 纯文字、图生视频、视频输入与编辑 |

基础模型（2025-10-25 发布）只出画面、没有声音；要人物说话唱歌，得另下 Avatar 版并自己提供音频。1.6 指的是数字人版本（2026-11-15 发布）。MIT 许可不包含美团的商标和专利授权。

## LongCat-Video 提示词怎么写

**公式**

```text
[画风，如实拍写实]。[主体：长相和穿着]先[第一个动作]，再[下一个动作]。
[背景、天气、光线]。[景别]，镜头[跟拍 / 横摇 / 固定]。

长视频，一段一条提示词：
第 1 条：完整场景和第一个动作。
第 2 条起：[同一个人][下一个动作]。

数字人（另配音频）：
[人物：发型、穿着]在[地点]说话，[表情和手势]。
```

**要这样写**

- 用中文或英文写一整段细描述：画风、人物长相穿着、按顺序的动作、背景和光线。
- 运镜和景别直接点名（横摇、俯仰、变焦、特写），模型训练用的文字说明里就带这些。
- 想让长视频往下演，就一段给一条提示词：第一条把场景写全，后面只写下一个动作。
- 图生视频写详细、写一句话，甚至不写提示词都能跑。
- 做数字人时写明人物在说话，再写长相、动作和场景；写长一点更稳。
- 数字人老重复同一个动作时，把 --ref_img_index 设成 30。

**别这样写**

- 别指望基础模型出声音。
- 用 16 步快速模式时别费劲改反向提示词，这个模式不读它。
- 别在一段里塞很多动作，一段只有 6 秒左右。

[官方提示指南 ↗](https://github.com/meituan-longcat/LongCat-Video) · [LongCat-Video ↗](https://meituan-longcat.github.io/LongCat-Video/)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 男孩和拉布拉多分享冰淇淋

先点明写实风格，再依次写人物细节、身边的狗、一个明确动作，最后交代光线和背景。

```text
In a realistic photography style, a white boy around seven or eight years old sits on a park bench, wearing a light blue T-shirt, denim shorts, and white sneakers. He holds an ice cream cone with vanilla and chocolate flavors, and beside him is a medium-sized golden Labrador. Smiling, the boy offers the ice cream to the dog, who eagerly licks it with its tongue. The sun is shining brightly, and the background features a green lawn and several tall trees, creating a warm and loving scene.
```

<details><summary>中文译文</summary>

```text
以写实摄影风格呈现：一个七八岁左右的白人男孩坐在公园长椅上，穿浅蓝色 T 恤、牛仔短裤和白色运动鞋。他手里拿着香草和巧克力双味的冰淇淋甜筒，身边是一只中等体型的金色拉布拉多。男孩笑着把冰淇淋递给狗，狗迫不及待地伸舌头舔。阳光明媚，背景是绿色草坪和几棵高大的树，营造出温暖有爱的画面。
```

</details>

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/run_demo_text_to_video.py#L28) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 咖啡馆窗边女子喝咖啡

图生视频提示词，把一条动作链按顺序写清：伸手、端起、抿一口、放下、望向窗外。

```text
A woman sits at a wooden table by the window in a cozy café. She reaches out with her right hand, picks up the white coffee cup from the saucer, and gently brings it to her lips to take a sip. After drinking, she places the cup back on the table and looks out the window, enjoying the peaceful atmosphere.
```

<details><summary>中文译文</summary>

```text
一位女士坐在温馨咖啡馆靠窗的木桌旁。她伸出右手，从杯碟上端起白色咖啡杯，轻轻送到唇边抿了一口。喝完后，她把杯子放回桌上，望向窗外，享受宁静的氛围。
```

</details>

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/run_demo_image_to_video.py#L31) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 水边与山林之间的摩托骑行

续写类提示词：写明运动保持稳定（匀加速、始终在护栏中间），并指定骑手视角。

```text
A person rides a motorcycle along a long, straight road that stretches between a body of water and a forested hillside. The rider steadily accelerates, keeping the motorcycle centered between the guardrails, while the scenery passes by on both sides. The video captures the journey from the rider’s perspective, emphasizing the sense of motion and adventure.
```

<details><summary>中文译文</summary>

```text
一个人骑着摩托车行驶在一条笔直的长路上，路的两侧分别是水面和林木茂密的山坡。骑手稳稳加速，让摩托车始终保持在护栏中间，沿途风景从两边掠过。视频以骑手视角记录这段旅程，突出速度感和冒险感。
```

</details>

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/run_demo_video_continuation.py#L41) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 滑板手在山路上过弯

长视频提示词把动作排成站立、下蹲、手触路面、过弯、起身，并全程用同一个跟拍镜头。

```text
realistic filming style, a person wearing a dark helmet, a deep-colored jacket, blue jeans, and bright yellow shoes rides a skateboard along a winding mountain road. The skateboarder starts in a standing position, then gradually lowers into a crouch, extending one hand to touch the road surface while maintaining a low center of gravity to navigate a sharp curve. After completing the turn, the skateboarder rises back to a standing position and continues gliding forward. The background features lush green hills flanking both sides of the road, with distant snow-capped mountain peaks rising against a clear, bright blue sky. The camera follows closely from behind, smoothly tracking the skateboarder’s movements and capturing the dynamic scenery along the route. The scene is shot in natural daylight, highlighting the vivid outdoor environment and the skateboarder’s fluid actions.
```

<details><summary>中文译文</summary>

```text
写实拍摄风格：一个戴深色头盔、穿深色外套、蓝色牛仔裤和亮黄色鞋子的人，踩着滑板沿蜿蜒的山路滑行。滑手起初站立，然后慢慢下蹲，伸出一只手触碰路面，压低重心通过一个急弯。过弯后，滑手起身回到站姿，继续向前滑行。道路两侧是郁郁葱葱的青山，远处雪峰耸立在晴朗明亮的蓝天下。镜头紧跟在身后，平稳追踪滑手的动作，捕捉沿途变化的风景。画面以自然日光拍摄，突出鲜活的户外环境和滑手流畅的动作。
```

</details>

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/run_demo_long_video.py#L27) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 交互生成开场：厨房切面包

交互视频的第一段先把场景交代齐，包括后面片段要用到的牛奶和杯子。

```text
The kitchen is bright and airy, featuring white cabinets and a wooden countertop. A loaf of freshly baked bread rests on a cutting board, and a glass and a carton of milk are positioned nearby. A woman wearing a floral apron stands at the wooden countertop, skillfully slicing a golden-brown loaf of bread with a sharp knife. The bread is resting on a cutting board, and crumbs scatter around as she cuts.
```

<details><summary>中文译文</summary>

```text
厨房明亮通透，配有白色橱柜和木质台面。一条刚出炉的面包放在砧板上，旁边摆着一只玻璃杯和一盒牛奶。一位系着碎花围裙的女士站在木质台面前，熟练地用锋利的刀切着金黄色的面包。面包放在砧板上，随着她下刀，面包屑四处散落。
```

</details>

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/run_demo_interactive_video.py#L28) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 舞台烟雾中的红夹克歌手

音频驱动数字人的提示词：只写姿势、服装和氛围，口型交给音频文件。

```text
A western man stands on stage under dramatic lighting, holding a microphone close to their mouth. Wearing a vibrant red jacket with gold embroidery, the singer is speaking while smoke swirls around them, creating a dynamic and atmospheric scene.
```

<details><summary>中文译文</summary>

```text
一位西方男子在戏剧性的灯光下站在舞台上，把麦克风凑近嘴边。这位歌手身穿带金色刺绣的鲜红夹克，正在开口说话，烟雾在身边缭绕，营造出动感十足、氛围浓郁的画面。
```

</details>

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/assets/avatar/single_example_1.json#L2) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 双人共用话筒的录音棚画面

开头先写固定机位，再描述两人面对面、随节奏轻摇头，适合双音频驱动的数字人。

```text
Static camera, In a professional recording studio, two people stand facing each other, both wearing large headphones. They are speaking clearly into a large condenser microphone suspended between them. They looked at each other affectionately and occasionally shook their heads according to the rhythm. The soundproofed walls and visible recording equipment create an atmosphere focused on capturing high-quality audio as they interact and communicate.
```

<details><summary>中文译文</summary>

```text
固定镜头。专业录音棚里，两个人面对面站着，都戴着大号耳机，对着悬挂在两人之间的大型电容麦克风清晰地说话。他们深情对视，偶尔随着节奏轻轻摇头。隔音墙和看得见的录音设备营造出专注录制高质量声音的氛围，两人在其中互动交流。
```

</details>

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/assets/avatar/multi_example_1.json#L2) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 动漫风下犬式瑜伽动作

LongCat 内置提示词改写器的示范答案：风格放最前，动作拆成起始、过渡、收尾。

```text
anime style, in a bright, white room with a large window, a woman in black athletic wear is on a black yoga mat. She starts in a downward-facing dog position, with her hands and feet on the mat, and her body forming an inverted V shape. She then begins to move her hands forward, maintaining the downward-facing dog position. As she continues to move her hands, she starts to lower her head towards the mat. Finally, she brings her head closer to the mat, completing the movement.
```

<details><summary>中文译文</summary>

```text
动漫风格：在一间带大窗户的明亮白色房间里，一位身穿黑色运动装的女士在黑色瑜伽垫上。她以下犬式开始，双手双脚撑在垫子上，身体呈倒 V 形。接着她开始把双手向前移动，保持下犬式。随着双手继续移动，她开始把头向垫子压低。最后，她把头贴近垫子，完成整个动作。
```

</details>

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/longcat_video/utils/prompt_enhancer.py#L62) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 简笔画飞机在天上写生日快乐

一条简短的图生视频改写：开头点明非写实画风，画面里要出现的文字用引号括起来。

```text
black line sketch style, an airplane flies through the sky, leaving a white trail from its tail that forms the words "Happy birthday."
```

<details><summary>中文译文</summary>

```text
黑色线条简笔画风格：一架飞机飞过天空，机尾喷出的白色尾迹组成“Happy birthday”字样。
```

</details>

<sub>[LongCat-Video repository](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/longcat_video/utils/prompt_enhancer.py#L89) · [MIT](https://github.com/meituan-longcat/LongCat-Video/blob/58eb336edc5c8c63389838727e40b8c18434e54e/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（7）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Meituan_LongCat/status/1982083998852763838"><img src="https://pbs.twimg.com/amplify_video_thumb/1982076252665126912/img/4hbFcJRqr4aeVQ5J?format=webp&amp;name=small" alt="LongCat-Video 发布：四分多钟的夜间行车长镜头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=meituan_longcat-763838&amp;lang=zh">LongCat-Video 发布：四分多钟的夜间行车长镜头</a></b><br><sub>LongCat-Video Base · @Meituan_LongCat · 🔖 189</sub><br>美团开源 LongCat-Video 时放出的一段四分多钟长镜头：车辆视角在夜间车流里一路向前，两旁是亮灯的高楼、树木和路灯，天上挂着月亮。帖子介绍这是一个支持文生视频、图生视频和视频续写的 13.6B 基础模型。</td><td width="33%" valign="top"><a href="https://x.com/Meituan_LongCat/status/2000929976917615040"><img src="https://pbs.twimg.com/amplify_video_thumb/2000928312307408898/img/wmNuK1GZge7N-QwF?format=webp&amp;name=small" alt="LongCat 数字人发布：唱歌、对谈、带货" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=meituan_longcat-615040&amp;lang=zh">LongCat 数字人发布：唱歌、对谈、带货</a></b><br><sub>LongCat-Video Avatar · @Meituan_LongCat · 🔖 167</sub><br>夜色中的歌手、访谈节目主持人和厨房里的带货主播轮番登场，每段配一句能力说明。美团用这支片子发布主打长视频的音频驱动模型 LongCat-Video-Avatar。</td><td width="33%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=linoy_tsaban-350157&amp;lang=zh">三张夸张肖像轮流开口聊一只猫</a></b><br><sub>LongCat-Video Avatar 1.6 · @linoy_tsaban · 🔖 18</sub><br>三张造型夸张的肖像（卷发胡子男、猫头女士、大白胡子光头先生）轮流说一句关于丢猫的台词，其余两张同时变暗。作者用 Krea 2 LoRA 做肖像、Drama 3 配音，再用 LongCat-Video-Avatar 1.6 让它们开口。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=victormustar-412356&amp;lang=zh">树懒、女子和鮟鱇鱼开口说话</a></b><br><sub>LongCat-Video Avatar 1.6 · @victormustar · 🔖 141</sub><br>穿丝绒外套的树懒、扎辫子的年轻女子和鱼脸潜水员依次开口，嘴型对得上。作者做了一个 Hugging Face 演示页，LongCat Avatar 1.6 用图片加音频就能生成说话视频。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LatentSpacer/status/2123340773852615150"><img src="https://pbs.twimg.com/amplify_video_thumb/2123340637940445184/img/mtSuMOTpdasOT9TE?format=webp&amp;name=small" alt="黑猩猩电台主播讲解 LongCat Avatar" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=latentspacer-615150&amp;lang=zh">黑猩猩电台主播讲解 LongCat Avatar</a></b><br><sub>LongCat-Video Avatar 1.6 · @LatentSpacer · 🔖 98</sub><br>戴耳机的黑猩猩电台主播主持一档聊“会说话的照片”的深夜热线节目，先后接进两位黑猩猩听众的来电，旁边弹出模型输入和分段接续的示意图。作者把 LongCat Video Avatar 1.6 移植到 ComfyUI，用首帧图、提示词和语音驱动这个说话角色。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=pu-pxj58kF4"><img src="https://i.ytimg.com/vi/pu-pxj58kF4/maxresdefault.jpg" alt="AI 驻唱歌手完整唱完一首歌" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-pu-pxj58kf4&amp;lang=zh">AI 驻唱歌手完整唱完一首歌</a></b><br><sub>LongCat-Video Avatar 1.6 · @Donny M</sub><br>戴眼镜的金发 AI 歌手在烛光酒廊里唱完一首近五分钟的歌，在钢琴旁倚唱、手持话筒坐唱、扶话筒架站唱之间切换。作者称用 Wan2GP 里的 LongCat Avatar 1.6，从五张静帧和分离出的人声生成，分段渲染后在停顿处接起来，烛光闪动是后加的。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/Meituan_LongCat/status/2059998123674452350"><img src="https://pbs.twimg.com/amplify_video_thumb/2059913450059681793/img/FYQT1zmZHA7H3UOk?format=webp&amp;name=small" alt="主人晚归，小橘猫开口闹脾气" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=meituan_longcat-452350&amp;lang=zh">主人晚归，小橘猫开口闹脾气</a></b><br><sub>LongCat-Video Avatar 1.5 · @Meituan_LongCat · 🔖 2</sub><br>画面打着“你回家晚了”的第一视角字幕，毛茸茸的小橘猫对着镜头开口，最后黑底字卡问你打算怎么办。这是美团为 LongCat-Video-Avatar 1.5 做的官方演示。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
