# SenseNova-Realita

[← 全部模型](../../README.zh-CN.md) · [English](../../models/sensenova-realita.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=sensenova-realita&lang=zh)

> 商汤的实时数字人模型。给一张参考图，就能实时生成会说话的人物，可用文字、音频或参考音色驱动，中途还能换动作。

| | |
|---|---|
| **最新版本** | 1.0 |
| **发布时间** | 2026-12 |
| **状态** | 可用 |
| **厂商** | 商汤 |
| **哪里能用** | 代码和权重开放（GitHub、Hugging Face） |
| **价格** | 权重免费，自行部署 |
| **单条时长** | 连续生成，最长 24 小时 |
| **分辨率** | 768p 或 544p，24 fps |
| **声音** | 生成说话声，口型对得上 |
| **输入方式** | 图生视频、多参考素材 |

代码为 Apache 2.0；权重沿用 MiniMax H3 社区许可（美国、欧盟、英国、韩国需经 MiniMax 授权）。LightX2V 实测中，4 张（544p）或 8 张（768p）RTX 5090 能实时生成；用 FP8 预设时，两个带音频输入的模式单卡也能跑。

## SenseNova-Realita 提示词怎么写

**公式**

```text
global_text: <Subject 1> 是[身份、衣着、构图、光线、背景]。
motion_text: [Shot 1] Static Shot. <Subject 1>，[同样的外观]。[一个动作]并保持住。[不说话 / 说一句台词]，面向镜头。
```

**要这样写**

- 身份、外观、构图、光线、背景写进 global_text，那里不写动作。
- 每段 motion_text 只换动作和台词，其余原样保留。
- 幅度大、轮廓清楚的双臂上身动作最稳。
- 快速换姿势按 17 帧一段切；说话手势用约 3.5 秒一段。

**别这样写**

- 写“像拿着一把剑”这类话，模型常常真画出一把剑。
- 构图或宽袖把手和手肘挡住。

[官方提示指南 ↗](https://github.com/OpenSenseNova/SenseNova-Realita/blob/main/docs/prompt_switching.md) · [SenseNova-Realita ↗](https://www.sensenova.ai/realita)

## 社区案例（4）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=sensetime_ai-065633&amp;lang=zh">深夜陪聊的 AI 主播给他过生日</a></b><br><sub>SenseNova-Realita 1.0 · @SenseTime_AI · 🔖 88</sub><br>回到家的男人窝在沙发上看手机，和 AI 主播从直播间聊到语音连线，说出今天是自己生日，对方端出点着蜡烛的蛋糕祝他生日快乐。这是商汤开源 SenseNova-Realita 时发的故事短片，官方称这个实时音视频模型可以边生成边指挥。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/kiAI_stable/status/2132311112205152542"><img src="https://pbs.twimg.com/amplify_video_thumb/2132310914594742272/img/vs2xhgZkkYORgQ6j?format=webp&amp;name=small" alt="一张插画里的雪之妖精开口说话" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kiai_stable-152542&amp;lang=zh">一张插画里的雪之妖精开口说话</a></b><br><sub>SenseNova-Realita 1.0 · @kiAI_stable · 🔖 3</sub><br>一张动漫插画里的雪之妖精开口说话、做手势，持续 23 秒，角落里放着原图。作者说把插画和日语 TTS 做的声音交给 SenseNova-Realita，按 0.7 秒一段指挥动作，单张云端 RTX PRO 6000 大约两分半出片。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=sensetime_ai-644838&amp;lang=zh">实时听指令换动作的虚拟舞者</a></b><br><sub>SenseNova-Realita · @SenseTime_AI · ♥ 1</sub><br>穿白色上衣和粉色短裤的虚拟舞者随着上方出现的新指令切换动作，商汤用它展示 SenseNova-Realita 不到一秒就能响应新动作。</td><td width="33%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/SenseTime_AI/status/2131413948889174334"><img src="https://pbs.twimg.com/amplify_video_thumb/2131413543455162368/img/MFyX4gGQVV4C59-x?format=webp&amp;name=small" alt="卡通老师带你练咖啡店点单英语" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=sensetime_ai-174334&amp;lang=zh">卡通老师带你练咖啡店点单英语</a></b><br><sub>SenseNova-Realita 1.0 · @SenseTime_AI · ♥ 1</sub><br>名叫 Luna 的 3D 卡通老师带着练咖啡店点单的英语，旁边的面板出选择题、记进度。商汤称这个由 SenseNova-Realita 驱动的老师能在讲解和倾听之间切换，实时回应点击和说话。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
