# SkyReels

[← 全部模型](../../README.zh-CN.md) · [English](../../models/skyreels.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=skyreels&lang=zh)

> 用文字、图片或带标签的参考素材生成 3 到 15 秒视频，声音可选，也能续写和改片。V4 只能在线用，开放权重的最新版是 V3。

| | |
|---|---|
| **最新版本** | V4 |
| **发布时间** | 2026-03-27 |
| **状态** | 可用 |
| **厂商** | 昆仑万维（天工） |
| **哪里能用** | skyreels.ai 网页和 API；V3 权重在 Hugging Face |
| **价格** | 每秒 0.08–0.35 美元；带视频输入为 0.15–0.63 美元 |
| **单条时长** | 3–15 秒 |
| **分辨率** | 480p / 720p / 1080p |
| **声音** | 默认关闭，需手动打开；带参考视频时没有声音 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

开源的 V3 支持 1–4 张参考图生视频、视频续写和数字人口播。

## SkyReels 提示词怎么写

**公式**

```text
@image1 里的[人] 在 [@image2 的场景] [做什么]。
镜头：[景别和运镜]。画面：[光线、质感]。
声音（记得打开）：[环境声、音效]。
```

**要这样写**

- 参考素材用 @ 标签指代，并说清每个用来干什么。
- 要声音就打开 sound，默认是关的。
- 不想提示词被自动扩写，就关掉 prompt_optimizer。
- 动作要卡点时，给关键帧图片标上出现的秒数。
- 模仿动作时写清：动作学哪段视频，人和背景用哪张图。
- 用开源 V3 做切镜续写时，开头加 [ZOOM_IN_CUT] 这类标签。

**别这样写**

- 带了参考视频就别指望有声音。
- 参考视频只能给一段，最长 15 秒。
- 网页端中文超过 1000 字会被拒。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**每个标签都用上、各管一样；记得打开声音。**

```text
The woman in @image1 walks through the night market in @image2, stops at a stall and picks up the paper fan from @image3. Handheld medium shot that follows her, warm lantern light. Sounds of chatter and sizzling food.
```

[SkyReels ↗](https://www.skyreels.ai/)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 戴墨镜的猫当救生员

SkyReels V1 的提示词要以“FPS-24, ”开头，因为训练时把帧率当作条件写进了提示词。

```text
FPS-24, A cat wearing sunglasses and working as a lifeguard at a pool
```

<details><summary>中文译文</summary>

```text
FPS-24，一只戴墨镜的猫在泳池边当救生员
```

</details>

<sub>[SkyReels-V1 README](https://github.com/SkyworkAI/SkyReels-V1/blob/cb0ceaa2bef25772ba3096d740922f596b660c17/README.md?plain=1#L141) · [Apache-2.0](https://github.com/SkyworkAI/SkyReels-V1/blob/cb0ceaa2bef25772ba3096d740922f596b660c17/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 带对白标签的四镜头家庭戏

用 &lt;dialogue> 标签把台词分给对应的角色和声音参考，再用 &lt;bgm> 规定音乐在镜头间怎么变。

```text
In an elegantly decorated indoor environment with warm, intimate lighting, two people sit facing each other across a dark wooden table. The camera first focuses on @Actor-0, looking weary, says softly, <dialogue>I’m a little tired, I’m going back to my room to rest.</dialogue>@Audio-0. @Actor-1 sits across from @Actor-0, hands clasped on the table, and says with determination, <dialogue>I will pay a visit to your parents tomorrow.</dialogue>@Audio-1. Then @Actor-0 in another room, by the window, holds her phone to her ear and speaks, <dialogue>Mom, Li Zeting said he’s coming to our house tomorrow.</dialogue>@Audio-0. The scene shifts to another location—a warm-toned home interior, with a red fabric sofa visible in the background. @Actor-2, sitting tensely with phone to her ear, worries, <dialogue>But with our family’s situation, do you think he might look down on us?</dialogue>@Audio-2. <bgm>Soft, sorrowful music plays during the first two shots, transitioning to slow, melancholic tense music for the last two shots.</bgm>
```

<details><summary>中文译文</summary>

```text
在一处装修雅致、灯光温暖私密的室内，两个人隔着一张深色木桌相对而坐。镜头先对准 @Actor-0，她神情疲惫，轻声说：<dialogue>我有点累了，回房间休息了。</dialogue>@Audio-0。@Actor-1 坐在 @Actor-0 对面，双手交握放在桌上，语气坚定地说：<dialogue>我明天会去拜访你的父母。</dialogue>@Audio-1。接着 @Actor-0 在另一个房间的窗边，把手机贴在耳边说：<dialogue>妈，李泽廷说他明天要来我们家。</dialogue>@Audio-0。场景切换到另一处：暖色调的家中，背景里能看到一张红色布艺沙发。@Actor-2 紧张地坐着，手机贴在耳边，担心地说：<dialogue>可就我们家这情况，你说他会不会看不起我们？</dialogue>@Audio-2。<bgm>前两个镜头播放轻柔哀伤的音乐，后两个镜头转为缓慢、忧郁而紧张的音乐。</bgm>
```

</details>

<sub>[SkyReels-V4 technical report](https://arxiv.org/html/2602.21818v3#A1.F6.2) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 两个参考人物照着跳舞

给每份素材分工：图片决定出场的人，视频决定动作和场地。

```text
The medical professional in @image_1 and the curly-haired woman from @image_2 execute the dance movements demonstrated in @video_1, all set within the same stage environment as @video_1.
```

<details><summary>中文译文</summary>

```text
@image_1 中的医护人员和 @image_2 里的卷发女子跳出 @video_1 示范的舞蹈动作，整个画面设在与 @video_1 相同的舞台环境里。
```

</details>

<sub>[SkyReels-V4 technical report](https://arxiv.org/html/2602.21818v3#A1.SS1.SSS2.p3.1) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 两个遮罩分别填入猫和人

把每个遮罩区域对应到具体参考图，模型就知道什么放哪里。

```text
Replace the right mask area in @video_1 with the cat from @image_1 and the left mask area in @video_1 with the woman from @image_2, ensuring a harmonious and natural scene.
```

<details><summary>中文译文</summary>

```text
将 @video_1 右侧遮罩区域替换为 @image_1 中的猫，左侧遮罩区域替换为 @image_2 中的女子，保证画面和谐自然。
```

</details>

<sub>[SkyReels-V4 technical report](https://arxiv.org/html/2602.21818v3#A1.SS2.SSS2.p3.1) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 在路边大石旁添一张长椅

添加物体时写清材质和部件，再借画面里的参照物指定精确位置。

```text
Place a wooden bench with black metal armrests and legs on the grass next to the large rock on the right side of the path in @video_1.
```

<details><summary>中文译文</summary>

```text
在 @video_1 中，把一张带黑色金属扶手和椅腿的木长椅放在小路右侧大石头旁的草地上。
```

</details>

<sub>[SkyReels-V4 technical report](https://arxiv.org/html/2602.21818v3#A1.SS3.SSS1.Px2.p2.1) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 把原视频改成向右摇镜

改运镜只需用标准术语点名运动方式，并指向原视频。

```text
Re-render @video_1 with a Pan Right camera movement.
```

<details><summary>中文译文</summary>

```text
将 @video_1 以向右摇镜的运镜方式重新渲染。
```

</details>

<sub>[SkyReels-V4 technical report](https://arxiv.org/html/2602.21818v3#A1.SS3.SSS2.Px2.p2.1) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 把钻石变形特效迁移到新主体

特效迁移要写清是什么特效、从哪段视频取、用到哪张图上。

```text
Transfer the diamond morphing effect from @video_1 onto the subject in @image_1.
```

<details><summary>中文译文</summary>

```text
把 @video_1 中的钻石变形特效迁移到 @image_1 的主体上。
```

</details>

<sub>[SkyReels-V4 technical report](https://arxiv.org/html/2602.21818v3#A1.SS3.SSS3.Px4.p2.1) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（4）

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=FaKpfEHijOY"><img src="https://i.ytimg.com/vi/FaKpfEHijOY/maxresdefault.jpg" alt="黑暗中被光束照亮的奇异生物" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-fakpfehijoy&amp;lang=zh">黑暗中被光束照亮的奇异生物</a></b><br><sub>SkyReels · @Mauricio Tonon</sub><br>一组安静的奇异生物，有长着蓝色翅膀的龙、双眼发光的狐猴和通体荧光的水母，各自孤零零地待在近乎全黑的画面里。静帧用 Google Imagen 生成，再用 SkyReels 图生视频，作者说一次都没重抽。</td><td width="33%" valign="top"><a href="https://x.com/seiiiiiiiiiiru/status/1894618859099099190"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1894618661274750976/pu/img/BAN23A9WX2XfcFtv?format=webp&amp;name=small" alt="夏日稻田小路上的动漫骑行" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=seiiiiiiiiiiru-099190&amp;lang=zh">夏日稻田小路上的动漫骑行</a></b><br><sub>SkyReels 1 · @seiiiiiiiiiiru · 🔖 53</sub><br>明亮的动漫田园里，背着背包的骑行者沿土路穿过绿色稻田，头顶是高耸的积云，是作者试用 SkyReels V1 网页版做的样片。</td><td width="33%"></td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/SkyReels/status/1914154092324376867"><img src="https://pbs.twimg.com/amplify_video_thumb/1914153315203747841/img/aSSS1K0ryT1rkuX7?format=webp&amp;name=small" alt="碧蓝水面下悠游的海龟长镜头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=skyreels-376867&amp;lang=zh">碧蓝水面下悠游的海龟长镜头</a></b><br><sub>SkyReels 2 · @SkyReels · 🔖 4</sub><br>整整半分钟，镜头一直跟着一只贴着水面下方游动的海龟。SkyReels 用它展示 V2 模型的长视频生成能力。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2034149355540897941"><img src="https://pbs.twimg.com/amplify_video_thumb/2034147258342772740/img/rEAF0BDqYYXiJx2u?format=webp&amp;name=small" alt="盆栽旁来回撞击的牛顿摆" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=artificialanlys-897941&amp;lang=zh">盆栽旁来回撞击的牛顿摆</a></b><br><sub>SkyReels 4 · @ArtificialAnlys · 🔖 6</sub><br>钢珠在桌面牛顿摆上来回撞击，旁边摆着小盆栽，光线柔和。这是 Artificial Analysis 放出的 SkyReels V4 样片。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
