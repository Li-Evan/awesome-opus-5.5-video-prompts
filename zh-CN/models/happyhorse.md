# HappyHorse

[← 全部模型](../../README.zh-CN.md) · [English](../../models/happyhorse.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=happyhorse&lang=zh)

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
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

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

本站按官方写法写的语法示例，效果因次而异。

**台词加引号、写清谁说，声音放在最后一句。**

```text
A night-market noodle stall, steam rising under a string of bare bulbs. The cook ladles broth into a bowl, slides it across the counter to a tired office worker and says, "Same as yesterday?" Medium shot, slow push-in. Sizzling wok, chatter, scooters passing.
```

**三张参考图各管一样：人、物、场景。**

```text
[Image 1] 中穿绿色开衫的女人，把 [Image 2] 里的台灯放到 [Image 3] 的书桌上，拧亮开关，暖光照亮桌面。中景，镜头缓慢推近。开关“咔嗒”一声，窗外有雨声。
```

[HappyHorse ↗](https://www.happyhorse.com)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 天台上打招呼的樱色少女

HappyHorse 公式：场景、主体、动作、带声线标签的台词、声音，最后写哪些不能变。

```text
昼休みの学校の屋上、青空と白い雲、風が心地よい。
桜色のロングヘアの少女がフェンスに寄りかかり、こちらを見て笑っている。

少女が手を振り、カメラがゆっくり寄る。
[少女、ネイティブな日本語、明るく元気な若い女性声、嬉しそう] 言う：
「ねえ！来てくれたんだ！」

背景に風の音、遠くで校庭のざわめき、明るいピアノの BGM。
映画級質感、キャラの顔・髪・制服が変わらない。
```

<sub>[Alibaba Cloud Model Studio skills](https://github.com/modelstudioai/skills/blob/4945a1b823a33f47615b18abcd87e9d7f8623389/skills/happyhorse-prompt-studio/SKILL.md?plain=1#L412) · [Apache-2.0](https://github.com/modelstudioai/skills/blob/4945a1b823a33f47615b18abcd87e9d7f8623389/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（16）

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=manualdeia-189432&amp;lang=zh">90 年代日漫风少年决战机械巨兽</a></b><br><sub>HappyHorse 1.1 · @manualdeia · 🔖 1</sub><br>四段 15 秒的戏：少年提着自制长矛走过废墟海岸、淹水地铁和天台，最后冲向巨型机器。先用 GPT Image 2.6 出角色设定图和各场首帧，再交给 Happy Horse 1.1 按参考生成，配套长文讲了全过程。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1UUGE6vExp/"><img src="https://i0.hdslb.com/bfs/archive/ba1358eca582c9a59ed5d2f2a4d2bf6b7d66f6a6.jpg@640w.webp" alt="父子逃离诡异海面的动画剧集" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1uuge6vexp&amp;lang=zh">父子逃离诡异海面的动画剧集</a></b><br><sub>HappyHorse · @枺枺布布 · 🔖 1.6k</sub><br>原创厚涂动画剧集第一集，设定在 2050 年：海风停了、仪器失灵，父亲带着儿子赶回码头接妈妈。用 HappyHorse 制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/GilangR90760584/status/2090475030379725022"><img src="https://pbs.twimg.com/amplify_video_thumb/2090470851879882752/img/wrFw9Kln3s0K70QX?format=webp&amp;name=small" alt="《最后一幅画》金色油画感爱情短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gilangr90760584-725022&amp;lang=zh">《最后一幅画》金色油画感爱情短片</a></b><br><sub>HappyHorse 1.1 · @GilangR90760584 · ♥ 13</sub><br>用 HappyHorse 做的两分多钟短片：一个女人够不到太阳，就把阳光下的世界画下来。全片靠暖色逆光特写、林间场景和字幕台词推进。</td><td width="50%" valign="top"><a href="https://x.com/AIwithJessica/status/2079355561599226113"><img src="https://pbs.twimg.com/amplify_video_thumb/2079355458398396416/img/IDVISZwvZ3Ujbq9c?format=webp&amp;name=small" alt="石像苏醒抢球，踢出一场神话大战" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aiwithjessica-226113&amp;lang=zh">石像苏醒抢球，踢出一场神话大战</a></b><br><sub>HappyHorse 1.1 · @AIwithJessica · 🔖 90 · <a href="https://x.com/AIwithJessica/status/2079355843083133009">提示词 ↗</a></sub><br>沉睡的石像活过来抢球，球飞过山峦和海滨城市，球场比赛变成一场神话对决。静帧用 VivaReel 的图像模型生成，再用 HappyHorse 1.1 做动态，流程和提示词在评论区。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=Bma1loFFlAE"><img src="https://i.ytimg.com/vi/Bma1loFFlAE/maxresdefault.jpg" alt="草原老牧马人与难驯野马" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-bma1lofflae&amp;lang=zh">草原老牧马人与难驯野马</a></b><br><sub>HappyHorse 1.1 · @GHOST ENGINE FILMS</sub><br>背景是十九世纪欧亚草原的一分钟历史短片，讲一位年迈牧马人和一匹驯不服的公马。用 Happy Horse 1.1 生成，作者着重呈现飘动的鬃毛、沙尘和衣料。</td><td width="50%" valign="top"><p align="center"><a href="https://www.bilibili.com/video/BV12VbY6CEkb/"><img src="https://i1.hdslb.com/bfs/archive/873d0325bfe703bd85baed5d3479a772d21e5e34.jpg@640w.webp" alt="快乐小马演示七种高阶运镜" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv12vby6cekb&amp;lang=zh">快乐小马演示七种高阶运镜</a></b><br><sub>HappyHorse 1.1 · @AIGC作业本NO1 · 🔖 649 · <a href="https://www.bilibili.com/video/BV12VbY6CEkb/">提示词 ↗</a></sub><br>逐个讲太空穿越、英雄环绕、摇臂揭示、FPV 俯冲等七种运镜，展示对应提示词，以及在 HappyHorse 里上传角色参考图的做法。</td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=4pKFjO1cjVY"><img src="https://i.ytimg.com/vi/4pKFjO1cjVY/maxresdefault.jpg" alt="快递员一路狂奔穿越五种电影世界" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-4pkfjo1cjvy&amp;lang=zh">快递员一路狂奔穿越五种电影世界</a></b><br><sub>HappyHorse 1.1 · @Douglas Clemens</sub><br>15 秒追逐里，穿红色外套的快递员和发光信封始终不变，周围世界从现代街道一路切到黑色电影、西部小镇、赛博朋克和奇幻城堡。用 Happy Horse 官网的 1.1 模型生成。</td><td width="50%" valign="top"><a href="https://x.com/Stonic_AI/status/2071462018599862334"><img src="https://pbs.twimg.com/amplify_video_thumb/2071461251335757824/img/gvJ_dF1Va4PjE69e?format=webp&amp;name=small" alt="旋转木马脱缰而出，化身飞龙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=stonic_ai-862334&amp;lang=zh">旋转木马脱缰而出，化身飞龙</a></b><br><sub>HappyHorse · @Stonic_AI · 🔖 14 · <a href="https://x.com/Stonic_AI/status/2071462018599862334">提示词 ↗</a></sub><br>旋转木马上的木马跳下转台，在雷电里奔跑，化身飞龙和带翼神马。这是在 Pollo AI 上用 HappyHorse 做的挑战赛作品，分镜图只用来定镜头顺序，帖子里有按秒分段的提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Zidanstudio777/status/2099025919335874938"><img src="https://pbs.twimg.com/amplify_video_thumb/2099025799508860928/img/4M5fJkRBsKbZxZpY?format=webp&amp;name=small" alt="红衣女侠踏水飞掠喀斯特河谷" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=liluocheng13-874938&amp;lang=zh">红衣女侠踏水飞掠喀斯特河谷</a></b><br><sub>HappyHorse 1.0 · @Zidanstudio777 · 🔖 9 · <a href="https://x.com/Zidanstudio777/status/2099025919335874938">提示词 ↗</a></sub><br>红白古装女侠在喀斯特群峰和瀑布之间贴着水面飞掠，花瓣飘落。作者称后来拿同一段纯文字提示词在 Seedance、可灵和万相上重跑，都不如当初 HappyHorse 1.0 这版；提示词全文在帖里。</td><td width="50%" valign="top"><a href="https://x.com/Diplomeme/status/2087122563667575162"><img src="https://pbs.twimg.com/amplify_video_thumb/2087121144738697216/img/gdVXJaR9gHTH3Rdx?format=webp&amp;name=small" alt="手机随拍视角：海盗强攻英军战舰" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=diplomeme-575162&amp;lang=zh">手机随拍视角：海盗强攻英军战舰</a></b><br><sub>HappyHorse 1.1 · @Diplomeme · 🔖 7</sub><br>晃动的手持画面把人拽进海盗跳帮现场：炮烟弥漫、近身缠斗，军官扶着船舷望着海盗撤走。这支一分多钟的短片用 Happy Horse 1.1 生成。</td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Just_sharon7/status/2085703762933436632"><img src="https://pbs.twimg.com/amplify_video_thumb/2085703289014820864/img/-bUctPJ8i6LxLi_P?format=webp&amp;name=small" alt="旧手机质感：海边车站等车自拍" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=just_sharon7-436632&amp;lang=zh">旧手机质感：海边车站等车自拍</a></b><br><sub>HappyHorse 1.1 · @Just_sharon7 · 🔖 29 · <a href="https://x.com/Just_sharon7/status/2085703762933436632">提示词 ↗</a></sub><br>阳光下的海边公交站，年轻女子看了看时刻表，切到自拍对着镜头说韩语。HappyHorse 1.1 只拿一张参考图锁脸，帖内长提示词要求做出老款 iPhone 手持拍摄的感觉。</td><td width="50%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=ySVWS404J6M"><img src="https://i.ytimg.com/vi/ySVWS404J6M/maxresdefault.jpg" alt="报纸纸片拼成的男孩梦境 MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-ysvws404j6m&amp;lang=zh">报纸纸片拼成的男孩梦境 MV</a></b><br><sub>HappyHorse · @BRAINBUSTER TV</sub><br>MV 短片里的男孩和整个世界都用报纸、杂志和纸板碎片做成，他飘过纸飞机和巨大钟面。作者说几乎全部画面在 TapNow 上用 Happy Horse 生成，总共约四小时，配乐用 Suno。</td><td width="50%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1yFRvBrEtS/"><img src="https://i2.hdslb.com/bfs/archive/0b4686e317256755b09a683dc5bc239b794b523c.jpg@640w.webp" alt="狐狸军师出主意句句损人" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1yfrvbrets&amp;lang=zh">狐狸军师出主意句句损人</a></b><br><sub>HappyHorse · @小鸟游呆毛 · 🔖 3.4k</sub><br>101 秒老国剧风喜剧：穿长袍、长着狐狸脑袋的军师给百姓和诸公支招，回回话里带刺。用 HappyHorse 制作。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1mEdgBjE1J/"><img src="https://i1.hdslb.com/bfs/archive/65ab8fe8f01694561af72e24bd5bdc975abe539e.jpg@640w.webp" alt="网络冷笑话演成港片味小剧场" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1medgbje1j&amp;lang=zh">网络冷笑话演成港片味小剧场</a></b><br><sub>HappyHorse · @火花狐狸 · 🔖 2.3k</sub><br>85 秒合集，用 HappyHorse 把网上的无厘头段子演成九十年代港片：赛马场斗嘴、捧着仓鼠痛哭的女人、一惊一乍的墨镜大叔。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1Ek9eBcEvG/"><img src="https://i1.hdslb.com/bfs/archive/c1fdbfdc1127614649baad13e2fcacfb15c9d3ae.jpg@640w.webp" alt="帐中军师神回复让主公无语" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1ek9ebcevg&amp;lang=zh">帐中军师神回复让主公无语</a></b><br><sub>HappyHorse · @泰裤辣C总 · 🔖 703</sub><br>44 秒老剧风小品（HappyHorse）：披甲的将领拿住豪宅之类的愿望请教帐中军师，换来一本正经的神回复。</td><td width="50%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/umesh_ai/status/2081765644064985375"><img src="https://pbs.twimg.com/amplify_video_thumb/2081763647085559808/img/GdjwVUH0UwMlkovK?format=webp&amp;name=small" alt="情景剧换掉三个角色和整个布景" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=umesh_ai-985375&amp;lang=zh">情景剧换掉三个角色和整个布景</a></b><br><sub>HappyHorse · @umesh_ai · 🔖 17</sub><br>视频改视频实测：一段情景剧原片，加三张角色参考图、一张场景图和一段文字。HappyHorse 换掉三个人和整个房间，目标是保留原片的动作和节奏，上下对照可看效果。</td><td width="50%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
