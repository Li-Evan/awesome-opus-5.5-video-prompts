# SkyReels

[← 全部模型](../../README.zh-CN.md) · [English](../../models/skyreels.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=skyreels&lang=zh)

> 用文字、图片或带标签的参考素材生成 3 到 15 秒视频，声音可选，也能续写和改片。V4 只能在线用，开放权重的最新版是 V3。

| | |
|---|---|
| **最新版本** | V4 |
| **发布时间** | 2026-03-27 |
| **状态** | 可用 |
| **厂商** | 昆仑万维（天工） |
| **哪里能用** | skyreels.ai 网页和 API；V3 权重在 Hugging Face |
| **价格** | 每秒 0.08–0.35 美元；带视频输入为 0.15–0.63 美元 |
| **单条时长** | 3–15 秒 |
| **分辨率** | 480p / 720p / 1080p |
| **声音** | 默认关闭，需手动打开；带参考视频时没有声音 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

开源的 V3 支持 1–4 张参考图生视频、视频续写和数字人口播。

## SkyReels 提示词怎么写

**公式**

```text
@image1 里的[人] 在 [@image2 的场景] [做什么]。
镜头：[景别和运镜]。画面：[光线、质感]。
声音（记得打开）：[环境声、音效]。
```

**要这样写**

- 参考素材用 @ 标签指代，并说清每个用来干什么。
- 要声音就打开 sound，默认是关的。
- 不想提示词被自动扩写，就关掉 prompt_optimizer。
- 动作要卡点时，给关键帧图片标上出现的秒数。
- 模仿动作时写清：动作学哪段视频，人和背景用哪张图。
- 用开源 V3 做切镜续写时，开头加 [ZOOM_IN_CUT] 这类标签。

**别这样写**

- 带了参考视频就别指望有声音。
- 参考视频只能给一段，最长 15 秒。
- 网页端中文超过 1000 字会被拒。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**每个标签都用上、各管一样；记得打开声音。**

```text
The woman in @image1 walks through the night market in @image2, stops at a stall and picks up the paper fan from @image3. Handheld medium shot that follows her, warm lantern light. Sounds of chatter and sizzling food.
```

[SkyReels ↗](https://www.skyreels.ai/)

## 社区案例（1）

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=FaKpfEHijOY"><img src="https://i.ytimg.com/vi/FaKpfEHijOY/maxresdefault.jpg" alt="黑暗中被光束照亮的奇异生物" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-fakpfehijoy&amp;lang=zh">黑暗中被光束照亮的奇异生物</a></b><br><sub>SkyReels · @Mauricio Tonon</sub><br>一组安静的奇异生物，有长着蓝色翅膀的龙、双眼发光的狐猴和通体荧光的水母，各自孤零零地待在近乎全黑的画面里。静帧用 Google Imagen 生成，再用 SkyReels 图生视频，作者说一次都没重抽。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
