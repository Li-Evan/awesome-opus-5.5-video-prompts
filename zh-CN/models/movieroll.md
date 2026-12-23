# MovieRoll

[← 全部模型](../../README.zh-CN.md) · [English](../../models/movieroll.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=movieroll&lang=zh)

> 腾讯混元开源的长视频模型。按文字或图片生成最长 1 分钟的 480p 视频，给一串提示词可以让画面接连发生几件事。

| | |
|---|---|
| **最新版本** | Base / Distilled |
| **发布时间** | 2026-11-16 |
| **状态** | 可用 |
| **厂商** | 腾讯混元 |
| **哪里能用** | 代码在 GitHub，权重在 Hugging Face |
| **价格** | 权重免费，自行部署 |
| **单条时长** | 最长 1 分钟 |
| **分辨率** | 480p（864×480），24 fps |
| **声音** | — |
| **输入方式** | 纯文字、图生视频 |

许可不适用于欧盟、英国和韩国。蒸馏版 MovieRoll-Distilled 在 8 GB 以上的消费级显卡上就能出一分钟视频。

## MovieRoll 提示词怎么写

**公式**

```text
[谁在哪里]。[主体外观]。起初[动作]；接着[动作]；同时[持续中的运动]。[背景]。镜头跟随[主体]移动，始终将[主体]保持在画面中央。[景别、角度、光线]。电影级写实摄影风格。
```

**要这样写**

- 写成一整段：英文 150–300 词，或中文 150–350 字。
- 镜头只用固定或跟拍，主体保持居中。
- 写能一直延续下去的动作，按正常速度。
- 多段事件保持同一场景，每段把人和物重新写完整。

**别这样写**

- 写“最后”“终于”这类收尾词。
- 除跟拍以外的摇镜、变焦、环绕等运镜。
- 堆砌“飞快”“疯狂”这类词。

[官方提示指南 ↗](https://github.com/Tencent-Hunyuan/MovieRoll/tree/main/agent/streaming-video-prompt-rewrite) · [MovieRoll ↗](https://tencent-hunyuan.github.io/MovieRoll/)

## 社区案例（1）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=linbin46984-589142&amp;lang=zh">MovieRoll 一分钟长视频演示</a></b><br><sub>MovieRoll Base / Distilled · @LinBin46984 · 🔖 12</sub><br>摄影棚里的女子在一分钟连续画面里依次完成六个动作，最后举起写着 MovieRoll 的牌子；随后是原理图、Base 与 Distilled 两版的片段拼图，以及和其他长视频方法的同题对比。论文合著者 Bin Lin 随北京大学与腾讯混元的开源发布贴出这段视频，多数画面按 2.5 到 4 倍速播放。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
