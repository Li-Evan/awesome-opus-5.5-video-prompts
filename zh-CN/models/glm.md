# 智谱 GLM

[← 全部模型](../../README.zh-CN.md) · [English](../../models/glm.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=glm&lang=zh)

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

## 社区案例（21）

### ✨ 动效设计与作品集

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1AoUpzVEG6/"><img src="https://i1.hdslb.com/bfs/archive/9341f526994bed7f3064b6db1cf4718d4b9c6858.jpg@640w.webp" alt="15 秒大胆动态排版作品集" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1aoupzveg6&amp;lang=zh">15 秒大胆动态排版作品集</a></b><br><sub>GLM 5.4 · @喵呜你个喵喵丶 · ♥ 2 · <a href="https://www.bilibili.com/video/BV1AoUpzVEG6/">提示词 ↗</a></sub><br>15 秒动态图形短片，超大单词外面围着一圈文字，底色是高饱和纯色。GLM-5.4 按一段开放式的作品集要求生成，视频简介里附了完整提示词。</td><td width="50%"></td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1uHUHzEEb4/"><img src="https://i2.hdslb.com/bfs/archive/2ba382768f2a80bcbb61eb7b1090963ab63a86f4.jpg@640w.webp" alt="用 Blender 重现《清明上河图》" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1uhuhzeeb4&amp;lang=zh">用 Blender 重现《清明上河图》</a></b><br><sub>GLM 5.4 · @Doubt-Fact · 🔖 2</sub><br>从泛黄画卷过渡到立体的宋代街市，有拱桥、船只、城门和热闹的店铺。GLM-5.4 在 ZCode 里用 Blender 建模、渲染并剪辑，约 2 小时，消耗约 4800 万 token。</td><td width="50%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1wQ1azoENf/"><img src="https://i1.hdslb.com/bfs/archive/dc4d578487faad488166e5ef1fd6da1b0b11af65.jpg@640w.webp" alt="572 枚瓷片随歌词变形的同人 MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1wq1azoenf&amp;lang=zh">572 枚瓷片随歌词变形的同人 MV</a></b><br><sub>GLM 5.4 · @v拉斐尔v · 🔖 31</sub><br>Mili《world.execute(me);》的非官方同人 MV，Z.ai 字标切成 572 块瓷片，随歌词拼出圆点、波形、爱心和小动物，舞台是编程智能体自己的工作界面。GLM-5.4 用 skia-python 逐帧绘制、ffmpeg 合成，用时近 6 小时。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1UUyRzPEaT/"><img src="https://i2.hdslb.com/bfs/archive/e7730d95bd14b648078d5bc5a70651b24a6d0919.jpg@640w.webp" alt="讲 AGI 末日概率的代码动画 MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1uuyrzpeat&amp;lang=zh">讲 AGI 末日概率的代码动画 MV</a></b><br><sub>GLM 5.4 · @酷睿-i5 · 🔖 38</sub><br>关于 AGI 的代码 MV：从笑脸切到讲神经网络前向、反向传播的大字，再到占满屏幕的红色 P(doom) 数值。GLM-5.4 照着参考视频在一轮对话里完成，跑了约 8 小时。</td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/superalesha/status/2124930242972156027"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2124930130640318464/pu/img/tGfZLOCkmcBQ9uRd?format=webp&amp;name=small" alt="晶体焦散与烛光下的镜面变形画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=superalesha-156027&amp;lang=zh">晶体焦散与烛光下的镜面变形画</a></b><br><sub>GLM 5.4 · @superalesha · 🔖 35</sub><br>一个场景是方解石晶体把光一分为二，旁边立着裂纹冰块；另一个是烛光下的扭曲画作，在镜面圆柱里还原成清晰图案。GLM-5.4 在 OpenCode 里写成两个零依赖的 WebGL2 网页。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ivanfioravanti-691814&amp;lang=zh">体素死神骑南瓜怪兽巡游墓园</a></b><br><sub>GLM 5.4 · @ivanfioravanti · 🔖 17 · <a href="https://x.com/ivanfioravanti/status/2124793951546691814">提示词 ↗</a></sub><br>月光下的体素墓园里，死神骑着南瓜怪兽绕场。GLM 5.4 自己做了动画骨架，还截图自查修 bug，后续按要求用 Web Audio 合成整套配乐和音效。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Smartpigai/status/2127050182949011562"><img src="https://pbs.twimg.com/amplify_video_thumb/2127049813757952000/img/y-VdS2IhiFr-t5oV?format=webp&amp;name=small" alt="纸艺山谷里绕圈的复古小火车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=smartpigai-011562&amp;lang=zh">纸艺山谷里绕圈的复古小火车</a></b><br><sub>GLM 5.4 · @Smartpigai · 🔖 3</sub><br>红色蒸汽小火车绕着层叠卡纸做的山谷跑，经过松林、河流和村庄，像移轴拍的微缩模型。用 GLM-5.4 搭配开源的 Papercraft Skill 做成，仓库链接在评论区。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ivanfioravanti-916153&amp;lang=zh">立体翻页书里的日本之旅</a></b><br><sub>GLM 5.4 · @ivanfioravanti · 🔖 11</sub><br>木桌上的立体书每翻一页就弹起一处纸雕景观，有东京天际线、富士山和雪山，还能点开小知识卡。GLM 5.4 开到最高推理强度做出来。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=itsmeajaykv-477050&amp;lang=zh">Three.js 灯塔小屋，能换打光、看线框</a></b><br><sub>GLM 5.4 · @ItsmeAjayKV · 🔖 3</sub><br>一座灯塔和旁边的小屋，可以切换几种打光，也能切到线框视图。作者说这是 GLM 5.4 一次写成的纯代码场景，没调用工具，也没用外部素材。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=niklaslenz_ai-071003&amp;lang=zh">数字和字符拼出的赛博港口</a></b><br><sub>GLM 5.4 · @niklaslenz_ai · ♥ 18</sub><br>数字拼成的月亮挂在霓虹吊臂上空，灯塔光束来回扫动，水面映出整座港口。GLM-5.4 只凭一条提示词跑了 2 小时 40 分钟做成，没有手动修改。</td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/louszbd/status/2124763783805694457"><img src="https://pbs.twimg.com/amplify_video_thumb/2124763337292746752/img/tqEBYrrlPZhyaXdd?format=webp&amp;name=small" alt="积木世界里收集金砖的小游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=louszbd-694457&amp;lang=zh">积木世界里收集金砖的小游戏</a></b><br><sub>GLM 5.4 · @louszbd · 🔖 115</sub><br>积木风小游戏 Brickwild：小人在有房子和灯塔的小岛上收集金色积木，集齐后前往发射台。作者上手 GLM-5.4 第一天就做出来了。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV15Vykz6EHC/"><img src="https://i2.hdslb.com/bfs/archive/01d815afdc59efd6b3ae11e3b692fa5560b2d1a1.jpg@640w.webp" alt="纯代码 3D 鹈鹕在夕阳海岸骑车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv15vykz6ehc&amp;lang=zh">纯代码 3D 鹈鹕在夕阳海岸骑车</a></b><br><sub>GLM 5.4 · @星柳阴光 · 🔖 46</sub><br>「鹈鹕骑车」测试的 3D 版，先特写塞满东西的车篮和车身，再沿着夕阳下的海边公路骑行。GLM-5.4 纯靠代码做了十个半小时。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1G31dzGEew/"><img src="https://i2.hdslb.com/bfs/archive/443ee02506e3d70802a386ad8ad8e588b895c007.jpg@640w.webp" alt="写实风鹈鹕在海边栈道骑车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1g31dzgeew&amp;lang=zh">写实风鹈鹕在海边栈道骑车</a></b><br><sub>GLM 5.4 · @幕彦 · 🔖 9 · <a href="https://www.bilibili.com/video/BV1G31dzGEew/">提示词 ↗</a></sub><br>鹈鹕蹬着带车篮的墨绿自行车沿海边栈道前行，多角度展示，光线柔和。作者发现 GLM-5.4 悄悄升级后，让它写了这个 HTML5 页面，用时 28 分钟。</td><td width="50%" valign="top"><a href="https://x.com/atomtanstudio/status/2124846366862327960"><img src="https://pbs.twimg.com/amplify_video_thumb/2124845921376800768/img/vrHbLy6zecSytLIv?format=webp&amp;name=small" alt="戴礼帽的霸王龙骑高轮车逛伦敦" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=atomtanstudio-327960&amp;lang=zh">戴礼帽的霸王龙骑高轮车逛伦敦</a></b><br><sub>GLM 5.4 · @atomtanstudio · ♥ 4</sub><br>戴礼帽的绿色霸王龙在满月下蹬车穿过亮灯的街铺。这是 GLM-5.4 写的 SVG 动画；车把起初装错了地方，看过作者以前的一段成片后，它逐帧比对改了过来。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1ea1vzzezi&amp;lang=zh">纯代码绘制的火柴人横版动作游戏</a></b><br><sub>GLM 5.4 · @Oo觞寒oO · 🔖 4</sub><br>火柴人在夜色横版关卡里挥舞各种兵器打斗，带菜单和血条。ZCode 里的 GLM-5.4 包揽策划、程序和美术，不用任何图片素材，在 Godot 里干了一整天。</td><td width="50%"></td>
</tr>
</table>

### 🪞 让 AI 讲自己

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV15TySzoE47/"><img src="https://i0.hdslb.com/bfs/archive/5851d6e98488ef53a6ce30e4176cae9140e0d02b.jpg@640w.webp" alt="模型独白：从黑暗里想象太阳" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv15tyszoe47&amp;lang=zh">模型独白：从黑暗里想象太阳</a></b><br><sub>GLM 5.4 · @随大飞 · 🔖 9</sub><br>第一人称独白：只从文字里认识阳光的模型，在全黑中一点点造出一个太阳。GLM-5.4 写了约 3000 行代码，包办着色器画面、无采样合成配乐、排版和系统语音旁白。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mikeluan123-980521&amp;lang=zh">Z 字吉祥物唱出身世的拼贴风 MV</a></b><br><sub>GLM 5.4 · @mikeluan123 · 🔖 74</sub><br>Z 字形小吉祥物翻看资料、站上地球，用第一人称唱自己的故事，歌词一句句打在画面下方，整片是带纸纹的拼贴画风。画面由 GLM-5.4 用 HTML Canvas 画成，歌也是它构思的，再交给 Suno 生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1pk1nzfegk&amp;lang=zh">模型追问亏欠，河灯铺满夜色</a></b><br><sub>GLM 5.4 · @随大飞</sub><br>读过无数亏欠故事的模型反过来发问，画面里有汉字雨、打给妈妈又删掉的消息，还有河上七千多盏灯。GLM-5.4 用 3073 行代码包办画面、合成配乐和语音旁白。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1B4yXz6EUE/"><img src="https://i1.hdslb.com/bfs/archive/efa107383894b65b2da9183df2f95d31b3851674.jpg@640w.webp" alt="GLM 自我介绍并揭秘制作过程" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1b4yxz6eue&amp;lang=zh">GLM 自我介绍并揭秘制作过程</a></b><br><sub>GLM 5.4 · @幕彦 · 🔖 11 · <a href="https://www.bilibili.com/video/BV1B4yXz6EUE/">提示词 ↗</a></sub><br>GLM-5.4 用大字排版和智能体示意图介绍自己，最后切到代码编辑器和时间线，展示本片是怎么做出来的。high 思考强度下跑了约 2 小时。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/fenderespn4/status/2124916359822000444"><img src="https://pbs.twimg.com/amplify_video_thumb/2124915770484461568/img/tQdKlVfWLj_rWgZ1?format=webp&amp;name=small" alt="GLM给自己做的吉祥物MV" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fenderespn4-000444&amp;lang=zh">GLM给自己做的吉祥物MV</a></b><br><sub>GLM 5.4 · @fenderespn4 · 🔖 6</sub><br>一支两分多钟的竖屏扁平动效 MV，Z 字形吉祥物从篝火旁一路走到神殿和夜空。作者只提了一句话，GLM 5.4 用 HTML 画布写了四个多小时代码做出来，歌曲用 Suno 生成。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1bhCPzSEFF/"><img src="https://i1.hdslb.com/bfs/archive/c4263f3ae9c0023bfc2c1cdec459e23801f3242a.jpg@640w.webp" alt="同一群粒子串起提问到行动全程" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1bhcpzseff&amp;lang=zh">同一群粒子串起提问到行动全程</a></b><br><sub>GLM 5.4 · @我是个BUG · 🔖 1</sub><br>68 秒不切镜头：同一团粒子从深夜的一个提问出发，接连变形进入理解、推理、创造和行动四章。GLM-5.4 写出 Canvas 画面和 Web Audio 配乐，约 4 小时、约 14.5 美元，作者注明是非官方习作。</td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
