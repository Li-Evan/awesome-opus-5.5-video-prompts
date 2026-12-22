# OmniHuman（OmniHuman）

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
| **输入方式** | 图生视频, 多参考素材 |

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

本列表按官方写法写的语法示例，效果因次而异。

**运镜、情绪、说话状态、按顺序的动作、最后的画面。**

```text
Slow push-in. The baker looks proud and is talking to the camera. First she holds up the loaf, then she taps the crust with two fingers and smiles. The camera ends on a close-up of her face and the bread.
```

**中文也可以；宠物照片配一首歌同样适用。**

```text
镜头缓缓向右横移。小橘猫一脸得意，正在唱歌。先跟着节奏点头，然后抬起一只爪子打拍子。镜头最后停在它的特写上。
```

[官方提示指南 ↗](https://bytedance.larkoffice.com/docx/FdZldIXpdo3a3bxLdYicneYWnOg) · [OmniHuman ↗](https://www.byteplus.com/en/product/omnihuman)

<sub>最后更新于 2026-12-22。</sub>
