# 智谱 GLM

[← 全部模型](../../README.zh-CN.md) · [English](../../models/glm.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=glm&lang=zh)

> 智谱称它能写代码做视频、剪视频、做游戏、建 3D 模型。它能看图看视频，但有时要想很久才给出结果。

| | |
|---|---|
| **最新版本** | 5.4 |
| **发布时间** | 2026-11-23 |
| **状态** | 可用 |
| **厂商** | 智谱 |
| **哪里能用** | Z.ai API（glm-5.4）和 GLM Coding Plan；5.4 权重尚未开放 |
| **价格** | 每百万 token 输入 $1.4、输出 $4.4；Coding Plan 每月 $18 起 |

## 智谱 GLM 提示词怎么写

**公式**

```text
目标：[要什么视频、用来干什么]
背景：[观众、播放场合、现有素材或代码]
限制：[时长] 秒，[尺寸]，[帧率] fps，[SVG / Three.js / Remotion]，画面文字原样为 "[…]"，[配色]
先给计划，再动手。
分镜：
0-[a] 秒：[…]
[a]-[结尾] 秒：[…]
验收：一条命令能渲染出 MP4，文字完整显示，[你自己的检查项]。
```

**要这样写**

- 把目标、背景、限制和“做到什么算完成”都给全（智谱的编程 Agent 指南）。
- 多场景的片子，先让它写镜头计划，再写代码。
- 官方推荐 temperature 1、top_p 0.95、reasoning_effort max。
- 参考图、参考视频都可以直接给它。
- 尺寸、帧率、风格这类长期规定放进项目配置文件，不用每次重写。

**别这样写**

- 指望难场景很快出结果；它可能陷进很长的思考。
- 想关掉思考；GLM-5.4 只能开着思考。
- 多场景动画只给一句话（通用经验）。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**按智谱建议的“目标、背景、限制、验收标准”来写，先计划后动手。**

```text
Goal: a 30 s explainer on why bridges have expansion joints.
Context: loops on a screen at a city open day, no sound.
Constraints: 1920x1080, 30 fps, SVG animation in one HTML file, labels readable from 3 m.
Plan first, then build.
Beats:
0-8 s: a steel bridge on a cold morning; a gap shows at the joint.
8-20 s: the sun climbs; the deck grows longer and the gap almost closes.
20-26 s: a second bridge with no joint; its deck buckles.
26-30 s: the two side by side.
Text: "Heat makes steel longer" / "The gap gives it room"
Done when: every label stays up at least 3 s and the loop restarts without a jump.
```

[官方提示指南 ↗](https://docs.z.ai/devpack/resources/best-practice) · [GLM ↗](https://docs.z.ai/guides/llm/glm-5.4)

## 社区案例（7）

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/superalesha/status/2124930242972156027"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2124930130640318464/pu/img/tGfZLOCkmcBQ9uRd?format=webp&amp;name=small" alt="晶体焦散与烛光下的镜面变形画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=superalesha-156027&amp;lang=zh">晶体焦散与烛光下的镜面变形画</a></b><br><sub>GLM 5.4 · @superalesha · 🔖 35</sub><br>一个场景是方解石晶体把光一分为二，旁边立着裂纹冰块；另一个是烛光下的扭曲画作，在镜面圆柱里还原成清晰图案。GLM-5.4 在 OpenCode 里写成两个零依赖的 WebGL2 网页。</td><td width="33%" valign="top"><a href="https://x.com/Smartpigai/status/2127050182949011562"><img src="https://pbs.twimg.com/amplify_video_thumb/2127049813757952000/img/y-VdS2IhiFr-t5oV?format=webp&amp;name=small" alt="纸艺山谷里绕圈的复古小火车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=smartpigai-011562&amp;lang=zh">纸艺山谷里绕圈的复古小火车</a></b><br><sub>GLM 5.4 · @Smartpigai · 🔖 3</sub><br>红色蒸汽小火车绕着层叠卡纸做的山谷跑，经过松林、河流和村庄，像移轴拍的微缩模型。用 GLM-5.4 搭配开源的 Papercraft Skill 做成，仓库链接在评论区。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ivanfioravanti-916153&amp;lang=zh">立体翻页书里的日本之旅</a></b><br><sub>GLM 5.4 · @ivanfioravanti · 🔖 11</sub><br>木桌上的立体书每翻一页就弹起一处纸雕景观，有东京天际线、富士山和雪山，还能点开小知识卡。GLM 5.4 开到最高推理强度做出来。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=niklaslenz_ai-071003&amp;lang=zh">数字和字符拼出的赛博港口</a></b><br><sub>GLM 5.4 · @niklaslenz_ai · ♥ 18</sub><br>数字拼成的月亮挂在霓虹吊臂上空，灯塔光束来回扫动，水面映出整座港口。GLM-5.4 只凭一条提示词跑了 2 小时 40 分钟做成，没有手动修改。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/atomtanstudio/status/2124846366862327960"><img src="https://pbs.twimg.com/amplify_video_thumb/2124845921376800768/img/vrHbLy6zecSytLIv?format=webp&amp;name=small" alt="戴礼帽的霸王龙骑高轮车逛伦敦" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=atomtanstudio-327960&amp;lang=zh">戴礼帽的霸王龙骑高轮车逛伦敦</a></b><br><sub>GLM 5.4 · @atomtanstudio · ♥ 4</sub><br>戴礼帽的绿色霸王龙在满月下蹬车穿过亮灯的街铺。这是 GLM-5.4 写的 SVG 动画；车把起初装错了地方，看过作者以前的一段成片后，它逐帧比对改了过来。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🪞 让 AI 讲自己

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mikeluan123-980521&amp;lang=zh">Z 字吉祥物唱出身世的拼贴风 MV</a></b><br><sub>GLM 5.4 · @mikeluan123 · 🔖 74</sub><br>Z 字形小吉祥物翻看资料、站上地球，用第一人称唱自己的故事，歌词一句句打在画面下方，整片是带纸纹的拼贴画风。画面由 GLM-5.4 用 HTML Canvas 画成，歌也是它构思的，再交给 Suno 生成。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/fenderespn4/status/2124916359822000444"><img src="https://pbs.twimg.com/amplify_video_thumb/2124915770484461568/img/tQdKlVfWLj_rWgZ1?format=webp&amp;name=small" alt="GLM给自己做的吉祥物MV" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fenderespn4-000444&amp;lang=zh">GLM给自己做的吉祥物MV</a></b><br><sub>GLM 5.4 · @fenderespn4 · 🔖 6</sub><br>一支两分多钟的竖屏扁平动效 MV，Z 字形吉祥物从篝火旁一路走到神殿和夜空。作者只提了一句话，GLM 5.4 用 HTML 画布写了四个多小时代码做出来，歌曲用 Suno 生成。</td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
