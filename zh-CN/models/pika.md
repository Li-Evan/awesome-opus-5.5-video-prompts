# Pika（Pika）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/pika.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=pika&lang=zh)

> Pika 在 MiniMax H3 上再训练出来的模型，用文字、图片或最多 12 个参考素材生成立体声视频；原生 480p 或 768p，可放大到 4K。

| | |
|---|---|
| **最新版本** | H3 Flex |
| **发布时间** | 2026-10-29 |
| **状态** | 可用 |
| **厂商** | Pika |
| **哪里能用** | Pika App 和 API；权重开放，但许可证不含美、欧盟、英、韩 |
| **价格** | 套餐每月 10 美元起；768p 5 秒扣 10 积分 |
| **单条时长** | 3–15 秒（自己跑开源权重为 5–15 秒） |
| **分辨率** | 原生 480p/768p，可放大到 4K |
| **声音** | 同步立体声，API 可分轨导出 |
| **输入方式** | 纯文字, 图生视频, 多参考素材, 视频输入与编辑 |

## Pika 提示词怎么写

**公式**

```text
integrated_multimodal_description: [Shot 1] [画面]，[动作]，[运镜]，[同步声音]。[说话人] (S1) says, <d>[Chinese] [台词]</d>
overall_soundscape: [整段的环境声]
non_diegetic_music: [配乐；没有就写 N/A]
```

**要这样写**

- 画面描述用英文写，台词和招牌文字保留原语言。
- 说话人标 (S1)、(S2)，<d>…</d> 里只放语言标签和原话。
- 运镜写成完整句子：往哪动、动多少、多快。
- 写明是一镜到底还是切镜，切镜给时间点，如 [Shot 2] At 00:03.000。
- 每个参考素材只安排一个明确用途。
- 想让提示词原样生效，就关掉 API 里的 rewrite。

**别这样写**

- 不要配乐也别空着，写 N/A。
- 别把动作、语气写进 <d> 里。
- 参考素材别超限：图 9 张、视频 3 段、音频 3 段，总共 12 个。
- 按许可证，开源权重及其生成内容不能在美国、欧盟、英国、韩国使用。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**三个字段，一句短台词，不要配乐。**

```text
integrated_multimodal_description: [Shot 1] A medium shot in a cramped bike repair shop at dusk. A young mechanic spins a rear wheel on the stand, leans in to listen, then pinches a loose spoke and grins. The camera pushes in slowly toward her hands. The wheel ticks with each turn, then runs silent. The mechanic (S1) says, <d>[English] Found your rattle.</d>
overall_soundscape: Quiet street traffic, the soft hum of a fan, a wrench set down on metal.
non_diegetic_music: N/A
```

[官方提示指南 ↗](https://github.com/Pika-Labs/Pika-H3-Flex/blob/main/docs/prompt-guidance.md) · [Pika ↗](https://pika.art/blog/pika-h3-flex)

## 社区案例（1）

### 🎬 叙事短片与电影感

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/nrqa__/status/2115867448897654990"><img src="https://pbs.twimg.com/amplify_video_thumb/2115867138900836352/img/8E4zrYW0Gjz9LJMH.jpg" alt="靠角色设定图拍出的舞会刺杀短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nrqa__-654990&amp;lang=zh">靠角色设定图拍出的舞会刺杀短片</a></b><br><sub>Pika H3 Flex · @nrqa__ · 🔖 18</sub><br>假面舞会上一场悄无声息的刺杀，前后是雾夜公园的长椅和金色旋转门。全片用 Pika H3 Flex 的参考图生视频完成，每段 15 秒、768p，多数一分钟内出片。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
