# Luma Ray（Luma Ray）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/luma-ray.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=luma-ray&lang=zh)

> 最拿手的是改造实拍视频（最长 20 秒），能保住人物动作和表情，用关键帧控制效果；也能用文字或图片生成 5 或 10 秒的无声视频。

| | |
|---|---|
| **最新版本** | Ray3.2 |
| **发布时间** | 2026-06-09 |
| **状态** | 可用 |
| **厂商** | Luma AI |
| **哪里能用** | lumalabs.ai 网页版、Luma API |
| **价格** | 按积分扣费，月费 30–300 美元；720p 5 秒扣 100 积分 |
| **单条时长** | 5 或 10 秒；改视频最长 20 秒 |
| **分辨率** | 360p–1080p，支持 HDR 和 EXR |
| **声音** | 文生、图生没有声音；改视频保留原声 |
| **输入方式** | 纯文字, 图生视频, 视频输入与编辑 |

Luma 已弃用旧的 Dream Machine 和 Ray2。

## Luma Ray 提示词怎么写

**公式**

```text
改实拍：
[成片画面：主体、场景、材质、光线、风格]。其他内容保持不变，包括人物身份、姿势和光线。
文生或图生：
[景别和运镜]，[主体][动作]，[场景]，[光线]，[氛围]。
```

**要这样写**

- 直接描述结果，比如“群山上方是紫色的天空”。
- 结尾写明哪些不能动：人物长相、姿势、光线。
- 关键帧用自己素材里抽出的画面改出来。
- 提示词已经写得很细时，把 Enhance 关掉。
- 文生、图生时先写景别和运镜。

**别这样写**

- 别下指令，比如“把天空改成紫色”。
- 改视频时别用“然后”“逐渐”“慢慢”这类时间词。
- 别写“不要”“没有”，直接写想要什么。
- 别拿抖得厉害、动作太快、太暗、发糊或人挤人的素材去改。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**文生视频：先运镜，再主体、动作、场景、光线和氛围。**

```text
Slow push-in on a courier in a mustard rain jacket checking a paper map under a flickering station sign, wet platform, cold blue evening light with one warm lamp, quiet and tense.
```

**改视频：描述改完后的画面，结尾写保留什么。**

```text
A 1970s diner painted in thick gouache: teal booths, cream tile, amber ceiling lamps, visible brush strokes on every surface. Preserve all other elements including subject identity, pose, and camera movement.
```

[官方提示指南 ↗](https://lumalabs.ai/learning-center/articles/ray-3-2-video-to-video) · [Luma Ray ↗](https://lumalabs.ai/ray)

## 社区案例（12）

### 🎬 叙事短片与电影感

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1980729576624927193"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1980729553585643520/pu/img/UZSNn04K_UtFVxFt.jpg" alt="独行骑手驶入荒漠废弃加油站" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-927193&amp;lang=zh">独行骑手驶入荒漠废弃加油站</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 61</sub><br>黄昏时分，骑手沿开裂的公路驶来，停在锈迹斑斑的加油站，最后摘下头盔露出脸。Luma Ray3 生成，帖子里有完整提示词。</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1990166757470883852"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1990166737090744321/pu/img/YCiVSXysX_XbNdIo.jpg" alt="雨夜贩卖机旁的机械面孔女子" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-883852&amp;lang=zh">雨夜贩卖机旁的机械面孔女子</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 50</sub><br>戴金属面甲的女子倚在发光的贩卖机旁，湿漉漉的街面映着霓虹，远处有人影走过。Luma Ray3 生成，帖子里附提示词。</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1995602579452014659"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1995602555728977920/pu/img/grZx-b0TsK8xkzja.jpg" alt="天台上的佩刀少女俯瞰霓虹之城" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-014659&amp;lang=zh">天台上的佩刀少女俯瞰霓虹之城</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 22</sub><br>长发少女背着发光的刀站在天台边，镜头从背后缓缓推近，绯红天空下是布满无人机和巨幅屏幕的未来东京。Luma Ray3 生成，帖子里有提示词。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1976203498409595244"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1976203479849816064/pu/img/jzetLVAasXxlDnta.jpg" alt="夕阳天台花瓣中的少年少女" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-595244&amp;lang=zh">夕阳天台花瓣中的少年少女</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 16</sub><br>水彩质感的天台上，少年少女侧身而立，花瓣飘过、光斑闪烁，镜头轻轻推近。用 Luma Ray3 按帖子里的提示词生成。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ShadeLurk/status/2000998102724120889"><img src="https://pbs.twimg.com/amplify_video_thumb/2000997613475434496/img/q_EP-t__iXhV4JK5.jpg" alt="穿越机视角追拍高速飞行机甲" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=shadelurk-120889&amp;lang=zh">穿越机视角追拍高速飞行机甲</a></b><br><sub>Luma Ray 3 · @ShadeLurk · 🔖 75</sub><br>人形战斗机器人喷射翻滚、倾泻导弹，镜头像穿越机一样从身后紧追。用 Luma Ray3 生成，帖子里给出按镜头、动作、特效、氛围、技术分项写的提示词。</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1997776903948640373"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1997776882788417536/pu/img/ySdfXWKL7U1mqNxB.jpg" alt="黑色摩托在空城街头被装甲车追击" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-640373&amp;lang=zh">黑色摩托在空城街头被装甲车追击</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 63</sub><br>黑色摩托擦着火花过弯，装甲车队紧追不舍，随后镜头切到俯瞰路口的航拍。用 Luma Ray3 生成，帖子附完整追车提示词。</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1971247091688083833"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1971247071282794497/pu/img/QJZMltKAmMQlxyMB.jpg" alt="巨大毛笔字砸向孤身剑士" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-083833&amp;lang=zh">巨大毛笔字砸向孤身剑士</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 46</sub><br>披风剑士拄剑立于残破战场，墨色速度线向外炸开，大号毛笔字轰然拍进画面，像漫画放大招。Luma Ray3 生成，帖子里有提示词。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1986365462217682967"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1986365439811698688/pu/img/mGxNPZxCKcbU1qYO.jpg" alt="冰宫崩裂中浮现 FRACTURE 大字" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-682967&amp;lang=zh">冰宫崩裂中浮现 FRACTURE 大字</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 43</sub><br>晶莹的冰宫缓缓崩塌，冰屑四溅，雾气里浮现出 FRACTURE 字样并向镜头逼近。Luma Ray3 生成，帖子里附提示词。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1987630042185072882"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1987630022648045568/pu/img/pdAnPNmwpzWp5xBm.jpg" alt="日本老街屋顶从黄昏到入夜" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-072882&amp;lang=zh">日本老街屋顶从黄昏到入夜</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 23</sub><br>固定大景俯看瓦顶、晾晒的衣物和远处电车，天色由粉转蓝，灯笼和窗户一盏盏亮起。Luma Ray3 做的延时片段，帖子里附提示词。</td><td width="33%" valign="top"><a href="https://x.com/KanaWorks_AI/status/1968937683415408677"><img src="https://pbs.twimg.com/amplify_video_thumb/1968935212735414273/img/lNXUMJxK8ywjqEEC.jpg" alt="六个模型同画星空天马群" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kanaworks_ai-408677&amp;lang=zh">六个模型同画星空天马群</a></b><br><sub>Luma Ray 3 · @KanaWorks_AI · 🔖 37</sub><br>白色天马群踏着发光的海面冲向星空，分别由 Ray3、可灵 2.1、Hailuo 02、Veo 3、Runway Gen-4 和 Seedance Pro 1 用同一提示词、同一首帧生成，各跑 5 次只放最好的一条。</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1992703471368216816"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1992703452292546561/pu/img/TCbQ8jNWiqP-5iSx.jpg" alt="变色森林里与影子同行" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-216816&amp;lang=zh">变色森林里与影子同行</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 19</sub><br>男子走进雾气弥漫、藤根倒垂的森林，树叶由红变蓝再变绿，前方有像他的影子在游走。Luma Ray3 生成，帖子里有提示词。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1985640685760823708"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1985640664831328256/pu/img/CtHE8PZUh9p1yENN.jpg" alt="日出云海边打坐的年轻僧人" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-823708&amp;lang=zh">日出云海边打坐的年轻僧人</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 16</sub><br>年轻僧人盘坐在崖边，经幡在身旁飘动，小鸟落在附近，脚下云雾填满山谷。Luma Ray3 生成，帖子附提示词。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
