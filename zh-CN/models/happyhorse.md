# HappyHorse（HappyHorse）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/happyhorse.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=happyhorse&lang=zh)

> 能用文字、首帧图或最多 9 张参考图生成 3 到 15 秒的有声视频，改视频还得用 1.0 版。阿里云文档现在优先推荐更新的 HappyWan。

| | |
|---|---|
| **最新版本** | 1.1 |
| **发布时间** | 2026-06-16 |
| **状态** | 可用 |
| **厂商** | 阿里巴巴 |
| **哪里能用** | 阿里云百炼 API，或 happyhorse.com 网页版 |
| **价格** | 百炼北京地域按秒计费：480p 0.45 元，720p 0.9 元，1080p 1.2 元 |
| **单条时长** | 3–15 秒 |
| **分辨率** | 480p / 720p / 1080p，24 帧 |
| **声音** | 和画面一起生成 |
| **输入方式** | 纯文字, 图生视频, 多参考素材, 视频输入与编辑 |

改视频用的是 1.0 模型：输入 3–60 秒，输出 3–15 秒。happyhorse.com 会弹出升级提示，引导去 HappyWan。

## HappyHorse 提示词怎么写

**公式**

```text
[主体] 在 [地点] [做什么]，[时间或光线]。
镜头：[景别]，[一个运镜动作]。
[谁] 说：“[台词]”
声音：[环境声和音效]。
参考图写法：[Image 1] 里的[人] 在 [Image 2] 的[场景]里[动作]。
```

**要这样写**

- 参考图按上传顺序写成 [Image 1]、[Image 2]，并写明图里是什么，比如“[Image 1] 中穿红裙子的女人”。
- 画幅、分辨率和时长在接口参数里设，别只写在提示词里。
- 参考图要清楚，短边至少 400 像素，最好 720p 以上。
- 图生视频只写接下来发生什么，画幅跟着首帧走。
- 默认带“Happy Horse”水印，不想要就把 watermark 设为 false。
- 台词加引号，写明是谁说的（通用经验）。

**别这样写**

- 别写太长：中文超过 2500 字的部分会被直接截掉。
- 别拿小图、糊图或压缩得很厉害的图当参考。
- 别指望一次生成超过 15 秒。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**台词加引号、写清谁说，声音放在最后一句。**

```text
A night-market noodle stall, steam rising under a string of bare bulbs. The cook ladles broth into a bowl, slides it across the counter to a tired office worker and says, "Same as yesterday?" Medium shot, slow push-in. Sizzling wok, chatter, scooters passing.
```

**三张参考图各管一样：人、物、场景。**

```text
[Image 1] 中穿绿色开衫的女人，把 [Image 2] 里的台灯放到 [Image 3] 的书桌上，拧亮开关，暖光照亮桌面。中景，镜头缓慢推近。开关“咔嗒”一声，窗外有雨声。
```

[HappyHorse ↗](https://www.happyhorse.com)

## 社区案例（11）

### 🎬 叙事短片与电影感

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1UUGE6vExp/"><img src="https://i0.hdslb.com/bfs/archive/ba1358eca582c9a59ed5d2f2a4d2bf6b7d66f6a6.jpg@640w.webp" alt="父子逃离诡异海面的动画剧集" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1uuge6vexp&amp;lang=zh">父子逃离诡异海面的动画剧集</a></b><br><sub>HappyHorse · @枺枺布布 · 🔖 1.6k</sub><br>原创厚涂动画剧集第一集，设定在 2050 年：海风停了、仪器失灵，父亲带着儿子赶回码头接妈妈。用 HappyHorse 制作。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv12vby6cekb&amp;lang=zh">快乐小马演示七种高阶运镜</a></b><br><sub>HappyHorse 1.1 · @AIGC作业本NO1 · 🔖 649</sub><br>逐个讲太空穿越、英雄环绕、摇臂揭示、FPV 俯冲等七种运镜，展示对应提示词，以及在 HappyHorse 里上传角色参考图的做法。</td><td width="33%" valign="top"><a href="https://x.com/AIwithJessica/status/2079355561599226113"><img src="https://pbs.twimg.com/amplify_video_thumb/2079355458398396416/img/IDVISZwvZ3Ujbq9c.jpg" alt="石像苏醒抢球，踢出一场神话大战" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aiwithjessica-226113&amp;lang=zh">石像苏醒抢球，踢出一场神话大战</a></b><br><sub>HappyHorse 1.1 · @AIwithJessica · 🔖 90</sub><br>沉睡的石像活过来抢球，球飞过山峦和海滨城市，球场比赛变成一场神话对决。静帧用 VivaReel 的图像模型生成，再用 HappyHorse 1.1 做动态，流程和提示词在评论区。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Just_sharon7/status/2049377314664816844"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2049377271753113601/pu/img/bwdx736S8lQ_zOWm.jpg" alt="蚂蚁排成爱心，答谢喂糖的小女孩" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=just_sharon7-816844&amp;lang=zh">蚂蚁排成爱心，答谢喂糖的小女孩</a></b><br><sub>HappyHorse 1.0 · @Just_sharon7 · 🔖 1</sub><br>微距小故事：蚂蚁发现糖果，叫来整队蚁群搬运；旁边的小女孩又放下一颗，蚂蚁们排成爱心道谢。用 HIX AI 上的 HappyHorse 1.0 生成，帖子里有逐镜头提示词。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Stonic_AI/status/2071462018599862334"><img src="https://pbs.twimg.com/amplify_video_thumb/2071461251335757824/img/gvJ_dF1Va4PjE69e.jpg" alt="旋转木马脱缰而出，化身飞龙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=stonic_ai-862334&amp;lang=zh">旋转木马脱缰而出，化身飞龙</a></b><br><sub>HappyHorse · @Stonic_AI · 🔖 14</sub><br>旋转木马上的木马跳下转台，在雷电里奔跑，化身飞龙和带翼神马。这是在 Pollo AI 上用 HappyHorse 做的挑战赛作品，分镜图只用来定镜头顺序，帖子里有按秒分段的提示词。</td><td width="33%" valign="top"><a href="https://x.com/liluocheng13/status/2099025919335874938"><img src="https://pbs.twimg.com/amplify_video_thumb/2099025799508860928/img/4M5fJkRBsKbZxZpY.jpg" alt="红衣女侠踏水飞掠喀斯特河谷" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=liluocheng13-874938&amp;lang=zh">红衣女侠踏水飞掠喀斯特河谷</a></b><br><sub>HappyHorse 1.0 · @liluocheng13 · 🔖 9</sub><br>红白古装女侠在喀斯特群峰和瀑布之间贴着水面飞掠，花瓣飘落。作者称后来拿同一段纯文字提示词在 Seedance、可灵和万相上重跑，都不如当初 HappyHorse 1.0 这版；提示词全文在帖里。</td><td width="33%"></td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Just_sharon7/status/2085703762933436632"><img src="https://pbs.twimg.com/amplify_video_thumb/2085703289014820864/img/-bUctPJ8i6LxLi_P.jpg" alt="旧手机质感：海边车站等车自拍" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=just_sharon7-436632&amp;lang=zh">旧手机质感：海边车站等车自拍</a></b><br><sub>HappyHorse 1.1 · @Just_sharon7 · 🔖 29</sub><br>阳光下的海边公交站，年轻女子看了看时刻表，切到自拍对着镜头说韩语。HappyHorse 1.1 只拿一张参考图锁脸，帖内长提示词要求做出老款 iPhone 手持拍摄的感觉。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1yFRvBrEtS/"><img src="https://i2.hdslb.com/bfs/archive/0b4686e317256755b09a683dc5bc239b794b523c.jpg@640w.webp" alt="狐狸军师出主意句句损人" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1yfrvbrets&amp;lang=zh">狐狸军师出主意句句损人</a></b><br><sub>HappyHorse · @小鸟游呆毛 · 🔖 3.4k</sub><br>101 秒老国剧风喜剧：穿长袍、长着狐狸脑袋的军师给百姓和诸公支招，回回话里带刺。用 HappyHorse 制作。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1mEdgBjE1J/"><img src="https://i1.hdslb.com/bfs/archive/65ab8fe8f01694561af72e24bd5bdc975abe539e.jpg@640w.webp" alt="网络冷笑话演成港片味小剧场" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1medgbje1j&amp;lang=zh">网络冷笑话演成港片味小剧场</a></b><br><sub>HappyHorse · @火花狐狸 · 🔖 2.3k</sub><br>85 秒合集，用 HappyHorse 把网上的无厘头段子演成九十年代港片：赛马场斗嘴、捧着仓鼠痛哭的女人、一惊一乍的墨镜大叔。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1Ek9eBcEvG/"><img src="https://i1.hdslb.com/bfs/archive/c1fdbfdc1127614649baad13e2fcacfb15c9d3ae.jpg@640w.webp" alt="帐中军师神回复让主公无语" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1ek9ebcevg&amp;lang=zh">帐中军师神回复让主公无语</a></b><br><sub>HappyHorse · @泰裤辣C总 · 🔖 703</sub><br>44 秒老剧风小品（HappyHorse）：披甲的将领拿住豪宅之类的愿望请教帐中军师，换来一本正经的神回复。</td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/umesh_ai/status/2081765644064985375"><img src="https://pbs.twimg.com/amplify_video_thumb/2081763647085559808/img/GdjwVUH0UwMlkovK.jpg" alt="情景剧换掉三个角色和整个布景" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=umesh_ai-985375&amp;lang=zh">情景剧换掉三个角色和整个布景</a></b><br><sub>HappyHorse · @umesh_ai · 🔖 17</sub><br>视频改视频实测：一段情景剧原片，加三张角色参考图、一张场景图和一段文字。HappyHorse 换掉三个人和整个房间，目标是保留原片的动作和节奏，上下对照可看效果。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
