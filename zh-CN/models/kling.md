# 可灵（Kling）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/kling.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=kling&lang=zh)

> 快手的视频模型。4.5 Preview 能按文字或首尾帧生成 3–45 秒的有声视频；要多素材参考、改视频或 4K，用 4.0。

| | |
|---|---|
| **最新版本** | 4.5 Preview |
| **发布时间** | 2026-12-14 |
| **状态** | 预览 |
| **厂商** | 快手 |
| **哪里能用** | 可灵网页端、桌面端、CLI、API；4.5 手机端待上线 |
| **价格** | 按积分计费；API $0.066/秒（480p 草稿）、$0.246/秒（1080p） |
| **单条时长** | 3–45 秒（4.0 为 3–30 秒） |
| **分辨率** | 480p 草稿转 1080p；4.0 可到 4K |
| **声音** | 立体声对白、配乐、音效 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

4.5 Preview 还没有多素材参考和中间关键帧；4.0 支持参考素材、改视频、4K 和最多 10 个关键帧。所附指南针对 4.0。API 里仍提供 3.0、3.0 Omni 和 3.0 Turbo（3–15 秒）；动作控制只有 3.0 和 2.6 支持。

## 可灵 提示词怎么写

**公式**

```text
整体：[谁]在[时间、地点]，[光线和材质]，[画面风格]，[镜头基调]。
素材（仅 4.0）：@Image1 是[角色]，保留[长相、服装]；@Video1 只借[动作或运镜]。
0–[X] 秒：[画面]、[动作]、[情绪]。
[X]–[Y] 秒：[运镜、接下来的动作、收尾画面]。
声音：[说话人]（[年龄、语气、语速、情绪]）说："[台词]"。环境声：[声音]。配乐：[内容，或写“不要背景音乐”]。
```

**要这样写**

- 开头一句话写清主体、场景、动作和情绪，再只补会影响结果的细节。
- 想要质感就写具体的光线、材质和构图，别只写“电影感”“高级感”。
- 长片段按时间分段写：每段拍什么、镜头怎么动、最后停在哪。
- 台词用目标语言放进引号，写明说话人的年龄、语气、语速和情绪。
- 用参考素材时（4.0），给 @Image1、@Video1 各指定用途：保留什么、忽略什么。
- 改视频时（4.0）写 Edit @Video1（不是 Reference），再加 Keep everything else unchanged。

**别这样写**

- 别罗列一堆“不要”；一般只需要“不要字幕”“不要背景音乐”。
- 别拿多素材参考或多关键帧的写法用在 4.5 Preview 上，它还不支持。
- 4.0 的多素材参考和关键帧两个入口不能一起用。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**按时间段写动作，台词加引号；适合用 4.5 Preview 生成 12 秒。**

```text
A florist preps the morning orders before dawn, warm desk lamp against a cold blue window, wet stems on a zinc table, realistic live action, close handheld camera.
0–4 s: she trims a bunch of tulips and drops them into a bucket.
4–9 s: the camera drifts to the window as a street sweeper truck passes.
9–12 s: back to her face; she reads a card, smiles a little and says in a low, slow voice: "Happy eightieth, Grandpa."
Audio: scissor snips, water in the bucket, a distant truck. No subtitles, no background music.
```

**4.0 多素材参考写法：先给每个素材分配用途。**

```text
@Image1 是快递员，保留她的脸、黄色头盔和绿色外套。@Image2 是老街场景。
0–3 秒：@Image1 在 @Image2 的单元门口锁好电动车。
3–8 秒：她低头核对包裹，抬头望向三楼亮灯的窗户。
声音：雨打在遮阳棚上，车铃响了一声。不要字幕，不要背景音乐。
```

[官方提示指南 ↗](https://kling.ai/quickstart/kling-4-model-user-guide) · [Kling ↗](https://kling.ai/feature/kling-4-5-preview)

## 社区案例（133）

### 🚀 产品发布与广告

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/seiiiiiiiiiiru/status/2106310907899105704"><img src="https://pbs.twimg.com/amplify_video_thumb/2106307280161636352/img/xPuiGfqs7u-Wgv81?format=webp&amp;name=small" alt="洗发水广告从漫画页跳进写实画面" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=seiiiiiiiiiiru-105704&amp;lang=zh">洗发水广告从漫画页跳进写实画面</a></b><br><sub>Kling · @seiiiiiiiiiiru · 🔖 106</sub><br>一支虚构的洗发水广告：戴红蓝眼镜的绿发男子，在局部上色的漫画页和写实浴室画面之间来回穿梭。Nano Banana Pro 加 Kling 生成写实镜头，Python 把画面转成漫画，Claude Code 配 Opus 5.5 全程串联。</td><td width="50%" valign="top"><a href="https://x.com/totaku_original/status/2057416683728564323"><img src="https://pbs.twimg.com/media/HI1ouvFaoAAwE57?format=webp&amp;name=small" alt="虚构游戏鼠标的黑白质感广告" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=totaku_original-564323&amp;lang=zh">虚构游戏鼠标的黑白质感广告</a></b><br><sub>Kling 2.0 · @totaku_original · 🔖 200</sub><br>高反差黑白微距拍滚轮和机身，最后落在干净的品牌页上。这是一支虚构产品的宣传片，用到可灵 2.0、Hailuo、Nano Banana 和 Midjourney。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ZaraIrahh/status/2097615157421867206"><img src="https://pbs.twimg.com/amplify_video_thumb/2097612929902546944/img/-tBOOIGP2-V2nTxH?format=webp&amp;name=small" alt="硬光影棚里的快切时装大片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=zarairahh-867206&amp;lang=zh">硬光影棚里的快切时装大片</a></b><br><sub>Kling 3.0 · @ZaraIrahh · 🔖 155 · <a href="https://x.com/ZaraIrahh/status/2097615157421867206">提示词 ↗</a></sub><br>穿深色礼服的模特在反光地面的影棚里，伴着硬光和闪光灯接连摆出差别很大的姿势。用 Kling 3.0 加一张角色参考图生成，提示词把每个姿势和机位逐条写清。</td><td width="50%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1XAmRz1EQy/"><img src="https://i1.hdslb.com/bfs/archive/9f06e4c920006acc33ecef2297235c25939e0bcb.jpg@640w.webp" alt="浓彩线描怪谈：厉鬼反告活人" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1xamrz1eqy&amp;lang=zh">浓彩线描怪谈：厉鬼反告活人</a></b><br><sub>Kling 4.5 · @Flicker2045 · 🔖 143.6k</sub><br>原创剧集《万妖城怪谈》第三集：主角小时候说床下藏着鬼，没人当真；多年后反倒是那只鬼上门告状，嫌活人搅得它不得安宁。用 LibTV 制作，标注可灵 4.5 Preview。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/shironagasu_ai/status/2134989603786596681"><img src="https://pbs.twimg.com/media/HaEBi7EaAAE4wJe?format=webp&amp;name=small" alt="上帝视角：巨手伸进手绘小城" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=shironagasu_ai-596681&amp;lang=zh">上帝视角：巨手伸进手绘小城</a></b><br><sub>Kling 4.5 · @shironagasu_ai · 🔖 1.2k</sub><br>少女端着相机俯看桌上手绘的迷你小城；镜头一进到城里，天上就是色卡、一只巨手和相机镜头，压在小人头顶。视频由 Kling 4.5 Preview 生成，还用到 nijijourney v8、Suno 配乐和 Claude Opus 5.5。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/keshiAIart/status/2134263925999108358"><img src="https://pbs.twimg.com/amplify_video_thumb/2134260352506535936/img/JbhppJi3t-_x2anN?format=webp&amp;name=small" alt="阳光石院里的水彩风年轻剑士" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=keshiaiart-108358&amp;lang=zh">阳光石院里的水彩风年轻剑士</a></b><br><sub>Kling 4.5 · @keshiAIart · 🔖 572</sub><br>蓝斗篷的年轻剑士在白墙石院里和披甲对手练剑，画面像一本水彩绘本。短片名为《少し成長した日》（成长了一点的那天），用可灵 4.5 Preview 制作。</td><td width="50%" valign="top"><a href="https://x.com/keshiAIart/status/2134987410123747768"><img src="https://pbs.twimg.com/amplify_video_thumb/2134984212814168064/img/xxFXjbYweO6-LJfR?format=webp&amp;name=small" alt="绘本风小女孩找偷鱼猫算账" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=keshiaiart-747768&amp;lang=zh">绘本风小女孩找偷鱼猫算账</a></b><br><sub>Kling 4.5 · @keshiAIart · 🔖 311</sub><br>45 秒绘本风小故事：蘑菇头小女孩穿过日式老街，最后举着一副鱼骨头站到圆滚滚的白猫面前。用 Kling 4.5 预览版制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1kZUez3EUq/"><img src="https://i0.hdslb.com/bfs/archive/c666eb8572274e46d167fd42dcbe14394518745e.jpg@640w.webp" alt="国风插画动画讲述赤兔马的结局" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1kzuez3euq&amp;lang=zh">国风插画动画讲述赤兔马的结局</a></b><br><sub>Kling 4.5 · @mixzoo · 🔖 3.7k</sub><br>讲三国名马赤兔的结局：从花丛中的红马与小马驹，到烛火营帐里的静夜，全片是色彩浓烈的平涂国风。作者用它测试可灵 4.5。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1pHmXzREnz/"><img src="https://i2.hdslb.com/bfs/archive/4043be39cc75c2171604027ab9d8b12db57e433b.jpg@640w.webp" alt="白发蓝瞳少女开场的动画《SEIRA》" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1phmxzrenz&amp;lang=zh">白发蓝瞳少女开场的动画《SEIRA》</a></b><br><sub>Kling 4.5 · @AidenGuoai · 🔖 3.4k</sub><br>一部原创动画的开场：白发蓝眼少女与黑发身影的特写，和辽阔安静的天空交替出现。作者注明由可灵 4.5 配合 Astra 6.3 制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/henrydaubrez/status/2134918016592990688"><img src="https://pbs.twimg.com/media/HaDAPqDbMAAXE_u?format=webp&amp;name=small" alt="爱丽丝落错飞艇，全城红眼盯着她" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=henrydaubrez-990688&amp;lang=zh">爱丽丝落错飞艇，全城红眼盯着她</a></b><br><sub>Kling 4.5 · @henrydaubrez · 🔖 10</sub><br>雾气弥漫的手绘风城市里，金发女孩落错了飞艇，满天红眼气球脸齐齐盯了过来。这是作者 White Rabbit 系列的后续，作者说最近一直靠 Kling 4.5 推进剧情。</td><td width="50%" valign="top"><a href="https://x.com/techhalla/status/2132440401092997335"><img src="https://pbs.twimg.com/amplify_video_thumb/2132439802586755072/img/LLI20puv1QwqocXu?format=webp&amp;name=small" alt="定格动画：红衣女孩雪橇逃雪崩" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=techhalla-997335&amp;lang=zh">定格动画：红衣女孩雪橇逃雪崩</a></b><br><sub>Kling 4.5 · @techhalla · 🔖 1.1k · <a href="https://x.com/techhalla/status/2132440401092997335">提示词 ↗</a></sub><br>作者用抢先体验的可灵 4.5 Preview，从一张起始图一次生成 45 秒：提示词要求层叠剪纸的立体布景，锁定角色和道具，并安排了 13 个硬切镜头。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mayorkingai-930061&amp;lang=zh">墨西哥酒馆里老大对手下发飙的对白戏</a></b><br><sub>Kling 4.0 · @MayorKingAI · 🔖 54 · <a href="https://x.com/MayorKingAI/status/2111902136875565360">提示词 ↗</a></sub><br>酒馆后厅里，手下回来汇报货丢了，老大从不动声色到拍桌发火，对白是带墨西哥口音的西班牙语，配英文字幕。Kling 4.0 的长篇多镜头提示词放在作者的回复里。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1rh1YzFEdY/"><img src="https://i2.hdslb.com/bfs/archive/59eae56f6f6e2a405a8d67df7311f5d611e602c8.jpg@640w.webp" alt="巴洛克大厅里争抢最后一笔" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1rh1yzfedy&amp;lang=zh">巴洛克大厅里争抢最后一笔</a></b><br><sub>Kling · @洛蕾Gallery · 🔖 576</sub><br>金碧辉煌大厅里的怪诞寓言：画师苦画了三十天，别人却想来添最后一笔抢功。用可灵制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/henrydaubrez/status/2134326470193639693"><img src="https://pbs.twimg.com/media/HZ6mK0bbsAAlmMM?format=webp&amp;name=small" alt="地下仙境里被追猎的爱丽丝" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=henrydaubrez-639693&amp;lang=zh">地下仙境里被追猎的爱丽丝</a></b><br><sub>Kling 4.5 · @henrydaubrez · 🔖 25</sub><br>原创系列《White Rabbit》第一集，重新演绎《爱丽丝梦游仙境》：长发的爱丽丝在地下世界的铁网栈道上奔逃，一顶开着横缝的黄铜头盔占满画面，后来她又扒在巨大的红色飞艇上。用 Kling 4.5 制作，作者说会把所有参考图拼在同一张图上。</td><td width="50%" valign="top"><a href="https://x.com/double_burger_2/status/2133828344282288136"><img src="https://pbs.twimg.com/amplify_video_thumb/2133828221653417984/img/WR74b39QwIkpnt3-?format=webp&amp;name=small" alt="一颗橘子滚走，末班车飞上夜空" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=double_burger_2-288136&amp;lang=zh">一颗橘子滚走，末班车飞上夜空</a></b><br><sub>Kling 4.5 · @double_burger_2 · 🔖 6</sub><br>末班车上，一颗橘子从打瞌睡的女生包里滚了出来，她扑过去追，车厢随即倾斜，飞进手绘的夜空云海；最后旁边的男生悄悄把橘子放回她包里。短片名叫《末班车》，用 Niji 8 和可灵 4.5 制作。</td>
</tr>
</table>

[故事与短片 全部 54 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=kling&c=story&lang=zh)

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/0xbisc/status/2132077891601231922"><img src="https://pbs.twimg.com/amplify_video_thumb/2132077515493814272/img/Cb_xI-Pd3uqWLl5T?format=webp&amp;name=small" alt="少年满街追一枚滚走的硬币" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=0xbisc-231922&amp;lang=zh">少年满街追一枚滚走的硬币</a></b><br><sub>Kling 4.5 · @0xbisc · 🔖 6.2k</sub><br>手绘风追逐戏：少年为追一枚硬币一路狂奔、翻栏杆、飞身掠过敞开的下水道口，镜头是夸张的广角和鱼眼。作者抢先试用 Kling 4.5 Preview，先生成首帧，再一次生成出整段、没做任何剪辑。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1EXUAz5EFQ/"><img src="https://i0.hdslb.com/bfs/archive/97041d6cc00228def4cfd25b3ddeeba3727c43a2.jpg@640w.webp" alt="水墨二郎神踏浪大战猴王" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1exuaz5efq&amp;lang=zh">水墨二郎神踏浪大战猴王</a></b><br><sub>Kling 4.5 · @龙腾呀ya · 🔖 27.2k</sub><br>二郎神与孙悟空在浪涛和云气间交手，整体是水墨加白描的国风画面。作者拿它试可灵 4.5 Preview，直言效果超出预期。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1HvmfzgEbs/"><img src="https://i2.hdslb.com/bfs/archive/0c69171ddd24358717239196dad9bfc428e24f12.jpg@640w.webp" alt="大圣斗二郎神的法天象地大战" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1hvmfzgebs&amp;lang=zh">大圣斗二郎神的法天象地大战</a></b><br><sub>Kling 4.5 · @SiJiaFilm · 🔖 8.5k · <a href="https://www.bilibili.com/video/BV1HvmfzgEbs/">提示词 ↗</a></sub><br>用可灵 4.5 做的近四分钟大战，孙悟空和二郎神从瀑布打到深水与雷云。作者称视频生成花了约 1500 元，Suno 配乐自己改过，手绘分镜草图给模型参考，再让 GPT 润色逐镜提示词；45 版完整提示词在评论区给了网盘链接。</td><td width="50%" valign="top"><a href="https://x.com/dogukanbuilds/status/2133698606393671840"><img src="https://pbs.twimg.com/amplify_video_thumb/2133697901842866176/img/Mdh573O3AR_GhCAQ?format=webp&amp;name=small" alt="先画漫画分镜再生成的打斗动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dogukanbuilds-671840&amp;lang=zh">先画漫画分镜再生成的打斗动画</a></b><br><sub>Kling 4.5 · @dogukanbuilds · 🔖 401</sub><br>两人在铁水与冰霜之间对打，下方的黑白分镜小图标出进行到哪一拍。作者用 Claude 和 Fal 上的 Kling 4.5 预览版，靠一段长文字提示词生成带声音的打斗；漫画分镜只给自己看，没喂给模型。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1sWmRzwEJK/"><img src="https://i0.hdslb.com/bfs/archive/3771af2dbbb68d5f606ff7af368457403d45816d.jpg@640w.webp" alt="二维手绘大圣硬撼五指山" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1swmrzwejk&amp;lang=zh">二维手绘大圣硬撼五指山</a></b><br><sub>Kling 4.5 · @慌Oo · 🔖 5.1k</sub><br>约一分钟的手绘风动画（可灵 4.5）：悟空从五指山下挣出，和活过来的大山肉搏。作者公开了画风提示词，强调有限帧节奏、平涂色块和断续墨线，拒绝三维游戏质感。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=henrydaubrez-699135&amp;lang=zh">狐狸战士夜战披甲巨鸟</a></b><br><sub>Kling 4.5 · @henrydaubrez · 🔖 177</sub><br>原创世界观 MOLT 的黑堡之战，手持感镜头里，狐狸战士迎战持长兵的苍鹭和俯冲猛禽，盾牌崩碎、战吼集结。作者用 Kling 4.5 制作，坦言最快的几帧还会糊化变形。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/neco1751662/status/2131552111158518271"><img src="https://pbs.twimg.com/amplify_video_thumb/2131546107390099456/img/ULJV5UUoLQIAcud3?format=webp&amp;name=small" alt="雨夜持剑少女大战水之金鱼" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=neco1751662-518271&amp;lang=zh">雨夜持剑少女大战水之金鱼</a></b><br><sub>Kling 4.5 · @neco1751662 · 🔖 65</sub><br>雨夜屋顶上，持剑少女和一条水做的金鱼缠斗，水珠在子弹时间般的慢镜里凝住。可灵 4.5 Preview 1080p 生成，作者感叹这些质感和演出自己根本写不进提示词。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/adilinthewild/status/2132317680632009024"><img src="https://pbs.twimg.com/amplify_video_thumb/2132317187860013057/img/76cX8EnMcNP6u9qc?format=webp&amp;name=small" alt="捕兽夹头怪人大战骷髅脸巨熊" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=adilinthewild-009024&amp;lang=zh">捕兽夹头怪人大战骷髅脸巨熊</a></b><br><sub>Kling 4.5 · @adilinthewild · 🔖 14.9k</sub><br>头是生锈捕兽夹、甩着铁链的怪人大战骷髅脸巨熊，下方同步展示漫画分格。作者称 GPT-6.3 Astra 先画分格，再用 Higgsfield 上的可灵 4.5 Preview 做成动画，不传任何素材，6 分钟完成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/mdmadeit/status/2132631621824028955"><img src="https://pbs.twimg.com/amplify_video_thumb/2132630573508173824/img/1CGyF8rAyj8uMFM_?format=webp&amp;name=small" alt="穿荧光绿外套的人在楼间下坠" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mdmadeit-028955&amp;lang=zh">穿荧光绿外套的人在楼间下坠</a></b><br><sub>Kling 4.5 · @mdmadeit · 🔖 2.3k</sub><br>穿荧光绿外套的人在发绿的雾气里从老楼之间纵身下坠，镜头从背后一路追拍。作者只给了一张图和一段提示词，用可灵 4.5 生成。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/nbykos/status/2133124256255107555"><img src="https://pbs.twimg.com/amplify_video_thumb/2133124022623961088/img/Ib2BbBlUkVszvdpI?format=webp&amp;name=small" alt="淡彩速写风小魔女挥杖施法" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nbykos-107555&amp;lang=zh">淡彩速写风小魔女挥杖施法</a></b><br><sub>Kling 4.5 · @nbykos · 🔖 1.8k</sub><br>戴尖顶帽的金发小魔女挥动长法杖，在米色纸面上卷起一圈圈粉色魔法气流，竖屏构图。作者只注明用可灵 4.5 Preview 制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1F3UtzJEwB/"><img src="https://i1.hdslb.com/bfs/archive/0ee861962fbf000d32557fd7065704b63be2566c.jpg@640w.webp" alt="八分钟厚涂国风斗战胜佛" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1f3utzjewb&amp;lang=zh">八分钟厚涂国风斗战胜佛</a></b><br><sub>Kling 4.5 · @陶冶AI · 🔖 35.4k</sub><br>一个人花约十小时做出的 8 分钟国风动画，把孙悟空塑造成一路打到底的斗战胜佛；流程里用到 GPT-6.3 Astra 与可灵 4.5。</td><td width="50%" valign="top"><a href="https://x.com/aimikoda/status/2134814173767053678"><img src="https://pbs.twimg.com/amplify_video_thumb/2134812526705537024/img/asOOaCj0MvJgp5s-?format=webp&amp;name=small" alt="红发少女展翼迎战巨型虫怪" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aimikoda-053678&amp;lang=zh">红发少女展翼迎战巨型虫怪</a></b><br><sub>Kling 4.5 · @aimikoda · 🔖 645</sub><br>红发少女在夜晚街头对上发光的黑色巨虫，周旋之后背后展开白色翅膀反击。作者分享怎么避免参考拼图串进可灵 4.5 的画面，附上拼图和部分分格描述，四次打样里成功三次。</td>
</tr>
</table>

[动作与特效 全部 34 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=kling&c=action&lang=zh)

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://www.bilibili.com/video/BV16ZGA65EhK/"><img src="https://i1.hdslb.com/bfs/archive/cc301fc0317f8c6059b02e9ca0073bef5f9a65b8.jpg@640w.webp" alt="同一句台词，演出多种不同情绪" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv16zga65ehk&amp;lang=zh">同一句台词，演出多种不同情绪</a></b><br><sub>Kling 3.0 · @皇家绅士KATE-KING · 🔖 1.7k · <a href="https://www.bilibili.com/video/BV16ZGA65EhK/">提示词 ↗</a></sub><br>同一位女子把同一句台词说了九遍，每遍换一种情绪，比如不耐烦、压着火、冷淡疏远，画面下方附上分时间段写的完整提示词。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/minchoi/status/2111471573395755295"><img src="https://pbs.twimg.com/amplify_video_thumb/2111468111576563712/img/MbzSebF2545VZc98?format=webp&amp;name=small" alt="早午餐随拍，松饼被姐妹偷吃一口" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=minchoi-755295&amp;lang=zh">早午餐随拍，松饼被姐妹偷吃一口</a></b><br><sub>Kling 4.0 · @minchoi · 🔖 397 · <a href="https://x.com/minchoi/status/2111471573395755295">提示词 ↗</a></sub><br>30 秒一镜到底的手机视频：女生在咖啡馆晒柠檬松饼，和画外的姐妹聊天，还被对方偷偷叉走一口。这是作者 7 个 Kling 4.0 示例里的第一个，附完整提示词。</td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/keshiAIart/status/2133171658609529057"><img src="https://pbs.twimg.com/amplify_video_thumb/2132873782541115398/img/sF2Xvx7w4EdFLvUo?format=webp&amp;name=small" alt="水彩风少女和黑猫结队前行" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=keshiaiart-529057&amp;lang=zh">水彩风少女和黑猫结队前行</a></b><br><sub>Kling 4.5 · @keshiAIart · 🔖 387</sub><br>45 秒短片里，一群水彩风少女、一位白发老先生和跃起的黑猫在留白纸面上结队而过，用 Kling 4.5 预览版制作。</td><td width="50%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://www.bilibili.com/video/BV1djZ9BWEjW/"><img src="https://i0.hdslb.com/bfs/archive/cc0926522d75db9c84f44fc89401ab994b3addde.jpg@640w.webp" alt="可灵与 Seedance 同题对比" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1djz9bwejw&amp;lang=zh">可灵与 Seedance 同题对比</a></b><br><sub>Kling 3.0 · @赛博聊AI · 🔖 3.7k · <a href="https://www.bilibili.com/video/BV1djZ9BWEjW/">提示词 ↗</a></sub><br>竖屏上下对比：屏幕上方打出提示词，下面分别是可灵 3.0 和 Seedance 2.0 的结果，题材有宫廷帝王、烈焰神猴和持枪西装男。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV15BXHBHEU9/"><img src="https://i2.hdslb.com/bfs/archive/a4f93499cc201441fa58c507f40ba4d31dea59a5.jpg@640w.webp" alt="泳圈浣熊示范可灵 3.0 六个技巧" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv15bxhbheu9&amp;lang=zh">泳圈浣熊示范可灵 3.0 六个技巧</a></b><br><sub>Kling 3.0 · @AI导演Henry · 🔖 2k</sub><br>用一只戴草帽墨镜、躺在泳圈里喝果汁的浣熊当例子，讲用可灵 3.0 做视频的六条实战心得。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/nijokestu/status/2133577962238726408"><img src="https://pbs.twimg.com/amplify_video_thumb/2133577165253849088/img/dIyDTpdtGraFHnXs?format=webp&amp;name=small" alt="把分镜和设定拼成首帧的图解" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nijokestu-726408&amp;lang=zh">把分镜和设定拼成首帧的图解</a></b><br><sub>Kling 4.5 · @nijokestu · 🔖 32</sub><br>竖屏图解：把分镜格和角色道具设定拼成一张横图，当作可灵 4.5 Preview 的首帧，再逐格对照生成出的片段。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/FellMentKE/status/2133581730405908549"><img src="https://pbs.twimg.com/amplify_video_thumb/2133581697128206336/img/jyzqxbI4mWB7szQ5?format=webp&amp;name=small" alt="把参考拼板当首帧喂给可灵" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fellmentke-908549&amp;lang=zh">把参考拼板当首帧喂给可灵</a></b><br><sub>Kling 4.5 · @FellMentKE · 🔖 4</sub><br>带字幕的小教程外加成品动画：一张九宫格拼板放着角色设定、场景、动作参考线、配色和开场镜头，整张作为首帧交给可灵 4.5 Preview。生成后再把开头停在拼板上的半秒剪掉。</td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1qmoFBzEkF/"><img src="https://i0.hdslb.com/bfs/archive/4820f5dd218db00469f59c4925029ae8a5c7604e.jpg@640w.webp" alt="1944 年父亲挑着孩子闯关东" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1qmofbzekf&amp;lang=zh">1944 年父亲挑着孩子闯关东</a></b><br><sub>Kling · @梦象AIGC · 🔖 4.4k</sub><br>背景是 1944 年闹饥荒的山东：一位父亲挑起两个娃往东北逃，片子讲的是一个普通人为求活命做出的狠心决定。作者打了可灵标签。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1qBem6HEtk/"><img src="https://i2.hdslb.com/bfs/archive/1063f4314f23f5e8417c404c0d7e49f2c8a11f6e.jpg@640w.webp" alt="跟着《望海潮》词句游宋代杭州" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1qbem6hetk&amp;lang=zh">跟着《望海潮》词句游宋代杭州</a></b><br><sub>Kling · @世界草稿WD · 🔖 2.9k</sub><br>把柳永笔下的杭州拍成一趟漫游：楼阁、湖面和长堤上的马队依次出现，原词同步打在画面上。用可灵生成。</td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/tapehead_Lab/status/2111421646674514002"><img src="https://pbs.twimg.com/amplify_video_thumb/2111418551034916865/img/CP9PwHTANEOGH3PK?format=webp&amp;name=small" alt="城市海面涌起人形水柱的 MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tapehead_lab-514002&amp;lang=zh">城市海面涌起人形水柱的 MV</a></b><br><sub>Kling 4.0 · @tapehead_Lab · 🔖 122</sub><br>MV《ripple》从俯拍的深色水面，到亮灯高楼前涌起的人形水柱，再到海湾落日。画面用 Kling 4.0 生成，先由 Opus 5.5 做预演视频当参考，音乐来自 Suno。</td><td width="50%" valign="top"><a href="https://x.com/keshiAIart/status/2134619838220034158"><img src="https://pbs.twimg.com/amplify_video_thumb/2134582907683631104/img/OzIOk4_fzP4fQhPw?format=webp&amp;name=small" alt="少女抱着白猫踩点跳舞" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=keshiaiart-034158&amp;lang=zh">少女抱着白猫踩点跳舞</a></b><br><sub>Kling 4.5 · @keshiAIart · 🔖 1.3k</sub><br>纯白场景里，黑长发少女跳舞、迈步、抱起白猫，动作踩着 Suno 的曲子。作者先分析歌曲 BPM，再按秒写好舞步和运镜，用 Kling 4.5 Preview 图生视频。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/miilesus/status/2131785424183996543"><img src="https://pbs.twimg.com/amplify_video_thumb/2131785195787358208/img/qyAre_sS_02I7E4-?format=webp&amp;name=small" alt="白衣歌手在日落海滩边走边唱" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=miilesus-996543&amp;lang=zh">白衣歌手在日落海滩边走边唱</a></b><br><sub>Kling 4.5 · @miilesus · 🔖 293</sub><br>MV 从暖光里唱歌的女子特写，切到她身穿飘逸白裙走在海边、远处浪里摆着一架钢琴。图来自 Midjourney V9，提示词由 GPT Astra 写，再用可灵 4.5 Preview 生成对口型的视频。</td><td width="50%" valign="top"><a href="https://x.com/ozansihay/status/2085420070952649179"><img src="https://pbs.twimg.com/amplify_video_thumb/2085419634270851072/img/AG3fNuGcYtKaTg8F?format=webp&amp;name=small" alt="原始人恐龙演唱会：七个模型对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ozansihay-649179&amp;lang=zh">原始人恐龙演唱会：七个模型对比</a></b><br><sub>Seedance 2.5 · @ozansihay · 🔖 178 · <a href="https://x.com/ozansihay/status/2085420070952649179">提示词 ↗</a></sub><br>用同一条土耳其语提示词，让 FLUX 3、Seedance 2.0 和 2.5、MiniMax H3、Kling 3.0、Gemini Omni Flash、Grok Imagine 1.5 依次生成一场纪录片质感的原始人演唱会，恐龙就在附近走动。原帖附完整提示词。</td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/studio_yebisu/status/2133494409102831873"><img src="https://pbs.twimg.com/amplify_video_thumb/2133484563410382848/img/qWph5jva3uvDvSGr?format=webp&amp;name=small" alt="红色飞机一路飞向太空的无缝循环" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=studio_yebisu-831873&amp;lang=zh">红色飞机一路飞向太空的无缝循环</a></b><br><sub>Kling 4.5 · @studio_yebisu · 🔖 397</sub><br>78 秒无缝循环：一架红色小飞机穿过水晶般的通道和光环，一路飞到地球轨道。作者说只拼接了 3 条可灵 4.5 Preview 长镜头，特意多做场景切换来考验模型，环境音也卡得很准。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/koldo2k/status/1986856809068699739"><img src="https://pbs.twimg.com/amplify_video_thumb/1986856687186141185/img/0zzGsQR5S3vksbGx?format=webp&amp;name=small" alt="黑色人影在粉色云浪里冲浪" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=koldo2k-699739&amp;lang=zh">黑色人影在粉色云浪里冲浪</a></b><br><sub>Kling · @koldo2k · 🔖 343</sub><br>竖屏梦境画面：黑色人影在卷起的粉色云浪与石峰间滑行。用 Midjourney、Kling 和 Suno 制作，作者说没有死抠提示词，让 AI 自由发挥。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/LudovicCreator/status/2024778580845072750"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2024778553816956928/pu/img/hikptruBIT4_L3bZ?format=webp&amp;name=small" alt="沙暴逼近时拾荒者爬过锈蚀机器人头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ludoviccreator-072750&amp;lang=zh">沙暴逼近时拾荒者爬过锈蚀机器人头</a></b><br><sub>Kling 3.0 · @LudovicCreator · 🔖 340 · <a href="https://x.com/LudovicCreator/status/2024778580845072750">提示词 ↗</a></sub><br>报废机甲和缠绕线缆铺满荒漠，戴护目镜的拾荒者钻进巨大的锈蚀机器人头部，远处闪电照亮正在逼近的沙暴。一段简短提示词交给 Kling 3.0，末尾还单列了特效项。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1v33R6CEmt/"><img src="https://i2.hdslb.com/bfs/archive/eeabec80f4f2b336172ea8617147bfa06951bc92.jpg@640w.webp" alt="星空列车卧铺里的治愈睡眠之旅" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1v33r6cemt&amp;lang=zh">星空列车卧铺里的治愈睡眠之旅</a></b><br><sub>Kling · @木米Rach · 🔖 4.6k</sub><br>安静的氛围视频：暖灯照亮的复古车厢停靠站台，乘客在弧形观景窗下熟睡，窗外是云海与星空。用可灵生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/onofumi_AI/status/2118254309595029634"><img src="https://pbs.twimg.com/amplify_video_thumb/2118254291677057024/img/BRYxGJCvQZLqLqIN?format=webp&amp;name=small" alt="3D 咖啡馆里四机位拍同一群人" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=onofumi_ai-029634&amp;lang=zh">3D 咖啡馆里四机位拍同一群人</a></b><br><sub>Kling 4.0 · @onofumi_AI · 🔖 247</sub><br>四个人在木质咖啡馆里交谈，正面、背面、窗边、吧台四个机位下空间始终一致。房间由 Opus 5.5 在 Blender 里搭建，放入 3D 高斯泼溅人物，渲染静帧后交给 Kling 4.0 动起来。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1cMRWBqEaf/"><img src="https://i2.hdslb.com/bfs/archive/b3a4baae27345320279b1b743f1d6cfe1cd586a8.jpg@640w.webp" alt="云海中浮现的巨型雕纹异兽奇观" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1cmrwbqeaf&amp;lang=zh">云海中浮现的巨型雕纹异兽奇观</a></b><br><sub>Kling · @玖月AI_ · 🔖 2.3k</sub><br>超现实异界里，布满雕纹的巨首和巨龙从云海中探出，崖边的小人衬出骇人体量。是作者《云墟神宫》系列的第二集，用可灵生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/k_kaori_dododo/status/2135349995478122616"><img src="https://pbs.twimg.com/amplify_video_thumb/2135349828683259904/img/4aqAnz_epRkgTmhy?format=webp&amp;name=small" alt="泡泡梦境画面化作像素碎片" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=k_kaori_dododo-122616&amp;lang=zh">泡泡梦境画面化作像素碎片</a></b><br><sub>Kling 4.5 · @k_kaori_dododo · 🔖 2</sub><br>竖屏奇幻画面里，粉裙少女被巨大的花朵和玻璃球环绕，画面散成彩色像素颗粒，最后聚到一只巨大的蓝眼睛上。作者把 Midjourney、Kling 4.5 预览版和 Opus 5.6 组合起来制作。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1PARxBUENH/"><img src="https://i0.hdslb.com/bfs/archive/a60b676ef6b0abdc7ee54338d43e04b669902836.jpg@640w.webp" alt="雨窗侧脸、风暴灯塔与雷电之城" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1parxbuenh&amp;lang=zh">雨窗侧脸、风暴灯塔与雷电之城</a></b><br><sub>Kling · @何止维 · 🔖 2.7k · <a href="https://www.bilibili.com/video/BV1PARxBUENH/">提示词 ↗</a></sub><br>几组细节很满的可灵画面：雨夜车窗旁的女子侧脸、被巨浪拍打的灯塔、城市上空密布的闪电，每个画面都附中英文提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Diplomeme/status/2105902453770342795"><img src="https://pbs.twimg.com/amplify_video_thumb/2105901540355776512/img/R9SlK7d0Ox7aw0yv?format=webp&amp;name=small" alt="红外套旅人从白天走进首尔夜色" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=diplomeme-342795&amp;lang=zh">红外套旅人从白天走进首尔夜色</a></b><br><sub>Kling 4.0 · @Diplomeme · 🔖 21 · <a href="https://x.com/Diplomeme/status/2105902453770342795">提示词 ↗</a></sub><br>穿红外套的旅人从高铁出发，走过首尔街头和山顶观景处，最后来到夜晚的江边。用可灵 4.0 Flash 生成，提示词按秒写分镜，并固定了人物、焦段和光线。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vastxie-844198&amp;lang=zh">水墨长镜头：红伞行人过石桥</a></b><br><sub>Muse Video 2 · @vastxie · 🔖 275 · <a href="https://x.com/vastxie/status/2133357705024942120">提示词 ↗</a></sub><br>同一段水墨长镜头，不给参考图，上面是 Muse Video 2（30 秒），下面是 Kling 4.5（45 秒）：红伞行人穿过山崖、石桥和瀑布。提示词全文贴在评论里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/KanaWorks_AI/status/1968937683415408677"><img src="https://pbs.twimg.com/amplify_video_thumb/1968935212735414273/img/lNXUMJxK8ywjqEEC?format=webp&amp;name=small" alt="六个模型同画星空天马群" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kanaworks_ai-408677&amp;lang=zh">六个模型同画星空天马群</a></b><br><sub>Luma Ray 3 · @KanaWorks_AI · 🔖 37 · <a href="https://x.com/KanaWorks_AI/status/1968937683415408677">提示词 ↗</a></sub><br>白色天马群踏着发光的海面冲向星空，分别由 Ray3、可灵 2.1、Hailuo 02、Veo 3、Runway Gen-4 和 Seedance Pro 1 用同一提示词、同一首帧生成，各跑 5 次只放最好的一条。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/double_burger_2/status/2134253834126172298"><img src="https://pbs.twimg.com/amplify_video_thumb/2134253079801245696/img/MReA5nQ8jpqDyi4t?format=webp&amp;name=small" alt="彩墨炸开变成彩虹巨鱼" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=double_burger_2-172298&amp;lang=zh">彩墨炸开变成彩虹巨鱼</a></b><br><sub>Seedance 2.6 · @double_burger_2 · 🔖 4</sub><br>少年挥笔甩出红色与彩虹色颜料，最后在海边村庄上空化成一条巨鱼。同一张首帧和 30 秒提示词分别交给 Seedance 2.6（上）和 Kling 4.5（下）对比。</td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV19w5y6SEUU/"><img src="https://i2.hdslb.com/bfs/archive/3222655d2a55e62927a697355a8b9ec7d4810e1e.jpg@640w.webp" alt="原创游戏《8 LINK》赛博风预告" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv19w5y6seuu&amp;lang=zh">原创游戏《8 LINK》赛博风预告</a></b><br><sub>Kling 3.0 · @uni-rtst · 🔖 2.3k</sub><br>原创游戏的风格化预告：武装角色穿过霓虹阶梯和雾气丛林栈道，穿插发光装备特写。用来测试可灵 3.0 的 4K 表现，音频由 WAVOXY 制作。</td><td width="50%" valign="top"><a href="https://x.com/Thallo19070520/status/2135307510945075688"><img src="https://pbs.twimg.com/amplify_video_thumb/2135306854469386240/img/mRJww57aJd4Cm-Yb?format=webp&amp;name=small" alt="黄底上的红瞳漫画少女动起来" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=thallo19070520-075688&amp;lang=zh">黄底上的红瞳漫画少女动起来</a></b><br><sub>Kling 4.5 · @Thallo19070520 · 🔖 18</sub><br>黑发红瞳的扁平插画少女在纯黄背景上抱着饮料瓶做动作；Krea 2 出首尾帧，Kling 4.5 预览版补动画，Nano Banana 3 修手，Claude 通过 ComfyUI 编排并剪辑。</td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1u6m2zEENG/"><img src="https://i2.hdslb.com/bfs/archive/94ad19cfb814ea8be3588f34b840d82e32215120.jpg@640w.webp" alt="图书馆抽筋引发的夸张手绘喜剧" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1u6m2zeeng&amp;lang=zh">图书馆抽筋引发的夸张手绘喜剧</a></b><br><sub>Kling 4.5 · @慌Oo · 🔖 1.3k · <a href="https://www.bilibili.com/video/BV1u6m2zEENG/">提示词 ↗</a></sub><br>约一分钟的复古赛璐璐喜剧：男生在安静的图书馆里小腿抽筋，身体压扁、拉长、怼到镜头前，却死死捂住嘴。附可灵 4.5 提示词，作者称是没反复抽卡、一次直出的 480p 样片。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1MZUKzBETk/"><img src="https://i0.hdslb.com/bfs/archive/9bc30431a29306a47aa739b8caf463ef508e1c1f.jpg@640w.webp" alt="拟人 AI 少女为数学证明斗嘴" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1mzukzbetk&amp;lang=zh">拟人 AI 少女为数学证明斗嘴</a></b><br><sub>Kling · @卡斯蒂利亚的骑士 · 🔖 26.2k</sub><br>46 秒拟人小剧场：ChatGPT 和 Claude 变成两位动画少女，在空旷的白色水边一本正经地为证明抬杠，还扯上黎曼猜想。作者标注可灵。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1XAULzKEBz/"><img src="https://i0.hdslb.com/bfs/archive/f24648315b8a9b065cf2263140e2acc62d56a963.jpg@640w.webp" alt="放学捡根木棍打出热血番大招" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1xaulzkebz&amp;lang=zh">放学捡根木棍打出热血番大招</a></b><br><sub>Kling 4.5 · @编导叶小白 · 🔖 1.7k</sub><br>原创动画短剧：几个少年在放学途中拾到一根好木棍，随即打得弧光乱闪、火花四射，活像热血番决战。借助 OiiOii AI，用可灵 4.5 预览版生成。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/gillesguerraz/status/2132831180571472139"><img src="https://pbs.twimg.com/amplify_video_thumb/2132830812005371904/img/QN-mQ85zeIGAAhmb?format=webp&amp;name=small" alt="发型离奇的大头怪人开口说话" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gillesguerraz-472139&amp;lang=zh">发型离奇的大头怪人开口说话</a></b><br><sub>Kling 4.5 · @gillesguerraz · 🔖 21</sub><br>一群脸蛋浮肿、发型像雕塑的怪人在糖果色背景前挤眉弄眼、开口说话。作者用不了启发这个点子的那个 LoRA，就让 ChatGPT 反推出提示词，再用 Kling 4.5 Preview 让肖像动起来。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/0xbisc/status/2061804939601731640"><img src="https://pbs.twimg.com/amplify_video_thumb/2061803146381590528/img/GKe3nzgHI_PnrO-s?format=webp&amp;name=small" alt="睡衣小哥换装变身穿搭卡片" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=0xbisc-731640&amp;lang=zh">睡衣小哥换装变身穿搭卡片</a></b><br><sub>Kling 3.0 · @0xbisc · 🔖 846 · <a href="https://x.com/0xbisc/status/2061804942298681659">提示词 ↗</a></sub><br>插画小哥起初穿着条纹睡衣、头顶电量不足图标，随后换上一套套造型，旁边列出单品清单。用 GPT Image 2 加可灵 3 制作。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1MUvhB9Es2/"><img src="https://i1.hdslb.com/bfs/archive/1b08761e0d1638889101e740e1421bf6a5e1bdac.jpg@640w.webp" alt="小橘猫的零食不翼而飞" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1muvhb9es2&amp;lang=zh">小橘猫的零食不翼而飞</a></b><br><sub>Kling · @小猫吉妮 · 🔖 2.8k</sub><br>写实风猫咪短片：橘猫吉妮发现零食不见了，家里和阳台上还有好几只猫陆续登场。用可灵制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=umesh_ai-460949&amp;lang=zh">跟拍夜游猫咪一镜到底</a></b><br><sub>Kling 4.0 · @umesh_ai · 🔖 106 · <a href="https://x.com/umesh_ai/status/2104595270671724936">提示词 ↗</a></sub><br>业余手持感的镜头一路追着猫穿过昏暗走廊、后院和沉睡的街道，一气呵成。用抢先体验版 Kling 4.0 Flash 生成。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1yFeg6XEFn/"><img src="https://i2.hdslb.com/bfs/archive/eefd99d3b33f89f93b6918453a66e4cbc5b14176.jpg@640w.webp" alt="小娃把超市逛成了闯关游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1yfeg6xefn&amp;lang=zh">小娃把超市逛成了闯关游戏</a></b><br><sub>Kling · @向北-AI · 🔖 414</sub><br>小朋友把超市当成游戏副本，从杂粮柜逛到海鲜区和零食架，广角怼脸制造笑点。用可灵制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/kloufrenx/status/2114507770661572685"><img src="https://pbs.twimg.com/amplify_video_thumb/2114507440444026880/img/3Y9GDZUb1LR9d-iY?format=webp&amp;name=small" alt="寻宝小狐狸：三个模型比笑点" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kloufrenx-572685&amp;lang=zh">寻宝小狐狸：三个模型比笑点</a></b><br><sub>Seedance 2.5 · @kloufrenx · 🔖 7</sub><br>动画小狐狸去抢金色宝藏结果翻车。同一段提示词分别交给 Seedance 2.0、Seedance 2.5 和 Kling 4.0，上下拼在一起比谁的喜剧节奏更好。</td><td width="50%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2130195027494305914"><img src="https://pbs.twimg.com/amplify_video_thumb/2130188563698622464/img/20IwNyDayLz8FZPQ?format=webp&amp;name=small" alt="手把盆栽养护卡揉成团再摊平（三模型对比）" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artificialanlys-305914&amp;lang=zh">手把盆栽养护卡揉成团再摊平（三模型对比）</a></b><br><sub>HiDream-O1-Video 1.1 · @ArtificialAnlys · ♥ 2 · <a href="https://x.com/ArtificialAnlys/status/2130195027494305914">提示词 ↗</a></sub><br>从一张厨房照片开始，一只手把卡片从白掌盆栽里拿出来、揉成团，再放到台面上摊开，镜头跟着往下移。最先放的是 HiDream 的结果，摊开后两行英文还看得清；后面是 Kling 4.0 和 Dreamina Seedance 2.5。这个对比是 Artificial Analysis 自己跑、自己发的。</td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/aimikoda/status/2133151459533259244"><img src="https://pbs.twimg.com/amplify_video_thumb/2133151095576801280/img/fQ3VsFidqNbQrLiE?format=webp&amp;name=small" alt="台球短片逐帧修瑕疵的前后对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aimikoda-259244&amp;lang=zh">台球短片逐帧修瑕疵的前后对比</a></b><br><sub>Kling 4.5 · @aimikoda · 🔖 1.8k</sub><br>左右对照展示台球短片的修复：糊掉的脸和外套变清晰，多画了一圈的 8 号球改回正常。原片由 Kling 4.5 Preview 生成，作者让 GPT-6.3 Astra 几轮逐帧修改，再把 480p 放大到 1080p。</td><td width="50%" valign="top"><a href="https://x.com/antibokeh_/status/2122009890436636795"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2122009862317989888/pu/img/gmM3bAc-2zCJ6dWT?format=webp&amp;name=small" alt="先出低清，再让可灵重出高清版" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=antibokeh_-636795&amp;lang=zh">先出低清，再让可灵重出高清版</a></b><br><sub>Kling 4.0 · @antibokeh_ · 🔖 1.2k</sub><br>滑动对比同一镜头：Seedance 2.5 出的 480p 蒸汽朋克城市，和重做出来的 1080p 版本。作者把满意的那条当参考视频丢给可灵 4.0，花的积分不到直接出 1080p 的一半。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/EsotericCofe/status/1995569817760501775"><img src="https://pbs.twimg.com/amplify_video_thumb/1995569633026605061/img/CUci1TBu3OaqN7M4?format=webp&amp;name=small" alt="一句话抹掉街拍里的有轨电车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=esotericcofe-501775&amp;lang=zh">一句话抹掉街拍里的有轨电车</a></b><br><sub>Kling O1 · @EsotericCofe · 🔖 191 · <a href="https://x.com/EsotericCofe/status/1995569817760501775">提示词 ↗</a></sub><br>左右对比：可灵 O1 把手持街拍里开过的有轨电车整个去掉，不用画蒙版，指令只有几个词。</td><td width="50%" valign="top"><a href="https://x.com/shikoba_86/status/2111760132535099777"><img src="https://pbs.twimg.com/amplify_video_thumb/2111759097963925504/img/1rc-Gi-tynThL4qA?format=webp&amp;name=small" alt="同一段公园长椅视频的多种改法" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=shikoba_86-099777&amp;lang=zh">同一段公园长椅视频的多种改法</a></b><br><sub>Kling 4.0 · @shikoba_86 · 🔖 31 · <a href="https://x.com/shikoba_86/status/2111760138214293935">提示词 ↗</a></sub><br>以一段生成的公园长椅视频为原片，Kling 4.0 把狗换成别的动物、把夏天改成秋天、往长椅上加人，动作和对白都不变。有一版还同时改了动物、季节和外套，作者称每个结果都只生成了一次。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1qcoif5/i_made_photorealistic_video_with_veo_then_applied/"><img src="https://external-preview.redd.it/cWt4ank1cGhxYmRnMapXfxSDqBbAOzPPSmuEO1SNF9j8osYo0HA7EPKOJ2yI.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=ccf6aabf98b9936802508cbc97090b449cf8b62f" alt="写实镜头重绘成漫画风剧情" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=buildbacknever-1qcoif5&amp;lang=zh">写实镜头重绘成漫画风剧情</a></b><br><sub>Kling · u/BuildBackNever · ♥ 58</sub><br>办公室和加油站旁的男人特写，像会动的手绘漫画。作者先用 Veo 生成写实画面，再用 Kling 的运动控制套上插画风格。</td><td width="50%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
