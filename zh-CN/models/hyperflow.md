# HyperFlow H3

[← 全部模型](../../README.zh-CN.md) · [English](../../models/hyperflow.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=hyperflow&lang=zh)

> Video Rebirth 做的 MiniMax H3 加速版，4–8 步出片，提供 INT8 和 GGUF 权重。按文字、首尾帧或最多 12 个参考素材生成 5–15 秒立体声视频。

| | |
|---|---|
| **最新版本** | Flash |
| **发布时间** | 2026-11 |
| **状态** | 可用 |
| **厂商** | Video Rebirth |
| **哪里能用** | Hugging Face 开放权重；支持 ComfyUI |
| **价格** | 权重免费，自行部署 |
| **单条时长** | 5.2–15 秒 |
| **分辨率** | 默认 1344×768，24 fps |
| **声音** | 32 kHz 立体声 |
| **输入方式** | 纯文字、图生视频、多参考素材 |

沿用 MiniMax H3 许可：欧盟、英国、韩国和美国需先经 MiniMax 授权，产品界面要标明“MiniMax H3”。24 GB 显存可跑；并非 MiniMax 官方产品。

## HyperFlow H3 提示词怎么写

**公式**

```text
[场景]里，[主体][动作]。镜头：[运镜]。声音：[台词、音效、环境声]。
```

**要这样写**

- 主体、动作、场景、镜头、声音写进同一条提示词。
- 参考素材按顺序叫 <Picture 1>、<Video 1>、&lt;Audio 1>。
- 步数：4 步求快，6 步（默认）均衡，8 步求质量。

**别这样写**

- 写负向提示词（模型不用 CFG）。
- 只给音频参考，不带任何图片或视频参考。

[官方提示指南 ↗](https://huggingface.co/VideoRebirthAI/hyperflow-h3-flash#prompts) · [HyperFlow H3 ↗](https://huggingface.co/VideoRebirthAI/hyperflow-h3-flash)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 雨声中厨师推来一碗拉面

两个分句：一个动作加一个声音，音视频模型就能配出对应声响。

```text
A chef slides a steaming bowl of ramen across a wooden counter; rain taps on the window.
```

<details><summary>中文译文</summary>

```text
厨师把一碗热气腾腾的拉面沿木质柜台推过来；雨点敲打着窗户。
```

</details>

<sub>[HyperFlow-H3-Flash repository](https://github.com/Video-Rebirth/hyperflow-h3-flash/blob/dc67ea77de7795a570a41f98dc97e48f66a5828b/README.md?plain=1#L92) · [Apache-2.0](https://github.com/Video-Rebirth/hyperflow-h3-flash/blob/dc67ea77de7795a570a41f98dc97e48f66a5828b/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（7）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/video_rebirth/status/2118729708988969078"><img src="https://pbs.twimg.com/amplify_video_thumb/2118729547126616064/img/RB74bUo6ImtMmYNR?format=webp&amp;name=small" alt="HyperFlow H3 Flash 开源混剪：飞舞、宫殿与歌手" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=video_rebirth-969078&amp;lang=zh">HyperFlow H3 Flash 开源混剪：飞舞、宫殿与歌手</a></b><br><sub>HyperFlow H3 Flash · @video_rebirth · 🔖 544</sub><br>两人在粉色天空中凌空向彼此伸手，盛装的一行人穿过金色大厅，男子握着话筒放声歌唱。这是 Video Rebirth 开源 14B、6 步推理新版本时放出的片子。</td><td width="33%" valign="top"><a href="https://x.com/video_rebirth/status/2101009602943098907"><img src="https://pbs.twimg.com/amplify_video_thumb/2101007001371484160/img/ur_bEsYRJKpFMnA-?format=webp&amp;name=small" alt="HyperFlow 开源混剪：高塔、格斗与舞会" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=video_rebirth-098907&amp;lang=zh">HyperFlow 开源混剪：高塔、格斗与舞会</a></b><br><sub>HyperFlow H3 · @video_rebirth · 🔖 514</sub><br>夜色中有人蹲在塔吊上，动画少女迎战巨汉，戴面具的女子出现在舞会上，画面配着运镜和人物一致性的字幕。这是 Video Rebirth 开源 H3 HyperFlow 时的发布片，模型基于 MiniMax H3。</td><td width="33%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/video_rebirth/status/2114331341806592422"><img src="https://pbs.twimg.com/amplify_video_thumb/2114330231914070016/img/-id25l5Nwnn0QNQW?format=webp&amp;name=small" alt="智能体接力续拍的长片版爱丽丝" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=video_rebirth-592422&amp;lang=zh">智能体接力续拍的长片版爱丽丝</a></b><br><sub>HyperFlow H3 Infinity · @video_rebirth · 🔖 386</sub><br>蓝裙少女漂向发光的洞口，坐进巨大的齿轮，又沿台阶走向云上的花园。HyperFlow Infinity 不断生成镜头、回看、更新记忆，再导下一镜，完整影片长达 60 分钟。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=video_rebirth-801098&amp;lang=zh">黑白酒吧里唯一的一抹红裙</a></b><br><sub>HyperFlow H3 · @video_rebirth · 🔖 13</sub><br>雨水顺着酒吧窗户流下，戴礼帽的男人点起烟，红裙女子走进来，成了黑白画面里唯一的颜色。Video Rebirth 在开源 HyperFlow 时放出了这段官方示例。</td><td width="33%" valign="top"><a href="https://x.com/DeepForest_Inc/status/2118808820013244894"><img src="https://pbs.twimg.com/amplify_video_thumb/2118802491894902786/img/cIkQSCq21HtSPRF2?format=webp&amp;name=small" alt="雨中橱窗人像，25 步对比 6 步" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=deepforest_inc-244894&amp;lang=zh">雨中橱窗人像，25 步对比 6 步</a></b><br><sub>HyperFlow H3 Flash · @DeepForest_Inc · 🔖 486</sub><br>撑透明伞的女子在亮灯的橱窗前转身，左边是 MiniMax-H3 原版，右边是 HyperFlow H3 Flash。作者在 RTX 5090 上实测，5 秒视频分别用了 540 秒和 115 秒。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/comfyui/comments/1y0antl/hyperflow_h3_flash_faster_generation_with_6gb_of/"><img src="https://external-preview.redd.it/YWpzbXdpMnl2azJpMYhC5_PCcLYcls9kZMfjXATEdoxu-FNOPuPNytlnmOqG.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=17b2781d20b6e902fcbe226c8ac64f10ba2ec9f7" alt="6GB显存跑出维京海滩和海港骑行" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=cgpixel23-1y0antl&amp;lang=zh">6GB显存跑出维京海滩和海港骑行</a></b><br><sub>HyperFlow H3 Flash · u/cgpixel23 · ♥ 215</sub><br>蒸馏版 HyperFlow H3 Flash 的测试合集：先依次亮出女子、薄荷绿踏板车和海边小院的图片，再合成她骑车入场的镜头；后面还有冲向长船的维京人、下坡的车手和林中追逐。作者称 6GB 显卡跑 6 步、约 70 万像素，大概要 20 分钟。</td><td width="33%" valign="top"><a href="https://x.com/video_rebirth/status/2104879341155107041"><img src="https://pbs.twimg.com/amplify_video_thumb/2104878977819213824/img/aj-ZuYarSIwkd_jU?format=webp&amp;name=small" alt="高草荒原上的旅人与远方巨龙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=video_rebirth-107041&amp;lang=zh">高草荒原上的旅人与远方巨龙</a></b><br><sub>HyperFlow H3 · @video_rebirth · ♥ 11</sub><br>披斗篷的身影走进齐腰深的草地，前方阴云下巨龙和成群飞兽掠过。这是 HyperFlow 的官方示例，主要展示一致性、运镜和电影质感。</td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
