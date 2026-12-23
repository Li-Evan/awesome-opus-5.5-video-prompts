# BACH

[← 全部模型](../../README.zh-CN.md) · [English](../../models/bach.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=bach&lang=zh)

> Video Rebirth 的有声视频模型。按文字或首尾帧生成 5–16 秒，带参考素材最长 30 秒，还能改现成视频。

| | |
|---|---|
| **最新版本** | 1.0 Pro |
| **发布时间** | 2026-10 |
| **状态** | 可用 |
| **厂商** | Video Rebirth |
| **哪里能用** | bach.art 网站和 API |
| **价格** | API 每秒 $0.03 / $0.12 / $0.24（480p/1080p/4K） |
| **单条时长** | 5–16 秒；参考生成 4–30 秒 |
| **分辨率** | 480p、1080p、4K |
| **声音** | 原生声音，默认开启 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

Bach-1.0-Pro、-Ads、-Film 参数相同，只是画面风格不同。参考视频的时长也计费。所附提示词指南写于 1.0 Pro 发布之前。

## BACH 提示词怎么写

**公式**

```text
[场景]里，[主体][动作]。镜头：[运镜]。风格：[画面风格]。
```

**要这样写**

- 写清主体、动作、场景、镜头和风格。
- 给了首帧图，重点写要变的部分：动作、镜头、环境。
- 用 @Image1、@Video1、@Audio1 指代素材，写清它们之间的关系。

**别这样写**

- 复述首帧图里已经有的细节。
- 只罗列素材，不说各自干什么用。

[官方提示指南 ↗](https://www.videorebirth.com/blog/bach-image-to-video-prompt-guide) · [BACH ↗](https://www.videorebirth.com/bach)

## 社区案例（3）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/not_fukuda/status/2079229027529941299"><img src="https://pbs.twimg.com/amplify_video_thumb/2079228991870009344/img/ktso-yOnjFtoQLxW?format=webp&amp;name=small" alt="彩色西装女团与银色滚轮包" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=not_fukuda-941299&amp;lang=zh">彩色西装女团与银色滚轮包</a></b><br><sub>BACH 1.0 · @not_fukuda · 🔖 1</sub><br>纯色穿搭的模特们在白色霓虹棚里围着一只银色滚轮包走位摆拍。这条 45 秒视频由 BACH 1.0 一次生成，参考素材里放了十色时尚战队的角色设定图，作者直接发出原始结果。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Naonekozamurai/status/2102536679064256818"><img src="https://pbs.twimg.com/amplify_video_thumb/2102535273028689920/img/KxBM_2iFPzsZkthr?format=webp&amp;name=small" alt="雨夜硬汉败给一只小橘猫" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=naonekozamurai-256818&amp;lang=zh">雨夜硬汉败给一只小橘猫</a></b><br><sub>BACH 1.0 · @Naonekozamurai · 🔖 1</sub><br>雨夜小巷里，一个硬汉哀求对方别用那种眼神看他，挣扎一番后还是抱起了一只小橘猫，配英日双语字幕。全片用 BACH 1.0 生成，是作者参加月度创作挑战的作品。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/PIRESIDO/status/2080581604628390224"><img src="https://pbs.twimg.com/amplify_video_thumb/2080581520264146944/img/LBJ4u23wNTXdw1_u?format=webp&amp;name=small" alt="死神请假一天，世界乱套了" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=piresido-390224&amp;lang=zh">死神请假一天，世界乱套了</a></b><br><sub>BACH · @PIRESIDO · 🔖 2</sub><br>30 秒 3D 动画喜剧：车祸爆炸全成了新闻里的“奇迹”，因为死神正捧着椰子在海边度假。用 BACH 制作，是作者“如果……会怎样”系列的第一集。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
