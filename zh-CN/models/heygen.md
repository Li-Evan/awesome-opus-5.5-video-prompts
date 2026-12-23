# HeyGen

[← 全部模型](../../README.zh-CN.md) · [English](../../models/heygen.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=heygen&lang=zh)

> 用照片或视频加台词做口播数字人，Video Agent 能按一段需求做出整条视频；HeyGen Video 1 可按文字和参考素材生成 5 到 30 秒片段。

| | |
|---|---|
| **最新版本** | Avatar 6 |
| **发布时间** | 2026-11-17 |
| **状态** | 可用 |
| **厂商** | HeyGen |
| **哪里能用** | HeyGen 网页和手机 App、API、MCP |
| **价格** | 免费版每月 3 条；Creator 每月 29 美元，Pro 49 美元；API：Avatar 6 每分钟 3 美元起，HeyGen Video 1 每秒 0.02 美元起 |
| **单条时长** | 数字人随音频长度；Video 1 为 5-30 秒 |
| **分辨率** | Avatar 6 为 1080p 或 2K；Video 1 为 480p 到 2K |
| **声音** | 人声、对白、音效、环境声 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

克隆真人需要本人同意；用真人视频做参考仅限企业版。

## HeyGen 提示词怎么写

**公式**

```text
Video Agent：
给[受众]做一条[时长]的[竖屏/横屏]视频。
语气：[比如亲切、带点自嘲]。
画面：[美术方向、颜色、动效]。
台词：“[第一人称台词，照着念]”

HeyGen Video：
[焦段和景别]，[机位]。[地点]里，[人物及质感细节][做什么、手碰到哪里]。[光线]。
[人物]说：“[短台词]”。声音：[有哪些声音]。不要配乐。
```

**要这样写**

- 台词最关键：用第一人称讲成一个小故事。
- 用一句话定语气，别写时间戳。
- 想控制分场，就把完整台词贴进去。
- 用 HeyGen Video 时写清焦段和机位，别只写氛围。
- 英文台词按每秒约 2.5 个词估算时长。
- HeyGen Video 想要真实皮肤，就写出质感并注明不磨皮。

**别这样写**

- Video Agent 里别写“不要空镜”，直接写想要什么。
- 别用一连串提问撑起整段台词。
- HeyGen Video 别指望长段屏幕文字和手部特写能做好。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**Video Agent：时长、横竖屏、语气、画面风格，再贴原台词。**

```text
A 20-second portrait video for new tenants about recycling. Tone: warm and a little self-deprecating. Look: a bright shared kitchen, one presenter, simple captions.
Script: "When I moved in, I put a pizza box in the paper bin. Turns out greasy cardboard goes with food waste. Glass goes in the blue bin by the gate, and batteries go to the front desk. Three rules, and you're set."
```

**HeyGen Video 1：写清镜头、手的动作、光线和声音，明确不要标志和配乐。**

```text
Locked-off 50mm medium shot in a small shoe repair shop. A man in his sixties with grey stubble and a worn denim apron holds a brown leather boot on the bench, his left hand around the heel while his right presses a new sole into place. Soft window light from the left, muted colours, visible skin texture, no retouching. He looks up and says, "Good soles can be replaced. Good leather can't." Sounds: a quiet workshop and a tram passing outside. No music, no logos, no printed words.
```

[官方提示指南 ↗](https://developers.heygen.com/docs/writing-effective-video-prompts) · [HeyGen ↗](https://www.heygen.com)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 光圈原理旁白讲解

纯旁白：声明不要数字人，再给配色、线条、动效气质和概念顺序。

```text
Create a 1-minute video about camera aperture. Use minimal science diagrams and visualizations. No avatar needed, only voice-over. Cool neutrals (navy, cyan), thin-line diagrams, and slow elegant motion. B-roll is abstract scientific illustrations. Sequencing: definition → diagram expansion → conceptual layering, with fade-through transitions.
```

<details><summary>中文译文</summary>

```text
做一条 1 分钟的相机光圈讲解视频。使用极简的科学示意图和可视化。不要数字人，只要旁白。冷调中性色（藏青、青色）、细线图解、缓慢优雅的动效。B-roll 用抽象的科学插图。顺序：定义 → 图解展开 → 概念层层叠加，用淡入淡出过渡。
```

</details>

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/references/official-prompt-guide.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · 版权归 HeyGen（MIT）；提示词原样摘录（仅去掉外层引号和代码框），另附中文翻译。</sub>

### 数字人反钓鱼合规培训

四句话交代主讲人、主题、必讲内容和动效图形怎么配合。

```text
Use a professional female avatar. Make a compliance training video explaining phishing in detail. Use examples and list top watch-outs. Leverage motion graphics as A-roll overlay and B-roll to help explain core concepts.
```

<details><summary>中文译文</summary>

```text
使用一位专业的女性数字人。做一条合规培训视频，详细讲解网络钓鱼。用实例并列出最需要警惕的要点。用动态图形做 A-roll（主画面）叠加层和 B-roll，帮助解释核心概念。
```

</details>

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/references/official-prompt-guide.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · 版权归 HeyGen（MIT）；提示词原样摘录（仅去掉外层引号和代码框），另附中文翻译。</sub>

### 五层结构的数据 B-roll

背景、主数字、卡片、滚动条、特效五层叠加，每层都配一个运动动词（砸入、级联、滚数）。

```text
SCENE 2 — FULL SCREEN B-ROLL (12s)
[NO AVATAR — motion graphic only]
VOICEOVER: "One-point-eight-five million signups. Twenty-eight percent month over month."
LAYER 1: Dark #1a1a1a background with thin grid lines pulsing at 8% opacity.
LAYER 2: "1.85M" SLAMS in from left, white Bold 140pt. "+28% MoM" appears in amber.
LAYER 3: Three stat cards CASCADE from top-right, staggered 0.3s.
         Each number COUNTS UP from 0.
LAYER 4: Bottom ticker scrolls: "Non-brand search +36% • Brand impressions 9.2M"
LAYER 5: Grid lines RIPPLE outward on "1.85M" slam.
Hard cut.
```

<details><summary>中文译文</summary>

```text
场景 2 — 全屏 B-ROLL（12 秒）
[不出现数字人——纯动态图形]
旁白：“一百八十五万注册。环比增长百分之二十八。”
图层 1：深色 #1a1a1a 背景，细网格线以 8% 不透明度脉动。
图层 2：“1.85M”从左侧砸入，白色粗体 140pt。“+28% MoM”以琥珀色出现。
图层 3：三张数据卡从右上角依次级联落下，间隔 0.3 秒。
         每个数字从 0 滚动累加。
图层 4：底部滚动条：“Non-brand search +36% • Brand impressions 9.2M”
图层 5：“1.85M”砸入时网格线向外泛起涟漪。
硬切。
```

</details>

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/references/motion-vocabulary.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · 版权归 HeyGen（MIT）；提示词原样摘录（仅去掉外层引号和代码框），另附中文翻译。</sub>

### 通用风格收尾块

可贴在任何视频提示词末尾：配色、B-roll 素材类型和章节结构。

```text
Use minimal, clean styled visuals. Blue, black, and white as main colors.
Leverage motion graphics as B-rolls and A-roll overlays. Use AI videos when necessary.
When real-world footage is needed, use Stock Media.
Include an intro sequence, outro sequence, and chapter breaks using Motion Graphics.
```

<details><summary>中文译文</summary>

```text
使用极简、干净的视觉风格。以蓝、黑、白为主色。
用动态图形做 B-roll 和 A-roll（主画面）叠加层。必要时使用 AI 视频。
需要实拍画面时用素材库。
用动态图形做片头、片尾和章节分隔。
```

</details>

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/references/official-prompt-guide.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · 版权归 HeyGen（MIT）；提示词原样摘录（仅去掉外层引号和代码框），另附中文翻译。</sub>

### 霓虹终端风格块

把风格写成具体规则：色号、字体动效、叠加层和转场方式。

```text
STYLE — NEON TERMINAL (custom): Black #0a0a0a background, neon green #00FF41 text,
cyan #00E5FF highlights. Monospaced type throughout. Terminal cursor blinks.
Text types on character by character. Scan-line overlay at 5% opacity.
Hard cuts only. Matrix-style code rain in transitions.
```

<details><summary>中文译文</summary>

```text
风格 — 霓虹终端（自定义）：黑色 #0a0a0a 背景，霓虹绿 #00FF41 文字，
青色 #00E5FF 高亮。全程等宽字体。终端光标闪烁。
文字逐字打出。叠加 5% 不透明度的扫描线。
只用硬切。转场用黑客帝国式代码雨。
```

</details>

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/references/prompt-styles.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · 版权归 HeyGen（MIT）；提示词原样摘录（仅去掉外层引号和代码框），另附中文翻译。</sub>

### 指定截图在何时出现

上传的素材要写清是什么、讲到哪儿时出现。

```text
Use the uploaded dashboard screenshot as B-roll when discussing analytics
```

<details><summary>中文译文</summary>

```text
讲到数据分析时，把上传的仪表盘截图用作 B-roll
```

</details>

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-avatar/references/asset-routing.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · 版权归 HeyGen（MIT）；提示词原样摘录（仅去掉外层引号和代码框），另附中文翻译。</sub>

### 脚本是主题而非逐字稿

附在视频代理提示词后，让它扩写脚本填满时长，而不是用空白停顿凑数。

```text
This script is a concept and theme to convey — not a verbatim transcript. You have full creative freedom to expand, elaborate, add examples, and fill the duration naturally. Do not pad with silence or pauses.
```

<details><summary>中文译文</summary>

```text
这份脚本是要传达的概念和主题，而不是逐字稿。你可以自由发挥：扩展、细化、补充例子，自然地填满时长。不要用静音或停顿凑时长。
```

</details>

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/SKILL.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · 版权归 HeyGen（MIT）；提示词原样摘录（仅去掉外层引号和代码框），另附中文翻译。</sub>

### 口播数字人的手势指令

Avatar 6 的 motion_prompt：用大白话写表情和手势，与台词分开传。

```text
Smile warmly and use small, open-handed gestures.
```

<details><summary>中文译文</summary>

```text
温暖地微笑，做小幅度、掌心张开的手势。
```

</details>

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-avatar/references/heygen-models.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · 版权归 HeyGen（MIT）；提示词原样摘录（仅去掉外层引号和代码框），另附中文翻译。</sub>

## 社区案例（12）

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/2127477867978137913"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2127477840488566784/pu/img/c1qf_qf2uIANtp_P?format=webp&amp;name=small" alt="深夜办公室里的裁员对峙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-137913&amp;lang=zh">深夜办公室里的裁员对峙</a></b><br><sub>HeyGen 1.0 · @LudovicCreator · 🔖 3</sub><br>30 秒手持质感的对手戏：深夜办公室里，女人质问那个把她要被裁的事瞒了两周的同事，男人边收拾东西边回避。用 HeyGen Video 1.0 生成，按秒写好的完整脚本放在首条回复里。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=alfariesh-214148&amp;lang=zh">只剩一年可活的妈妈录下365段视频</a></b><br><sub>HeyGen 1.0 · @alfariesh · 🔖 1</sub><br>动画短片：只剩一年可活的妈妈每天给儿子录一段话，AI 把最后一段锁住，直到儿子不再追问。画面用 Claude Code 调 HeyGen Video 1.0 生成，摄像界面、录像列表和调色用 HyperFrames 写代码叠加。</td><td width="33%" valign="top"><a href="https://x.com/Just_sharon7/status/2125204755647467634"><img src="https://pbs.twimg.com/amplify_video_thumb/2125204153018327040/img/VsF-FoHDvX4EXkAN?format=webp&amp;name=small" alt="没人记得的生日，小猫来补救" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=just_sharon7-467634&amp;lang=zh">没人记得的生日，小猫来补救</a></b><br><sub>HeyGen 1.0 · @Just_sharon7 · 🔖 206</sub><br>生日这天没人记得，Sophia 照常出门；家里的白猫 Luna 却用纸杯蛋糕和面粉给她张罗惊喜。这支 40 秒动画用 HeyGen Video 1.0 生成，是作者的参赛作品。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/JJEnglert/status/2113700991455617399"><img src="https://pbs.twimg.com/amplify_video_thumb/2113700120889880576/img/PV9amRgW2yaSAII1?format=webp&amp;name=small" alt="被同一个 AI 助手串起的一家人" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jjenglert-617399&amp;lang=zh">被同一个 AI 助手串起的一家人</a></b><br><sub>HeyGen 1.0 · @JJEnglert · 🔖 21</sub><br>男人在车里开怀大笑，穿红衣服的孩子和抱着小宝宝的女人来到家门口，随后一家人围坐吃晚饭，配音和环境音效贯穿全片。作者先用另一款模型做得很糟，又拿同一套脚本和分镜交给 HeyGen Video 1 重做。</td><td width="33%" valign="top"><a href="https://x.com/umesh_ai/status/2128018914932339162"><img src="https://pbs.twimg.com/amplify_video_thumb/2128017692481523712/img/XOAYMdguZFCEWNQK?format=webp&amp;name=small" alt="小绒球一口吃掉森林之光" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=umesh_ai-339162&amp;lang=zh">小绒球一口吃掉森林之光</a></b><br><sub>HeyGen 1.0 · @umesh_ai · 🔖 6</sub><br>明亮的 3D 动画小故事：白色小毛球把发光的果子当零食，结果森林的灯出了问题，只好靠一群动物伙伴救场。用 Codex 通过 MCP 调 HeyGen Video 1.0 生成。</td><td width="33%" valign="top"><a href="https://x.com/FutureVibesAi/status/2128480110798049629"><img src="https://pbs.twimg.com/amplify_video_thumb/2128479989322670081/img/f0VUjeiUD7H-5jbq?format=webp&amp;name=small" alt="加班妈妈读到女儿写给圣诞老人的信" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=futurevibesai-049629&amp;lang=zh">加班妈妈读到女儿写给圣诞老人的信</a></b><br><sub>HeyGen 1.0 · @FutureVibesAi · 🔖 4</sub><br>妈妈为了给女儿买泰迪熊拼命加班，最后还是空手回家，却看到女儿在给圣诞老人的信里只求妈妈能放一天假。作者用 HeyGen 做成动画参赛。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=cinemadrien-380826&amp;lang=zh">1829年法国森林里的火把起义</a></b><br><sub>HeyGen 1.0 · @Cinemadrien · 🔖 1</sub><br>雾气弥漫的历史短片：一名女子加入起义，要夺回乡民的森林，有火把队列、浓雾和字幕台词。灵感来自法国的少女战争事件，通过 MCP 用 HeyGen Video 1.0 生成。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/seiiiiiiiiiiru/status/1920315902983028845"><img src="https://pbs.twimg.com/amplify_video_thumb/1920315156036268032/img/RYEE4I9rr6m-Y13b?format=webp&amp;name=small" alt="卡通主播对口型讲 NotebookLM 播客" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=seiiiiiiiiiiru-028845&amp;lang=zh">卡通主播对口型讲 NotebookLM 播客</a></b><br><sub>HeyGen Avatar IV · @seiiiiiiiiiiru · 🔖 41</sub><br>一头绿色卷发、戴红蓝眼镜的卡通男子对口型讲日语，旁边的卡片写着所用工具。角色和口型都用 HeyGen 自带功能做成，模型是 Avatar IV，音频来自 NotebookLM 生成的播客。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jodessiah-573851&amp;lang=zh">霓虹城里的蒙面猫咪歌舞片</a></b><br><sub>HeyGen 1.0 · @jodessiah · ♥ 8</sub><br>原创动画歌舞片预告：反派的说唱、高处铁笼里的抒情曲，还有在屋顶守望的蒙面小白猫。画面全部来自 HeyGen Video 1.0，用 Claude Code 通过 MCP 调用并配合 ElevenLabs，歌曲是作者自己写的。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Imheyhomees/status/2126793203592450071"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2126793135258845184/pu/img/Mj6Jf3Ff5kGe2w_w?format=webp&amp;name=small" alt="导演一打板，同一句台词换类型" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imheyhomees-450071&amp;lang=zh">导演一打板，同一句台词换类型</a></b><br><sub>HeyGen 1.0 · @Imheyhomees · ♥ 2</sub><br>同一位老爷爷一遍遍说要一品脱牛奶，场景和装束从歌剧舞台换到哥特恐怖，再到空荡荡的试镜间。作者用 Claude Code 通过 MCP 调用 HeyGen Video 1.0，字幕用 HyperFrames 做。</td><td width="33%" valign="top"><a href="https://x.com/Imheyhomees/status/2127092185535311921"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2127092092316852224/pu/img/RGY1RINoyjLiGbpE?format=webp&amp;name=small" alt="旁白把买牛奶讲成了史诗大片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imheyhomees-311921&amp;lang=zh">旁白把买牛奶讲成了史诗大片</a></b><br><sub>HeyGen 1.0 · @Imheyhomees · 🔖 1</sub><br>穿黄毛衣的老爷爷只想买点牛奶，旁白偏要让他直面火湖里升起的巨龙，最后牛奶才倒进茶杯。作者在 Claude Code 里通过 MCP 调用 HeyGen Video 1.0，动态字幕用 HyperFrames 做。</td><td width="33%" valign="top"><a href="https://x.com/CaptainHaHaa/status/2125873801116446815"><img src="https://pbs.twimg.com/amplify_video_thumb/2125872847356588032/img/Dvv6Wcz13iIoRopm?format=webp&amp;name=small" alt="复古广告推销“明天的剩菜”" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=captainhahaa-446815&amp;lang=zh">复古广告推销“明天的剩菜”</a></b><br><sub>HeyGen 1.0 · @CaptainHaHaa · 🔖 19</sub><br>六十年代风格的女主持展示一盒新奇玩意儿，镀铬小烤箱里端出烤肉，再在绿色厨房里分盘上桌。这支伪广告由 HeyGen Video 1 生成，投给了 HeyGen 和 MiniMax 合办的比赛。</td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
