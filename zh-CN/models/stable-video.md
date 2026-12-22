# Stable Video（Stable Video）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/stable-video.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=stable-video&lang=zh)

> Stability AI 的开源视频模型只看图、不读文字：SV4D 2.0 给运动中的物体生成新视角，SVD 让静态图片动起来。

| | |
|---|---|
| **最新版本** | SV4D 2.0 |
| **发布时间** | 2025-05-20 |
| **状态** | 可用 |
| **厂商** | Stability AI |
| **哪里能用** | 开放权重（社区许可证）；官方不提供视频 API |
| **价格** | 年营收 100 万美元以下免费 |
| **单条时长** | SV4D 输入 12 帧；SVD-XT 生成 25 帧 |
| **分辨率** | 576x576（SV4D）、1024x576（SVD） |
| **声音** | 无声 |
| **输入方式** | 图生视频, 视频输入与编辑 |

Stability 的托管 API 文档现在只列音频模型，视频模型只能自己部署。

## Stable Video 提示词怎么写

**公式**

```text
输入：[只有一个运动物体的视频，白底或先抠掉背景]
python scripts/sampling/simple_video_sample_4d2.py --input_path [clip.mp4] --remove_bg=True --elevations_deg [角度]
```

**要这样写**

- 画面里只放一个运动物体，最好是白底。
- 背景单纯时加 --remove_bg=True 就够了；背景杂乱要先用 SAM2 或 Clipdrop 把物体抠出来。
- 显存不够时加 --encoding_t=1 --decoding_t=1，或用 --img_size=512。
- SVD 想动得多，就调高 motion_bucket_id（默认 127）。
- SVD 调高 noise_aug_strength 动作更多，但会离原图更远。

**别这样写**

- 别想用文字描述来控制，它没有文字输入。
- 别给 SV4D 喂多个物体或复杂场景的视频。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**一段发条玩具的视频，从抬高 10 度的视角生成新画面。**

```text
python scripts/sampling/simple_video_sample_4d2.py --input_path wind_up_toy.mp4 --remove_bg=True --elevations_deg 10.0
```

[Stable Video ↗](https://stability.ai/news/stable-video-4d-20-new-upgrades-for-high-fidelity-novel-views-and-4d-generation-from-a-single-video)

<sub>最后更新于 2026-12-22。</sub>
