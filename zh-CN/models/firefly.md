# Adobe Firefly 视频（Adobe Firefly Video）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/firefly.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=firefly&lang=zh)

> Adobe 自家模型能用文字或首尾帧生成约 5 秒的视频，还能照着参考视频复制运镜。Firefly 应用里也能选别家模型。

| | |
|---|---|
| **最新版本** | Video Model |
| **发布时间** | 2025-04-24 |
| **状态** | 可用 |
| **厂商** | Adobe |
| **哪里能用** | Firefly 网页版和 Adobe 软件 |
| **价格** | 套餐每月 9.99 美元起；1080p 每秒扣 100 积分 |
| **单条时长** | 约 5 秒 |
| **分辨率** | 540p / 720p / 1080p，24 帧 |
| **声音** | — |
| **输入方式** | 纯文字、图生视频、多参考素材 |

Adobe 宣称自家视频模型可放心商用。

## Adobe Firefly 视频 提示词怎么写

**公式**

```text
[景别]：[人物] 在 [地点] [动作]，[时间或天气]。[画风、光线、色调、情绪]。[运镜]。
```

**要这样写**

- 写明画风，比如实拍电影感、黏土动画、水彩。
- 动作用具体的动词，写清快慢。
- 用镜头术语：特写、航拍、仰拍、推轨。
- 加上时间或天气来定光线和气氛。
- 画面主体别超过四个。

**别这样写**

- 别只写几个词，官方指南建议至少八个词。
- 别写真人姓名、品牌或别人的版权角色（通用经验）。
- 别指望一次出长片，按 5 秒一个镜头来规划（通用经验）。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**景别、人物、动作、地点时间，最后写画风和运镜。**

```text
Low-angle close-up of a ceramic artist shaping a spinning bowl on a wheel in a sunlit studio, late afternoon. Wet clay glistens, dust motes drift, warm natural light, calm documentary mood. Slow dolly in.
```

[官方提示指南 ↗](https://helpx.adobe.com/firefly/web/work-with-audio-and-video/work-with-video/writing-effective-text-prompts-for-video-generation.html) · [Adobe Firefly Video ↗](https://www.adobe.com/products/firefly/features/ai-video-generator.html)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 沙漠中仰望天空的孤影

孤身人物、辽阔空间加一种明确情绪，就是简洁的电影式开场。

```text
A lone figure stands in the middle of a vast desert, looking up at the sky, with a sense of awe and wonder.
```

<details><summary>中文译文</summary>

```text
一个孤独的身影站在辽阔沙漠中央，抬头仰望天空，满怀敬畏与惊叹。
```

</details>

<sub>[Adobe Firefly API docs](https://github.com/AdobeDocs/ffs-firefly-api/blob/756f0aa144b240e95da40017f17a99d199004f94/static/firefly-api.json#L4461) · [Apache-2.0](https://github.com/AdobeDocs/ffs-firefly-api/blob/756f0aa144b240e95da40017f17a99d199004f94/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（11）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/AdobeVideo/status/1834623180272468006"><img src="https://pbs.twimg.com/media/GXXkDjzWwAEIlnq?format=webp&amp;name=small" alt="Firefly 视频模型预告片" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=adobevideo-468006&amp;lang=zh">Firefly 视频模型预告片</a></b><br><sub>Adobe Firefly Video Model · @AdobeVideo · 🔖 21</sub><br>Adobe 的预告片穿插剪辑室画面、带运镜预设的 Generate Video 界面和多段成片：雨中戴眼镜的女子、野花丛里的狗、驯鹿、水花冻成文字。多段画面标注是 Firefly Video Model 两分钟内生成的真实输出，片中还演示了 Premiere Pro 的生成式扩展。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/florioshi/status/1889674556559745326"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1889674347033358336/pu/img/vymMZdSEWAjinWp2?format=webp&amp;name=small" alt="兜帽女子在林中捧出发光球" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=florioshi-745326&amp;lang=zh">兜帽女子在林中捧出发光球</a></b><br><sub>Adobe Firefly Video · @florioshi · 🔖 1</sub><br>戴深色兜帽的女子站在树林里，把一颗流光溢彩的球捧向镜头。这是作者用 Adobe Firefly 视频模型的首次尝试。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chrisfirst-652419&amp;lang=zh">生成可叠加的胶片漏光素材</a></b><br><sub>Adobe Firefly Video · @chrisfirst · 🔖 3</sub><br>暖色光斑在纯黑底上流动、爆亮，用 Adobe Firefly 视频模型生成，给剪辑师当叠加素材；帖子里附了完整提示词和种子号。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/AdobeVideo/status/1838956684837847412"><img src="https://pbs.twimg.com/media/GYVJWzpXsAAeT9e?format=webp&amp;name=small" alt="沙滩、霓虹和冰晶拼成的字" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=adobevideo-847412&amp;lang=zh">沙滩、霓虹和冰晶拼成的字</a></b><br><sub>Adobe Firefly Video Model · @AdobeVideo · 🔖 5</sub><br>三段文字特效配着逐字打出的提示词播放：湿沙滩上的 LOVE 被海浪抹掉，镜头从 NEON 霓虹招牌拉远露出赛博朋克小巷，冰晶生长拼出 ICE。这是 Adobe 发布的 Firefly Video Model 展示片，三段都没有上传图片，只靠文字生成。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/icreatelife/status/1889672005764407609"><img src="https://pbs.twimg.com/amplify_video_thumb/1889671911916916737/img/C6lDeNBfltS_rJvN?format=webp&amp;name=small" alt="液态金属人像、玫瑰与青苔雕像" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=icreatelife-407609&amp;lang=zh">液态金属人像、玫瑰与青苔雕像</a></b><br><sub>Adobe Firefly Video · @icreatelife · 🔖 105</sub><br>Adobe Firefly 视频模型测试版做的竖屏变形短片：液态银人形、金属玫瑰、爬着苔藓的石膏像依次出现，发布者还给了让物体旋转的提示词小技巧。</td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/icreatelife/status/1833862239100530847"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1833862003636506624/pu/img/gZNVDdFHAIHfRU32?format=webp&amp;name=small" alt="观念自拍照动起来了" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=icreatelife-530847&amp;lang=zh">观念自拍照动起来了</a></b><br><sub>Adobe Firefly Video Model · @icreatelife · 🔖 244</sub><br>梦境画面一个接一个：黄沙建筑前的女子、雕塑头颅里涌出的云、楼间的金属气球、巨龙、黄叶丛中的蓝色手，还有山脊上的红裙身影。摄影师 Kris Kashtanova 用 Firefly Video Model 让自己多年拍的观念自拍照动了起来，片尾也打出了模型名。</td><td width="33%" valign="top"><a href="https://x.com/narenaiweb3/status/1889688444294602973"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1889686729042337792/pu/img/fF3tCnhX_Y2Qtl7C?format=webp&amp;name=small" alt="玫瑰园里花瓣漫天爆开" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=narenaiweb3-602973&amp;lang=zh">玫瑰园里花瓣漫天爆开</a></b><br><sub>Adobe Firefly Video · @narenaiweb3 · 🔖 4</sub><br>前景满是红玫瑰，花瓣突然朝明亮的天空四散飞开。这是作者第一次用 Adobe Firefly 视频模型做的片段。</td><td width="33%" valign="top"><a href="https://x.com/jerrod_lew/status/1889678291960734081"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1889678251729068032/pu/img/TimtZ9kKbLbEyCE-?format=webp&amp;name=small" alt="紫色迷幻云海漫过连绵山脊" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jerrod_lew-734081&amp;lang=zh">紫色迷幻云海漫过连绵山脊</a></b><br><sub>Adobe Firefly Video · @jerrod_lew · ♥ 6</sub><br>洋红色天空下，云雾在蓝紫色山岭间缓缓流动，像梦里的风景。用 Adobe Firefly 视频模型生成。</td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/AdobeVideo/status/1836933328731086890"><img src="https://pbs.twimg.com/media/GX4ZH9xWwAA1Lf2?format=webp&amp;name=small" alt="猫、斗鱼和夜路上的乌龟" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=adobevideo-086890&amp;lang=zh">猫、斗鱼和夜路上的乌龟</a></b><br><sub>Adobe Firefly Video Model · @AdobeVideo · 🔖 4</sub><br>上传一张虎斑猫照片后，画面里的猫回头看一眼再走开；接着红色斗鱼的特写拉远露出珊瑚礁，乌龟在闪着警灯的夜路上爬行。Adobe 称这三段都是 Firefly Video Model 生成的，每段下方显示所用提示词。</td><td width="33%" valign="top"><a href="https://x.com/HBCoop_/status/1889759422739587418"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1889759404083281920/pu/img/pn-iF3GMY724x7Q6?format=webp&amp;name=small" alt="白虎走过亮着路灯的飘雪街道" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hbcoop_-587418&amp;lang=zh">白虎走过亮着路灯的飘雪街道</a></b><br><sub>Adobe Firefly Video · @HBCoop_ · 🔖 61</sub><br>用 Adobe Firefly 视频模型测试版做的图生视频：白虎踩着薄雪，沿亮着老式路灯的湿街道朝镜头走来。</td><td width="33%" valign="top"><a href="https://x.com/Ladida_photo/status/1890063023890673701"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1890062204268883968/pu/img/mMrACj1gRX7FaH0y?format=webp&amp;name=small" alt="巨型棒棒糖的超现实街拍" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ladida_photo-673701&amp;lang=zh">巨型棒棒糖的超现实街拍</a></b><br><sub>Adobe Firefly Video · @Ladida_photo · ♥ 2</sub><br>蓝发、穿波点裙的女子站在欧式街头，巨大的螺旋棒棒糖围在她头边。用 Adobe Firefly 视频模型纯文字生成。</td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
