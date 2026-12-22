# GPT（GPT）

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

本列表按官方写法写的语法示例，效果因次而异。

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

## 社区案例（11）

### 🎬 叙事短片与电影感

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/pradeepXkapoor/status/2131778739776401645"><img src="https://pbs.twimg.com/amplify_video_thumb/2131777901209272320/img/xZNtNEXYXfRhn7RQ.jpg" alt="纸艺小船穿过灯笼桥的童话航程" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=pradeepxkapoor-401645&amp;lang=zh">纸艺小船穿过灯笼桥的童话航程</a></b><br><sub>GPT 6.3 · @pradeepXkapoor · 🔖 1.1k</sub><br>红色纸船沿着层叠纸片做的河漂下，穿过挂灯笼的拱桥，驶进玩具般的小镇，孩子举起一颗星星。由 GPT 6.3 Astra 写代码渲染，作者称没用 Blender 和任何现成素材。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/CrazyKaomei/status/2132311549654229183"><img src="https://pbs.twimg.com/amplify_video_thumb/2132311014675013632/img/fCpllU9ATmAB4L6D.jpg" alt="纯代码复刻热门科普频道画风" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=crazykaomei-229183&amp;lang=zh">纯代码复刻热门科普频道画风</a></b><br><sub>GPT 6.3 · @CrazyKaomei · 🔖 270</sub><br>混剪从电机磁场示意图跳到古代船队，再到科幻货运飞船，每段模仿一种科普频道的画风。这是作者开源讲解视频 Skill 的演示，由 GPT-6.3 Astra 纯代码渲染。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/gabrielchua/status/2131510090822029437"><img src="https://pbs.twimg.com/amplify_video_thumb/2131508087584690176/img/lScYyT6puw6QFeeZ.jpg" alt="一只蝴蝶从花丛一路飞到太空" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gabrielchua-029437&amp;lang=zh">一只蝴蝶从花丛一路飞到太空</a></b><br><sub>GPT 6.3 · @gabrielchua · 🔖 433</sub><br>让 GPT-6.3 Astra 跟世界打个招呼，它交出一段红蝴蝶之旅：从阳光下的花丛出发，穿过巨大的黄铜太阳系仪，最后随蝶群飞到夜色中的地球上空。作者称一次成片，并公开了提示词。</td><td width="33%" valign="top"><a href="https://x.com/j4kcdq/status/2131519395314925694"><img src="https://pbs.twimg.com/amplify_video_thumb/2131507674412142592/img/e0kC2RFbm10HNOJD.jpg" alt="水墨中国龙穿行云雾群山" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=j4kcdq-925694&amp;lang=zh">水墨中国龙穿行云雾群山</a></b><br><sub>GPT 6.3 · @j4kcdq · 🔖 256</sub><br>金角黑龙从红日下的水墨群山里扑面而来，身躯卷起时像一笔浓墨。作者称这是 GPT-6.3 Astra 纯用代码做出来的。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/Mulight/status/2132084621676630219"><img src="https://pbs.twimg.com/amplify_video_thumb/2132083896292696065/img/1gZteBCXNKwR3Heg.jpg" alt="用 Blender 复刻苏州东方之门航拍" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mulight-630219&amp;lang=zh">用 Blender 复刻苏州东方之门航拍</a></b><br><sub>GPT 6.3 · @Mulight · 🔖 208</sub><br>上下分屏对照：上面是黄昏时分拍摄苏州东方之门的原片，下面是沿同一航线运镜的三维复刻。作者称只给了 Codex 这段素材，GPT-6.3 十几分钟就在 Blender 里还原出场景和运镜。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Dimillian/status/2132850781275505054"><img src="https://pbs.twimg.com/amplify_video_thumb/2132850451800285184/img/QDinj2zTl_0TVlhw.jpg" alt="室内泳池，水上水下都逼真" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dimillian-505054&amp;lang=zh">室内泳池，水上水下都逼真</a></b><br><sub>GPT 6.3 · @Dimillian · 🔖 192</sub><br>漂满玩具的室内泳池，镜头分别在池边和贴着水面处拍摄，还潜到水下往上看。作者称 GPT-6.3 Astra 先研究参考视频来做走跑跳游的动作，又研究水下摄影来写水下着色器。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/BlendiByl/status/2134358303241384348"><img src="https://pbs.twimg.com/amplify_video_thumb/2134353920612823040/img/Lszzb151mZaIdzWI.jpg" alt="把 AI 视频逐帧还原成 3D 骨骼动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=blendibyl-384348&amp;lang=zh">把 AI 视频逐帧还原成 3D 骨骼动画</a></b><br><sub>GPT 6.3 · @BlendiByl · 🔖 1.3k</sub><br>演示里有巨龙、蜘蛛状怪物和戴手套的拳头，还把 AI 原片和 3D 版放在一起对照。作者先用 Kling 4.5、Seedance 2.6 生成参考视频，再让 GPT-6.3 Astra 在 3D 骨骼上逐帧还原动作。</td><td width="33%" valign="top"><a href="https://x.com/mattshumer_/status/2131474253505573013"><img src="https://pbs.twimg.com/amplify_video_thumb/2131474037519921152/img/wh2qEhDb9W9OmStM.jpg" alt="第一人称爆破游戏，楼体接连崩塌" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mattshumer_-573013&amp;lang=zh">第一人称爆破游戏，楼体接连崩塌</a></b><br><sub>GPT 6.3 · @mattshumer_ · 🔖 10.9k</sub><br>第一人称射击游戏实录：湿漉漉的街道旁，一发发爆破弹把写字楼炸出大缺口、碎块横飞。作者称整个游戏是 GPT-6.3 Astra 一次生成的，并附了可试玩链接。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=re7_ai-497137&amp;lang=zh">HD-2D 像素 RPG：灯火小镇和首领战</a></b><br><sub>GPT 6.3 · @Re7_AI · 🔖 1.7k</sub><br>像素小队穿过灯火小镇和发光森林，接着打一场带行动顺序条的首领战。作者称自己没用过 Godot，靠 GPT-6.3 Astra 和 Nano Banana 3 两天做出了可玩版本。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rionaifantasy-702027&amp;lang=zh">鹦鹉螺号海底冒险游戏预告</a></b><br><sub>GPT 6.3 · @rionaifantasy · 🔖 10</sub><br>改编自凡尔纳《海底两万里》的浏览器 3D 游戏预告：艇内的黄铜仪器、光束中的海蛇、机甲对轰巨型海怪。作者用 GPT 6.3 Astra、Opus 5.6、Gemini 4 和 Tripo 花 17 天做成。</td><td width="33%" valign="top"><a href="https://x.com/benwerner/status/2133045441348440513"><img src="https://pbs.twimg.com/amplify_video_thumb/2133043359346511872/img/_sHsc99oSbyka3mv.jpg" alt="用 AI 视频做动捕的持枪士兵动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=benwerner-440513&amp;lang=zh">用 AI 视频做动捕的持枪士兵动画</a></b><br><sub>GPT · @benwerner · 🔖 957</sub><br>士兵模型在空旷的测试场上举枪瞄准、变换站姿。作者没用动捕服，而是用 Seedance 2.5 生成动作视频，再让 Astra 借助开源 RGB 动捕工具提取动作。</td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
