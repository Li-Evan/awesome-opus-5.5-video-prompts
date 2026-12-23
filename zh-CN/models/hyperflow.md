# HyperFlow H3

[← 全部模型](../../README.zh-CN.md) · [English](../../models/hyperflow.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=hyperflow&lang=zh)

> Video Rebirth 做的 MiniMax H3 加速版，4–8 步出片，提供 INT8 和 GGUF 权重。按文字、首尾帧或最多 12 个参考素材生成 5–15 秒立体声视频。

| | |
|---|---|
| **最新版本** | Flash |
| **发布时间** | 2026-11 |
| **状态** | 可用 |
| **厂商** | Video Rebirth |
| **哪里能用** | Hugging Face 开放权重；支持 ComfyUI |
| **价格** | 权重免费，自行部署 |
| **单条时长** | 5.2–15 秒 |
| **分辨率** | 默认 1344×768，24 fps |
| **声音** | 32 kHz 立体声 |
| **输入方式** | 纯文字、图生视频、多参考素材 |

沿用 MiniMax H3 许可：欧盟、英国、韩国和美国需先经 MiniMax 授权，产品界面要标明“MiniMax H3”。24 GB 显存可跑；并非 MiniMax 官方产品。

## HyperFlow H3 提示词怎么写

**公式**

```text
[场景]里，[主体][动作]。镜头：[运镜]。声音：[台词、音效、环境声]。
```

**要这样写**

- 主体、动作、场景、镜头、声音写进同一条提示词。
- 参考素材按顺序叫 <Picture 1>、<Video 1>、&lt;Audio 1>。
- 步数：4 步求快，6 步（默认）均衡，8 步求质量。

**别这样写**

- 写负向提示词（模型不用 CFG）。
- 只给音频参考，不带任何图片或视频参考。

[官方提示指南 ↗](https://huggingface.co/VideoRebirthAI/hyperflow-h3-flash#prompts) · [HyperFlow H3 ↗](https://huggingface.co/VideoRebirthAI/hyperflow-h3-flash)

## 社区案例（1）

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/comfyui/comments/1y0antl/hyperflow_h3_flash_faster_generation_with_6gb_of/"><img src="https://external-preview.redd.it/YWpzbXdpMnl2azJpMYhC5_PCcLYcls9kZMfjXATEdoxu-FNOPuPNytlnmOqG.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=17b2781d20b6e902fcbe226c8ac64f10ba2ec9f7" alt="6GB显存跑出维京海滩和海港骑行" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=cgpixel23-1y0antl&amp;lang=zh">6GB显存跑出维京海滩和海港骑行</a></b><br><sub>HyperFlow H3 Flash · u/cgpixel23 · ♥ 215</sub><br>蒸馏版 HyperFlow H3 Flash 的测试合集：先依次亮出女子、薄荷绿踏板车和海边小院的图片，再合成她骑车入场的镜头；后面还有冲向长船的维京人、下坡的车手和林中追逐。作者称 6GB 显卡跑 6 步、约 70 万像素，大概要 20 分钟。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
