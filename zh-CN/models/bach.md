# BACH

[← 全部模型](../../README.zh-CN.md) · [English](../../models/bach.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=bach&lang=zh)

> Video Rebirth 的有声视频模型。按文字或首尾帧生成 5–16 秒，带参考素材最长 30 秒，还能改现成视频。

| | |
|---|---|
| **最新版本** | 1.0 Pro |
| **发布时间** | 2026-10 |
| **状态** | 可用 |
| **厂商** | Video Rebirth |
| **哪里能用** | bach.art 网站和 API |
| **价格** | API 每秒 $0.03 / $0.12 / $0.24（480p/1080p/4K） |
| **单条时长** | 5–16 秒；参考生成 4–30 秒 |
| **分辨率** | 480p、1080p、4K |
| **声音** | 原生声音，默认开启 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

Bach-1.0-Pro、-Ads、-Film 参数相同，只是画面风格不同。参考视频的时长也计费。所附提示词指南写于 1.0 Pro 发布之前。

## BACH 提示词怎么写

**公式**

```text
[场景]里，[主体][动作]。镜头：[运镜]。风格：[画面风格]。
```

**要这样写**

- 写清主体、动作、场景、镜头和风格。
- 给了首帧图，重点写要变的部分：动作、镜头、环境。
- 用 @Image1、@Video1、@Audio1 指代素材，写清它们之间的关系。

**别这样写**

- 复述首帧图里已经有的细节。
- 只罗列素材，不说各自干什么用。

[官方提示指南 ↗](https://www.videorebirth.com/blog/bach-image-to-video-prompt-guide) · [BACH ↗](https://www.videorebirth.com/bach)

## 社区案例（15）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/not_fukuda/status/2079229027529941299"><img src="https://pbs.twimg.com/amplify_video_thumb/2079228991870009344/img/ktso-yOnjFtoQLxW?format=webp&amp;name=small" alt="彩色西装女团与银色滚轮包" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=not_fukuda-941299&amp;lang=zh">彩色西装女团与银色滚轮包</a></b><br><sub>BACH 1.0 · @not_fukuda · 🔖 1</sub><br>纯色穿搭的模特们在白色霓虹棚里围着一只银色滚轮包走位摆拍。这条 45 秒视频由 BACH 1.0 一次生成，参考素材里放了十色时尚战队的角色设定图，作者直接发出原始结果。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/rizkiivstudio/status/2132113409206591671"><img src="https://pbs.twimg.com/amplify_video_thumb/2132113314851569664/img/1dbguyQDIKwzYcu1?format=webp&amp;name=small" alt="假面舞会上盗香水的广告短片" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rizkiivstudio-591671&amp;lang=zh">假面舞会上盗香水的广告短片</a></b><br><sub>BACH · @rizkiivstudio · ♥ 7</sub><br>竖屏概念广告：假面舞会上，乔装的大盗盯上一瓶冠以 BACH 之名的华丽香水。这是参加 BACH 月度挑战的作品。</td><td width="33%" valign="top"><a href="https://x.com/PIRESIDO/status/2132338411587395951"><img src="https://pbs.twimg.com/amplify_video_thumb/2132338322844332033/img/kcr-T3lGohSaDlkH?format=webp&amp;name=small" alt="虚构香水品牌的圣诞广告片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=piresido-395951&amp;lang=zh">虚构香水品牌的圣诞广告片</a></b><br><sub>BACH 1.0 · @PIRESIDO · ♥ 5</sub><br>为虚构香水品牌 NOIR 做的圣诞广告：雪夜街头打电话、炉火边送礼，最后落在香水瓶特写上。用 BACH 1.0 Pro 制作。</td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/video_rebirth/status/2135376503781351462"><img src="https://pbs.twimg.com/amplify_video_thumb/2135375738820046848/img/_kKq72Hm-9XD9swU?format=webp&amp;name=small" alt="一个喷嚏让主角穿越多种画风" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=video_rebirth-351462&amp;lang=zh">一个喷嚏让主角穿越多种画风</a></b><br><sub>BACH 1.0 · @video_rebirth · 🔖 1</sub><br>主角打个喷嚏引出一连串闹剧，同一个角色穿过扁平色块特写、光滑的三维动画、积木小人、有小鸟的卡通天空和日式动画房间等不同画风。用 BACH 1.0 Pro 制作。</td><td width="33%" valign="top"><a href="https://x.com/StarletFrank/status/2103065309158474065"><img src="https://pbs.twimg.com/amplify_video_thumb/2103065106871447552/img/yJtZIqee9ZhfTVgC?format=webp&amp;name=small" alt="未来忍者在霓虹废墟中对抗机器" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=starletfrank-474065&amp;lang=zh">未来忍者在霓虹废墟中对抗机器</a></b><br><sub>BACH · @StarletFrank · 🔖 2</sub><br>原创动画短片：2199 年被机器掌控的城市里，蒙面忍者 Kairo 拔刀迎战，并发现自己可能不是最后一个忍者。用 BACH 制作。</td><td width="33%" valign="top"><a href="https://x.com/Naonekozamurai/status/2102536679064256818"><img src="https://pbs.twimg.com/amplify_video_thumb/2102535273028689920/img/KxBM_2iFPzsZkthr?format=webp&amp;name=small" alt="雨夜硬汉败给一只小橘猫" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=naonekozamurai-256818&amp;lang=zh">雨夜硬汉败给一只小橘猫</a></b><br><sub>BACH 1.0 · @Naonekozamurai · 🔖 1</sub><br>雨夜小巷里，一个硬汉哀求对方别用那种眼神看他，挣扎一番后还是抱起了一只小橘猫，配英日双语字幕。全片用 BACH 1.0 生成，是作者参加月度创作挑战的作品。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/video_rebirth/status/2116510904452100567"><img src="https://pbs.twimg.com/amplify_video_thumb/2116506609946152960/img/V1Nnpjhu4jyXJe7u?format=webp&amp;name=small" alt="笨手笨脚的小幽灵吓人失败" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=video_rebirth-100567&amp;lang=zh">笨手笨脚的小幽灵吓人失败</a></b><br><sub>BACH 1.0 · @video_rebirth · ♥ 19</sub><br>万圣节夜里，一只床单小幽灵想吓唬熟睡的人，结果又是捧书又是手忙脚乱，一点也不可怕。官方用 BACH 1.0 Pro 制作。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=priskadr-906719&amp;lang=zh">小女孩留一盏灯等妈妈回家</a></b><br><sub>BACH 1.0 · @PriskaDr · ♥ 9</sub><br>圣诞短片：小女孩一直开着窗边的暖灯，等妈妈循着光回家；妈妈进门后，母女在圣诞树旁团聚。用 BACH 1.0 Pro 制作。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=carolasayago-622619&amp;lang=zh">孤独男人爱上自己造出的 AI</a></b><br><sub>BACH 1.0 · @carolasayago · ♥ 5</sub><br>竖屏氛围短片：男人独自守着堆满东西的书桌，造出一个 AI 伴侣，对着那团光慢慢动了感情。用 BACH 1.0 制作。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/simon_designs2/status/2127927605831827744"><img src="https://pbs.twimg.com/amplify_video_thumb/2127927564710629376/img/cKG89Cr3T8pajGiX?format=webp&amp;name=small" alt="红色礼盒一路辗转送到门口" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=simon_designs2-827744&amp;lang=zh">红色礼盒一路辗转送到门口</a></b><br><sub>BACH 1.0 · @simon_designs2 · ♥ 2</sub><br>一个红色礼盒从仓库传送带上飞出，镜头一路跟着它穿过挂灯的广场、玩具小店和有鸽子的院子，最后到了一户开着门的人家，门口站着个孩子。用 BACH 1.0 Pro 制作。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/video_rebirth/status/2135012488727150640"><img src="https://pbs.twimg.com/amplify_video_thumb/2135010445111250944/img/VMmMa2X7TquYV_pH?format=webp&amp;name=small" alt="庞贝遗址照片复原成古城日常" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=video_rebirth-150640&amp;lang=zh">庞贝遗址照片复原成古城日常</a></b><br><sub>BACH 1.0 · @video_rebirth · ♥ 14</sub><br>官方拿遗址照片和 3D 模型当参考，用 BACH 1.0 Pro 还原庞贝当年的样子：家中用餐、带廊柱的庭院、圆形剧场里的人群。</td><td width="33%" valign="top"><a href="https://x.com/radheylalsa/status/2125314581539193130"><img src="https://pbs.twimg.com/amplify_video_thumb/2125314149827952640/img/Icmft_y93HAgifFd?format=webp&amp;name=small" alt="原始人第一次遇见火" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=radheylalsa-193130&amp;lang=zh">原始人第一次遇见火</a></b><br><sub>BACH 1.0 · @radheylalsa · ♥ 2</sub><br>夜里雷电点燃了枯树，一个原始人蹲在燃烧的树前，睁大眼睛又惊又怕地张望，火焰就在身后。这是 BACH 1.0 Pro 的纯文字生成测试。</td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/W3OfElimak/status/2106800635786223976"><img src="https://pbs.twimg.com/amplify_video_thumb/2106800547898535938/img/oJKsxQKVmGVRyWMn?format=webp&amp;name=small" alt="第一视角飞掠伊斯坦布尔与海岸" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=w3ofelimak-223976&amp;lang=zh">第一视角飞掠伊斯坦布尔与海岸</a></b><br><sub>BACH 1.0 · @W3OfElimak · ♥ 9</sub><br>穿越机视角的快剪：掠过霓虹街道，贴着碧蓝海面追快艇，再钻进挂满灯笼的大巴扎。用 BACH 1.0 Montage 制作。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/PIRESIDO/status/2080581604628390224"><img src="https://pbs.twimg.com/amplify_video_thumb/2080581520264146944/img/LBJ4u23wNTXdw1_u?format=webp&amp;name=small" alt="死神请假一天，世界乱套了" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=piresido-390224&amp;lang=zh">死神请假一天，世界乱套了</a></b><br><sub>BACH · @PIRESIDO · 🔖 2</sub><br>30 秒 3D 动画喜剧：车祸爆炸全成了新闻里的“奇迹”，因为死神正捧着椰子在海边度假。用 BACH 制作，是作者“如果……会怎样”系列的第一集。</td><td width="33%" valign="top"><a href="https://x.com/video_rebirth/status/2125588228040438102"><img src="https://pbs.twimg.com/amplify_video_thumb/2125587454430412800/img/fvCMgYjt9BcjBf-S?format=webp&amp;name=small" alt="夜店保安用扫描仪拦下 AI 假人" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=video_rebirth-438102&amp;lang=zh">夜店保安用扫描仪拦下 AI 假人</a></b><br><sub>BACH 1.0 · @video_rebirth · 🔖 1</sub><br>夜店门口，保安拿扫描仪把像素脸、油光皮肤、肢体扭曲的假人拦在门外，只放行一位通过真人验证的女士。官方用 BACH 1.0 Pro 拍的小短剧。</td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
