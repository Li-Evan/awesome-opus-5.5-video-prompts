# DeepSeek

[← 全部模型](../../README.zh-CN.md) · [English](../../models/deepseek.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=deepseek&lang=zh)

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

## 社区案例（20）

### ✨ 动效设计与作品集

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=samibizconsult-906928&amp;lang=zh">一句话炸开成 26 万粒子短片</a></b><br><sub>DeepSeek 4.1 · @SamiBizConsult · 🔖 131</sub><br>屏幕上敲出一句话，随即化作光核、粒子风暴和一座孤碑，最后亮出片名。作者把创意和执行全交给 DeepSeek V4.1 Flash，它用 79 分钟写出 WebGL2 引擎，驱动 26 万粒子并做好同步音效，花费约 0.78 美元。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1mLJe6fE8i/"><img src="https://i1.hdslb.com/bfs/archive/fb0bd629a63364edfa8c4cc88821665090e9b03c.jpg@640w.webp" alt="一段提示词生成的动效作品集" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1mlje6fe8i&amp;lang=zh">一段提示词生成的动效作品集</a></b><br><sub>DeepSeek 4.1 · @comboxx · 🔖 19 · <a href="https://www.bilibili.com/video/BV1mLJe6fE8i/">提示词 ↗</a></sub><br>15 秒动效作品集，金属质感大字配原创音乐，60fps 共 900 帧。DeepSeek V4.1 Flash 在 DeepSeek Harness 的 High 模式下，只凭一段开放式要求就做了出来。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=itsmeajaykv-718958&amp;lang=zh">纯网页代码做的产品动效广告</a></b><br><sub>DeepSeek 4.1 · @ItsmeAjayKV · 🔖 6</sub><br>给虚构产品做的几支动效广告：消宝石游戏、AI 规划助手和流媒体片单，全部用 SVG、CSS 和 HTML 写成。</td><td width="50%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1XRa56CELL"><img src="https://i1.hdslb.com/bfs/archive/86ec9100841c11bf5e7b980154aa71c2fea2febe.jpg@640w.webp" alt="一句提问走完 DeepSeek 内部全程" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1xra56cell&amp;lang=zh">一句提问走完 DeepSeek 内部全程</a></b><br><sub>DeepSeek 4.1 · @Knappy · 🔖 2.1k</sub><br>6 分多钟的科普片，拿“飞机为什么能产生升力”这个问题当例子，看它依次经过分词、注意力、专家路由、KV 缓存和采样，最后答案逐字蹦出来。画面是 DeepSeek V4.1 Flash 用 Three.js 和 OpenGL 写的。</td><td width="50%" valign="top"><a href="https://x.com/MiaAI_lab/status/2133919984791278036"><img src="https://pbs.twimg.com/amplify_video_thumb/2133919195985276928/img/DM520avsihyE9Vpp?format=webp&amp;name=small" alt="纯着色器讲述阳光到极光的旅程" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=miaai_lab-278036&amp;lang=zh">纯着色器讲述阳光到极光的旅程</a></b><br><sub>DeepSeek 4.1 · @MiaAI_lab · 🔖 78 · <a href="https://x.com/MiaAI_lab/status/2133920460622422022">提示词 ↗</a></sub><br>84 秒科普短片：从太阳发出的光讲起，经过地球磁场，最后落在湖面上空的极光。画面全由 GLSL 着色器算出，声音用正弦波和噪声合成，在本地机器上渲染成 4K。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV18rnw61EaA/"><img src="https://i1.hdslb.com/bfs/archive/5793347342f009692d86fa29267f3f9c6e693dd1.jpg@640w.webp" alt="代码做动效视频的原理讲解动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv18rnw61eaa&amp;lang=zh">代码做动效视频的原理讲解动画</a></b><br><sub>DeepSeek 4.1 · @能工智人永不为奴 · 🔖 3.6k</sub><br>用扁平动效和 Q 版吉祥物讲解如何靠代码生成动效视频。分镜与审美由 Claude Opus 5.5 把关，代码编写和渲染交给 DeepSeek V4.1 Flash，整片花费 14.69 元、约 30 分钟。</td><td width="50%"></td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1E6ng6EE6t"><img src="https://i1.hdslb.com/bfs/archive/a248049e6b44599bce3c979e0a3f0399969e5630.jpg@640w.webp" alt="一条 3D 长街走过深圳 44 年" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1e6ng6ee6t&amp;lang=zh">一条 3D 长街走过深圳 44 年</a></b><br><sub>DeepSeek 4.1 · @MakerJackie · 🔖 46</sub><br>36 秒沿着一条 3D 长街往前走，从 1978 年的渔村一路走到 2024 年的深圳湾天际线。作者说建模、运镜、代码到成片都交给了 DeepSeek V4.1 Flash。</td><td width="50%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ivanfioravanti-456374&amp;lang=zh">照着一张图复刻 Blender 灯火夜景</a></b><br><sub>DeepSeek 4.1 · @ivanfioravanti · 🔖 28 · <a href="https://x.com/ivanfioravanti/status/2119810955219456374">提示词 ↗</a></sub><br>只给一张参考图，DeepSeek 写 Python 在 Blender 里程序化搭出水边楼阁、灯笼、树和水波，渲染出 12 秒航拍镜头，没用贴图和现成模型。</td><td width="50%" valign="top"><a href="https://x.com/loktar00/status/2111468860935127532"><img src="https://pbs.twimg.com/amplify_video_thumb/2111468564410486784/img/UTb7y_NklAjM3hTB?format=webp&amp;name=small" alt="微距 3D 蜜蜂爬过向日葵花盘" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=loktar00-127532&amp;lang=zh">微距 3D 蜜蜂爬过向日葵花盘</a></b><br><sub>DeepSeek 4.1 · @loktar00 · 🔖 226</sub><br>微距镜头跟着蜜蜂在花盘上爬动，随后拉远，露出整朵向日葵和柔和的天空。作者称这是 DeepSeek V4.1 Flash 在 DeepSeek Harness 里一轮做完的，画面上的标签写的是 V4 Flash。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/deepseek_ai/status/2132452701372125495"><img src="https://pbs.twimg.com/amplify_video_thumb/2132451561867767809/img/HTD29DG4hKewj25z?format=webp&amp;name=small" alt="鎏金鹈鹕骑单车的 3D 展示页" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=deepseek_ai-125495&amp;lang=zh">鎏金鹈鹕骑单车的 3D 展示页</a></b><br><sub>DeepSeek 4.1 · @deepseek_ai · 🔖 219</sub><br>DeepSeek 演示 V4.1-Flash-1214 照着少量参考用代码复现动态场景：金属质感的鹈鹕骑着自行车，像展品一样陈列，配着中文标题。</td><td width="50%" valign="top"><a href="https://x.com/deepseek_ai/status/2111375646223933650"><img src="https://pbs.twimg.com/tweet_video_thumb/HU0b9EFawAA1w0R?format=webp&amp;name=small" alt="代码搭出的故宫建筑群漫游" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=deepseek_ai-933650&amp;lang=zh">代码搭出的故宫建筑群漫游</a></b><br><sub>DeepSeek 4.1 · @deepseek_ai · 🔖 289</sub><br>红墙黄瓦的故宫建筑群铺在云天之下，镜头掠过屋脊和广场，角落标着神武门。DeepSeek 用它展示 V4.1-Flash-1017 从零做完整 3D 项目。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1bh4b6deey&amp;lang=zh">能透视内部的 3D V12 发动机</a></b><br><sub>DeepSeek 4.1 · @清风自如 · 🔖 2.9k</sub><br>深色展台上的浏览器版 V12 发动机模型，外壳能变透明露出内部零件。DeepSeek V4.1 Flash 花几块钱做成，用掉约 5900 万 token，缓存命中率 99.6%。</td><td width="50%" valign="top"><a href="https://x.com/superalesha/status/2111807210976379052"><img src="https://pbs.twimg.com/amplify_video_thumb/2111806666555686912/img/I1EGT3HBzQkztoCF?format=webp&amp;name=small" alt="Blender 火箭从发射台一路飞上太空" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=superalesha-379052&amp;lang=zh">Blender 火箭从发射台一路飞上太空</a></b><br><sub>DeepSeek 4.1 · @superalesha · 🔖 61</sub><br>火箭离开发射台、穿过体积云，最后飞到阳光照亮的地球上空。DeepSeek V4.1 Flash 花近 5 小时搭好 Blender 场景，再用 RTX 3090 渲了 16 小时共 768 帧。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/MinLiBuilds/status/2125246857760915944"><img src="https://pbs.twimg.com/amplify_video_thumb/2125246417220571136/img/wSkqznQNaNfq-KD6?format=webp&amp;name=small" alt="把梵高《播种者》做成可漫步的 3D 画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=minlibuilds-915944&amp;lang=zh">把梵高《播种者》做成可漫步的 3D 画</a></b><br><sub>DeepSeek · @MinLiBuilds · 🔖 45 · <a href="https://x.com/MinLiBuilds/status/2125253648687227135">提示词 ↗</a></sub><br>只靠文字提示把梵高《播种者》做成能走进去互动的画，匿名模型 HungerG 和 DeepSeek-Flash 同条件对比：只有前者做到了草随风摆、撒种惊起乌鸦。两边分别跑了 142 和 101 分钟，全程没人插手。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV17ExK61E5j/"><img src="https://i0.hdslb.com/bfs/archive/c2ffb48a9c4566d387446fcd4b69dfb40ba56683.jpg@640w.webp" alt="蒸汽朋克街区与雨中机械 3D 动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv17exk61e5j&amp;lang=zh">蒸汽朋克街区与雨中机械 3D 动画</a></b><br><sub>DeepSeek 4.1 · @某科学的最终之作20001 · 🔖 442</sub><br>砖楼林立的蒸汽朋克街区，雨里停着一台圆鼓鼓的机器，建模和动画由 DeepSeek V4.1 Flash 完成。作者是没有建模基础的工科学生，用的是领来的免费额度。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ItsmeAjayKV/status/2097671374693126427"><img src="https://pbs.twimg.com/amplify_video_thumb/2097661142407766016/img/Qc_RpgDZzsFr42ZV?format=webp&amp;name=small" alt="一句话做出浮空岛上的佛塔" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=itsmeajaykv-126427&amp;lang=zh">一句话做出浮空岛上的佛塔</a></b><br><sub>DeepSeek 4.1 · @ItsmeAjayKV · 🔖 17 · <a href="https://x.com/ItsmeAjayKV/status/2097671374693126427">提示词 ↗</a></sub><br>只给一句话，DeepSeek-V4.1-Flash 就用 Three.js 搭出一座悬空小岛：红色佛塔、石阶和松树，小岛缓缓转动，远处雾里还飘着几座小浮岛。</td><td width="50%" valign="top"><a href="https://x.com/ItsmeAjayKV/status/2111434381323907105"><img src="https://pbs.twimg.com/amplify_video_thumb/2111433186886737920/img/ENPV2DjRkof03cSv?format=webp&amp;name=small" alt="一次生成的龟背竹三维盆栽" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=itsmeajaykv-907105&amp;lang=zh">一次生成的龟背竹三维盆栽</a></b><br><sub>DeepSeek 4.1 · @ItsmeAjayKV · 🔖 15</sub><br>裂叶龟背竹盆栽摆在展示台上，镜头换着角度看，旁边有控制面板。作者称一次就做成，只用 Three.js，没有任何外部素材。</td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1qMUcziE5P/"><img src="https://i2.hdslb.com/bfs/archive/84b6a51b5ecdbc4f02252f807730690c14882373.jpg@640w.webp" alt="点开照片驶入冰原的 WebGL 游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1qmuczie5p&amp;lang=zh">点开照片驶入冰原的 WebGL 游戏</a></b><br><sub>DeepSeek 4.1 · @一万亿美元 · 🔖 544</sub><br>点开一张极地照片，镜头钻进画面跟上冰原里的六驱车，一路不剪辑地经过六处地标，最后迎来极夜和极光。DeepSeek-4.1-Flash 在 DSH 里聊了六轮就做完制作和剪辑，花费 8 元，画面靠 Three.js 实时渲染。</td><td width="50%" valign="top"><a href="https://x.com/Mediocrity_Alex/status/2116354536684318921"><img src="https://pbs.twimg.com/amplify_video_thumb/2116354403183771648/img/BFLGmf086D2UtaM4?format=webp&amp;name=small" alt="鹈鹕骑车穿过热闹的海滩" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mediocrity_alex-318921&amp;lang=zh">鹈鹕骑车穿过热闹的海滩</a></b><br><sub>DeepSeek 4.1 · @Mediocrity_Alex · ♥ 2</sub><br>戴围巾的鹈鹕骑车经过灯塔、帆船和螃蟹，车篮里还坐着一条鱼。作者在本地跑 DeepSeek V4.1 Flash，一次生成，约 20 分钟。</td>
</tr>
</table>

### 🪞 让 AI 讲自己

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=quimedesu-729941&amp;lang=zh">DeepSeek 唱自己的粒子歌词 MV</a></b><br><sub>DeepSeek 4.1 · @quimedesu · 🔖 6</sub><br>近 5 分钟的歌词动画，大字随节奏逐个点亮，背后是粒子群和光环。DeepSeek V4.1 Flash 写了一首唱自己的歌，并用 JavaScript 做成动画，用掉约 2000 万 token、花费约 0.30 美元；作者在回复里说音乐是 YuE2 生成的。</td><td width="50%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
