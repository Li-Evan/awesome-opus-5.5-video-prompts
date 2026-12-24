# Vidu

[← 全部模型](../../README.zh-CN.md) · [English](../../models/vidu.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=vidu&lang=zh)

> 生数科技的模型。Q4 Preview 用最多 15 张参考图和 3 段参考音色，生成 3–16 秒有声视频，最高 4K。

| | |
|---|---|
| **最新版本** | Q4 Preview |
| **发布时间** | 2026-10-07 |
| **状态** | 预览 |
| **厂商** | 生数科技 |
| **哪里能用** | vidu.com / vidu.cn 和开放平台 API |
| **价格** | Q4 API $0.045/秒（540p）、$0.08（720p/1080p）、$0.32（4K） |
| **单条时长** | 3–16 秒 |
| **分辨率** | 540p 到 4K |
| **声音** | 对白、音效，最多 3 段参考音色 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

提示词指南由阿里云百炼发布，不是专为 Q4 写的。Q4 文生视频只见于 API 文档，产品页没列。开放权重的 Vidu S3（2026-12）是另一类实时数字人、实时改画面模型，许可不覆盖美国、欧盟、英国和韩国。

## Vidu 提示词怎么写

**公式**

```text
[主体]在[场景]里[做什么]，[环境]，[艺术风格或媒介]。
镜头：[推/拉/固定/航拍]，[景别]，[角度]。动态：[大动态/中等动态/小动态]。
参考生视频：[@reference_image_1] 用 [reference_audio_1] 的声音说："[台词]"。
```

**要这样写**

- 按“主体/场景、场景描述、环境描述、艺术风格”来写。
- 用“大动态”“中等动态”“小动态”控制运动幅度。
- 运镜和景别直接写：推、拉、固定、航拍、特写、低角度。
- 要控制运动方向就写大小变化，如公交车越来越大、身后的树越来越小。
- 关键风格换个说法，在开头和结尾各提一次。
- 参考生视频用标签指代素材：[@reference_image_1]、[reference_audio_1]。

**别这样写**

- 主体别太多、太散。
- 别用含糊的词和过于文艺的长句。
- 写实视频别套导演风格，这类词只适合动漫文生视频。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**按公式写，末尾用“小动态”控制幅度。**

```text
一位老钟表匠在堆满齿轮的小铺里给铜钟上发条，窗外下着雨，暖色写实胶片风格。镜头缓缓推近到他的手指，小动态。
```

**参考生视频写法：用标签指定人物和音色。**

```text
In a sunlit kitchen, [@reference_image_1] pours tea for [@reference_image_2], then uses [reference_audio_1] to say: "Sit down, it's still hot." Static medium shot, warm film look, small motion.
```

[官方提示指南 ↗](https://help.aliyun.com/zh/model-studio/vidu-video-generation-prompt-guide) · [Vidu ↗](https://www.vidu.com/vidu-q4)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 时尚摄影风格的雾中宇航员

先定摄影风格和两色调性，再写主体，最后写背景氛围。

```text
In an ultra-realistic fashion photography style featuring light blue and pale amber tones, an astronaut in a spacesuit walks through the fog. The background consists of enchanting white and golden lights, creating a minimalist still life and an impressive panoramic scene.
```

<details><summary>中文译文</summary>

```text
以超写实时尚摄影风格呈现浅蓝与淡琥珀色调：一位身穿宇航服的宇航员穿行于雾中。背景是迷人的白色与金色灯光，营造出极简静物感和令人惊叹的全景画面。
```

</details>

<sub>[Vidu MCP server](https://github.com/shengshu-ai/vidu-mcp/blob/3dac293c297f82997e28c571194e05f2235585a9/README.md?plain=1#L127) · [MIT](https://github.com/shengshu-ai/vidu-mcp/blob/3dac293c297f82997e28c571194e05f2235585a9/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 带明确参数的城市夜景请求

向 AI 代理提需求时，把画面描述和时长、画幅、运动幅度等参数一起写清楚。

```text
Generate a night cityscape video with the following parameters:
Prompt: Skyscraper lights twinkling under the night sky, with car lights forming streaks on the road
Model: viduq1
Style: general
Duration: 5 seconds
Aspect Ratio: 16:9
Resolution: 1080p
Movement Amplitude: middle
```

<details><summary>中文译文</summary>

```text
按以下参数生成一段城市夜景视频：
提示词：夜空下摩天大楼灯光闪烁，车灯在路面拉出光轨
模型：viduq1
风格：general
时长：5 秒
画幅：16:9
分辨率：1080p
运动幅度：middle
```

</details>

<sub>[Vidu MCP server](https://github.com/shengshu-ai/vidu-mcp/blob/3dac293c297f82997e28c571194e05f2235585a9/README.md?plain=1#L132-L139) · [MIT](https://github.com/shengshu-ai/vidu-mcp/blob/3dac293c297f82997e28c571194e05f2235585a9/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（24）

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1YgCwBiEad/"><img src="https://i0.hdslb.com/bfs/archive/68e04f2ffb3b5a0f937c6222b8d357603958ee05.jpg@640w.webp" alt="黑白神话：黑暗缠住星河的终战" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1ygcwbiead&amp;lang=zh">黑白神话：黑暗缠住星河的终战</a></b><br><sub>Vidu · @柔树特效 · 🔖 24k</sub><br>《十二神载》第十集，全程黑白辉光线条：噬灵把一片宇宙拖进黑暗，陨落的神明用自己的残躯设祭，召唤创世神降临。Midjourney 出分镜，PS 与 AE 修图，Vidu 生成，最后逐帧再修。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1Z2g56YELp/"><img src="https://i1.hdslb.com/bfs/archive/5b4cec525b265e0c311bcf377dd5e35bb2cb78ec.jpg@640w.webp" alt="地铁、敞篷车与华尔兹：五种运镜" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1z2g56yelp&amp;lang=zh">地铁、敞篷车与华尔兹：五种运镜</a></b><br><sub>Vidu · @Vidu-AI · 🔖 4k · <a href="https://www.bilibili.com/video/BV1Z2g56YELp/">提示词 ↗</a></sub><br>一节 Vidu 运镜提示词课：从镜头跟着奔跑女子同速横移，到固定机位拍出舞者的拖影，五种动静关系逐一演示，画面上直接写出提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/TomLikesRobots/status/2109770987319472311"><img src="https://pbs.twimg.com/amplify_video_thumb/2109769808153579520/img/laC2s9IygauX2DRw?format=webp&amp;name=small" alt="巨型步行机脚下的孩子和白色小兽" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tomlikesrobots-472311&amp;lang=zh">巨型步行机脚下的孩子和白色小兽</a></b><br><sub>Vidu Q4 · @TomLikesRobots · 🔖 16</sub><br>Vidu Q4 的上手测试：男孩和小女孩带着圆滚滚的白色小兽，走过雾蒙蒙的废土，头顶是生锈的巨型步行机。作者想要跳切却打错了一个词，对动画质量仍然很满意。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1o3VNz4EVd/"><img src="https://i1.hdslb.com/bfs/archive/8473565c68ca50d70cb20a6a63e3e99caa065a9a.jpg@640w.webp" alt="原创悬疑动画《观察者悖论》首集" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1o3vnz4evd&amp;lang=zh">原创悬疑动画《观察者悖论》首集</a></b><br><sub>Vidu · @柔树特效 · 🔖 17.5k</sub><br>原创动画系列的第一话，从纯白空间里的发问转到警察上门问话，配中日双语字幕，画面用 Vidu 生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/genel_ai/status/1972619362738852281"><img src="https://pbs.twimg.com/amplify_video_thumb/1972614091660578816/img/STAIw8AjzYiSgx3n?format=webp&amp;name=small" alt="油画笔触少女揉面做面包" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=genel_ai-852281&amp;lang=zh">油画笔触少女揉面做面包</a></b><br><sub>Vidu Q2 · @genel_ai · 🔖 566</sub><br>柔和笔触的少女揉面、捧起可颂，用 Vidu Q2 的 Cinematic 模式生成。作者说它保住了画面质感、动作也自然，试过 Wan 2.5、Hailuo 和 PixVerse 都做不到。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1syJtzREQb/"><img src="https://i1.hdslb.com/bfs/archive/2d47207e32ef7fe0111aa2d8736fca6734229bd8.jpg@640w.webp" alt="动画第一话：观察者与圆周率" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1syjtzreqb&amp;lang=zh">动画第一话：观察者与圆周率</a></b><br><sub>Vidu · @柔树特效 · 🔖 7.1k</sub><br>原创剧集《观察者悖论》开篇，约六分半。先做人物三视图，导入 Vidu 当主体参考逐镜生成，再用 AE 修补，音乐借助 DeepSeek 和 Suno。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/genel_ai/status/1971532122059128985"><img src="https://pbs.twimg.com/amplify_video_thumb/1971531685901873152/img/8v2YLTyHzoOTr6AZ?format=webp&amp;name=small" alt="速写风上班族女子的一天" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=genel_ai-128985&amp;lang=zh">速写风上班族女子的一天</a></b><br><sub>Vidu Q2 · @genel_ai · 🔖 440</sub><br>速写线稿风的女子伏案喝咖啡、起身走动、泡澡放松，用 Vidu Q2 的 Cinematic 模式动起来。作者认为这个模式最优先保住画风一致。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/seiiiiiiiiiiru/status/2017025846205435954"><img src="https://pbs.twimg.com/amplify_video_thumb/2017020726549811200/img/3ZQynfmbSdbZIdMW?format=webp&amp;name=small" alt="浮世绘风书法家的多角度运镜" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=seiiiiiiiiiiru-435954&amp;lang=zh">浮世绘风书法家的多角度运镜</a></b><br><sub>Vidu Q3 · @seiiiiiiiiiiru · 🔖 163</sub><br>穿和服的书法家俯身挥毫，画面从笔尖特写转到俯视全身和长卷。作者想说明 Vidu Q3 除了切镜头，还能靠换角度控制运镜。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1s8L165ETs/"><img src="https://i0.hdslb.com/bfs/archive/a0a7d5427eeeb07e5f8f8aae36a71b6368388ec5.jpg@640w.webp" alt="首尾帧做变焦、甩镜和升降拉远" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1s8l165ets&amp;lang=zh">首尾帧做变焦、甩镜和升降拉远</a></b><br><sub>Vidu · @Vidu-AI · 🔖 1.1k</sub><br>用 Vidu 首尾帧示范三种经典运镜：扭曲空间的希区柯克变焦、衔接两处场景的甩镜、把人物留在原处的升降拉远。画面有粉色汽车旅馆、白色海崖等。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV14SjR6LEXq/"><img src="https://i1.hdslb.com/bfs/archive/c5553eeff14a373143baa18df584d8cbf93f0f05.jpg@640w.webp" alt="黑色电影到青橙调的色彩配方" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv14sjr6lexq&amp;lang=zh">黑色电影到青橙调的色彩配方</a></b><br><sub>Vidu · @Vidu-AI · 🔖 972</sub><br>Vidu 的调色小课：黑色电影、洋红配青的霓虹、青橙对比、复古暖调四种风格，用示例镜头搭配关键词清单来讲。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1PHpX6EEy6/"><img src="https://i2.hdslb.com/bfs/archive/eb647779447fd9fb349da507c9342b997a19549d.jpg@640w.webp" alt="猪羊借钱炒地、一夜暴富又成空" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1phpx6eey6&amp;lang=zh">猪羊借钱炒地、一夜暴富又成空</a></b><br><sub>Vidu Q4 · @叫我聪明羊羊 · 🔖 300</sub><br>荒诞喜剧寓言：羊和猪靠一枚金币起家，借债买地盖出一座城，最后繁华散尽只剩空楼。约三分钟的动画用 Vidu Q4 Preview 制作。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1aR2FBBEgJ/"><img src="https://i2.hdslb.com/bfs/archive/1b7214f9351286c59e601407934a7b5458cb87c8.jpg@640w.webp" alt="自创小说改编的都市恋爱动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1ar2fbbegj&amp;lang=zh">自创小说改编的都市恋爱动画</a></b><br><sub>Seedance · @梦核小白 · 🔖 3.4k</sub><br>作者花一个月把原创小说拍成动画：用优动漫和即梦出关键帧，交给即梦 3.0、Sora 2、Vidu Q2 生成，场景用 UE5 搭建，配音用 MiniMax。</td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ryo05m/status/2018293345072849188"><img src="https://pbs.twimg.com/amplify_video_thumb/2018293275103580161/img/dt3MrnPMDb1dObwQ?format=webp&amp;name=small" alt="白发少女在粉彩钟楼城跑酷" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ryo05m-849188&amp;lang=zh">白发少女在粉彩钟楼城跑酷</a></b><br><sub>Vidu Q3 · @ryo05m · 🔖 496</sub><br>穿卫衣的动漫少女飞奔过屋顶，沿彩虹掠过钟楼，又钻进拼花小巷。作者用 Vidu Q3 测试激烈跑酷，画风几乎没崩，台词和音效也一并生成。</td><td width="50%" valign="top"><a href="https://x.com/moriguvi08/status/2056125097141027213"><img src="https://pbs.twimg.com/amplify_video_thumb/2056125004820238336/img/0hP97qJTkbkqCz1K?format=webp&amp;name=small" alt="异兽洞窟里挥刀爆发的少女" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=moriguvi08-027213&amp;lang=zh">异兽洞窟里挥刀爆发的少女</a></b><br><sub>Vidu Q3 · @moriguvi08 · 🔖 111</sub><br>浅色长发的少女扛着刀蹲在满是眼睛的怪物堆里，随后出手横扫。蓝色水晶洞窟配原创歌曲，用 Vidu Q3 制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/madpencil_/status/2017673375586652395"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2017673317856251904/pu/img/GRg4fvvcTVpW1bTn?format=webp&amp;name=small" alt="厚涂精灵少女在火环与粉色天空下激战" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=madpencil_-652395&amp;lang=zh">厚涂精灵少女在火环与粉色天空下激战</a></b><br><sub>Vidu Q3 · @madpencil_ · 🔖 94</sub><br>厚涂质感的动漫打戏：火环缠身的精灵少女，接着是粉色天幕下的刀剑交锋。用 Vidu Q3 图生视频，作者认为角色一致性可以交给图像编辑模型。</td><td width="50%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1ifsR6mE7i/"><img src="https://i2.hdslb.com/bfs/archive/13b600dc6cb4dd1593ee976e27a54e1c0df346d3.jpg@640w.webp" alt="小绵羊带你认识七宗罪" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1ifsr6me7i&amp;lang=zh">小绵羊带你认识七宗罪</a></b><br><sub>Vidu Q4 · @叫我聪明羊羊 · 🔖 1.5k</sub><br>一只毛茸茸的小羊用信息卡片、房间小剧场和奇幻大字标题讲解七宗罪，用 Vidu Q4 制作。</td><td width="50%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV13pbfzCEix/"><img src="https://i2.hdslb.com/bfs/archive/bae0c672daba749f6831b35de6cf4d7bd9546b43.jpg@640w.webp" alt="黑白神战：暗神得胜永夜降临" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv13pbfzceix&amp;lang=zh">黑白神战：暗神得胜永夜降临</a></b><br><sub>Vidu · @柔树特效 · 🔖 13.4k</sub><br>《十二神载》第三集 MV：善神与暗神的漫长争斗以暗神胜出收场，这方宇宙从此改叫永夜。分镜用 Midjourney 画，经 PS、AE 修整后交给 Vidu。</td><td width="50%" valign="top"><a href="https://x.com/musicTube135/status/2061100349155635351"><img src="https://pbs.twimg.com/amplify_video_thumb/2061079893010702336/img/ZkQFuol0E1ul2yBL?format=webp&amp;name=small" alt="黑白红动漫 MV：花、眼与碎片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=musictube135-635351&amp;lang=zh">黑白红动漫 MV：花、眼与碎片</a></b><br><sub>Vidu · @musicTube135 · 🔖 96</sub><br>一支 50 秒左右的黑白红 MV，在红心白花、竖瞳红眼和碎片中旋转的少女之间来回切换。作者只用了 Vidu 的分镜网格功能。</td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/seiiiiiiiiiiru/status/2018796066490233174"><img src="https://pbs.twimg.com/amplify_video_thumb/2018794633523073024/img/LPD2uPiBa5S1XoOM?format=webp&amp;name=small" alt="首尾帧串起的迷幻插画循环" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=seiiiiiiiiiiru-233174&amp;lang=zh">首尾帧串起的迷幻插画循环</a></b><br><sub>Vidu Q3 · @seiiiiiiiiiiru · 🔖 34</sub><br>从棋盘格长廊到旋涡天空里张口咆哮的白色巨龙，密密麻麻的插画梦境一幕接一幕融化变形、首尾相接。作者用 Vidu Q3 指定尾帧，把片段串成循环。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1Dit36sETc/"><img src="https://i0.hdslb.com/bfs/archive/a5de272b5a60d498dcb695f4042111acb1bb218b.jpg@640w.webp" alt="中式色卡：雪宫、荷叶与蓝夜" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1dit36setc&amp;lang=zh">中式色卡：雪宫、荷叶与蓝夜</a></b><br><sub>Vidu · @Vidu-AI · 🔖 1.7k · <a href="https://www.bilibili.com/video/BV1Dit36sETc/">提示词 ↗</a></sub><br>把九组传统中式配色各拍成一个 Vidu 镜头：宫墙落雪、仰拍荷叶、大漠驼队、雪夜宫城等，画面上附提示词。</td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/nbykos/status/2015904328234770440"><img src="https://pbs.twimg.com/media/G_mZ7saaoAAJv9E?format=webp&amp;name=small" alt="白发双马尾少女的 2.5D 动画试片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nbykos-770440&amp;lang=zh">白发双马尾少女的 2.5D 动画试片</a></b><br><sub>Vidu · @nbykos · 🔖 8.4k</sub><br>白发双马尾少女在摆满老式电脑的昏暗办公室里趴着、坐着、敲键盘，平涂角色配上偏立体的房间。角色用 niji 7 和 Nano Banana Pro 设计，镜头用 Vidu 的参考生视频功能做，音乐来自 Suno。</td><td width="50%" valign="top"><a href="https://x.com/Korgamiai/status/2130327419005411729"><img src="https://pbs.twimg.com/amplify_video_thumb/2130326120276938752/img/LGhi2mW-Yruyavo9?format=webp&amp;name=small" alt="银发动画枪手举枪对镜头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=korgamiai-411729&amp;lang=zh">银发动画枪手举枪对镜头</a></b><br><sub>Vidu Q4 · @Korgamiai · 🔖 9 · <a href="https://x.com/Korgamiai/status/2130327519735795845">提示词 ↗</a></sub><br>头戴骷髅面具的银发角色举枪对准镜头、结尾开了枪，用来对比 Vidu Q4 Preview 的 2K 与 720p。提示词在置顶评论里；作者抱怨枪没打响，说的是帖子里另一条成片。</td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/aiehon_aya/status/2018208718467613117"><img src="https://pbs.twimg.com/amplify_video_thumb/2018207031115792384/img/fmqN6TztBlZ5c_V1?format=webp&amp;name=small" alt="两个女生为一只鸡腿筷子大战" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aiehon_aya-613117&amp;lang=zh">两个女生为一只鸡腿筷子大战</a></b><br><sub>Vidu Q3 · @aiehon_aya · 🔖 1.2k</sub><br>两个动漫女生筷子交锋、火花四溅，最后盯着盘里仅剩的一只鸡腿。作者用 Vidu Q3 生成这条 16 秒多镜头小短剧，自带音效，花了约 289 日元，不到五分钟。</td><td width="50%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV12Qnm6vEHi/"><img src="https://i2.hdslb.com/bfs/archive/c7b4779a98fc561ec03bfc3b22570e9e752a08fb.jpg@640w.webp" alt="给现成镜头加上光影雾风雨" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv12qnm6vehi&amp;lang=zh">给现成镜头加上光影雾风雨</a></b><br><sub>Vidu Q4 · @Vidu-AI · 🔖 1.6k · <a href="https://www.bilibili.com/video/BV12Qnm6vEHi/">提示词 ↗</a></sub><br>用 Vidu Q4 给现成镜头做五组前后对比，每组只添一种氛围：阳台洒上夕阳、宫墙拉出长影、帆船陷进浓雾、原野起风、窗上落雨，画面上附修改指令。</td><td width="50%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
