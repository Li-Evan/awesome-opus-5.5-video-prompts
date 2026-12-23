# Krea Realtime

[← 全部模型](../../README.zh-CN.md) · [English](../../models/krea-realtime.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=krea-realtime&lang=zh)

> Krea 公开权重的 14B 实时视频模型，在 Wan 2.1 基础上改成，边生成边播放（官方称单张 B200 每秒 11 帧，约 1 秒看到第一帧）。生成途中能改提示词，也能给视频或摄像头画面换风格。

| | |
|---|---|
| **最新版本** | 14B |
| **发布时间** | 2025-10-20 |
| **状态** | 可用 |
| **厂商** | Krea |
| **哪里能用** | 权重在 Hugging Face 公开下载；用 Krea 的服务端代码或 diffusers 自己跑 |
| **价格** | 权重免费；显卡自备（建议 40GB 以上显存） |
| **单条时长** | 官方没写时长上限；一段接一段连续生成长视频 |
| **分辨率** | 832×480（Krea 代码里用的尺寸） |
| **声音** | — |
| **输入方式** | 纯文字、图生视频、视频输入与编辑 |

Hugging Face 上权重标的是 Apache-2.0，但 GitHub 里的推理代码是 CC BY-NC-SA 4.0（不许商用），商用前要看清楚。Krea 自己说复杂运镜做不好，出来的结果变化也偏少。拿一张图当开头的功能只在演示服务代码里有，模型页面没提。

## Krea Realtime 提示词怎么写

**公式**

```text
[主体和长相]在[地点][做什么，动作怎么一步步发生]，[场景里还有什么在动]。
[光线、色调、风格]。[景别]，镜头别太复杂。
生成途中再发：[同一段描述，只改一处]。
```

**要这样写**

- 提示词写细，尤其写清楚东西怎么动；写得太简单，画面容易几乎不动。
- 长时间生成时，中途换着说法发新提示词，免得动作来回重复。
- 一次改一点，想过渡顺就把演示页面的 Blend Steps 调大；一下换成完全不同的主体，模型常常不理。
- 它只往回看大约 12 帧，要保持不变的东西，每条新提示词里都得写上。
- 视频改视频可以喂片段、摄像头或画布上的简单图形；Denoising Strength 调得越低，越像原画面。
- 模型页面示范了用 diffusers 挂 Wan 的 LoRA 来固定画风，提示词里要带上它的触发词。

**别这样写**

- 复杂运镜，Krea 自己说这个模型做不好。
- 长时间生成只给一句很短的提示词。

[官方提示指南 ↗](https://www.krea.ai/blog/krea-realtime-14b) · [Krea Realtime ↗](https://huggingface.co/krea/krea-realtime-video)

## 社区案例（4）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/krea_ai/status/1980358158376988747"><img src="https://pbs.twimg.com/amplify_video_thumb/1980348781506723841/img/-eGBvQn6Bxxk-fgI?format=webp&amp;name=small" alt="Krea Realtime 开源发布短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=krea_ai-988747&amp;lang=zh">Krea Realtime 开源发布短片</a></b><br><sub>Krea Realtime 14B · @krea_ai · 🔖 716</sub><br>Krea 的发布短片在红花旁的蜂鸟、紫色花朵特写、林间漂移的红色跑车和黄昏中策马奔驰的披甲骑手之间切换，用字幕卡亮出开放权重、11 帧/秒和 140 亿参数，再切到六宫格画面，最后以 Krea 标志收尾。官方称这是一个由 Wan 2.1 文生视频模型蒸馏的 14B 自回归模型，单张 B200 可达 11 fps。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/fffiloni/status/2070416138513666424"><img src="https://pbs.twimg.com/amplify_video_thumb/2070416127138660352/img/VYzAZntnw0wII4-V?format=webp&amp;name=small" alt="宇航员穿行雾气丛林" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fffiloni-666424&amp;lang=zh">宇航员穿行雾气丛林</a></b><br><sub>Krea Realtime 14B · @fffiloni · 🔖 2</sub><br>身穿白色宇航服的人沿着湿漉漉的小路穿过棕榈和薄雾，一镜到底朝镜头走来。作者发布它时一起放出了自己做的 Krea Realtime Video 文生视频 ZeroGPU Gradio 演示。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ericxtang/status/1997722690921136165"><img src="https://pbs.twimg.com/amplify_video_thumb/1997722014967058432/img/JF5wImAq0haTUPfN?format=webp&amp;name=small" alt="实时生成小狗，加风格 LoRA 前后对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ericxtang-136165&amp;lang=zh">实时生成小狗，加风格 LoRA 前后对比</a></b><br><sub>Krea Realtime 14B · @ericxtang · 🔖 2</sub><br>草坡上的小狗左右两版对照，右边变成了圆润的卡通风。作者在 Daydream Scope 里用 Krea Realtime 14B 套了一个皮克斯风 LoRA。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ErwannMillon/status/1977821340356034663"><img src="https://pbs.twimg.com/amplify_video_thumb/1977821015410610176/img/p6VVWJmMTWzWb8CS?format=webp&amp;name=small" alt="实时画布演示：拖动椭圆控制跑车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=erwannmillon-034663&amp;lang=zh">实时画布演示：拖动椭圆控制跑车</a></b><br><sub>Krea Realtime 14B · @ErwannMillon · 🔖 3</sub><br>在双色画布上拖动一个红色椭圆，旁边生成画面里的红色跑车就慢半拍地跟着在赛道上走。Krea 研究员在发布前一周贴出这段，称是自己训练的 14B 实时视频模型。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
