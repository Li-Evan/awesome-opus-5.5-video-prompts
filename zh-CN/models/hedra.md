# Hedra

[← 全部模型](../../README.zh-CN.md) · [English](../../models/hedra.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=hedra&lang=zh)

> Hedra 现在的数字人模型：给一张起始图、一段音频和一小段提示词，图里的人就跟着音频说话或唱歌；画面里有好几个人时，可以一人一段音频。

| | |
|---|---|
| **最新版本** | Avatar |
| **发布时间** | 2026-02-13 |
| **状态** | 可用 |
| **厂商** | Hedra |
| **哪里能用** | Hedra 开发者 API（模型 ID：hedra-avatar） |
| **价格** | 按秒收费：540p 0.025 美元，720p 0.05 美元，1080p 0.0625 美元 |
| **单条时长** | 跟音频一样长，最长 10 分钟 |
| **分辨率** | 540p、720p 或 1080p；画幅可选 1:1、4:3、3:4、16:9、9:16、9:21、21:9 |
| **声音** | 音频必须自己给；最多 4 段，一个说话人一段 |
| **输入方式** | 图生视频、多参考素材 |

Hedra 在 2026 年 2 月 13 日宣布开放 Avatar API，当时最长 5 分钟，现在是 10 分钟。Character-3（2025 年 3 月发布）被官方标为弃用，新接入的请改用 Avatar。Hedra 现在主要做帮别人调校和运行模型的生意：2026 年 12 月删掉了数字人的使用文档，模型介绍页也下线了，不过 API 的模型清单里还有 Avatar。

## Hedra 提示词怎么写

**公式**

```text
[图里的谁]正在对[镜头 / 另一个人][说话 / 唱歌]，神情[什么情绪]。
[表情和小动作，或哪里保持不动]。
[景别]；背景照原图。
```

**要这样写**

- 起始图用清晰、光线均匀的正脸，嘴和眼睛别被挡住。
- 音频要干净、语速平稳；有杂音或爆音，口型就对不准。
- 视频长度跟着音频走；只有想裁短或用静音补长时才填 duration_ms。
- 提示词用来管表演：谁在说、什么语气、什么手势、哪些东西不许动。
- 画面里有几个人时，用 bounding_box_target 点出谁在说；对话就每人一段音频、一个坐标点，顺序对上。
- 长视频开跑前，先拿一小段音频试效果。

**别这样写**

- 一条视频里切镜头、换场景；它是从你那张图开始的一个连续镜头。
- 起始图用大侧脸、重阴影或重滤镜。
- 拿它拍复杂的电影场面；它适合对着镜头说话、唱歌。

[官方提示指南 ↗](https://github.com/hedra-labs/docs/blob/5c87e65f5ea58aca2ad70231ef0598d96a71736f/pages/app/content-creation/create-avatar-video.mdx) · [Hedra ↗](https://www.hedra.com)

## 社区案例（8）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=fcHphMPnUyk"><img src="https://i.ytimg.com/vi/fcHphMPnUyk/hqdefault.jpg" alt="易拉罐收藏 App 的 3D 卡通广告" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-fchphmpnuyk&amp;lang=zh">易拉罐收藏 App 的 3D 卡通广告</a></b><br><sub>Hedra Character-3 · @TADApix Ai Studio</sub><br>坐在易拉罐上的探险家老爷爷在澳洲内陆推销虚构的收藏 App CanGuru，穿插手机界面、换罐摊位和嘉年华帐篷。作者说角色和背景用 ChatGPT 4o 画，Hedra AI Studio 做动画，少数插入镜头用 Kling；AI 生成加剪辑约三个半小时，App 界面动效另由动效师制作。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=lLO-SnShB_w"><img src="https://i.ytimg.com/vi/lLO-SnShB_w/maxresdefault.jpg" alt="黑白审讯悬疑短片《Missing》" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-llo-snshb_w&amp;lang=zh">黑白审讯悬疑短片《Missing》</a></b><br><sub>Hedra · @Pasha Kontur</sub><br>竖屏黑白悬疑片里，男人在台灯下隔桌审问年轻女子，中间插进森林、起火的房子和分集标题卡。作者说角色和场景用 Midjourney，画面和动效用 Sora 与 Runway，配音音效用 ElevenLabs，开口说话的镜头用 Hedra Character。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/CoffeeVectors/status/1898184797450596523"><img src="https://pbs.twimg.com/amplify_video_thumb/1898184725807706112/img/TK5VWPiCrRlF3Y_F?format=webp&amp;name=small" alt="酒馆白胡子冒险者开口招呼观众" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=coffeevectors-596523&amp;lang=zh">酒馆白胡子冒险者开口招呼观众</a></b><br><sub>Hedra Character-3 · @CoffeeVectors · 🔖 12</sub><br>白胡子光头冒险者端着酒杯、守着一盘热菜，对着镜头边说边比划。Hedra Character-3 用一张图加一段音频生成，缩放、配乐、字幕和两段拼接都在后期完成。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=pabloprompt-959058&amp;lang=zh">书房里夹着雪茄侃侃而谈的长者</a></b><br><sub>Hedra Character-3 · @pabloprompt · 🔖 1</sub><br>穿深色西装的长者在木质书房里夹着雪茄，边说边比划。作者用它展示 Hedra Character-3 的英语效果，另外还发了西班牙语版本。</td><td width="33%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=ZAoaVShH7PE"><img src="https://i.ytimg.com/vi/ZAoaVShH7PE/maxresdefault.jpg" alt="《平家物语》开篇唱成重金属" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-zaoavshh7pe&amp;lang=zh">《平家物语》开篇唱成重金属</a></b><br><sub>Hedra · @AI歌絵巻</sub><br>长发主唱在蓝光舞台上高唱《平家物语》开篇，穿插鼓和吉他特写、骑马的武士、月下僧人和船上武将。作者说图片用 Midjourney 和 PicLumen，视频用 Hedra 和 Hailuo AI，歌曲用 TopMediai。</td><td width="33%" valign="top"><a href="https://x.com/TomLikesRobots/status/1898009257598980587"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1898008013157371904/pu/img/0kLwnMCOEgc5y_ey?format=webp&amp;name=small" alt="一张 Midjourney 图对口型唱 Suno 歌" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tomlikesrobots-980587&amp;lang=zh">一张 Midjourney 图对口型唱 Suno 歌</a></b><br><sub>Hedra Character-3 · @TomLikesRobots · 🔖 557</sub><br>蓝色灯光的大厅里，白衣女子跟着歌曲开口演唱。作者第一次试用 Hedra Character-3，只给了一张 Midjourney 图和一首 Suno 歌。</td><td width="33%" valign="top"><a href="https://x.com/CoffeeVectors/status/1898564461402673302"><img src="https://pbs.twimg.com/amplify_video_thumb/1898564344868188160/img/RofUW03XT_qKSEq9?format=webp&amp;name=small" alt="抱吉他的女歌手，远近景切换弹唱" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=coffeevectors-673302&amp;lang=zh">抱吉他的女歌手，远近景切换弹唱</a></b><br><sub>Hedra Character-3 · @CoffeeVectors · 🔖 104</sub><br>金发女子在蓝粉色光线里抱着木吉他弹唱，中间穿插脸部特写。演唱画面由 Hedra Character-3 根据 Magnific 参考图和一首 Suno 歌生成，推拉、调色和颗粒是后期加的。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kudoaistudio-108340&amp;lang=zh">聚光灯下的复古爵士女歌手</a></b><br><sub>Hedra Character-3 · @KUDOAISTUDIO · 🔖 21</sub><br>戴珍珠的爵士女歌手对着复古话筒演唱，景别和聚光灯不断变化。用 Hedra Character-3 制作，音乐来自 Udio，是一部未完成作品的片段。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
