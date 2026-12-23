# LongCat-Video

[← 全部模型](../../README.zh-CN.md) · [English](../../models/longcat-video.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=longcat-video&lang=zh)

> 美团开源的 136 亿参数视频模型：用文字或图片生成视频，还能一段段往下接，接到几分钟。另有 Avatar 版，给一段声音就能让人物说话或唱歌。

| | |
|---|---|
| **最新版本** | Base + Avatar 1.6 |
| **发布时间** | 2026-11-15 |
| **状态** | 可用 |
| **厂商** | 美团 |
| **哪里能用** | 权重在 Hugging Face 和 ModelScope 公开下载，用 GitHub 代码自己部署 |
| **价格** | 免费（MIT 许可） |
| **单条时长** | 每段约 6 秒，可连着接到约 5 分钟；美团称 Avatar 1.6 能超过 10 分钟 |
| **分辨率** | 先出 480p、15 帧，再精修到 720p、30 帧；Avatar 版为 480p 或 720p |
| **声音** | 基础模型无声；Avatar 版用你给的说话或唱歌音频 |
| **输入方式** | 纯文字、图生视频、视频输入与编辑 |

基础模型（2025-10-25 发布）只出画面、没有声音；要人物说话唱歌，得另下 Avatar 版并自己提供音频。1.6 指的是数字人版本（2026-11-15 发布）。MIT 许可不包含美团的商标和专利授权。

## LongCat-Video 提示词怎么写

**公式**

```text
[画风，如实拍写实]。[主体：长相和穿着]先[第一个动作]，再[下一个动作]。
[背景、天气、光线]。[景别]，镜头[跟拍 / 横摇 / 固定]。

长视频，一段一条提示词：
第 1 条：完整场景和第一个动作。
第 2 条起：[同一个人][下一个动作]。

数字人（另配音频）：
[人物：发型、穿着]在[地点]说话，[表情和手势]。
```

**要这样写**

- 用中文或英文写一整段细描述：画风、人物长相穿着、按顺序的动作、背景和光线。
- 运镜和景别直接点名（横摇、俯仰、变焦、特写），模型训练用的文字说明里就带这些。
- 想让长视频往下演，就一段给一条提示词：第一条把场景写全，后面只写下一个动作。
- 图生视频写详细、写一句话，甚至不写提示词都能跑。
- 做数字人时写明人物在说话，再写长相、动作和场景；写长一点更稳。
- 数字人老重复同一个动作时，把 --ref_img_index 设成 30。

**别这样写**

- 别指望基础模型出声音。
- 用 16 步快速模式时别费劲改反向提示词，这个模式不读它。
- 别在一段里塞很多动作，一段只有 6 秒左右。

[官方提示指南 ↗](https://github.com/meituan-longcat/LongCat-Video) · [LongCat-Video ↗](https://meituan-longcat.github.io/LongCat-Video/)

## 社区案例（4）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Meituan_LongCat/status/1982083998852763838"><img src="https://pbs.twimg.com/amplify_video_thumb/1982076252665126912/img/4hbFcJRqr4aeVQ5J?format=webp&amp;name=small" alt="LongCat-Video 发布：分钟级连续长镜头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=meituan_longcat-763838&amp;lang=zh">LongCat-Video 发布：分钟级连续长镜头</a></b><br><sub>LongCat-Video Base · @Meituan_LongCat · 🔖 189</sub><br>美团开源时放出两段超过四分钟的长镜头（城市夜间车流中的行车视角、金色剧院里独舞的芭蕾舞者），外加机械手在书桌上操作、黄衣女孩以三种画风飞过海滩的短片段。帖子介绍这是一个支持文生视频、图生视频和视频续写的 13.6B 基础模型。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=linoy_tsaban-350157&amp;lang=zh">三张夸张肖像轮流开口聊一只猫</a></b><br><sub>LongCat-Video Avatar 1.6 · @linoy_tsaban · 🔖 18</sub><br>三张造型夸张的肖像（卷发胡子男、猫头女士、大白胡子光头先生）轮流说一句关于丢猫的台词，其余两张同时变暗。作者用 Krea 2 LoRA 做肖像、Drama 3 配音，再用 LongCat-Video-Avatar 1.6 让它们开口。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LatentSpacer/status/2123340773852615150"><img src="https://pbs.twimg.com/amplify_video_thumb/2123340637940445184/img/mtSuMOTpdasOT9TE?format=webp&amp;name=small" alt="黑猩猩电台主播讲解 LongCat Avatar" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=latentspacer-615150&amp;lang=zh">黑猩猩电台主播讲解 LongCat Avatar</a></b><br><sub>LongCat-Video Avatar 1.6 · @LatentSpacer · 🔖 98</sub><br>戴耳机的黑猩猩电台主播主持一档聊“会说话的照片”的深夜热线节目，先后接进两位黑猩猩听众的来电，旁边弹出模型输入和分段接续的示意图。作者把 LongCat Video Avatar 1.6 移植到 ComfyUI，用首帧图、提示词和语音驱动这个说话角色。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=pu-pxj58kF4"><img src="https://i.ytimg.com/vi/pu-pxj58kF4/maxresdefault.jpg" alt="AI 驻唱歌手完整唱完一首歌" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-pu-pxj58kf4&amp;lang=zh">AI 驻唱歌手完整唱完一首歌</a></b><br><sub>LongCat-Video Avatar 1.6 · @Donny M</sub><br>戴眼镜的金发 AI 歌手在烛光酒廊里唱完一首近五分钟的歌，在钢琴旁倚唱、手持话筒坐唱、扶话筒架站唱之间切换。作者称用 Wan2GP 里的 LongCat Avatar 1.6，从五张静帧和分离出的人声生成，分段渲染后在停顿处接起来，烛光闪动是后加的。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
