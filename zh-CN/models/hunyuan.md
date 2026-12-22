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
| **输入方式** | 纯文字, 图生视频 |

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

本列表按官方写法写的语法示例，效果因次而异。

**中文文生视频：动作按顺序写，招牌文字加引号，再交代景别、运镜和光线。**

```text
旧书店里，戴圆框眼镜、穿灰色开衫的店员站在木梯上。她先踮脚从最高一层抽出一本布面旧书，接着吹掉封面上的灰，然后低头翻开书页，嘴角慢慢上扬。书架旁挂着一块木牌，上面写着“旧书”。中景，镜头缓缓上移，午后暖光从右侧窗户斜照进来，写实风格，安静温暖。
```

**图生视频：只写人怎么动、环境怎么变、镜头怎么动。**

```text
The woman in the red scarf slowly turns her head to the left and blinks. Behind her, the streetlights flicker on one by one. The camera pulls back to show the wet pavement.
```

[官方提示指南 ↗](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/blob/main/assets/HunyuanVideo_1_5_Prompt_Handbook_EN.md) · [HunyuanVideo ↗](https://hunyuan.tencent.com/video/zh)

<sub>最后更新于 2026-12-22。</sub>
