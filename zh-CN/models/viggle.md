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
| **输入方式** | 视频输入与编辑、多参考素材 |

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

## 社区案例（4）

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=xirissy-517343&amp;lang=zh">拉面摊对峙戏换上动物演员</a></b><br><sub>Viggle Remake · @xIrissy · 🔖 59</sub><br>雨夜拉面摊上的对峙，画面在原片和重制版之间来回划开：掌勺的换成白色猫头鹰，送货人换成小熊猫，来取公文包的是戴鸭舌帽的灰熊。作者说，把 30 秒、5 个镜头的原片、三张角色设定图和一段提示词交给 Viggle Remake 后，雨、剪辑点和原声都保留了下来。</td><td width="33%" valign="top"><a href="https://x.com/ViggleAI/status/2118813812082032951"><img src="https://pbs.twimg.com/amplify_video_thumb/2118813349169238016/img/rwNFf16BScZDpNtX?format=webp&amp;name=small" alt="滑板、冲浪、单板边滑边换画风" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=viggleai-032951&amp;lang=zh">滑板、冲浪、单板边滑边换画风</a></b><br><sub>Viggle Remake · @ViggleAI · 🔖 18</sub><br>滑板、冲浪、单板的镜头一道道划成漫画风、毛线玩偶、在月面踩板滑行的宇航员、像素风、低多边形，最后骑手变成雪人。这是 Viggle 官方短片，画面带 Viggle Remake 水印，结尾打出用它换风格的字卡。</td><td width="33%" valign="top"><a href="https://x.com/GesoraMeshack/status/2118768862611313073"><img src="https://pbs.twimg.com/amplify_video_thumb/2118768833272164352/img/47hVbNFyjkhAFmFw?format=webp&amp;name=small" alt="同一段伏案镜头改出三个夜晚" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gesorameshack-313073&amp;lang=zh">同一段伏案镜头改出三个夜晚</a></b><br><sub>Viggle Remake · @GesoraMeshack · 🔖 12</sub><br>夜里在窗边伏案的男人，先变成宇航员，接着窗外换成鱼群游动的海底，最后整间屋子变成手工微缩模型的质感。三个版本都从同一段 AI 生成的原片改起，每次给 Viggle Remake 一张参考图和一段写明保留什么的提示词。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/hasamaru_studio/status/2120107893462827435"><img src="https://pbs.twimg.com/amplify_video_thumb/2120107862424989696/img/D0VwUUHsc0ZuNVA5?format=webp&amp;name=small" alt="通缉追捕短片换上动物演员" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hasamaru_studio-827435&amp;lang=zh">通缉追捕短片换上动物演员</a></b><br><sub>Viggle Remake · @hasamaru_studio · ♥ 14</sub><br>雾气弥漫的老城里，德牧警察拿着通缉令拦住一只虎斑猫，猫转身就跑，一路擦过狐狸、獾模样的行人，不过远处还有几个路人仍是人类。作者说原片是自己以前做的短片，里面本来全是人，用 Viggle 的 Remake 换角后，通缉令上的画像也改成了猫。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
