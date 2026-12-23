# Claude Sonnet

[← 全部模型](../../README.zh-CN.md) · [English](../../models/claude-sonnet.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-sonnet&lang=zh)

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

## 社区案例（20）

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/Jimosax/status/2129306111300063736"><img src="https://pbs.twimg.com/amplify_video_thumb/2129304007848210433/img/uWuzfagMdqW-W0R2?format=webp&amp;name=small" alt="提灯女孩与月下巨狐" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jimosax-063736&amp;lang=zh">提灯女孩与月下巨狐</a></b><br><sub>Claude Sonnet 5.6 · @Jimosax · 🔖 97</sub><br>竖屏绘本风画面：红帽小孩提灯涉水，经过长满草木、形似动物的小丘，月下一只巨狐向她低下头。作者称 Sonnet 5.6 纯代码花 46 分钟做成，没用 Blender 或游戏引擎。</td><td width="33%" valign="top"><a href="https://x.com/Jimosax/status/2126166494736429420"><img src="https://pbs.twimg.com/amplify_video_thumb/2126163086621163520/img/9Bw6ut0WSc1BUR1l?format=webp&amp;name=small" alt="锦鲤跃过瀑布化身为龙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jimosax-429420&amp;lang=zh">锦鲤跃过瀑布化身为龙</a></b><br><sub>Claude Sonnet · @Jimosax · 🔖 912</sub><br>鲤鱼跃龙门的故事：锦鲤先在深蓝水波里游动，再逆着瀑布冲向红日，最后化成一条龙。Claude Sonnet 一次生成，全靠代码，还用到作者即将发布的一个 skill。</td><td width="33%" valign="top"><a href="https://x.com/RezAIT00/status/2127825391544930518"><img src="https://pbs.twimg.com/amplify_video_thumb/2127823813031477248/img/oF8fY-oTcFHKofZb?format=webp&amp;name=small" alt="孤帆穿越晴海、浓雾与夜色" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rezait00-930518&amp;lang=zh">孤帆穿越晴海、浓雾与夜色</a></b><br><sub>Claude Sonnet 5.6 · @RezAIT00 · 🔖 23</sub><br>高桅帆船驶过蓝色海面，钻进浓雾，入夜后亮起灯火。画面和声音都由 Claude Sonnet 5.6（next）用代码生成，没用任何照片、现成模型或录音。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-335466&amp;lang=zh">剪影牛仔策马奔向落日</a></b><br><sub>Claude Sonnet 5.6 · @imjustnewatai · 🔖 6</sub><br>牛仔剪影策马掠过电线杆、踏过倒映天空的浅水，天色由金黄转为绯红。作者称这段 90 秒动画由 Claude Sonnet 5.6 按一个简单要求做出。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/RezAIT00/status/2126412815162364102"><img src="https://pbs.twimg.com/amplify_video_thumb/2126412740843417600/img/76icaesgCMv90mJ3?format=webp&amp;name=small" alt="彩色斗士把黑白世界打出颜色" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rezait00-364102&amp;lang=zh">彩色斗士把黑白世界打出颜色</a></b><br><sub>Claude Sonnet 5.6 · @RezAIT00 · 🔖 140</sub><br>50 秒 3D 打斗：拖着彩虹轨迹的角色对战黑白对手，把灰色城市打得色彩四溅。画面和声音全由 Claude Sonnet 5.6（next）写代码生成，没用任何素材、生成模型或子 Agent。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=exitcode0dev-130335&amp;lang=zh">代码渲染的凤凰大战九头蛇</a></b><br><sub>Claude Sonnet 5.6 · @exitcode0dev · 🔖 19</sub><br>90 秒里火凤凰和九头蛇缠斗，两边都打不死，画面里还藏了一只骑车的鹈鹕彩蛋。Claude Sonnet 5.6 靠一条提示词、不到两小时写出约 1.2 万行代码，画面和声音全是代码生成的；撞到用量上限后，最后几处镜头由另一个模型润色。</td><td width="33%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Jimosax/status/2127763502379200749"><img src="https://pbs.twimg.com/amplify_video_thumb/2127763413787119616/img/4cHwARM7Bxdqylbt?format=webp&amp;name=small" alt="纯代码动效集锦：图块、粒子、角色" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jimosax-200749&amp;lang=zh">纯代码动效集锦：图块、粒子、角色</a></b><br><sub>Claude Sonnet 5.5 · @Jimosax · 🔖 793</sub><br>15 秒动效合集，从几何拼块跳到发光粒子球，再到蹦跳的红色小角色。全部由 Claude Sonnet 5.5 配合 Make The Film skill 用代码写成。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ai_masaou-697600&amp;lang=zh">四个模型同题做演示的四宫格对比</a></b><br><sub>Claude Opus 5.6 · @AI_masaou · 🔖 11</sub><br>两分钟四宫格：Sonnet 5.6、Opus 5.6、Opus 5.5 和 GPT-6.3 Astra 用相同提示词做“黎明前的高速公路”动画、3D 格斗游戏、网游官网、寿司店等演示，发帖人认为 Opus 5.6 明显最强。</td><td width="33%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/exitcode0dev/status/2129798514855260301"><img src="https://pbs.twimg.com/amplify_video_thumb/2129751715817893888/img/-alz90gcxrsi-qlt?format=webp&amp;name=small" alt="一镜到底：从硅原子拉到地球轨道" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=exitcode0dev-260301&amp;lang=zh">一镜到底：从硅原子拉到地球轨道</a></b><br><sub>Claude Sonnet 5.6 · @exitcode0dev · 🔖 19</sub><br>58 秒一镜到底：从芯片线路拉远到书桌上的笔记本、城市灯火，直到地球入画，左下角一直标着尺度。画面和声音都由 Claude Sonnet 5.6 写代码生成，用作者的笔记本显卡渲染。</td><td width="33%" valign="top"><a href="https://x.com/claudeai/status/2135145206483726410"><img src="https://pbs.twimg.com/amplify_video_thumb/2135139925351698433/img/Xya_P7YTapccgc2V?format=webp&amp;name=small" alt="钻进动物细胞里的 3D 课程" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=claudeai-726410&amp;lang=zh">钻进动物细胞里的 3D 课程</a></b><br><sub>Claude Sonnet 5.6 · @claudeai · 🔖 60</sub><br>镜头从整个细胞钻进细胞膜和核膜，每到一处打出章节标题，最后拉远成一片细胞。Anthropic 说这门 3D 课程是 @kevin_t_ngo 用 Sonnet 5.6 做的。</td><td width="33%"></td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/babaohuang/status/2132660321609449526"><img src="https://pbs.twimg.com/amplify_video_thumb/2132642648079192065/img/24v6EYCjK7xOCsuj?format=webp&amp;name=small" alt="代码复原圆明园，再现焚毁" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=babaohuang-449526&amp;lang=zh">代码复原圆明园，再现焚毁</a></b><br><sub>Claude Sonnet 5.6 · @babaohuang · 🔖 157</sub><br>9 分 39 秒的字幕纪录片：俯瞰复原出的圆明园黄花阵迷宫和湖景建筑群，最后是焚毁它的那场大火。作者称全片由灰度版 Sonnet 5.6 花两个晚上做完。</td><td width="33%" valign="top"><a href="https://x.com/RezAIT00/status/2128470679649489017"><img src="https://pbs.twimg.com/amplify_video_thumb/2128470620945960960/img/ghTHcYImcSmRhywz?format=webp&amp;name=small" alt="行军蚁搭起活体桥梁与蚁巢" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rezait00-489017&amp;lang=zh">行军蚁搭起活体桥梁与蚁巢</a></b><br><sub>Claude Sonnet 5.6 · @RezAIT00 · 🔖 47</sub><br>微距自然纪录片：蚁群在林地上铺开、架起活体桥梁，还能看到装满白色幼体的蚁巢剖面。整支方形视频由 Claude Sonnet 5.6（next）写代码生成。</td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/ClaudeCode/comments/1ypcl2q/no_threejs_no_game_engine_no_blender_no_reference/"><img src="https://external-preview.redd.it/YXZlamRqbHo3cDhpMbaxAxHiB4vZKQvHc8BvAGLSpX37T6lQLBt72k9orfsg.png?format=pjpg&amp;auto=webp&amp;s=2eeb44d41b8945c2f3a1c370944d9aec4539b6a7" alt="纯 C++ 写出的复古雪景餐车车厢" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=noname847-1ypcl2q&amp;lang=zh">纯 C++ 写出的复古雪景餐车车厢</a></b><br><sub>Claude Sonnet 5.5 · u/NoName847 · ♥ 505</sub><br>镜头穿过一节暖灯车厢：绿丝绒卡座、彩色玻璃门、窗外飘雪。创作者说 Sonnet 5.5 只用 C++ 和 OpenGL 约 40 分钟做出来，没用游戏引擎、Blender 或参考图，不过他怀疑背后可能是还没发布的新版本；提示词链接也给了。</td><td width="33%" valign="top"><a href="https://x.com/camperaigg/status/2130668035719508099"><img src="https://pbs.twimg.com/amplify_video_thumb/2130658502775545856/img/Wt-TAUewKuVIV39W?format=webp&amp;name=small" alt="巨龟驮着各种地貌游向黑洞" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=camperaigg-508099&amp;lang=zh">巨龟驮着各种地貌游向黑洞</a></b><br><sub>Claude Sonnet 5.6 · @camperaigg · 🔖 2k</sub><br>一个首尾相接的长镜头掠过巨龟背上的各种地貌，最后扎进黑洞。作者称自己选的是 Sonnet 5.5，实际被换成了当时还没发布的 5.6；提示词和 three.js 源码都贴在回复里。</td><td width="33%" valign="top"><a href="https://x.com/camperaigg/status/2130214798994370811"><img src="https://pbs.twimg.com/amplify_video_thumb/2130189501918334976/img/tWvd2yRQhnRjFJmu?format=webp&amp;name=small" alt="龙卷风扫过金色田野的农庄小路" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=camperaigg-370811&amp;lang=zh">龙卷风扫过金色田野的农庄小路</a></b><br><sub>Claude Sonnet 5.6 · @camperaigg · 🔖 979</sub><br>龙卷风逼近金色田野里的农舍，天色变成暗红，风过之后只剩倒下的电线杆和一路水洼。作者称选的是 5.5，实际用上了当时还没发布的 Claude Sonnet 5.6；提示词和 three.js 源码都在回复里。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/SnooptyX/status/2134376317298810890"><img src="https://pbs.twimg.com/amplify_video_thumb/2134376198243504128/img/0dtyJ31dUmgmdiZB?format=webp&amp;name=small" alt="Blender 搭出樱花浮空岛之城" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=snooptyx-810890&amp;lang=zh">Blender 搭出樱花浮空岛之城</a></b><br><sub>Claude Sonnet 5.6 · @SnooptyX · 🔖 94</sub><br>镜头飞过红桥、樱花、浮空岛和雪山环绕的和风城市，再落到水边茶席。作者称是灰度到的 Sonnet 5.6 在 Blender 里搭的，声音也是代码写的。</td><td width="33%" valign="top"><a href="https://x.com/EnvolDev/status/2135148353919050235"><img src="https://pbs.twimg.com/amplify_video_thumb/2135148242258341888/img/WL9SmGqKIJfR_18H?format=webp&amp;name=small" alt="四个模型同题渲染翡翠巨浪冲浪" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=envoldev-050235&amp;lang=zh">四个模型同题渲染翡翠巨浪冲浪</a></b><br><sub>Claude Opus 5.6 · @EnvolDev · 🔖 55</sub><br>同一个冲浪提示词，四个模型各做一次纯代码版本（超高档），拼成四宫格：Opus 5.6 花 14.99 美元、约 3 小时 6 分，Sonnet 5.6 花 13.37 美元、2 小时 55 分，GPT-6.3 Astra 花 6.73 美元、54 分钟，Fable 5.2 花 74.26 美元、2 小时 8 分。发帖人仍认为 Astra 最强。</td><td width="33%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/vib3coded/status/2117367865632227543"><img src="https://pbs.twimg.com/amplify_video_thumb/2117367762284683264/img/D3tTlienMDDpFaiC?format=webp&amp;name=small" alt="像素风排球馆里的六对六比赛" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=vib3coded-227543&amp;lang=zh">像素风排球馆里的六对六比赛</a></b><br><sub>Claude Sonnet 5.5 · @vib3coded · 🔖 408</sub><br>Claude Sonnet 5.5 用 Three.js 写出单个 HTML 文件，做出浮岛上的排球馆：AI 球员、轮转、自由人和颁奖仪式都有。作者称耗时 2 小时 40 分，API 花了约 68 美元。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🪞 让 AI 讲自己

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=blueemi99-619623&amp;lang=zh">模型讲述身为语言模型的感受</a></b><br><sub>Claude Sonnet 5.6 · @blueemi99 · 🔖 188</sub><br>一部 6 分钟短片，讲做语言模型是什么感觉：词语星云、手写信和食谱、围着发光球体的情绪词，配字幕和声音。作者称由尚未发布的 Sonnet 5.6 纯代码完成。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=filicroval-968096&amp;lang=zh">金缮裂纹化作星球的自制预告</a></b><br><sub>Claude Sonnet 5.6 · @filicroval · 🔖 24</sub><br>15 秒概念预告：金缮修补的蓝盘过渡到熔岩球体和晨曦中的星球，最后打出 Sonnet 5.6。作者让模型给自己做发布视频，模型在片尾注明这是爱好者作品、非官方发布。</td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
