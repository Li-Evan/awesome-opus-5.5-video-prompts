# Seedance（Seedance）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/seedance.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=seedance&lang=zh)

> 字节跳动的视频模型，在即梦、豆包、Dreamina 里用。2.6 一次最多能参考 50 个图片、视频和音频素材，生成 4–30 秒有声视频，最高 4K。

| | |
|---|---|
| **最新版本** | 2.6 |
| **发布时间** | 2026-12-16 |
| **状态** | 可用 |
| **厂商** | 字节跳动 |
| **哪里能用** | 即梦、豆包、Dreamina；火山方舟和 BytePlus API |
| **价格** | 火山方舟 API 约 ¥1.5/秒（720p）、¥3.7（1080p）、¥6（4K） |
| **单条时长** | 4–30 秒 |
| **分辨率** | 720p、1080p、4K |
| **声音** | 11 种语言对白、配乐、音效 |
| **输入方式** | 纯文字, 图生视频, 多参考素材, 视频输入与编辑 |

官方提示词指南针对 2.5 系列（见链接），2.6 还没有单独指南。2.5 和 2.5 Flash 仍在售，Artificial Analysis 榜单上列的也还是它们，没有 2.6。2.6 Flash 仍标为即将开放。

## Seedance 提示词怎么写

**公式**

```text
[主体]在[地点][做什么]，[类型/风格]，[特殊镜头，可不写]。
图1是[角色]，保留[长相/服装]；视频1只借它的[动作/运镜]。
0-[3]秒：[景别+运镜]，[动作]。[角色]（[情绪]）：[台词]。
[3]-[7]秒：[景别+运镜]，[动作]，[音效]。
全程：[机位]、[环境]、[声音]、[氛围]。不要字幕。
```

**要这样写**

- 素材按上传顺序叫图1、视频1、音频1，写清各借它的什么。
- 开头一句话交代主体、地点、事件和风格，有特殊镜头也写上。
- 分镜用首尾相接的整数秒（0-3秒、3-7秒），或写镜头1、镜头2。
- 台词写成“角色（情绪）：内容”。
- 最后补一段全程不变的内容：机位、环境、声音、氛围。
- 不想要字幕或配乐就直说：“不要字幕”“无bgm，只生成环境音和动作音”。

**别这样写**

- 别在一个时间段里塞太多内容。
- 别用时间戳规定频率，比如“每秒摇头三次”。
- 台词别重复写，后面也别再追加描述，否则容易生成字幕。
- 主体参考别给太多，1–5 个效果最好。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**用图1指定主角，整秒分镜，台词标明情绪。**

```text
夜市摊主在铁板上煎葱油饼，纪实风格，腰部高度手持跟拍。
图1是摊主，保留他的脸、白毛巾和灰围裙。
0-4秒：特写，面饼下锅，滋啦一声，热气冒起。
4-9秒：中景，他利落地给饼翻面。摊主（笑着说）：两分钟，给你煎脆点。
全程：暖色灯泡光，背景是人群说话声和电动车声。不要字幕，无bgm。
```

**先总述，再写首尾相接的时间段，最后写全程不变的部分。**

```text
A lighthouse keeper repairs a broken lamp during a storm, painterly animation, one slow orbit around the lamp.
0-5s: wide shot, rain lashes the glass; she climbs the last step holding a toolbox.
5-10s: close-up of her hands tightening a brass fitting, sparks flicker.
10-14s: the beam snaps on and she breathes out. Keeper (relieved): There you go.
Throughout: cold blue storm outside, warm amber inside, wind and waves, no music. No subtitles.
```

[官方提示指南 ↗](https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide) · [Seedance ↗](https://docs.byteplus.com/en/docs/modelark/seedance-2-6)

## 社区案例（76）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/buraktuyan/status/2092008235075084363"><img src="https://pbs.twimg.com/amplify_video_thumb/2092006069383950336/img/2xfU9Xwto45-XKik.jpg" alt="把 WinRAR 试用期拍成家庭温情剧" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=buraktuyan-084363&amp;lang=zh">把 WinRAR 试用期拍成家庭温情剧</a></b><br><sub>Seedance 2.5 · @buraktuyan · 🔖 526</sub><br>30 秒自制概念广告，把 WinRAR 永远用不完的试用期拍成跨越几十年的家庭故事。作者自己写剧本，用 ChatGPT 扩成约 1.4 万字符的提示词并配图片、配音参考，480p 试了 20 多次后用 Seedance 2.5 出 720p 版本，剪辑后放大到 1080p。</td><td width="33%" valign="top"><a href="https://x.com/Hss1128_/status/2083509466725802172"><img src="https://pbs.twimg.com/amplify_video_thumb/2083509099078246400/img/epOoxMYWXuH6tV8U.jpg" alt="机械键盘爆炸拆解广告一次直出" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hss1128_-802172&amp;lang=zh">机械键盘爆炸拆解广告一次直出</a></b><br><sub>Seedance 2.5 · @Hss1128_ · 🔖 1k</sub><br>一支机械键盘广告：轴体和内部结构层层拆开悬浮展示，配日文说明。作者称由 Seedance 2.5 直接生成，提示词长得夸张。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv13ecyzae6a&amp;lang=zh">16 宫格分镜图直接生成广告片</a></b><br><sub>Seedance 2.0 · @料到Ai · 🔖 6.1k</sub><br>五个广告案例，比如聚餐、街头时装走秀和指甲油，每个都同屏展示 16 宫格分镜图和给 Seedance 2.0 的提示词。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/tanabe_fragm/status/2087426195583607042"><img src="https://pbs.twimg.com/amplify_video_thumb/2087425574579118080/img/c6yeTgui_RrnvRQP.jpg" alt="Claude Code 写提示词的夏日饮料广告" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tanabe_fragm-607042&amp;lang=zh">Claude Code 写提示词的夏日饮料广告</a></b><br><sub>Seedance 2.5 · @tanabe_fragm · 🔖 1.4k</sub><br>虚构饮料 AOI WATER 的广告：一位虚构的年轻女演员在海边白色堤岸上奔跑、畅饮。提示词由 Claude Code 按官方指南做成的 Skill 撰写（回复里公开），再用 Seedance 2.5 文生视频。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=op7418-927427&amp;lang=zh">玻璃质感面板拼出应用宣传片</a></b><br><sub>Seedance 2.0 · @op7418 · 🔖 365</sub><br>应用窗口和玻璃质感的功能卡片翻转、悬浮、展开，最后亮出 CodePilot 的 Logo。作者用 Seedance 2.0 制作，还把方法做成了 Skill：先问产品信息、要截图，再写提示词。</td><td width="33%"></td>
</tr>
</table>

### 🎬 叙事短片与电影感

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1a9dZBoEyi/"><img src="https://i1.hdslb.com/bfs/archive/b682b5f5bbedd5973f21cddc5a770179df57964e.jpg@640w.webp" alt="第一人称看一代代人的告别" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1a9dzboeyi&amp;lang=zh">第一人称看一代代人的告别</a></b><br><sub>Seedance 2.0 · @闲人剪辑师 · 🔖 77.7k</sub><br>84 秒第一人称短片，讲一代代人的离别与传承：学校走廊、建筑工地，还有孩子转述老师关于星星的话。用 Seedance 2.0 制作。</td><td width="33%" valign="top"><a href="https://x.com/umesh_ai/status/2086049974241104085"><img src="https://pbs.twimg.com/amplify_video_thumb/2086049287734226944/img/BW7LMmqeRnw0WBKr.jpg" alt="从一张小纸牌开始的纸艺回家路" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=umesh_ai-104085&amp;lang=zh">从一张小纸牌开始的纸艺回家路</a></b><br><sub>Seedance 2.5 · @umesh_ai · 🔖 576</sub><br>开场是一张手写小纸牌，请人带它回家；接着棱角分明的纸偶骑车沿蜿蜒山路出发，最后停在一幅儿童画前。整条 30 秒短片由 Runway 上的 Seedance 2.5 凭一段提示词加参考图一次生成。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/TanLuAI/status/2099456658988830842"><img src="https://pbs.twimg.com/amplify_video_thumb/2099450446259929088/img/sM5YbHqFgUCTPkZ_.jpg" alt="Blender 白模生成十一镜学生街头戏" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tanluai-830842&amp;lang=zh">Blender 白模生成十一镜学生街头戏</a></b><br><sub>Seedance 2.5 · @TanLuAI · 🔖 1.2k</sub><br>22 秒、11 个分镜、20 多个角色的街头戏：Codex 用 GPT 6 在 Blender 里搭出白模视频，Seedance 2.5 照着渲染成片。作者称一次生成就成，指令和提示词都放在评论里。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1Mwu86dEfh/"><img src="https://i2.hdslb.com/bfs/archive/3f9e34904d64740d2b1503e8d3980679f02b8b6a.jpg@640w.webp" alt="《皇帝的新衣》魔幻喜剧重拍版" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1mwu86defh&amp;lang=zh">《皇帝的新衣》魔幻喜剧重拍版</a></b><br><sub>Seedance 2.5 · @抽象仔XEIIZO · 🔖 17.7k</sub><br>安徒生童话的喜剧重拍，约四分钟：裁缝被押上刑场，一只陀螺让局面翻盘，还有烟花漫天的皇家大场面。用 Seedance 2.5 制作。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1jvf4BnEaV/"><img src="https://i1.hdslb.com/bfs/archive/44e81f7f64aada554e7b9c2084553b3aee7dfa9d.jpg@640w.webp" alt="小小外星人想要够到苍穹" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1jvf4bneav&amp;lang=zh">小小外星人想要够到苍穹</a></b><br><sub>Seedance 2.0 · @粉墨 · 🔖 9.6k</sub><br>粉墨工作室“IF”系列动画短片，约七分钟：一个不起眼的外星小家伙偏要往天上闯，穿过光影斑驳的丛林和烧红的海上落日。用 Seedance 2.0 制作。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1GUZoBFEfY/"><img src="https://i1.hdslb.com/bfs/archive/d6db4ed95b665b61eee03014b13768554617d4a4.jpg@640w.webp" alt="被绑的人轮流讲故事的脑洞短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1guzobfefy&amp;lang=zh">被绑的人轮流讲故事的脑洞短片</a></b><br><sub>Seedance 2.0 · @塔塔here · 🔖 9k</sub><br>短片《头脑风暴》：堆满书稿的房间里，被绑着的几个人轮流讲故事，想法直接变成画面，比如月下水墨对决。作者称用 Seedance 2.0 和 5 张图一天做完，没做人物和场景设定图。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/0xbisc/status/2050154597340287143"><img src="https://pbs.twimg.com/amplify_video_thumb/2050150455599316992/img/-_0R_1gYgTpcpzTi.jpg" alt="小厨师追打一只嚣张蟑螂" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=0xbisc-287143&amp;lang=zh">小厨师追打一只嚣张蟑螂</a></b><br><sub>Seedance 2.0 · @0xbisc · 🔖 4k</sub><br>戴厨师帽的小男孩在瓶瓶罐罐间追打一只坏笑的蟑螂，画面下方是两个角色的设定图。角色用 GPT Image 2 设计，动画用 Seedance 2.0 生成，提示词公开。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1JWgP6zES7/"><img src="https://i1.hdslb.com/bfs/archive/84676a11f5f1da5accfbee02854fa2f9e122d0b3.jpg@640w.webp" alt="两位唐风女子与云海之上的宫阙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1jwgp6zes7&amp;lang=zh">两位唐风女子与云海之上的宫阙</a></b><br><sub>Seedance 2.5 · @KishenArt · 🔖 2.2k</sub><br>两位红衣宫装女子的暖调特写，和云雾中的古代楼阁交替出现。人像用 Midjourney 8.2 出图，再由 Seedance 2.5 生成视频，人像那部分的提示词整段公开。</td><td width="33%" valign="top"><a href="https://x.com/0xbisc/status/2036407484836094014"><img src="https://pbs.twimg.com/amplify_video_thumb/2036407377067716608/img/nQQPC7exObUt22QZ.jpg" alt="拉面大师颠锅喷火做面" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=0xbisc-094014&amp;lang=zh">拉面大师颠锅喷火做面</a></b><br><sub>Seedance 2.0 · @0xbisc · 🔖 2.2k</sub><br>动画里的精壮厨师把面越拉越细，锅里火焰腾起，最后端出一碗热气腾腾的虾仁面。这条 15 秒视频由 Seedance 2.0 生成，提示词随帖公开。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/maxprokopp/status/2071658167453515933"><img src="https://pbs.twimg.com/amplify_video_thumb/2071658102727041024/img/dujpCQ09t1A0hUwN.jpg" alt="用手机走位录运镜，生成西部片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=maxprokopp-515933&amp;lang=zh">用手机走位录运镜，生成西部片</a></b><br><sub>Seedance 2.0 · @maxprokopp · 🔖 1.6k</sub><br>西部小镇镜头带着真实的手持晃动感：作者先在 iPhone 上用 3D 摆好走位、用 ARKit 录下运镜，再把这段视频和首帧图交给 Seedance 2.0。走位工具是用 Claude Code 做的，已开源。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/aimikoda/status/2051930972803776772"><img src="https://pbs.twimg.com/amplify_video_thumb/2051929223795806208/img/NI31OqZl0LEXWr40.jpg" alt="分镜图引导的雨中中世纪街景" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aimikoda-776772&amp;lang=zh">分镜图引导的雨中中世纪街景</a></b><br><sub>Seedance 2.0 · @aimikoda · 🔖 1.4k</sub><br>镜头沿着下雨的中世纪街道一路推进到烛光酒馆。作者把同一段提示词先做成 GPT Image 2 分镜图再交给 Seedance 2.0，第一次就拍出了纯文字屡屡漏掉的细节。</td><td width="33%" valign="top"><a href="https://x.com/techhalla/status/2081333381401334006"><img src="https://pbs.twimg.com/amplify_video_thumb/2081333309888401408/img/VsA7r4691-z6OWWp.jpg" alt="纪实电影风：穿过广场的女子" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=techhalla-334006&amp;lang=zh">纪实电影风：穿过广场的女子</a></b><br><sub>Seedance 2.0 · @techhalla · 🔖 1.1k</sub><br>镜头像街头纪录片一样跟着一位年轻女子，经过红色店面和奔跑的孩子，走过阳光下的欧洲广场，带着胶片颗粒感。用 Seedance 2.0 生成，作者公开了提示词。</td>
</tr>
</table>

[叙事短片与电影感 全部 24 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=seedance&c=story&lang=zh)

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/aivideo/comments/1ukmq3x/seedance_4k_is_insanely_expensive_this_was_6000/"><img src="https://external-preview.redd.it/bDBnemFrMDFsbWFoMcqcDWq62DHJ-I3U5qhhHgW3lzgJ_GCAtyeSo-8mknul.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=f90feb7c93f925dbbf6000a5938d43e488ac65a0" alt="沙漠竞速一路杀进古代斗兽场" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nightsradiant-1ukmq3x&amp;lang=zh">沙漠竞速一路杀进古代斗兽场</a></b><br><sub>Seedance · u/NightsRadiant · ♥ 4.7k</sub><br>作者的 Nexus 系列第二集：赛车在方尖碑林立的沙漠里拖着火光狂飙，头戴王冠的统治者俯视坐满人的斗兽场，驾驶舱外火焰飞掠。用 Seedance 4K 生成，花了约 6000 美元积分。</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/comfyui/comments/1t4iqrr/i_used_blender_as_a_layout_tool_for_ai_video/"><img src="https://external-preview.redd.it/YnBzMndmczc3Y3pnMZ8SxsedAvdPiVmB6s3lhChu6zUaDjdD2p5Dv4I3FcPN.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=676d16054252113b0cd76d0b8ea9afd876fb1a36" alt="Blender 预演变身写实追车" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=waterarttrkgl-1t4iqrr&amp;lang=zh">Blender 预演变身写实追车</a></b><br><sub>Seedance 2 · u/waterarttrkgl · ♥ 459</sub><br>先用 Blender 搭个简单场景，定好汽车、直升机和镜头的运动，抽帧生成写实图，再连同 3D 动画一起交给 Seedance 2。画面上下对照成片和 Blender 视窗。</td><td width="33%" valign="top"><a href="https://x.com/0xbisc/status/2055622749348085926"><img src="https://pbs.twimg.com/amplify_video_thumb/2055621688805801985/img/Ub7-DOq93oAfpsQ8.jpg" alt="白发少年打咏春木人桩" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=0xbisc-085926&amp;lang=zh">白发少年打咏春木人桩</a></b><br><sub>Seedance 2.0 · @0xbisc · 🔖 2.3k</sub><br>动画风格的白发少年在竹影小院里对着木人桩连续出招，画面下方附着他的角色设定图。先用 GPT Image 2 做设定，再用 Seedance 2 生成动画，提示词一并公开。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/techhalla/status/2038698494970433787"><img src="https://pbs.twimg.com/amplify_video_thumb/2038697772690599936/img/0AA8sLYMW9Firfzs.jpg" alt="跟拍镜头追着人贴地飞过海边沙丘" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=techhalla-433787&amp;lang=zh">跟拍镜头追着人贴地飞过海边沙丘</a></b><br><sub>Seedance 2.0 · @techhalla · 🔖 2.3k</sub><br>镜头紧跟一个灰衣男子，看他从海边沙脊跃起，俯身贴着起伏的沙丘滑飞。用 Seedance 2.0 生成，完整提示词发在视频下方。</td><td width="33%" valign="top"><a href="https://x.com/aimikoda/status/2106044483863191748"><img src="https://pbs.twimg.com/amplify_video_thumb/2106044251872067585/img/bMdFPshq7sNHiuNj.jpg" alt="动漫剑客踢破黑边的出框特效" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aimikoda-191748&amp;lang=zh">动漫剑客踢破黑边的出框特效</a></b><br><sub>Seedance 2.5 · @aimikoda · 🔖 1.6k</sub><br>纯蓝背景前，动漫剑客挥刀飞踢，肢体和刀刃越过上下黑边，像要冲出屏幕。用 Seedance 2.5 制作，作者公开了提示词，并坦言黑边大小每次生成仍有差异。</td><td width="33%" valign="top"><a href="https://x.com/techhalla/status/2075877600077942916"><img src="https://pbs.twimg.com/amplify_video_thumb/2075876342520745984/img/jqz5wEUKq8iy42Vs.jpg" alt="红袍人光束轰击如山的石头巨人" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=techhalla-942916&amp;lang=zh">红袍人光束轰击如山的石头巨人</a></b><br><sub>Seedance 2.0 · @techhalla · 🔖 898</sub><br>荒漠上，一个红袍身影直面高耸如山的骷髅脸石巨人，射出炽热光束，掀起漫天沙尘。用 Seedance 2.0 生成，完整提示词在帖子下方。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/aimikoda/status/2062097934468919483"><img src="https://pbs.twimg.com/amplify_video_thumb/2062096072931971072/img/lg77Z-7uaTvV7SNC.jpg" alt="警报一响黑客少女出逃，下方附分镜表" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aimikoda-919483&amp;lang=zh">警报一响黑客少女出逃，下方附分镜表</a></b><br><sub>Seedance 2.0 · @aimikoda · 🔖 769</sub><br>粉发黑客少女从防火梯逃进起火的夜街，画面下方就是对应的分镜表。流程是 Midjourney v8.1 出角色，再做设定图和分镜，两张一起给 Seedance 2.0 当参考，提示词都公开了。</td><td width="33%" valign="top"><a href="https://x.com/techhalla/status/2094476485977416162"><img src="https://pbs.twimg.com/amplify_video_thumb/2094475691832033280/img/BjMYmRd62V2-GWCn.jpg" alt="纽约人行道下钻出一只巨龟" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=techhalla-416162&amp;lang=zh">纽约人行道下钻出一只巨龟</a></b><br><sub>Seedance 2.5 · @techhalla · 🔖 661</sub><br>男子刚站上井盖，街面就炸了锅：出租车撞进店铺，最后他站在从地下顶出的巨大龟壳上。用 Seedance 2.5 生成，提示词在帖子下方。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/aimikoda/status/2059582790841069606"><img src="https://pbs.twimg.com/amplify_video_thumb/2059582330302271491/img/RMcLZAQ4HohXGtUM.jpg" alt="猴拳宗师对决蛇拳宗师的二维打斗" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aimikoda-069606&amp;lang=zh">猴拳宗师对决蛇拳宗师的二维打斗</a></b><br><sub>Seedance 2.0 · @aimikoda · 🔖 540</sub><br>橙色外套的猴拳高手和黑色蛇拳高手在残破石院里过招，二维平涂动画风格，下方附分镜表。作者沿用通用的分镜转视频提示词跑 Seedance 2.0，只多给一张 Midjourney 环境图定画风，提示词在评论区。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Dheepanratnam/status/2032810971140420073"><img src="https://pbs.twimg.com/amplify_video_thumb/2032810482483019776/img/kepBw2VhrBcrBO_R.jpg" alt="追拍高尔夫球穿越海岸风雨" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dheepanratnam-420073&amp;lang=zh">追拍高尔夫球穿越海岸风雨</a></b><br><sub>Seedance 2.0 · @Dheepanratnam · 🔖 510</sub><br>镜头追着一颗高尔夫球掠过悬崖和翻涌的海浪，飞向风雨中的果岭，专门考验天气、物理和跟拍。作者说同题对比下，Sora 2 和 Veo 3.1 都没扛住，只有 Seedance 2.0 撑了下来。</td><td width="33%" valign="top"><a href="https://x.com/liyue_ai/status/2106679469180428493"><img src="https://pbs.twimg.com/amplify_video_thumb/2106639314704855040/img/gQRrEKqIqoaH5k4z.jpg" alt="火焰女剑客对决冰系对手" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=liyue_ai-428493&amp;lang=zh">火焰女剑客对决冰系对手</a></b><br><sub>Seedance 2.5 · @liyue_ai · 🔖 299</sub><br>巨大铜环与铁链之间的仙侠对决：周身火焰的女剑客与使冰刃的对手过招，直到对方倒地。用来展示作者开源的 Seedance 2.5 打斗提示词 Skill。</td><td width="33%" valign="top"><a href="https://x.com/tokyo_Valentine/status/2116732578850078750"><img src="https://pbs.twimg.com/amplify_video_thumb/2116730305033928704/img/yQmpXJb5WohfYzLe.jpg" alt="纽约沦陷之日，士兵化身装甲巨兵" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tokyo_valentine-078750&amp;lang=zh">纽约沦陷之日，士兵化身装甲巨兵</a></b><br><sub>Seedance 2.5 · @tokyo_Valentine · 🔖 144</sub><br>曼哈顿天际线浓烟滚滚、高楼起火，一名士兵随后变成身披黑白装甲、胸口泛红光的巨型战士。30 秒短片用 Seedance 2.5 生成，提示词在回复里。</td>
</tr>
</table>

[动作与特效 全部 25 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=seedance&c=action&lang=zh)

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/john_my07/status/2071977017474789557"><img src="https://pbs.twimg.com/amplify_video_thumb/2071976939594588160/img/2K5hzLPmb0GnDMoo.jpg" alt="千禧年 DV 风的韩国街巷日常" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=john_my07-789557&amp;lang=zh">千禧年 DV 风的韩国街巷日常</a></b><br><sub>Seedance 2.0 · @john_my07 · 🔖 21k</sub><br>年轻女子走过有猫出没的小巷、晾衣服、冲着拍她的朋友笑，画面手持晃动、颜色发灰。作者在 OpenArt 上用 Seedance 2.0 生成，分段写的长提示词全部公开。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/DavidRunsAds/status/2127121737569784238"><img src="https://pbs.twimg.com/amplify_video_thumb/2127118683264655360/img/hHmPxHh1iBHY-zNE.jpg" alt="AI 口播主播：两款模型同题对比" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=davidrunsads-784238&amp;lang=zh">AI 口播主播：两款模型同题对比</a></b><br><sub>Seedance 2.5 · @DavidRunsAds · 🔖 1.6k</sub><br>竖屏自拍风格的女生对着镜头说话，同样的参考图和提示词分别交给 Seedance 2.5 和 Magi-2，再插帧到 60fps。作者认为 Magi 便宜 7 倍，但 Seedance 更自然鲜活。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/maxxmalist/status/2120604734981578776"><img src="https://pbs.twimg.com/amplify_video_thumb/2120604530756710400/img/dwzMdo9zF-dPBpgF.jpg" alt="同一口播提示词的双模型对比" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=maxxmalist-578776&amp;lang=zh">同一口播提示词的双模型对比</a></b><br><sub>Seedance 2.5 · @maxxmalist · 🔖 342</sub><br>一段对着镜头聊天的自然口播。作者用一份逐秒写细节的 JSON 提示词分别生成，Seedance 2.5 花了约 3.5 美元，Gemini Omni 1.2 约 1 美元；帖子里附了空白模板。</td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=umesh_ai-256487&amp;lang=zh">镜头、虹膜与光的连续片头</a></b><br><sub>Seedance 2.5 · @umesh_ai · 🔖 101</sub><br>ORIGIN、MATTER、LIGHT 等字样居中出现，背后的圆形从相机镜头过渡到虹膜，再化成一束光。这条 30 秒片头由 Runway 上的 Seedance 2.5 生成，提示词在帖串里。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/AmbitiousXU/status/1934534276953116942"><img src="https://pbs.twimg.com/amplify_video_thumb/1934533584511279104/img/t4i2Jkql0Nm6aWVt.jpg" alt="多分镜运镜写法对照演示" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ambitiousxu-116942&amp;lang=zh">多分镜运镜写法对照演示</a></b><br><sub>Seedance 3.0 · @AmbitiousXU · 🔖 308</sub><br>手袋、果汁瓶和折纸风人偶的图片，被即梦 3.0 做成五秒左右的多镜头短片，旁边直接写出对应的运镜描述。作者认为快速切分镜比一镜到底更有看头。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/aimikoda/status/2053053922332262547"><img src="https://pbs.twimg.com/amplify_video_thumb/2053052209110097922/img/hMyus08_fWHyO-g0.jpg" alt="彩色标注分镜驱动的边唱边跳表演" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aimikoda-262547&amp;lang=zh">彩色标注分镜驱动的边唱边跳表演</a></b><br><sub>Seedance 2.0 · @aimikoda · 🔖 2.1k</sub><br>绿发表演者在追光下边唱边跳，15 秒画面由 GPT Image 2 分镜板驱动、Seedance 2.0 生成。作者尝试用国际音标和面部动作编码来描述表演，两段提示词都在回复里。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/aimikoda/status/2076186225921175727"><img src="https://pbs.twimg.com/amplify_video_thumb/2076185339052310528/img/OPKcIP1lR0suX2MR.jpg" alt="分镜板指挥的绸带现代舞" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aimikoda-175727&amp;lang=zh">分镜板指挥的绸带现代舞</a></b><br><sub>Seedance 2.0 · @aimikoda · 🔖 508</sub><br>舞者在泼着橙色的暗色舞台上甩动长绸。角色用 Midjourney v8.2 预览版设计，分镜板由 GPT Image 2 绘制，Seedance 2.0 生成视频，风格参考和提示词都已公开。</td><td width="33%" valign="top"><a href="https://x.com/studio_yebisu/status/2135173872207204415"><img src="https://pbs.twimg.com/amplify_video_thumb/2135169858384113664/img/VbDA8BRqYIleFANW.jpg" alt="越播放越消失的“再生”少女 MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=studio_yebisu-204415&amp;lang=zh">越播放越消失的“再生”少女 MV</a></b><br><sub>Seedance 2.6 · @studio_yebisu · 🔖 168</sub><br>1 分 49 秒的动画 MV：主角是化身“再生”的少女，随着播放一点点消失。Claude Code 接到完全放手的指令，经 Nereo 调用 Seedance 2.6 Flash 和 OmniHuman 2.0，配上约 350 张 GPT Image 插画和 Suno 歌曲，最后用自写程序画出全部 6576 帧。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/nyxowithai/status/2134256693890486661"><img src="https://pbs.twimg.com/amplify_video_thumb/2134256587975909376/img/35SuRsdwxWv_Z9PC.jpg" alt="走秀途中外套秒换白色长裙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nyxowithai-486661&amp;lang=zh">走秀途中外套秒换白色长裙</a></b><br><sub>Seedance 2.6 · @nyxowithai · 🔖 26</sub><br>一名女子穿过舞台烟雾走来，两名伴舞顺势扯下她身上的藏青色军装风外套，露出白色挂脖长裙，身后大屏同步放出她的特写。整条 15 秒视频由 Seedance 2.6 生成，作者贴出了完整提示词。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/wtry1102/status/2070046624374788277"><img src="https://pbs.twimg.com/amplify_video_thumb/2070043983066365952/img/fgSTg9Hoy-VGMXEF.jpg" alt="Blender 假人预演变成社团室吉他手" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=wtry1102-788277&amp;lang=zh">Blender 假人预演变成社团室吉他手</a></b><br><sub>Seedance 2.0 · @wtry1102 · 🔖 1.2k</sub><br>上半部分是 Blender 里抱吉他的假人预演，下半部分是 Seedance 2.0 照着它的构图和运镜生成的社团室少女。作者第一次用 Blender，靠 MCP 跟 Claude 边聊边做，约一小时就搭好了。</td><td width="33%" valign="top"><a href="https://x.com/ozansihay/status/2085420070952649179"><img src="https://pbs.twimg.com/amplify_video_thumb/2085419634270851072/img/AG3fNuGcYtKaTg8F.jpg" alt="原始人恐龙演唱会：七个模型对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ozansihay-649179&amp;lang=zh">原始人恐龙演唱会：七个模型对比</a></b><br><sub>Seedance 2.5 · @ozansihay · 🔖 178</sub><br>用同一条土耳其语提示词，让 FLUX 3、Seedance 2.0 和 2.5、MiniMax H3、Kling 3.0、Gemini Omni Flash、Grok Imagine 1.5 依次生成一场纪录片质感的原始人演唱会，恐龙就在附近走动。原帖附完整提示词。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/alisaqqt/status/2020139210670567505"><img src="https://pbs.twimg.com/amplify_video_thumb/2020136023179857920/img/6vgosG-hedOUy8w_.jpg" alt="小镇一大家子随拉丁乐起舞" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=alisaqqt-567505&amp;lang=zh">小镇一大家子随拉丁乐起舞</a></b><br><sub>Seedance 2.0 · @alisaqqt · 🔖 120</sub><br>3D 动画风的小镇上，一大家子在彩旗下拥抱、跳舞。作者经 Atlas Cloud 用同一条拉丁音乐提示词跑了 Seedance 2.0、Veo 3.1、Vidu Q3 和 LTX2，认为只有 Seedance 踩上了节拍。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/aivideo/comments/1xlbsb6/i_had_a_dream_then_i_generated_it_the_backrooms/"><img src="https://external-preview.redd.it/b3Ixcjk2ZGd1MXpoMVB829uTMqccxNTBTixzfMrhfF8Hnns_0XN51mQh2ycJ.jpeg?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=008f111db1c3f6ef99513e35599bb8dc7dfa0c2f" alt="水上滑梯漂进无尽的后室走廊" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=iamifonly-1xlbsb6&amp;lang=zh">水上滑梯漂进无尽的后室走廊</a></b><br><sub>Seedance · u/IamIfOnly · ♥ 5.1k</sub><br>两个人坐着皮筏大笑，水道把他们从彩球走廊冲进黑暗拱洞，再冲进黄色办公走廊，像是筏头的运动相机拍的。作者说灵感来自一个梦。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/double_burger_2/status/2134253834126172298"><img src="https://pbs.twimg.com/amplify_video_thumb/2134253079801245696/img/MReA5nQ8jpqDyi4t.jpg" alt="彩墨炸开变成彩虹巨鱼" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=double_burger_2-172298&amp;lang=zh">彩墨炸开变成彩虹巨鱼</a></b><br><sub>Seedance 2.6 · @double_burger_2 · 🔖 4</sub><br>少年挥笔甩出红色与彩虹色颜料，最后在海边村庄上空化成一条巨鱼。同一张首帧和 30 秒提示词分别交给 Seedance 2.6（上）和 Kling 4.5（下）对比。</td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/leo_xiaolei/status/2079914885488533995"><img src="https://pbs.twimg.com/amplify_video_thumb/2079914704395288576/img/vTev1jwYUiM0cRCU.jpg" alt="卡通小胖子看炒菜当场崩溃" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leo_xiaolei-533995&amp;lang=zh">卡通小胖子看炒菜当场崩溃</a></b><br><sub>Seedance 2.0 · @leo_xiaolei · 🔖 2.6k</sub><br>卡通小角色坐在小板凳上往逼真的炒锅里倒调料，眼看白花花的一堆越积越高，当场大哭，最后两眼打叉、彻底傻了。用 Seedance 2 生成，提示词在评论区。</td><td width="33%" valign="top"><a href="https://x.com/techhalla/status/2096328694818127903"><img src="https://pbs.twimg.com/amplify_video_thumb/2096327077200891904/img/1UWpZ3k0xH6kfStd.jpg" alt="老夫妻被鲨鱼一路追上沙滩" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=techhalla-127903&amp;lang=zh">老夫妻被鲨鱼一路追上沙滩</a></b><br><sub>Seedance 2.5 · @techhalla · 🔖 340</sub><br>一段冷面喜剧：老夫妻划着小船躲鲨鱼，瘫倒在沙滩上，鲨鱼跟着冲上岸，随后两人在一台黄色机器人旁举起易拉罐。用 Seedance 2.5 生成，提示词在帖子下方。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/kloufrenx/status/2114507770661572685"><img src="https://pbs.twimg.com/amplify_video_thumb/2114507440444026880/img/3Y9GDZUb1LR9d-iY.jpg" alt="寻宝小狐狸：三个模型比笑点" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kloufrenx-572685&amp;lang=zh">寻宝小狐狸：三个模型比笑点</a></b><br><sub>Seedance 2.5 · @kloufrenx · 🔖 7</sub><br>动画小狐狸去抢金色宝藏结果翻车。同一段提示词分别交给 Seedance 2.0、Seedance 2.5 和 Kling 4.0，上下拼在一起比谁的喜剧节奏更好。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/88probs/status/2046507765544149001"><img src="https://pbs.twimg.com/amplify_video_thumb/2046503432345812992/img/cKtkzkR3eJwdw2jC.jpg" alt="面具动漫角色瘫坐在霓虹标语墙前" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=88probs-149001&amp;lang=zh">面具动漫角色瘫坐在霓虹标语墙前</a></b><br><sub>Seedance 2.0 · @88probs · 🔖 2</sub><br>戴麻布面具的动漫角色瘫坐在宝座上，四周发光标语自嘲“用 AI 就是坏人”。底图用 NovelAI 生成，标语用 Nano Banana Pro 添加；同一提示词跑了三个模型，Seedance 2.0 最贵但最听话。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.bilibili.com/video/BV1wNb16BEtX/"><img src="https://i1.hdslb.com/bfs/archive/516e010e77269b9df77d876ec4da703f1a4caf7b.jpg@640w.webp" alt="画条线让镜头飞进千年古画" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1wnb16betx&amp;lang=zh">画条线让镜头飞进千年古画</a></b><br><sub>Seedance 2.5 · @AIGC-菠萝 · 🔖 3.8k</sub><br>先让古画变成实景质感，再在图上描一条运镜路线，Seedance 2.5 照着线俯冲环绕，一个长镜头走进画里；视频里给出完整提示词和做法。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/Scenario_gg/status/2102365054389899695"><img src="https://pbs.twimg.com/amplify_video_thumb/2102364937355923456/img/6Zj_tkPWGn0K1EFh.jpg" alt="一段普通实拍换出多个机位" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=scenario_gg-899695&amp;lang=zh">一段普通实拍换出多个机位</a></b><br><sub>Seedance 2.5 · @Scenario_gg · 🔖 3.1k</sub><br>男子坐着敲电脑、吃东西的一段普通实拍，经 Seedance 2.5 重新生成出键盘视角、远景全貌和嘴部大特写，每个机位都和原片上下对照。帖子里附了提示词。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/ytjessie_/status/2076743980721873282"><img src="https://pbs.twimg.com/amplify_video_thumb/2076741405410828288/img/gDMwLFioHe4wKLAE.jpg" alt="停车场实拍变成楼顶挥旗" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ytjessie_-873282&amp;lang=zh">停车场实拍变成楼顶挥旗</a></b><br><sub>Seedance · @ytjessie_ · 🔖 776</sub><br>两个人在公司停车场拍的素材，被改成了站在摩天楼顶、脚下是整座城市的挥旗画面，并和原片上下对照。整个后期在 Claude Code 里完成，用的是 Pika 的 4K 特效技能，底层是 Seedance。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/HauntedAnime/status/2129352001272057924"><img src="https://pbs.twimg.com/amplify_video_thumb/2129351960071421952/img/ayJc8rWMkiHrh3Hn.jpg" alt="动漫熬魔药翻车，换模型续到30秒" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hauntedanime-057924&amp;lang=zh">动漫熬魔药翻车，换模型续到30秒</a></b><br><sub>Seedance 2.5 · @HauntedAnime · 🔖 174</sub><br>两个动漫女生熬魔药翻车：先用 Grok Imagine 做 15 秒，再把提示词写长，交给 Seedance 2.5 做到 30 秒。分屏能看到开头部分 Seedance 也重画了一遍，中间那栏是深度图。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
