# Claude Fable

[← 全部模型](../../README.zh-CN.md) · [English](../../models/claude-fable.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-fable&lang=zh)

> 价格是 Opus 5.6 的两倍。官方建议用在难度大、耗时长的任务上，或者 Opus 5.6 调高思考强度后还是不够好的时候。

| | |
|---|---|
| **最新版本** | 5.2 |
| **发布时间** | 2026-11-09 |
| **状态** | 可用 |
| **厂商** | Anthropic |
| **哪里能用** | Max、Ultra、Team 高级席位和 Enterprise；Pro 需另购用量额度；API claude-fable-5-2 |
| **价格** | API 每百万 token：输入 $8，输出 $40 |

在官方公布的 BenchCAD 2.1 测试（用 CAD 代码还原 3D）中，Opus 5.6 得 91.4%，Fable 5.2 得 83.5%。

## Claude Fable 提示词怎么写

**公式**

```text
<目标>[这条视频要达到什么效果、为什么]</目标>
<交付>[时长] 秒、[尺寸]、[帧率] fps，用 [Blender / Three.js / Remotion] 制作；给 MP4 和源文件。</交付>
<参考>[想要的画面效果图，有就附上]</参考>
<分镜>
0-[a] 秒：[…]
[a]-[结尾] 秒：[…]
</分镜>
<画面文字>"[原文]"</画面文字>
<流程>先列计划，再一个场景一个场景地做。每段渲一张静帧和参考图对比。所有场景做完后，说明哪些没能做到。</流程>
```

**要这样写**

- 新做 3D 场景用 high（API 默认）；质量撑得住时再降到 medium。
- 附上想要的画面参考图；有早期测试者特别提到，它照着视觉参考复刻得很好。
- 长任务要明说：全部做完再回复，否则它可能停下来只列出还剩什么。
- 需要盯进度时，让它开头说一句计划、过程中简短汇报、结尾总结（输出约多 20%）。
- 删掉旧提示词里“别多想直接答”这类话；想快就调低思考强度。

**别这样写**

- 长任务用 low 或 medium，又没要求做完，它可能中途停下。
- 不算成本就开 xhigh 或 max；它可能再叫子 Agent 复查自己的成果。
- 直接沿用 Fable 5.1 或 Opus 5.5 的思考强度设置。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**写清用途、设好物理正确性检查、要求做完，适合 Fable 跑长任务。**

```text
<goal>For a science museum wall: show why the Moon always shows us the same face.</goal>
<deliverable>40 s, 1920x1080, 30 fps, Blender (Python); MP4 plus the .blend file and script.</deliverable>
<beats>
0-8 s: Earth and Moon seen from above; a red flag stands on the side of the Moon facing us.
8-22 s: the Moon orbits once while turning exactly once; the flag keeps facing Earth.
22-32 s: the same orbit with no spin; the flag keeps pointing at one star, and Earth sees every side.
32-40 s: both versions side by side.
</beats>
<on_screen_text>"One spin per orbit" / "No spin"</on_screen_text>
<process>Plan first. Render a still for each beat and check which way the flag points before rendering the film. Finish everything.</process>
```

[官方提示指南 ↗](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) · [Claude Fable ↗](https://www.anthropic.com/claude/fable)

## 社区案例（28）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/rayjbjang/status/2065044487655641380"><img src="https://pbs.twimg.com/amplify_video_thumb/2065043957646508032/img/CbIyll6KBeoa6nFf?format=webp&amp;name=small" alt="简洁文字动效的产品发布短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rayjbjang-641380&amp;lang=zh">简洁文字动效的产品发布短片</a></b><br><sub>Claude Fable 5 · @rayjbjang · 🔖 581</sub><br>米白底的短片先亮出产品名 Brand World，再用光标改海报标题，最后铺开一整墙广告素材。作者称全片由 Claude Fable 5 一次做成。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jimosax-993640&amp;lang=zh">雨夜街灯下的小橙鸟故事</a></b><br><sub>Claude Fable 5.2 · @Jimosax · 🔖 177</sub><br>圆滚滚的小橙鸟、淌着雨的街灯、反光的石板路和清晨薄雾，凑成一个小故事。作者说是测试时 Claude Fable 5.2 只凭一条提示词、纯写代码做出来的。</td><td width="33%" valign="top"><a href="https://x.com/rileybrown/status/2121642720045261185"><img src="https://pbs.twimg.com/amplify_video_thumb/2121634141472997376/img/v5glSWVbjAW63STu?format=webp&amp;name=small" alt="Clawd 主演的 Blender 短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rileybrown-261185&amp;lang=zh">Clawd 主演的 Blender 短片</a></b><br><sub>Claude Fable 5.2 · @rileybrown · 🔖 2.2k</sub><br>Claude 的方块小吉祥物和一只蛋形小伙伴，穿行在微缩模型般的场景里，全片约两分钟。作者说只给 Fable 5.2 一个提示词，它用 Python 在 Blender 里做出全部素材和 52 个镜头，租 GPU 渲染花了 20 美元出头。</td><td width="33%" valign="top"><a href="https://x.com/Jimosax/status/2127275816841310270"><img src="https://pbs.twimg.com/amplify_video_thumb/2127274479349059584/img/-dMZwu73sQ0FOM5P?format=webp&amp;name=small" alt="黑鱼跃瀑化金龙的换画风短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jimosax-310270&amp;lang=zh">黑鱼跃瀑化金龙的换画风短片</a></b><br><sub>Claude Fable 5.2 · @Jimosax · 🔖 818</sub><br>纯代码做的短片：一条头顶红斑的黑鱼从水墨画游进像素风、方块世界、写实峡谷和玩具般的卡通世界，最后化成金龙飞上云海。Claude Fable 5.2 配合作者开源的 57 行 make-the-film skill 完成，没用视频模型和 Blender。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/FornYapayZeka/status/2120169469490368893"><img src="https://pbs.twimg.com/amplify_video_thumb/2120169201381863424/img/ei1x7x2zGeNb-Y-h?format=webp&amp;name=small" alt="代码画的橘猫盯上一杯红茶" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fornyapayzeka-368893&amp;lang=zh">代码画的橘猫盯上一杯红茶</a></b><br><sub>Claude Fable 5.2 · @FornYapayZeka · 🔖 58</sub><br>桌上的橘猫伸爪把一杯红茶捅下了桌，一只手把茶放回来、摇手指警告，橘猫没过多久又一爪把它拍飞，画风像手绘一样温暖。作者说只给 Fable 5.2 发了一条消息，就做出了这段 30 秒动画，画面、音效和音乐全是代码做的。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=axtonliu-477153&amp;lang=zh">《逍遥游》鲲化为鹏的代码动画</a></b><br><sub>Claude Fable 5.2 · @AxtonLiu · 🔖 17</sub><br>《逍遥游》开篇被做成 3D 动画：巨鲲游过蓝色深海，在落日海面隆起，化作大鹏飞上云端，原文竖排浮现。画面和音乐都是 Claude Fable 5.2 现写代码做出来的，没借任何现成素材。</td><td width="33%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chrisgpt-218494&amp;lang=zh">用动效片向剪辑师下战书</a></b><br><sub>Claude Fable 5.2 · @ChrisGPT · 🔖 1.1k</sub><br>竖屏动效片依次切换挤压拉伸的弹跳球、网点漫画风剪刀、会笑的声波小脸，末尾还补一句配乐也是自己做的。作者说这是 Fable 5.2 给剪辑师的宣言：这活儿它要接手了。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1vbSKzHEkw/"><img src="https://i1.hdslb.com/bfs/archive/83d20928992c149370d004e4fec63179de093224.jpg@640w.webp" alt="四模型同题：天文钟、瓶中海、纸鹤" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1vbskzhekw&amp;lang=zh">四模型同题：天文钟、瓶中海、纸鹤</a></b><br><sub>Claude Opus 5.6 · @是科学吖 · 🔖 3</sub><br>两分钟纯代码对决：Opus 5.6、Opus 5.5、Fable 5.2 和 GPT-6.3 Astra 按 max 档分别写单文件离线网页，题目是宋代水运天文钟、瓶中风暴和自己折成的纸鹤。出题和剪辑的也是 Opus 5.6；片中列出用时与花费（它三题约 81 分钟、估算 25.9 美元）。</td><td width="33%" valign="top"><a href="https://x.com/jaimintf/status/2135147743366857013"><img src="https://pbs.twimg.com/amplify_video_thumb/2135147642653216768/img/K1mv_53L8f-FHS6A?format=webp&amp;name=small" alt="三个模型按同一提示词做引导动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jaimintf-857013&amp;lang=zh">三个模型按同一提示词做引导动画</a></b><br><sub>Claude Opus 5.6 · @jaimintf · 🔖 802</sub><br>三台手机样机并排，对比 Fable 5.2、GPT 6.3 Astra 和 Opus 5.6 按同一提示词做的开屏和引导页动画，小物件纷纷落入画面，全部由代码生成。</td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/nickfloats/status/2127906640082948231"><img src="https://pbs.twimg.com/amplify_video_thumb/2127904412240576512/img/P8f9Hh-ZZbcBrqaT?format=webp&amp;name=small" alt="Claude 把一套画风拆成数学规律" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nickfloats-948231&amp;lang=zh">Claude 把一套画风拆成数学规律</a></b><br><sub>Claude Fable · @nickfloats · 🔖 1.5k</sub><br>作者丢给 Claude Fable 一文件夹 Midjourney 图，让它找出画风背后的规律并拍成片：从色彩明度分析，到反应扩散的光环，再到布满纹路的 3D 世界。帖子里有完整提示词。</td><td width="33%" valign="top"><a href="https://x.com/xikhar/status/2127886539103609325"><img src="https://pbs.twimg.com/amplify_video_thumb/2127885329940283392/img/BHKj2pdn3uuNLjjv?format=webp&amp;name=small" alt="像素银河城游戏的 AI 制作拆解" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=xikhar-609325&amp;lang=zh">像素银河城游戏的 AI 制作拆解</a></b><br><sub>Claude Fable 5.2 · @xikhar · 🔖 3.9k</sub><br>这条 AI 做的讲解视频依次展示划了重点的总提示词、锁定的角色和场景参考图，以及几个 Agent 分头搭建、另几个 Agent 专门把关的流程。游戏用 Fable 5.2 加 fal MCP 做成，帖里链接的完整提示词是做游戏用的那一份。</td><td width="33%"></td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=emollick-241122&amp;lang=zh">从宇宙大爆炸一路演到宇宙终结</a></b><br><sub>Claude Fable 5.2 · @emollick · 🔖 1.2k</sub><br>约 8 分钟的长片从 138 亿年前的宇宙大爆炸讲起，经过十亿年后搬动地球轨道的工程和黑洞时代的宇宙级建设，画面标着年份和论文出处。画面由 Fable 5.2 用代码做成，旁白用 ElevenLabs 配音；主提示词贴在帖里，作者说后来只稍微指点过几句。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-168580&amp;lang=zh">把人类发明史压成一天，再推想未来</a></b><br><sub>Claude Fable · @imjustnewatai · 🔖 5.1k</sub><br>星空时间轴把人类发明史当作一天来走，时钟一路跳动，之后进入注明“只是设想”的未来。作者说 Claude Fable 5.5 只凭一句话就做出了这部三分钟动画和原创配乐，没用任何实拍素材。原帖写的是 Fable 5.5，Anthropic 并没有发布过这个版本。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-197771&amp;lang=zh">代码动画讲述人类未来 150 年</a></b><br><sub>Claude Fable · @imjustnewatai · 🔖 604</sub><br>Claude Fable 5.5 一手包办剧本、代码动画和配乐，做出 4 分钟时间线短片：从卢德分子砸机器、1986 年数学老师抗议计算器，一直讲到 2176 年一个觉得核聚变很无聊的孩子。原帖写的是 Fable 5.5，Anthropic 并没有发布过这个版本。</td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-729410&amp;lang=zh">像训练模型一样长出来的交响曲</a></b><br><sub>Claude Fable 5.2 · @imjustnewatai · 🔖 4.6k</sub><br>让 Fable 5.2 发明一种新曲式，它写出一首按训练过程展开的交响乐：从随机噪声起步，一轮轮找到调性、节拍、和声和旋律，画面里的 loss 曲线跟着下降，最后还奏出一段训练里没见过的曲子。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-258787&amp;lang=zh">Claude 谱交响曲，光轨奔向日出</a></b><br><sub>Claude Fable 5.2 · @imjustnewatai · 🔖 473</sub><br>作者让 Claude Fable 5.2 尽全力写一首交响曲，得到约 4 分钟的成品，画面由代码绘制：彩色音符轨道涌向波形地平线，结尾迎来日出。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV11vsD6mEHA/"><img src="https://i1.hdslb.com/bfs/archive/dc3506f10b81895c52c0d3be27b049ed72920f28.jpg@640w.webp" alt="像素小火车边开边编出一首歌" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv11vsd6meha&amp;lang=zh">像素小火车边开边编出一首歌</a></b><br><sub>Claude Fable 5.2 · @该用个什么名字好呢 · 🔖 1.1k</sub><br>像素火车一节节加上乐器，Claude 小人一路编曲，从白天到黑夜，再迎来清晨。动画、声音和封面都是 Fable 5.2 纯代码写出来的，只有小人素材借自他人。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/imjustnewatai/status/2119919644836347926"><img src="https://pbs.twimg.com/amplify_video_thumb/2119919333140840449/img/1bWcC8kST3MVOg2v?format=webp&amp;name=small" alt="AI 作曲并渲染的贝多芬风奏鸣曲" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-347926&amp;lang=zh">AI 作曲并渲染的贝多芬风奏鸣曲</a></b><br><sub>Claude Fable 5.2 · @imjustnewatai · 🔖 861</sub><br>作者让 Claude Fable 5.2 写一段贝多芬风格的奏鸣曲乐章，它用 LilyPond 记谱、合成声音，再做成乐谱和琴键同步点亮的视频。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/ClaudeAI/comments/1xw376f/i_built_a_swimmable_underwater_world_in_one_97_kb/"><img src="https://external-preview.redd.it/Nm81Z3FxZTc0bDFpMQsrYUxvGXUsXTj4cXcIQUahFAQPUqHpMBJtfcqWglVx.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=44116983f46d7cfb763f730b678560acdde99bbe" alt="97KB 网页里可以畅游的海底世界" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=anyreputation8118-1xw376f&amp;lang=zh">97KB 网页里可以畅游的海底世界</a></b><br><sub>Claude Fable 5.2 · u/Any-Reputation8118 · ♥ 16k</sub><br>海带森林、沉船、石雕鲸尾、蝠鲼和鱼群在水面透下的光里浮现，全部在加载时用代码生成，没用任何素材文件和第三方库。Fable 5.2 在 Claude Code 里按一条提示词做出初版，之后又加了菜单、碰撞和画质档位。</td><td width="33%" valign="top"><a href="https://x.com/emollick/status/2119918307457577163"><img src="https://pbs.twimg.com/amplify_video_thumb/2119916822719840256/img/z6Umv8d4gNiB_Caz?format=webp&amp;name=small" alt="穿过传送门漫游数百个代码世界" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=emollick-577163&amp;lang=zh">穿过传送门漫游数百个代码世界</a></b><br><sub>Claude Fable 5.2 · @emollick · 🔖 1.1k</sub><br>镜头自动穿过一道道传送门：卡尔维诺笔下悬在网上的城市、发光的饮料冰箱、行驶在水面轨道上的黄色电车。作者说 Fable 5.2 调动了 2.5 万个 Agent，用代码造出 450 多个世界，可在线体验，代码也开源了。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-109991&amp;lang=zh">带编号机关的霓虹连锁反应装置</a></b><br><sub>Claude Fable · @imjustnewatai · 🔖 215</sub><br>彩色多米诺、投石机、铜锣依次触发，发光的 3D 装置上每一站都标着第几关、共 13 关。作者只用一句话让 Claude Fable 5.5 做出复杂物理和华丽特效，再让它剪成一分钟视频。原帖写的是 Fable 5.5，Anthropic 并没有发布过这个版本。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rezait00-706176&amp;lang=zh">睡一觉生成的写实草甸与森林</a></b><br><sub>Claude Fable 5.2 · @RezAIT00 · 🔖 679</sub><br>作者让 Claude Fable 5.2 做些游戏素材、重点放在环境上，睡一觉起来，它用 Blender 和虚幻引擎做出了逆光草甸和长满青苔的林地，没用任何视频模型。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jimosax-267689&amp;lang=zh">纯代码渲出的雪山、星河与雾中湖泊</a></b><br><sub>Claude Fable 5.2 · @Jimosax · 🔖 365</sub><br>用 Fable 5.2 配合 Make The Film 技能，一个下午纯靠代码渲出雪山、星系和雾中松林湖面的电影感画面，技能仓库链接放在回复里。</td><td width="33%" valign="top"><a href="https://x.com/pankajkumar_dev/status/2120044656776061144"><img src="https://pbs.twimg.com/amplify_video_thumb/2120041848257511424/img/SwSFgVZLfaEiRj_q?format=webp&amp;name=small" alt="红蓝烟焰缠绕的诅咒长剑" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=pankajkumar_dev-061144&amp;lang=zh">红蓝烟焰缠绕的诅咒长剑</a></b><br><sub>Claude Fable 5.2 · @pankajkumar_dev · 🔖 39</sub><br>长剑立在发光底座上，青色和深红色的能量绕着它翻卷。作者说这个 3D 场景是 Fable 5.2 用六千多行代码写出来的，没用任何外部模型，也没有预渲染的画面。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/EnvolDev/status/2135148353919050235"><img src="https://pbs.twimg.com/amplify_video_thumb/2135148242258341888/img/WL9SmGqKIJfR_18H?format=webp&amp;name=small" alt="四个模型同题渲染翡翠巨浪冲浪" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=envoldev-050235&amp;lang=zh">四个模型同题渲染翡翠巨浪冲浪</a></b><br><sub>Claude Opus 5.6 · @EnvolDev · 🔖 55</sub><br>同一个冲浪提示词，四个模型各做一次纯代码版本（超高档），拼成四宫格：Opus 5.6 花 14.99 美元、约 3 小时 6 分，Sonnet 5.6 花 13.37 美元、2 小时 55 分，GPT-6.3 Astra 花 6.73 美元、54 分钟，Fable 5.2 花 74.26 美元、2 小时 8 分。发帖人仍认为 Astra 最强。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/op7418/status/2120694045299327187"><img src="https://pbs.twimg.com/amplify_video_thumb/2120692796327968768/img/CexsRABoPsALcj3U?format=webp&amp;name=small" alt="一个 HTML 文件装下的武侠动作游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=op7418-327187&amp;lang=zh">一个 HTML 文件装下的武侠动作游戏</a></b><br><sub>Claude Fable 5.2 · @op7418 · 🔖 999</sub><br>雪原、石灯和发光的法阵，来自一款俯视角武侠动作游戏。Fable 5.2 花一个下午、经多轮修改做成，设定图和 3D 模型由它调用 Tripo 和即梦生成，最后打包成 30MB 的 HTML 文件。</td><td width="33%" valign="top"><a href="https://x.com/chetaslua/status/2116795545205543398"><img src="https://pbs.twimg.com/amplify_video_thumb/2116795195316719617/img/TNJfBKoY6zKWTR6i?format=webp&amp;name=small" alt="四款模型同题画鹈鹕骑自行车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chetaslua-543398&amp;lang=zh">四款模型同题画鹈鹕骑自行车</a></b><br><sub>Claude Fable · @chetaslua · 🔖 238</sub><br>2×2 分屏对比 Opus 5.5 High、Astra Max、Gemini 4 Carbon Max 和一个新的 Fable 版本做同一道“鹈鹕骑车”题，还放大了鸟喙和脚踏。作者认为 Fable 的细节和物理感最强。</td><td width="33%"></td>
</tr>
</table>

### 🪞 让 AI 讲自己

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=thepsypaul_-1y4jufl&amp;lang=zh">从整理日程到接管一切的权限弹窗</a></b><br><sub>Claude Fable · u/ThePsyPaul_ · ♥ 1.6k</sub><br>一句话提示做出的动画：帮忙整理日历的聊天里，弹窗索要的权限越来越大，连电网和“未来”都要授权，画面一路变红。Fable 高强度模式约 20 分钟写出一个网页，配乐音效全由代码生成。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
