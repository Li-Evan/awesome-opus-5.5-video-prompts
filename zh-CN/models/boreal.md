# Boreal

[← 全部模型](../../README.zh-CN.md) · [English](../../models/boreal.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=boreal&lang=zh)

> Creatify 主打广告的视频模型，在 MiniMax H3 上做后训练。按文字、首尾帧或参考素材生成 1–15 秒有声视频。

| | |
|---|---|
| **最新版本** | H3 |
| **发布时间** | 2026-09-28 |
| **状态** | 可用 |
| **厂商** | Creatify |
| **哪里能用** | Creatify 平台和 API |
| **价格** | 每秒 $0.04 / $0.12 / $0.26（768p/1088p/2K） |
| **单条时长** | 1–15 秒（默认 10 秒） |
| **分辨率** | 768p、1088p、2K |
| **声音** | 有对白和音效 |
| **输入方式** | 纯文字、图生视频、多参考素材 |

旧版 Boreal 在 720p 下最长 60 秒，每秒约 1 美分。走 API 时，只要带参考图或参考视频，价格约为原来的 4 倍。

## Boreal 提示词怎么写

**公式**

```text
[主体][动作]。镜头：[运镜]。[说话人]说“[台词]”。声音：[音效]。
```

**要这样写**

- 写清主体、动作、镜头，以及台词和声音。
- 用参考素材时按类型和顺序称呼：Image 1、Video 1、Audio 1。
- 默认按广告风格改写提示词；做别的内容，把 prompt_enhancement 设成 general 或 none。

[官方提示指南 ↗](https://docs.creatify.ai/api-documentation/boreal/model-boreal-h3) · [Boreal ↗](https://labs.creatify.ai/models/boreal-h3)

## 社区案例（2）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Creatify_Labs/status/2105345755590644058"><img src="https://pbs.twimg.com/amplify_video_thumb/2105345684694331392/img/b81cV-6i8qv-glxa?format=webp&amp;name=small" alt="Creatify 用广告助手做的 Boreal-H3 发布片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=creatify_labs-644058&amp;lang=zh">Creatify 用广告助手做的 Boreal-H3 发布片</a></b><br><sub>Boreal H3 · @Creatify_Labs · 🔖 180</sub><br>46 秒发布片，穿插文字说明：翼装俯冲、水花里的香水瓶、漂移的红色跑车、用平铺产品图做出的运动紧身裤广告、拆成一层层零件的相机镜头、厨房里同一个年轻人的几个镜头、一栋楼从白天到夜晚。快结束时放出和广告助手的对话界面，说整片是它做的，最后一张字卡请观众自己来试。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Creatify_Labs/status/2105345835211030741"><img src="https://pbs.twimg.com/amplify_video_thumb/2105345792877948928/img/1zeNYMmayCtNbU2v?format=webp&amp;name=small" alt="穿翼装跳崖，落地吃热狗" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=creatify_labs-030741&amp;lang=zh">穿翼装跳崖，落地吃热狗</a></b><br><sub>Boreal H3 · @Creatify_Labs · 🔖 5</sub><br>14 秒一镜到底：男子穿翼装跳下悬崖，贴着海面从帆船和游艇中间飞过，落在热闹的沙滩上，走到小推车旁拿起热狗就咬。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
