# Midjourney 视频（Midjourney Video）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/midjourney-video.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=midjourney-video&lang=zh)

> 把一张图变成 5 秒视频，最长能续到 21 秒；不能只用文字生成。

| | |
|---|---|
| **最新版本** | V1 |
| **发布时间** | 2025-06-18 |
| **状态** | 可用 |
| **厂商** | Midjourney |
| **哪里能用** | midjourney.com 和 Discord，需付费订阅 |
| **价格** | 每月 10–120 美元；一次出 4 条 SD 视频约耗 8 分钟 GPU |
| **单条时长** | 5 秒，可续到 21 秒 |
| **分辨率** | 480p；Standard 及以上套餐可选 720p |
| **声音** | 官方文档未提到声音 |
| **输入方式** | 图生视频 |

年营收超过 100 万美元的公司须订 Pro 或 Mega 套餐。

## Midjourney 视频 提示词怎么写

**公式**

```text
[主体][怎么动]，[镜头怎么走]，[节奏] --motion [low|high] --raw --bs 1
```

**要这样写**

- 细微动作用 --motion low；大动作用 --motion high，但画面可能出错。
- 加 --raw，让动作更听你的文字。
- --loop 做无缝循环，--end 加图片链接指定结尾画面。
- 试效果时用 --bs 1，省 GPU 时间。
- 续写时用 Extend Manual，可以给下一段 4 秒换提示词。

**别这样写**

- 别加其他图片参数，视频只认 --motion、--raw、--loop、--end、--bs。
- Relax 模式出不了 HD，要 720p 得用 Fast。
- 别把首帧里已经有的内容再描述一遍（通用经验）。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**细小又具体的动作，配 low motion。**

```text
The paper lanterns sway gently and the old man slowly lifts his teacup, steam curling; the camera drifts a little closer --motion low --raw
```

**大动作配 high motion，试的时候一次只出一条。**

```text
The surfer drops down the face of the wave, spray bursting past the lens, the camera racing alongside --motion high --raw --bs 1
```

[官方提示指南 ↗](https://docs.midjourney.com/hc/en-us/articles/37460773864589-Video) · [Midjourney Video ↗](https://www.midjourney.com)

## 社区案例（27）

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1th9euy/an_artificial_zombie_apocalypse_newsroom/"><img src="https://external-preview.redd.it/cGppNTZ6NXo4MDJoMfGzvtqEHWemOzxOv3SNdqj32xd69iK7xcFlwuYHI7FQ.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=00a001512f156695d44ab9a3c8f03a55326c43e2" alt="新闻编辑部里的丧尸爆发伪纪录影像" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=eyetoai-1th9euy&amp;lang=zh">新闻编辑部里的丧尸爆发伪纪录影像</a></b><br><sub>Midjourney · u/EyeToAI · ♥ 2.4k</sub><br>两分半左右的竖屏伪纪录短片，用带时间戳的家用摄像机画面、老电视里的新闻主播和昏暗走廊，讲一场丧尸爆发。</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/midjourney/comments/1s0as44/a_10000_year_journey_to_find_you/"><img src="https://external-preview.redd.it/em5jNjc5emdqaXFnMQz2NdZVPV7EPZq3LyITYY27aZLlydHWQFCizgMQu3kz.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=0098b1c2d8686bc00dd361856182cae46956c2d1" alt="巨大行星下的独行旅人" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=negrocollegefund-1s0as44&amp;lang=zh">巨大行星下的独行旅人</a></b><br><sub>Midjourney · u/NegroCollegeFund · ♥ 1.1k</sub><br>两分钟动画短片：背着背包或穿着太空装备的旅人（多是年轻女子）走过雪地、沙漠、悬崖和浅海，头顶是高耸的云团和大得离谱的行星。</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/midjourney/comments/1y6zr5q/look_how_far_weve_come/"><img src="https://external-preview.redd.it/ZzFreW44YTAzNzRpMUdVC1bO4GdlCYwWtkTJEZ-AvaRMbBC_TBTmkVkDn7MU.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=4df14ef0870fb1739acc6707d1df10ab26d55b6b" alt="飞船驶向发光的黑洞吸积盘" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=uisato-1y6zr5q&amp;lang=zh">飞船驶向发光的黑洞吸积盘</a></b><br><sub>Midjourney · u/uisato · ♥ 252</sub><br>30 秒短片：壮阔的黑洞全景配上穿行在琥珀色气流中的飞行器，画面带简短字幕。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/nickfloats/status/1937957412373217473"><img src="https://pbs.twimg.com/amplify_video_thumb/1937955973571702785/img/bVhECZnOhFJUSkHA?format=webp&amp;name=small" alt="卷发男孩从广场一路逛到海滩" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nickfloats-217473&amp;lang=zh">卷发男孩从广场一路逛到海滩</a></b><br><sub>Midjourney · @nickfloats · 🔖 1.1k</sub><br>三维动画质感的卷发男孩，从热闹广场走到礁石花丛，又躺上沙滩椅和海鸥作伴。作者说整段只起于一帧画面，靠 Midjourney 的视频续写一步步把角色带进新场景。</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1vqe2o2/meridian_group_742_pm/"><img src="https://external-preview.redd.it/ZGl4dTFjeGY0dWpoMabPyNlarB4_INzJFhI7A97mH4rLkIsQwgalKLNbMwML.jpeg?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=28e4c84c53f577f542f9bb5c3e1369c048a94fa7" alt="伪纪录影像里办公室突然大乱" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=metr0punk-1vqe2o2&amp;lang=zh">伪纪录影像里办公室突然大乱</a></b><br><sub>Midjourney · u/metr0punk · ♥ 1.1k</sub><br>13 秒竖屏伪纪录片段：傍晚的开放式办公室突然陷入恐慌，纸张成堆翻涌、满天乱飞。</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1y33q7q/brunswick_west/"><img src="https://external-preview.redd.it/bnZka25tcDE2OTNpMaS99f1CJ50mmzTquVdPmdqrjU3Y4YDcrU6IjnLpB88e.jpeg?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=3dedbd0eb66df2e2e2f076decc14cc0f89f368ef" alt="郊区灾难录像暗示神秘对手" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=metr0punk-1y33q7q&amp;lang=zh">郊区灾难录像暗示神秘对手</a></b><br><sub>Midjourney · u/metr0punk · ♥ 930</sub><br>25 秒竖屏伪纪录片段：撞扁的轿车、低空掠过屋顶的飞机，还有墙上写着 THE ADVERSARY 的海报。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1y4ci9b/warrawong_estate/"><img src="https://external-preview.redd.it/dGt6dXc3bG80azNpMZxsOw7FiBfj1ocsCltWCmFnuSfo0EpvE6qseis6DqcS.jpeg?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=ef55a9c75c1061e2d5a481f00fcc8028eb8d10e1" alt="DV 里的婚礼大乱与防护服人员" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=metr0punk-1y4ci9b&amp;lang=zh">DV 里的婚礼大乱与防护服人员</a></b><br><sub>Midjourney · u/metr0punk · ♥ 205</sub><br>25 秒竖屏伪纪录片段：山坡上的婚礼突然大乱，新娘穿着白纱、宾客四散奔逃，接着穿防护服、戴防毒面具的人按住一个坐轮椅、龇着牙的光头小孩，结尾是虚构机构的存档字卡。</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1yjlqsh/the_day_the_sky_shattered_226/"><img src="https://external-preview.redd.it/MDUweTdxd2MzOTdpMTewcPAmtjetZ5t-ZRQnVH1bsiFBOjh41QKmoihuMRlu.jpeg?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=6ef0892486f5b00ee2587edd77493c14068eaf3e" alt="天空碎裂下的黑暗城堡与骑士" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=slave_human-1yjlqsh&amp;lang=zh">天空碎裂下的黑暗城堡与骑士</a></b><br><sub>Midjourney · u/Slave_Human · ♥ 109</sub><br>29 秒竖屏暗黑奇幻片段：崖上的要塞、高举火焰的铠甲骑士，还有劈过星球弧面的闪电。</td><td width="33%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/midjourney/comments/1yp2bn6/smoke_break/"><img src="https://external-preview.redd.it/aGswZXVqNnl5bDhpMRjAj6rBpkllKcOU4eY82z3P_YSdEUAqpylIF4Vjpqx2.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=4dee9d292c6c9551903d03bfaac0b50a2a9cdf91" alt="红衣战士在硝烟屋顶激战" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=protec_my_balls-1yp2bn6&amp;lang=zh">红衣战士在硝烟屋顶激战</a></b><br><sub>Midjourney · u/Protec_My_Balls · ♥ 192</sub><br>一分钟动画打斗短片：戴粉色镜片的红衣人在硝烟弥漫的城市屋顶腾挪厮杀，随后切到暗处与绿光护目镜男子对峙。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/egeberkina/status/1953479810098852050"><img src="https://pbs.twimg.com/amplify_video_thumb/1953478093638692865/img/9qXlY0OBMYXE_UZ4?format=webp&amp;name=small" alt="青绿色太空玩具循环变形动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=egeberkina-852050&amp;lang=zh">青绿色太空玩具循环变形动画</a></b><br><sub>Midjourney · @egeberkina · 🔖 1.9k</sub><br>纯白背景上，同一套青绿配色的望远镜卫星、月球车和小宇航员依次变形过渡，首尾相接。作者用 Midjourney 的高清视频模式做循环动画，画面风格来自 GPT-4o 的 JSON 提示词。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/midjourney/comments/1uo146e/roman_empire_restored_footage_concept/"><img src="https://external-preview.redd.it/Y3FubDd6aGNvZWJoMTU9U4IRThRlVUfbt_tYyqOg2BzF06W8jtG8F2s-WdKt.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=04d3c8bc80bb7d79cab42dfe88290249f867c7eb" alt="像修复老影像一样看古罗马日常" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=frontbackend-1uo146e&amp;lang=zh">像修复老影像一样看古罗马日常</a></b><br><sub>Midjourney · u/frontbackend · ♥ 1.1k</sub><br>约八分半的概念片，把古罗马做成像修复出来的老影像：军营、写着字的临街墙面、照料驴子的男人，还配了字幕。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/midjourney/comments/1rjo1ri/i_of_the_storm/"><img src="https://external-preview.redd.it/eDY2Yng4c2JxdG1nMX8fqsPYvj7JnTMbhO-Ln47KQLDg1HBOZC_7_o5E47dr.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=9390f5255d1152da823d50b30673fd58224f011c" alt="风暴与海浪汇成一只巨眼" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dropdeadlegs84-1rjo1ri&amp;lang=zh">风暴与海浪汇成一只巨眼</a></b><br><sub>Midjourney · u/Dropdeadlegs84 · ♥ 3.2k</sub><br>油画般的海岸风景里，翻涌的云和浪卷成一只俯瞰小路的巨眼，用 Midjourney 视频让它动了 5 秒。</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1x9h9av/driving_under_the_influence/"><img src="https://external-preview.redd.it/Mzl4YW96eXY1YndoMZ3HK8q7hzxjpmx_jNvUI2mlanto4PPwbvs1kVAZHSk6.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=4811c63219a0a320d6aa1754fbee39fb593fbc31" alt="开车驶入扭曲变形的超现实公路" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mysticlinear-1x9h9av&amp;lang=zh">开车驶入扭曲变形的超现实公路</a></b><br><sub>Midjourney · u/MysticLinear · ♥ 2.5k</sub><br>双手握着方向盘，挡风玻璃外的路不断扭成柱廊和缠绕的钢架结构。16 秒竖屏 Midjourney 视频。</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1xxxdqc/driving_on_bad_news/"><img src="https://external-preview.redd.it/Z2JnaWc2ZW9yMDJpMbnAzpy5o6G3k8kuTDFiYi7JiouxhQ9x1zo_ATt0Pjrm.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=de5d01ea0a3edcd6dcc9a2922ccaaf1235d5f905" alt="第一视角开车，高速路卷到头顶" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mysticlinear-1xxxdqc&amp;lang=zh">第一视角开车，高速路卷到头顶</a></b><br><sub>Midjourney · u/MysticLinear · ♥ 1.4k</sub><br>18 秒竖屏主观镜头：坐在驾驶位上，看着挤满车的高速路向上卷曲折叠，像整座城市对折过来。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/nickfloats/status/1944758449599844461"><img src="https://pbs.twimg.com/amplify_video_thumb/1944750769766359040/img/btzKTjDUjSuADd76?format=webp&amp;name=small" alt="暖调胶片感的惬意情绪短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nickfloats-844461&amp;lang=zh">暖调胶片感的惬意情绪短片</a></b><br><sub>Midjourney · @nickfloats · 🔖 391</sub><br>2 分钟情绪短片：车窗外的山丘、海边摊开的书、桌上的静物，全部用 Midjourney 视频生成。作者称 115 个任务出了 460 段素材，花约 23 美元，不到一小时。</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1uwx3hp/angelic_visions/"><img src="https://external-preview.redd.it/MDYzY2kwZDAyY2RoMYzmka_7xzNGZUuhwtyUMRJUdE5RIRw5MPwoyrvDbLt7.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=956c55ffd91fff7b9b8579854788d49040e6b485" alt="复古舞台质感的天使群像幻境" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mysticlinear-1uwx3hp&amp;lang=zh">复古舞台质感的天使群像幻境</a></b><br><sub>Midjourney · u/MysticLinear · ♥ 1.3k</sub><br>20 秒竖屏幻象：长着翅膀的雕像般人影围着一个坐着的旁观者，最后被发光的几何线条框住。</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1wwo7uu/flooded_rooms/"><img src="https://external-preview.redd.it/aG1oY25mbDZmOXRoMUATM9FunrhmRcSd3-X_eJ8933QI_c2gH-uDKSMevmfs.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=9aa22184e6ab7b4e7ca98c93e3572ae9ab58c38d" alt="海水灌满宫殿与房间的梦境" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hauntedplayback-1wwo7uu&amp;lang=zh">海水灌满宫殿与房间的梦境</a></b><br><sub>Midjourney · u/HauntedPlayback · ♥ 1.2k</sub><br>93 秒竖屏超现实组画：华丽的大厅、拱门和安静的房间里涌进翻滚的海浪与云层。用 Midjourney 制作（作者标注 V8.2），配乐是作者自己写的。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1twcn1j/hello_is_what_a_mirror_says/"><img src="https://external-preview.redd.it/Z3hlcHRrazZ4NjVoMWuO9TyC17nT0DubhWdAuHxIJOZqSqOV4XMKgZd3xQOA.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=b90600ab214454f8a054e096f1fcd606bde09edd" alt="印象派油画村庄里的镜像人群" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mueducationresearch-1twcn1j&amp;lang=zh">印象派油画村庄里的镜像人群</a></b><br><sub>Midjourney · u/mueducationresearch · ♥ 1.1k</sub><br>74 秒竖屏短片，画面像厚涂的印象派油画：从湖边人群和水中倒影，走到窄巷和挤满人的山坡石阶。</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1yml5zj/overwhelmed/"><img src="https://external-preview.redd.it/cG81YnpvNDJwejdpMYRGRSFiCP4MdOzqKILrs5DIzQoM1UtoEap5eP9DODPY.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=69e4a7b9a4065143b826383d6418b182a12e69b9" alt="开车时立交桥层层叠成漩涡" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mysticlinear-1yml5zj&amp;lang=zh">开车时立交桥层层叠成漩涡</a></b><br><sub>Midjourney · u/MysticLinear · ♥ 302</sub><br>20 秒竖屏第一视角驾驶：匝道和高架桥不断叠加，绕着挡风玻璃往里收，整座城市像要压过来。</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/midjourney/comments/1yndh2n/tsu/"><img src="https://external-preview.redd.it/cmJpYXZqcmJvNjhpMTqJ4FYAciGtjKlcaP3SfHJA34kLiRd_m-bnEOcXAZsb.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=05c6fabdb2e08c7ef75e583cbf4baaab3b38ab48" alt="环形外星飞船悬在怒海上蓄能" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=sharpdress176-1yndh2n&amp;lang=zh">环形外星飞船悬在怒海上蓄能</a></b><br><sub>Midjourney · u/SharpDress176 · ♥ 160</sub><br>16 秒短镜头，取材自作者一场外星飞船放出海啸的噩梦：巨大的环形飞船悬在海面上蓄能，随后爆成一片白光。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Artedeingenio/status/1953804191677170039"><img src="https://pbs.twimg.com/amplify_video_thumb/1953804044754997248/img/sEYDrPMY8kj99JD3?format=webp&amp;name=small" alt="线稿城市长成彩色车流街景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=artedeingenio-170039&amp;lang=zh">线稿城市长成彩色车流街景</a></b><br><sub>Midjourney 1 · @Artedeingenio · 🔖 821</sub><br>俯瞰十字路口，钢笔线稿逐渐长成色彩浓烈、车流涌动的街景。用 Midjourney V1 视频功能，线稿做首帧，再用编辑器改出的成品图做尾帧。</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1vc2z2s/transcending_the_body/"><img src="https://external-preview.redd.it/amljMGlxcnRvbWdoMZkxrV63gi7Kvi7mt8uPnqfTG2lBJj5o88vBtoeXBZpW.png?width=320&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=2fb20d6352d5473e6456da8a145f2bf6b02ccd24" alt="花朵肋骨与镜面湖的超现实梦境" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mysticlinear-1vc2z2s&amp;lang=zh">花朵肋骨与镜面湖的超现实梦境</a></b><br><sub>Midjourney · u/MysticLinear · ♥ 1.6k</sub><br>31 秒竖屏超现实短片，主题是超脱肉身：一群女子俯向橙红色花丛，一个人影的躯干化作缀满花朵的肋骨，最后落在静止的山间湖面。</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1vd15nn/the_inner_ego/"><img src="https://external-preview.redd.it/a3RlOTZ5d2JldWdoMUzgDPo9FmmIIVRviULFtfYdUnDjvrQZ3fr6IGdcAQTC.png?width=320&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=836e1b9a094944cac5fe1d339a0e60f5e1fdc86b" alt="钴蓝色复古梦境里的金字塔与仪式" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mysticlinear-1vd15nn&amp;lang=zh">钴蓝色复古梦境里的金字塔与仪式</a></b><br><sub>Midjourney · u/MysticLinear · ♥ 1.2k</sub><br>34 秒竖屏梦境短片：帆布似的金字塔前站着戴太阳面具的孩子，还有脸上像缝了线的女子和蓝光里起舞的白衣人。</td>
</tr>
</table>

[世界观、3D 与风景 全部 13 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=midjourney-video&c=worlds&lang=zh)

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/nickfloats/status/1937574619000488339"><img src="https://pbs.twimg.com/amplify_video_thumb/1937574310018711552/img/nb_MC8YKiLTq5ROv?format=webp&amp;name=small" alt="卷发小男孩玩火球的续写短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nickfloats-488339&amp;lang=zh">卷发小男孩玩火球的续写短片</a></b><br><sub>Midjourney · @nickfloats · 🔖 196</sub><br>一个 3D 动画风的小男孩变出火球，又接着做别的动作，整段靠 Midjourney 视频按六条提示词一次次续写。声音是后期用 ElevenLabs 变声和素材音效配的。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Artedeingenio/status/1959222438417306010"><img src="https://pbs.twimg.com/amplify_video_thumb/1959222278173999104/img/I2ecgL55yC2186jn?format=webp&amp;name=small" alt="小朋友弹着手绘涂鸦电吉他" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=artedeingenio-306010&amp;lang=zh">小朋友弹着手绘涂鸦电吉他</a></b><br><sub>Midjourney · @Artedeingenio · 🔖 253</sub><br>Midjourney 把儿童画风格的 sref 混进写实画面，真实感十足的小朋友抱着一把涂鸦吉他弹得起劲；出图和视频提示词连 sref 编号都在帖里。</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1qa5ip2/bedroom_restoration/"><img src="https://external-preview.redd.it/cGlob2lsNHRhcmNnMa2E-4NsxqgY6PQg6K1870foDWQ44aAxCwt06Byxx-ka.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=94072ebd818e80dccb09da639635b43164921709" alt="破败宫廷卧室自动修复如新" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=danielwrbg-1qa5ip2&amp;lang=zh">破败宫廷卧室自动修复如新</a></b><br><sub>Midjourney · u/danielwrbg · ♥ 833</sub><br>17 秒竖屏“修复延时”：破败的拱顶房间一步步变成金碧辉煌的寝宫，玻璃地板下透出发光的水面。</td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
