# DeepSeek（DeepSeek）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/deepseek.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=deepseek&lang=zh)

> 开放权重（MIT 协议）。官方称只需很少提示，就能照着视频复刻动态 3D 场景。价格极低，不过官方也承认和顶级闭源模型还有差距。

| | |
|---|---|
| **最新版本** | V4.1 Flash |
| **发布时间** | 2026-12-14 |
| **状态** | 可用 |
| **厂商** | 深度求索 |
| **哪里能用** | DeepSeek 网页版和 App、API deepseek-flash（兼容 OpenAI、Anthropic 格式）、开放权重 |
| **价格** | 平时每百万 token 输入 $0.15、输出 $0.60；高峰时段翻倍 |

## DeepSeek 提示词怎么写

**公式**

```text
任务：用 [Three.js / Blender Python / canvas] 写代码，渲染一条 [时长] 秒、[尺寸]、[帧率] fps 的视频。
参考：[附参考截图]，对齐它的[布局 / 机位 / 配色]。
时间线：
- 0-[a] 秒：[…]
- [a]-[结尾] 秒：[…]
画面文字："[…]"
要求：每一帧只由时间决定（不用定时器，随机数固定种子）；一条命令渲染出 MP4。
检查：渲染第 [t1]、[t2] 秒的静帧，和参考图对比。
```

**要这样写**

- 参考素材发静图：API 收 JPEG、PNG、GIF、WebP 图片，不收视频文件。
- 默认开启思考、强度 high；复杂 3D 场景用 max，小修小改用 low。
- 长场景代码放得下：单次回复最多 384K token。
- 大任务避开高峰：北京时间工作日 9–12 点、14–18 点价格翻倍（法定节假日除外）。
- 官方没有视频提示词指南，按时间分段写需求、加一步静帧检查即可（通用经验）。

**别这样写**

- 直接发参考视频；它只收图片。
- 思考模式下调 temperature，不起任何作用。
- 带参考图却用 V4-Pro；它看不了图。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**中文需求配参考照片，要求渲染结果可复现，并先出静帧对比。**

```text
任务：用 Three.js 写一段 12 秒、1920x1080、30fps 的视频，渲染成 MP4。
参考：附上两张胡同小院的照片，按它们搭布局和光线。
时间线：
0-4 秒：镜头从胡同口推进院门。
4-9 秒：院里石榴树的影子慢慢移动，表示从清晨到傍晚。
9-12 秒：停在黄昏，屋里亮起一盏灯。
画面文字："一天"
要求：每一帧只由时间决定，随机数固定种子；先出两张静帧，和照片对比。
```

[DeepSeek ↗](https://api-docs.deepseek.com/news/news261214/)

## 社区案例（1）

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/MinLiBuilds/status/2125246857760915944"><img src="https://pbs.twimg.com/amplify_video_thumb/2125246417220571136/img/wSkqznQNaNfq-KD6.jpg" alt="把梵高《播种者》做成可漫步的3D画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=minlibuilds-915944&amp;lang=zh">把梵高《播种者》做成可漫步的3D画</a></b><br><sub>DeepSeek · @MinLiBuilds · 🔖 45</sub><br>只靠文字提示把梵高《播种者》做成能走进去互动的画，匿名模型 HungerG 和 DeepSeek-Flash 同条件对比：只有前者做到了草随风摆、撒种惊起乌鸦。两边分别跑了 142 和 101 分钟，全程没人插手。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
