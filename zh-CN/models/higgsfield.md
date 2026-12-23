# Higgsfield Cinema Studio

[← 全部模型](../../README.zh-CN.md) · [English](../../models/higgsfield.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=higgsfield&lang=zh)

> 一个做片工作台，底层跑 Seedance 等多家模型，机位、镜头、灯光和节奏都能在菜单里选。Higgsfield 自研的 DoP 只做图生视频，用预设运镜拍 3 秒或 5 秒短片。

| | |
|---|---|
| **最新版本** | 4.0 |
| **发布时间** | 2026-08-12 |
| **状态** | 可用 |
| **厂商** | Higgsfield |
| **哪里能用** | higgsfield.ai 网页版和 API |
| **价格** | 按积分扣费，1080p 5 秒扣 80 积分 |
| **单条时长** | 4–30 秒（DoP 为 3 或 5 秒） |
| **分辨率** | 480p–1080p；API 只有 480p 和 720p |
| **声音** | 默认和画面一起生成，可关闭 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

Cinema Studio 是工具，不是模型；平台上很多模型来自别的公司。

## Higgsfield Cinema Studio 提示词怎么写

**公式**

```text
[景别]：[地点]里的[主角]，[发生什么]。[光从哪里来]。
Shot 1（0.0–[x] 秒）：[动作]。Shot 2（[x]–[y] 秒）：[动作]。
声音：[…]。
```

**要这样写**

- 写清景别，以及观众该盯着谁。
- 提示词要和面板设置对得上：选了逆光（Contre jour），就把光源写在主角身后。
- 要一镜到底就把 Tempo 设成 Single shot。
- 多镜头按时间段分开写，每个镜头一个动作。
- 用 @ 调用存好的人物和场景，参考素材最多 50 个。
- 先用 5 秒短片测试，一次只改一个设置。

**别这样写**

- 别指望写个“电影感”或套个预设就能出好镜头。
- 别相信画面里的文字和标志，发布前逐帧检查。
- 调 API 时别用 @，参考素材要写成 <<&lt;image_1>>> 这种格式。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**面板里配 f/1.4 光圈、Practicals 灯光、Single shot 节奏。**

```text
Medium close-up on a night-shift baker in a dim bakery, flour hanging in the air. She lifts a tray of bread from the oven and smiles as the crust crackles. Warm orange light from the open oven door, the rest of the room cool blue. Audio: crackling crust, oven hum, distant early traffic.
```

[官方提示指南 ↗](https://higgsfield.ai/blog/cinema-studio-4.0-full-tutorial) · [Higgsfield Cinema Studio ↗](https://higgsfield.ai/cinematic-video-generator)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 5 秒动态封面揭幕（模板）

开场无文字，标题、副标语、按钮依次入场，最后精确停在给定尾帧上。

```text
Premium 5-second motion cover reveal, smooth cinematic easing. The scene
starts WITHOUT any text or plates: [SCENE AT START + CONTEXT MOTION — e.g.
"the fluffy lime creature slowly rotates, its fur rippling in the light,
stars drifting"]. Then the title "[TITLE TEXT]" [ENTRANCE MOTION matched to
its typography], the tagline fades up beneath it, and the small rounded pill
button slides in with a soft bounce. All elements ease precisely into their
final positions and the video ends exactly on the provided end frame, holding
still for the last moments. Subtle camera push-in, no flicker, no extra text,
no new objects.
```

<details><summary>中文译文</summary>

```text
高级感 5 秒动态封面揭幕，顺滑的电影级缓动。开场画面里
没有任何文字或色块：[开场画面 + 环境运动——例如
“毛茸茸的青柠色小生物缓缓旋转，绒毛在光里起伏，
星星飘移”]。接着标题“[标题文字]”[与字体气质匹配的
入场动效]，副标语在其下方淡入上浮，小圆角胶囊按钮
带轻柔回弹滑入。所有元素精准缓动到最终位置，视频
严格结束在给定的尾帧上，最后片刻静止不动。轻微的
摄影机推近，无闪烁、无多余文字、无新物体。
```

</details>

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/higgsfield-websites/references/cover-animator.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · 版权归 Higgsfield AI（MIT）；提示词原样摘录（仅去掉引用符号），部分是发给 Higgsfield 代理的需求。另附中文翻译。</sub>

### 锁定机位的精灵动作循环（模板）

首尾用同一帧，再锁死机位、构图和朝向，得到可循环的游戏动作。

```text
<one action>. Camera locked, no camera movement, no zoom, subject stays fully in frame, plain static background. The character performs ONLY this action; nothing else happens. The subject keeps facing the same direction for the entire video.
```

<details><summary>中文译文</summary>

```text
<一个动作>。镜头锁定，不运镜、不变焦，主体始终完整在画面内，纯色静止背景。角色只做这一个动作，别的什么都不发生。整段视频中主体保持面朝同一方向。
```

</details>

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/higgsfield-websites/references/game-2d-animation.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · 版权归 Higgsfield AI（MIT）；提示词原样摘录（仅去掉引用符号），部分是发给 Higgsfield 代理的需求。另附中文翻译。</sub>

### 静态产品图的克制亮相

广告图生视频：一个克制的运镜加“环境动态”，产品不容易变形。

```text
subtle product reveal, camera slowly pulls back, ambient motion
```

<details><summary>中文译文</summary>

```text
低调的产品亮相，摄影机缓缓拉远，带环境动态
```

</details>

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/COOKBOOK.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · 版权归 Higgsfield AI（MIT）；提示词原样摘录（仅去掉引用符号），部分是发给 Higgsfield 代理的需求。另附中文翻译。</sub>

### 手持霓虹雨街（首帧生成）

有首帧时，提示词只补镜头手感和氛围。

```text
cinematic handheld shot, neon rainy street
```

<details><summary>中文译文</summary>

```text
电影感手持镜头，霓虹雨夜街道
```

</details>

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/higgsfield-generate/SKILL.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · 版权归 Higgsfield AI（MIT）；提示词原样摘录（仅去掉引用符号），部分是发给 Higgsfield 代理的需求。另附中文翻译。</sub>

### 草图定位编辑：把外套改红

画图改视频：标注帧和时间点指明位置，文字只说改什么。

```text
make the jacket red
```

<details><summary>中文译文</summary>

```text
把外套改成红色
```

</details>

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/higgsfield-generate/references/workflows.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · 版权归 Higgsfield AI（MIT）；提示词原样摘录（仅去掉引用符号），部分是发给 Higgsfield 代理的需求。另附中文翻译。</sub>

### 一个商品链接出四种 UGC 广告

一句话交代给视频代理：商品链接、四个广告角度、画幅和时长。

```text
Make UGC ads for my product https://shop.example.com/sneakers — try 4 different
angles: organic UGC, unboxing reveal, presenter review, and a TV-spot version.
9:16 for TikTok and Reels. 15 seconds each.
```

<details><summary>中文译文</summary>

```text
给我的产品做 UGC 广告 https://shop.example.com/sneakers ——试 4 个不同
角度：原生 UGC、开箱揭晓、主播测评和电视广告版。
9:16，用于 TikTok 和 Reels。每条 15 秒。
```

</details>

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/COOKBOOK.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · 版权归 Higgsfield AI（MIT）；提示词原样摘录（仅去掉引用符号），部分是发给 Higgsfield 代理的需求。另附中文翻译。</sub>

### 把 PDF 做成西语竖屏讲解

说明源文件、时长、画幅和语言，并要求先看风格再生成。

```text
Turn report.pdf into a one-minute vertical explainer in Spanish. Show me the available styles first.
```

<details><summary>中文译文</summary>

```text
把 report.pdf 做成一分钟的西班牙语竖屏讲解视频。先给我看看有哪些风格可选。
```

</details>

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/COOKBOOK.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · 版权归 Higgsfield AI（MIT）；提示词原样摘录（仅去掉引用符号），部分是发给 Higgsfield 代理的需求。另附中文翻译。</sub>

### 创始人周报口播视频

贴出逐字脚本，设定画幅、背景和语气；占位符处自行填写。

```text
Make a 60-second video of me with this script:

  Hey team — this week we shipped X and started Y. Three things to know:
  one, [...]. Two, [...]. Three, [...]. See you Friday.

Landscape, neutral background, conversational tone.
```

<details><summary>中文译文</summary>

```text
用这段脚本给我做一条 60 秒的视频：

  大家好——这周我们上线了 X，开始做 Y。有三件事要知道：
  第一，[...]。第二，[...]。第三，[...]。周五见。

横屏、中性背景、聊天式语气。
```

</details>

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/COOKBOOK.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · 版权归 Higgsfield AI（MIT）；提示词原样摘录（仅去掉引用符号），部分是发给 Higgsfield 代理的需求。另附中文翻译。</sub>

## 社区案例（4）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/higgsfield_ai/status/1910455736284721499"><img src="https://pbs.twimg.com/amplify_video_thumb/1910454421755994112/img/0ODh8Mh6xmhTHBSf?format=webp&amp;name=small" alt="Higgsfield Mix：一个镜头叠两种运镜" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=higgsfield_ai-721499&amp;lang=zh">Higgsfield Mix：一个镜头叠两种运镜</a></b><br><sub>Higgsfield Cinema Studio DoP · @higgsfield_ai · 🔖 564</sub><br>节奏很快的混剪，画面上标着运镜预设名：从楼体爆炸、推进眼睛、镜头光晕，到延时加 FPV、头顶摇臂接急推这类组合。这是 Higgsfield 在 2025 年 4 月推出 Mix 功能时的演示片，Mix 把几个预设叠进同一个镜头，用的是它自研的图生视频模型 DoP。</td><td width="33%" valign="top"><a href="https://x.com/higgsfield_ai/status/2087609525734183414"><img src="https://pbs.twimg.com/amplify_video_thumb/2087603417481121792/img/A5E88ufd5Bi0Y0g3?format=webp&amp;name=small" alt="Cinema Studio 4 发布片把新功能走一遍" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=higgsfield_ai-183414&amp;lang=zh">Cinema Studio 4 发布片把新功能走一遍</a></b><br><sub>Higgsfield Cinema Studio 4.0 · @higgsfield_ai · 🔖 281</sub><br>开场是剧组在丛林布景里拍吊桥戏，接着依次演示运镜预设、灯光布置、十六进制配色、情绪轮盘，以及把一段 30 秒长镜头往前续出前传、往后续出续集。这是 Higgsfield 官方发布 Cinema Studio 4 时的片子，片头和片尾都打着产品名。</td><td width="33%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=9MlK5VTMD88"><img src="https://i.ytimg.com/vi/9MlK5VTMD88/maxresdefault.jpg" alt="疲惫的上班族开始看见红色" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-9mlk5vtmd88&amp;lang=zh">疲惫的上班族开始看见红色</a></b><br><sub>Higgsfield Cinema Studio 4.0 · @EN FILM.</sub><br>疲惫的东京上班族走在灰蒙蒙的街头，在咖啡馆和一位老人聊过之后，开始留意起身边红色的东西和细小的善意。作者 Hiroki Shioya 称画面全部在 Higgsfield Cinema Studio 里生成，没用任何外部图片或参考素材，只有部分声音来自 Adobe Firefly。</td><td width="33%" valign="top"><a href="https://x.com/Solopopsss/status/2008961579728130159"><img src="https://pbs.twimg.com/amplify_video_thumb/2008961175891968000/img/IP3gSCgOnlnk7Wzd?format=webp&amp;name=small" alt="蛋白质引发的怪诞变异短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=solopopsss-130159&amp;lang=zh">蛋白质引发的怪诞变异短片</a></b><br><sub>Higgsfield Cinema Studio · @Solopopsss · 🔖 133</sub><br>惨白灯光下，招风耳的干瘦男子瞪着眼，桌上一团蛋清状的东西微微颤动，接着出现龇牙的壮硕怪物。作者说这支故意做得很怪的短片全靠 Higgsfield Cinema Studio 完成。</td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
