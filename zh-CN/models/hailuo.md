# 海螺（MiniMax H3）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/hailuo.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=hailuo&lang=zh)

> MiniMax 的视频模型，产品名叫海螺，权重公开。生成 4–15 秒原生立体声视频，支持多素材参考和视频编辑，最高 2K。

| | |
|---|---|
| **最新版本** | H3 |
| **发布时间** | 2026-07-31 |
| **状态** | 可用 |
| **厂商** | MiniMax |
| **哪里能用** | 海螺 AI、MiniMax API；开放权重（许可不含美、欧盟、英、韩） |
| **价格** | API $0.08/秒（768p）、$0.13/秒（2K）；Lite 版低至 $0.025/秒 |
| **单条时长** | 4–15 秒 |
| **分辨率** | 768p、2K |
| **声音** | 原生立体声，稳定支持 11 种对白语言 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

开放权重的许可不覆盖美国、欧盟、英国和韩国；年收入超过 2000 万美元要另行授权，商用产品界面须标明“MiniMax H3”。2K 模块和 Context-IR 改写器没有开源。2026-11-26 增加了更便宜的 Highspeed 和 Lite 版。H3 仓库还带官方提示词 skill：1 个通用写作 skill，8 个风格生成 skill。

## 海螺（MiniMax H3） 提示词怎么写

**公式**

```text
integrated_multimodal_description: [Shot 1] [画风]，[景别构图]，[主体][动作]。The camera [运镜] with [small/large] amplitude at [slow/fast] speed. The [声音特征] (S1) says: <d>[Chinese] [台词]</d> [Shot 2] At [00:05.000], the camera cuts to [新画面]。

overall_soundscape: [环境声和动作声]。

non_diegetic_music: [乐器、节奏、强弱变化，没有就写 N/A]。
```

**要这样写**

- 分镜总时长要对上视频长度；第二个镜头起标切换时间，如 At 00:05.000。
- 运镜写“方式+幅度+速度”，如 pushes in with small amplitude at slow speed。
- 说话人编号 S1、S2；&lt;d> 里只放语言标签和原话。
- 画面里的招牌和文字用英文双引号，保留原文。
- 描述部分用英文写，台词和歌词保留原语言。
- 写看得见、听得到的细节，别靠“电影感”“唯美”这类词。

**别这样写**

- 配乐别写情绪词，写乐器、速度和强弱变化；没有就写 N/A。
- API 里别同时传首尾帧和参考素材，两者不能混用。
- 参考模式里，同一个标签前后别指不同的东西。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**H3 官方三段式写法，时长设 10 秒。**

```text
integrated_multimodal_description: [Shot 1] Live-action, a medium shot frames a ferry ticket clerk counting coins in a small booth on a grey afternoon. The camera holds a static shot. The elderly man with a dry, slow voice (S1) says without looking up: <d>[English] Last boat's at six.</d> [Shot 2] At 00:05.000, the camera cuts to a wide view of the empty pier as a horn sounds offshore.

overall_soundscape: Coins click on the wooden counter, gulls call outside and water slaps against the pilings.

non_diegetic_music: A single slow accordion line that fades out near the end.
```

**在海螺或 API 上直接用大白话写，时长和画幅在参数里选。**

```text
傍晚的理发店里，老师傅给一个紧张的小男孩剪头发。镜头缓慢推近到男孩的眼睛。师傅用低沉温和的声音说："别怕，剪完请你吃冰棍。"背景是电风扇声和街上的车铃，没有配乐。
```

[官方提示指南 ↗](https://github.com/MiniMax-AI/MiniMax-H3/tree/main/skills/h3-prompt-writing) · [Hailuo (MiniMax H3) ↗](https://hailuoai.video/)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 带左移指令的海浪礁石

Hailuo 的运镜写在方括号里，例如 [Truck left] 表示向左平移。

```text
Ocean waves crashing on rocks [Truck left]
```

<details><summary>中文译文</summary>

```text
海浪拍击礁石 [Truck left]
```

</details>

<sub>[MiniMax Skills](https://github.com/MiniMax-AI/skills/blob/02853d885acb1abc157477ce00c4d98a8ed14a71/skills/frontend-dev/references/minimax-video-guide.md?plain=1#L10) · [MIT](https://github.com/MiniMax-AI/skills/blob/02853d885acb1abc157477ce00c4d98a8ed14a71/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 跟拍指令下的林间冲刺

在末尾加 [Tracking shot]，不用长句描述就能让镜头跟随主体。

```text
A runner sprints through a forest trail [Tracking shot]
```

<details><summary>中文译文</summary>

```text
一名跑者在林间小道上冲刺 [Tracking shot]
```

</details>

<sub>[MiniMax Skills](https://github.com/MiniMax-AI/skills/blob/02853d885acb1abc157477ce00c4d98a8ed14a71/skills/frontend-dev/references/minimax-video-guide.md?plain=1#L64) · [MIT](https://github.com/MiniMax-AI/skills/blob/02853d885acb1abc157477ce00c4d98a8ed14a71/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 文字清晰的循环表情动画

可复用的图生视频模板：填入动作，限定循环时长和背景，保护字幕文字不变形。

```text
Animate this cute 3D cartoon figurine performing: {action}

Requirements:
- Smooth loopable motion, keep action within 6 seconds
- Character stays centered, white background remains static
- Text at bottom must stay sharp and stable — no warping, no blur

Action reference:
- hi: wave hand cheerfully, slight head tilt
- laugh: shake with laughter, eyes squint shut
- cry: tears stream down, body trembles gently
- love: make heart gesture with both hands, eyes sparkle

CRITICAL: The caption text must remain perfectly readable throughout the entire animation. Zero text distortion.
```

<details><summary>中文译文</summary>

```text
让这个可爱的 3D 卡通手办做出：{action}

要求：
- 动作流畅可循环，时长控制在 6 秒内
- 角色保持居中，白色背景静止不动
- 底部文字必须始终清晰稳定，不扭曲、不模糊

动作参考：
- hi：开心地挥手，头微微一歪
- laugh：笑得浑身发抖，眼睛眯成一条缝
- cry：眼泪直流，身体轻轻颤抖
- love：双手比心，眼睛闪闪发亮

关键要求：整段动画中字幕文字必须完全可读，文字零变形。
```

</details>

<sub>[MiniMax Skills](https://github.com/MiniMax-AI/skills/blob/02853d885acb1abc157477ce00c4d98a8ed14a71/skills/gif-sticker-maker/assets/video-prompt-template.txt?plain=1#L1-L14) · [MIT](https://github.com/MiniMax-AI/skills/blob/02853d885acb1abc157477ce00c4d98a8ed14a71/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（321）

### 🚀 产品发布与广告

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/aimikoda/status/2094279178602283013"><img src="https://pbs.twimg.com/amplify_video_thumb/2094278802457124864/img/mZNzZnzYJhMtslYf?format=webp&amp;name=small" alt="汉堡分层悬浮、大字穿插的广告" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aimikoda-283013&amp;lang=zh">汉堡分层悬浮、大字穿插的广告</a></b><br><sub>海螺 H3 · @aimikoda · 🔖 478 · <a href="https://x.com/aimikoda/status/2094279178602283013">提示词 ↗</a></sub><br>汉堡在木桌上方分层悬浮，白色大字绕着肉饼、芝士和洋葱圈穿行。MiniMax H3 文生视频，完整提示词公开，作者称换成别的食物也好用。</td><td width="50%" valign="top"><a href="https://x.com/ponzponz15/status/2097891416798282216"><img src="https://pbs.twimg.com/amplify_video_thumb/2097890534102892544/img/L5_pL6--75xQYDtc?format=webp&amp;name=small" alt="三只小猪改编成盖房公司广告" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ponzponz15-282216&amp;lang=zh">三只小猪改编成盖房公司广告</a></b><br><sub>海螺 H3 · @ponzponz15 · 🔖 215 · <a href="https://x.com/ponzponz15/status/2097891420808101968">提示词 ↗</a></sub><br>大灰狼吹垮了稻草房和砖房，第三只小猪却在屋里气定神闲，结尾揭晓房子是一家虚构住宅公司盖的。作者用 MiniMax H3 Max 做出这支扁平插画广告，逐镜头提示词放在回复里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/lepadphone/status/2084637679254376793"><img src="https://pbs.twimg.com/amplify_video_thumb/2084634255381147648/img/oUZLnMebYbX-BFPn?format=webp&amp;name=small" alt="银色巨物与红色激光构成的时装广告" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lepadphone-376793&amp;lang=zh">银色巨物与红色激光构成的时装广告</a></b><br><sub>海螺 H3 · @lepadphone · 🔖 186</sub><br>深色衣着的模特穿行在巨大的银色造型间，撞碎白色背景，在城市高空的平台上奔跑，结尾回到黑底上的一排排玻璃框，打出 OUTSIDE 字样。用 MiniMax H3 凭一条提示词生成，提示词放在回复里。</td><td width="50%" valign="top"><a href="https://x.com/influencer_seo/status/2084355335222108362"><img src="https://pbs.twimg.com/amplify_video_thumb/2084354950340255744/img/JCjArJlnZlzOMMBI?format=webp&amp;name=small" alt="荒漠公路上的复古车时尚大片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=influencer_seo-108362&amp;lang=zh">荒漠公路上的复古车时尚大片</a></b><br><sub>海螺 H3 · @influencer_seo · 🔖 22 · <a href="https://x.com/influencer_seo/status/2084355335222108362">提示词 ↗</a></sub><br>紫色黄昏下，女人打开老爷车后备箱，拎出黑色手袋离开，整支时尚大片冷静克制。提示词用四张参考图分别管氛围场景、模特、包和片尾标识。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Artedeingenio/status/2097262898368114973"><img src="https://pbs.twimg.com/amplify_video_thumb/2097262452895350784/img/Vr1azgnTMJzEc6jO?format=webp&amp;name=small" alt="耳机广告：零件爆炸拆解加声波" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artedeingenio-114973&amp;lang=zh">耳机广告：零件爆炸拆解加声波</a></b><br><sub>海螺 H3 · @Artedeingenio · 🔖 20 · <a href="https://x.com/Artedeingenio/status/2097262901920760289">提示词 ↗</a></sub><br>一支无线耳机广告：先拍金属拉丝特写，再把内部零件爆炸拆开，最后单只耳机向外荡出声波圈。用 MiniMax Design H3 制作，提示词贴在下面的回复里。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=amcontroo-637965&amp;lang=zh">镜片分解展示的镜头广告</a></b><br><sub>海螺 H3 · @AmControo · 🔖 11 · <a href="https://x.com/AmControo/status/2085366794995306954">提示词 ↗</a></sub><br>镜头筒身、悬浮分解的镜片组和成品依次亮相，配上简短的广告语。作者说整支广告只用一张参考图在 MiniMax H3 里生成，提示词在评论里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/noorwithwifi/status/2082897758084907132"><img src="https://pbs.twimg.com/amplify_video_thumb/2082897532448116736/img/qzCoyRxBb_3-ROlb?format=webp&amp;name=small" alt="沙丘上流光溢彩的金属连体裤与披风" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=noorwithwifi-907132&amp;lang=zh">沙丘上流光溢彩的金属连体裤与披风</a></b><br><sub>海螺 H3 · @noorwithwifi · 🔖 10 · <a href="https://x.com/noorwithwifi/status/2082897758084907132">提示词 ↗</a></sub><br>低斜的阳光下，模特走在沙漠里，特写和全景交替呈现连体裤与飘动披风上流动的金属光泽。一小段 MiniMax H3 提示词做出的 12 秒时装广告。</td><td width="50%" valign="top"><a href="https://x.com/Dheepanratnam/status/2084201268977844521"><img src="https://pbs.twimg.com/amplify_video_thumb/2084199237286301696/img/exr3ykg7KaJrc3-H?format=webp&amp;name=small" alt="静谧越野车广告：荒原与雄鹿" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dheepanratnam-844521&amp;lang=zh">静谧越野车广告：荒原与雄鹿</a></b><br><sub>海螺 H3 · @Dheepanratnam · 🔖 9 · <a href="https://x.com/Dheepanratnam/status/2084201274661056775">提示词 ↗</a></sub><br>奔腾的瀑布、标着涉水深度的车轮特写、站在车旁的雄鹿，组成 Cairn Munro 概念车广告。造型和文字排版用 ChatGPT 生图完成，再交给 MiniMax H3 动起来。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/pewdenai/status/2083298802413555943"><img src="https://pbs.twimg.com/amplify_video_thumb/2083298193245343744/img/KLFelmHXkqJmdqoo?format=webp&amp;name=small" alt="暗调咖啡广告里的大字排版" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pewdenai-555943&amp;lang=zh">暗调咖啡广告里的大字排版</a></b><br><sub>海螺 H3 · @pewdenai · 🔖 2 · <a href="https://x.com/pewdenai/status/2083298802413555943">提示词 ↗</a></sub><br>倒咖啡的特写、黑色咖啡杯和深色瓶子都配着超大标题，字有的浮在咖啡表面，有的衬在产品后面；提示词里的品牌叫 Insomnia。用 OpenArt 上的 MiniMax H3 生成。</td><td width="50%" valign="top"><a href="https://x.com/abulu8/status/2082919486399943073"><img src="https://pbs.twimg.com/amplify_video_thumb/2082918243002695680/img/a7ztEfHR51KLKlzI?format=webp&amp;name=small" alt="冷海岸上的香水广告，碎冰悬在半空" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=abulu8-943073&amp;lang=zh">冷海岸上的香水广告，碎冰悬在半空</a></b><br><sub>海螺 H3 · @abulu8 · 🔖 1 · <a href="https://x.com/abulu8/status/2082919493060514051">提示词 ↗</a></sub><br>披长衣的身影走过风浪翻涌的黑色海滩，碎冰悬浮在短发女子周围，镜头给出她的面部特写后，最后定格在香水瓶上。MiniMax H3 用 4 张参考图和 1 段语音生成了这支香水广告。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ponzponz15/status/2087108170271560115"><img src="https://pbs.twimg.com/amplify_video_thumb/2087107638647795713/img/FlnF8EggTXkVWy8X?format=webp&amp;name=small" alt="扁平动效风的咖喱外卖 App 宣传" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ponzponz15-560115&amp;lang=zh">扁平动效风的咖喱外卖 App 宣传</a></b><br><sub>海螺 H3 · @ponzponz15 · 🔖 1.2k · <a href="https://x.com/ponzponz15/status/2087108173366960612">提示词 ↗</a></sub><br>扁平风 App 宣传片：女生休息日夜里想吃咖喱又懒得出门，手机下单、小摩托送到、开吃，配大字日文标题。动效由 MiniMax H3 生成，在 OpenArt 上制作。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/Strength04_X/status/2049082049995362785"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2049081969959751680/pu/img/ltxL23TYWDLqE_fc?format=webp&amp;name=small" alt="冰咖啡分层悬浮展开的产品短片" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=strength04_x-362785&amp;lang=zh">冰咖啡分层悬浮展开的产品短片</a></b><br><sub>海螺 2.3 · @Strength04_X · 🔖 471</sub><br>白色影棚背景上的一杯冰咖啡向上拆开，奶沫、咖啡、冰块、牛奶和空杯悬浮成带标注的一列。静帧由 GPT Image 2 生成，再交给 Hailuo 2.3 让它动起来。</td>
</tr>
</table>

[产品发布与广告 全部 28 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=hailuo&c=launch&lang=zh)

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1JqAdzjEc3/"><img src="https://i0.hdslb.com/bfs/archive/d6b5625a7207ff1572ab4e49d7a073fb559abd93.jpg@640w.webp" alt="浓烈色彩讲家庭争吵的默剧" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1jqadzjec3&amp;lang=zh">浓烈色彩讲家庭争吵的默剧</a></b><br><sub>海螺 · @猫大人爱睡大觉 · 🔖 1.1k</sub><br>无对白动画：家庭争吵把女孩拖进翻腾的内心世界，全靠厚笔触和浓烈色彩来讲。动态画面全部由海螺生成。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/8co28/status/2099171324568760589"><img src="https://pbs.twimg.com/amplify_video_thumb/2099170136746070016/img/db_ErEEj6TVpJqi6?format=webp&amp;name=small" alt="一张九宫格直接生成多镜头动画" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=8co28-760589&amp;lang=zh">一张九宫格直接生成多镜头动画</a></b><br><sub>海螺 H3 · @8co28 · 🔖 1.5k</sub><br>把 GPT Image 2.5 画的 3×3 九宫格当作一张参考图交给 MiniMax H3 Max，格子依次变成 15 秒 2D 动画里的镜头。原帖写明设置和简短指令。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pixelaigc-929579&amp;lang=zh">家用显卡本地跑出的古典庄园对峙戏</a></b><br><sub>海螺 H3 · @PixelAigc · 🔖 684 · <a href="https://x.com/PixelAigc/status/2093563300328141192">提示词 ↗</a></sub><br>家庭教师向庄园主人争取平等的 30 秒对手戏，是作者早期的尝试。原帖交代了本地跑 MiniMax H3 的做法：16G 的 4070、ComfyUI、加速 LoRA、Topaz 超分和耗时；长提示词在回复里。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/aimikoda/status/2090556776156742071"><img src="https://pbs.twimg.com/amplify_video_thumb/2090556650885144576/img/X6puWjJ4R4I9tBW1?format=webp&amp;name=small" alt="按分镜稿拉花的动漫咖啡师" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aimikoda-742071&amp;lang=zh">按分镜稿拉花的动漫咖啡师</a></b><br><sub>海螺 H3 · @aimikoda · 🔖 642 · <a href="https://x.com/aimikoda/status/2090556776156742071">提示词 ↗</a></sub><br>动漫咖啡师压粉、打奶泡、拉出叶形拉花，边做边用日语讲解，画面与下方九格草图一一对应。MiniMax H3 参考 GPT Image 2 画的分镜稿和角色图生成，提示词里刻意不写场景描述。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/eternityspring/status/2091187818639114535"><img src="https://pbs.twimg.com/amplify_video_thumb/2091185808879616000/img/KdwewNDwyikv2rVI?format=webp&amp;name=small" alt="彩色分镜生成的番茄鸡蛋面日常" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=eternityspring-114535&amp;lang=zh">彩色分镜生成的番茄鸡蛋面日常</a></b><br><sub>海螺 H3 · @eternityspring · 🔖 234</sub><br>傍晚昏黄的厨房里，一位女性切番茄、做番茄鸡蛋面，画面安静又带点落寞。作者用自部署的 MiniMax H3 照着彩色分镜图生成，角色图和分镜图的提示词都在帖子串里。</td><td width="50%" valign="top"><a href="https://x.com/TanLuAI/status/2116758528992113025"><img src="https://pbs.twimg.com/amplify_video_thumb/2116757874991144960/img/n3PtEkG7zwkG8JhA?format=webp&amp;name=small" alt="一张分镜图生成的雪日短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tanluai-113025&amp;lang=zh">一张分镜图生成的雪日短片</a></b><br><sub>海螺 H3 · @TanLuAI · 🔖 194 · <a href="https://x.com/TanLuAI/status/2116758533412909524">提示词 ↗</a></sub><br>雪地里，摄影师和戴耳机的女孩安静相伴。作者给自己云端部署的 MiniMax H3 只给了一张分镜图做参考，一次生成，后期只配了音乐。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1hvH6zTEhH/"><img src="https://i1.hdslb.com/bfs/archive/c976e71462387d09c1e65c5ebfb974acb1006611.jpg@640w.webp" alt="水墨风花木兰配原创民乐" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1hvh6ztehh&amp;lang=zh">水墨风花木兰配原创民乐</a></b><br><sub>海螺 · @猫大人爱睡大觉 · 🔖 2k</sub><br>用水墨画风重讲木兰从军，从院落走到雪原和战场。画面由海螺生成，配音、音效和民乐配乐是团队原创。</td><td width="50%" valign="top"><p align="center"><a href="https://www.reddit.com/r/comfyui/comments/1vxi9r6/skater_girl_90s_style_anime_using_minimax_h3/"><img src="https://external-preview.redd.it/bXNobXVtZzZrZWxoMQ7kmlYcwl0bnAx2xCQHXeaDxghmHftPM3Nul8ZwMU5q.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=3eafc2a868670557259449baffb8416f2551e377" alt="90 年代动画风少女滑板下坡" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=timead7720-1vxi9r6&amp;lang=zh">90 年代动画风少女滑板下坡</a></b><br><sub>海螺 H3 · u/Time-Ad-7720 · ♥ 508 · <a href="https://www.reddit.com/r/comfyui/comments/1vxi9r6/skater_girl_90s_style_anime_using_minimax_h3/">提示词 ↗</a></sub><br>戴耳机、腰挂随身听的手绘风少女，在 15 秒多镜头片段里沿日本住宅区的下坡滑行。原帖公开了完整提示词和 ComfyUI 工作流，用了四张参考图。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/PixelAigc/status/2087325691918549391"><img src="https://pbs.twimg.com/amplify_video_thumb/2087304365690572800/img/_wUF6J2lYSqBnuXv?format=webp&amp;name=small" alt="海风中一场崩溃大哭的特写" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pixelaigc-549391&amp;lang=zh">海风中一场崩溃大哭的特写</a></b><br><sub>海螺 H3 · @PixelAigc · 🔖 134 · <a href="https://x.com/PixelAigc/status/2087325691918549391">提示词 ↗</a></sub><br>女生从强忍眼泪到放声抽泣，衣领拉上来遮住半张脸。用参考图做首帧，在家用电脑上跑 MiniMax H3，帖里附的是按 Seedance 2.5 写的提示词。</td><td width="50%" valign="top"><a href="https://www.reddit.com/r/comfyui/comments/1vq17gu/meow_47_minimax_h3_fully_local_in_comfyui/"><img src="https://external-preview.redd.it/bXc2M3YxeXNocmpoMbUHO2CXJlsCz9OQKEsQls4uNJqZkKFnIFdyJD85Txrk.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=bd52073fb4b39e1ad03e428a2305b2284e43aceb" alt="灰猫杀手的高楼狙击任务" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=axonkailab-1vq17gu&amp;lang=zh">灰猫杀手的高楼狙击任务</a></b><br><sub>海螺 H3 · u/AxonkaiLab · ♥ 432</sub><br>一只深色的猫踩着吊起的木料、在楼顶摆弄狙击枪，再顺着楼梯悄悄撤离。两分多钟的短片，用 MiniMax H3 在 ComfyUI 本地生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=jVRbz8Qd4DI"><img src="https://i.ytimg.com/vi/jVRbz8Qd4DI/maxresdefault.jpg" alt="外星峡谷城送披萨的科幻喜剧" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-jvrbz8qd4di&amp;lang=zh">外星峡谷城送披萨的科幻喜剧</a></b><br><sub>海螺 H3 · @David Shambik</sub><br>外卖小哥在外星峡谷城爬蘑菇塔送披萨，还撞上一只饿坏的变色龙。全片在一张10GB的RTX 3080上用ComfyUI本地渲染，MiniMax H3叠加Pika Flex LoRA，工作流在GitHub免费公开。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cocktailpeanut-024495&amp;lang=zh">废弃飞船尽头竟是一间教室</a></b><br><sub>海螺 H3 · @cocktailpeanut · 🔖 75 · <a href="https://x.com/cocktailpeanut/status/2085498501384024495">提示词 ↗</a></sub><br>一队船员循着求救信号走进漆黑的废船，穿过一排排空休眠舱，船长推开最后一扇门，里面竟是阳光明亮的普通教室。用 MiniMax H3 生成，每句台词都写进了提示词。</td>
</tr>
</table>

[故事与短片 全部 74 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=hailuo&c=story&lang=zh)

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/whorange__/status/2090392284516974704"><img src="https://pbs.twimg.com/amplify_video_thumb/2090391970812456960/img/_mgX8OmQeLn_eG-E?format=webp&amp;name=small" alt="长辫少女挥巨刃大战巨型水鸟" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=whorange__-974704&amp;lang=zh">长辫少女挥巨刃大战巨型水鸟</a></b><br><sub>海螺 H3 · @whorange__ · 🔖 76 · <a href="https://x.com/whorange__/status/2090392289206239415">提示词 ↗</a></sub><br>扎着长辫的少女挥舞大刀，在浅水遗迹上和一只像鹤的巨鸟缠斗，浅白底色配平涂色彩，像手绘动画。用 Runway 上的 MiniMax H3 生成，前后两段的中文提示词都放在回复里。</td><td width="50%" valign="top"><a href="https://x.com/ShamiWeb3/status/2094575793615814722"><img src="https://pbs.twimg.com/amplify_video_thumb/2094575706571497472/img/aMZJJzHaZkHMyeXn?format=webp&amp;name=small" alt="纯白背景上的墨烟武士对决" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=shamiweb3-814722&amp;lang=zh">纯白背景上的墨烟武士对决</a></b><br><sub>海螺 H3 · @ShamiWeb3 · 🔖 6 · <a href="https://x.com/ShamiWeb3/status/2094575793615814722">提示词 ↗</a></sub><br>两名披甲战士从黑烟中凝形，在纯白空间里一刻不停地交锋，转场全靠烟雾。用 MiniMax H3 按逐段计时的 JSON 提示词生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/sebatheepan/status/2082731549707927857"><img src="https://pbs.twimg.com/amplify_video_thumb/2082731250360475648/img/uykEin4dHtvht4DH?format=webp&amp;name=small" alt="翼装飞行员日出穿越峡谷石拱" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=sebatheepan-927857&amp;lang=zh">翼装飞行员日出穿越峡谷石拱</a></b><br><sub>海螺 H3 · @sebatheepan · 🔖 6 · <a href="https://x.com/sebatheepan/status/2082731549707927857">提示词 ↗</a></sub><br>女翼装飞行员从砂岩拱门跃下，贴着崖壁滑翔，钻过悬空石桥，最后穿过水面上方的残破拱门。用 Hailuo 上的 MiniMax H3，提示词按世界、画面、主角、声音和节拍分块来写。</td><td width="50%" valign="top"><a href="https://x.com/mito_ai_la/status/2086873462077874431"><img src="https://pbs.twimg.com/amplify_video_thumb/2086865802578550784/img/bJln_FrbTPZ5G7Ba?format=webp&amp;name=small" alt="动漫角色踏着荧光绿颜料飞驰" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mito_ai_la-874431&amp;lang=zh">动漫角色踏着荧光绿颜料飞驰</a></b><br><sub>海螺 H3 · @mito_ai_la · 🔖 226</sub><br>一段 MiniMax H3 动作实验：角色在荧光绿颜料上奔跑、摆荡、腾跃。作者发现提示词里每 5 秒只抓一到三个要点，效果最稳。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/umesh_ai/status/2082499539735588916"><img src="https://pbs.twimg.com/amplify_video_thumb/2082499279680405504/img/sccNuuy1xWEtEzVo?format=webp&amp;name=small" alt="悬崖石城飞车追逐一镜到底" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=umesh_ai-588916&amp;lang=zh">悬崖石城飞车追逐一镜到底</a></b><br><sub>海螺 H3 · @umesh_ai · 🔖 125 · <a href="https://x.com/umesh_ai/status/2082499539735588916">提示词 ↗</a></sub><br>悬浮飞车贴着悬崖窄道狂飙，躲过坠物、穿过晾衣绳，最后镜头冲出去俯瞰水雾里的瀑布山谷。提示词是一段细节很密的一镜到底描述，画面由 MiniMax H3 生成。</td><td width="50%" valign="top"><a href="https://x.com/azed_ai/status/2087932469479870552"><img src="https://pbs.twimg.com/amplify_video_thumb/2087932445131976704/img/Ekq0W1rMDfcf-xlT?format=webp&amp;name=small" alt="霓虹涂鸦在卧室里不断变形" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=azed_ai-870552&amp;lang=zh">霓虹涂鸦在卧室里不断变形</a></b><br><sub>海螺 H3 · @azed_ai · 🔖 94 · <a href="https://x.com/azed_ai/status/2087932482431910146">提示词 ↗</a></sub><br>霓虹手绘线条在昏暗卧室里从水母变成狐狸、小鸟和带刺的龙，又给挂着的外套画出笑脸，最后在天花板上拼成一张大脸。用 Hailuo H3 生成手机一镜到底效果，镜头总慢半拍反应，提示词公开。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Stellakjbk/status/2086021869040263455"><img src="https://pbs.twimg.com/amplify_video_thumb/2086017668230860800/img/BEdQnAw8XaIb_G0p?format=webp&amp;name=small" alt="仙侠对决：赤色巨影与云上仙宫" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=stellakjbk-263455&amp;lang=zh">仙侠对决：赤色巨影与云上仙宫</a></b><br><sub>海螺 H3 · @Stellakjbk · 🔖 14 · <a href="https://x.com/Stellakjbk/status/2086021965815373850">提示词 ↗</a></sub><br>白衣与红衣剑士交手，巨大的赤色身影笼罩战场，镜头拉开是云海里的仙宫。作者用它试 MiniMax H3 的打戏和转场，做成仙侠游戏过场的样子。</td><td width="50%" valign="top"><a href="https://x.com/itxabdullaa/status/2099115096937206139"><img src="https://pbs.twimg.com/amplify_video_thumb/2099115024237449216/img/ptQH5hzIKV6n1ZVq?format=webp&amp;name=small" alt="白色虚空中的水墨烟雾对决" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=itxabdullaa-206139&amp;lang=zh">白色虚空中的水墨烟雾对决</a></b><br><sub>海螺 H3 · @itxabdullaa · 🔖 11 · <a href="https://x.com/itxabdullaa/status/2099115096937206139">提示词 ↗</a></sub><br>重甲武士与双刀女剑士在纯白空间里交锋，黑色烟墨与镜面般的液体翻卷缠绕。用 MiniMax H3 在 Hailuo 上生成，提示词锁定两个角色设定并按时间分段。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/beginnersblog1/status/2083039412506743096"><img src="https://pbs.twimg.com/amplify_video_thumb/2083039329493135360/img/G2Jr6XxTw8dP-SZ3?format=webp&amp;name=small" alt="女车手废土狂飙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=beginnersblog1-743096&amp;lang=zh">女车手废土狂飙</a></b><br><sub>海螺 H3 · @beginnersblog1 · 🔖 11 · <a href="https://x.com/beginnersblog1/status/2083039427669230034">提示词 ↗</a></sub><br>戴护目镜的女车手开着黑色装甲越野车冲过锈迹斑斑的沙漠工业区，无人机和爆炸紧追，她脸上一度映出红光。作者发现直接喂整张分镜板效果忽好忽坏，改为给角色、车辆、场景、动作和主镜头各出一张参考图，再配带时间码的提示词（在评论区）。</td><td width="50%" valign="top"><a href="https://x.com/itxabdullaa/status/2101269716568564094"><img src="https://pbs.twimg.com/amplify_video_thumb/2101269636432183296/img/325bse327dQmTc99?format=webp&amp;name=small" alt="雨巷一镜到底：卫衣少女以一敌七" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=itxabdullaa-564094&amp;lang=zh">雨巷一镜到底：卫衣少女以一敌七</a></b><br><sub>海螺 H3 · @itxabdullaa · 🔖 8 · <a href="https://x.com/itxabdullaa/status/2101269716568564094">提示词 ↗</a></sub><br>穿黑色卫衣的年轻女子在韩国市场湿漉漉的小巷里被一圈男人围住，餐车、摩托和卷帘门都成了打斗的一部分。提示词要求一镜到底，只用散打、泰拳和马来武术，拳脚要有扎实的分量。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/itxsarmadd/status/2106698801604186579"><img src="https://pbs.twimg.com/amplify_video_thumb/2106698736999243776/img/71aw1M5VX2We3-xv?format=webp&amp;name=small" alt="液态黑镜上的黑白对决" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=itxsarmadd-186579&amp;lang=zh">液态黑镜上的黑白对决</a></b><br><sub>海螺 H3 · @itxsarmadd · 🔖 8 · <a href="https://x.com/itxsarmadd/status/2106698801604186579">提示词 ↗</a></sub><br>白色虚空里，戴角盔的剑士和双刀女战士在液态黑镜上缠斗，镜面起涟漪、开裂，最后炸成碎屑。提示词把 15 秒的对决分成几个回合来写。</td><td width="50%" valign="top"><a href="https://x.com/chatgptpaglu/status/2104518897424548018"><img src="https://pbs.twimg.com/amplify_video_thumb/2104518823500193792/img/spsgpMebefNRrWEW?format=webp&amp;name=small" alt="地库群战：重踏之下地面开裂" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chatgptpaglu-548018&amp;lang=zh">地库群战：重踏之下地面开裂</a></b><br><sub>海螺 H3 · @chatgptpaglu · 🔖 5 · <a href="https://x.com/chatgptpaglu/status/2104518897424548018">提示词 ↗</a></sub><br>15 秒地下车库手持打斗：年轻女子对付一群男人，脚一落地，湿滑地面应声开裂。用 MiniMax H3 生成，提示词分栏目、按时间写，对白是韩语。</td>
</tr>
</table>

[动作与特效全部：34 个案例 + 1 条官方示例 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=hailuo&c=action&lang=zh)

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bmx_ai13-636649&amp;lang=zh">仿千禧年DV的无蛋糕生日</a></b><br><sub>海螺 H3 · @bmx_ai13 · 🔖 4 · <a href="https://x.com/bmx_ai13/status/2094556015165636649">提示词 ↗</a></sub><br>女生守着插在小面点上的一根蜡烛，镜头外的朋友五音不全地唱歌，蜡烛吹灭后大灯突然亮起。MiniMax H3 仿 MiniDV 带子画质，手持一镜 15 秒，台词是印地语混英语。</td><td width="50%" valign="top"><a href="https://x.com/aiwithaly/status/2087102541146522089"><img src="https://pbs.twimg.com/amplify_video_thumb/2087102214578053120/img/SZoqqN_Y8_HY-SNr?format=webp&amp;name=small" alt="街拍老人和狗，回放画面和实景一致" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aiwithaly-522089&amp;lang=zh">街拍老人和狗，回放画面和实景一致</a></b><br><sub>海螺 H3 · @aiwithaly · 🔖 35 · <a href="https://x.com/aiwithaly/status/2087102541146522089">提示词 ↗</a></sub><br>年轻女摄影师看到咖啡馆外的老人和小狗，按下快门，把相机屏幕转给观众看，说了句话便继续往前走。用 MiniMax H3 生成，原帖附一段式提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kaanakz/status/2127016109127692586"><img src="https://pbs.twimg.com/amplify_video_thumb/2127016091033423873/img/95q-WKGY9u8N7wen?format=webp&amp;name=small" alt="8GB 显存本地生成耳机带货片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kaanakz-692586&amp;lang=zh">8GB 显存本地生成耳机带货片</a></b><br><sub>海螺 H3 · @kaanakz · 🔖 208</sub><br>年轻女子在家对着镜头用土耳其语展示头戴式耳机。作者在 ComfyUI 里用少步数的 pi-H3（MiniMax H3 改版），8GB 显卡约 120 秒跑完，提示词由 GPT 代写，没用参考图。</td><td width="50%" valign="top"><a href="https://x.com/oggii_0/status/2083436822085165289"><img src="https://pbs.twimg.com/amplify_video_thumb/2083436762995826688/img/0yqQAGpWhYgdRrk3?format=webp&amp;name=small" alt="手机自拍风的汉堡试吃短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=oggii_0-165289&amp;lang=zh">手机自拍风的汉堡试吃短片</a></b><br><sub>海螺 H3 · @oggii_0 · 🔖 62 · <a href="https://x.com/oggii_0/status/2083436822085165289">提示词 ↗</a></sub><br>年轻女生在暖色调的公寓里打开外卖盒，咬一口汉堡，对着手机直夸。这支 15 秒短片按八个分镜写提示词，再配一张汉堡参考图，用 MiniMax H3 生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/GlitterPixely/status/2084481873158328598"><img src="https://pbs.twimg.com/amplify_video_thumb/2084480365276643328/img/DQVJKGrx3vkMs1y6?format=webp&amp;name=small" alt="带实时聊天框的 AI 女主播直播间" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=glitterpixely-328598&amp;lang=zh">带实时聊天框的 AI 女主播直播间</a></b><br><sub>海螺 H3 · @GlitterPixely · 🔖 31 · <a href="https://x.com/GlitterPixely/status/2084481875490312226">提示词 ↗</a></sub><br>虚拟女主播在粉色游戏房里聊天，视频把整个直播页面一起生成，聊天消息和新关注提示都在上面。用 MiniMax H3 做的文字渲染测试。</td><td width="50%" valign="top"><a href="https://x.com/SimplyAnnisa/status/2084241879097303513"><img src="https://pbs.twimg.com/amplify_video_thumb/2084241771903524864/img/OBkwVUvJb-w50CYs?format=webp&amp;name=small" alt="晨光厨房里的抹茶带货口播" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=simplyannisa-303513&amp;lang=zh">晨光厨房里的抹茶带货口播</a></b><br><sub>海螺 H3 · @SimplyAnnisa · 🔖 23 · <a href="https://x.com/SimplyAnnisa/status/2084241879097303513">提示词 ↗</a></sub><br>女生对着镜头展示抹茶入门套装，热水注入陶碗，她在温暖的晨光里慢慢喝下一口。用 MiniMax H3 生成，靠一张参考图锁定人物长相。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/codewithhajra/status/2093896492000166116"><img src="https://pbs.twimg.com/amplify_video_thumb/2093812558402568192/img/684nNFl9uLWPGQUy?format=webp&amp;name=small" alt="东京夜里赶电车的手机 Vlog" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=codewithhajra-166116&amp;lang=zh">东京夜里赶电车的手机 Vlog</a></b><br><sub>海螺 H3 · @codewithhajra · 🔖 20 · <a href="https://x.com/codewithhajra/status/2093896492000166116">提示词 ↗</a></sub><br>手机随手拍风格的 Vlog，跟着女生穿过东京热闹的街道和检票口赶电车。MiniMax H3 参考了人物图和分镜板，六个场景里脸和穿搭保持一致。</td><td width="50%" valign="top"><a href="https://x.com/codewithhajra/status/2090753345434554459"><img src="https://pbs.twimg.com/amplify_video_thumb/2090603612904804352/img/SwOSgwnE_WGNX5ZA?format=webp&amp;name=small" alt="暖光客厅里的墨镜开箱种草" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=codewithhajra-554459&amp;lang=zh">暖光客厅里的墨镜开箱种草</a></b><br><sub>海螺 H3 · @codewithhajra · 🔖 18 · <a href="https://x.com/codewithhajra/status/2090753345434554459">提示词 ↗</a></sub><br>AI 生成的女博主在洒满阳光的客厅里开箱、试戴一副黑色椭圆墨镜。用 MiniMax H3 制作，人物和产品分别用参考图锁定。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Taaruk_/status/2083461207919612348"><img src="https://pbs.twimg.com/amplify_video_thumb/2083461177083117568/img/vVytFY0M5qIjt1lZ?format=webp&amp;name=small" alt="公寓里的手机自拍拉面测评" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=taaruk_-612348&amp;lang=zh">公寓里的手机自拍拉面测评</a></b><br><sub>海螺 H3 · @Taaruk_ · 🔖 11 · <a href="https://x.com/Taaruk_/status/2083461207919612348">提示词 ↗</a></sub><br>穿卫衣的年轻女生端着一碗油亮的拉面对着手机自拍，夹面开吃、把面条凑到镜头前，最后打出手写字“ramen fix”。MiniMax H3 参考一张拉面照片，按带台词的分镜时间轴生成。</td><td width="50%" valign="top"><a href="https://x.com/itxabdullaa/status/2085656146363249079"><img src="https://pbs.twimg.com/amplify_video_thumb/2085655241081438208/img/wmA-ZjbSgJo0XrYd?format=webp&amp;name=small" alt="旧手机画质的大头贴机日常" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=itxabdullaa-249079&amp;lang=zh">旧手机画质的大头贴机日常</a></b><br><sub>海螺 H3 · @itxabdullaa · 🔖 6 · <a href="https://x.com/itxabdullaa/status/2085656146363249079">提示词 ↗</a></sub><br>女生在大头贴机旁笑着取贴纸，身边是扭蛋机和灯光明亮的货架。用 MiniMax H3 生成，以参考图锁定长相，提示词按时间段写动作，并要求重噪点和压缩痕迹。</td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/lukasersil/status/2082727329390854152"><img src="https://pbs.twimg.com/amplify_video_thumb/2082725788206456832/img/HXT2Zxl_6ESWJ3Oe?format=webp&amp;name=small" alt="空西装长出万物拼成的脑袋" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lukasersil-854152&amp;lang=zh">空西装长出万物拼成的脑袋</a></b><br><sub>海螺 H3 · @lukasersil · 🔖 4 · <a href="https://x.com/lukasersil/status/2082727332637290602">提示词 ↗</a></sub><br>蓝天白云下的空衣领上，泥土、苔藓、珊瑚、嘴唇和大象一点点堆成一颗脑袋，全程固定机位一个镜头，声音由模型直接生成。用 MiniMax H3 抢先版制作。</td><td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/2087539373420228818"><img src="https://pbs.twimg.com/amplify_video_thumb/2087539352259932160/img/1_rlhAv44gFwSAj_?format=webp&amp;name=small" alt="翡翠和石刻拼出的玛雅剧集片头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-228818&amp;lang=zh">翡翠和石刻拼出的玛雅剧集片头</a></b><br><sub>海螺 H3 · @HBCoop_ · 🔖 920 · <a href="https://x.com/HBCoop_/status/2087539385508278670">提示词 ↗</a></sub><br>翡翠小块围住一行演员署名，黑曜石镜映出戴羽冠的人影和主创名字，最后石雕片名里嵌着一颗绿色圆珠。这部虚构玛雅剧集的片头由 MiniMax H3 纯文字生成，提示词放在回复里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/sipteaandcoffee/status/2094068060059799762"><img src="https://pbs.twimg.com/amplify_video_thumb/2094067330846527488/img/9UPNzhNvuHANBdTL?format=webp&amp;name=small" alt="蓝皮肤潮流角色踏着大字登场" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=sipteaandcoffee-799762&amp;lang=zh">蓝皮肤潮流角色踏着大字登场</a></b><br><sub>海螺 H3 · @sipteaandcoffee · 🔖 60 · <a href="https://x.com/sipteaandcoffee/status/2094068060059799762">提示词 ↗</a></sub><br>超大号英文字母不断裂开，戴针织帽、穿卫衣的蓝皮肤角色在扁平碎片和粉色圆环间登场。这支 MiniMax H3 角色亮相短片用一张参考图锁定角色，大部分时长是动态平面设计。</td><td width="50%" valign="top"><a href="https://x.com/Cia0_exe/status/2090280005632938130"><img src="https://pbs.twimg.com/amplify_video_thumb/2090278374581387264/img/46_Ld1_kTF0NmALt?format=webp&amp;name=small" alt="扇舞者与巨型动态文字的无缝循环" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cia0_exe-938130&amp;lang=zh">扇舞者与巨型动态文字的无缝循环</a></b><br><sub>海螺 H3 · @Cia0_exe · 🔖 23 · <a href="https://x.com/Cia0_exe/status/2090280084574023969">提示词 ↗</a></sub><br>舞者挥动巨大的折扇，彩虹残影、层叠大字和纷飞纸片组成一段无缝循环。用 Runway 上的 MiniMax H3，只给一张参考，配一段 7235 字的中文提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=opener_ai-099381&amp;lang=zh">复古剪纸风片头《Ink After Dark》</a></b><br><sub>海螺 H3 · @opener_ai · 🔖 14 · <a href="https://x.com/opener_ai/status/2087042646397403306">提示词 ↗</a></sub><br>黑衣女子拖着一条长长的纸带走过朱红底色，打字机部件一个个特写闪过，最后落下粗衬线大标题。借 Apiframe 用 MiniMax H3 生成。</td><td width="50%" valign="top"><a href="https://x.com/Cia0_exe/status/2082774526098874724"><img src="https://pbs.twimg.com/amplify_video_thumb/2082772865410338816/img/wQZjhenyhl6nJlWM?format=webp&amp;name=small" alt="超大字体衬托的动漫女剑客循环短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cia0_exe-874724&amp;lang=zh">超大字体衬托的动漫女剑客循环短片</a></b><br><sub>海螺 H3 · @Cia0_exe · 🔖 10 · <a href="https://x.com/Cia0_exe/status/2082774668562538636">提示词 ↗</a></sub><br>动漫女剑客奔跑、横剑亮相，长剑炸成玻璃碎片又拼回原样，超大字体铺满画面。作者用 Midjourney V8.2 搭配 MiniMax H3 制作，按时间分镜写的长提示词贴在评论区，大部分是英文。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Cia0_exe/status/2083090068378616089"><img src="https://pbs.twimg.com/amplify_video_thumb/2083087808584101888/img/YJQUBTO4YrEgmQRA?format=webp&amp;name=small" alt="符文光环执剑者的网页首屏动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cia0_exe-616089&amp;lang=zh">符文光环执剑者的网页首屏动画</a></b><br><sub>海螺 H3 · @Cia0_exe · 🔖 9 · <a href="https://x.com/Cia0_exe/status/2083090227166658684">提示词 ↗</a></sub><br>金发人物在云端的巨大符文光环里高举水晶巨剑，整支按网页首屏动画来设计：光环兼作加载进度条，左侧留给标题。用 Midjourney V8.2 和 MiniMax H3 制作，中文长提示词贴在回复里。</td><td width="50%" valign="top"><a href="https://x.com/Naonekozamurai/status/2094340753195725179"><img src="https://pbs.twimg.com/amplify_video_thumb/2094340043196518400/img/SWsUN-WUFOgNZGgT?format=webp&amp;name=small" alt="铁人三项黑色剪影动态图形" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=naonekozamurai-725179&amp;lang=zh">铁人三项黑色剪影动态图形</a></b><br><sub>海螺 H3 · @Naonekozamurai · 🔖 9 · <a href="https://x.com/Naonekozamurai/status/2094340753195725179">提示词 ↗</a></sub><br>一个全黑剪影依次游泳、骑车、跑步，背景换成不同的高饱和色块，项目名大字跟着节拍动，结尾斜切三分屏同时呈现三项。由 MiniMax H3 按分段计时的提示词生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=shinebynous-622337&amp;lang=zh">七种花在纯黑背景上接连变形</a></b><br><sub>海螺 H3 · @Shinebynous · 🔖 6 · <a href="https://x.com/Shinebynous/status/2085505725149622337">提示词 ↗</a></sub><br>纯黑背景上，一朵花的花瓣不断折叠、分裂成新品种，从马蹄莲一路变到喜马拉雅蓝罂粟，拖着丝绸般的光轨，镜头缓缓推近。在 Krea 上用 MiniMax H3，按顺序喂了七张花的参考图。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tanabe_fragm-919515&amp;lang=zh">女舞者在巨型日文动态字之间飞奔</a></b><br><sub>海螺 H3 · @tanabe_fragm · 🔖 787 · <a href="https://x.com/tanabe_fragm/status/2090306302966919515">提示词 ↗</a></sub><br>作者只给了几条要求，让 Claude Code 出三个广告方案，再把选中的那个写成 MiniMax H3 提示词。成片 15 秒，街舞女生和超大汉字、硬边色块来回快切，画面以橙、黑、米白为主色。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=umesh_ai-644291&amp;lang=zh">一句格言层层变形的文字动画</a></b><br><sub>海螺 H3 · @umesh_ai · 🔖 296 · <a href="https://x.com/umesh_ai/status/2083909535593644291">提示词 ↗</a></sub><br>MiniMax H3 纯文字生成 15 秒动态排版：一句励志格言分段浮现，画面从黑暗里的一点暖光一路变到醒目的大字版式，带时间轴的提示词全在帖里。</td><td width="50%" valign="top"><a href="https://x.com/AIWarper/status/2083045838377652641"><img src="https://pbs.twimg.com/amplify_video_thumb/2083045791871221761/img/Cncr1Eg5UOn82RkR?format=webp&amp;name=small" alt="撞色剪影复古动画片头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aiwarper-652641&amp;lang=zh">撞色剪影复古动画片头</a></b><br><sub>海螺 H3 · @AIWarper · 🔖 210</sub><br>戴圆框眼镜和耳机的长发剪影在蓝、红、黄色块间摆造型、奔跑，像 90 年代爵士风动画的片头。用一张参考图、一段 Suno 音乐加提示词交给 MiniMax H3 生成。</td>
</tr>
</table>

[动效设计与作品集 全部 43 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=hailuo&c=showreel&lang=zh)

### 🧠 科普与讲解

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/cocktailpeanut/status/2092363865619317172"><img src="https://pbs.twimg.com/amplify_video_thumb/2092362597622312960/img/_6bo3MnVds2rtjKJ?format=webp&amp;name=small" alt="一步步做出超大号灌汤包" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cocktailpeanut-317172&amp;lang=zh">一步步做出超大号灌汤包</a></b><br><sub>海螺 H3 · @cocktailpeanut · 🔖 16 · <a href="https://x.com/cocktailpeanut/status/2092363865619317172">提示词 ↗</a></sub><br>一双手擀出大面皮，包进肉馅和汤冻，捏褶收口、上笼蒸熟，最后用筷子夹起汤汁四溢的大汤包，全程一分多钟。作者用 MiniMax H3 分 5 个窗口接续生成，并公开了提示词。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=umesh_ai-411987&amp;lang=zh">立体字母配实物的启蒙动画</a></b><br><sub>海螺 H3 · @umesh_ai · 🔖 527 · <a href="https://x.com/umesh_ai/status/2084227247586832868">提示词 ↗</a></sub><br>圆润的立体字母轮流登场，沙滩球、走路的小鸭子等实物出现在大写字母的位置，下方拼出单词。用 MiniMax H3 生成，提示词随帖公开。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/umesh_ai/status/2084892304582885414"><img src="https://pbs.twimg.com/amplify_video_thumb/2084892138207313920/img/drgjWyYCmzypr4IC?format=webp&amp;name=small" alt="单词变蝴蝶的儿童字母课" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=umesh_ai-885414&amp;lang=zh">单词变蝴蝶的儿童字母课</a></b><br><sub>海螺 H3 · @umesh_ai · 🔖 194 · <a href="https://x.com/umesh_ai/status/2084892304582885414">提示词 ↗</a></sub><br>给小朋友的 15 秒字母课：彩色单词 Butterfly 慢慢变成一只笑眯眯的卡通蝴蝶。提示词还要求画面从动画世界过渡到写实的自然场景。</td><td width="50%" valign="top"><a href="https://x.com/BennyDaBall_OG/status/2124643039654093293"><img src="https://pbs.twimg.com/amplify_video_thumb/2124642242371403777/img/XUxywl9sf3aQmUt2?format=webp&amp;name=small" alt="MiniMax H3 加速方案同屏对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bennydaball_og-093293&amp;lang=zh">MiniMax H3 加速方案同屏对比</a></b><br><sub>海螺 H3 · @BennyDaBall_OG · 🔖 170</sub><br>样片有冲浪和开大脚车的波士顿梗、端派的餐馆女服务员和甜甜圈店，旁边直接标出耗时，把蒸馏版 pi-H3 和其他 H3 加速方案逐个对比。单张 RTX 5090 上，2 步模式生成 5 秒 1344×768 带声音视频只要 13.3 秒，原版要 131.8 秒。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ItsmeAjayKV/status/2116238764695810400"><img src="https://pbs.twimg.com/amplify_video_thumb/2116236229369032704/img/LE2suDHUnhPNiuFS?format=webp&amp;name=small" alt="滑杆对比两套 H3 加速方案" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=itsmeajaykv-810400&amp;lang=zh">滑杆对比两套 H3 加速方案</a></b><br><sub>海螺 H3 · @ItsmeAjayKV · 🔖 105</sub><br>雾气笼罩的山谷小镇，用滑杆对比 MiniMax H3 的两套加速方案。在 RTX 3090 加 64GB 内存上，6 步的 Pika H3 Flex 用时 666 秒，比 8 步的 VDN-H3 快，不过作者认为 VDN 的声音更好。</td><td width="50%" valign="top"><a href="https://x.com/cocktailpeanut/status/2085893756688167396"><img src="https://pbs.twimg.com/amplify_video_thumb/2085891450970238976/img/c83yGrB6J_K4lMGS?format=webp&amp;name=small" alt="六个动作全做对，撤销指令却没照办" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cocktailpeanut-167396&amp;lang=zh">六个动作全做对，撤销指令却没照办</a></b><br><sub>海螺 H3 · @cocktailpeanut · 🔖 41 · <a href="https://x.com/cocktailpeanut/status/2085893756688167396">提示词 ↗</a></sub><br>朴素的测试房间里，固定镜头下一个人依次做完六个动作，随后画外音要求撤销最后三个。作者拿它试 MiniMax H3 会不会推理：列出来的动作都做对了，撤销那一步却没有照办。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/drjoetw/status/2083774630767333827"><img src="https://pbs.twimg.com/amplify_video_thumb/2083774462286295040/img/IlfXrIbOQNxqGT5z?format=webp&amp;name=small" alt="微缩小人演示 AI 短片制作流水线" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=drjoetw-333827&amp;lang=zh">微缩小人演示 AI 短片制作流水线</a></b><br><sub>海螺 H3 · @drjoetw · 🔖 1 · <a href="https://x.com/drjoetw/status/2083774630767333827">提示词 ↗</a></sub><br>镜头在桌面微缩场景上横移，依次经过五个小工位，从找故事点子、写分镜、做角色一直到出片，配中文旁白。作者用 MiniMax H3 生成，用来讲自己做 AI 短剧的流程。</td><td width="50%"></td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/itxabdullaa/status/2082747126497300930"><img src="https://pbs.twimg.com/amplify_video_thumb/2082747028283719680/img/2ZOpzhqz3Lu8DZko?format=webp&amp;name=small" alt="1998年首尔雨中车站家庭录像" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=itxabdullaa-300930&amp;lang=zh">1998年首尔雨中车站家庭录像</a></b><br><sub>海螺 H3 · @itxabdullaa · 🔖 26 · <a href="https://x.com/itxabdullaa/status/2082747126497300930">提示词 ↗</a></sub><br>湿漉漉的站台上，人们等车，女生蹲下逗猫，公交缓缓进站，像家人随手录下的旧带子。用 MiniMax H3 生成，提示词细写了磁带颗粒、隔行扫描、对焦呼吸和随意构图。</td><td width="50%" valign="top"><a href="https://x.com/ZephyraLeigh/status/2097919526432370965"><img src="https://pbs.twimg.com/amplify_video_thumb/2097919095299805184/img/7Adz3S_su_kk7G4v?format=webp&amp;name=small" alt="1906年巴黎早市的默片小故事" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=zephyraleigh-370965&amp;lang=zh">1906年巴黎早市的默片小故事</a></b><br><sub>海螺 H3 · @ZephyraLeigh · 🔖 23 · <a href="https://x.com/ZephyraLeigh/status/2097919526432370965">提示词 ↗</a></sub><br>三位虚构的长裙女子逛巴黎集市，中间穿插默片字幕卡。用 MiniMax H3 Max 生成，提示词分栏目写、时间轴三秒一段，看着像一段老档案影像。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/junwatu/status/2084840152715911311"><img src="https://pbs.twimg.com/amplify_video_thumb/2084838400956448768/img/AekGl1tUbBI5Jxd-?format=webp&amp;name=small" alt="爪哇早市里的手持一镜到底" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=junwatu-911311&amp;lang=zh">爪哇早市里的手持一镜到底</a></b><br><sub>海螺 H3 · @junwatu · 🔖 5 · <a href="https://x.com/junwatu/status/2084840152715911311">提示词 ↗</a></sub><br>镜头跟着端肉丸汤的小贩挤过窄道，绕过菜摊、低垂的篷布和摩托车，走向市场深处的小摊。只靠文字提示词，MiniMax H3 生成了这段日惹早市。</td><td width="50%" valign="top"><a href="https://x.com/RuzainaMeer/status/2087117707816714552"><img src="https://pbs.twimg.com/amplify_video_thumb/2087117579680919552/img/8glLVhmTlHt6oxYd?format=webp&amp;name=small" alt="仿老胶片的架空 1947 美国小镇战斗" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ruzainameer-714552&amp;lang=zh">仿老胶片的架空 1947 美国小镇战斗</a></b><br><sub>海螺 H3 · @RuzainaMeer · 🔖 199 · <a href="https://x.com/RuzainaMeer/status/2087117707816714552">提示词 ↗</a></sub><br>士兵躲在老式卡车后面、穿过硝烟弥漫的街道，色调仿照四十年代老摄影机的画面，但这场战斗是虚构的。帖子里有详细的 MiniMax H3 提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/FutureVibesAi/status/2096549119234085017"><img src="https://pbs.twimg.com/amplify_video_thumb/2096549009062322176/img/X52ZJReID7DSp7tr?format=webp&amp;name=small" alt="杂志大标题风格的罗马竖屏短片" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=futurevibesai-085017&amp;lang=zh">杂志大标题风格的罗马竖屏短片</a></b><br><sub>海螺 H3 · @FutureVibesAi · 🔖 19 · <a href="https://x.com/FutureVibesAi/status/2096549334649381263">提示词 ↗</a></sub><br>小摩托穿街走巷、大理石雕像、斗兽场几组画面配上大号衬线标题，剪成一支竖屏短片。作者称 MiniMax H3 用一条提示词做出全片，提示词放在帖子下面。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=derek_wall90176-855938&amp;lang=zh">厦门漆线雕工序逐道呈现</a></b><br><sub>海螺 H3 · @derek_wall90176 · 🔖 8 · <a href="https://x.com/derek_wall90176/status/2086465595055501467">提示词 ↗</a></sub><br>15 秒看完厦门漆线雕：把漆泥搓成细线，在红瓶上盘出金龙，最后验看成品，每道工序都配字幕。MiniMax H3 只靠提示词生成，提示词放在评论区。</td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Artedeingenio/status/2099492332944900560"><img src="https://pbs.twimg.com/amplify_video_thumb/2099492003813715968/img/xNZ0J3ZPF23WYoHk?format=webp&amp;name=small" alt="黑色剪影剑客劈开巨幅标语" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artedeingenio-900560&amp;lang=zh">黑色剪影剑客劈开巨幅标语</a></b><br><sub>海螺 H3 · @Artedeingenio · 🔖 34 · <a href="https://x.com/Artedeingenio/status/2099492332944900560">提示词 ↗</a></sub><br>高反差动画 MV：黑衣剑客在楼梯间和城市高处挥剑，巨大的英文标语把红色和黑白画面撕开。用 MiniMax Design H3 和它的 AI 智能体制作。</td><td width="50%" valign="top"><a href="https://x.com/ruinolab/status/2103120880796873091"><img src="https://pbs.twimg.com/amplify_video_thumb/2103120666304364545/img/tLbNJnsjj59Jiahk?format=webp&amp;name=small" alt="撞色背景上的二次元双人MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ruinolab-873091&amp;lang=zh">撞色背景上的二次元双人MV</a></b><br><sub>海螺 H3 · @ruinolab · 🔖 30</sub><br>两个二次元女孩在撞色大色块前又唱又跳，歌词大字跟着节拍砸出来。作者只给了人设，分镜、表演、作词、指挥 Suno、卡点和后期都是 Claude Opus 5.5 自己操作工具完成的，还用到了 MiniMax H3。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/haruuraeadss/status/2083875116900024386"><img src="https://pbs.twimg.com/amplify_video_thumb/2083875083714695169/img/UIymNfwzV4j3evvT?format=webp&amp;name=small" alt="五线谱转场的二次元歌词 MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=haruuraeadss-024386&amp;lang=zh">五线谱转场的二次元歌词 MV</a></b><br><sub>海螺 H3 · @haruuraeadss · 🔖 25 · <a href="https://x.com/haruuraeadss/status/2083875116900024386">提示词 ↗</a></sub><br>银发少女出现在玻璃温室和蓝铃花丛中，细白字标题和五线谱撑起整个画面。作者借用了别人的工作流，给 MiniMax H3 四张图、一段音频和一份非常细的日文提示词。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jasondainter-099515&amp;lang=zh">黑衣金发歌手的字幕版 MV</a></b><br><sub>海螺 H3 · @jasondainter · 🔖 2.5k</sub><br>黑衣金发歌手配着字幕歌词演唱：阴天的天台、麦克风前、舞台灯下，还有白色影棚里和自己的分身同框。Midjourney v8 出静帧、MiniMax H3 生成视频，歌词和剪辑有 Claude Opus 5.5 参与，音乐来自 Suno v6。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/aicreataro/status/2103757144789221819"><img src="https://pbs.twimg.com/amplify_video_thumb/2103756555460247552/img/WWeKDoWPDICKUl7l?format=webp&amp;name=small" alt="舞蹈骨骼数据驱动歌词动效" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aicreataro-221819&amp;lang=zh">舞蹈骨骼数据驱动歌词动效</a></b><br><sub>海螺 H3 · @aicreataro · 🔖 1.6k</sub><br>二次元舞者跳动时，歌词从举起的手上垂下、从拳头射出，落脚处漫开色彩。舞蹈由 MiniMax H3 跟着 Suno 歌曲生成，Opus 5.5 再逐帧提取骨骼，在 After Effects 里驱动文字、光和镜头。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=noel_ai_lab-063208&amp;lang=zh">鸟居长廊里旋舞的神乐舞者</a></b><br><sub>海螺 H3 · @noel_ai_lab · 🔖 282</sub><br>黑红装束的动漫舞者在无尽鸟居间旋转，画面叠着画中画、金箔和标题版式。画面用 Google Colab 上跑的 MiniMax H3 生成，Opus 5.5 负责剪辑包装。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/egeberkina/status/2083301476206588086"><img src="https://pbs.twimg.com/amplify_video_thumb/2083300689606852608/img/vviCnuLIJP17YlBx?format=webp&amp;name=small" alt="蓝色影棚双人舞闯进一匹马" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=egeberkina-588086&amp;lang=zh">蓝色影棚双人舞闯进一匹马</a></b><br><sub>海螺 H3 · @egeberkina · 🔖 206 · <a href="https://x.com/egeberkina/status/2083301476206588086">提示词 ↗</a></sub><br>纯蓝影棚里，举着菜刀的银发女士和面无表情的男人都穿一身粉，跳起越来越离谱的舞，一匹马不时闯进来又走开。用 MiniMax H3 的 Omni Reference 生成，只给了三个角色的参考图。</td><td width="50%" valign="top"><a href="https://x.com/ai_artworkgen/status/2083955876403040551"><img src="https://pbs.twimg.com/amplify_video_thumb/2083955530008059904/img/sz2J9Vd_WLNNBIDu?format=webp&amp;name=small" alt="编发女歌手唱自制歌曲特写" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ai_artworkgen-040551&amp;lang=zh">编发女歌手唱自制歌曲特写</a></b><br><sub>海螺 H3 · @ai_artworkgen · 🔖 198</sub><br>编着辫子、围着罗纹大围巾的女子在影棚里演唱，正脸和侧脸来回切。歌是作者用 Suno 做的，画面由 Hailuo H3 生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/minmin_4410/status/2094551473531326626"><img src="https://pbs.twimg.com/amplify_video_thumb/2094551391377448960/img/HPt1ex22Rl7Trf4n?format=webp&amp;name=small" alt="巨型动态歌词绕着舞者翻飞" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=minmin_4410-326626&amp;lang=zh">巨型动态歌词绕着舞者翻飞</a></b><br><sub>海螺 H3 · @minmin_4410 · 🔖 183</sub><br>暗色舞台上，硕大的荧光日文歌词在粉发舞者四周拼合、弯曲、散开。作者做了一套 MiniMax H3 填空模板，填歌词、选文字特效即可套用，模板在回复里。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artedeingenio-004950&amp;lang=zh">混凝土大厅里被追踪框锁住的舞者</a></b><br><sub>海螺 H3 · @Artedeingenio · 🔖 108 · <a href="https://x.com/Artedeingenio/status/2095818233932661214">提示词 ↗</a></sub><br>昏暗的混凝土大厅里，独舞者的肢体上一直跟着动作追踪框和连线。只用文字，由 MiniMax H3 生成，提示词在回复里。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/ivanka_humeniuk/status/2082854898907931081"><img src="https://pbs.twimg.com/amplify_video_thumb/2082853327927209984/img/kXZufT3tsmRomY-M?format=webp&amp;name=small" alt="三人暗黑流行MV，对口型一次生成" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ivanka_humeniuk-931081&amp;lang=zh">三人暗黑流行MV，对口型一次生成</a></b><br><sub>海螺 H3 · @ivanka_humeniuk · 🔖 74 · <a href="https://x.com/ivanka_humeniuk/status/2082854898907931081">提示词 ↗</a></sub><br>三个女生在暖沙色摄影棚里对着镜头唱跳，硬切不断，还打出大字标题。MiniMax H3 照着一张三人设定图和一张字体设定图一次生成，画面下方贴的就是这两张图。</td><td width="50%" valign="top"><a href="https://x.com/ImaStudio_ai/status/2092457346526241208"><img src="https://pbs.twimg.com/amplify_video_thumb/2092457018967949312/img/xC21eU08rdZz0ais?format=webp&amp;name=small" alt="巨型立体字环绕的韩系时尚MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=imastudio_ai-241208&amp;lang=zh">巨型立体字环绕的韩系时尚MV</a></b><br><sub>海螺 H3 · @ImaStudio_ai · 🔖 46 · <a href="https://x.com/ImaStudio_ai/status/2092457346526241208">提示词 ↗</a></sub><br>黑衣女生在粉色金属字、投影大字和缎带字之间走位，镜头快速绕着她转。提示词用一张参考图锁定人物，并要求文字像实物一样和她处在同一空间。</td>
</tr>
</table>

[MV 与歌词动画 全部 28 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=hailuo&c=music&lang=zh)

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1wi85by/for_anyone_wondering_how_i_manage_to_do_this/"><img src="https://external-preview.redd.it/OWluenowaWh1eHBoMbOEAuNyBn8r_xymiuN8dIAn5xNBzt6a6UIPaIHVEDuh.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=3a8bc6b8b9f5d843a42218e28ca4118ca9e261a4" alt="把 AI 环绕镜头变成高斯泼溅模型" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=manyad6225-1wi85by&amp;lang=zh">把 AI 环绕镜头变成高斯泼溅模型</a></b><br><sub>海螺 · u/Many-Ad-6225 · ♥ 1.5k · <a href="https://www.reddit.com/r/StableDiffusion/comments/1wi85by/for_anyone_wondering_how_i_manage_to_do_this/">提示词 ↗</a></sub><br>先让 MiniMax 生成一段绕着静止角色转一圈的视频，再用 COLMAP 从抽出的帧里解算相机位置，最后导入高斯泼溅软件得到 3D 模型。原帖给了完整步骤和视频提示词。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/Diplomeme/status/2083056488122380671"><img src="https://pbs.twimg.com/amplify_video_thumb/2083056439854309376/img/DFzzmaMiGh2jLSVR?format=webp&amp;name=small" alt="照着手绘红线环飞圣家堂的穿越机镜头" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=diplomeme-380671&amp;lang=zh">照着手绘红线环飞圣家堂的穿越机镜头</a></b><br><sub>海螺 H3 · @Diplomeme · 🔖 33 · <a href="https://x.com/Diplomeme/status/2083056488122380671">提示词 ↗</a></sub><br>低空高速的穿越机镜头掠过巴塞罗那屋顶，爬升绕着圣家堂尖塔转一圈，再在黄昏金光里拉远俯瞰全城。用 GPT Image 2 加 MiniMax H3 完成，画面下半部分就是画了红色飞行路线的参考图。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/GlennHasABeard/status/2102041528654876810"><img src="https://pbs.twimg.com/amplify_video_thumb/2102041504105504768/img/p1TkvVfCDH8X8h5_?format=webp&amp;name=small" alt="墙纸卷落，墙后露出蓝天" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=glennhasabeard-876810&amp;lang=zh">墙纸卷落，墙后露出蓝天</a></b><br><sub>海螺 H3 · @GlennHasABeard · 🔖 7</sub><br>安静的旧房间里，一条墙纸缓缓卷落，露出墙后的蓝天白云，机位全程不动。作者在本地 ComfyUI 运行开放权重的 MiniMax H3，再放大到 4K。</td><td width="50%" valign="top"><a href="https://x.com/HAL2400_AI/status/2027250847168733385"><img src="https://pbs.twimg.com/amplify_video_thumb/2027250679887364097/img/HjFMnH1dmcDKxZjF?format=webp&amp;name=small" alt="瀑布烟火下的灯火古城" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hal2400_ai-733385&amp;lang=zh">瀑布烟火下的灯火古城</a></b><br><sub>海螺 · @HAL2400_AI · 🔖 776</sub><br>层层楼阁的水边古城人潮涌动，背后瀑布高悬、烟火绽放，密密麻麻的细节动起来也没糊。作者先用 Midjourney 出图，再用 Hailuo 图生视频。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/HAL2400_AI/status/2034168343733932230"><img src="https://pbs.twimg.com/amplify_video_thumb/2034167028668633089/img/fOzU0WSlVZ0UDRjq?format=webp&amp;name=small" alt="巨兽压境的日本小镇" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hal2400_ai-932230&amp;lang=zh">巨兽压境的日本小镇</a></b><br><sub>海螺 · @HAL2400_AI · 🔖 179</sub><br>红毛巨兽、带翼黑龙、枯树成精一样的怪物矗立在民居上方。静帧用 Midjourney v8 生成，再用 Hailuo 让它们动起来。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1xnAgz8Ei8/"><img src="https://i2.hdslb.com/bfs/archive/e7657795be5e2af13c1529120f87de6f699e21c2.jpg@640w.webp" alt="漆黑梦核里的向日葵与白面具" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1xnagz8ei8&amp;lang=zh">漆黑梦核里的向日葵与白面具</a></b><br><sub>海螺 · @凉介的梦核世界 · 🔖 1.7k</sub><br>几乎全黑的梦核噩梦：栈桥边的向日葵头人影、第一视角看到的生日蛋糕、漂在空中的白面具。用海螺制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/rovvmut_/status/2021581659938984309"><img src="https://pbs.twimg.com/amplify_video_thumb/2021581042923253760/img/5qjizx0X1frc374K?format=webp&amp;name=small" alt="漂在海怪巨眼上的小游艇" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rovvmut_-984309&amp;lang=zh">漂在海怪巨眼上的小游艇</a></b><br><sub>海螺 2.3 · @rovvmut_ · 🔖 56 · <a href="https://x.com/rovvmut_/status/2021581659938984309">提示词 ↗</a></sub><br>俯拍视角下，水面下一只巨大的爬行动物眼睛缓缓眨了一下，一艘游艇正从它上面漂过。原帖附有完整的 Hailuo 2.3 提示词。</td><td width="50%" valign="top"><a href="https://x.com/feesyiam/status/2098436364849320190"><img src="https://pbs.twimg.com/amplify_video_thumb/2098435274208591873/img/prLMKHMq2NJNKzhb?format=webp&amp;name=small" alt="镜头缓缓升起的水上灯笼夜市" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=feesyiam-320190&amp;lang=zh">镜头缓缓升起的水上灯笼夜市</a></b><br><sub>海螺 H3 · @feesyiam · 🔖 11 · <a href="https://x.com/feesyiam/status/2098436364849320190">提示词 ↗</a></sub><br>镜头贴着漆黑水面靠近挂满灯笼的木制水上市集，掠过冒热气的摊位和小木桥，最后拉成月下全景。用 MiniMax H3 Max 从一张概念图生成，提示词按时间段来写。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=glennhasabeard-997920&amp;lang=zh">雨夜温室里一朵花层层绽放</a></b><br><sub>海螺 H3 · @GlennHasABeard · 🔖 8</sub><br>固定在花盆高度的机位里，一朵花在粉色补光灯下一层层打开，雨水顺着玻璃往下淌，周围植物纹丝不动。用 MiniMax H3 开源权重在 ComfyUI 本地生成，再用 Topaz 放大到 4K。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/CurieuxExplorer/status/2082747871103942674"><img src="https://pbs.twimg.com/amplify_video_thumb/2082737859489046528/img/dZcqqC0uYg7jfVgJ?format=webp&amp;name=small" alt="沿手绘路线穿越雨季孟买" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=curieuxexplorer-942674&amp;lang=zh">沿手绘路线穿越雨季孟买</a></b><br><sub>海螺 H3 · @CurieuxExplorer · 🔖 7 · <a href="https://x.com/CurieuxExplorer/status/2082747871103942674">提示词 ↗</a></sub><br>雨季阴云下，穿越机掠过立交桥、越过密集楼群、在孟买上空盘旋拉高。给 MiniMax H3 的首帧参考图上画了一条绿线，只用来指示飞行路线，成片里不出现。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/I_Muhammadali44/status/2085234595784773704"><img src="https://pbs.twimg.com/amplify_video_thumb/2085234295082475520/img/ZtiaapjvKs3_fNvc?format=webp&amp;name=small" alt="俯视视角的无尽深海坠落" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=i_muhammadali44-773704&amp;lang=zh">俯视视角的无尽深海坠落</a></b><br><sub>海螺 H3 · @I_Muhammadali44 · 🔖 3 · <a href="https://x.com/I_Muhammadali44/status/2085234595784773704">提示词 ↗</a></sub><br>一个男人仰面向深海下坠、双臂伸向镜头，依次掠过水下研究站、沉没古城和海底火山口。用 MiniMax H3 生成，人物外形靠一张角色设定图固定。</td><td width="50%" valign="top"><a href="https://x.com/haruuraeadss/status/2082798959014064531"><img src="https://pbs.twimg.com/amplify_video_thumb/2082798918262550528/img/lu7BdCU3X0FrX9ar?format=webp&amp;name=small" alt="倒杯红茶，镜头滑进杯中小奇境" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=haruuraeadss-064531&amp;lang=zh">倒杯红茶，镜头滑进杯中小奇境</a></b><br><sub>海螺 H3 · @haruuraeadss · 🔖 2 · <a href="https://x.com/haruuraeadss/status/2082798959014064531">提示词 ↗</a></sub><br>动漫少女在阳光温室里倒红茶，镜头滑入开满白花的玻璃长廊，又卷进杯中琥珀色的漩涡。用 MiniMax H3 凭一张角色图生成，帖中公开了非常细致的日文提示词。</td>
</tr>
</table>

[世界观、3D 与风景全部：22 个案例 + 1 条官方示例 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=hailuo&c=worlds&lang=zh)

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1VyHy6qEu3/"><img src="https://i1.hdslb.com/bfs/archive/2bdbb0a8df245762d34162a55200ee9dac550774.jpg@640w.webp" alt="小黑猫演绎 32 种漫画式情绪" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1vyhy6qeu3&amp;lang=zh">小黑猫演绎 32 种漫画式情绪</a></b><br><sub>海螺 H3 · @Miorning喵咛 · 🔖 1.6k</sub><br>一只毛绒小黑猫挨个表演漫画式反应：气成大头 Q 版、被超大汗珠压弯、羞到钻地缝，每条都配核心提示词。演示是用首尾帧做的，作者认为这样比纯文字更稳。</td><td width="50%" valign="top"><a href="https://x.com/0xbisc/status/2084626773015417323"><img src="https://pbs.twimg.com/amplify_video_thumb/2084626020137852928/img/Wa6F5xvsJvxbLK75?format=webp&amp;name=small" alt="腊肠狗当滑板的游戏选择界面" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=0xbisc-417323&amp;lang=zh">腊肠狗当滑板的游戏选择界面</a></b><br><sub>海螺 H3 · @0xbisc · 🔖 26 · <a href="https://x.com/0xbisc/status/2084626778233143444">提示词 ↗</a></sub><br>虚构的滑板游戏里，玩家在选板界面挑中一只套着热狗面包的腊肠狗，镜头接着进入第三人称的街头滑行。用 MiniMax H3 生成，喂了一张角色图和一张界面版式图，提示词在回复里。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/aimikoda/status/2086412223061135392"><img src="https://pbs.twimg.com/amplify_video_thumb/2086412141729402880/img/8hxZX-hc394yGe7P?format=webp&amp;name=small" alt="从靴子摇到脸的角色登场" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aimikoda-135392&amp;lang=zh">从靴子摇到脸的角色登场</a></b><br><sub>海螺 H3 · @aimikoda · 🔖 1.7k · <a href="https://x.com/aimikoda/status/2086412223061135392">提示词 ↗</a></sub><br>镜头从动漫女战士的靴子起，沿着飘动的衣摆往上摇到脸，下方是角色设定图。MiniMax H3 只用一张角色参考，提示词按4秒一段排节奏。</td><td width="50%" valign="top"><a href="https://x.com/Mayz1169/status/2086427292755247409"><img src="https://pbs.twimg.com/amplify_video_thumb/2086425100283412480/img/MSOI63vVDw2TNiDA?format=webp&amp;name=small" alt="紫白撞色的月下剑士游戏 PV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mayz1169-247409&amp;lang=zh">紫白撞色的月下剑士游戏 PV</a></b><br><sub>海螺 H3 · @Mayz1169 · 🔖 164 · <a href="https://x.com/Mayz1169/status/2086428189887479881">提示词 ↗</a></sub><br>持刀少女的剪影、乌鸦、日食前的斗篷人影，在紫白两色的平面构图间流转，像一支游戏宣传片。作者说是 MiniMax H3 纯文字生成，提示词另贴。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/GlitterPixely/status/2086599324125872626"><img src="https://pbs.twimg.com/amplify_video_thumb/2086599221973540864/img/AnZ9rUTSqQIQBUzC?format=webp&amp;name=small" alt="火环战士的游戏风角色登场短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=glitterpixely-872626&amp;lang=zh">火环战士的游戏风角色登场短片</a></b><br><sub>海螺 H3 · @GlitterPixely · 🔖 27 · <a href="https://x.com/GlitterPixely/status/2086599326646628538">提示词 ↗</a></sub><br>像游戏角色 PV 一样的登场片：先亮出角色名字和一身火焰的战士，接着甩出巨大的火环摆招，最后换成逆光的苍白色调定格。用 MiniMax H3 制作，提示词放在回复里。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cia0_exe-279974&amp;lang=zh">雷属性舞扇角色的大字技能预告</a></b><br><sub>海螺 H3 · @Cia0_exe · 🔖 17 · <a href="https://x.com/Cia0_exe/status/2091392216786932089">提示词 ↗</a></sub><br>长袍女角色挥斩、跃起、引雷，书法大汉字和标题画面随招式砸进来。MiniMax H3 依据一张参考图和一份分八个镜头写的中文提示词生成，提示词七千多字，放在回复里。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ivanka_humeniuk-464203&amp;lang=zh">蒙娜丽莎变成可操控的游戏角色</a></b><br><sub>海螺 H3 · @ivanka_humeniuk · 🔖 15 · <a href="https://x.com/ivanka_humeniuk/status/2083555447529755017">提示词 ↗</a></sub><br>画中人在选角界面换装、换发型、挑武器，随后一条带游戏界面的佛罗伦萨老街在她身边展开。MiniMax H3 依据三张参考图和一条按秒写的提示词一次生成，自带声音。</td><td width="50%" valign="top"><a href="https://x.com/ShamsAmin56/status/2082798559901143224"><img src="https://pbs.twimg.com/amplify_video_thumb/2082797850409467904/img/suJsUv70NnSt6ieI?format=webp&amp;name=small" alt="赛博游戏换装界面切到霓虹城市画面" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=shamsamin56-143224&amp;lang=zh">赛博游戏换装界面切到霓虹城市画面</a></b><br><sub>海螺 H3 · @ShamsAmin56 · 🔖 13 · <a href="https://x.com/ShamsAmin56/status/2082798564032282747">提示词 ↗</a></sub><br>虚构游戏《Reaper》的界面原型：光标为黄色连帽衫角色挑选机械爪臂，随后镜头跟着角色走进雨后的霓虹街道。图像用 GPT Image 2，视频用 MiniMax H3。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/haruuraeadss/status/2083768289612947872"><img src="https://pbs.twimg.com/amplify_video_thumb/2083763219420811264/img/tZZA-hywMwRF173w?format=webp&amp;name=small" alt="幻想 RPG 从装备菜单一路走进城镇" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=haruuraeadss-947872&amp;lang=zh">幻想 RPG 从装备菜单一路走进城镇</a></b><br><sub>海螺 H3 · @haruuraeadss · 🔖 5 · <a href="https://x.com/haruuraeadss/status/2083768289612947872">提示词 ↗</a></sub><br>粉发见习魔法师在装备和魔导书界面里跟着光标做设置，然后走进亮着路灯的城镇，像游戏实机录像。MiniMax H3 参考一张角色设定图和分段详写的日语提示词生成。</td><td width="50%" valign="top"><a href="https://x.com/AllaAisling/status/2091617234930053234"><img src="https://pbs.twimg.com/amplify_video_thumb/2091617061021642752/img/QrE4WG-keIXfikJh?format=webp&amp;name=small" alt="赛道边跑边折叠的悬浮竞速" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=allaaisling-053234&amp;lang=zh">赛道边跑边折叠的悬浮竞速</a></b><br><sub>海螺 H3 · @AllaAisling · 🔖 4 · <a href="https://x.com/AllaAisling/status/2091617327368360348">提示词 ↗</a></sub><br>喷气赛车在霓虹城市里狂飙，路面翻卷、墙壁变成坡道，画面带着圈数、名次、车速的完整游戏界面。先做两张参考图，再用 Hailuo 上的 MiniMax H3 和 MiniMax Design 生成视频。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/haruuraeadss/status/2084910486362247434"><img src="https://pbs.twimg.com/amplify_video_thumb/2084908807558471680/img/1iMSrw6Tm_QAMrPk?format=webp&amp;name=small" alt="哥特剑姬游戏预告：幽蓝图书馆" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=haruuraeadss-247434&amp;lang=zh">哥特剑姬游戏预告：幽蓝图书馆</a></b><br><sub>海螺 H3 · @haruuraeadss · 🔖 4 · <a href="https://x.com/haruuraeadss/status/2084910486362247434">提示词 ↗</a></sub><br>银发少女穿黑蓝蕾丝礼服、带着太刀走过幽蓝的大图书馆，编排像黑暗奇幻探索游戏的片头。MiniMax H3 用一张图定脸、另一张图定服装和装备。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=haruuraeadss-738298&amp;lang=zh">魔导书、浮空城与龙的动漫游戏预告</a></b><br><sub>海螺 H3 · @haruuraeadss · ♥ 11 · <a href="https://x.com/haruuraeadss/status/2083736220635738298">提示词 ↗</a></sub><br>开场是宝石般眼睛的特写，接着手指在旧魔导书上连起星图，紫色巨龙掠过云海中的瀑布城堡，随后亮出游戏标题画面。用 MiniMax H3 以一张角色图和长篇日文提示词生成。</td>
</tr>
</table>

[游戏与角色 全部 16 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=hailuo&c=game&lang=zh)

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Maercihh/status/2082704405619679353"><img src="https://pbs.twimg.com/amplify_video_thumb/2082704338057850880/img/Y5a_bqAs8WI_V2w7?format=webp&amp;name=small" alt="几双手用树枝苔藓拼出一颗龙头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=maercihh-679353&amp;lang=zh">几双手用树枝苔藓拼出一颗龙头</a></b><br><sub>海螺 H3 · @Maercihh · 🔖 13 · <a href="https://x.com/Maercihh/status/2082704405619679353">提示词 ↗</a></sub><br>俯拍镜头里几双手把树枝、树皮、落叶、苔藓和玻璃眼珠一层层拼成纹理丰富的龙头，有定格动画的味道。用 MiniMax H3 按逐步拼装的提示词生成。</td><td width="50%" valign="top"><a href="https://x.com/GlennHasABeard/status/2107173104799846429"><img src="https://pbs.twimg.com/amplify_video_thumb/2107173074483204096/img/iQlqQuaehPZV2lKc?format=webp&amp;name=small" alt="一勺冰淇淋舀出一颗小月亮" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=glennhasabeard-846429&amp;lang=zh">一勺冰淇淋舀出一颗小月亮</a></b><br><sub>海螺 H3 · @GlennHasABeard · 🔖 5</sub><br>勺子挖进带星点的深蓝冰淇淋，舀起来的竟是一颗布满环形山的月亮，机位固定略俯。用开源权重的 MiniMax H3 在 ComfyUI 本地生成，再用 Topaz 放大到 4K。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=underwoodxie96-867462&amp;lang=zh">厨房马克杯里冒出发光涂鸦精灵</a></b><br><sub>海螺 H3 · @underwoodxie96 · 🔖 2 · <a href="https://x.com/underwoodxie96/status/2082850740603867462">提示词 ↗</a></sub><br>黄昏的厨房里，手持手机拍到发光线条小生物从旧木桌的马克杯和玻璃瓶旁冒出来。海螺 H3 把实拍质感和手绘荧光动画融在了一起。</td><td width="50%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1vgynd7/2d_chibi_girl_added_just_a_pinch_minimax_h3/"><img src="https://external-preview.redd.it/OGZlNXRtdm53cGhoMezAMwuCvcwEOrPXPjwBqVnEAy1n8m9wsibVD_Wukqan.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=06caad94d744aada25c83645bdab0e84af399b54" alt="卡通小女孩闯进写实厨房狂撒辣椒" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=devajyoti1231-1vgynd7&amp;lang=zh">卡通小女孩闯进写实厨房狂撒辣椒</a></b><br><sub>海螺 H3 · u/Devajyoti1231 · ♥ 2k</sub><br>贴纸风的 Q 版小女孩站在写实的厨房台面上，往锅里猛倒辣椒，接着被辣得满脸通红、两眼转圈。用 MiniMax H3 生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/HoodyLiu/status/2101904919540429295"><img src="https://pbs.twimg.com/amplify_video_thumb/2101901822952976384/img/enwE2APiSSfU8iWS?format=webp&amp;name=small" alt="地图应用里换装打卡多座城市" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hoodyliu-429295&amp;lang=zh">地图应用里换装打卡多座城市</a></b><br><sub>海螺 H3 · @HoodyLiu · 🔖 360 · <a href="https://x.com/HoodyLiu/status/2101904919540429295">提示词 ↗</a></sub><br>女生先站在纯白背景前，随后像巨人一样出现在地图应用里的巴黎、罗马、开罗和悉尼上空，每到一城换一身衣服。这是复刻别人的创意：MiniMax H3 照着人物参考图和借来的黑白深度视频生成。</td><td width="50%" valign="top"><a href="https://x.com/ai_artworkgen/status/2098415995408818272"><img src="https://pbs.twimg.com/amplify_video_thumb/2098415372818890762/img/26v5v09ZXD1eh3rN?format=webp&amp;name=small" alt="皮肤龟裂的怪物怒喷护肤品" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ai_artworkgen-818272&amp;lang=zh">皮肤龟裂的怪物怒喷护肤品</a></b><br><sub>海螺 H3 · @ai_artworkgen · 🔖 104 · <a href="https://x.com/ai_artworkgen/status/2098415995408818272">提示词 ↗</a></sub><br>满脸裂纹、镶着金牙的灰皮怪物气呼呼地说自己皮肤好得很，镜头在眼睛和嘴之间来回切。脸来自 Midjourney 图片，声音用作者自己装出的吓人嗓音驱动，提示词逐秒标好了每个切镜。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/AllaAisling/status/2095976391120494764"><img src="https://pbs.twimg.com/amplify_video_thumb/2095973440654372864/img/lGypfQ8uPOEhHI4f?format=webp&amp;name=small" alt="发错消息后钻进网络追回错别字" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=allaaisling-494764&amp;lang=zh">发错消息后钻进网络追回错别字</a></b><br><sub>海螺 H3 · @AllaAisling · 🔖 22 · <a href="https://x.com/AllaAisling/status/2095976391120494764">提示词 ↗</a></sub><br>男人发出一条被自动纠错改坏的消息后纵身去追，跳过巨型键盘，抓住它改掉删掉，结果还是等来一句追问。这部 3D 喜剧由 MiniMax H3 按五个时间段写的提示词生成。</td><td width="50%" valign="top"><a href="https://x.com/hey_am_cherry/status/2110591304795410797"><img src="https://pbs.twimg.com/amplify_video_thumb/2110591226575749120/img/ydIYsOhKUylS9afC?format=webp&amp;name=small" alt="山村休息站猴子连抢游客两次" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hey_am_cherry-410797&amp;lang=zh">山村休息站猴子连抢游客两次</a></b><br><sub>海螺 H3 · @hey_am_cherry · 🔖 17 · <a href="https://x.com/hey_am_cherry/status/2110591304795410797">提示词 ↗</a></sub><br>手机随手拍风格：女生在日本山村的自动售货机旁被猴子抢走饮料，接着小猴又去扯她的帆布袋。用 MiniMax H3，靠一张参考照片和按秒分段的提示词生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/MayorKingAI/status/2107531471103938945"><img src="https://pbs.twimg.com/amplify_video_thumb/2107531453227761664/img/fD2L-oCOMQ8RnBoy?format=webp&amp;name=small" alt="看恐怖片吓到灵魂出窍的动漫情侣" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mayorkingai-938945&amp;lang=zh">看恐怖片吓到灵魂出窍的动漫情侣</a></b><br><sub>海螺 H3 · @MayorKingAI · 🔖 15 · <a href="https://x.com/MayorKingAI/status/2107531484244627614">提示词 ↗</a></sub><br>两人窝在沙发上，就着爆米花看恐怖片，吓得魂儿都飘了出来，回过神一对视又双双脸红。作者用 Hailuo H3 展示夸张的动漫表情演技。</td><td width="50%" valign="top"><a href="https://x.com/tokyo_Valentine/status/2102267666694341084"><img src="https://pbs.twimg.com/amplify_video_thumb/2102266594751860736/img/C72MAuJGRs_WJaPs?format=webp&amp;name=small" alt="剪不断的线居然带收线键" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tokyo_valentine-341084&amp;lang=zh">剪不断的线居然带收线键</a></b><br><sub>海螺 H3 · @tokyo_Valentine · 🔖 11 · <a href="https://x.com/tokyo_Valentine/status/2102267670620221538">提示词 ↗</a></sub><br>寺院庭院里，得意的动漫少女用“剪不断”的线捆住另一个女孩，对方却淡定按下线盘上的按钮，线嗖地收了回去，得意的一方当场看呆。由 MiniMax H3 生成，提示词放在回复里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/underwoodxie96/status/2082747838782386563"><img src="https://pbs.twimg.com/amplify_video_thumb/2082744154485075969/img/gJ5WCyroAu3j4rBJ?format=webp&amp;name=small" alt="巨型锦鲤把西装大叔拽进池塘" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=underwoodxie96-386563&amp;lang=zh">巨型锦鲤把西装大叔拽进池塘</a></b><br><sub>海螺 H3 · @underwoodxie96 · 🔖 10 · <a href="https://x.com/underwoodxie96/status/2082747838782386563">提示词 ↗</a></sub><br>一本正经的路人随手拍搞笑片：西装男在公园喂锦鲤，结果被一条超大锦鲤拽下水。提示词分时间段写了一条手机一镜到底，全文在原帖，用 MiniMax H3 生成。</td><td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/2100948748079886660"><img src="https://pbs.twimg.com/amplify_video_thumb/2100948711786606592/img/-FLCKV0WF6A2Nzmn?format=webp&amp;name=small" alt="多米诺骨牌一路倒下拼出大字" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-886660&amp;lang=zh">多米诺骨牌一路倒下拼出大字</a></b><br><sub>海螺 H3 · @HBCoop_ · 🔖 6 · <a href="https://x.com/HBCoop_/status/2100948760163652081">提示词 ↗</a></sub><br>黑色多米诺骨牌在木地板上蜿蜒倒下，镜头拉高后能看到牌阵拼出了字母。用 Magnific 里的 MiniMax H3 生成，提示词放在回复里。</td>
</tr>
</table>

[爆款、搞笑与创意特效全部：41 个案例 + 1 条官方示例 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=hailuo&c=social&lang=zh)

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/aimikoda/status/2094576083198951676"><img src="https://pbs.twimg.com/media/HRFyOWCXoAAPIO3?format=webp&amp;name=small" alt="以假乱真的角色插画绘制过程" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aimikoda-951676&amp;lang=zh">以假乱真的角色插画绘制过程</a></b><br><sub>海螺 H3 · @aimikoda · 🔖 3.4k · <a href="https://x.com/aimikoda/status/2094576338187543010">提示词 ↗</a></sub><br>画面像是在绘图软件里作画：红发角色从潦草草稿变成干净线稿，最后上完颜色。整段过程由 MiniMax H3 根据一张角色参考图生成，提示词附在帖子下方。</td><td width="50%" valign="top"><a href="https://x.com/thefinnmckenty/status/2102140381001617683"><img src="https://pbs.twimg.com/amplify_video_thumb/2102139036613931008/img/JUV9EqPSJkIzXHTx?format=webp&amp;name=small" alt="走廊实拍秒变七十年代鬼屋动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=thefinnmckenty-617683&amp;lang=zh">走廊实拍秒变七十年代鬼屋动画</a></b><br><sub>海螺 H3 · @thefinnmckenty · 🔖 582 · <a href="https://x.com/thefinnmckenty/status/2102140381001617683">提示词 ↗</a></sub><br>先用 GPT Image 把实拍首帧改成复古动画画风，再连同原视频一起交给 MiniMax H3。走廊里的真人变成鬼屋里打手电的警察，动作几乎同步，和原片并排对照。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1yikyur/we_built_casual_exo2ego_to_generate_firstperson/"><img src="https://external-preview.redd.it/a293ODVvZ2lrejZpMRuTjWWTLlWyD8smMCARSZiI2S7VyzQxcSEzSfFX76Ms.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=aa02aa19eadfcbd2e85daa5bb19549ff7e255ce2" alt="把第三人称视频变成第一视角" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mlshih-1yikyur&amp;lang=zh">把第三人称视频变成第一视角</a></b><br><sub>海螺 H3 · u/MLShih · ♥ 1.5k</sub><br>分屏对比跑酷、马术越障、风筝冲浪和踢足球的第三人称原片，以及各自生成出的第一视角画面。作者基于 MiniMax H3 做了这套方法，并开源了代码、权重和本地演示。</td><td width="50%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1vp9nvj/pushing_minimax_h3_v2v_to_the_absolute_limit/"><img src="https://external-preview.redd.it/ampuNWZzYWN3a2poMSiQEnX1F9TA1NxReRPzvHNK5RjaGkUnHplZA8vNtfAj.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=1300f93aef673e37fc41ed15f1b22ff94a5e3486" alt="自拍居家表演变身夜袭迅猛龙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hojenaia-1vp9nvj&amp;lang=zh">自拍居家表演变身夜袭迅猛龙</a></b><br><sub>海螺 H3 · u/Hoje-Na-IA · ♥ 1.4k</sub><br>作者在家里学迅猛龙的动作，MiniMax H3 把人换成恐龙，又把房子调成夜景。分屏对比手机原片和成片，开门、碰玩具这些互动都跟上了。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/PhotogenicWeekE/status/2093133440359317751"><img src="https://pbs.twimg.com/amplify_video_thumb/2093133381634822144/img/7_jcql6mvfl_oObl?format=webp&amp;name=small" alt="以假乱真的少女浇花手绘过程" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=photogenicweeke-317751&amp;lang=zh">以假乱真的少女浇花手绘过程</a></b><br><sub>海螺 H3 · @PhotogenicWeekE · 🔖 145 · <a href="https://x.com/PhotogenicWeekE/status/2093133529785983467">提示词 ↗</a></sub><br>一只拿触控笔的手起稿、勾线、上色，画出给蕨类浇水的少女，整段作画过程都是 MiniMax H3 用一张图生成的。提示词在回复里。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/GeekCatX/status/2102984305924559272"><img src="https://pbs.twimg.com/amplify_video_thumb/2102983852423831552/img/s4qnY1zIkRXlpnh0?format=webp&amp;name=small" alt="跳舞的猫咪视频转成白模动画" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=geekcatx-559272&amp;lang=zh">跳舞的猫咪视频转成白模动画</a></b><br><sub>海螺 H3 · @GeekCatX · 🔖 707 · <a href="https://x.com/GeekCatX/status/2102984513794253008">提示词 ↗</a></sub><br>中间是原始猫咪视频，上面是 MiniMax H3、下面是 Seedance 2.5 转出的无材质白模动画。作者认为两者效果接近，H3 便宜得多，提示词放在评论区。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/aicreataro/status/2102656273112326609"><img src="https://pbs.twimg.com/amplify_video_thumb/2102656011614162944/img/jBG_jkOUnlaU7x3h?format=webp&amp;name=small" alt="给果冻小怪短片自动叠加特效" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aicreataro-326609&amp;lang=zh">给果冻小怪短片自动叠加特效</a></b><br><sub>海螺 H3 · @aicreataro · 🔖 433</sub><br>左右分屏对照：左边是 MiniMax H3 生成的 15 秒按钮与果冻小怪短片，右边是处理后的版本。Opus 5.5 操控 After Effects 按节拍调整快慢，再逐段叠加粒子、光束、万花筒和数据损坏效果。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/magnific/status/2090423731055448271"><img src="https://pbs.twimg.com/amplify_video_thumb/2090423708116779008/img/QsaLulB1KeUi1Zxj?format=webp&amp;name=small" alt="同一过街场景的三个机位视角" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=magnific-448271&amp;lang=zh">同一过街场景的三个机位视角</a></b><br><sub>海螺 H3 · @magnific · 🔖 329</sub><br>繁忙的日本街头路口，同一名女子分别以侧面近景、正面全景和背后视角出现。演示用 MiniMax H3 给已有视频换机位、不用重拍，帖子串里附提示词拆解。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/aichof21/status/2121863059664973915"><img src="https://pbs.twimg.com/amplify_video_thumb/2121862961937719296/img/6feXqSeIqOJqBu8h?format=webp&amp;name=small" alt="三维预演带出写实行走镜头" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aichof21-973915&amp;lang=zh">三维预演带出写实行走镜头</a></b><br><sub>海螺 H3 · @aichof21 · 🔖 186</sub><br>上方是灰色人偶预演，下方女子在空无一人的游乐园里走出同样的步伐、回身和停顿。预演由 Opus 5.5 用 Three.js 制作，再连同角色设定图交给 MiniMax H3，提示词只提了两点要求。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/seiiiiiiiiiiru/status/2085122150491701596"><img src="https://pbs.twimg.com/amplify_video_thumb/2085118781412818944/img/SYHKVah_4JO9fhvO?format=webp&amp;name=small" alt="用 AE 图形动画指挥角色动作" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=seiiiiiiiiiiru-701596&amp;lang=zh">用 AE 图形动画指挥角色动作</a></b><br><sub>海螺 H3 · @seiiiiiiiiiiru · 🔖 171</sub><br>分屏对照：上面是 AE 做的简单图形动画，下面的角色照着它动。作者把图形视频和角色图一起交给 MiniMax H3 做参考。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/steftranquillin/status/2102318276642553907"><img src="https://pbs.twimg.com/amplify_video_thumb/2102317347700633600/img/s5RdI3REMqp6M2lz?format=webp&amp;name=small" alt="给扒在楼上的巨型章鱼补拍新机位" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=steftranquillin-553907&amp;lang=zh">给扒在楼上的巨型章鱼补拍新机位</a></b><br><sub>海螺 H3 · @steftranquillin · 🔖 153 · <a href="https://x.com/steftranquillin/status/2102318279863718257">提示词 ↗</a></sub><br>左边是原片：章鱼趴在搭着脚手架的巴黎楼上；右边是 MiniMax H3 Max 从新角度重拍的同一场面。分镜提示词在回复里。</td><td width="50%" valign="top"><a href="https://x.com/Chaemate_/status/2095770134313128023"><img src="https://pbs.twimg.com/amplify_video_thumb/2095769543339847680/img/v2Y7IPk2NeB_I2l1?format=webp&amp;name=small" alt="蒸汽朋克猫头鹰的绘画过程" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chaemate_-128023&amp;lang=zh">蒸汽朋克猫头鹰的绘画过程</a></b><br><sub>海螺 H3 · @Chaemate_ · 🔖 6 · <a href="https://x.com/Chaemate_/status/2095770134313128023">提示词 ↗</a></sub><br>画图软件里，光标从草稿线一路画到黄铜猫头鹰成品，整段作画过程都是视频模型照着角色参考图生成的。</td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
