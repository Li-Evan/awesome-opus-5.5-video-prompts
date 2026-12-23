# Lucy

[← 全部模型](../../README.zh-CN.md) · [English](../../models/lucy.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=lucy&lang=zh)

> Decart 的实时改视频模型。打字说要换什么、加什么、改成什么风格（可附参考图），它直接改实时的 720p 画面。

| | |
|---|---|
| **最新版本** | 2.6 |
| **发布时间** | 2026-11-05 |
| **状态** | 可用 |
| **厂商** | Decart |
| **哪里能用** | Decart API；新账号有免费额度 |
| **价格** | 实时 $0.02/秒（fast 模式 $0.04）；离线任务 $0.04/秒 |
| **单条时长** | 实时流式处理 |
| **分辨率** | 720p |
| **声音** | — |
| **输入方式** | 视频输入与编辑、多参考素材 |

提示词增强默认开启；自锚定功能让长会话不容易跑偏。lucy-latest 指向 2.6。

## Lucy 提示词怎么写

**公式**

```text
[命令词] [改哪里] [改成什么]。The output will show [改后的结果]，[画面里原有的一两样东西]。
```

**要这样写**

- 开头用命令词：换人用 Substitute，换衣服用 Swap，换背景用 Set the background，另有 Add、Replace、Remove、Restyle；再写改哪里、改成什么。
- 写看得见的细节：颜色、材质、数量、位置。
- 提示词别太长：英文约 750 个字符，其他语言可能更少。
- 要改的目标保持在画面里，光线足、容易分辨。
- 给了参考图，也要写清取图里的什么、放到哪里。

**别这样写**

- 要求按顺序做一串动作，或在某一刻做出反应。
- 只靠氛围词、抽象词。

[官方提示指南 ↗](https://docs.platform.decart.ai/models/realtime/lucy-2.6-prompting) · [Lucy ↗](https://decart.ai/lucy)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 动漫上色加霓虹高光

改风格指令一句话写清目标上色方式和高光特点。

```text
Restyle this footage with anime shading and vibrant neon highlights
```

<details><summary>中文译文</summary>

```text
把这段素材改成动漫上色风格，配鲜艳的霓虹高光
```

</details>

<sub>[Decart Python SDK](https://github.com/DecartAI/decart-python/blob/a869a5a11ec3d33d740aa02ec78005a625bf5714/README.md?plain=1#L38) · [MIT](https://github.com/DecartAI/decart-python/blob/a869a5a11ec3d33d740aa02ec78005a625bf5714/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 青橙调色加胶片颗粒

调色直接用行话：青橙调、轻微胶片颗粒。

```text
Add cinematic teal-and-orange grading and gentle film grain
```

<details><summary>中文译文</summary>

```text
加上电影感的青橙调色和轻微胶片颗粒
```

</details>

<sub>[Decart Python SDK](https://github.com/DecartAI/decart-python/blob/a869a5a11ec3d33d740aa02ec78005a625bf5714/README.md?plain=1#L57) · [MIT](https://github.com/DecartAI/decart-python/blob/a869a5a11ec3d33d740aa02ec78005a625bf5714/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 改成定格微缩模型质感

要求画面像定格微缩模型，并补上让它可信的光线。

```text
Restyle the scene to feel like stop-motion miniatures with soft practical lighting
```

<details><summary>中文译文</summary>

```text
把画面改造成定格动画微缩模型的感觉，配柔和的实景光
```

</details>

<sub>[Decart Python SDK](https://github.com/DecartAI/decart-python/blob/a869a5a11ec3d33d740aa02ec78005a625bf5714/examples/queue_example.py#L38) · [MIT](https://github.com/DecartAI/decart-python/blob/a869a5a11ec3d33d740aa02ec78005a625bf5714/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 把参考图的帽子戴到人物头上

有参考图时，文字只需指向它并说明放在哪里。

```text
Add the hat from the reference image to the person
```

<details><summary>中文译文</summary>

```text
把参考图里的帽子戴到人物头上
```

</details>

<sub>[Decart JavaScript SDK](https://github.com/DecartAI/sdk/blob/d74178a2e9d013ae90fb8fcfd8b460ebd1d36277/examples/sdk-core/video/video-to-video.ts#L28) · [MIT](https://github.com/DecartAI/sdk/blob/d74178a2e9d013ae90fb8fcfd8b460ebd1d36277/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 参考图引导的超级英雄装

直接描述想看到的人物而非编辑动作，并搭配参考图实时生效。

```text
A person wearing a superhero costume
```

<details><summary>中文译文</summary>

```text
一个穿着超级英雄服装的人
```

</details>

<sub>[Decart JavaScript SDK](https://github.com/DecartAI/sdk/blob/d74178a2e9d013ae90fb8fcfd8b460ebd1d36277/examples/sdk-core/realtime/lucy-2.1.ts#L41) · [MIT](https://github.com/DecartAI/sdk/blob/d74178a2e9d013ae90fb8fcfd8b460ebd1d36277/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 改成文艺复兴油画风

实时风格迁移只写媒介和时代就够了。

```text
Oil painting, renaissance style
```

<details><summary>中文译文</summary>

```text
油画，文艺复兴风格
```

</details>

<sub>[Decart JavaScript SDK](https://github.com/DecartAI/sdk/blob/d74178a2e9d013ae90fb8fcfd8b460ebd1d36277/examples/sdk-core/realtime/lucy-restyle-basic.ts#L42) · [MIT](https://github.com/DecartAI/sdk/blob/d74178a2e9d013ae90fb8fcfd8b460ebd1d36277/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 肩头添一只绿鹦鹉

新增物体写清颜色、位置和一个小动作，看起来才像活的。

```text
Add a parrot with bright green feathers sitting on the person's shoulder, tilting its head curiously.
```

<details><summary>中文译文</summary>

```text
在人物肩头加一只羽毛鲜绿的鹦鹉，好奇地歪着脑袋。
```

</details>

<sub>[Decart XR for Quest](https://github.com/DecartAI/Decart-XR/blob/c2d78d1a3c6ff08e7aae928b488f8363a3eb308f/DecartAI-Quest-Unity/LocalPackages/com.firedragongamestudio.simplewebrtc/Runtime/Scripts/Connections/WebRTCManager.cs#L155) · [MIT](https://github.com/DecartAI/Decart-XR/blob/c2d78d1a3c6ff08e7aae928b488f8363a3eb308f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 换成冰感铂金发色

改发色时写清色调和反光质感。

```text
Change the hair color to icy platinum blonde, shimmering with metallic sheen.
```

<details><summary>中文译文</summary>

```text
把发色改成冰感铂金色，闪着金属般的光泽。
```

</details>

<sub>[Decart XR for Quest](https://github.com/DecartAI/Decart-XR/blob/c2d78d1a3c6ff08e7aae928b488f8363a3eb308f/DecartAI-Quest-Unity/LocalPackages/com.firedragongamestudio.simplewebrtc/Runtime/Scripts/Connections/WebRTCManager.cs#L156) · [MIT](https://github.com/DecartAI/Decart-XR/blob/c2d78d1a3c6ff08e7aae928b488f8363a3eb308f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 制服换成骑士盔甲

点名要替换的衣物，并补充反光、雕纹等材质细节。

```text
Change the uniform to a medieval knight's armor with metallic reflections and engraved details.
```

<details><summary>中文译文</summary>

```text
把制服换成带金属反光和雕刻细节的中世纪骑士盔甲。
```

</details>

<sub>[Decart XR for Quest](https://github.com/DecartAI/Decart-XR/blob/c2d78d1a3c6ff08e7aae928b488f8363a3eb308f/DecartAI-Quest-Unity/LocalPackages/com.firedragongamestudio.simplewebrtc/Runtime/Scripts/Connections/WebRTCManager.cs#L157) · [MIT](https://github.com/DecartAI/Decart-XR/blob/c2d78d1a3c6ff08e7aae928b488f8363a3eb308f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 换上磨旧的机车皮衣

不止写衣服，还写磨损感、气质和与之相配的天色。

```text
Change the jacket to a leather biker jacket with silver zippers and worn textures, making it look rugged and rebellious under a cloudy sky.
```

<details><summary>中文译文</summary>

```text
把外套换成带银色拉链和磨旧质感的皮质机车夹克，让它在阴云天空下显得粗犷叛逆。
```

</details>

<sub>[Decart XR for Quest](https://github.com/DecartAI/Decart-XR/blob/c2d78d1a3c6ff08e7aae928b488f8363a3eb308f/DecartAI-Quest-Unity/LocalPackages/com.firedragongamestudio.simplewebrtc/Runtime/Scripts/Connections/WebRTCManager.cs#L158) · [MIT](https://github.com/DecartAI/Decart-XR/blob/c2d78d1a3c6ff08e7aae928b488f8363a3eb308f/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 换上白色缎面婚纱

在“换衣服”后面列清面料、版型、袖子、裙摆和光线，比一句“换件衣服”清楚得多。

```text
Change the outfit to a white wedding dress with flowing satin fabric, fitted bodice, lace sleeves, soft pleats, delicate embroidery along the neckline, subtle pearl sheen, floor-length hem, natural studio lighting, and centered composition.
```

<details><summary>中文译文</summary>

```text
把衣服换成白色婚纱：飘逸的缎面、合身的上身、蕾丝袖、柔和的褶子、领口精致刺绣、淡淡的珍珠光泽、拖地长裙摆，自然棚拍光，主体居中构图。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/examples/basic-lucy-edit-dev.json) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。</sub>

### 衬衫换成花纹和服

用 Change 开头改衣服，再补新衣服的版型和面料。

```text
Change the shirt to a kimono with wide sleeves and patterned fabric.
```

<details><summary>中文译文</summary>

```text
把衬衫换成宽袖、花纹布料的和服。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L187) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。</sub>

### 把人换成一只条纹老虎

用 Replace 换掉整个主体，再描述毛色、体格和眼睛。

```text
Replace the person with a tiger, striped orange fur, muscular build, and glowing green eyes.
```

<details><summary>中文译文</summary>

```text
把人换成一只老虎：橙色带条纹的皮毛、健壮的体格、发亮的绿眼睛。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L192) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。</sub>

### 把人换成二维动漫角色

风格词加几个看得见的特征，新角色沿用原来的动作。

```text
Replace the person with an 2D anime character, big eyes, blue gown and battle scars.
```

<details><summary>中文译文</summary>

```text
把人换成一个二维动漫角色：大眼睛、蓝色长袍、带战斗伤疤。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L193) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。</sub>

### 苹果变成发光水晶球

换一个大小差不多的东西，官方说这种替换最稳。

```text
Replace the apple with a glowing crystal ball emitting blue light.
```

<details><summary>中文译文</summary>

```text
把苹果换成一颗发蓝光的水晶球。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L198) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。</sub>

### 夹克改成亮面深红皮

改颜色时带上材质和光泽，让这类不太稳的编辑更准。

```text
Change the jacket color to deep red leather with a glossy finish.
```

<details><summary>中文译文</summary>

```text
把夹克改成表面光亮的深红色皮质。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L203) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。</sub>

### 加一顶镶宝石的金王冠

用 Add 加能戴在身上的道具，写清材质和装饰。

```text
Add a golden crown on the person’s head, decorated with ornate jewels.
```

<details><summary>中文译文</summary>

```text
给人头上加一顶镶满华丽宝石的金色王冠。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L208) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。</sub>

### 阳光海滩变雪原

用 Transform 改整个场景；官方提醒人物长相也可能跟着变。

```text
Transform the sunny beach into a snowy tundra with falling snowflakes.
```

<details><summary>中文译文</summary>

```text
把阳光海滩变成飘着雪花的雪原冻土。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L213) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。</sub>

### 换成穿同款夹克的外星人

句子里保留“同一件皮夹克”，换了人但衣服不变。

```text
Replace the man with an alien wearing the same leather jacket.
```

<details><summary>中文译文</summary>

```text
把这个男人换成穿着同一件皮夹克的外星人。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L103) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。 · [▶ 官方样片](https://github.com/user-attachments/assets/0ac94178-ce03-4e9d-9326-676fe6146bc6)</sub>

### 试穿蓝色牛仔夹克

官方的 Substitute 写法：先说换哪件，再说颜色、材质和版型。

```text
Substitute the current top with a classic blue denim jacket with a relaxed fit
```

<details><summary>中文译文</summary>

```text
把现在的上衣换成一件宽松版经典蓝色牛仔夹克
```

</details>

<sub>[Decart virtual try-on examples](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/README.md?plain=1#L92) · [MIT](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/LICENSE) · 提示词原样取自 README；配合一张服装图，驱动 Lucy 的实时试衣模型。© 2026 Decart AI，MIT。</sub>

### 试穿红格子法兰绒衬衫

写出花纹和面料；不知道对方穿什么，就说 the current top。

```text
Substitute the current top with a red plaid flannel shirt with a relaxed fit
```

<details><summary>中文译文</summary>

```text
把现在的上衣换成一件宽松版红格子法兰绒衬衫
```

</details>

<sub>[Decart virtual try-on examples](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/README.md?plain=1#L120) · [MIT](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/LICENSE) · 提示词原样取自 README；配合一张服装图，驱动 Lucy 的实时试衣模型。© 2026 Decart AI，MIT。</sub>

### 戴上一顶宽檐草帽

身上还没有的东西用 Add，补一个明确的形状特征。

```text
Add a wide-brimmed straw hat to the person's head
```

<details><summary>中文译文</summary>

```text
给人头上加一顶宽檐草帽
```

</details>

<sub>[Decart virtual try-on examples](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/README.md?plain=1#L121) · [MIT](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/LICENSE) · 提示词原样取自 README；配合一张服装图，驱动 Lucy 的实时试衣模型。© 2026 Decart AI，MIT。</sub>

## 社区案例（2）

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/semihdev/status/2085696841782374609"><img src="https://pbs.twimg.com/amplify_video_thumb/2085696441842823169/img/yBtVyFR3T8qzQ_K6?format=webp&amp;name=small" alt="手指框出一张 3D 动画脸" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=semihdev-374609&amp;lang=zh">手指框出一张 3D 动画脸</a></b><br><sub>Lucy 2.5 · @semihdev · 🔖 117</sub><br>对着摄像头用手指比出取景框，只有框里的部分变成 3D 动画电影角色，表情实时跟着走。作者 Semih Kışlar 用一个开源的手指取景框应用试玩了 fal 上的 Lucy 2.5。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Yokohara_h/status/2078133805320380672"><img src="https://pbs.twimg.com/amplify_video_thumb/2078132946201100288/img/JXTU2qNDydQntQIq?format=webp&amp;name=small" alt="一张图，摄像头前秒变虚拟主播" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yokohara_h-380672&amp;lang=zh">一张图，摄像头前秒变虚拟主播</a></b><br><sub>Lucy 2.5 · @Yokohara_h · 🔖 2.4k</sub><br>摄像头里的人实时变成棕发动漫少女，又变成写实的年轻女子，角落小窗保留原始画面。作者试用 Lucy 2.5 Realtime，只给一张图，延迟很低。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
