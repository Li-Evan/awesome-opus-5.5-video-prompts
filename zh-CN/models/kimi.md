# Kimi

[← 全部模型](../../README.zh-CN.md) · [English](../../models/kimi.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=kimi&lang=zh)

> 月之暗面最强的开放权重模型，擅长用 Blender、CAD 和游戏引擎做 3D。12 月 22 日发布的 K3.2 Flash 更快、便宜很多，Kimi 各应用里已能用，API 稍后开放。

| | |
|---|---|
| **最新版本** | K3.1 Pro |
| **发布时间** | 2026-10 |
| **状态** | 可用 |
| **厂商** | 月之暗面 |
| **哪里能用** | kimi.ai、Kimi App、Kimi Work、Kimi Code、API kimi-k3.1-pro、开放权重 |
| **价格** | 每百万 token 输入 $2、输出 $10；K3.2 Flash 开放 API 后为 $0.30 / $1.20 |

Kimi 的 3D Make 功能还能把 3D 模型直接导出成视频。

## Kimi 提示词怎么写

**公式**

```text
# 任务
用 [Blender（Python）/ Three.js / Godot] 做一条 [时长] 秒、[尺寸]、[帧率] fps 的视频，交付 MP4。
# 参考
[附草图、图片或视频]，照着它的[造型 / 动作 / 节奏]
# 步骤
1. 排镜头；2. 做素材；3. 做动画；4. 渲静帧检查；5. 渲染并编码。
# 镜头
0-[a] 秒：[…]
[a]-[结尾] 秒：[…]
# 画面文字
"""[原文]"""
```

**要这样写**

- 做 3D 时给草图或参考图，它能从中推断形状和比例。
- 它也能看视频：用文件接口上传一段，让它照着动作来。
- 任务、参考、镜头用标题或三引号分开，步骤逐条列出（官方提示词指南）。
- 打草稿用 low 或 high；最终的 3D 成片用默认的 max。
- 用 K3.2 Flash 时，写清回复要多长、哪些不能动；官方承认它爱啰嗦，有时会越界。

**别这样写**

- 给 K3.1 Pro 传 temperature 或 top_p；这两项是固定的。
- API 里直接填网络图片链接；要转成 base64 或先上传文件。
- 让 K3.2 Flash 跑智能体任务时不划边界。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**按官方建议用标题和三引号分块，用草图把比例定下来。**

```text
# 任务
用 Blender（Python 脚本）做一条 10 秒、1080x1920、30fps 的产品短片：一把手工陶瓷茶壶。
# 参考
附茶壶的正面和侧面草图，按比例建模。
# 镜头
0-3 秒：素坯一点点上釉。
3-8 秒：镜头绕壶一周。
8-10 秒：壶嘴冒出热气，定格。
# 画面文字
"""手作 · 柴烧"""
# 要求
先给三张静帧确认造型，再渲染整片。
```

[官方提示指南 ↗](https://platform.kimi.ai/docs/guide/prompt-best-practice) · [Kimi ↗](https://www.kimi.ai/ai-models/kimi-k3-1-pro)

## 社区案例（8）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=liu8in-776664&amp;lang=zh">K3 复刻的黑底极简发布动效</a></b><br><sub>Kimi 3 · @liu8in · 🔖 877</sub><br>黑底上的白字、方格和线条波形依次亮出长上下文、多模态和“K3 现已开放”。作者让 Kimi K3 用 HyperFrames 复刻设计师 leomeethewoo 的动效，几乎没怎么提示，也没有再手动调整。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/direkturcrypto/status/2116429103645806643"><img src="https://pbs.twimg.com/amplify_video_thumb/2116427706342809600/img/vHEqQYT-layRZrWZ?format=webp&amp;name=small" alt="Remotion 做的印尼语小人短剧" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=direkturcrypto-806643&amp;lang=zh">Remotion 做的印尼语小人短剧</a></b><br><sub>Kimi 3.1 · @direkturcrypto · 🔖 119</sub><br>三分钟左右的印尼语 2D 短剧：圆脑袋小人、分屏、字幕和 AI 配音，由 Kimi K3.1 Pro 在 Hermes 框架里用 Remotion 写成。作者说模型费约 13.3 万印尼盾，另有 ElevenLabs 订阅费。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/Adidotdev/status/2114000799156277357"><img src="https://pbs.twimg.com/amplify_video_thumb/2113999810135273472/img/rx_YMWUW7jMWZasS?format=webp&amp;name=small" alt="纯 SVG 电子管唱机爆炸图" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=adidotdev-277357&amp;lang=zh">纯 SVG 电子管唱机爆炸图</a></b><br><sub>Kimi 3.1 · @Adidotdev · 🔖 16</sub><br>直驱电子管唱机的爆炸拆解动画，全部用等距 SVG 画出，四阶明暗，米色底像技术图版。作者用 Kimi K3.1 加一个 Anatomy skill 做成，不用任何外部素材，约 18 分钟完成。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=shitunote-117349&amp;lang=zh">代码生成清明上河图式汴京市井</a></b><br><sub>Kimi 3.1 · @shitunote · 🔖 10</sub><br>仿《清明上河图》的低多边形汴京：弯曲的河道、虹桥、船只和行人都由 Kimi K3.1 Pro 用 Three.js 写出来，再做成带中文旁白的导览视频。两段提示词都贴在原帖里。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/studio_yebisu/status/2135232298434126133"><img src="https://pbs.twimg.com/amplify_video_thumb/2135231452841435136/img/VJdLhQEMjq0zv9Md?format=webp&amp;name=small" alt="40 个平价智能体拼出的一镜到底" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=studio_yebisu-126133&amp;lang=zh">40 个平价智能体拼出的一镜到底</a></b><br><sub>Kimi 3.2 · @studio_yebisu · 🔖 16</sub><br>60 秒一镜到底的 three.js 微缩世界漫游，零图片、零模型、零实拍。Opus 5.6 当导演，40 个 Kimi K3.2 Flash（最多 29 个同时干活）写出 99% 的场景代码，全程约 1 小时 24 分；按 API 标价，导演花 6539 日元，工人合计 2363 日元。</td><td width="33%" valign="top"><a href="https://x.com/thtbee_/status/2113729972754116779"><img src="https://pbs.twimg.com/amplify_video_thumb/2113727051341697024/img/6K9WQZRrJ3au85r0?format=webp&amp;name=small" alt="3D 机械蜜蜂标本展示网页" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=thtbee_-116779&amp;lang=zh">3D 机械蜜蜂标本展示网页</a></b><br><sub>Kimi 3.1 · @thtbee_ · 🔖 15</sub><br>一个叫 Apis Mechanica 的博物馆风网页，展示玻璃加黄铜质感的机械蜜蜂，部位带标注、翅膀会动。作者说 Kimi K3.1 Pro 用 31 分钟做完，途中还开了子代理。</td><td width="33%" valign="top"><a href="https://x.com/Kmno4Z62942/status/2114311773637734432"><img src="https://pbs.twimg.com/amplify_video_thumb/2114310990406029312/img/NtgYPmyAECPeyImc?format=webp&amp;name=small" alt="两张照片还原自己卧室的 3D 场景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kmno4z62942-734432&amp;lang=zh">两张照片还原自己卧室的 3D 场景</a></b><br><sub>Kimi 3.1 · @Kmno4Z62942 · 🔖 3</sub><br>只给两张照片，Kimi K3.1 Pro 就把作者的房间做成可以转着看的 3D 场景，被子褶皱、家具位置、开着的柜门都对得上。作者判断是模型自己用 Three.js 写的。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=itangieff-893649&amp;lang=zh">纪录片质感的火星飞行之旅</a></b><br><sub>Kimi 3.1 · @ITangieff · 🔖 3</sub><br>一分钟的纪录片风火星飞行：掠过乱石荒原、高耸的尘卷风和极冠上的螺旋冰沟。作者说 Kimi K3.1 不到一小时就做出来了，提示词贴在回复里。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
