# 混元视频（HunyuanVideo）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/hunyuan.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=hunyuan&lang=zh)

> 腾讯开源的 8.3B 模型，支持文生视频和图生视频，14GB 显存的显卡就能跑；生成的视频没有声音。

| | |
|---|---|
| **最新版本** | 1.5 |
| **发布时间** | 2025-11-20 |
| **状态** | 可用 |
| **厂商** | 腾讯 |
| **哪里能用** | 开源权重（GitHub、Hugging Face、ComfyUI）；许可证不含欧盟、英国、韩国 |
| **价格** | 权重免费；腾讯云 720p 每秒 0.3 元 |
| **单条时长** | 默认约 5 秒 |
| **分辨率** | 480p 或 720p，可超分到 1080p |
| **声音** | 无声 |
| **输入方式** | 纯文字、图生视频 |

月活超过 1 亿的产品需要另向腾讯申请授权。

## 混元视频 提示词怎么写

**公式**

```text
文生视频：
[主体及外貌]在[地点]先[第一个动作]，然后[下一个动作]。
[景别]，[运镜]，[光线]，[风格]，[氛围]。

图生视频：
[主体怎么动]。[环境怎么动]。[镜头怎么动]。
```

**要这样写**

- 把动作拆成步骤，用“先、接着、然后”排好顺序。
- 情绪写成看得见的细节，比如手在抖、垂下眼睛。
- 说清东西在画面哪个位置，多个人物靠外貌区分。
- 画面里要出现的文字放进引号。
- 细节写足，但每句话要短、要具体。

**别这样写**

- 别只写“难过”“紧张”这类抽象词。
- 别指望有声音，它只出画面。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**中文文生视频：动作按顺序写，招牌文字加引号，再交代景别、运镜和光线。**

```text
旧书店里，戴圆框眼镜、穿灰色开衫的店员站在木梯上。她先踮脚从最高一层抽出一本布面旧书，接着吹掉封面上的灰，然后低头翻开书页，嘴角慢慢上扬。书架旁挂着一块木牌，上面写着“旧书”。中景，镜头缓缓上移，午后暖光从右侧窗户斜照进来，写实风格，安静温暖。
```

**图生视频：只写人怎么动、环境怎么变、镜头怎么动。**

```text
The woman in the red scarf slowly turns her head to the left and blinks. Behind her, the streetlights flicker on one by one. The camera pulls back to show the wet pavement.
```

[官方提示指南 ↗](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/blob/main/assets/HunyuanVideo_1_5_Prompt_Handbook_EN.md) · [HunyuanVideo ↗](https://hunyuan.tencent.com/video/zh)

## 社区案例（8）

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/laszlogaal_/status/1891840450287620604"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1891839299294986242/pu/img/Q5GDk7GBQJcOUjb4?format=webp&amp;name=small" alt="黑白胶片颗粒里，旅人靠窗打盹" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=laszlogaal_-620604&amp;lang=zh">黑白胶片颗粒里，旅人靠窗打盹</a></b><br><sub>HunyuanVideo · @laszlogaal_ · 🔖 17</sub><br>黑白 4:3 画面里，旅人靠着车窗发呆、打盹。全片用 HunyuanVideo 在一张服役五年的普通显卡上本地渲染，再靠自训的粗颗粒 8 毫米胶片 LoRA 和后期调色做出老电影味。</td><td width="33%" valign="top"><a href="https://x.com/kk_design_dev/status/1903855327508144512"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1903855099505688576/pu/img/qOzydOUSZ2Tw3Coi?format=webp&amp;name=small" alt="自制视频 LoRA 生成的雪景人像" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kk_design_dev-144512&amp;lang=zh">自制视频 LoRA 生成的雪景人像</a></b><br><sub>HunyuanVideo · @kk_design_dev · 🔖 23</sub><br>白外套的短发女子在朦胧的冬日背景前转头对镜头微笑。作者先用 Flux 出底图做成视频，再截图在 fal 上训练 HunyuanVideo LoRA，花费约 5 美元。</td><td width="33%" valign="top"><a href="https://x.com/kiyoshi_shin/status/1897685561181347855"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1897684771775614976/pu/img/1Z6Q2MIEL4Uc3vWr?format=webp&amp;name=small" alt="本地 4090 让街头人像动起来" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kiyoshi_shin-347855&amp;lang=zh">本地 4090 让街头人像动起来</a></b><br><sub>HunyuanVideo · @kiyoshi_shin · 🔖 4</sub><br>日式小商店街上，围着围巾的女子转身抬手，身后有路人经过。这是本地跑的 HunyuanVideo 图生视频测试，960x720，RTX 4090 每生成 2 秒要 6–7 分钟。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=zshO2oy_s1w"><img src="https://i.ytimg.com/vi/zshO2oy_s1w/maxresdefault.jpg" alt="月球车故事：四个开源模型同题对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-zsho2oy_s1w&amp;lang=zh">月球车故事：四个开源模型同题对比</a></b><br><sub>Kandinsky Video 6.0 Lite · @Applied AI Notes</sub><br>四宫格画面里，宇航员驾着发光月球车驶过月面，在火箭旁停车下来，右下角一格是 Kandinsky 6.0 Lite。作者 Applied AI Notes 说，各模型都从自己上一场的尾帧接着生成下一场，统一为 720p、无声。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=0tuGBrDbXU0"><img src="https://i.ytimg.com/vi/0tuGBrDbXU0/maxresdefault.jpg" alt="像随手拍一样真实的日常片段" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-0tugbrdbxu0&amp;lang=zh">像随手拍一样真实的日常片段</a></b><br><sub>HunyuanVideo · @KudzuEye</sub><br>一组随手拍风格的日常片段，比如活动上捧着派大吃的男人、在红色双层巴士前和同伴合影挥手的女人，用来展示一个主打业余相机质感、细节更好的 Hunyuan LoRA。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/kohya_tech/status/1996429707198484559"><img src="https://pbs.twimg.com/amplify_video_thumb/1996429613611012096/img/3eQuzy9noIgeV5Bc?format=webp&amp;name=small" alt="静图训练的 LoRA 让动画歌手开唱" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kohya_tech-484559&amp;lang=zh">静图训练的 LoRA 让动画歌手开唱</a></b><br><sub>HunyuanVideo 1.5 · @kohya_tech · 🔖 5</sub><br>黑发带蓝色挑染的动画女孩握着话筒唱歌，彩纸纷飞。作者说 HunyuanVideo 1.5 文生视频的 LoRA 训练跑通了，训练素材只用静态图。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2061494730417115402"><img src="https://pbs.twimg.com/amplify_video_thumb/2061494075141091328/img/W480mMydQ2Rv1UW5?format=webp&amp;name=small" alt="沸水溢锅：四个图生视频模型同场对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=artificialanlys-115402&amp;lang=zh">沸水溢锅：四个图生视频模型同场对比</a></b><br><sub>Cosmos 3 · @ArtificialAnlys · 🔖 1</sub><br>四宫格把同一张厨房静图动起来：Cosmos 那格里锅中泡沫漫出、浇到点燃的灶眼上，LTX-2 Pro、Wan 2.2 和 HunyuanVideo-1.5 的处理各不相同。Artificial Analysis 用同一张首帧加一句指令制作，随图生视频榜单结果一起发布。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/Kijaidesign/status/1864440991836426694"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1864440520413466624/pu/img/3z_SloSIAp3RzXvB?format=webp&amp;name=small" alt="视频重绘：越野车变身踏水河马" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kijaidesign-426694&amp;lang=zh">视频重绘：越野车变身踏水河马</a></b><br><sub>HunyuanVideo · @Kijaidesign · 🔖 247</sub><br>上下对照画面：原片是越野车扬尘飞驰，经 HunyuanVideo 视频重绘后变成河马踏水狂奔。作者称用自己写的节点，不到 20GB 显存，约两分钟就采样出 101 帧 768×432 画面。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
