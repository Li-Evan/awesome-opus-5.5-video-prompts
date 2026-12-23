# Pika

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
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

## Pika 提示词怎么写

**公式**

```text
integrated_multimodal_description: [Shot 1] [画面]，[动作]，[运镜]，[同步声音]。[说话人] (S1) says, <d>[Chinese] [台词]</d>
overall_soundscape: [整段的环境声]
non_diegetic_music: [配乐；没有就写 N/A]
```

**要这样写**

- 画面描述用英文写，台词和招牌文字保留原语言。
- 说话人标 (S1)、(S2)，&lt;d>…&lt;/d> 里只放语言标签和原话。
- 运镜写成完整句子：往哪动、动多少、多快。
- 写明是一镜到底还是切镜，切镜给时间点，如 [Shot 2] At 00:03.000。
- 每个参考素材只安排一个明确用途。
- 想让提示词原样生效，就关掉 API 里的 rewrite。

**别这样写**

- 不要配乐也别空着，写 N/A。
- 别把动作、语气写进 &lt;d> 里。
- 参考素材别超限：图 9 张、视频 3 段、音频 3 段，总共 12 个。
- 按许可证，开源权重及其生成内容不能在美国、欧盟、英国、韩国使用。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**三个字段，一句短台词，不要配乐。**

```text
integrated_multimodal_description: [Shot 1] A medium shot in a cramped bike repair shop at dusk. A young mechanic spins a rear wheel on the stand, leans in to listen, then pinches a loose spoke and grins. The camera pushes in slowly toward her hands. The wheel ticks with each turn, then runs silent. The mechanic (S1) says, <d>[English] Found your rattle.</d>
overall_soundscape: Quiet street traffic, the soft hum of a fan, a wrench set down on metal.
non_diegetic_music: N/A
```

[官方提示指南 ↗](https://github.com/Pika-Labs/Pika-H3-Flex/blob/main/docs/prompt-guidance.md) · [Pika ↗](https://pika.art/blog/pika-h3-flex)

## 社区案例（6）

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=T37_nxS_qQw"><img src="https://i.ytimg.com/vi/T37_nxS_qQw/maxresdefault.jpg" alt="孤独机器人记录星球末日" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-t37_nxs_qqw&amp;lang=zh">孤独机器人记录星球末日</a></b><br><sub>Pika 2.1 · @Director Dave Clark</sub><br>约两分钟的科幻短片：一台机器人赶在宇宙灾难降临前穿梭各个星球，记录文明最后的数据。作者用Midjourney和Pika 2.1制作。</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=JSxINEqDOnA"><img src="https://i.ytimg.com/vi/JSxINEqDOnA/maxresdefault.jpg" alt="热恋渐渐褪色的胶片爱情短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-jsxineqdona&amp;lang=zh">热恋渐渐褪色的胶片爱情短片</a></b><br><sub>Pika · @Julie Wieland</sub><br>短片讲一段恋情从甜得发亮到慢慢褪色，用胶片质感的人像画面串起来。作者用Midjourney、Pika Labs和Premiere制作。</td><td width="33%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=6C-K6M2TH90"><img src="https://i.ytimg.com/vi/6C-K6M2TH90/maxresdefault.jpg" alt="蒙面DJ拖出霓虹光轨的MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-6c-k6m2th90&amp;lang=zh">蒙面DJ拖出霓虹光轨的MV</a></b><br><sub>Pika · @Kelly Boesch AI Art</sub><br>几位戴面罩的DJ在唱盘后化成一道道彩色光轨。静帧用Midjourney生成，再用Pika的关键帧功能Pikaframes做动画，配Suno生成的歌曲。</td><td width="33%" valign="top"><a href="https://x.com/kellyeld/status/2017975296998457690"><img src="https://pbs.twimg.com/amplify_video_thumb/2017975067175706624/img/VeUTUp-Wld5NBPIZ?format=webp&amp;name=small" alt="超现实彩妆肖像与鱼鸟接力变身" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kellyeld-457690&amp;lang=zh">超现实彩妆肖像与鱼鸟接力变身</a></b><br><sub>Pika · @kellyeld · 🔖 120</sub><br>作者自己填词、Suno 作曲，再用 Pika 关键帧做成 MV：居中的人像不断换脸妆、换头饰，身边的鱼和鸟也跟着登场。</td><td width="33%" valign="top"><a href="https://x.com/kellyeld/status/2032453281180725525"><img src="https://pbs.twimg.com/amplify_video_thumb/2032453042344460288/img/g-7pUXzoespuaOEy?format=webp&amp;name=small" alt="行人穿过层叠盒子堆成的怪城" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kellyeld-725525&amp;lang=zh">行人穿过层叠盒子堆成的怪城</a></b><br><sub>Pika · @kellyeld · 🔖 52</sub><br>三分钟 MV：小人走在房间层层堆叠的街道上，城市慢慢碎成灰色虚空里的一条岩石路。图片用 Midjourney，动画靠 Pika 关键帧，歌曲在 Suno 里重新做过。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/kellyeld/status/2013277289862041630"><img src="https://pbs.twimg.com/amplify_video_thumb/2013277125663424513/img/ZNqGM4g7Hf2v7Cpa?format=webp&amp;name=small" alt="红色拼贴装置里昆虫变人脸" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kellyeld-041630&amp;lang=zh">红色拼贴装置里昆虫变人脸</a></b><br><sub>Pika · @kellyeld · 🔖 304</sub><br>为荣格主题视频做的另一版概念：红色综合材料画板上的昆虫与人脸靠 Pika 关键帧依次变化，配乐是 Suno 生成的《Transformation》。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
