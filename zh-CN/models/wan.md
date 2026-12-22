# 万相（Wan）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/wan.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=wan&lang=zh)

> 阿里的视频模型。HappyWan 最多带 70 个参考素材，一次生成最长 45 秒的有声视频；较早的 Wan 2.2 开放权重（Apache 2.0），可自己部署。

| | |
|---|---|
| **最新版本** | HappyWan |
| **发布时间** | 2026-12-07 |
| **状态** | 可用 |
| **厂商** | 阿里巴巴 |
| **哪里能用** | HappyWan 官网、阿里云百炼；Wan 2.2 开源 |
| **价格** | 百炼北京 ¥0.3 / 0.6 / 1.2 每秒（480p/720p/1080p）；Wan 2.2 免费自部署 |
| **单条时长** | 2–45 秒；Wan 2.2 约 5 秒 |
| **分辨率** | 480p–1080p，Prime 版到 4K；2.2 为 480p/720p |
| **声音** | HappyWan 有对白、配乐、音效；2.2 文生/图生视频无声 |
| **输入方式** | 纯文字, 图生视频, 多参考素材, 视频输入与编辑 |

百炼上还有 Wan 3.0（最长 30 秒）和较早的 Wan 2.7（2–15 秒，720p 或 1080p）。Wan 3.0 和 HappyWan 都没开放权重；最新的开源版本是 Wan 2.2 及 Wan-Animate-2 等衍生模型。HappyWan API 的输入视频时长也计费。

## 万相 提示词怎么写

**公式**

```text
[视频类型、主要事件、整体调子]。
素材：@图1 是[角色]，保留[长相、服装]；@音频1 是[角色]的声音。
整体设定：[地点、时间、天气]；[人物]；[光线、色彩、质感]；[配乐和环境声]。不要字幕。
分镜1（0:00–[0:08]）：[主体][动作]；[景别、运镜]；[台词或声音]。
分镜2（[0:08]–[0:15]）：[接下来发生什么]。
```

**要这样写**

- 素材按上传顺序叫 @图1、@视频1、@音频1，写清保留什么、忽略什么。
- 长视频按首尾相接的时间段写分镜，每段写动作、镜头和声音。
- 台词逐字写出并指明谁说；配乐什么时候进、什么时候淡出也写清。
- 要排除就直说：“不要字幕”“无BGM”“不要切镜”。
- 图生视频只写怎么动、怎么运镜；想让镜头不动就写“固定机位”。
- 本地跑 Wan 2.2 时打开提示词扩写（--use_prompt_extend）。

**别这样写**

- 不想要台词或配乐就要写明，否则模型会自己加。
- 别在一个时间段里塞太多，动作会挤、语速会变快。
- 别在提示词里给素材另起名字，一直用 @图1 这类标签。
- 标准版 HappyWan 出不了 4K 或 HDR，要用 Prime 版。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**HappyWan 写法：概要、素材、整体设定、分镜。**

```text
A 20-second quiet comedy: an old fisherman loses a staring contest with a pelican on a wooden pier.
References: @Image1 is the fisherman; keep his face and green knit hat.
Overall: overcast afternoon, grey-green sea, soft light, documentary look; waves and creaking boards. No subtitles, no BGM.
Shot 1 (0:00–0:07): fixed wide shot. The pelican lands beside his bucket.
Shot 2 (0:07–0:14): alternating close-ups. Neither one blinks.
Shot 3 (0:14–0:20): he sighs, hands over a fish and mutters, "Fine. You win."
```

**中文可直接用 @图1 指代素材。**

```text
一支 12 秒的温情短片：清晨，奶奶在阳台给孙女扎辫子。
素材：@图1 是奶奶，保留她的脸和花围裙。
整体设定：老居民楼阳台，清晨侧光，暖色写实；有鸟叫和楼下早点摊的声音；不要字幕，无BGM。
分镜1（0:00–0:06）：固定机位中景，孙女坐在小板凳上，奶奶在身后梳头。
分镜2（0:06–0:12）：缓缓推近两人的手和红头绳，奶奶轻声说："别动，马上就好。"
```

[官方提示指南 ↗](https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-prompt-guide) · [Wan ↗](https://www.happywan.cn/)

## 官方公开、可直接复制的提示词

### 聚光灯下的拳击猫

一句话交代主体、穿着、动作和灯光，就够跑一次文生视频。

```text
Two anthropomorphic cats in comfy boxing gear and bright gloves fight intensely on a spotlighted stage.
```

<details><summary>中文译文</summary>

```text
两只拟人化的猫穿着舒适的拳击装备、戴着亮色拳套，在打着聚光灯的舞台上激烈对打。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L147) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 冲浪板上戴墨镜的猫

图生视频写法：开头先定风格，再依次写主体、背景、姿态和景别。

```text
Summer beach vacation style, a white cat wearing sunglasses sits on a surfboard. The fluffy-furred feline gazes directly at the camera with a relaxed expression. Blurred beach scenery forms the background featuring crystal-clear waters, distant green hills, and a blue sky dotted with white clouds. The cat assumes a naturally relaxed posture, as if savoring the sea breeze and warm sunlight. A close-up shot highlights the feline's intricate details and the refreshing atmosphere of the seaside.
```

<details><summary>中文译文</summary>

```text
夏日海滩度假风格，一只戴墨镜的白猫坐在冲浪板上。毛茸茸的猫咪直视镜头，神情放松。模糊的海滩景色构成背景：清澈见底的海水、远处的青山，以及点缀着白云的蓝天。猫咪姿态自然放松，仿佛在享受海风和暖阳。近景特写突出猫咪的细节和海边清爽的氛围。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L198) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 姿态视频和音频驱动的唱歌

有参考图、姿态视频和音频一起驱动时，提示词只需点出动作。

```text
a person is singing
```

<details><summary>中文译文</summary>

```text
一个人在唱歌
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L282) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 高草地里的小女孩和两头小毛驴

Wan 的电影感写法：先排光线、景别、构图标签，再写具体画面。

```text
Edge lighting, medium close-up shot, daylight, left-heavy composition. A young girl around 11-12 years old sits in a field of tall grass, with two fluffy small donkeys standing behind her. She wears a simple floral dress with hair in twin braids, smiling innocently while cross-legged and gently touching wild flowers beside her. The sturdy donkeys have perked ears, curiously gazing toward the camera. Sunlight bathes the field, creating a warm natural atmosphere.
```

<details><summary>中文译文</summary>

```text
边缘光，中近景，日光，左侧重构图。一个约 11、12 岁的小女孩坐在高草丛生的田野里，身后站着两头毛茸茸的小毛驴。她穿着简单的碎花裙子，头发扎成两条麻花辫，盘腿坐着，天真地笑着，轻轻抚摸身边的野花。健壮的小毛驴竖着耳朵，好奇地望向镜头。阳光洒满田野，营造出温暖自然的氛围。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L54) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 俯拍暗水中仰面漂浮的女子

中文标签开头（时间、光源、角度、镜头、色调），再用下摇镜头带出转头动作。

```text
黎明，顶光，俯视角度拍摄，日光，长焦，中心构图，近景，高角度拍摄，荧光，柔光，冷色调，在昏暗的环境中，一个外国白人女子在水中仰面漂浮。俯拍近景镜头中，她有着棕色的短发，脸上有几颗雀斑。随着镜头下摇，她转过头来，面向右侧，水面上泛起一圈涟漪。虚化的背景一片漆黑，只有微弱的光线照亮了女子的脸庞和水面的一部分区域，水面呈现蓝色。女子穿着一件蓝色的吊带，肩膀裸露在外。
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L26) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 烛光桌前说话的女子

过肩火光人像：把手、嘴和道具逐一写出来，动作才有落点。

```text
Right-heavy composition, warm colors, night time, firelight, over-the-shoulder angle. An eye-level close-up of a foreign woman indoors wearing brown clothes with colorful necklace and pink hat. She sits on a charcoal-gray chair, hands on black table, eyes looking left of camera while mouth moves and left hand gestures up/down. White candles with yellow flames sit on the table. Background shows black walls, with blurred black mesh shelf nearby and black crate containing dark items in front.
```

<details><summary>中文译文</summary>

```text
右侧重构图，暖色调，夜晚，火光，过肩角度。室内一位外国女子的平视特写，她穿棕色衣服，戴彩色项链和粉色帽子。她坐在深灰色椅子上，双手放在黑色桌子上，眼睛看向镜头左侧，嘴巴在动，左手上下比划。桌上放着几支燃着黄色火焰的白蜡烛。背景是黑色墙壁，附近是虚化的黑色网状架子，前面是装着深色物品的黑色箱子。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L56) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 两个男人争抢蓝色物件

图生视频的调度写法：每一次运镜都对应人物的一个动作变化。

```text
The camera captures two men fighting. They start lying on the ground, then the camera moves upward as they stand up. The camera shifts left, showing the man on the left holding a blue object while the man on the right tries to grab it, resulting in a fierce back-and-forth struggle.
```

<details><summary>中文译文</summary>

```text
镜头拍摄两个男人打斗。他们一开始躺在地上，随后镜头向上移动，拍他们站起来。镜头向左移，左边的男人拿着一个蓝色的东西，右边的男人试图去抢，两人激烈地来回争夺。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L90) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 后拉露出楼梯上的两个男人

图生视频短句套路：一个运镜、一个动作，再点明谁在左谁在右。

```text
The camera pulls back to show two foreign men walking up the stairs. The man on the left supports the man on the right with his right hand.
```

<details><summary>中文译文</summary>

```text
镜头后拉，露出两个正在上楼梯的外国男人。左边的男人用右手搀扶着右边的男人。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L95) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 说话男子的表情变化

让人像开口说话时，按顺序写表情变化，不用描述长相。

```text
A man talks, his expression shifting from smiling to closing his eyes, reopening them, and finally smiling with closed eyes. His gestures are lively, making various hand motions while speaking.
```

<details><summary>中文译文</summary>

```text
一个男人在说话，表情从微笑变成闭眼，又睁开眼睛，最后闭着眼微笑。他手势活跃，说话时做出各种手部动作。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L97) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 用尺子在纸上画线的手

教学类特写：点名工具、用哪只手、画什么线，动作才不会飘。

```text
A close-up of someone measuring with a ruler and pen, drawing a straight line on paper with a black marker in their right hand.
```

<details><summary>中文译文</summary>

```text
特写：有人用尺子和笔测量，右手用黑色记号笔在纸上画出一条直线。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L98) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 驶过木板的模型车

只交代移动方向和经过的地面即可，画面质感由首帧图提供。

```text
A model car moves on a wooden board, traveling from right to left across grass and wooden structures.
```

<details><summary>中文译文</summary>

```text
一辆模型车在木板上移动，从右向左驶过草地和木制结构。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L99) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 左移后推近防波堤上的人

一句话串起两个运镜，完全不写静态场景。

```text
The camera moves left, then pushes forward to capture a person sitting on a breakwater.
```

<details><summary>中文译文</summary>

```text
镜头左移，然后向前推进，拍到一个坐在防波堤上的人。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L100) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

## 社区案例（32）

### 🎬 叙事短片与电影感

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tanluai-258070&amp;lang=zh">白模预演驱动的75秒古风一镜到底</a></b><br><sub>Wan · @TanLuAI · 🔖 1.3k</sub><br>先让 GPT-6.3 Astra 在 Blender 里用方块小人做预演，再把预演和 8 张角色图交给 HappyWan，从雪中庭院一镜走进山洞。分 45 秒和 30 秒两段生成，调速后约 81 秒。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/TanLuAI/status/2133475248846884999"><img src="https://pbs.twimg.com/amplify_video_thumb/2133473853666103296/img/BHyD4Z2dyMxbDYFk.jpg" alt="韩屋晚宴长镜头，穿过满堂宾客" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tanluai-884999&amp;lang=zh">韩屋晚宴长镜头，穿过满堂宾客</a></b><br><sub>Wan · @TanLuAI · 🔖 661</sub><br>45 秒和 37 秒两段拼成的 82 秒长镜头：白衣女子下楼穿过传统韩屋里的古装晚宴，一路走进洗手间。GPT-6.3 Astra 做白模预演，连同 17 份参考素材交给 HappyWan 生成。</td><td width="33%" valign="top"><a href="https://x.com/VictorInFocus/status/2088029679341261198"><img src="https://pbs.twimg.com/amplify_video_thumb/2088023528402526208/img/ttNfGUjGbw9aVzSG.jpg" alt="四个彩色西装男的沙漠对峙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=victorinfocus-261198&amp;lang=zh">四个彩色西装男的沙漠对峙</a></b><br><sub>Wan 3.0 · @VictorInFocus · 🔖 163</sub><br>开阔蓝天下，四个穿粉色、米白、铁锈色衣服的中老年男人举枪互指，像晒褪了色的七十年代电影。用 Wan 3.0 生成，人物来自作者此前用 Midjourney V8.2 出的图，提示词在下一条帖子里。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/leaf_sanren/status/2130234591671910774"><img src="https://pbs.twimg.com/amplify_video_thumb/2130234475292565504/img/HOX-dw0EIRoK1WEC.jpg" alt="稻田变成水下世界，男孩潜入" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leaf_sanren-910774&amp;lang=zh">稻田变成水下世界，男孩潜入</a></b><br><sub>Wan · @leaf_sanren · 🔖 130</sub><br>稻田变成满是金鱼的清水世界，男孩潜入水中，老农把一条金鱼装进鱼篓；创意改编自另一位作者分享的提示词。36 秒画面由 HappyWan 按 480p 生成，再用 Google Colab 超分到 1080p，只花 0.32 个算力单元。</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/2004484855925481899"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2004484833477525504/pu/img/25tAl81Yocfd78Ck.jpg" alt="带疤朝圣者走向废墟大教堂" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-481899&amp;lang=zh">带疤朝圣者走向废墟大教堂</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 50</sub><br>在 Krea 上用 WAN 2.6 生成的 15 秒哥特短片：斗篷朝圣者穿过大雾里的枯树林，兜帽下露出一张带伤疤的脸，最后镜头升高俯瞰残破的大教堂。分镜提示词在原帖。</td><td width="33%" valign="top"><a href="https://x.com/ethan_walker_ai/status/2130077992194068964"><img src="https://pbs.twimg.com/amplify_video_thumb/2130077879228923904/img/u0gCrhHWFEi11oJ6.jpg" alt="火球压城时老主播的最后广播" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ethan_walker_ai-068964&amp;lang=zh">火球压城时老主播的最后广播</a></b><br><sub>Wan · @ethan_walker_ai · 🔖 7</sub><br>一位老主播俯身对着话筒，燃烧的红色火球正朝城市压下来，全城纷纷回应他的广播。这条带声音的 45 秒灾难短片，是在 Pika 上用 HappyWan 凭一段提示词一次生成的。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/VibeEverything/status/2130237120338080024"><img src="https://pbs.twimg.com/amplify_video_thumb/2130236234677325824/img/9DTVwE9MEPV4t4uC.jpg" alt="同一提示词，两个模型拍吃串女孩" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=vibeeverything-080024&amp;lang=zh">同一提示词，两个模型拍吃串女孩</a></b><br><sub>Wan · @VibeEverything · 🔖 692</sub><br>同一条提示词分别跑 HappyWan（上）和 Seedance 2.5（下），两版上下拼在一起对比：暖色房间里，年轻女孩吃着烤串。作者说 HappyWan 的生成成本只有后者的三分之一左右。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/double_burger_2/status/2132734877330296964"><img src="https://pbs.twimg.com/amplify_video_thumb/2132727858015481856/img/bgX7TmevY8PViQqa.jpg" alt="挥舞彩色颜料的孩子与白色巨狮" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=double_burger_2-296964&amp;lang=zh">挥舞彩色颜料的孩子与白色巨狮</a></b><br><sub>Wan · @double_burger_2 · 🔖 204</sub><br>45 秒上下对比，Kling 4.5 和 HappyWan 演同一个场面：手持长杆的孩子面对巨大的白狮，彩色颜料像绸带和海浪一样扫过沙漠。作者认为两者差距很大，但没公开提示词。</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/2001948141038293226"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2001948118305136640/pu/img/HboqV-SoC7ndOPXp.jpg" alt="荒漠独行者走向远处的古城废墟" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-293226&amp;lang=zh">荒漠独行者走向远处的古城废墟</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 143</sub><br>一条提示词让 Wan 2.6 拍出 15 秒多镜头：披斗篷的旅人踩着沙丘前行，仰拍兜帽下带泪的脸，最后镜头升起，黄昏里露出废墟。完整提示词就在原帖。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/2005689044789801061"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2005689017644306432/pu/img/9jZddvVHn4ZsibTz.jpg" alt="夕阳向日葵田里旋转奔跑的女孩" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-801061&amp;lang=zh">夕阳向日葵田里旋转奔跑的女孩</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 24</sub><br>一条提示词让 Wan 2.6 拍出三段：白裙女孩在夕阳下转圈，手持镜头跟着她穿过高高的向日葵，最后她靠着木栅栏喘口气，镜头慢慢推近。提示词在原帖。</td><td width="33%" valign="top"><a href="https://x.com/Just_sharon7/status/2052034241509429526"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2052033772393283584/pu/img/Aa0Vll2P-In3I4aV.jpg" alt="逛便利店，手绘爱心在身边飘" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=just_sharon7-429526&amp;lang=zh">逛便利店，手绘爱心在身边飘</a></b><br><sub>Wan 2.7 · @Just_sharon7 · 🔖 6</sub><br>96 秒的 Wan 2.7 挑战作品：女孩逛便利店、提着篮子结账，手绘爱心和小符号在身边飘，傍晚她坐在户外，拿着巧克力看手机。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/loukidefi/status/2131050892312912324"><img src="https://pbs.twimg.com/amplify_video_thumb/2131050679988867072/img/RpCNK8Q-7tpghX6w.jpg" alt="暴风雪中的僧人借龙火点烟" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=loukidefi-912324&amp;lang=zh">暴风雪中的僧人借龙火点烟</a></b><br><sub>Wan · @loukidefi · 🔖 1</sub><br>同一提示词上下对比：HappyWan 做出七个镜头的动画小故事，戴蓝墨镜的僧人在暴风雪里借龙火点烟；Wan 3 里的僧人则站着一动不动。提示词没公开。</td>
</tr>
</table>

[叙事短片与电影感 全部 13 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=wan&c=story&lang=zh)

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/mattshumer_/status/2130384945474335173"><img src="https://pbs.twimg.com/amplify_video_thumb/2130384718663237632/img/FCeTNllbs5PdUPoS.jpg" alt="Blender 白模生成怪兽大战特效" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mattshumer_-335173&amp;lang=zh">Blender 白模生成怪兽大战特效</a></b><br><sub>Wan · @mattshumer_ · 🔖 1.4k</sub><br>成片里有带翼巨眼怪、持剑骷髅和城市上空的触手巨兽，下方对照各自的 Blender 白模。作者让 Fable 5.2 通过 Higgsfield MCP 在 Blender 里排镜头、用 HappyWan 生成，跑几个小时攒够十条满意的版本，再亲自挑一条。</td><td width="33%" valign="top"><a href="https://x.com/caravfxaigc/status/2129198755140468867"><img src="https://pbs.twimg.com/amplify_video_thumb/2129197614478577665/img/Ew2d2bxjEDCZXDPO.jpg" alt="火海中的尖刺巨兽与闪电巨人" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=caravfxaigc-468867&amp;lang=zh">火海中的尖刺巨兽与闪电巨人</a></b><br><sub>Wan · @caravfxaigc · 🔖 200</sub><br>宽银幕画面里，火海中的带刺巨兽、飞石四溅的爆炸和缠着闪电的巨人轮番出场。作者在 Renoise 上试用当时代号 Black Falcon 的模型，称第一次生成就很惊艳，提示词放在评论区。</td><td width="33%" valign="top"><a href="https://x.com/hq4ai/status/2130162426842845551"><img src="https://pbs.twimg.com/amplify_video_thumb/2130161968917118976/img/lyj3LqUm5nAsev03.jpg" alt="从酒肆打斗到旷野大战的武侠短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hq4ai-845551&amp;lang=zh">从酒肆打斗到旷野大战的武侠短片</a></b><br><sub>Wan · @hq4ai · 🔖 187</sub><br>用 HappyWan 做的 142 秒武侠合作片：红衣人掠过酒旗，在晾挂的布匹间缠斗，后面还有士兵在旷野上与巨型怪物厮杀。作者称单条能直出 45 秒，最多支持 50 张参考图。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=finiyang-424853&amp;lang=zh">雨夜竹林白衣枪客独战刺客</a></b><br><sub>Wan · @FiniYang · 🔖 30</sub><br>暴雨竹林中，白衣枪客独自迎战一群戴斗笠的刺客，25 秒 21:9 武侠打戏。用代号 Black Falcon 的模型纯文字生成，提示词按秒写了 10 个机位。</td><td width="33%" valign="top"><a href="https://x.com/HBCoop_/status/1971230761173828065"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1971230737773805568/pu/img/olicNY9HCjE-UHiJ.jpg" alt="八个视频模型比拼山路飙车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hbcoop_-828065&amp;lang=zh">八个视频模型比拼山路飙车</a></b><br><sub>Wan 2.5 · @HBCoop_ · 🔖 466</sub><br>九宫格里是同一句第一视角飙车提示词跑出的摩托画面（Seedance 那格变成了跟拍视角），分别来自 Wan 2.5、可灵 2.5、Luma Ray3、Veo 3、Seedance Pro、Hailuo 02、Runway Gen-4 和 PixVerse 5，每个最多跑 4 次。提示词就印在画面正中。</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/2016083608503525801"><img src="https://pbs.twimg.com/amplify_video_thumb/2016083529617088513/img/_-vY30DOul7jtYEJ.jpg" alt="单板滑手冲下雪脊跃向金色云海" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-525801&amp;lang=zh">单板滑手冲下雪脊跃向金色云海</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 24</sub><br>Wan 2.6 的五镜头滑雪短片：雪脊上立着的滑板、冲开粉雪、板刃切过冰面的特写、跳崖空中转体，最后在暮色林间停下喘气。分镜提示词在原帖。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/2046684194504351864"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2046684145896583168/pu/img/pbYuGpEOQbACdYNN.jpg" alt="巨型机器人在废墟城市对轰坦克群" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-351864&amp;lang=zh">巨型机器人在废墟城市对轰坦克群</a></b><br><sub>Wan 2.7 · @LudovicCreator · 🔖 21</sub><br>15 秒的 Wan 2.7 大场面：巨大机器人顶着坦克炮火走过残破城区，发射导弹还击，最后镜头升空拉远，俯瞰燃烧的街道。分项提示词在原帖。</td><td width="33%" valign="top"><a href="https://x.com/Just_sharon7/status/2051369789504012382"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2051369562906775552/pu/img/xdvLDjLp0M4AiT-k.jpg" alt="异星天空下的战士与黑色巨狼" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=just_sharon7-012382&amp;lang=zh">异星天空下的战士与黑色巨狼</a></b><br><sub>Wan 2.7 · @Just_sharon7 · 🔖 6</sub><br>约 40 秒的 Wan 2.7 科幻奇幻片段：长发铠甲战士和黑色巨狼聚在翻涌的异星天空下，长矛插进地面迸出电光。原帖提示词按秒安排了每一段。</td><td width="33%" valign="top"><a href="https://x.com/ShamiWeb3/status/2049160690179649937"><img src="https://pbs.twimg.com/amplify_video_thumb/2049147170549567489/img/Rt5S0FqSgeBwRfq9.jpg" alt="喷酒打岩浆巨怪，最后牵走小狗" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=shamiweb3-649937&amp;lang=zh">喷酒打岩浆巨怪，最后牵走小狗</a></b><br><sub>Wan 2.7 · @ShamiWeb3 · 🔖 1</sub><br>10 秒的 Wan 2.7 动作喜剧：女孩喝口酒喷出发光能量球，跃起打爆熔岩巨怪，巨怪缩成小狗被她牵走。分块写的提示词在原帖里。</td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/hellorob/status/1974867680617451748"><img src="https://pbs.twimg.com/amplify_video_thumb/1974867604293525505/img/BLZG7VEcbLf27UIM.jpg" alt="产品口播换固定面孔的并排对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hellorob-451748&amp;lang=zh">产品口播换固定面孔的并排对比</a></b><br><sub>Wan · @hellorob · 🔖 1.7k</sub><br>画面并排对比：Sora 2 先把产品图做成达人口播，再用 Wan Animate 换成选定的 AI 面孔，让同一个出镜人可以反复使用。步骤写在帖子串里。</td><td width="33%" valign="top"><a href="https://x.com/Timmysofine/status/2130077632926548439"><img src="https://pbs.twimg.com/amplify_video_thumb/2130077209524047872/img/nwm93ngaz97IJTH9.jpg" alt="一张本人照片生成街头对口型视频" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=timmysofine-548439&amp;lang=zh">一张本人照片生成街头对口型视频</a></b><br><sub>Wan · @Timmysofine · 🔖 31</sub><br>画面里是作者的 AI 分身，在种着行道树的红砖街区里走着、跑着，笑着对镜头开口。只用一张自己的照片加一段提示词，在 Pika 上用 HappyWan 生成，提示词放在回复里。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/PrometheanAIX/status/2114378955180458476"><img src="https://pbs.twimg.com/amplify_video_thumb/2114372891852537856/img/JEUyIhj0vtdNrers.jpg" alt="手持跟拍曼哈顿夜游，终点是天台" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=prometheanaix-458476&amp;lang=zh">手持跟拍曼哈顿夜游，终点是天台</a></b><br><sub>Wan 3 · @PrometheanAIX · 🔖 1</sub><br>15 秒五场景的 Wan 3 夜游短片：一对男女穿过曼哈顿热闹的街头，上天台和朋友碰杯，以指定图片做首帧。原帖长提示词锁定了长相和穿搭，还要求不配乐。</td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1mYd8BqELa/"><img src="https://i2.hdslb.com/bfs/archive/79d6c00ab5eb27bdb837c42b703f725476d37810.jpg@640w.webp" alt="用手边小物讲人类飞天梦" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1myd8bqela&amp;lang=zh">用手边小物讲人类飞天梦</a></b><br><sub>Wan 2.7 · @冒牌行星 · 🔖 712</sub><br>三分多钟的历史短片，用墨盘里的羽毛、指间的小火箭、笔记本旁的相机这些特写，讲人类上天的千年执念；与通义万相合作，用 Wan 2.7 制作。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/churvikv/status/2115009555364975049"><img src="https://pbs.twimg.com/amplify_video_thumb/2115009204968620032/img/7l8g1eD4AVBw3o2Q.jpg" alt="贴着河面穿越到秋色中的城堡" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=churvikv-975049&amp;lang=zh">贴着河面穿越到秋色中的城堡</a></b><br><sub>Wan 3 · @churvikv · 🔖 4</sub><br>10 秒穿越机视角：贴着碧绿河水掠过秋天的树林，再抬升到洒满阳光的童话城堡。用 Wan 3 和 GPT Image 2.5 Flare 在 ImagineArt 上制作，视频提示词在原帖里。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Just_sharon7/status/2049137646191137137"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2049137278908502016/pu/img/kAETTHLS3LcPSxRP.jpg" alt="红衣女子施法让虎斑猫飘起来" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=just_sharon7-137137&amp;lang=zh">红衣女子施法让虎斑猫飘起来</a></b><br><sub>Wan 2.7 · @Just_sharon7 · 🔖 8</sub><br>约 40 秒的 Wan 2.7 挑战作品：穿红皮衣的女子掌心凝出光球，把一脸不屑的虎斑猫慢动作托到半空。分镜头提示词写在原帖里。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/simonecanciello/status/2125999824369528973"><img src="https://pbs.twimg.com/amplify_video_thumb/2125999509339611137/img/faaVxkQ6lVSdOIB1.jpg" alt="惊讶自拍反应片段，主角可替换" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=simonecanciello-528973&amp;lang=zh">惊讶自拍反应片段，主角可替换</a></b><br><sub>Wan 3.0 · @simonecanciello · 🔖 1.1k</sub><br>戴眼镜的女生对着自拍镜头一脸惊讶。配套做法是先用 GPT Image 2.6 画角色设定图，再让 Wan 3.0 Prime 把视频里的人换成自己的 AI 角色，作者说花费约 0.2 美元。</td><td width="33%" valign="top"><a href="https://x.com/leaf_sanren/status/2132460613477789805"><img src="https://pbs.twimg.com/amplify_video_thumb/2132455861369126912/img/MWPdqE-ZVLX0ns97.jpg" alt="爆款猫咪视频原样换成另一只猫" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leaf_sanren-789805&amp;lang=zh">爆款猫咪视频原样换成另一只猫</a></b><br><sub>Wan · @leaf_sanren · 🔖 331</sub><br>左边是爆款原片，右边换成一只白猫，动作、运镜和剪辑点照搬。用 Codex 里的 GPT-6.3 拆解原片、按猫照做两张定妆照，再调 HappyWan 编辑模式出片，保留原声。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/hulipanpan1/status/2133088103388631281"><img src="https://pbs.twimg.com/amplify_video_thumb/2133087344467337216/img/MrOrbgmFEGbpBLxR.jpg" alt="用自家橘猫翻拍爆款视频" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hulipanpan1-631281&amp;lang=zh">用自家橘猫翻拍爆款视频</a></b><br><sub>Wan · @hulipanpan1 · 🔖 188</sub><br>自家橘猫连同分身在白底上翻拍一条抖音爆款，动作、运镜和原声都照搬。用 GPT-6.3 Astra 根据生活照做两张定妆照，再调 HappyWan 编辑模式生成，花了约 2 美元，完整提示词在帖里。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/op7418/status/1949831628244525088"><img src="https://pbs.twimg.com/amplify_video_thumb/1949830554029080576/img/cFWJC69nl9UMLxgI.jpg" alt="图上写指令，牛群边牧照着动" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=op7418-525088&amp;lang=zh">图上写指令，牛群边牧照着动</a></b><br><sub>Wan 2.2 · @op7418 · 🔖 93</sub><br>先是一段粉色背景的卡通示例，接着是写了编号指令和箭头的雾中牧场图，Wan 2.2 照着让牛往前走、边牧跑出来。作者是在试 Veo 3 刚流行起来的图上标注玩法。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
