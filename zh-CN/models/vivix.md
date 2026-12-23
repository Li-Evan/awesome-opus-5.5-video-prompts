# Vivix W

[← 全部模型](../../README.zh-CN.md) · [English](../../models/vivix.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=vivix&lang=zh)

> Vivix 的有声视频模型。按文字、首尾帧，或参考图片、视频、音频生成 5–15 秒视频，最高 1440p。

| | |
|---|---|
| **最新版本** | 1.2 |
| **发布时间** | 2026-11-24 |
| **状态** | 可用 |
| **厂商** | Vivix |
| **哪里能用** | vivix.ai 网站和 API |
| **价格** | API 720p 低至 $0.005/秒（限时折扣） |
| **单条时长** | 5–15 秒 |
| **分辨率** | 720p、1080p、1440p |
| **声音** | 随视频生成声音 |
| **输入方式** | 纯文字、图生视频、多参考素材 |

标价是黑五限时折扣，参考素材另收费。实时版 W1 Stream 仍在内测。

## Vivix W 提示词怎么写

**公式**

```text
[谁在场]。[发生什么]，最后[怎么收尾]。[风格]。镜头：[运镜]。[说话人]说“[台词]”。声音：[音效]。
```

**要这样写**

- 先写谁在场、发生什么、怎么结束，再写风格、镜头和声音。
- 写看得见的东西，别用空泛的氛围词。
- 不想切镜头就写 one continuous shot；步骤用 first、then、finally 排顺序。
- 台词、歌词、画面文字加引号，并写明谁说。
- 用参考素材时，写清哪个素材给哪个主体提供什么。

**别这样写**

- 首尾帧模式下只复述两张图，不写中间怎么变。
- 首尾帧模式里再加参考素材（两者不能同时用）。

[官方提示指南 ↗](https://docs.vivix.ai/video-generation/w-video-generation) · [Vivix W ↗](https://vivix.ai/model/vivix-w1)

## 社区案例（4）

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Dustfinger2077/status/2131413684320653712"><img src="https://pbs.twimg.com/amplify_video_thumb/2131413255453020160/img/r3Je360VMUY65_1T?format=webp&amp;name=small" alt="地精警官审问闯祸的精灵和猴子" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dustfinger2077-653712&amp;lang=zh">地精警官审问闯祸的精灵和猴子</a></b><br><sub>Vivix W 1.2 · @Dustfinger2077 · 🔖 42</sub><br>戴着手铐的精灵姑娘和她的猴子 Pickle 被满手戒指的地精警官盘问：没满 200 岁就买热红酒，还祸害了得奖姜饼，最后以一个谜语收场。作者用 Vivix W1.2 配图片和音频参考，单条便宜，2K 下抽了 50 多条。</td><td width="33%" valign="top"><a href="https://x.com/higginswerx/status/2127943894893801635"><img src="https://pbs.twimg.com/amplify_video_thumb/2127943357167222784/img/oVBPeiy7DRUunptT?format=webp&amp;name=small" alt="月夜微缩小镇里的定格风木偶男孩" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=higginswerx-801635&amp;lang=zh">月夜微缩小镇里的定格风木偶男孩</a></b><br><sub>Vivix W · @higginswerx · 🔖 2</sub><br>蓝皮肤的木偶小孩先出现在大月亮下的蒸汽火车上，又坐到亮着暖窗的歪屋顶上。整支片子从 Slinky 模型生成的一张图出发，用 Vivix 做动画和声音，只有人声来自 ElevenLabs。</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=B1PDpbQcJHk"><img src="https://i.ytimg.com/vi/B1PDpbQcJHk/maxresdefault.jpg" alt="亚利桑那孤峰上的丧尸求生爱情片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-b1pdpbqcjhk&amp;lang=zh">亚利桑那孤峰上的丧尸求生爱情片</a></b><br><sub>Vivix W 1 · @Scene Forge</sub><br>31 分钟的剧情片：开旋翼机的男人和当过急诊护士的伴侣，在丧尸爆发后守着一座爬不上来的高台地。参考图和 Vivix W1 生成的带对白画面在作者自己的制片应用里拼成，总花费约 25 美元。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ImMichaelaTH/status/2127830307998970339"><img src="https://pbs.twimg.com/amplify_video_thumb/2127828161333215233/img/LYkM0sEWgL2Ijn0g?format=webp&amp;name=small" alt="扫地机器人大战圣诞包装纸" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=immichaelath-970339&amp;lang=zh">扫地机器人大战圣诞包装纸</a></b><br><sub>Vivix W 1.2 · @ImMichaelaTH · 🔖 1</sub><br>圆滚滚的卡通扫地机器人一头扎进客厅里的碎包装纸堆，顶着丝带钻出来，最后打出节日祝福。作者在回复里晒出参考图、一段示例提示词和账单：Vivix 约生成 34 次，花了 6.5 小时左右，做出 25 秒成片。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
