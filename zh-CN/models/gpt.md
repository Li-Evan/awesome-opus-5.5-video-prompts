# GPT

[← 全部模型](../../README.zh-CN.md) · [English](../../models/gpt.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=gpt&lang=zh)

> OpenAI 的旗舰模型，在 ChatGPT 和 Codex 里写动画代码。官方称动作更自然、更贴着分镜走，还能自己看、自己听做出来的成品。

| | |
|---|---|
| **最新版本** | 6.3 Astra |
| **发布时间** | 2026-12-11 |
| **状态** | 可用 |
| **厂商** | OpenAI |
| **哪里能用** | ChatGPT 和 Codex（Plus 只能用 Light、Medium 两档强度）；API gpt-6.3-astra |
| **价格** | API 每百万 token 输入 $8、输出 $40；更便宜的 GPT-6.2 Sol 是 $2 / $10 |

输入超过 272K token 时，价格升到每百万输入 $16、输出 $60。

## GPT 提示词怎么写

**公式**

```text
目标：[观众该看懂什么、感受到什么]
格式：[时长] 秒，[1920x1080 / 1080x1920]，[帧率] fps，MP4
技术：[Remotion / canvas / Blender]（如果只是举例，请写明）
分镜：
0-[a] 秒：[出现什么]，怎么动：[路径、速度、重量感]
[a]-[结尾] 秒：[…]
画面文字（原样）："[…]"
画面风格：[配色、字体、光线、镜头]
检查：渲染后看帧间动作（[例如脚踩地不打滑]），改好再导出。
照这样做不到的地方，先问我，不要自己换方案。
```

**要这样写**

- 写清东西怎么动，而不只是画面里有什么。
- WebGL、Blender 如果只是随口举例，要说明不是硬性要求。
- 它能看到渲染结果时，让它检查帧间动作，比如脚落地后到迈下一步前不能滑动。
- 让它长时间自己跑时，说清怎么验收；做法可以让它换着试，但想改交别的结果，得先问你。
- 沿用旧提示词时，把笼统的风格、前端规定一条条删掉试试，真正的要求保留。

**别这样写**

- 把旧的一大段前端风格规定原样叠在需求上。
- 小改动也开 Persistent 持续模式，token 消耗可能大得多。
- 只是举例的工具，写得像硬性要求。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**写清每个部件怎么动，最后给一条具体的帧间检查。**

```text
Goal: show 8-year-olds how a zipper works.
Format: 15 s, 1080x1080, 30 fps, MP4. Canvas is fine; Three.js is only an option, not a requirement.
Storyboard:
0-3 s: a closed zipper fills the frame; the slider moves down and the teeth part behind it.
3-9 s: zoom in on three teeth; each has a bump that nests into the hollow of the next tooth on the other side.
9-13 s: the slider climbs back, drawn see-through, its Y-shaped channel pressing the two rows together.
13-15 s: zipped; hold.
On-screen text: "Bump" / "Hollow" / "The slider squeezes them in"
Check between frames: teeth must never pass through each other.
```

[官方提示指南 ↗](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra) · [GPT ↗](https://developers.openai.com/api/docs/models/gpt-6.3-astra)

## 社区案例（48）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/chetaslua/status/2135152253741011212"><img src="https://pbs.twimg.com/media/HaGVjRMb0AA6FV4?format=webp&amp;name=small" alt="纯代码织出一只球鞋的广告对决" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chetaslua-011212&amp;lang=zh">纯代码织出一只球鞋的广告对决</a></b><br><sub>Claude Opus 5.6 · @chetaslua · 🔖 441</sub><br>同一段需求，GPT Ada（上，取自 Higgsfield arena）和 Claude Opus 5.6（下）各用纯代码做 36 秒球鞋广告：毛线织成鞋面、鞋楦抽出，最后有人穿上踩实。发帖人更喜欢 Ada 的审美。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/pradeepXkapoor/status/2131778739776401645"><img src="https://pbs.twimg.com/amplify_video_thumb/2131777901209272320/img/xZNtNEXYXfRhn7RQ?format=webp&amp;name=small" alt="纸艺小船穿过灯笼桥的童话航程" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=pradeepxkapoor-401645&amp;lang=zh">纸艺小船穿过灯笼桥的童话航程</a></b><br><sub>GPT 6.3 · @pradeepXkapoor · 🔖 1.1k</sub><br>红色纸船沿着层叠纸片做的河漂下，穿过挂灯笼的拱桥，驶进玩具般的小镇，孩子举起一颗星星。由 GPT 6.3 Astra 写代码渲染，作者称没用 Blender 和任何现成素材。</td><td width="33%" valign="top"><a href="https://x.com/magnific/status/2102742654308245802"><img src="https://pbs.twimg.com/amplify_video_thumb/2102742621445873664/img/iyCPdjsR1lxDFf71?format=webp&amp;name=small" alt="警察喝咖啡被小偷打断" width="100%"></a><br><b><a href="../prompts/story.md#警察喝咖啡被小偷打断">警察喝咖啡被小偷打断</a></b><br><sub>Claude Opus 5.5 · @magnific · 🔖 81</sub><br>Opus 在 Magnific 上指挥 Seedance 2.5 Draft，从一张参考图做出 30 秒动画短片。视频左边是 Opus 5.5 指挥的版本，右边是同一需求下 GPT-6 Sol 的版本。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/KanaWorks_AI/status/2102598986393870464"><img src="https://pbs.twimg.com/amplify_video_thumb/2102595601041104896/img/eTZRF5UQRsMlMa-I?format=webp&amp;name=small" alt="像素风兔子弓箭手动画" width="52%"></a></p><b><a href="../prompts/story.md#像素风兔子弓箭手动画">像素风兔子弓箭手动画</a></b><br><sub>Claude Opus 5.5 · @KanaWorks_AI · 🔖 51</sub><br>16-bit 风像素动画循环：机械眼兔子弓箭手演示 8 个动作，按参考图用 Canvas 2D 程序化绘制。视频上半是 Opus 5.5，下半是 GPT-6 Sol 做的版本。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/imShiWen/status/2102593608939643211"><img src="https://pbs.twimg.com/amplify_video_thumb/2102593109528018944/img/rp2DZlnb7LXM41HI?format=webp&amp;name=small" alt="SVG 2D 鹈鹕骑车动画" width="100%"></a><br><b><a href="../prompts/story.md#svg-2d-鹈鹕骑车动画">SVG 2D 鹈鹕骑车动画</a></b><br><sub>Claude Opus 5.5 · @imShiWen</sub><br>用 SVG 画的 2D 鹈鹕骑车动画，和 GPT-6 用同一句提示词并排对比。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/camperaigg/status/2134707572410351933"><img src="https://pbs.twimg.com/amplify_video_thumb/2134707040497078272/img/EMFrW7uNCYBfzH3L?format=webp&amp;name=small" alt="雪原冰面上的北极狼追逐" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=camperaigg-351933&amp;lang=zh">雪原冰面上的北极狼追逐</a></b><br><sub>GPT 6.3 · @camperaigg · 🔖 40</sub><br>几只白狼在反光的冰面上狂奔，雪山之间挂着低低的太阳。全部由 GPT Astra 6.3 用 Three.js 写成，作者称耗时 37 分钟、花了 11.9 美元。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/FornYapayZeka/status/2131821027994845539"><img src="https://pbs.twimg.com/amplify_video_thumb/2131820962769215488/img/sAzO-ZVGIarM6AZx?format=webp&amp;name=small" alt="蓝色独眼吉祥物串场的动效剪辑" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fornyapayzeka-845539&amp;lang=zh">蓝色独眼吉祥物串场的动效剪辑</a></b><br><sub>GPT · @FornYapayZeka · 🔖 75</sub><br>一个蓝色独眼角色穿梭在纸卡、软件窗口和发光的指纹转盘之间，整段动效节奏很快。作者用 Astra 做剪辑，并说让 Fable 当顾问时效果最好。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1vbSKzHEkw/"><img src="https://i1.hdslb.com/bfs/archive/83d20928992c149370d004e4fec63179de093224.jpg@640w.webp" alt="四模型同题：天文钟、瓶中海、纸鹤" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1vbskzhekw&amp;lang=zh">四模型同题：天文钟、瓶中海、纸鹤</a></b><br><sub>Claude Opus 5.6 · @是科学吖 · 🔖 3</sub><br>两分钟纯代码对决：Opus 5.6、Opus 5.5、Fable 5.2 和 GPT-6.3 Astra 按 max 档分别写单文件离线网页，题目是宋代水运天文钟、瓶中风暴和自己折成的纸鹤。出题和剪辑的也是 Opus 5.6；片中列出用时与花费（它三题约 81 分钟、估算 25.9 美元）。</td><td width="33%" valign="top"><a href="https://x.com/jaimintf/status/2135147743366857013"><img src="https://pbs.twimg.com/amplify_video_thumb/2135147642653216768/img/K1mv_53L8f-FHS6A?format=webp&amp;name=small" alt="三个模型按同一提示词做引导动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jaimintf-857013&amp;lang=zh">三个模型按同一提示词做引导动画</a></b><br><sub>Claude Opus 5.6 · @jaimintf · 🔖 802</sub><br>三台手机样机并排，对比 Fable 5.2、GPT 6.3 Astra 和 Opus 5.6 按同一提示词做的开屏和引导页动画，小物件纷纷落入画面，全部由代码生成。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ai_masaou-697600&amp;lang=zh">四个模型同题做演示的四宫格对比</a></b><br><sub>Claude Opus 5.6 · @AI_masaou · 🔖 11</sub><br>两分钟四宫格：Sonnet 5.6、Opus 5.6、Opus 5.5 和 GPT-6.3 Astra 用相同提示词做“黎明前的高速公路”动画、3D 格斗游戏、网游官网、寿司店等演示，发帖人认为 Opus 5.6 明显最强。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/gabrielchua/status/2122772868270579949"><img src="https://pbs.twimg.com/amplify_video_thumb/2122772170048946176/img/mJufzWpUxRjvWWw6?format=webp&amp;name=small" alt="GPT 讲解如何复刻整个新加坡" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gabrielchua-579949&amp;lang=zh">GPT 讲解如何复刻整个新加坡</a></b><br><sub>GPT 6.2 · @gabrielchua · 🔖 83</sub><br>GPT-6.2 Astra 给自己做的新加坡 1:1 复刻拍了支两分钟讲解片：街区地图、12 万多盏路灯、在 Slack 里汇报进度的一群智能体。整个项目用了 100 多个 Codex 线程，跑了 100 多个小时。</td><td width="33%" valign="top"><a href="https://x.com/CrazyKaomei/status/2132311549654229183"><img src="https://pbs.twimg.com/amplify_video_thumb/2132311014675013632/img/fCpllU9ATmAB4L6D?format=webp&amp;name=small" alt="纯代码复刻热门科普频道画风" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=crazykaomei-229183&amp;lang=zh">纯代码复刻热门科普频道画风</a></b><br><sub>GPT 6.3 · @CrazyKaomei · 🔖 270</sub><br>混剪从电机磁场示意图跳到古代船队，再到科幻货运飞船，每段模仿一种科普频道的画风。这是作者开源讲解视频 Skill 的演示，由 GPT-6.3 Astra 纯代码渲染。</td><td width="33%"></td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Jimosax/status/2132180309798183023"><img src="https://pbs.twimg.com/amplify_video_thumb/2132179645202345984/img/P5L839HZWjBZXhxb?format=webp&amp;name=small" alt="从 1848 年老照片复原辛辛那提河岸" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jimosax-183023&amp;lang=zh">从 1848 年老照片复原辛辛那提河岸</a></b><br><sub>GPT 6.3 · @Jimosax · 🔖 966</sub><br>只给了一张 1848 年的老照片，一群 GPT-6.3 Astra 智能体自己写出显卡路径追踪渲染器和物理声音引擎，重建了码头、蒸汽船和街道，没用视频模型，也没用 Blender。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/harryworld/status/2103495753335460295"><img src="https://pbs.twimg.com/amplify_video_thumb/2103495077926707200/img/YYBGxFDPsxfA6HGx?format=webp&amp;name=small" alt="沙画香港百年史" width="52%"></a></p><b><a href="../prompts/history.md#沙画香港百年史">沙画香港百年史</a></b><br><sub>Claude Opus 5.5 · @harryworld · 🔖 1</sub><br>2 分钟沙画风动画，讲香港百年历史，配背景音乐和音效，视频下半屏是它，上半屏是 GPT-6 Astra 的版本。</td><td width="33%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/imjustnewatai/status/2131510792445206581"><img src="https://pbs.twimg.com/amplify_video_thumb/2131510411820154881/img/CWl3IsCR-6gAWQ9N?format=webp&amp;name=small" alt="仿早期贝多芬奏鸣曲，乐谱同步滚动" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-206581&amp;lang=zh">仿早期贝多芬奏鸣曲，乐谱同步滚动</a></b><br><sub>GPT 6.3 · @imjustnewatai · 🔖 928</sub><br>作者让 GPT-6.3 Astra 按早期贝多芬的风格、严格的奏鸣曲式写一首原创钢琴曲，画面里琴键跟着亮起，144 小节的乐谱同步展示。</td><td width="33%" valign="top"><p align="center"><a href="https://www.bilibili.com/video/BV1kVCyzWEAd/"><img src="https://i2.hdslb.com/bfs/archive/38e7a34312c9ae7cac8384977b141a84914c3ef8.jpg@640w.webp" alt="同一提示词，两大模型比拼歌词动画" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1kvcyzwead&amp;lang=zh">同一提示词，两大模型比拼歌词动画</a></b><br><sub>Claude Opus 5.5 · @永夜温柔-音符直播 · 🔖 31.4k</sub><br>上下分屏对比：两个模型拿到一样的指令，Claude Opus 5.5 在上、GPT-6.3 Astra 在下，各自为《勾指起誓》做一版宣纸水墨风歌词动画。</td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/ChatGPT/comments/1ykeeo2/gpt63_astra_ran_blender_on_my_macbook_and_made_a/"><img src="https://external-preview.redd.it/Y3lqN3Vma25mZzdpMfja_fvepXB94iqi4EaN6lVn__O9w-90ho9wnBta_wBq.png?format=pjpg&amp;auto=webp&amp;s=52c8c0085494d8fd8bf31212c93c61cfdd8fd416" alt="把海得拉巴做成奇幻剧式微缩片头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=skyrams1894-1ykeeo2&amp;lang=zh">把海得拉巴做成奇幻剧式微缩片头</a></b><br><sub>GPT 6.3 · u/skyrams1894 · ♥ 3.8k</sub><br>仿奇幻剧片头的镜头掠过微缩版海得拉巴的湖面、斜拉桥和高楼。GPT-6.3 Astra 自己找参考照片、写 Python、在 MacBook 上跑 Blender，把 OpenStreetMap 里 72 万多栋建筑浓缩成 5310 个微缩模型，全程没用视频模型。</td><td width="33%" valign="top"><a href="https://x.com/BlendiByl/status/2133409253071171844"><img src="https://pbs.twimg.com/amplify_video_thumb/2133408974728781824/img/IapOz-p0nhGc6U0G?format=webp&amp;name=small" alt="浏览器里跑的龙卷风物理模拟" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=blendibyl-171844&amp;lang=zh">浏览器里跑的龙卷风物理模拟</a></b><br><sub>GPT 6.3 · @BlendiByl · 🔖 691</sub><br>镜头跟着追风车开向农田上的龙卷风，画面叠加旋转环、风速和湿度数据。GPT-6.3 先钻研大气物理，再在浏览器里模拟上升气流和气压骤降，项目开源。</td><td width="33%" valign="top"><a href="https://x.com/gabrielchua/status/2131510090822029437"><img src="https://pbs.twimg.com/amplify_video_thumb/2131508087584690176/img/lScYyT6puw6QFeeZ?format=webp&amp;name=small" alt="一只蝴蝶从花丛一路飞到太空" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gabrielchua-029437&amp;lang=zh">一只蝴蝶从花丛一路飞到太空</a></b><br><sub>GPT 6.3 · @gabrielchua · 🔖 433</sub><br>让 GPT-6.3 Astra 跟世界打个招呼，它交出一段红蝴蝶之旅：从阳光下的花丛出发，穿过巨大的黄铜太阳系仪，最后随蝶群飞到夜色中的地球上空。作者称一次成片，并公开了提示词。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/studio_yebisu/status/2131579293029597259"><img src="https://pbs.twimg.com/amplify_video_thumb/2131579184141185025/img/qwXyeJ6WtQ8EdRGQ?format=webp&amp;name=small" alt="Astra 用 C++ 渲出的日式夏日风景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=studio_yebisu-597259&amp;lang=zh">Astra 用 C++ 渲出的日式夏日风景</a></b><br><sub>GPT 6.3 · @studio_yebisu · 🔖 3.6k</sub><br>茂密的草穗、玻璃风铃、夕阳下钓鱼的一大一小两个剪影，没用任何实拍素材：GPT-6.3 Astra 直接写 C++，再用 Blender 的分支版本 Angelo 渲染。作者说一共 19 个镜头、约 3240 万个多边形，花了一个来小时。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/venturetwins/status/2131605814012154240"><img src="https://pbs.twimg.com/amplify_video_thumb/2131605771993718784/img/gHEnhysn52Gsgl5X?format=webp&amp;name=small" alt="丢个房源链接，生成带解说的看房片" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=venturetwins-154240&amp;lang=zh">丢个房源链接，生成带解说的看房片</a></b><br><sub>GPT 6.3 · @venturetwins · 🔖 2.1k</sub><br>竖屏镜头穿过走廊、卫生间和卧室，配着语音讲解。作者说只给了 GPT-6.3 Astra 一个 Zillow 房源链接，它按户型图摆对房间、建出 3D 场景，还自己检查出错误回头修改。</td><td width="33%" valign="top"><a href="https://x.com/op7418/status/2131590027503436112"><img src="https://pbs.twimg.com/amplify_video_thumb/2131589842006069249/img/xM56XcOwRUxSO_u-?format=webp&amp;name=small" alt="梦核浮岛亭台，看遍四季变换" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=op7418-436112&amp;lang=zh">梦核浮岛亭台，看遍四季变换</a></b><br><sub>GPT 6.3 · @op7418 · 🔖 850</sub><br>水面上的小岛、飞檐亭子和老树，依次呈现夏绿、秋黄和雪景。整个中式梦核场景由 GPT-6.3 Astra 纯代码生成，画面里每样东西都能交互。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/j4kcdq/status/2131519395314925694"><img src="https://pbs.twimg.com/amplify_video_thumb/2131507674412142592/img/e0kC2RFbm10HNOJD?format=webp&amp;name=small" alt="水墨中国龙穿行云雾群山" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=j4kcdq-925694&amp;lang=zh">水墨中国龙穿行云雾群山</a></b><br><sub>GPT 6.3 · @j4kcdq · 🔖 256</sub><br>金角黑龙从红日下的水墨群山里扑面而来，身躯卷起时像一笔浓墨。作者称这是 GPT-6.3 Astra 纯用代码做出来的。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/Mulight/status/2132084621676630219"><img src="https://pbs.twimg.com/amplify_video_thumb/2132083896292696065/img/1gZteBCXNKwR3Heg?format=webp&amp;name=small" alt="用 Blender 复刻苏州东方之门航拍" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mulight-630219&amp;lang=zh">用 Blender 复刻苏州东方之门航拍</a></b><br><sub>GPT 6.3 · @Mulight · 🔖 208</sub><br>上下分屏对照：上面是黄昏时分拍摄苏州东方之门的原片，下面是沿同一航线运镜的三维复刻。作者称只给了 Codex 这段素材，GPT-6.3 十几分钟就在 Blender 里还原出场景和运镜。</td><td width="33%" valign="top"><a href="https://x.com/Dimillian/status/2132850781275505054"><img src="https://pbs.twimg.com/amplify_video_thumb/2132850451800285184/img/QDinj2zTl_0TVlhw?format=webp&amp;name=small" alt="室内泳池，水上水下都逼真" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dimillian-505054&amp;lang=zh">室内泳池，水上水下都逼真</a></b><br><sub>GPT 6.3 · @Dimillian · 🔖 192</sub><br>漂满玩具的室内泳池，镜头分别在池边和贴着水面处拍摄，还潜到水下往上看。作者称 GPT-6.3 Astra 先研究参考视频来做走跑跳游的动作，又研究水下摄影来写水下着色器。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/gabrielchua/status/2122762679760883967"><img src="https://pbs.twimg.com/amplify_video_thumb/2122761647316238336/img/1mWdhOsWgRnW_EhY?format=webp&amp;name=small" alt="用代码一比一重建整个新加坡" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gabrielchua-883967&amp;lang=zh">用代码一比一重建整个新加坡</a></b><br><sub>GPT 6.2 · @gabrielchua · 🔖 122</sub><br>镜头掠过骑车的人、高楼和滨海湾地标，整座岛按 1:1 建模。作者动用上千个跑 6.2 Astra 的 Codex 子 Agent，花了一百多个小时，建出 20 多万栋楼。</td><td width="33%" valign="top"><a href="https://x.com/AmirMushich/status/2102110980855484589"><img src="https://pbs.twimg.com/amplify_video_thumb/2102108720620556288/img/JN4X1ge56yvGORb5?format=webp&amp;name=small" alt="二十张房源照片建出可逛的公寓" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=amirmushich-484589&amp;lang=zh">二十张房源照片建出可逛的公寓</a></b><br><sub>GPT 6 · @AmirMushich · 🔖 1.5k</sub><br>第一人称镜头在重建的房子里走动，角落贴着原照片做对比。作者用 GPT-6 Astra 加 Unreal Engine 5.8，把 OLX 房源的 20 张照片变成能走进去的 3D 空间，室外用的是 Google 地图全景。</td><td width="33%" valign="top"><a href="https://x.com/EnvolDev/status/2135148353919050235"><img src="https://pbs.twimg.com/amplify_video_thumb/2135148242258341888/img/WL9SmGqKIJfR_18H?format=webp&amp;name=small" alt="四个模型同题渲染翡翠巨浪冲浪" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=envoldev-050235&amp;lang=zh">四个模型同题渲染翡翠巨浪冲浪</a></b><br><sub>Claude Opus 5.6 · @EnvolDev · 🔖 55</sub><br>同一个冲浪提示词，四个模型各做一次纯代码版本（超高档），拼成四宫格：Opus 5.6 花 14.99 美元、约 3 小时 6 分，Sonnet 5.6 花 13.37 美元、2 小时 55 分，GPT-6.3 Astra 花 6.73 美元、54 分钟，Fable 5.2 花 74.26 美元、2 小时 8 分。发帖人仍认为 Astra 最强。</td>
</tr>
</table>

[世界观、3D 与风景 全部 16 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=gpt&c=worlds&lang=zh)

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/TokenGremlin/status/2131553197080576035"><img src="https://pbs.twimg.com/amplify_video_thumb/2131553070819446785/img/o0dI1g4WJSqz8Q2_?format=webp&amp;name=small" alt="红披风骑手穿过向日葵田野" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tokengremlin-576035&amp;lang=zh">红披风骑手穿过向日葵田野</a></b><br><sub>GPT 6.3 · @TokenGremlin · 🔖 5.3k</sub><br>一个能实际玩的田园世界：向日葵田、风车、碧蓝的水面和浮空巨石，玩家骑车穿行，屏幕上有车速表和小地图。GPT-6.3 Astra 约 71 分钟做完，整个游戏打包成一个不到 15 MB 的 HTML 文件，运行时不从外部加载任何东西。</td><td width="33%" valign="top"><a href="https://x.com/BlendiByl/status/2134358303241384348"><img src="https://pbs.twimg.com/amplify_video_thumb/2134353920612823040/img/Lszzb151mZaIdzWI?format=webp&amp;name=small" alt="把 AI 视频逐帧还原成 3D 骨骼动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=blendibyl-384348&amp;lang=zh">把 AI 视频逐帧还原成 3D 骨骼动画</a></b><br><sub>GPT 6.3 · @BlendiByl · 🔖 1.3k</sub><br>演示里有巨龙、蜘蛛状怪物和戴手套的拳头，还把 AI 原片和 3D 版放在一起对照。作者先用 Kling 4.5、Seedance 2.6 生成参考视频，再让 GPT-6.3 Astra 在 3D 骨骼上逐帧还原动作。</td><td width="33%" valign="top"><a href="https://x.com/mattshumer_/status/2131474253505573013"><img src="https://pbs.twimg.com/amplify_video_thumb/2131474037519921152/img/wh2qEhDb9W9OmStM?format=webp&amp;name=small" alt="第一人称爆破游戏，楼体接连崩塌" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mattshumer_-573013&amp;lang=zh">第一人称爆破游戏，楼体接连崩塌</a></b><br><sub>GPT 6.3 · @mattshumer_ · 🔖 10.9k</sub><br>第一人称射击游戏实录：湿漉漉的街道旁，一发发爆破弹把写字楼炸出大缺口、碎块横飞。帖子说是一次生成并附了可试玩链接；作者的评测视频显示其实提了几轮意见，由 Claude Opus 指挥 GPT-6.3 花不到一天做成。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=re7_ai-497137&amp;lang=zh">HD-2D 像素 RPG：灯火小镇和首领战</a></b><br><sub>GPT 6.3 · @Re7_AI · 🔖 1.7k</sub><br>像素小队穿过灯火小镇和发光森林，接着打一场带行动顺序条的首领战。作者称自己没用过 Godot，靠 GPT-6.3 Astra 和 Nano Banana 3 两天做出了可玩版本。</td><td width="33%" valign="top"><a href="https://x.com/op7418/status/2134840940666003521"><img src="https://pbs.twimg.com/amplify_video_thumb/2134840802262351872/img/nwwYuVechEJSutEP?format=webp&amp;name=small" alt="武侠动作游戏《雾隐山门》实机" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=op7418-003521&amp;lang=zh">武侠动作游戏《雾隐山门》实机</a></b><br><sub>GPT 6.3 · @op7418 · 🔖 999</sub><br>瀑布上的石台、火光中的对决和环形场地，一款武侠动作游戏。GPT-6.3 Astra 持续模式跑了 37 小时，用 Three.js 做出 27 张地图和 108 种开局搭配；作者还用到了 Tripo、即梦、Midjourney 和 Suno。</td><td width="33%" valign="top"><a href="https://x.com/BlendiByl/status/2131676043299921976"><img src="https://pbs.twimg.com/amplify_video_thumb/2131675399860133888/img/1wd3OvWMPUv8RLsr?format=webp&amp;name=small" alt="会走路的机械小屋，还能进去逛" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=blendibyl-921976&amp;lang=zh">会走路的机械小屋，还能进去逛</a></b><br><sub>GPT 6.3 · @BlendiByl · 🔖 749</sub><br>一个能在浏览器里玩的场景：小屋迈着机械腿走过田野，还可以进屋爬楼梯、看壁炉。初版用 GPT-6.3 Astra 一次生成，之后继续打磨，灵感来自《哈尔的移动城堡》。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/op7418/status/2132077646934888751"><img src="https://pbs.twimg.com/amplify_video_thumb/2132077094800859136/img/ZtuP2EmbaA0MlGJB?format=webp&amp;name=small" alt="机甲穿梭浮空岛的飞行游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=op7418-888751&amp;lang=zh">机甲穿梭浮空岛的飞行游戏</a></b><br><sub>GPT 6.3 · @op7418 · 🔖 698</sub><br>一款能直接试玩的机甲飞行游戏，机体在云层、光束和浮空岛之间俯冲穿行。GPT-6.3 Astra 开持续模式跑了 6 小时做出来。</td><td width="33%" valign="top"><a href="https://x.com/RezAIT00/status/2131490871396663501"><img src="https://pbs.twimg.com/amplify_video_thumb/2131490352137646080/img/lGs-sf2kwV26eIiC?format=webp&amp;name=small" alt="夜战科幻射击游戏与红色无人机" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rezait00-663501&amp;lang=zh">夜战科幻射击游戏与红色无人机</a></b><br><sub>GPT 6.3 · @RezAIT00 · 🔖 536</sub><br>工业营地里红色无人机来袭、枪火爆炸齐飞的第一人称射击游戏。GPT-6.3 Astra 按原帖那一句提示词，约 18 分钟做出游戏还配了预告片。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rionaifantasy-702027&amp;lang=zh">鹦鹉螺号海底冒险游戏预告</a></b><br><sub>GPT 6.3 · @rionaifantasy · 🔖 10</sub><br>改编自凡尔纳《海底两万里》的浏览器 3D 游戏预告：艇内的黄铜仪器、光束中的海蛇、机甲对轰巨型海怪。作者用 GPT 6.3 Astra、Opus 5.6、Gemini 4 和 Tripo 花 17 天做成。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/mattshumer_/status/2095596175705399482"><img src="https://pbs.twimg.com/amplify_video_thumb/2095589100539531264/img/Tlsi7uZFwLrLR-51?format=webp&amp;name=small" alt="AI 角色在虚幻引擎荒野里合作求生" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mattshumer_-399482&amp;lang=zh">AI 角色在虚幻引擎荒野里合作求生</a></b><br><sub>GPT 6 · @mattshumer_ · 🔖 14.1k</sub><br>GPT-6 Astra 用虚幻引擎搭出一片荒野，里面每个人都由一个 Astra 智能体驱动，得互相合作才能活下去。作者说自己在另一个房间时，听见这些角色自己聊起来了。</td><td width="33%" valign="top"><a href="https://x.com/benwerner/status/2133045441348440513"><img src="https://pbs.twimg.com/amplify_video_thumb/2133043359346511872/img/_sHsc99oSbyka3mv?format=webp&amp;name=small" alt="用 AI 视频做动捕的持枪士兵动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=benwerner-440513&amp;lang=zh">用 AI 视频做动捕的持枪士兵动画</a></b><br><sub>GPT 6.3 · @benwerner · 🔖 957</sub><br>士兵模型在空旷的测试场上举枪瞄准、变换站姿。作者没用动捕服，而是用 Seedance 2.5 生成动作视频，再让 Astra 借助开源 RGB 动捕工具提取动作。</td><td width="33%" valign="top"><a href="https://x.com/akokoi1/status/2131606697664000172"><img src="https://pbs.twimg.com/amplify_video_thumb/2131606050034139137/img/ukruArOVSeKWjw8r?format=webp&amp;name=small" alt="照着概念图做出的糖果赛车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=akokoi1-000172&amp;lang=zh">照着概念图做出的糖果赛车</a></b><br><sub>GPT 6.3 · @akokoi1 · 🔖 493</sub><br>作者先生成一张糖果赛车概念图，再让 GPT-6.3 Astra 照图做成 3D 游戏：兔子开着粉色小车在糖果王国里飞驰。</td>
</tr>
</table>

[游戏与角色 全部 13 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=gpt&c=game&lang=zh)

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/Kiana_Liang0609/status/2103035980068557220"><img src="https://pbs.twimg.com/amplify_video_thumb/2103035308782870528/img/meLCmoOBQTiCIoXQ?format=webp&amp;name=small" alt="逐帧换装的跑酷子弹时间" width="52%"></a></p><b><a href="../prompts/remix.md#逐帧换装的跑酷子弹时间">逐帧换装的跑酷子弹时间</a></b><br><sub>Claude Opus 5.5 · @Kiana_Liang0609 · 🔖 1</sub><br>先用 Seedance 2.5 生成跑酷子弹时间镜头，再逐帧换风格；Opus 重绘了 189 帧、11 种造型。视频上半是 Opus 5.5 的结果，下半是 GPT-6 Sol 的。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🪞 让 AI 讲自己

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gabrielchua-021740&amp;lang=zh">星光鲸鱼从深海游进云端</a></b><br><sub>GPT 6.3 · @gabrielchua · 🔖 232</sub><br>让 GPT-6.3 Astra 做一段电影感的自我介绍，还不许用生图工具：鲸鱼先在深海光束里游动，再飞上晚霞云海，旁边一叶小舟载着个红色身影。开放式提示词贴在回复里。</td><td width="33%" valign="top"><a href="https://x.com/vib3coded/status/2103257687492374597"><img src="https://pbs.twimg.com/amplify_video_thumb/2103257546735669248/img/cLNAAk1jkUjTZ-zV?format=webp&amp;name=small" alt="Claude 自己的中世纪王国" width="100%"></a><br><b><a href="../prompts/self.md#claude-自己的中世纪王国">Claude 自己的中世纪王国</a></b><br><sub>Claude Opus 5.5 · @vib3coded · 🔖 16</sub><br>Three.js 可交互城堡王国，用纹章和建筑表达 Opus 5.5 的自我形象，有巡逻卫兵、吊桥和昼夜切换。视频左边是它，右边是 GPT-6 Astra 做的城堡。</td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
