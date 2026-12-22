# Gemini Omni（Gemini Omni）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/gemini-omni.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=gemini-omni&lang=zh)

> 谷歌的视频模型，可以边聊边改画面。单次生成 3–15 秒有声视频，最长可续到 30 秒。

| | |
|---|---|
| **最新版本** | 1.2 Flash |
| **发布时间** | 2026-11-05 |
| **状态** | 可用 |
| **厂商** | 谷歌 |
| **哪里能用** | Gemini App、Flow、Google Vids；Gemini API（仅付费层） |
| **价格** | API $0.023/秒（360p）到 $0.209/秒（4K），720p 约 $0.07 |
| **单条时长** | 3–15 秒，可续到 30 秒 |
| **分辨率** | 360p、720p；1080p、4K 为放大输出 |
| **声音** | 对白、配乐、音效 |
| **输入方式** | 纯文字, 图生视频, 多参考素材, 视频输入与编辑 |

欧洲经济区、瑞士和英国不能编辑或续写上传的视频。生成结果都带 SynthID 隐形水印。

## Gemini Omni 提示词怎么写

**公式**

```text
[景别和运镜]：[主体]在[地点][动作]。[光线和风格]。
[0-5s] [第一段]
[5-10s] [第二段]
声音：["台词"]，[环境声]，[配乐，或不要]。
Single continuous shot, no scene cuts.
（要多镜头就删掉上一行；整段最好译成英文提交）
```

**要这样写**

- 默认会切好几个镜头；要单镜头就写明一镜到底、不切镜。
- 改片指令写短一点，末尾加 Keep everything else the same。
- 想要什么声音要写出来，尤其是配乐。
- 节奏可以直接用话说，也可以用 [0-5s]、[5-10s] 这样的时间码。
- 招牌和画面文字要写明内容，并加引号。
- 用文字说明每张参考图、每段参考视频干什么用。

**别这样写**

- 改片指令别写太细，容易连没让改的地方也动了。
- 别再用 <FIRST_FRAME>、<IMAGE_REF_0> 这类旧标签。
- 要求精细时别用中文写，官方只完整支持英文。
- 别指望传音频做参考或改配音，目前都不支持。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**一镜到底，两个时间段，声音写清楚。**

```text
Low tracking shot following a red toy train around a breakfast table, morning side light, shallow depth of field. Single continuous shot, no scene cuts.
[0-5s] The train passes a cereal bowl as a spoon clinks against it.
[5-10s] It stops beside a mug and a child's hand taps it forward again.
Audio: small wheels on wood, a kettle hissing in the background, no music.
```

**对话改片：只提一处改动，其余保持原样。**

```text
Turn the afternoon into an overcast evening and switch on the street lamps. Keep everything else the same.
```

[官方提示指南 ↗](https://ai.google.dev/gemini-api/docs/omni#prompt-guide) · [Gemini Omni ↗](https://deepmind.google/models/gemini-omni/)

## 官方公开、可直接复制的提示词

### 黏土定格讲解蛋白质折叠

两行写清主题、材质、限制（不出现手）和准确性要求；笔记本里配了高思考级别。

```text
    claymation explainer of protein folding, everything is made out of clay,
    no hands, stop motion, accurate
```

<details><summary>中文译文</summary>

```text
用黏土动画讲解蛋白质折叠，所有东西都用黏土做成，不出现手，定格动画，内容准确
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 用 26 件奇特物品演示字母表

结构化需求：每个字母一件物品、配下三分之一字幕条、按帧控制节奏，并指定配乐。

```text
    The video shows items of the alphabet. An unusual item starting with each
    letter is shown sitting on a table (like a Capybara for C, disco globe for D
    and Lava Lamp for L). Show 3 to 5 letters at the same time, then move to the
    next group. All 26 letters must be represented by 26 items with matching lower
    thirds displaying the letter. Rapid fire, roughly 9 frames per item at 24FPS.
    Accompanied by calm smooth music.
```

<details><summary>中文译文</summary>

```text
视频展示字母表主题的物品。每个字母对应一件不寻常的物品，摆在桌上（比如 C 是水豚（Capybara）、D 是迪斯科球（disco globe）、L 是熔岩灯（Lava Lamp））。每次同时展示 3 到 5 个字母，然后换下一组。26 个字母必须用 26 件物品全部呈现，并配有显示该字母的对应下三分之一字幕条。快节奏切换，24FPS 下每件物品约 9 帧。配以舒缓流畅的音乐。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 雪中女子撑开黄色雨伞

用方括号时间码把一个手持长镜头分成两个节拍。

```text
[0-3s] A continuous handheld shot of a woman in a red coat standing still on a snowy city sidewalk looking forward. [3-6s] She slowly opens a bright yellow umbrella as soft snowflakes fall around her.
```

<details><summary>中文译文</summary>

```text
[0-3s] 连续的手持镜头：一位穿红色外套的女子静静站在积雪的城市人行道上，目视前方。[3-6s] 她缓缓撑开一把亮黄色的伞，柔软的雪花在她身边飘落。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 赛博朋克街角的竖屏霓虹雨

先写地点、光、倒影和飞行器，最后点明镜头类型；9:16 画幅同时在 API 调用里设置。

```text
    A futuristic cyberpunk street corner at night with glowing neon rain, reflections on
    wet pavement, and flying vehicles passing overhead. Cinematic vertical establishing shot.
```

<details><summary>中文译文</summary>

```text
夜晚一处未来感十足的赛博朋克街角，霓虹雨闪着光，湿漉路面上映着倒影，飞行器从头顶掠过。电影感的竖屏定场镜头。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 营火旁的巫师帽小狗与护目镜猫头鹰

用自然语言按顺序指派四张参考图（两个角色、两件配饰），不需要特殊标签。

```text
    In a single unbroken scene around a twilight campfire in a forest, use the provided
    images as character and wardrobe references: the golden retriever puppy from the first
    reference image is wearing the starry blue wizard hat from the second reference image,
    and the brown owl from the third reference image is wearing the brass steampunk goggles
    from the fourth reference image. Both characters sit happily together as embers float
    into the evening sky. Do not use the reference images as literal starting frames.
```

<details><summary>中文译文</summary>

```text
在黄昏森林营火旁的一个不间断场景中，把所给图片用作角色和服装参考：第一张参考图里的金毛幼犬戴着第二张参考图里带星星的蓝色巫师帽，第三张参考图里的棕色猫头鹰戴着第四张参考图里的黄铜蒸汽朋克护目镜。两个角色开心地坐在一起，火星飘向夜空。不要把参考图直接用作起始帧。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 把参考图变成书房墙上的画

参考图生视频：把参考图当作新房间墙上的一幅画，并说明它不是首帧。

```text
A continuous handheld shot moving slowly through a cozy Victorian study with warm fireplace lighting. Hanging framed on the wooden wall is a painting depicting the exact scene from the reference image. Do not use the reference image as the literal starting frame.
```

<details><summary>中文译文</summary>

```text
一个连续的手持镜头缓缓穿过一间温馨的维多利亚风格书房，壁炉光线温暖。木墙上挂着一幅装框的画，画的正是参考图中的场景。不要把参考图直接用作起始帧。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 洞穴内的循环光影过渡

把同一张图同时作为首帧和尾帧传入，让光影变化可以循环。

```text
Use the first image as the starting frame and the second image as the ending frame for a smooth continuous looping light transition inside the cavern.
```

<details><summary>中文译文</summary>

```text
把第一张图片用作起始帧，第二张图片用作结束帧，在洞穴内做一段流畅连续、可循环的光影过渡。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 跑车减速，旅人在路边挥手

续写上一段视频，用参考图引入新角色，同时重申沿用完全相同的机位。

```text
[0-10s] The single continuous tracking shot continues unbroken from the exact same camera perspective behind the car. The silver sports car gently slows down near the shoulder of the road as the traveler from the reference image with her yellow backpack comes into view by the railing and waves cheerfully.
```

<details><summary>中文译文</summary>

```text
[0-10s] 同一个连续的跟拍镜头从车后方完全相同的机位不间断地延续。银色跑车在靠近路肩处缓缓减速，这时参考图中那位背着黄色背包的女旅人出现在护栏旁，开心地挥手。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 把车改成金属蓝

对话式编辑：只说要改的那一点，并要求其余保持不变。

```text
Change the car color to metallic blue. Keep everything else the same.
```

<details><summary>中文译文</summary>

```text
把车的颜色改成金属蓝。其他一切保持不变。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 每碰一次镜子就换画风

第二轮编辑按画面里的动作触发，而不是按时间码；第一段视频让她在 0:05、0:07、0:08、0:09 触碰镜子。

```text
The style of the video changes every time the person touches the mirror
```

<details><summary>中文译文</summary>

```text
每当这个人触碰镜子，视频的风格就改变一次
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 像素机器人举起灯笼

对生成的像素风静帧做图生视频：只要求动作和飘动的晶尘。

```text
Animate the robot raising its lantern high as shimmering crystal dust swirls gently around the cavern.
```

<details><summary>中文译文</summary>

```text
让机器人高高举起灯笼，闪着微光的晶尘在洞穴中轻轻旋舞。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 无人声无字幕的静谧营火

把不要的人声和画面文字直接写成 No 开头的否定句放进提示词。

```text
A peaceful campfire glowing softly in a misty forest at dusk. No dialogue or voiceover. No text overlay on screen.
```

<details><summary>中文译文</summary>

```text
暮色中薄雾笼罩的森林里，一堆营火静静散发着柔和的光。不要对白或旁白。画面上不要叠加任何文字。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

## 社区案例（9）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=krevixai-640919&amp;lang=zh">黑手套凌空调出一杯咖啡</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 135</sub><br>纯黑背景里，戴黑手套的双手把飞溅的咖啡、牛奶和一团奶泡收进杯中，适合放在咖啡店官网。做法是把分镜图传进 Gemini Omni，提示词在帖子串里。</td><td width="33%" valign="top"><a href="https://x.com/KrevixAi/status/2101930638022410525"><img src="https://pbs.twimg.com/amplify_video_thumb/2101930263722795009/img/2uKVaBLcYKHITR-W.jpg" alt="汽修店宣传短片：从刹车到展台" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=krevixai-410525&amp;lang=zh">汽修店宣传短片：从刹车到展台</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 265</sub><br>戴手套的手装刹车盘、打理白车车头，最后红色轿跑在展台上亮相，是给汽修店用的短视频模板。做法是把分镜图传进 Gemini Omni，再配上帖子串里的提示词。</td><td width="33%"></td>
</tr>
</table>

### 🎬 叙事短片与电影感

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Gorden_Sun/status/2118541880136991028"><img src="https://pbs.twimg.com/amplify_video_thumb/2118541472677150720/img/1FX7OzZ3ZzaaAHqZ.jpg" alt="下雪天的动画女子居家日常" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gorden_sun-991028&amp;lang=zh">下雪天的动画女子居家日常</a></b><br><sub>Gemini Omni 1.2 · @Gorden_Sun · 🔖 106</sub><br>柔和的动画镜头：下雪天女子站在窗边，又光脚踩上木地板。作者用 Gemini Omni 1.2 制作，认为有 Seedance 2.0 的九成水平，快很多也便宜很多，但审核很严。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/FlowbyGoogle/status/2085812758726262812"><img src="https://pbs.twimg.com/amplify_video_thumb/2085812238871605248/img/nCj0eSyVF1LxUWV4.jpg" alt="绿幕动作戏换成新角色场景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=flowbygoogle-262812&amp;lang=zh">绿幕动作戏换成新角色场景</a></b><br><sub>Gemini Omni · @FlowbyGoogle · 🔖 331</sub><br>Google Flow 官方给的两步做法：先把动作戏当绿幕表演生成出来，再让 Gemini Omni 沿用动作和运镜，换上新角色和走廊场景。帖子里给了改片提示词的开头。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Tao100086/status/2130630939667787945"><img src="https://pbs.twimg.com/amplify_video_thumb/2130629589085130752/img/o2pTIRO2e7LCHrCy.jpg" alt="滚动网页看臊子面一步步做好" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tao100086-787945&amp;lang=zh">滚动网页看臊子面一步步做好</a></b><br><sub>Gemini Omni 1.2 · @Tao100086 · 🔖 702</sub><br>页面往下滚，面团甩成宽面，最后变成一碗山西油泼臊子面，思路借自一个走红的可颂网站。先让 Nano Banana 3 在同一机位画好 6 张图，Gemini Omni 1.2 Flash 接出 5 段变形视频，再拆帧绑到画布上随滚轮播放。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/enepty/status/2079459279552286905"><img src="https://pbs.twimg.com/amplify_video_thumb/2079459251907678208/img/IQVbiHOIrtLsSXwC.jpg" alt="剪纸风延时：炒饭摊从开火到爆满" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=enepty-286905&amp;lang=zh">剪纸风延时：炒饭摊从开火到爆满</a></b><br><sub>Gemini Omni · @enepty · 🔖 824</sub><br>泛黄的地图纸上，贴纸风厨师炒起印尼炒饭，小摊搭好，人群顺着虚线路线涌来，很快坐满了。作者用 Gemini 生成，并公开了文字提示词。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/kodama_aiojisan/status/2124344622327689338"><img src="https://pbs.twimg.com/amplify_video_thumb/2124331335510810624/img/Bd-g0bS7cvDJ3yiC.jpg" alt="Blender 画面变黄昏东京航拍" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kodama_aiojisan-689338&amp;lang=zh">Blender 画面变黄昏东京航拍</a></b><br><sub>Gemini Omni 1.2 · @kodama_aiojisan · 🔖 2.3k</sub><br>黄昏时分掠过亮灯高楼、飞向东京塔的航拍：先在 Colab 上用 Blender 渲染，再交给 Gemini Omni 1.2 Flash 生成，全程在 Antigravity 里完成。画面标注了日本 PLATEAU 城市模型。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/leaf_sanren/status/2126944249136730359"><img src="https://pbs.twimg.com/amplify_video_thumb/2126733066127499264/img/LyjNITzjS6Fc_fnj.jpg" alt="维港穿越机航拍的两版对比" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leaf_sanren-730359&amp;lang=zh">维港穿越机航拍的两版对比</a></b><br><sub>Gemini Omni · @leaf_sanren · 🔖 1.4k</sub><br>两条维港夜景航拍用同一套地图数据和 Colab 显卡：能看参考视频动态的 Antigravity 让镜头贴水疾飞再猛然拉升，只能抽帧看图的 Claude Code 版则又平又慢。Blender 预演再由 Gemini Omni 转成实拍质感，帖子给出相机参数和提示词。</td><td width="33%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/KrevixAi/status/2094338682324938835"><img src="https://pbs.twimg.com/amplify_video_thumb/2094338550841958400/img/MW0YK48BnI2b8SHX.jpg" alt="折纸展开，毛坯房变成客厅" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=krevixai-938835&amp;lang=zh">折纸展开，毛坯房变成客厅</a></b><br><sub>Gemini Omni · @KrevixAi · 🔖 187</sub><br>戴手套的手一拉，墙面像折纸一样层层展开，水泥毛坯房变成亮着灯带的客厅。把改造前后两张照片传进 Gemini Omni，提示词在帖子串里。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
