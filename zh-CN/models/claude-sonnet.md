# Claude Sonnet

[← 全部模型](../../README.zh-CN.md) · [English](../../models/claude-sonnet.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-sonnet&lang=zh)

> 价格是 Opus 5.6 的一半，也是 Claude 免费版的默认模型。做讲解片、简单动画、改现成的视频代码都合适。

| | |
|---|---|
| **最新版本** | 5.6 |
| **发布时间** | 2026-12-21 |
| **状态** | 可用 |
| **厂商** | Anthropic |
| **哪里能用** | claude.ai 全部套餐（含免费版）、Claude Code、API claude-sonnet-5-6、AWS、Google Cloud、Microsoft Foundry |
| **价格** | API 每百万 token：输入 $2，输出 $10 |

## Claude Sonnet 提示词怎么写

**公式**

```text
<任务>用 [Remotion / HTML + SVG / Three.js] [做 / 改] 一段 [时长] 秒、[尺寸]、[帧率] fps 的动画。</任务>
<画面>[主体、构图、配色、字体]</画面>
<时间线>
0-[a] 秒：[…]
[a]-[结尾] 秒：[…]
</时间线>
<文字>"[画面上要出现的原文]"</文字>
<范围>只改上面列出的部分。没说清的地方选一个合理的做法，并告诉我选了什么。把整个任务做完。</范围>
<检查>渲染开头、中间、结尾三张静帧，改掉被截断的内容。</检查>
```

**要这样写**

- 先用 medium；简单动画可以试 low。官方称 low 往往仍比 Sonnet 5.5 好，花费也比 medium 少。
- max 留到最后再试：思考也占 max_tokens 额度，长代码任务可能额度用完了，正文一个字都没输出。
- 尺寸、时长、帧率、字体、文件名都写准，它会照规定严格执行。
- 改网页动画时，让它先发布、再简单检查；官方测试等待缩短约 40%–50%，但约十分之一要再发一次。
- 一次只改一处，给具体数值，说清哪些保持不变（通用经验）。

**别这样写**

- 什么片子都开 max。
- 改片时不说哪些要保留，容易顺手改多。
- 想关掉思考；Sonnet 5.6 关不了。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**短而具体：一种风格、一个手绘物件、三行原样照抄的文字。**

```text
<task>8 s vertical video (1080x1920, 30 fps) in Remotion: a cafe's new opening hours.</task>
<scene>Deep green background, cream type, one line-art coffee cup.</scene>
<timeline>
0-2 s: the cup draws itself in one stroke.
2-6 s: three lines of text slide up, one at a time.
6-8 s: the steam curls into a small smile; hold.
</timeline>
<text>"Now open 7 a.m." / "Monday to Saturday" / "Corner of Pine and 3rd"</text>
```

**改片指令：数值给准、范围划清，再要一帧用来核对。**

```text
Change only scene 2: the bars grow from 0 to their values over 0.8 s, starting 0.1 s apart, and the tallest bar turns #E4572E. Keep all other timing and text. Then render the frame at 6.0 s so I can check it.
```

[官方提示指南 ↗](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6) · [Claude Sonnet ↗](https://www.anthropic.com/claude/sonnet)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 以 JSON 分镜交付的骑行入门讲解

限定词数、禁止套话和破折号、固定 JSON 分镜结构，不同模型的方案就能用同一套流程渲染。

```text
Create a 35 to 45 second landscape explainer for someone who has just started cycling. Explain how a lower gear makes climbing a hill easier. Start with a moment a beginner will recognize. Explain that in a lower gear, one pedal turn moves the bike less distance, so it takes less force at the pedals, and that the rider trades speed for an effort they can sustain. End with one specific tip about shifting before the hill while pedaling lightly.

Write four distinct scenes with 82 to 94 narrated words in total. Narration should sound natural when read aloud. Use a short, legible headline and an optional very short subline per scene. Avoid generic filler, em dashes, promises, and quotes that require attribution. The video uses the toolkit's text scenes, shared local backgrounds, and shared voice and caption settings supplied by the operator.

Return a single valid JSON object, with no Markdown or surrounding commentary. Write the narration and screen copy yourself. Use this shape with four scenes:
{"title":"Short title","scenes":[{"slug":"short-lowercase-slug","text":"Spoken narration for this scene.","visual":{"kind":"text","headline":"Short headline","subline":"Short supporting text"}}]}
```

<details><summary>中文译文</summary>

```text
为一个刚开始骑车的人做一支 35 到 45 秒的横屏讲解视频。解释为什么低挡位让爬坡更轻松。从新手一看就懂的一个瞬间开始。解释在低挡位下，踏板转一圈车走的距离更短，所以踏板上需要的力更小，骑手用速度换取能持续下去的发力。最后给一条具体建议：上坡前、趁踩得还轻松时就换挡。

写四个内容各异的场景，旁白总共 82 到 94 个词。旁白读出来要自然。每个场景配一个简短易读的标题和一行可选的、很短的副标题。避免空话套话、破折号、承诺，以及需要署名的引语。视频使用工具包的文字场景、共享的本地背景，以及由操作者提供的共享配音和字幕设置。

返回一个合法的 JSON 对象，不要 Markdown，也不要任何额外说明。旁白和屏幕文案由你自己写。按下面的结构给出四个场景：
{"title":"Short title","scenes":[{"slug":"short-lowercase-slug","text":"Spoken narration for this scene.","visual":{"kind":"text","headline":"Short headline","subline":"Short supporting text"}}]}
```

</details>

<sub>[Digital Samba video toolkit examples](https://github.com/digitalsamba/agent-video-toolkit/blob/b8e01af0c2bfd58ee8a6000d306573b12f11bc52/examples/agent-video-comparison/brief.txt#L1-L6) · [MIT](https://github.com/digitalsamba/agent-video-toolkit/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（58）

### 🚀 产品发布与广告

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=robj3d3-239253&amp;lang=zh">深色质感的 SuperX 产品宣传动效</a></b><br><sub>Claude Sonnet 5.5 · @robj3d3 · 🔖 469 · <a href="https://x.com/robj3d3/status/2104649947610239253">提示词 ↗</a></sub><br>火焰标志、扇形铺开的帖子卡片和超大的创作者人数，在深红近黑的底色上依次砸出。Sonnet 5.5 开到最高强度，按“当作自己的求职作品集来做”的要求给 SuperX 做了这支动效。</td><td width="50%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/Jimosax/status/2129306111300063736"><img src="https://pbs.twimg.com/amplify_video_thumb/2129304007848210433/img/uWuzfagMdqW-W0R2?format=webp&amp;name=small" alt="提灯女孩与月下巨狐" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jimosax-063736&amp;lang=zh">提灯女孩与月下巨狐</a></b><br><sub>Claude Sonnet 5.6 · @Jimosax · 🔖 97</sub><br>竖屏绘本风画面：红帽小孩提灯站在月下湖水中，面前长满草木的小丘原来是一只巨狐，它坐起身来，又低下头凑近她。作者称 Sonnet 5.6 纯代码花 46 分钟做成，没用 Blender 或游戏引擎。</td><td width="50%" valign="top"><a href="https://x.com/Jimosax/status/2126166494736429420"><img src="https://pbs.twimg.com/amplify_video_thumb/2126163086621163520/img/9Bw6ut0WSc1BUR1l?format=webp&amp;name=small" alt="锦鲤跃过瀑布化身为龙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jimosax-429420&amp;lang=zh">锦鲤跃过瀑布化身为龙</a></b><br><sub>Claude Sonnet · @Jimosax · 🔖 912</sub><br>鲤鱼跃龙门的故事：锦鲤先在深蓝水波里游动，再逆着瀑布冲向红日，最后化成一条龙。Claude Sonnet 一次生成，全靠代码，还用到作者即将发布的一个 skill。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/RezAIT00/status/2127825391544930518"><img src="https://pbs.twimg.com/amplify_video_thumb/2127823813031477248/img/oF8fY-oTcFHKofZb?format=webp&amp;name=small" alt="孤帆穿越晴海、浓雾与夜色" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rezait00-930518&amp;lang=zh">孤帆穿越晴海、浓雾与夜色</a></b><br><sub>Claude Sonnet 5.6 · @RezAIT00 · 🔖 23 · <a href="https://github.com/RezAIT00/agent-demos/tree/main/prompts/photoreal-ship">提示词 ↗</a></sub><br>高桅帆船驶过蓝色海面，钻进浓雾，入夜后亮起灯火。画面和声音都由 Claude Sonnet 5.6（next）用代码生成，没用任何照片、现成模型或录音。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=imjustnewatai-335466&amp;lang=zh">剪影牛仔策马奔向落日</a></b><br><sub>Claude Sonnet 5.6 · @imjustnewatai · 🔖 6</sub><br>牛仔剪影策马掠过电线杆、踏过倒映天空的浅水，天色由金黄转为绯红。作者称这段 90 秒动画由 Claude Sonnet 5.6 按一个简单要求做出。</td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/RezAIT00/status/2126412815162364102"><img src="https://pbs.twimg.com/amplify_video_thumb/2126412740843417600/img/76icaesgCMv90mJ3?format=webp&amp;name=small" alt="彩色斗士把黑白世界打出颜色" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rezait00-364102&amp;lang=zh">彩色斗士把黑白世界打出颜色</a></b><br><sub>Claude Sonnet 5.6 · @RezAIT00 · 🔖 140 · <a href="https://github.com/RezAIT00/agent-demos/tree/main/prompts/color-vs-monochrome-fight">提示词 ↗</a></sub><br>50 秒 3D 打斗：拖着彩虹轨迹的角色对战黑白对手，把灰色城市打得色彩四溅。画面和声音全由 Claude Sonnet 5.6（next）写代码生成，没用任何素材、生成模型或子 Agent。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=exitcode0dev-130335&amp;lang=zh">代码渲染的凤凰大战九头蛇</a></b><br><sub>Claude Sonnet 5.6 · @exitcode0dev · 🔖 19</sub><br>90 秒里火凤凰和九头蛇缠斗，两边都打不死，画面里还藏了一只骑车的鹈鹕彩蛋。Claude Sonnet 5.6 靠一条提示词、不到两小时写出约 1.2 万行代码，画面和声音全是代码生成的；撞到用量上限后，最后几处镜头由另一个模型润色。</td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Jimosax/status/2127763502379200749"><img src="https://pbs.twimg.com/amplify_video_thumb/2127763413787119616/img/4cHwARM7Bxdqylbt?format=webp&amp;name=small" alt="纯代码动效集锦：图块、粒子、角色" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jimosax-200749&amp;lang=zh">纯代码动效集锦：图块、粒子、角色</a></b><br><sub>Claude Sonnet 5.5 · @Jimosax · 🔖 793</sub><br>15 秒动效合集，从几何拼块跳到发光粒子球，再到蹦跳的红色小角色。全部由 Claude Sonnet 5.5 配合 Make The Film skill 用代码写成。</td><td width="50%" valign="top"><a href="https://x.com/Jimosax/status/2126537613498778107"><img src="https://pbs.twimg.com/amplify_video_thumb/2126537238989467648/img/EoD-QL5KSGHsrEux?format=webp&amp;name=small" alt="会动的标题字讲动画原理" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jimosax-778107&amp;lang=zh">会动的标题字讲动画原理</a></b><br><sub>Claude Sonnet 5.5 · @Jimosax · 🔖 106</sub><br>开场打出一句「Nothing moves」，接着是挤压拉伸等带图号的小节，最后变成全员开动的「Everything moves」。作者说用 Claude Sonnet 5.5 纯代码完成，一个技能、一条提示词，一次做成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/devteamdrew/status/2108254006036296116"><img src="https://pbs.twimg.com/media/HVT1wpSWUAAxJzt?format=webp&amp;name=small" alt="折纸图形一路变到方块小家伙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=devteamdrew-296116&amp;lang=zh">折纸图形一路变到方块小家伙</a></b><br><sub>Claude Sonnet 5.5 · @devteamdrew · 🔖 87</sub><br>纸鹤、紫色平台上的金色六边形镜面、白色折带和揉皱的陶土色纸团依次出现在大胆的色带上，最后是一只方块小家伙。作者用 Claude Sonnet 5.5 和 Haiku 5.5 做出这段动画。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ai_masaou-697600&amp;lang=zh">四个模型同题做演示的四宫格对比</a></b><br><sub>Claude Opus 5.6 · @AI_masaou · 🔖 11</sub><br>两分钟四宫格：Sonnet 5.6、Opus 5.6、Opus 5.5 和 GPT-6.3 Astra 用相同提示词做“黎明前的高速公路”动画、3D 格斗游戏、网游官网、寿司店等演示，发帖人认为 Opus 5.6 明显最强。</td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/exitcode0dev/status/2129798514855260301"><img src="https://pbs.twimg.com/amplify_video_thumb/2129751715817893888/img/-alz90gcxrsi-qlt?format=webp&amp;name=small" alt="一镜到底：从硅原子拉到地球轨道" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=exitcode0dev-260301&amp;lang=zh">一镜到底：从硅原子拉到地球轨道</a></b><br><sub>Claude Sonnet 5.6 · @exitcode0dev · 🔖 19</sub><br>58 秒一镜到底：从芯片线路拉远到书桌上的笔记本、城市灯火，直到地球入画，左下角一直标着尺度。画面和声音都由 Claude Sonnet 5.6 写代码生成，用作者的笔记本显卡渲染。</td><td width="50%" valign="top"><a href="https://x.com/Jimosax/status/2126506975605428238"><img src="https://pbs.twimg.com/amplify_video_thumb/2126506773947531264/img/jPaNoWNGSeootsvw?format=webp&amp;name=small" alt="蜂巢上演示蜜蜂的摇摆舞" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jimosax-428238&amp;lang=zh">蜂巢上演示蜜蜂的摇摆舞</a></b><br><sub>Claude Sonnet 5.5 · @Jimosax · 🔖 156</sub><br>蜜蜂在金色蜂巢上跳舞，角度和时长标注解读舞蹈传递的信息，随后镜头转向花海。Claude Sonnet 5.5 只用一条提示词、纯代码做成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/claudeai/status/2135145206483726410"><img src="https://pbs.twimg.com/amplify_video_thumb/2135139925351698433/img/Xya_P7YTapccgc2V?format=webp&amp;name=small" alt="钻进动物细胞里的 3D 课程" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=claudeai-726410&amp;lang=zh">钻进动物细胞里的 3D 课程</a></b><br><sub>Claude Sonnet 5.6 · @claudeai · 🔖 60</sub><br>镜头从整个细胞钻进细胞膜和核膜，每到一处打出章节标题，最后拉远成一片细胞。Anthropic 说这门 3D 课程是 @kevin_t_ngo 用 Sonnet 5.6 做的。</td><td width="50%" valign="top"><a href="https://x.com/noa_gpt/status/2104938147016765836"><img src="https://pbs.twimg.com/amplify_video_thumb/2104938043123900416/img/uKgVNC2bpFjjPMjg?format=webp&amp;name=small" alt="一篇文章直接变成日文动态讲解" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=noa_gpt-765836&amp;lang=zh">一篇文章直接变成日文动态讲解</a></b><br><sub>Claude Sonnet 5.5 · @noa_gpt · 🔖 731</sub><br>黑底上先打出大字日文，再铺开满屏的小场景、计时器和漫画爆炸框。Claude Sonnet 5.5 直接读一篇文章做成这支讲解视频。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bourabdelhadi-586434&amp;lang=zh">动画讲清越权访问漏洞 IDOR</a></b><br><sub>Claude Sonnet 5.5 · @BourAbdelhadi · 🔖 161</sub><br>动画里请求一次次通过登录校验，Eve 改个参数就能看到别人的数据，最后高亮代码给出修法：核对记录归谁所有。发帖人说 Sonnet 5.5 不到 3 分钟做出了这支片子。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=thespacerr-479341&amp;lang=zh">无字短片：人们对 AI 的误解</a></b><br><sub>Claude Sonnet 5.5 · @TheSpacerr · 🔖 141 · <a href="https://x.com/TheSpacerr/status/2105253140765479341">提示词 ↗</a></sub><br>光点、陡升的指数曲线和一颗红眼机器人脑袋，不用任何文字讲人们怎么看错 AI。作者称 Sonnet 5.5 一次成片。</td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/babaohuang/status/2132660321609449526"><img src="https://pbs.twimg.com/amplify_video_thumb/2132642648079192065/img/24v6EYCjK7xOCsuj?format=webp&amp;name=small" alt="代码复原圆明园，再现焚毁" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=babaohuang-449526&amp;lang=zh">代码复原圆明园，再现焚毁</a></b><br><sub>Claude Sonnet 5.6 · @babaohuang · 🔖 157</sub><br>9 分 39 秒的字幕纪录片：俯瞰复原出的圆明园黄花阵迷宫和湖景建筑群，最后是焚毁它的那场大火。作者称全片由灰度版 Sonnet 5.6 花两个晚上做完。</td><td width="50%" valign="top"><a href="https://x.com/Avenoxai/status/2104825754114810104"><img src="https://pbs.twimg.com/amplify_video_thumb/2104735096460673024/img/RsjndL7sk3vToe2T?format=webp&amp;name=small" alt="蜡笔画时间线讲土耳其咖啡史" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=avenoxai-810104&amp;lang=zh">蜡笔画时间线讲土耳其咖啡史</a></b><br><sub>Claude Sonnet 5.5 · @Avenoxai · 🔖 539 · <a href="https://x.com/Avenoxai/status/2104825754114810104">提示词 ↗</a></sub><br>蜡笔童画风的场景按年份推进：1554 年伊斯坦布尔的咖啡馆、1683 年维也纳之围、1720 年威尼斯的咖啡厅。Sonnet 5.5 只根据一句土耳其语要求，用代码把故事画了出来。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/RezAIT00/status/2128470679649489017"><img src="https://pbs.twimg.com/amplify_video_thumb/2128470620945960960/img/ghTHcYImcSmRhywz?format=webp&amp;name=small" alt="行军蚁搭起活体桥梁与蚁巢" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rezait00-489017&amp;lang=zh">行军蚁搭起活体桥梁与蚁巢</a></b><br><sub>Claude Sonnet 5.6 · @RezAIT00 · 🔖 47 · <a href="https://github.com/RezAIT00/agent-demos/tree/main/prompts/living-bridge">提示词 ↗</a></sub><br>微距自然纪录片：蚁群在林地上铺开、架起活体桥梁，还能看到装满白色幼体的蚁巢剖面。整支方形视频由 Claude Sonnet 5.6（next）写代码生成。</td><td width="50%" valign="top"><a href="https://x.com/kevin_t_ngo/status/2104638743634391408"><img src="https://pbs.twimg.com/amplify_video_thumb/2104637775714861056/img/Jm7yaG3G9rf12q0d?format=webp&amp;name=small" alt="蜡笔涂鸦风的恐龙一分钟简史" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kevin_t_ngo-391408&amp;lang=zh">蜡笔涂鸦风的恐龙一分钟简史</a></b><br><sub>Claude Sonnet 5.5 · @kevin_t_ngo · 🔖 756</sub><br>米色纸上的涂鸦恐龙按年代字幕依次登场，接着天空被涂黑，最后停在今天的一只小鸟身上；全部由 Claude Sonnet 5.5 用 JavaScript 画出。</td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/RezAIT00/status/2129754548877005266"><img src="https://pbs.twimg.com/amplify_video_thumb/2129753684892348416/img/hYTG2bO6h4o7BrU2?format=webp&amp;name=small" alt="从弹珠钻进七层嵌套世界" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rezait00-005266&amp;lang=zh">从弹珠钻进七层嵌套世界</a></b><br><sub>Claude Sonnet 5.5 · @RezAIT00 · 🔖 304</sub><br>镜头钻进一颗玻璃弹珠，连续穿过七个 3D 世界和一扇卧室窗户，最后回到起点，全程没有剪辑点。作者称这个约 7200 行的单 HTML 文件出自“被路由”的 Sonnet 5.5（暗示实际跑的可能是新模型），不用任何外部素材。</td><td width="50%" valign="top"><a href="https://x.com/marcthecreatorr/status/2130290361557798939"><img src="https://pbs.twimg.com/amplify_video_thumb/2130289812414271488/img/CMJN4ED7wDjWXY__?format=webp&amp;name=small" alt="晚霞海面上的金色龙首帆船" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=marcthecreatorr-798939&amp;lang=zh">晚霞海面上的金色龙首帆船</a></b><br><sub>Claude Sonnet 5.5 · @marcthecreatorr · 🔖 36</sub><br>龙首金色大帆船浮在倒影清晰的海面上，上方是粉色云团，镜头掠过灯火温暖的甲板。作者在 Claude Code 里选的是 Sonnet 5.5（xhigh），用 Three.js 约 1 小时做完；他认为请求其实被转给了当时还没发布的新版本。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/ClaudeCode/comments/1ypcl2q/no_threejs_no_game_engine_no_blender_no_reference/"><img src="https://external-preview.redd.it/YXZlamRqbHo3cDhpMbaxAxHiB4vZKQvHc8BvAGLSpX37T6lQLBt72k9orfsg.png?format=pjpg&amp;auto=webp&amp;s=2eeb44d41b8945c2f3a1c370944d9aec4539b6a7" alt="纯 C++ 写出的复古雪景餐车车厢" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=noname847-1ypcl2q&amp;lang=zh">纯 C++ 写出的复古雪景餐车车厢</a></b><br><sub>Claude Sonnet 5.5 · u/NoName847 · ♥ 505 · <a href="https://www.reddit.com/r/ClaudeCode/comments/1ypcl2q/no_threejs_no_game_engine_no_blender_no_reference/">提示词 ↗</a></sub><br>镜头穿过一节暖灯车厢：绿丝绒卡座、彩色玻璃门、窗外飘雪。创作者说 Sonnet 5.5 只用 C++ 和 OpenGL 约 40 分钟做出来，没用游戏引擎、Blender 或参考图，不过他怀疑背后可能是还没发布的新版本；提示词链接也给了。</td><td width="50%" valign="top"><a href="https://x.com/camperaigg/status/2130668035719508099"><img src="https://pbs.twimg.com/amplify_video_thumb/2130658502775545856/img/Wt-TAUewKuVIV39W?format=webp&amp;name=small" alt="巨龟驮着各种地貌游向黑洞" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=camperaigg-508099&amp;lang=zh">巨龟驮着各种地貌游向黑洞</a></b><br><sub>Claude Sonnet 5.6 · @camperaigg · 🔖 2k</sub><br>一个首尾相接的长镜头掠过巨龟背上的各种地貌，最后扎进黑洞。作者称自己选的是 Sonnet 5.5，实际被换成了当时还没发布的 5.6；提示词和 three.js 源码都贴在回复里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/camperaigg/status/2130214798994370811"><img src="https://pbs.twimg.com/amplify_video_thumb/2130189501918334976/img/tWvd2yRQhnRjFJmu?format=webp&amp;name=small" alt="龙卷风扫过金色田野的农庄小路" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=camperaigg-370811&amp;lang=zh">龙卷风扫过金色田野的农庄小路</a></b><br><sub>Claude Sonnet 5.6 · @camperaigg · 🔖 979</sub><br>龙卷风逼近金色田野里的农舍，天色变成暗红，风过之后只剩倒下的电线杆和一路水洼。作者称选的是 5.5，实际用上了当时还没发布的 Claude Sonnet 5.6；提示词和 three.js 源码都在回复里。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/RezAIT00/status/2130284353376678365"><img src="https://pbs.twimg.com/amplify_video_thumb/2130281738664296449/img/8v_InyorFj9CDqzI?format=webp&amp;name=small" alt="切开水果露出鲜活的微缩世界" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rezait00-678365&amp;lang=zh">切开水果露出鲜活的微缩世界</a></b><br><sub>Claude Sonnet 5.6 · @RezAIT00 · 🔖 437</sub><br>厨房台面上，刀切开水果，露出藏着鹦鹉的小雨林等微缩场景，全片 40 秒。作者说自己被分流到了 Sonnet 5.6 预览版，它独自干了 3 小时，代码和声音全是它做的。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/sonia_code/status/2105131016918577190"><img src="https://pbs.twimg.com/amplify_video_thumb/2105089051426799616/img/eqPwKtleh_KWR00B?format=webp&amp;name=small" alt="浏览器里逼真的锦鲤荷塘" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=sonia_code-577190&amp;lang=zh">浏览器里逼真的锦鲤荷塘</a></b><br><sub>Claude Sonnet 5.5 · @sonia_code · 🔖 357</sub><br>花斑锦鲤在波光下穿过睡莲叶间，远处是红桥和花树。发帖人用 Sonnet 5.5 在浏览器里搭出场景，实时录制也是它自己完成的。</td><td width="50%" valign="top"><a href="https://x.com/EnvolDev/status/2135285873713533202"><img src="https://pbs.twimg.com/amplify_video_thumb/2135285800057339904/img/8Y264JQdG6skCvId?format=webp&amp;name=small" alt="四个模型同题渲染冰之大教堂" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=envoldev-533202&amp;lang=zh">四个模型同题渲染冰之大教堂</a></b><br><sub>Claude Sonnet 5.6 · @EnvolDev · 🔖 261</sub><br>四宫格对比同一道纯代码题目：冰山之间航行的船，分别由 Opus 5.6、Sonnet 5.6、GPT-6.3 Astra 和 Fable 5.2 渲染。作者列出各自花费与耗时，尤其称赞 Sonnet 的冰层细节。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/vib3coded/status/2118765227584246106"><img src="https://pbs.twimg.com/amplify_video_thumb/2118764939376480256/img/HeiKkWkihMmBge8_?format=webp&amp;name=small" alt="浮空像素游乐园坐过山车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vib3coded-246106&amp;lang=zh">浮空像素游乐园坐过山车</a></b><br><sub>Claude Sonnet 5.5 · @vib3coded · 🔖 137 · <a href="https://x.com/vib3coded/status/2118765349701116393">提示词 ↗</a></sub><br>天空里的秋日小岛上有三条过山车、旋转木马和摩天轮，还能切到第一人称坐车飞驰。Sonnet 5.5 用 Three.js 做出来，浏览器直接能跑。</td><td width="50%" valign="top"><a href="https://x.com/SnooptyX/status/2134376317298810890"><img src="https://pbs.twimg.com/amplify_video_thumb/2134376198243504128/img/0dtyJ31dUmgmdiZB?format=webp&amp;name=small" alt="Blender 搭出樱花浮空岛之城" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=snooptyx-810890&amp;lang=zh">Blender 搭出樱花浮空岛之城</a></b><br><sub>Claude Sonnet 5.6 · @SnooptyX · 🔖 94 · <a href="https://x.com/SnooptyX/status/2134695796138283340">提示词 ↗</a></sub><br>镜头飞过红桥、樱花、浮空岛和雪山环绕的和风城市，再落到水边茶席。作者称是灰度到的 Sonnet 5.6 在 Blender 里搭的，声音也是代码写的。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/measure_plan/status/2104634071628337167"><img src="https://pbs.twimg.com/amplify_video_thumb/2104633796637134848/img/6zgZKepr435_-Hmx?format=webp&amp;name=small" alt="纯代码生成的阳光树林实时场景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=measure_plan-337167&amp;lang=zh">纯代码生成的阳光树林实时场景</a></b><br><sub>Claude Sonnet 5.5 · @measure_plan · 🔖 56</sub><br>阳光从高高的树干间洒下，落在开着小花的地面上，树叶飘落，画面上还能看到调节面板。Claude Sonnet 5.5 用约 3000 行 JavaScript 和 WebGL 着色器做出这个实时场景，连音效也是代码生成的，没用任何外部模型或素材。</td><td width="50%" valign="top"><a href="https://x.com/jshguo/status/2110699640664600906"><img src="https://pbs.twimg.com/amplify_video_thumb/2110699620804546560/img/X2TwyaHIdqJpJrxC?format=webp&amp;name=small" alt="铅笔图纸风的生成式塔楼" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jshguo-600906&amp;lang=zh">铅笔图纸风的生成式塔楼</a></b><br><sub>Claude Sonnet 5.5 · @jshguo · 🔖 363</sub><br>图纸上的等轴测塔楼不断变形、被剖切开，旁边是制图说明面板。作者用 Sonnet 5.5 把别人的生成式建筑创意重做成 Vite + three.js 小演示，铅笔线和纸纹都写在着色器里。</td>
</tr>
</table>

[世界观、3D 与风景 全部 17 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-sonnet&c=worlds&lang=zh)

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/vib3coded/status/2117018336605172040"><img src="https://pbs.twimg.com/amplify_video_thumb/2117017587091443712/img/TDmyZwSCYoX65KPW?format=webp&amp;name=small" alt="像素风网球公园，AI 选手实时对打" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vib3coded-172040&amp;lang=zh">像素风网球公园，AI 选手实时对打</a></b><br><sub>Claude Sonnet 5.5 · @vib3coded · 🔖 1k</sub><br>等距视角的体素网球公园，有红土场和硬地场、看台和花园，电脑选手在场上对打。Sonnet 5.5 用 Three.js 写成单个网页，自带像素渲染和生成音效，API 费用 58.07 美元。</td><td width="50%" valign="top"><a href="https://x.com/vib3coded/status/2117367865632227543"><img src="https://pbs.twimg.com/amplify_video_thumb/2117367762284683264/img/D3tTlienMDDpFaiC?format=webp&amp;name=small" alt="像素风排球馆里的六对六比赛" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vib3coded-227543&amp;lang=zh">像素风排球馆里的六对六比赛</a></b><br><sub>Claude Sonnet 5.5 · @vib3coded · 🔖 408 · <a href="https://x.com/vib3coded/status/2117368516898865361">提示词 ↗</a></sub><br>Claude Sonnet 5.5 用 Three.js 写出单个 HTML 文件，做出浮岛上的排球馆：AI 球员、轮转、自由人和颁奖仪式都有。作者称耗时 2 小时 40 分，API 花了约 68 美元。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=wholyv-210510&amp;lang=zh">画风细腻的横版平台闯关游戏</a></b><br><sub>Claude Sonnet 5.5 · @wholyv · 🔖 292</sub><br>小主角在粉色天空下跑过开花的断崖遗迹，穿过垂根密布的青色洞穴，又沿着暮色里的红石小城前进。用 Sonnet 5.5 做成。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gamemangaanime-927645&amp;lang=zh">带大招特写的像素 RPG 战斗</a></b><br><sub>Claude Sonnet 5.5 · @gamemangaanime · 🔖 142</sub><br>月夜墓地里，贤者和修女迎战亡灵，血条齐全，放大招时弹出立绘特写。作者称 Sonnet 5.5 会话被路由到当时未发布的 5.6，基本放手让它自己做，并用 GPT Image 2.6 补动画。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=omedvibecodes-208588&amp;lang=zh">纯代码动作游戏：武士刀大战首领</a></b><br><sub>Claude Sonnet 5.5 · @OmedVibeCodes · 🔖 89</sub><br>持武士刀的角色在熔岩、沙漠和草地间打首领，伤害数字、法术特效、血条齐全，浏览器里就能玩。作者称没有任何模型或贴图文件，全部由 Sonnet 5.5 Next 写出。</td><td width="50%" valign="top"><a href="https://x.com/superalesha/status/2104920915112829231"><img src="https://pbs.twimg.com/amplify_video_thumb/2104920350702088192/img/tyZLoTKdF1V3hOCW?format=webp&amp;name=small" alt="执法记录仪视角的雾中战壕枪战" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=superalesha-829231&amp;lang=zh">执法记录仪视角的雾中战壕枪战</a></b><br><sub>Claude Sonnet 5.5 · @superalesha · 🔖 17 · <a href="https://x.com/superalesha/status/2104920915112829231">提示词 ↗</a></sub><br>第一人称在雨雾战壕里交火，有步枪、带瞄准镜的武器、清场提示和中弹时的红屏。Sonnet 5.5 开最高档，从一条提示词做起，中途几次撞到用量上限，前后近 12 小时。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gamemangaanime-715930&amp;lang=zh">参照图片建出的二次元修女角色</a></b><br><sub>Claude Sonnet 5.5 · @gamemangaanime · 🔖 1.1k</sub><br>转台展示一位金色长发、穿深紫修女服的二次元角色，正面侧面都能看清。模型由 Sonnet 5.5（high 档）参照一张图片做出。</td><td width="50%" valign="top"><a href="https://x.com/gamemangaanime/status/2126811990962434185"><img src="https://pbs.twimg.com/amplify_video_thumb/2126811044047949825/img/gtYiQZYAL0rjpPb-?format=webp&amp;name=small" alt="代码复刻低多边形Q版少女模型" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gamemangaanime-434185&amp;lang=zh">代码复刻低多边形Q版少女模型</a></b><br><sub>Claude Sonnet 5.5 · @gamemangaanime · 🔖 464</sub><br>一个穿红披风的Q版少女低面数模型，和原画从多个角度对照。作者先让 GPT-Image 2.6 直接按低多边形风格出图，再把图交给用 Sonnet 5.5 的 Claude Code，让它靠计算把模型画出来。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/bridgemindai/status/2104662073561264283"><img src="https://pbs.twimg.com/amplify_video_thumb/2104661508869222400/img/YwEGwdlVIWPkMDyt?format=webp&amp;name=small" alt="一次生成的第一人称丧尸射击游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bridgemindai-264283&amp;lang=zh">一次生成的第一人称丧尸射击游戏</a></b><br><sub>Claude Sonnet 5.5 · @bridgemindai · 🔖 211</sub><br>第一人称视角里有步枪、任务清单和小地图，夜色街道上散着路锥、汽车和倒地的丧尸。Sonnet 5.5 开最高档一次做成，耗时 49 分钟、花费 177 美元。</td><td width="50%" valign="top"><a href="https://x.com/vib3coded/status/2118465677455478784"><img src="https://pbs.twimg.com/amplify_video_thumb/2118465463856328704/img/pwDo2V38sTzUxiQe?format=webp&amp;name=small" alt="像素篮球总决赛满场观众" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vib3coded-478784&amp;lang=zh">像素篮球总决赛满场观众</a></b><br><sub>Claude Sonnet 5.5 · @vib3coded · 🔖 149 · <a href="https://x.com/vib3coded/status/2118465899158220956">提示词 ↗</a></sub><br>浮空球馆里两支像素球队打总决赛，带即时回放，观众还能在侧边栏当教练。Sonnet 5.5 用 Three.js 做成一个单独的网页。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=omedvibecodes-046527&amp;lang=zh">紫色法术对轰的暗黑奇幻首领战</a></b><br><sub>Claude Sonnet 5.5 · @OmedVibeCodes · 🔖 106</sub><br>新加入的职业在紫色光柱和残破尖塔间迎战首领 Tithe Reaper。作者称整个游戏都是用 Sonnet 5.5 Next 做的。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/zenbuaini/status/2105261845963817140"><img src="https://pbs.twimg.com/amplify_video_thumb/2105261441628643328/img/SRqN0MVwVJAdLodq?format=webp&amp;name=small" alt="打马屁股提速的搞怪赛马小游戏" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=zenbuaini-817140&amp;lang=zh">打马屁股提速的搞怪赛马小游戏</a></b><br><sub>Claude Sonnet 5.5 · @zenbuaini · 🔖 82</sub><br>竖屏 3D 赛马：拍打倔马的屁股让它提速，怒气条跟着上涨，屏幕弹出夸张的拟声大字。用 Sonnet 5.5 制作，可在线试玩。</td>
</tr>
</table>

[游戏与角色 全部 14 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-sonnet&c=game&lang=zh)

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/vib3coded/status/2104928244382277727"><img src="https://pbs.twimg.com/amplify_video_thumb/2104928086571589632/img/0lC4cYBJc1SCdmh3?format=webp&amp;name=small" alt="皮筋一圈圈把西瓜勒到爆开" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vib3coded-277727&amp;lang=zh">皮筋一圈圈把西瓜勒到爆开</a></b><br><sub>Claude Sonnet 5.5 · @vib3coded · 🔖 32 · <a href="https://x.com/vib3coded/status/2104928569415577640">提示词 ↗</a></sub><br>每点一下就给西瓜多套一根皮筋，瓜身被勒成葫芦腰，最后瓜皮、瓜瓤和瓜子四处飞溅。Sonnet 5.5 用 Three.js 做成一个单网页的可玩小玩具。</td><td width="50%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/RLanceMartin/status/2104637229465538850"><img src="https://pbs.twimg.com/amplify_video_thumb/2104630879092158464/img/MTTkmjHa9mJGQdNu?format=webp&amp;name=small" alt="模型自写画笔引擎重绘城市照片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rlancemartin-538850&amp;lang=zh">模型自写画笔引擎重绘城市照片</a></b><br><sub>Claude Sonnet 5.5 · @RLanceMartin · 🔖 33</sub><br>给 Claude Sonnet 5.5 一张日落天际线照片，它用 Python 写画笔引擎，渲染后自己看、自己改。视频里画面逐步成形，并与 Sonnet 5、Opus 5.5 的结果对照。</td><td width="50%"></td>
</tr>
</table>

### 🪞 让 AI 讲自己

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/kevin_t_ngo/status/2105004703906218366"><img src="https://pbs.twimg.com/amplify_video_thumb/2105003354455957504/img/ELGK9hwas0z3koWI?format=webp&amp;name=small" alt="AI 讲训练它的工程师的一天" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kevin_t_ngo-218366&amp;lang=zh">AI 讲训练它的工程师的一天</a></b><br><sub>Claude Sonnet 5.5 · @kevin_t_ngo · 🔖 623</sub><br>竖屏手绘涂鸦记录一位工程师从早晨咖啡、对着屏幕干活到城市亮灯的一天，旁白来自她正在训练的 AI。每一帧由 Claude Sonnet 5.5 用 JavaScript 画出，配音用 Gemini 3.8 Flash TTS。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=blueemi99-619623&amp;lang=zh">模型讲述身为语言模型的感受</a></b><br><sub>Claude Sonnet 5.6 · @blueemi99 · 🔖 188</sub><br>一部 6 分钟短片，讲做语言模型是什么感觉：词语星云、手写信和食谱、围着发光球体的情绪词，配字幕和声音。作者称由尚未发布的 Sonnet 5.6 纯代码完成。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=abhinavxj-068964&amp;lang=zh">Sonnet 5.5 给自己拍发布片</a></b><br><sub>Claude Sonnet 5.5 · @AbhinavXJ · 🔖 262 · <a href="https://x.com/AbhinavXJ/status/2104805179401068964">提示词 ↗</a></sub><br>近黑底色上，衬线大数字、图表和文档卡片依次滑过，像一支正式的模型发布片。作者让 Claude Sonnet 5.5 给自己做发布视频，提示词放在回复里。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=thespacerr-354723&amp;lang=zh">天空下低头看手机的剪影</a></b><br><sub>Claude Sonnet 5.5 · @TheSpacerr · 🔖 202 · <a href="https://x.com/TheSpacerr/status/2105744712330354723">提示词 ↗</a></sub><br>全片无字，一排排人影低头盯着发光的屏幕，身后的白天慢慢变成星夜。作者让 Claude Sonnet 5.5 用画面表达它最讨厌人类什么。</td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
