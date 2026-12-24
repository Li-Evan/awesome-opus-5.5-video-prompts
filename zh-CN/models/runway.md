# Runway

[← 全部模型](../../README.zh-CN.md) · [English](../../models/runway.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=runway&lang=zh)

> Gen-4.5 用文字或图片生成 2 到 10 秒的 720p 视频；Aleph 2.0 按文字指令改现成视频，最长 30 秒。

| | |
|---|---|
| **最新版本** | Gen-4.5, Aleph 2.0 |
| **发布时间** | 2026-05-21 |
| **状态** | 可用 |
| **厂商** | Runway |
| **哪里能用** | runway.com 付费套餐，或 API（gen4.5、aleph2） |
| **价格** | 按年付每月 12 美元起；API 每秒 Gen-4.5 0.12 美元，Aleph 2.0 0.28 美元 |
| **单条时长** | 2–10 秒；Aleph 可改 30 秒内的视频 |
| **分辨率** | 720p；Aleph 最高 1080p |
| **声音** | — |
| **输入方式** | 纯文字、图生视频、视频输入与编辑 |

Runway 自家页面对 Gen-4.5 能不能直接出声说法不一，需要声音的话，先生成一条试试。平台上还能用别家的模型。

## Runway 提示词怎么写

**公式**

```text
文生视频：
[景别]，[运镜]：[主体] 在 [场景] [动作]。[光线、风格和其他细节]。
图生视频：
[主体][动作]。镜头[怎么动]。然后[下一个动作]。
```

**要这样写**

- 文生视频先写景别和运镜，再写主体、动作和场景，最后补细节。
- 图生视频只写怎么动：主体做什么、镜头怎么走，长什么样以图为准。
- 动作有先后时，用 then 或 [00:01] 这样的时间点串起来。
- 用 Aleph 改片时，以 add、remove、change、replace、re-light、re-style 这类动词开头，再说想要的结果。
- 直接写想要什么，少写“不要什么”。

**别这样写**

- 别指望模型理清复杂因果，Runway 自己说过 Gen-4.5 会出现结果先于原因。
- API 提示词别超过 1000 个字符。
- 图生视频时别把图里已有的东西再写一遍。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**先镜头，再主体、动作、场景和光线。**

```text
Low-angle tracking shot: a courier on a yellow bicycle weaves through a flooded market street at dawn, spray fanning from the wheels. Warm light breaks between the awnings, handheld feel.
```

**Aleph 写法：动词开头说结果，再说哪些保持原样。**

```text
Re-light the scene as late evening: the street lamps switch on and the sky turns deep blue. Keep the people, their movement and the framing as they are.
```

[官方提示指南 ↗](https://help.runwayml.com/hc/en-us/articles/47313737321107-Text-to-Video-Prompting-Guide) · [Runway ↗](https://runway.com/research/introducing-runway-gen-4.5)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 35mm 胶片里的雾中灯塔

在场景句末加一个胶片规格（35mm），就定下了影像质感。

```text
A lighthouse in coastal fog as waves crash against the rocks, 35mm film
```

<details><summary>中文译文</summary>

```text
海岸雾气中的灯塔，海浪拍打着礁石，35mm 胶片
```

</details>

<sub>[Runway CLI](https://github.com/runwayml/cli/blob/cab1e43aaf747afb7ee162e95693be52e25e61dc/README.md?plain=1#L105) · [Apache-2.0](https://github.com/runwayml/cli/blob/cab1e43aaf747afb7ee162e95693be52e25e61dc/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 给猫咪视频换上复活节装扮

视频编辑配一张关键帧图，文字只点明要加什么。

```text
Add the easter elements to the cat video
```

<details><summary>中文译文</summary>

```text
给这段猫咪视频加上复活节元素
```

</details>

<sub>[Runway API spec (runwayml/openapi)](https://github.com/runwayml/openapi/blob/0e1a8daa5e22c1b921ac061cc393ad8605e3332c/openapi.with-code-samples.json#L31732) · [Apache-2.0](https://github.com/runwayml/openapi/blob/0e1a8daa5e22c1b921ac061cc393ad8605e3332c/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 宇航员发现异星发光森林

一句故事梗概就是 Runway 多镜头视频配方的全部输入。

```text
A lone astronaut discovers a glowing forest on a distant planet
```

<details><summary>中文译文</summary>

```text
一位孤独的宇航员在遥远星球上发现了一片发光的森林
```

</details>

<sub>[Runway API spec (runwayml/openapi)](https://github.com/runwayml/openapi/blob/0e1a8daa5e22c1b921ac061cc393ad8605e3332c/openapi.with-code-samples.json#L33572) · [Apache-2.0](https://github.com/runwayml/openapi/blob/0e1a8daa5e22c1b921ac061cc393ad8605e3332c/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 镜头拉远，产品闪光

广告图生视频（用 Seedance 2 运行）：一个运镜加产品上的一个小效果。

```text
Camera slowly zooms out, product sparkles
```

<details><summary>中文译文</summary>

```text
镜头缓缓拉远，产品闪闪发光
```

</details>

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-generate-video/SKILL.md?plain=1#L83) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 日落花田里的金毛

Gen-4.5 文生视频：一句话写清主体、动作、地点和光线。

```text
A golden retriever running through a field of wildflowers at sunset
```

<details><summary>中文译文</summary>

```text
一只金毛寻回犬在日落时分的野花田里奔跑
```

</details>

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · 版权归 RunwayML, Inc.（MIT）；提示词从提交 16353db 的 rw-integrate-video 技能代码示例中原样摘录（该技能现已被替换），另附中文翻译。</sub>

### 一阵微风让静图活起来

图生视频：画面内容交给图片，只补一个轻柔的动。

```text
The scene comes to life with gentle wind
```

<details><summary>中文译文</summary>

```text
画面在轻柔的风中活了起来
```

</details>

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · 版权归 RunwayML, Inc.（MIT）；提示词从提交 16353db 的 rw-integrate-video 技能代码示例中原样摘录（该技能现已被替换），另附中文翻译。</sub>

### 缓慢右摇揭示群山

点名一个运镜，并说清它露出什么。

```text
Camera slowly pans right revealing a mountain range
```

<details><summary>中文译文</summary>

```text
摄影机缓缓向右摇，露出一道山脉
```

</details>

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · 版权归 RunwayML, Inc.（MIT）；提示词从提交 16353db 的 rw-integrate-video 技能代码示例中原样摘录（该技能现已被替换），另附中文翻译。</sub>

### 把实拍改成卡通风格

Gen-4 Aleph 视频转视频：对现有画面下一条改风格指令。

```text
Transform into an animated cartoon style
```

<details><summary>中文译文</summary>

```text
变成动画卡通风格
```

</details>

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · 版权归 RunwayML, Inc.（MIT）；提示词从提交 16353db 的 rw-integrate-video 技能代码示例中原样摘录（该技能现已被替换），另附中文翻译。</sub>

### 山间小屋从白天到夜晚

首尾两张图加一句过渡描述（示例是通过 Runway 调用 Seedance 2）。

```text
Smooth transition from day to night in a cozy mountain cabin
```

<details><summary>中文译文</summary>

```text
温馨的山间小屋从白天平滑过渡到夜晚
```

</details>

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · 版权归 RunwayML, Inc.（MIT）；提示词从提交 16353db 的 rw-integrate-video 技能代码示例中原样摘录（该技能现已被替换），另附中文翻译。</sub>

### 竖屏广告里的环绕产品亮相

产品照作参考（Seedance 2）时，文字只写运镜和光线，并让背景中途过渡到生活场景。

```text
Smooth camera orbit around the product, soft studio lighting, clean white background fading to lifestyle setting, elegant product reveal
```

<details><summary>中文译文</summary>

```text
镜头平滑环绕产品，柔和影棚光，干净的白色背景渐变为生活场景，优雅地呈现产品
```

</details>

<sub>[Runway Studio Skills](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/COOKBOOK.md?plain=1#L41) · [MIT](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 黄金时刻推近产品细节

让推镜落在产品细节特写上，给短片一个明确的收尾画面。

```text
Slow dolly push-in on the product, warm golden hour lighting, premium feel, camera settles on a close-up of the product details
```

<details><summary>中文译文</summary>

```text
镜头缓慢推向产品，黄金时刻的暖光，高级质感，最后停在产品细节的特写上
```

</details>

<sub>[Runway Studio Skills](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/COOKBOOK.md?plain=1#L52) · [MIT](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 大理石底座上旋转的产品

方形产品镜头：产品在底座上旋转，光线和背景保持素净。

```text
Product slowly rotating on a marble pedestal, soft ambient light, clean minimal background, studio photography feel
```

<details><summary>中文译文</summary>

```text
产品在大理石底座上缓缓旋转，柔和的环境光，干净极简的背景，影棚摄影质感
```

</details>

<sub>[Runway Studio Skills](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/COOKBOOK.md?plain=1#L63) · [MIT](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 生活场景里的自然使用镜头

生活场景预设要的是自然使用产品，而不是影棚环绕。

```text
Product in a real-world setting, natural lighting, person interacting with the product naturally, warm and inviting atmosphere
```

<details><summary>中文译文</summary>

```text
产品置于真实场景中，自然光，人物自然地使用产品，温暖亲切的氛围
```

</details>

<sub>[Runway Studio Skills](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/COOKBOOK.md?plain=1#L105) · [MIT](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 暗背景科技产品亮相

数码产品预设：深色背景加点缀光，配缓慢推近。

```text
Dramatic lighting on the product, slow camera push-in revealing details, dark background with accent lighting, futuristic feel
```

<details><summary>中文译文</summary>

```text
戏剧性灯光打在产品上，镜头缓慢推近展现细节，深色背景配点缀光，未来感
```

</details>

<sub>[Runway Studio Skills](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/COOKBOOK.md?plain=1#L108) · [MIT](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 挂露珠的护肤品特写

露珠、柔和虚化这类质感细节撑起护肤品的高级感。

```text
Close-up of the product with soft bokeh background, dewdrops on the surface, gentle camera movement, spa-like atmosphere, luxurious
```

<details><summary>中文译文</summary>

```text
产品特写，柔和虚化的背景，表面挂着露珠，镜头轻柔移动，水疗般的氛围，奢华感
```

</details>

<sub>[Runway Studio Skills](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/COOKBOOK.md?plain=1#L111) · [MIT](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 餐桌上热气腾腾的美食

把热气或冷凝水珠写进画面，让食物看起来诱人。

```text
Product on a styled table setting, steam or condensation visible, warm ambient lighting, appetizing presentation, slow camera dolly
```

<details><summary>中文译文</summary>

```text
产品摆在精心布置的餐桌上，可见热气或冷凝水珠，温暖的环境光，令人垂涎的呈现，镜头缓慢推移
```

</details>

<sub>[Runway Studio Skills](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/COOKBOOK.md?plain=1#L114) · [MIT](https://github.com/runwayml/runway-studio-skills/blob/c1c0348fda3acf4ef864393b6485afb4600eedda/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（22）

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=yZefgqg2OU8"><img src="https://i.ytimg.com/vi/yZefgqg2OU8/maxresdefault.jpg" alt="黑色荒漠里披纱女子的无声复仇" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-yzefgqg2ou8&amp;lang=zh">黑色荒漠里披纱女子的无声复仇</a></b><br><sub>Runway · @Alex Naghavi</sub><br>为 Runway Gen:48 比赛在 48 小时内赶出的无对白短片：黑色荒漠里摆开一桌盛宴，一直在付出的披纱女子最终走向复仇。画面用 Midjourney 和 Runway 制作，声音由 Dan Taplin 负责，拿到了比赛的观众票选荣誉。</td><td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=gW34giOGl4g"><img src="https://i.ytimg.com/vi/gW34giOGl4g/maxresdefault.jpg" alt="科幻餐吧里的双人正反打对话戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-gw34giogl4g&amp;lang=zh">科幻餐吧里的双人正反打对话戏</a></b><br><sub>Runway 4 · @Director Dave Clark</sub><br>一男一女在青绿灯光的科幻餐吧里隔桌交谈，像实拍一样用双人、特写和过肩镜头来回覆盖。分镜靠 ChatGPT 帮忙设计，Runway Gen-4 和 Veo 做图生视频，对口型用 Dreamina 或 OmniHuman。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/genel_ai/status/2014611775627653487"><img src="https://pbs.twimg.com/amplify_video_thumb/2014610435547574272/img/U8Ffkvh22ChAqOw_?format=webp&amp;name=small" alt="雪国海岸边的静谧旅途" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=genel_ai-653487&amp;lang=zh">雪国海岸边的静谧旅途</a></b><br><sub>Runway 4.5 · @genel_ai · 🔖 163</sub><br>女子在车里打盹、站在积雪的海边、望向黄昏天色，整体是清冷的电影调色。用 Runway Gen-4.5 图生视频制作，作者称赞运镜和调色，但认为对提示词的遵循和一致性仍有欠缺。</td><td width="50%" valign="top"><a href="https://x.com/TomLikesRobots/status/2015202621728952347"><img src="https://pbs.twimg.com/amplify_video_thumb/2015201026446385152/img/Imz_X76VFlVMxKt1?format=webp&amp;name=small" alt="阳光街道上慢慢消失的少女" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tomlikesrobots-952347&amp;lang=zh">阳光街道上慢慢消失的少女</a></b><br><sub>Runway 4.5 · @TomLikesRobots · 🔖 20</sub><br>动画短片《Missing》：短发少女走在安静的阳光街道上，身影渐渐变得透明。作者从一张图出发，用Nano Banana生成关键帧，再用Runway Gen-4.5做成动态，配乐用Suno。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=3UFU9qoX2Ec"><img src="https://i.ytimg.com/vi/3UFU9qoX2Ec/maxresdefault.jpg" alt="哥特黏土风：寻找奶奶失踪的猫" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-3ufu9qox2ec&amp;lang=zh">哥特黏土风：寻找奶奶失踪的猫</a></b><br><sub>Runway 4 · @Paige Piskin</sub><br>黏土动画质感的无对白短片：一家人到过世奶奶的老宅收拾遗物，小女孩发现一张托付猫咪的字条，又在墓地遇见一只黑猫。作者为 Runway Gen48 比赛花约 4 小时做完，用 Gen-4 的参考图功能生成，角色和场景设计借助了 Krea 与 ChatGPT。</td><td width="50%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/MayorKingAI/status/2015893708751962176"><img src="https://pbs.twimg.com/amplify_video_thumb/2015893631841009665/img/oDNJo17BFHYYYimZ?format=webp&amp;name=small" alt="动作大场面两款模型同图对比" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mayorkingai-962176&amp;lang=zh">动作大场面两款模型同图对比</a></b><br><sub>Runway 4.5 · @MayorKingAI · 🔖 174 · <a href="https://x.com/MayorKingAI/status/2015893775290335252">提示词 ↗</a></sub><br>逃离爆炸的士兵、喷火巨龙、电光缠身的石像鬼，上下两格分别是 Kling 2.6 和 Runway Gen-4.5。首帧图用 Nano Banana Pro 生成，帖串里给出九组测试的完整提示词。</td><td width="50%" valign="top"><a href="https://x.com/0xInk_/status/2014248415291715716"><img src="https://pbs.twimg.com/amplify_video_thumb/2014247869830852608/img/7-O6IRwHLMTEOpmg?format=webp&amp;name=small" alt="纯白空间里骑科幻摩托扬尘" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=0xink_-715716&amp;lang=zh">纯白空间里骑科幻摩托扬尘</a></b><br><sub>Runway 4.5 · @0xInk_ · 🔖 68</sub><br>戴墨镜、穿卫衣的女子伏在科幻摩托上，在纯白背景里扬起大团尘土。这是作者试玩 Runway Gen-4.5 的一段 8 秒镜头。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/1971230761173828065"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1971230737773805568/pu/img/olicNY9HCjE-UHiJ?format=webp&amp;name=small" alt="八个视频模型比拼山路飙车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-828065&amp;lang=zh">八个视频模型比拼山路飙车</a></b><br><sub>Wan 2.5 · @HBCoop_ · 🔖 466 · <a href="https://x.com/HBCoop_/status/1971230761173828065">提示词 ↗</a></sub><br>九宫格里是同一句第一视角飙车提示词跑出的摩托画面（Seedance 那格变成了跟拍视角），分别来自 Wan 2.5、可灵 2.5、Luma Ray3、Veo 3、Seedance Pro、Hailuo 02、Runway Gen-4 和 PixVerse 5，每个最多跑 4 次。提示词就印在画面正中。</td><td width="50%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/JoelKwartler/status/1995530996960391612"><img src="https://pbs.twimg.com/amplify_video_thumb/1995530243277533184/img/dYA5H-DY4ILAQdc9?format=webp&amp;name=small" alt="同样提示词对比两代 Runway" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=joelkwartler-391612&amp;lang=zh">同样提示词对比两代 Runway</a></b><br><sub>Runway 4.5 · @JoelKwartler · 🔖 78 · <a href="https://x.com/JoelKwartler/status/1995530996960391612">提示词 ↗</a></sub><br>鸟、拿着苹果跑步的男人、穿过小镇的火车，上下画面分别是 2023 年的 Gen-2 和 2025 年底的 Gen-4.5。两代用的是同一批简短提示词，直接标在画面上。</td><td width="50%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Diesol/status/2015465756482564295"><img src="https://pbs.twimg.com/amplify_video_thumb/2015465267791327232/img/Qm7wqkf7ZM799_VU?format=webp&amp;name=small" alt="平行时空里的1984年火星" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=diesol-564295&amp;lang=zh">平行时空里的1984年火星</a></b><br><sub>Runway 4.5 · @Diesol · 🔖 101</sub><br>约两分钟的复古未来火星世界观短片：坠毁的飞船残骸、岩洞里的小队、红色尘雾中独行的人影。作者用Runway Gen-4.5把静帧做成动态。</td><td width="50%" valign="top"><a href="https://x.com/KanaWorks_AI/status/1968937683415408677"><img src="https://pbs.twimg.com/amplify_video_thumb/1968935212735414273/img/lNXUMJxK8ywjqEEC?format=webp&amp;name=small" alt="六个模型同画星空天马群" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kanaworks_ai-408677&amp;lang=zh">六个模型同画星空天马群</a></b><br><sub>Luma Ray 3 · @KanaWorks_AI · 🔖 37 · <a href="https://x.com/KanaWorks_AI/status/1968937683415408677">提示词 ↗</a></sub><br>白色天马群踏着发光的海面冲向星空，分别由 Ray3、可灵 2.1、Hailuo 02、Veo 3、Runway Gen-4 和 Seedance Pro 1 用同一提示词、同一首帧生成，各跑 5 次只放最好的一条。</td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/rayisdoingfilm/status/1950923736619610297"><img src="https://pbs.twimg.com/amplify_video_thumb/1950922025796513792/img/SlmG0yqiHFkL2y7n?format=webp&amp;name=small" alt="蘑菇帽小精灵漫游发光森林" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rayisdoingfilm-610297&amp;lang=zh">蘑菇帽小精灵漫游发光森林</a></b><br><sub>Runway Aleph · @rayisdoingfilm · 🔖 347</sub><br>戴着苔藓蘑菇帽、脸颊发光的黄色小团子在荧光森林里闲逛。整部片子用 Runway Aleph 生成，最初那段素材一直当角色参考。</td><td width="50%" valign="top"><a href="https://x.com/AiFreak_tool/status/2014224727603359951"><img src="https://pbs.twimg.com/amplify_video_thumb/2014222657063976960/img/qHOjoDE02028NNKp?format=webp&amp;name=small" alt="黄色乌龟趴在云上飞过浮空塔楼" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aifreak_tool-359951&amp;lang=zh">黄色乌龟趴在云上飞过浮空塔楼</a></b><br><sub>Runway 4.5 · @AiFreak_tool · 🔖 53</sub><br>一只黄色卡通乌龟趴在云朵上飞行，身边跟着小鸟伙伴，红砖塔楼悬在云海间。作者在 Runway Gen-4.5 一发布就试用，觉得画质已经接近动画电影。</td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=zT--pV0gMf8"><img src="https://i.ytimg.com/vi/zT--pV0gMf8/maxresdefault.jpg" alt="一段语音备忘录变成河中巨鳗喜剧" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-zt--pv0gmf8&amp;lang=zh">一段语音备忘录变成河中巨鳗喜剧</a></b><br><sub>Runway 4.5 · @daito manabe</sub><br>只给了一段 iPhone 语音和一句要求，Codex 配合自定义技能写脚本、调用 Runway Gen-4.5 接口生成画面、压上日语字幕再传到 YouTube，全程没有逐镜头手剪。片子从夜里河道捕鱼和水中巨鳗讲起，最后落到一桌人一本正经品尝“中目黑产”美味的冷笑话。</td><td width="50%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=coffeevectors-462178&amp;lang=zh">手机表演驱动Veo场景里的角色</a></b><br><sub>Runway Act Two · @CoffeeVectors · 🔖 397</sub><br>Veo 3生成的红光走廊场景里，女角色的脸部表演换成了作者用iPhone自拍的特写，由Runway Act Two驱动，声音经ElevenLabs变声，并附原片对照。</td><td width="50%" valign="top"><a href="https://x.com/rayisdoingfilm/status/1951644970785353784"><img src="https://pbs.twimg.com/amplify_video_thumb/1951644029541564416/img/h6ebB0ZxXq_GW4P-?format=webp&amp;name=small" alt="画条红线指挥森林小精灵走位" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rayisdoingfilm-353784&amp;lang=zh">画条红线指挥森林小精灵走位</a></b><br><sub>Runway Aleph · @rayisdoingfilm · 🔖 329</sub><br>给 Runway Aleph 一段原视频，再附一张画了红线的草图，小生物就沿着红线走位；提示词很短，放在回复里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=eOsTHYMv8xs"><img src="https://i.ytimg.com/vi/eOsTHYMv8xs/maxresdefault.jpg" alt="一个素材镜头扩出蒙面司机短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-eosthymv8xs&amp;lang=zh">一个素材镜头扩出蒙面司机短片</a></b><br><sub>Runway Aleph · @Sachin Shrestha</sub><br>只有开头的街景是 Pexels 素材，之后雨中的黑色 SUV、蒙面司机、快餐车道的点餐机和黄昏里戴眼镜的司机，都由 Runway Aleph 生成。作者说这只是初版，认为这种做法适合做粗剪和特效预演。</td><td width="50%" valign="top"><a href="https://x.com/jerrod_lew/status/1951640088414146688"><img src="https://pbs.twimg.com/amplify_video_thumb/1951639907081863168/img/WzIlLTaFE3Rc5tEd?format=webp&amp;name=small" alt="用 Aleph 给原片加运镜转场" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jerrod_lew-146688&amp;lang=zh">用 Aleph 给原片加运镜转场</a></b><br><sub>Runway Aleph · @jerrod_lew · 🔖 251</sub><br>左右对照展示爆炸、瀑布和地铁站台三段画面，Runway Aleph 不靠尾帧就把镜头从原视角移到了新角度。作者试的是另一位用户分享的提示词思路。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/oFaleco/status/1950133789407019427"><img src="https://pbs.twimg.com/amplify_video_thumb/1950133268713517056/img/SN8UghFGDG0vS57w?format=webp&amp;name=small" alt="两段公园实拍，一句话换出八种场景" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ofaleco-019427&amp;lang=zh">两段公园实拍，一句话换出八种场景</a></b><br><sub>Runway Aleph · @oFaleco · 🔖 156</sub><br>作者抢先试用 Runway Aleph，视频上半是改后画面和指令，下半是原片：老人散步和男子坐长椅两段实拍，各换了四种场景。有雷雨、雪景、夕阳、春日花丛，也有迷幻世界、废墟和战火。</td><td width="50%" valign="top"><a href="https://x.com/simeonnz/status/1953058182450037036"><img src="https://pbs.twimg.com/amplify_video_thumb/1953057265663320064/img/mKfKFSlpCOMAU3W6?format=webp&amp;name=small" alt="首帧画标注，给水下镜头加彩色烟团" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=simeonnz-037036&amp;lang=zh">首帧画标注，给水下镜头加彩色烟团</a></b><br><sub>Runway Aleph · @simeonnz · 🔖 110 · <a href="https://x.com/simeonnz/status/1953058182450037036">提示词 ↗</a></sub><br>潜水者坐在水下遗迹前，Runway Aleph 照着画在首帧上的标注，往原片里加进紫色和橙色的烟团。标注图和原片在回复里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/jerrod_lew/status/2058291000561566134"><img src="https://pbs.twimg.com/amplify_video_thumb/2058290945796517888/img/T6zMrWqENzvkUpOK?format=webp&amp;name=small" alt="一段滑板动作换了几个世界" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jerrod_lew-566134&amp;lang=zh">一段滑板动作换了几个世界</a></b><br><sub>Runway Aleph 2 · @jerrod_lew · 🔖 29</sub><br>同一个滑板女孩，先滑在黄昏的公路上，又在林间小路上被猛兽尾随，还踩着发光悬浮板掠过海面。作者说 Aleph 2 可以从任意一帧改起：先用 Nano Banana 2 按提示词重画这一帧，再把改动套到整段视频上。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/MartinNebelong/status/1951684278951268674"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1951684185287979008/pu/img/aMtK4WlRyJ1JQOKc?format=webp&amp;name=small" alt="手捏雕塑变身写实老渔夫小故事" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=martinnebelong-268674&amp;lang=zh">手捏雕塑变身写实老渔夫小故事</a></b><br><sub>Runway Aleph · @MartinNebelong · 🔖 23</sub><br>作者把自己在 Dreams 里捏的粗雕塑交给 Runway Aleph，改成丛林老人，再改成风浪里的渔夫，随后他出现在汽车旅馆的电视上、在码头接受采访，画面字幕逐段交代变化。前两版和原雕塑上下对照，细节用 Sora 视频到视频补过，作者在回复里说口型是用 Runway Act-Two 做的。</td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
