# Runway（Runway）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/runway.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=runway&lang=zh)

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
| **输入方式** | 纯文字, 图生视频, 视频输入与编辑 |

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

本列表按官方写法写的语法示例，效果因次而异。

**先镜头，再主体、动作、场景和光线。**

```text
Low-angle tracking shot: a courier on a yellow bicycle weaves through a flooded market street at dawn, spray fanning from the wheels. Warm light breaks between the awnings, handheld feel.
```

**Aleph 写法：动词开头说结果，再说哪些保持原样。**

```text
Re-light the scene as late evening: the street lamps switch on and the sky turns deep blue. Keep the people, their movement and the framing as they are.
```

[官方提示指南 ↗](https://help.runwayml.com/hc/en-us/articles/47313737321107-Text-to-Video-Prompting-Guide) · [Runway ↗](https://runway.com/research/introducing-runway-gen-4.5)

## 官方公开、可直接复制的提示词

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

## 社区案例（7）

### 🎬 叙事短片与电影感

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/genel_ai/status/2014611775627653487"><img src="https://pbs.twimg.com/amplify_video_thumb/2014610435547574272/img/U8Ffkvh22ChAqOw_.jpg" alt="雪国海岸边的静谧旅途" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=genel_ai-653487&amp;lang=zh">雪国海岸边的静谧旅途</a></b><br><sub>Runway 4.5 · @genel_ai · 🔖 163</sub><br>女子在车里打盹、站在积雪的海边、望向黄昏天色，整体是清冷的电影调色。用 Runway Gen-4.5 图生视频制作，作者称赞运镜和调色，但认为对提示词的遵循和一致性仍有欠缺。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/MayorKingAI/status/2015893708751962176"><img src="https://pbs.twimg.com/amplify_video_thumb/2015893631841009665/img/oDNJo17BFHYYYimZ.jpg" alt="动作大场面两款模型同图对比" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mayorkingai-962176&amp;lang=zh">动作大场面两款模型同图对比</a></b><br><sub>Runway 4.5 · @MayorKingAI · 🔖 174</sub><br>逃离爆炸的士兵、喷火巨龙、电光缠身的石像鬼，上下两格分别是 Kling 2.6 和 Runway Gen-4.5。首帧图用 Nano Banana Pro 生成，帖串里给出九组测试的完整提示词。</td><td width="33%" valign="top"><a href="https://x.com/0xInk_/status/2014248415291715716"><img src="https://pbs.twimg.com/amplify_video_thumb/2014247869830852608/img/7-O6IRwHLMTEOpmg.jpg" alt="纯白空间里骑科幻摩托扬尘" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=0xink_-715716&amp;lang=zh">纯白空间里骑科幻摩托扬尘</a></b><br><sub>Runway 4.5 · @0xInk_ · 🔖 68</sub><br>戴墨镜、穿卫衣的女子伏在科幻摩托上，在纯白背景里扬起大团尘土。这是作者试玩 Runway Gen-4.5 的一段 8 秒镜头。</td><td width="33%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/JoelKwartler/status/1995530996960391612"><img src="https://pbs.twimg.com/amplify_video_thumb/1995530243277533184/img/dYA5H-DY4ILAQdc9.jpg" alt="同样提示词对比两代 Runway" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=joelkwartler-391612&amp;lang=zh">同样提示词对比两代 Runway</a></b><br><sub>Runway 4.5 · @JoelKwartler · 🔖 78</sub><br>鸟、拿着苹果跑步的男人、穿过小镇的火车，上下画面分别是 2023 年的 Gen-2 和 2025 年底的 Gen-4.5。两代用的是同一批简短提示词，直接标在画面上。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/rayisdoingfilm/status/1950923736619610297"><img src="https://pbs.twimg.com/amplify_video_thumb/1950922025796513792/img/SlmG0yqiHFkL2y7n.jpg" alt="蘑菇帽小精灵漫游发光森林" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rayisdoingfilm-610297&amp;lang=zh">蘑菇帽小精灵漫游发光森林</a></b><br><sub>Runway Aleph · @rayisdoingfilm · 🔖 347</sub><br>戴着苔藓蘑菇帽、脸颊发光的黄色小团子在荧光森林里闲逛。整部片子用 Runway Aleph 生成，最初那段素材一直当角色参考。</td><td width="33%" valign="top"><a href="https://x.com/AiFreak_tool/status/2014224727603359951"><img src="https://pbs.twimg.com/amplify_video_thumb/2014222657063976960/img/qHOjoDE02028NNKp.jpg" alt="黄色乌龟趴在云上飞过浮空塔楼" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aifreak_tool-359951&amp;lang=zh">黄色乌龟趴在云上飞过浮空塔楼</a></b><br><sub>Runway 4.5 · @AiFreak_tool · 🔖 53</sub><br>一只黄色卡通乌龟趴在云朵上飞行，身边跟着小鸟伙伴，红砖塔楼悬在云海间。作者在 Runway Gen-4.5 一发布就试用，觉得画质已经接近动画电影。</td><td width="33%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/jerrod_lew/status/1951640088414146688"><img src="https://pbs.twimg.com/amplify_video_thumb/1951639907081863168/img/WzIlLTaFE3Rc5tEd.jpg" alt="用 Aleph 给原片加运镜转场" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jerrod_lew-146688&amp;lang=zh">用 Aleph 给原片加运镜转场</a></b><br><sub>Runway Aleph · @jerrod_lew · 🔖 251</sub><br>左右对照展示爆炸、瀑布和地铁站台三段画面，Runway Aleph 不靠尾帧就把镜头从原视角移到了新角度。作者试的是另一位用户分享的提示词思路。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
