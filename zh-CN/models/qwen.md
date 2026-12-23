# 通义千问（Qwen）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/qwen.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=qwen&lang=zh)

> Qwen4-Max 是阿里云上的旗舰模型，能看图看视频；开放权重的 Qwen4-35B-A3B（Apache 2.0）可以自己部署。官方主打前端、3D 和游戏开发。

| | |
|---|---|
| **最新版本** | 4 |
| **发布时间** | 2026-11-16 |
| **状态** | 可用 |
| **厂商** | 阿里巴巴 |
| **哪里能用** | 阿里云百炼和 Qwen Cloud API（兼容 OpenAI、Anthropic）；35B 权重可在 Hugging Face 下载 |
| **价格** | Qwen4-Max 新加坡区每百万 token：输入 $1.5，输出 $4.5 |

Qwen-SVG 是另一个研究项目，用 SVG 代码生成图像、视频和声音。

## 通义千问 提示词怎么写

**公式**

```text
#背景# [这条视频用来干什么]
#目标# 用 [HTML + SVG / Three.js / Remotion] 做一条 [时长] 秒、[尺寸]、[帧率] fps 的视频。
#风格# [画面、动作、参考]
#语气# [沉稳 / 活泼 / 严肃]
#受众# [给谁看]
#分镜# 0-[a] 秒：[…]；[a]-[结尾] 秒：[…]
#文字# "[原文]"
#输出# [项目文件、渲染命令、三张检查过的静帧]
```

**要这样写**

- 按阿里的提示词框架写：背景、目标、风格、语气、受众、输出。
- 贴一个想要的输出样例，比如一份做好的场景代码。
- 步骤逐条列出，参考素材用分隔符和指令隔开。
- 长脚本给足输出：35B 的模型说明建议最终回答上限设为 131,072 token。
- 看重动作时给一段参考视频；两个版本都能看视频。

**别这样写**

- 长任务输出上限设太小，代码写到一半就断了。
- 参考素材和指令混在一起，不做分隔。
- 多场景视频只给一句话需求（通用经验）。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**用阿里框架的 #分段# 写法，最后把交付物写死。**

```text
#背景# 社区图书馆周末活动的大屏预告。
#目标# 用 HTML + SVG 做一段 15 秒、1920x1080、30fps 的动画。
#风格# 剪纸风，用翻书转场。
#受众# 带孩子来借书的家长。
#分镜#
0-4 秒：一本书翻开，书页里长出一棵纸片小树。
4-11 秒：两场活动依次从书页上立起来。
11-15 秒：书合上，封面上显示时间。
#文字# "周六故事会" / "周日手作课" / "上午 10 点开始"
#输出# 单个 HTML 文件，动画只由时间驱动；附渲染命令和三张静帧。
```

[官方提示指南 ↗](https://www.alibabacloud.com/help/en/model-studio/prompt-engineering-guide) · [Qwen ↗](https://qwen.ai/blog?id=qwen4-max)

## 社区案例（7）

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/KyleHessling1/status/2130796339151946111"><img src="https://pbs.twimg.com/amplify_video_thumb/2130445997692362752/img/eJWoACMWrqzWSL0s?format=webp&amp;name=small" alt="小孩抱着显卡赶路的押韵童话" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kylehessling1-946111&amp;lang=zh">小孩抱着显卡赶路的押韵童话</a></b><br><sub>Qwen 4 · @KyleHessling1 · 🔖 35</sub><br>近三分钟的旁白动画，讲一个孩子带着显卡在雪地里赶路。画面和音效由本地运行的 Qwen 4 35B-A3B 写代码生成，押韵旁白也是它写的，再用 Qwen3-TTS 念出来；Opus 5.5 只负责转达修改意见，前后改了五轮。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aijoey-778722&amp;lang=zh">黏菌靠气味走出3D迷宫</a></b><br><sub>Qwen 4 Max · @aijoey · 🔖 1</sub><br>两百万个模拟黏菌个体在迷宫里扩散，在两处食物间长出通道，食物一挪网络就改道。代码里没有寻路算法，只靠追随化学气味，另叠加BFS最短路做对照。由Qwen 4 Max编写。</td><td width="33%" valign="top"><a href="https://x.com/ItsmeAjayKV/status/2120598391738818728"><img src="https://pbs.twimg.com/amplify_video_thumb/2120597469755301888/img/QWiY7EYDI6KiH1An?format=webp&amp;name=small" alt="一次生成的V8发动机剖面模拟" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=itsmeajaykv-818728&amp;lang=zh">一次生成的V8发动机剖面模拟</a></b><br><sub>Qwen 4 Max · @ItsmeAjayKV · 🔖 11</sub><br>可旋转查看的V8发动机剖面模拟，带控制面板和点火顺序，引擎声也是代码合成的。Qwen 4 Max预览版一次生成，不用工具和外部素材，总共约8.5万token。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jensenloke-701761&amp;lang=zh">新加坡地铁站上的旅行商问题演示</a></b><br><sub>Qwen 4 Max · @jensenloke · 🔖 1</sub><br>一个离线网页用新加坡地铁站的真实坐标，依次演示穷举带来的组合爆炸、贪心、2-opt、模拟退火和精确动态规划，最后让BFS、Dijkstra和A*赛跑。由Claude Code里的Qwen 4 Max写成。</td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/NFT_Chen/status/2122810717539893756"><img src="https://pbs.twimg.com/amplify_video_thumb/2122810024934473728/img/KqJRwyx_8NfVRsqN?format=webp&amp;name=small" alt="油画笔触的3D秋景风筝漫游" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nft_chen-893756&amp;lang=zh">油画笔触的3D秋景风筝漫游</a></b><br><sub>Qwen 4 Max · @NFT_Chen · 🔖 16</sub><br>第一人称放着燕子风筝走过红枫树林，爬上山坡远眺，还能一键换成星空。Qwen 4 Max只用Three.js代码、不靠任何素材文件，反复打磨两天做出这幅油画质感的场景。</td><td width="33%" valign="top"><a href="https://x.com/tanglele0318/status/2122264972889563391"><img src="https://pbs.twimg.com/amplify_video_thumb/2122264036305666048/img/cDZ_qmvX1DL1UGUz?format=webp&amp;name=small" alt="雾雨森林里的苔藓浮石微景观" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tanglele0318-563391&amp;lang=zh">雾雨森林里的苔藓浮石微景观</a></b><br><sub>Qwen 4 Max · @tanglele0318 · 🔖 3</sub><br>可交互的3D苔藓盆景：悬浮石盘、薄雾细雨、光束和萤火虫，还能用滑块调天气。作者是景观设计师，在Qoder里让Qwen4-Max调用Blender，大约四轮调成。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=superalesha-559213&amp;lang=zh">代码搭出的雨夜东京拉面摊</a></b><br><sub>Qwen 4 Max · @superalesha · 🔖 32</sub><br>迷你雨夜拉面摊：灯笼、自动贩卖机、积水反光和落雨，全由Qwen4-Max通过Blender MCP用代码建模。同一条提示词在两个编程工具里各跑一次，左右对比，帖子附提示词。</td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
