# Runway GWM Worlds

[← 全部模型](../../README.zh-CN.md) · [English](../../models/runway-gwm.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=runway-gwm&lang=zh)

> Runway 实时世界模型的研究预览版：从一张图或一段视频开场，运行中用文字动作和台词指挥角色和场景。

| | |
|---|---|
| **最新版本** | Worlds 2 |
| **发布时间** | 2026-09-03 |
| **状态** | 预览 |
| **厂商** | Runway |
| **哪里能用** | 研究预览版，需向 Runway 申请 |
| **价格** | 未公布 |
| **单条时长** | 实时生成，没有预设时长 |
| **分辨率** | 720p，24 帧 |
| **声音** | 48kHz 音频，含对白 |
| **输入方式** | 纯文字、图生视频、视频输入与编辑 |

模板按官方介绍的组成部分整理，精确输入格式尚未公布。基于 GWM-1 的实时数字人已可通过 Runway API 使用。

## Runway GWM Worlds 提示词怎么写

**公式**

```text
场景：[环境、布局、材质、光线、环境声]。
角色：[名字]：[外貌和声线]。
规则：[重力和碰撞、能力、镜头视角]。
首帧：[图片]。
动作：
[开始]–[结束] 秒 [角色][做什么]。
[开始]–[结束] 秒 [角色]（台词）“[内容]”
[开始]–[结束] 秒 场景：[发生什么变化]。
```

**要这样写**

- 开头就定好规则：重力、能力、镜头视角。
- 每个动作写明给哪个角色或场景，时间可以重叠。
- 台词也当作一个带时间的动作来写。
- 用首帧或预填视频开场，暂不支持其他参考图。

**别这样写**

- 别猛甩镜头，转太快画面会崩。
- 别指望它长时间记住画面外的细节。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**先设定世界，再写时间上有重叠的动作和一句台词。**

```text
Scene: a small harbour at dusk, wet cobblestones, a wooden jetty, one lamp post; gulls and slapping water.
Subjects: Mara, a ferry keeper in a yellow raincoat with a calm, low voice. Biscuit, her small brown terrier.
Laws: Earth gravity; third-person camera following Mara.
First frame: [your image of the harbour].
Actions:
0–3s Mara looks up and waves.
2–6s Mara (speech) "Last ferry's in ten minutes, love."
5–8s Scene: rain starts and the lamp light shimmers on the stones.
```

[Runway GWM Worlds ↗](https://runway.com/research/introducing-gwm-worlds-2)

## 社区案例（4）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=runwayml-920040&amp;lang=zh">GWM Worlds 2 发布片：边生成边玩</a></b><br><sub>Runway GWM Worlds 2 · @runwayml · 🔖 402</sub><br>画面在一个个标着“由 GWM Worlds 2 生成”的可玩场景之间切换：骑恐龙、雪地摩托、沙漠剑客、废墟里的士兵、玩具赛车。屏幕上叠着方向键、动作时间轴和世界设定文字，展示怎么边生成边操控。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/runwayml/status/1999190929815580731"><img src="https://pbs.twimg.com/amplify_video_thumb/1999184955969064960/img/Ygd599G0ukt7rhBg?format=webp&amp;name=small" alt="初代 GWM Worlds：走进一张场景图" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=runwayml-580731&amp;lang=zh">初代 GWM Worlds：走进一张场景图</a></b><br><sub>Runway GWM Worlds GWM-1 · @runwayml · 🔖 137</sub><br>一串可以四处走动的场景：沙漠吉普、古希腊风格的街道、直升机掠过火山、珊瑚礁、划皮艇、霓虹城市，多数画面叠着方向键。Runway 发布时介绍，给它一张静态场景，它就实时生成能走进去的空间，带几何、光照和物理。</td><td width="33%" valign="top"><a href="https://x.com/c_valenzuelab/status/2095548906281042144"><img src="https://pbs.twimg.com/amplify_video_thumb/2095547675772895235/img/fWdZaVxnZE-XYpRK?format=webp&amp;name=small" alt="按时间轴指令推进的雨中漫步" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=c_valenzuelab-042144&amp;lang=zh">按时间轴指令推进的雨中漫步</a></b><br><sub>Runway GWM Worlds 2 · @c_valenzuelab · 🔖 1.5k</sub><br>女子走在湿漉漉的街上，身旁有清扫工，下方轨道显示当前触发的动作指令。演示的是 GWM Worlds 2 的 WorldPrompt：把持续状态和随时间发生的事件分开描述。</td><td width="33%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/c_valenzuelab/status/2095639005974962554"><img src="https://pbs.twimg.com/amplify_video_thumb/2095638908885188610/img/ntt6q8oao34R_XTf?format=webp&amp;name=small" alt="蓝色玩具大脚车追红车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=c_valenzuelab-962554&amp;lang=zh">蓝色玩具大脚车追红车</a></b><br><sub>Runway GWM Worlds 2 · @c_valenzuelab · 🔖 23</sub><br>这里播放的是蓝色玩具大脚车在低多边形后院赛道上追红车；原帖还有一段绿色史莱姆撞进仓库货架，两段都带 GWM Worlds 2 水印。Runway CEO 说先定义好世界，再用动作指令和镜头来操控。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
