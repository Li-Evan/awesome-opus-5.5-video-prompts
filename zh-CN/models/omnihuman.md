# OmniHuman

[← 全部模型](../../README.zh-CN.md) · [English](../../models/omnihuman.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=omnihuman&lang=zh)

> 一张图片加一段音频，生成人物说话或唱歌的视频，动作和运镜可以用文字指定。通过 BytePlus API 使用。

| | |
|---|---|
| **最新版本** | 2.0 |
| **发布时间** | 2026-10-15 |
| **状态** | 可用 |
| **厂商** | 字节跳动（BytePlus） |
| **哪里能用** | BytePlus API |
| **价格** | 每秒 0.07 美元 |
| **单条时长** | 4-300 秒（跟音频一样长） |
| **分辨率** | 720p |
| **声音** | 用你提供的音频驱动 |
| **输入方式** | 图生视频、多参考素材 |

默认带水印；提示词支持中、英、日、韩、墨西哥西语和印尼语。

## OmniHuman 提示词怎么写

**公式**

```text
[运镜]。[人物]看起来[情绪]，正在[说话 / 唱歌]。
先[动作]，然后[动作]。
[背景或其他人物，只写有变化的]。
镜头最后停在[画面]。
```

**要这样写**

- 只写会变化的部分，图里已经有的不用重复。
- 用“先”“然后”给动作排序。
- 写明是在说话还是在唱歌。
- 交代镜头最后停在哪里。

**别这样写**

- 别写“不要动”这类否定句。
- 别写自相矛盾、或跟图片对不上的动作。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**运镜、情绪、说话状态、按顺序的动作、最后的画面。**

```text
Slow push-in. The baker looks proud and is talking to the camera. First she holds up the loaf, then she taps the crust with two fingers and smiles. The camera ends on a close-up of her face and the bread.
```

**中文也可以；宠物照片配一首歌同样适用。**

```text
镜头缓缓向右横移。小橘猫一脸得意，正在唱歌。先跟着节奏点头，然后抬起一只爪子打拍子。镜头最后停在它的特写上。
```

[官方提示指南 ↗](https://bytedance.larkoffice.com/docx/FdZldIXpdo3a3bxLdYicneYWnOg) · [OmniHuman ↗](https://www.byteplus.com/en/product/omnihuman)

## 社区案例（5）

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/TomLikesRobots/status/1907163287596519442"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1907161603725811712/pu/img/PHpFRhyAev80oMo-?format=webp&amp;name=small" alt="一张女子肖像开口自然说话" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tomlikesrobots-519442&amp;lang=zh">一张女子肖像开口自然说话</a></b><br><sub>OmniHuman · @TomLikesRobots · 🔖 567</sub><br>青红撞色背景上的女子肖像开口说话，口型和轻微的头部动作都很自然，是在 Dreamina 网站上试用 OmniHuman 的结果。</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=wiPtPv3jK8s"><img src="https://i.ytimg.com/vi/wiPtPv3jK8s/maxresdefault.jpg" alt="卡通分身38秒试镜五个角色" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-wiptpv3jk8s&amp;lang=zh">卡通分身38秒试镜五个角色</a></b><br><sub>OmniHuman 2.0 · @aim-to-pace.ai(EN)</sub><br>作者的漫画分身接连试镜新闻主播、纪录片解说、预告片旁白、悲情演员和歌剧歌手，画外不停喊“下一个”。只用一张静态图加作者的克隆声音，由 OmniHuman 2.0 生成表情、手势和口型。</td><td width="33%" valign="top"><a href="https://x.com/jasonzada/status/1908197480438919564"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1908185924540002304/pu/img/thh5S2EV8mli9FdJ?format=webp&amp;name=small" alt="霓虹灯下金牙潮人对口型" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jasonzada-919564&amp;lang=zh">霓虹灯下金牙潮人对口型</a></b><br><sub>OmniHuman · @jasonzada · 🔖 9</sub><br>留浅色脏辫、戴红框眼镜、镶金牙的角色在高饱和的粉蓝霓虹里对着镜头开口，是一段 OmniHuman 对口型样片。</td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/hq4ai/status/1893121455535329684"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1893121116476166144/pu/img/im7YWq3E3ZKF3MlP?format=webp&amp;name=small" alt="数字人弹唱MV，侧脸也能对口型" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hq4ai-329684&amp;lang=zh">数字人弹唱MV，侧脸也能对口型</a></b><br><sub>OmniHuman 1 · @hq4ai · 🔖 1.1k</sub><br>作者受邀内测 OmniHuman-1 时剪的样片：几位不同的年轻女子弹钢琴开唱、纯侧脸特写、抱吉他弹唱，还有双人合唱。作者称 90 度侧脸的图约有一半识别不了，能识别的口型很清晰，手臂也能和乐器自然互动。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/h_ashizawaJP/status/1972746586863350113"><img src="https://pbs.twimg.com/amplify_video_thumb/1972746318348218368/img/mG8HRWLBKbQAyK2n?format=webp&amp;name=small" alt="破败走廊里对口型唱歌的女子" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=h_ashizawajp-350113&amp;lang=zh">破败走廊里对口型唱歌的女子</a></b><br><sub>OmniHuman 1.5 · @h_ashizawaJP · 🔖 2</sub><br>穿黑色吊带裙的女子在昏暗杂乱的走廊里演唱，身后横七竖八躺着人影。图片用 Hotgen General V4 生成，再由 OmniHuman 1.5 在 Sousaku AI 上对口型。</td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
