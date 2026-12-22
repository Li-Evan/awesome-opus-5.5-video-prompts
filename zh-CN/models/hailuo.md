# 海螺（MiniMax H3）（Hailuo (MiniMax H3)）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/hailuo.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=hailuo&lang=zh)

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
| **输入方式** | 纯文字, 图生视频, 多参考素材, 视频输入与编辑 |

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
- 说话人编号 S1、S2；<d> 里只放语言标签和原话。
- 画面里的招牌和文字用英文双引号，保留原文。
- 描述部分用英文写，台词和歌词保留原语言。
- 写看得见、听得到的细节，别靠“电影感”“唯美”这类词。

**别这样写**

- 配乐别写情绪词，写乐器、速度和强弱变化；没有就写 N/A。
- API 里别同时传首尾帧和参考素材，两者不能混用。
- 参考模式里，同一个标签前后别指不同的东西。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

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

## 社区案例（30）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/aimikoda/status/2094279178602283013"><img src="https://pbs.twimg.com/amplify_video_thumb/2094278802457124864/img/mZNzZnzYJhMtslYf.jpg" alt="汉堡分层悬浮、大字穿插的广告" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aimikoda-283013&amp;lang=zh">汉堡分层悬浮、大字穿插的广告</a></b><br><sub>Hailuo (MiniMax H3) H3 · @aimikoda · 🔖 478</sub><br>汉堡在木桌上方分层悬浮，白色大字绕着肉饼、芝士和洋葱圈穿行。MiniMax H3 文生视频，完整提示词公开，作者称换成别的食物也好用。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 叙事短片与电影感

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/aimikoda/status/2090556776156742071"><img src="https://pbs.twimg.com/amplify_video_thumb/2090556650885144576/img/X6puWjJ4R4I9tBW1.jpg" alt="按分镜稿拉花的动漫咖啡师" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aimikoda-742071&amp;lang=zh">按分镜稿拉花的动漫咖啡师</a></b><br><sub>Hailuo (MiniMax H3) H3 · @aimikoda · 🔖 642</sub><br>动漫咖啡师压粉、打奶泡、拉出叶形拉花，边做边用日语讲解，画面与下方九格草图一一对应。MiniMax H3 参考 GPT Image 2 画的分镜稿和角色图生成，提示词里刻意不写场景描述。</td><td width="33%" valign="top"><a href="https://x.com/doctorwasif/status/2128366969837793574"><img src="https://pbs.twimg.com/amplify_video_thumb/2128366891882196992/img/0Vg8A5TXcsXQeUP3.jpg" alt="滑板录像带突变成模拟恐怖片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=doctorwasif-793574&amp;lang=zh">滑板录像带突变成模拟恐怖片</a></b><br><sub>Hailuo (MiniMax H3) H3 · @doctorwasif · 🔖 14</sub><br>阳光明媚的 90 年代滑板混剪在落地瞬间花屏，变成凌晨 3:33 的诡异深夜节目，出现警告画面和直视镜头的脸。在 OpenArt 上用 MiniMax H3 Swift 生成 15 秒，参考了角色图和定节奏的音频。</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/comfyui/comments/1vxi9r6/skater_girl_90s_style_anime_using_minimax_h3/"><img src="https://external-preview.redd.it/bXNobXVtZzZrZWxoMQ7kmlYcwl0bnAx2xCQHXeaDxghmHftPM3Nul8ZwMU5q.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=3eafc2a868670557259449baffb8416f2551e377" alt="90 年代动画风少女滑板下坡" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=timead7720-1vxi9r6&amp;lang=zh">90 年代动画风少女滑板下坡</a></b><br><sub>Hailuo (MiniMax H3) H3 · u/Time-Ad-7720 · ♥ 508</sub><br>戴耳机、腰挂随身听的手绘风少女，在 15 秒多镜头片段里沿日本住宅区的下坡滑行。原帖公开了完整提示词和 ComfyUI 工作流，用了四张参考图。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/comfyui/comments/1vq17gu/meow_47_minimax_h3_fully_local_in_comfyui/"><img src="https://external-preview.redd.it/bXc2M3YxeXNocmpoMbUHO2CXJlsCz9OQKEsQls4uNJqZkKFnIFdyJD85Txrk.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=bd52073fb4b39e1ad03e428a2305b2284e43aceb" alt="灰猫杀手的高楼狙击任务" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=axonkailab-1vq17gu&amp;lang=zh">灰猫杀手的高楼狙击任务</a></b><br><sub>Hailuo (MiniMax H3) H3 · u/AxonkaiLab · ♥ 432</sub><br>一只深色的猫踩着吊起的木料、在楼顶摆弄狙击枪，再顺着楼梯悄悄撤离。两分多钟的短片，用 MiniMax H3 在 ComfyUI 本地生成。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/PixelAigc/status/2130343496665928187"><img src="https://pbs.twimg.com/amplify_video_thumb/2130343414067568641/img/ZVm5DCkZYkQD2Pfg.jpg" alt="古装对谈戏，三种 H3 方案同题实测" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=pixelaigc-928187&amp;lang=zh">古装对谈戏，三种 H3 方案同题实测</a></b><br><sub>Hailuo (MiniMax H3) H3 · @PixelAigc · 🔖 95</sub><br>本地部署实测，同一提示词各跑 20 秒：pi-H3 1.0 和 1.5 各 2 步，MiniMax H3 加 turbo LoRA 跑 6 步。作者认为 1.0 能看出接缝，1.5 在画质和快慢之间更均衡，LoRA 版最稳、适合跑长片。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=parul_gautam7-408321&amp;lang=zh">哥特术士伏案书写，掌中唤出蓝光</a></b><br><sub>Hailuo (MiniMax H3) H3 · @Parul_Gautam7 · 🔖 9</sub><br>烛光书房里，戴帽术士先用羽毛笔写字，随后双手拉出蓝色电光。作者称这是用一段文字提示加参考素材生成的 15 秒长镜头，中途不切。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1ve5qas/minimax_is_out_so_you_know_what_this_means/"><img src="https://external-preview.redd.it/OWEwMmhzaXh2M2hoMYbAa_g8ZycmNiZ-lgYWo1NCAEUluE7hbU-xO-2xZ437.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=4cf42281e9458a80376c8c7565be8c69db3716da" alt="村民闲聊时冒出巨型铠甲骑士" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=sixhaunt-1ve5qas&amp;lang=zh">村民闲聊时冒出巨型铠甲骑士</a></b><br><sub>Hailuo (MiniMax H3) · u/Sixhaunt · ♥ 1.3k</sub><br>两个农民在泥泞的茅草屋村子里说话，镜头一拉远，旁边竟站着一个全身板甲的巨人骑士。15 秒的 MiniMax 短片。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/azed_ai/status/2087932469479870552"><img src="https://pbs.twimg.com/amplify_video_thumb/2087932445131976704/img/Ekq0W1rMDfcf-xlT.jpg" alt="手绘发光巨龙在卧室里变形" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=azed_ai-870552&amp;lang=zh">手绘发光巨龙在卧室里变形</a></b><br><sub>Hailuo (MiniMax H3) H3 · @azed_ai · 🔖 94</sub><br>霓虹手绘线条在昏暗卧室里聚成一条带刺的龙，四处游走后又散成笔触。用 Hailuo H3 生成手机一镜到底效果，镜头总慢半拍反应，提示词公开。</td><td width="33%" valign="top"><a href="https://x.com/beginnersblog1/status/2083039412506743096"><img src="https://pbs.twimg.com/amplify_video_thumb/2083039329493135360/img/G2Jr6XxTw8dP-SZ3.jpg" alt="脸涂红彩的女车手废土狂飙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=beginnersblog1-743096&amp;lang=zh">脸涂红彩的女车手废土狂飙</a></b><br><sub>Hailuo (MiniMax H3) H3 · @beginnersblog1 · 🔖 11</sub><br>脸涂红彩的女车手驾着改装车在锈迹斑斑的沙漠工业区狂飙，残骸从头顶掠过。作者发现直接喂整张分镜板效果忽好忽坏，改为给角色、车辆、场景、动作和主镜头各出一张参考图，再配带时间码的提示词（在评论区）。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/opener_ai/status/2084814342772691127"><img src="https://pbs.twimg.com/amplify_video_thumb/2084813664536903680/img/abuqhwrgdlt8K1mu.jpg" alt="红蜡笔在雨天街景上画出花" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=opener_ai-691127&amp;lang=zh">红蜡笔在雨天街景上画出花</a></b><br><sub>Hailuo (MiniMax H3) H3 · @opener_ai · 🔖 98</sub><br>拿红蜡笔的手画出漩涡和花朵，贴在雨伞和湿漉漉的街景上；上半屏是 MiniMax H3，下半屏是 Seedance 2.5。作者对比两个模型对相近提示词的不同理解，并公开了提示词。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/KrevixAi/status/2084198339537502507"><img src="https://pbs.twimg.com/amplify_video_thumb/2084197777290969088/img/GzxJuLpURmSCqlrn.jpg" alt="同一分镜对比：从古猿掷石到太空飞船" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=krevixai-502507&amp;lang=zh">同一分镜对比：从古猿掷石到太空飞船</a></b><br><sub>Hailuo (MiniMax H3) H3 · @KrevixAi · 🔖 40</sub><br>同一张分镜板、同一段提示词，分别交给 MiniMax H3 和 Seedance 2.0，上下对照：古猿掷出石块，巨型飞行物掠过沙漠大军，随后是战机和太空飞船。作者更喜欢 Seedance 版，提示词放在帖子下方。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/kaanakz/status/2127016109127692586"><img src="https://pbs.twimg.com/amplify_video_thumb/2127016091033423873/img/95q-WKGY9u8N7wen.jpg" alt="8GB 显存本地生成耳机带货片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kaanakz-692586&amp;lang=zh">8GB 显存本地生成耳机带货片</a></b><br><sub>Hailuo (MiniMax H3) H3 · @kaanakz · 🔖 208</sub><br>年轻女子在家对着镜头用土耳其语展示头戴式耳机。作者在 ComfyUI 里用少步数的 pi-H3（MiniMax H3 改版），8GB 显卡约 120 秒跑完，提示词由 GPT 代写，没用参考图。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ponzponz15/status/2091678685984329849"><img src="https://pbs.twimg.com/amplify_video_thumb/2091676427271954432/img/cMYP6Dyuns_ktitl.jpg" alt="人事劳务事务所扁平动效片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ponzponz15-329849&amp;lang=zh">人事劳务事务所扁平动效片</a></b><br><sub>Hailuo (MiniMax H3) H3 · @ponzponz15 · 🔖 176</sub><br>大号日文标题配矢量办公场景，讲雇人之后要守的规矩越来越多，角上挂着事务所标识。这段 15 秒视频由 MiniMax H3 在 Runway 无限套餐里生成，提示词在帖串里。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=stellakjbk-502502&amp;lang=zh">分格漫画风黑色电影片头</a></b><br><sub>Hailuo (MiniMax H3) H3 · @Stellakjbk · 🔖 166</sub><br>剪影、地铁、手表和大桥在分割画格中切换，配大号字体和虚构的演员名。用 MiniMax H3 生成；作者认为它光影和运镜出色，但提示词写得太细反而容易跑偏。</td><td width="33%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/umesh_ai/status/2084227244533411987"><img src="https://pbs.twimg.com/amplify_video_thumb/2084226947924819968/img/fuXdL1m6LgGMDr4V.jpg" alt="立体字母配实物的启蒙动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=umesh_ai-411987&amp;lang=zh">立体字母配实物的启蒙动画</a></b><br><sub>Hailuo (MiniMax H3) H3 · @umesh_ai · 🔖 527</sub><br>圆润的立体字母轮流登场，沙滩球、走路的小鸭子等实物出现在大写字母的位置，下方拼出单词。用 MiniMax H3 生成，提示词随帖公开。</td><td width="33%" valign="top"><a href="https://x.com/BennyDaBall_OG/status/2124643039654093293"><img src="https://pbs.twimg.com/amplify_video_thumb/2124642242371403777/img/XUxywl9sf3aQmUt2.jpg" alt="MiniMax H3 加速方案同屏对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bennydaball_og-093293&amp;lang=zh">MiniMax H3 加速方案同屏对比</a></b><br><sub>Hailuo (MiniMax H3) H3 · @BennyDaBall_OG · 🔖 170</sub><br>餐馆和甜品店的样片旁边直接标出耗时，把蒸馏版 pi-H3 和其他 H3 加速方案逐个对比。单张 RTX 5090 上，2 步模式生成 5 秒 1344×768 带声音视频只要 13.3 秒，原版要 131.8 秒。</td><td width="33%" valign="top"><a href="https://x.com/ItsmeAjayKV/status/2116238764695810400"><img src="https://pbs.twimg.com/amplify_video_thumb/2116236229369032704/img/LE2suDHUnhPNiuFS.jpg" alt="滑杆对比两套 H3 加速方案" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=itsmeajaykv-810400&amp;lang=zh">滑杆对比两套 H3 加速方案</a></b><br><sub>Hailuo (MiniMax H3) H3 · @ItsmeAjayKV · 🔖 105</sub><br>雾气笼罩的山谷小镇，用滑杆对比 MiniMax H3 的两套加速方案。在 RTX 3090 加 64GB 内存上，6 步的 Pika H3 Flex 用时 666 秒，比 8 步的 VDN-H3 快，不过作者认为 VDN 的声音更好。</td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1wi85by/for_anyone_wondering_how_i_manage_to_do_this/"><img src="https://external-preview.redd.it/OWluenowaWh1eHBoMbOEAuNyBn8r_xymiuN8dIAn5xNBzt6a6UIPaIHVEDuh.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=3a8bc6b8b9f5d843a42218e28ca4118ca9e261a4" alt="把 AI 环绕镜头变成高斯泼溅模型" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=manyad6225-1wi85by&amp;lang=zh">把 AI 环绕镜头变成高斯泼溅模型</a></b><br><sub>Hailuo (MiniMax H3) · u/Many-Ad-6225 · ♥ 1.5k</sub><br>先让 MiniMax 生成一段绕着静止角色转一圈的视频，再用 COLMAP 从抽出的帧里解算相机位置，最后导入高斯泼溅软件得到 3D 模型。原帖给了完整步骤和视频提示词。</td><td width="33%" valign="top"><a href="https://x.com/GeekCatX/status/2091813717721940275"><img src="https://pbs.twimg.com/amplify_video_thumb/2091794659618197504/img/vhM-aDWzPHSQosES.jpg" alt="樱花树下的治愈系日式小店" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=geekcatx-940275&amp;lang=zh">樱花树下的治愈系日式小店</a></b><br><sub>Hailuo (MiniMax H3) H3 · @GeekCatX · 🔖 574</sub><br>MiniMax H3 生成的慢生活画面：樱花树下的绿色小咖啡店，门前停着自行车、摆满花盆，画面几乎静止，看着很放松。提示词发在评论区。</td><td width="33%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1vyhy6qeu3&amp;lang=zh">小黑猫演绎32种漫画式情绪</a></b><br><sub>Hailuo (MiniMax H3) H3 · @Miorning喵咛 · 🔖 1.6k</sub><br>一只毛绒小黑猫挨个表演漫画式反应：气成大头 Q 版、被超大汗珠压弯、羞到钻地缝，每条都配核心提示词。演示是用首尾帧做的，作者认为这样比纯文字更稳。</td><td width="33%" valign="top"><a href="https://x.com/itsshara_ai/status/2084571189117366484"><img src="https://pbs.twimg.com/amplify_video_thumb/2084571169555206144/img/Z_ZOzExEZVOsr8Se.jpg" alt="科幻武器改装界面切进游戏画面" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=itsshara_ai-366484&amp;lang=zh">科幻武器改装界面切进游戏画面</a></b><br><sub>Hailuo (MiniMax H3) H3 · @itsshara_ai · 🔖 31</sub><br>假想游戏菜单给发光臂刃换配件，确认后角色出现在带游戏界面的雨夜霓虹街头。用 MiniMax H3 和 GPT Image 2 制作，提示词已公开。</td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ai_artworkgen/status/2098415995408818272"><img src="https://pbs.twimg.com/amplify_video_thumb/2098415372818890762/img/26v5v09ZXD1eh3rN.jpg" alt="皮肤龟裂的怪物怒喷护肤品" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ai_artworkgen-818272&amp;lang=zh">皮肤龟裂的怪物怒喷护肤品</a></b><br><sub>Hailuo (MiniMax H3) H3 · @ai_artworkgen · 🔖 104</sub><br>满脸裂纹、镶着金牙的灰皮怪物气呼呼地说自己皮肤好得很，镜头在眼睛和嘴之间来回切。脸来自 Midjourney 图片，声音用作者自己装出的吓人嗓音驱动，提示词逐秒标好了每个切镜。</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1vgynd7/2d_chibi_girl_added_just_a_pinch_minimax_h3/"><img src="https://external-preview.redd.it/OGZlNXRtdm53cGhoMezAMwuCvcwEOrPXPjwBqVnEAy1n8m9wsibVD_Wukqan.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=06caad94d744aada25c83645bdab0e84af399b54" alt="卡通小女孩闯进写实厨房狂撒辣椒" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=devajyoti1231-1vgynd7&amp;lang=zh">卡通小女孩闯进写实厨房狂撒辣椒</a></b><br><sub>Hailuo (MiniMax H3) H3 · u/Devajyoti1231 · ♥ 2k</sub><br>贴纸风的 Q 版小女孩站在写实的厨房台面上，往锅里猛倒辣椒，接着被辣得满脸通红、两眼转圈。用 MiniMax H3 生成。</td><td width="33%" valign="top"><a href="https://x.com/Strength04_X/status/2101868703482876376"><img src="https://pbs.twimg.com/amplify_video_thumb/2101868371692388352/img/DWQM2XfMDP5DWRMS.jpg" alt="虎斑猫弄乱电脑桌面又偷偷复原" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=strength04_x-876376&amp;lang=zh">虎斑猫弄乱电脑桌面又偷偷复原</a></b><br><sub>Hailuo (MiniMax H3) H3 · @Strength04_X · 🔖 157</sub><br>戴耳机的虎斑猫一个喷嚏把仿 Mac 桌面的图标震飞，再用爪子一个个扒拉回去装作无事发生。在 ImagineArt 上用 Hailuo H3 Max 生成，提示词在评论区。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/StableDiffusion/comments/1vgxf4x/minimax_h3_turbo_lora/"><img src="https://external-preview.redd.it/bzY4M284bmRqcGhoMQu-IclgHTwByCDHSd6PHyVJetUDAlSjAOIxJd38jfsc.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=e2f3f72a966a893b3aeff214c8d045afb57c89d4" alt="理发师给白头鹰剪了个发型" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=organix33-1vgxf4x&amp;lang=zh">理发师给白头鹰剪了个发型</a></b><br><sub>Hailuo (MiniMax H3) H3 · u/Organix33 · ♥ 1.6k</sub><br>竖屏手机实拍感：理发师给围着理发布的白头鹰喷水、修剪一头假发似的黑毛。配套分享的是适配 ComfyUI 的 MiniMax H3 Turbo LoRA。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1yikyur/we_built_casual_exo2ego_to_generate_firstperson/"><img src="https://external-preview.redd.it/a293ODVvZ2lrejZpMRuTjWWTLlWyD8smMCARSZiI2S7VyzQxcSEzSfFX76Ms.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=aa02aa19eadfcbd2e85daa5bb19549ff7e255ce2" alt="把第三人称视频变成第一视角" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mlshih-1yikyur&amp;lang=zh">把第三人称视频变成第一视角</a></b><br><sub>Hailuo (MiniMax H3) H3 · u/MLShih · ♥ 1.5k</sub><br>分屏对比跑酷、拉小提琴、风筝冲浪的第三人称原片和生成出的第一视角画面。作者基于 MiniMax H3 做了这套方法，并开源了代码、权重和本地演示。</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1vp9nvj/pushing_minimax_h3_v2v_to_the_absolute_limit/"><img src="https://external-preview.redd.it/ampuNWZzYWN3a2poMSiQEnX1F9TA1NxReRPzvHNK5RjaGkUnHplZA8vNtfAj.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=1300f93aef673e37fc41ed15f1b22ff94a5e3486" alt="自拍居家表演变身夜袭迅猛龙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hojenaia-1vp9nvj&amp;lang=zh">自拍居家表演变身夜袭迅猛龙</a></b><br><sub>Hailuo (MiniMax H3) H3 · u/Hoje-Na-IA · ♥ 1.4k</sub><br>作者在家里学迅猛龙的动作，MiniMax H3 把人换成恐龙，又把房子调成夜景。分屏对比手机原片和成片，开门、碰玩具这些互动都跟上了。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/GeekCatX/status/2102984305924559272"><img src="https://pbs.twimg.com/amplify_video_thumb/2102983852423831552/img/s4qnY1zIkRXlpnh0.jpg" alt="跳舞的猫咪视频转成白模动画" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=geekcatx-559272&amp;lang=zh">跳舞的猫咪视频转成白模动画</a></b><br><sub>Hailuo (MiniMax H3) H3 · @GeekCatX · 🔖 707</sub><br>中间是原始猫咪视频，上面是 MiniMax H3、下面是 Seedance 2.5 转出的无材质白模动画。作者认为两者效果接近，H3 便宜得多，提示词放在评论区。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/magnific/status/2090423731055448271"><img src="https://pbs.twimg.com/amplify_video_thumb/2090423708116779008/img/QsaLulB1KeUi1Zxj.jpg" alt="同一过街场景的三个机位视角" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=magnific-448271&amp;lang=zh">同一过街场景的三个机位视角</a></b><br><sub>Hailuo (MiniMax H3) H3 · @magnific · 🔖 329</sub><br>繁忙的日本街头路口，同一名女子分别以侧面近景、正面全景和背后视角出现。演示用 MiniMax H3 给已有视频换机位、不用重拍，帖子串里附提示词拆解。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
