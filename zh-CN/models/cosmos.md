# Cosmos（Cosmos）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/cosmos.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=cosmos&lang=zh)

> 英伟达开源的全模态世界模型，能生成和理解视频、声音和机器人动作，主要用于机器人和自动驾驶；有 4B、16B、64B 三档。

| | |
|---|---|
| **最新版本** | 3 |
| **发布时间** | 2026-05 |
| **状态** | 可用 |
| **厂商** | 英伟达 |
| **哪里能用** | 开源权重（Hugging Face）和 NIM 容器；可在 build.nvidia.com 试用 |
| **价格** | 免费（OpenMDW-1.1 许可证） |
| **单条时长** | 5-400 帧（默认 189 帧，24 帧率下约 8 秒） |
| **分辨率** | 256p 到 720p |
| **声音** | 48kHz 立体声 |
| **输入方式** | 纯文字, 图生视频, 视频输入与编辑 |

三档分别是 Super 64B、Nano 16B、Edge 4B（2026 年 7 月加入）。

## Cosmos 提示词怎么写

**公式**

```text
[主体及外貌]在[地点][按顺序做什么]。
[景别]，[机位角度]，[运镜]。
[光线]和[风格]。
声音：[音效、环境声、人声]。
输出：[720p]、[16:9]、[5s]、[24 fps]。
```

**要这样写**

- 扩写成结构化 JSON 再生成，画质最好。
- 分辨率、画幅、时长、帧率直接写明。
- JSON 里给动作标时间（如 0:00-0:05），再按秒叙述一遍全片。
- 带上模型示例附带的负向提示词。

**别这样写**

- 别把生成结果当成物理上准确的仿真。
- 要求动作稳定时，别硬上长时长、高分辨率。
- 别指望被遮挡的物体再出现时一模一样。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**给官方扩写器的大白话输入，它会返回模型读取的 JSON。**

```text
A yellow warehouse robot with a single gripper arm lifts a blue plastic crate from a low pallet, turns, and sets it on a conveyor. Wide shot at eye level, static camera. Cool overhead warehouse lighting, realistic live action. Sound: motor whine, a soft thud as the crate lands, distant forklift beeps. Output: 720p, 16:9, 5s, 24 fps.
```

[官方提示指南 ↗](https://github.com/NVIDIA/cosmos-framework/blob/main/docs/prompt_upsampling.md) · [Cosmos ↗](https://research.nvidia.com/labs/cosmos-lab/cosmos3/)

<sub>最后更新于 2026-12-22。</sub>
