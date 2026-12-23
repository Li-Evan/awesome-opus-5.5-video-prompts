# DeepSeek

[← 全部模型](../../README.zh-CN.md) · [English](../../models/deepseek.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=deepseek&lang=zh)

> 开放权重（MIT 协议）。官方称只需很少提示，就能照着视频复刻动态 3D 场景。价格极低，不过官方也承认和顶级闭源模型还有差距。

| | |
|---|---|
| **最新版本** | V4.1 Flash |
| **发布时间** | 2026-09-10 |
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

本站按官方写法写的语法示例，效果因次而异。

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

## 社区案例（7）

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=samibizconsult-906928&amp;lang=zh">一句话炸开成 26 万粒子短片</a></b><br><sub>DeepSeek 4.1 · @SamiBizConsult · 🔖 131</sub><br>屏幕上敲出一句话，随即化作光核、粒子风暴和一座孤碑，最后亮出片名。作者把创意和执行全交给 DeepSeek V4.1 Flash，它用 79 分钟写出 WebGL2 引擎，驱动 26 万粒子并做好同步音效，花费约 0.78 美元。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1XRa56CELL"><img src="https://i1.hdslb.com/bfs/archive/86ec9100841c11bf5e7b980154aa71c2fea2febe.jpg@640w.webp" alt="一句提问走完 DeepSeek 内部全程" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1xra56cell&amp;lang=zh">一句提问走完 DeepSeek 内部全程</a></b><br><sub>DeepSeek 4.1 · @Knappy · 🔖 2.1k</sub><br>6 分多钟的科普片，拿“飞机为什么能产生升力”这个问题当例子，看它依次经过分词、注意力、专家路由、KV 缓存和采样，最后答案逐字蹦出来。画面是 DeepSeek V4.1 Flash 用 Three.js 和 OpenGL 写的。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1E6ng6EE6t"><img src="https://i1.hdslb.com/bfs/archive/a248049e6b44599bce3c979e0a3f0399969e5630.jpg@640w.webp" alt="一条 3D 长街走过深圳 44 年" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1e6ng6ee6t&amp;lang=zh">一条 3D 长街走过深圳 44 年</a></b><br><sub>DeepSeek 4.1 · @MakerJackie · 🔖 46</sub><br>36 秒沿着一条 3D 长街往前走，从 1978 年的渔村一路走到 2024 年的深圳湾天际线。作者说建模、运镜、代码到成片都交给了 DeepSeek V4.1 Flash。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/loktar00/status/2111468860935127532"><img src="https://pbs.twimg.com/amplify_video_thumb/2111468564410486784/img/UTb7y_NklAjM3hTB?format=webp&amp;name=small" alt="微距 3D 蜜蜂爬过向日葵花盘" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=loktar00-127532&amp;lang=zh">微距 3D 蜜蜂爬过向日葵花盘</a></b><br><sub>DeepSeek 4.1 · @loktar00 · 🔖 226</sub><br>微距镜头跟着蜜蜂在花盘上爬动，随后拉远，露出整朵向日葵和柔和的天空。这个 3D 场景是 DeepSeek V4.1 Flash 在 DeepSeek Harness 里一轮做完的。</td><td width="33%" valign="top"><a href="https://x.com/superalesha/status/2111807210976379052"><img src="https://pbs.twimg.com/amplify_video_thumb/2111806666555686912/img/I1EGT3HBzQkztoCF?format=webp&amp;name=small" alt="Blender 火箭从发射台一路飞上太空" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=superalesha-379052&amp;lang=zh">Blender 火箭从发射台一路飞上太空</a></b><br><sub>DeepSeek 4.1 · @superalesha · 🔖 61</sub><br>火箭离开发射台、穿过体积云，最后飞到阳光照亮的地球上空。DeepSeek V4.1 Flash 花近 5 小时搭好 Blender 场景，再用 RTX 3090 渲了 16 小时共 768 帧。</td><td width="33%" valign="top"><a href="https://x.com/MinLiBuilds/status/2125246857760915944"><img src="https://pbs.twimg.com/amplify_video_thumb/2125246417220571136/img/wSkqznQNaNfq-KD6?format=webp&amp;name=small" alt="把梵高《播种者》做成可漫步的 3D 画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=minlibuilds-915944&amp;lang=zh">把梵高《播种者》做成可漫步的 3D 画</a></b><br><sub>DeepSeek · @MinLiBuilds · 🔖 45</sub><br>只靠文字提示把梵高《播种者》做成能走进去互动的画，匿名模型 HungerG 和 DeepSeek-Flash 同条件对比：只有前者做到了草随风摆、撒种惊起乌鸦。两边分别跑了 142 和 101 分钟，全程没人插手。</td>
</tr>
</table>

### 🪞 让 AI 讲自己

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=quimedesu-729941&amp;lang=zh">DeepSeek 唱自己的粒子歌词 MV</a></b><br><sub>DeepSeek 4.1 · @quimedesu · 🔖 6</sub><br>近 5 分钟的歌词动画，大字随节奏逐个点亮，背后是粒子群和光环。DeepSeek V4.1 Flash 写了一首唱自己的歌，并用 JavaScript 做成动画，用掉约 2000 万 token、花费约 0.30 美元；作者在回复里说音乐是 YuE2 生成的。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
