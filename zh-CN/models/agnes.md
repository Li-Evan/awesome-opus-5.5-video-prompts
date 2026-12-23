# Agnes Video

[← 全部模型](../../README.zh-CN.md) · [English](../../models/agnes.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=agnes&lang=zh)

> 新加坡 Sapiens Technology 旗下 Agnes AI 的视频模型。3.0 预览版只支持文生视频，最长 15 秒、1080p、带声音；2.5 还支持首尾帧和参考素材。

| | |
|---|---|
| **最新版本** | 3.0 Preview |
| **发布时间** | 2026-12 |
| **状态** | 预览 |
| **厂商** | Agnes AI |
| **哪里能用** | Agnes 开放平台 API |
| **价格** | API：3.0 为 $0.08/秒；2.5 为 $0.025/秒起 |
| **单条时长** | 3.0 最长 15 秒；2.5 为 4–12 秒 |
| **分辨率** | 3.0 为 1080p；2.5 为 720p–2K |
| **声音** | 带声音 |
| **输入方式** | 纯文字、图生视频、多参考素材 |

据 Artificial Analysis 记录，3.0 基于 MiniMax H3，2.5 基于 LTX-2.5。提示词指南针对 2.5。

## Agnes Video 提示词怎么写

**公式**

```text
[主体和场景]。[动作与变化]。镜头：[运镜或景别]。风格：[光线、颜色、氛围]。声音：[环境声或动作声]。保持[不能变的部分]。
```

**要这样写**

- 按顺序写：主体和场景、动作、镜头、风格、声音、要保持不变的部分。
- 运镜或景别写明白：推、摇、跟拍、固定机位。
- 参考模式里点名每个素材和用途，如 Use <Picture 1> as the character reference。

**别这样写**

- 只传素材，不说怎么用。

[官方提示指南 ↗](https://wiki.agnes-ai.com/en/docs/agnes-video-25) · [Agnes Video ↗](https://platform.agnes-ai.com)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 日落平湖上的小帆船

模型快速上手示例：一句话交代主体、地点和时间。

```text
A small sailboat crossing a calm lake at sunset.
```

<details><summary>中文译文</summary>

```text
一艘小帆船在日落时分驶过平静的湖面。
```

</details>

<sub>[Agnes Video 2.0 model card](https://huggingface.co/Agnes-AI/Agnes-Video-2.0-MoE/blob/96782683494d011586f62873c87f90449f9a6c99/README.md?code=true#L76) · [Apache-2.0](https://huggingface.co/Agnes-AI/Agnes-Video-2.0-MoE/blob/96782683494d011586f62873c87f90449f9a6c99/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（15）

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2133860233831387460"><img src="https://pbs.twimg.com/amplify_video_thumb/2133860173068529664/img/7Po2YzBL1eKMX-1_?format=webp&amp;name=small" alt="一场过云雨里的新加坡" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-387460&amp;lang=zh">一场过云雨里的新加坡</a></b><br><sub>Agnes Video 3.0 Preview · @agnesai_sapiens · 🔖 2</sub><br>30 秒讲“家”的短片，拍下雨天的新加坡：红雨伞、公交车碾过积水、熟食中心、冲咖啡、老店屋、地铁、滨海湾，最后一对老人坐在水边。由 Agnes 3.0 Pro 当导演，画面用 Agnes Video 3.0 预览版生成。</td><td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2068197212673151426"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2068197188585340928/pu/img/0PMq2r6UJV3ZHidw?format=webp&amp;name=small" alt="一本旧书让整座图书馆亮起来" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-151426&amp;lang=zh">一本旧书让整座图书馆亮起来</a></b><br><sub>Agnes Video 2.0 · @agnesai_sapiens · 🔖 1</sub><br>男孩翻开书桌上的厚书，金色的光从书里漫开，四周的书架跟着亮了起来。</td><td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2064573341441155170"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2064573319903322112/pu/img/ZiQeXv1A8r8JGqz0?format=webp&amp;name=small" alt="两个男人在街头拿着地图对话" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-155170&amp;lang=zh">两个男人在街头拿着地图对话</a></b><br><sub>Agnes Video 2.0 · @agnesai_sapiens · 🔖 5</sub><br>热闹的人行道上，两个男人拿着地图面对面聊天。官方用这段展示 Agnes Video 2.0 的对白和口型。</td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2071138894549008398"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2071138868238188544/pu/img/r2w9G_t3VM7Yq1XK?format=webp&amp;name=small" alt="冲浪者钻进浪管的跟拍镜头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-008398&amp;lang=zh">冲浪者钻进浪管的跟拍镜头</a></b><br><sub>Agnes Video 2.5 · @agnesai_sapiens · 🔖 3</sub><br>冲浪者追上浪头，滑进卷起的浪管里，镜头一路跟着走。这是 Agnes Video 2.5 Preview 的官方样片。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2065660491360256508"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2065660469889613824/pu/img/hFEPi9B_1nYA1JKb?format=webp&amp;name=small" alt="树蛙在枝条上转头看向镜头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-256508&amp;lang=zh">树蛙在枝条上转头看向镜头</a></b><br><sub>Agnes Video 2.0 · @agnesai_sapiens · 🔖 3</sub><br>自然纪录片式特写：一只绿树蛙趴在枝条上，从侧身慢慢转向镜头，画面随后推近，背景是虚化的绿色。这是 Agnes 团队发布的 Agnes Video 2.0 样片。</td><td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2066747668341129279"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2066747646191038464/pu/img/bAju6QTXSXR-WyYD?format=webp&amp;name=small" alt="一条街从旧集市一路变到未来都市" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-129279&amp;lang=zh">一条街从旧集市一路变到未来都市</a></b><br><sub>Agnes Video 2.0 · @agnesai_sapiens · 🔖 1</sub><br>同一条街一口气穿越几个时代：马车和冒烟的老房子变成车流和巨幅广告牌，最后通向未来都市。</td><td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2072209311640522886"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2072209281613459456/pu/img/Z7h5R-jz7JRRBQb2?format=webp&amp;name=small" alt="雪豹从结冰的山脊上跃出" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-522886&amp;lang=zh">雪豹从结冰的山脊上跃出</a></b><br><sub>Agnes Video 2.5 Preview · @agnesai_sapiens · ♥ 17</sub><br>先是雪豹趴在长着地衣的石头间，琥珀色眼睛和挂霜爪子的特写；接着从雪脊上一跃而出，背后是层层蓝色雪山，最后爪子踩进细雪。结尾是一页接口推广画面。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2072609721559777717"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2072609697887117312/pu/img/aMaWA6mxr66R5FHC?format=webp&amp;name=small" alt="野马蹚过秋天林间的小溪" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-777717&amp;lang=zh">野马蹚过秋天林间的小溪</a></b><br><sub>Agnes Video 2.5 · @agnesai_sapiens · ♥ 7</sub><br>几匹深棕色的马走进秋色树林里的浅溪，蹄下溅起水花。官方用它展示 Agnes Video 2.5 Preview 的动作和水面表现。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2068559599616004477"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2068559578942357504/pu/img/m-_MYGY4-qOmSaRp?format=webp&amp;name=small" alt="复古手提箱里装着一座迷你机场" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-004477&amp;lang=zh">复古手提箱里装着一座迷你机场</a></b><br><sub>Agnes Video 2.0 · @agnesai_sapiens · ♥ 2</sub><br>老式手提箱打开，里面是一整座微缩机场，有航站楼、塔台、飞机和旅客，镜头一路推进看细节。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2072953434681008367"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2072953408902860801/pu/img/pD1hH1u4ke3C4FOa?format=webp&amp;name=small" alt="小鹿穿过蘑菇林朝镜头走来" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-008367&amp;lang=zh">小鹿穿过蘑菇林朝镜头走来</a></b><br><sub>Agnes Video 2.5 · @agnesai_sapiens · ♥ 17</sub><br>一镜到底的 3D 动画：梅花小鹿踩着林间阳光穿过蘑菇丛，一步步走到镜头跟前。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/agnesai_sapiens/status/2070837389946200316"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2070837363920523264/pu/img/w5gVCSA3hhn6sJf0?format=webp&amp;name=small" alt="两只猫在厨房里做饭" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-200316&amp;lang=zh">两只猫在厨房里做饭</a></b><br><sub>Agnes Video 2.5 Preview · @agnesai_sapiens · 🔖 2</sub><br>竖屏短片：穿番茄图案围裙的橘猫和一只白色长毛猫在厨房忙活，炒面条、切胡萝卜，再眯着眼尝一口汤。结尾是一页接口推广画面。</td><td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2068938993257881846"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2068938967962009600/pu/img/fIlHtNta2ZD_0NVX?format=webp&amp;name=small" alt="蒲公英种子飘着飘着变成蝴蝶" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-881846&amp;lang=zh">蒲公英种子飘着飘着变成蝴蝶</a></b><br><sub>Agnes Video 2.0 · @agnesai_sapiens · 🔖 2</sub><br>逆光草地上，风吹散蒲公英，飘起的绒毛慢慢变成一只只白蝴蝶。用 Agnes Video 2.0 生成。</td><td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2067472438523253077"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2067472417430102016/pu/img/8bY4DXI0ru8Gq6JE?format=webp&amp;name=small" alt="油画里的贵妇迈出了金色画框" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-253077&amp;lang=zh">油画里的贵妇迈出了金色画框</a></b><br><sub>Agnes Video 2.0 · @agnesai_sapiens · ♥ 1</sub><br>博物馆里一幅古典肖像动了起来，画中女子越过金色画框，探进现实空间。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2065298100613214675"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2065298079939436544/pu/img/T6bvDX976Nx0pjCi?format=webp&amp;name=small" alt="小橘猫从牛仔外套口袋里探出头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-214675&amp;lang=zh">小橘猫从牛仔外套口袋里探出头</a></b><br><sub>Agnes Video 2.0 · @agnesai_sapiens · 🔖 11</sub><br>一只小橘猫从牛仔外套的口袋里探出脑袋东张西望，接着用两只爪子捧出一颗小红心。这是 Agnes 官方放出的 Agnes Video 2.0 样片。</td><td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2071488398687154331"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2071488372296589312/pu/img/kLAFHrAdXc7FjJef?format=webp&amp;name=small" alt="刀在木砧板上切开牛油果" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-154331&amp;lang=zh">刀在木砧板上切开牛油果</a></b><br><sub>Agnes Video 2.5 · @agnesai_sapiens · 🔖 2</sub><br>厨房短片：一颗牛油果先整颗摆在木砧板上，接着特写刀刃压进疙疙瘩瘩的果皮，最后摊成两半露出果核。这是 Agnes 团队分享的 Agnes Video 2.5 Preview 样片。</td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
