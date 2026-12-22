# Viggle Remake

[← 全部模型](../../README.zh-CN.md) · [English](../../models/viggle.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=viggle&lang=zh)

> 基于 MiniMax H3 的开源改片 LoRA：换人、换装、增删物体、改天气或风格，动作、镜头和原声都保留。

| | |
|---|---|
| **最新版本** | Remake |
| **发布时间** | 2026-10 |
| **状态** | 可用 |
| **厂商** | Viggle |
| **哪里能用** | Hugging Face 开放 LoRA；Viggle App |
| **价格** | 权重免费；需 H3 底模和显卡 |
| **单条时长** | 单次约 12 秒；长视频分段处理 |
| **分辨率** | 短边 480p；可到 1280×736 |
| **声音** | 沿用原片声音 |
| **输入方式** | 视频输入与编辑, 多参考素材 |

沿用 MiniMax H3 社区许可，美国、欧盟、英国、韩国需先经 MiniMax 授权。底模文件约 144 GB；显存从 12 GB（ComfyUI 的 int8/GGUF）到 80 GB。

## Viggle Remake 提示词怎么写

**公式**

```text
subject_definitions: <Subject 1> 是[详细外观]。
summary: [新视频拍的是什么]。
retention_analysis: [改什么，保留什么]。
detailed_description: [Shot 1] [按原片时间写动作]。
overall_soundscape: [声音]。
non_diegetic_music: [配乐]。
```

**要这样写**

- 写成片是什么样，而不是下改动指令，如 a pineapple mascot tosses the dough。
- 要改什么写在 retention_analysis 里，模型会照字面执行。
- 每个主体写细一点，别和画面里相似的人或物混淆。
- 每个镜头一张改好的帧一般就够；有切镜时用 --pin 把帧钉到对应时间点。

**别这样写**

- 随手写自由格式提示词（只测过六段格式）。
- 未经本人同意就拿别人做素材。
- 让非人形角色撑一个长镜头（已知会出问题）。

[官方提示指南 ↗](https://huggingface.co/Viggle/Viggle-Remake/blob/main/PROMPTING.md) · [Viggle Remake ↗](https://huggingface.co/Viggle/Viggle-Remake)

<sub>最后更新于 2026-12-22。</sub>
