# LTX（LTX）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/ltx.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=ltx&lang=zh)

> 开源权重模型，画面和声音一起生成，文字、图片、音频、视频都能当输入。另有一套做画面修改、配音和 HDR 的控制插件。

| | |
|---|---|
| **最新版本** | 2.5 |
| **发布时间** | 2026-08-11 |
| **状态** | 可用 |
| **厂商** | Lightricks |
| **哪里能用** | Hugging Face 申请下载权重（显存 32GB 起）、LTX API、ComfyUI |
| **价格** | 年营收 1000 万美元以下可免费用权重；API 每秒 0.09-0.39 美元 |
| **单条时长** | 6-20 秒（API） |
| **分辨率** | 720p 到 4K |
| **声音** | 对白、音乐、环境声 |
| **输入方式** | 纯文字, 图生视频, 多参考素材, 视频输入与编辑 |

只有 Fast 档在 720p/1080p、24-25 帧时能出 20 秒，Pro 档最长 10 秒。

## LTX 提示词怎么写

**公式**

```text
[地点]里的[主体及可见细节]，[景别和画风]。
[光线、色调和质感]。
[主体]先[第一个动作]，接着[下一个动作]，[用身体反应表现情绪]。
镜头[怎么动、什么时候动]，最后停在[画面内容]。
[环境声或音乐]。[说话人]用[语言或口音]说：“[台词]”。
```

**要这样写**

- 写成连贯的一段话，4 到 8 句（英文用现在时）。
- 情绪用身体动作表现：咬紧下巴、慢慢呼气。
- 台词放进引号，注明语言或口音；停顿写成具体动作。
- 多镜头控制在 2 到 4 个，写明怎么切，每次重新点明人物。
- 交代切镜时声音怎么延续。

**别这样写**

- 别套用其他模型的标签写法。
- 别指望画面里的文字能写对。
- 别要混乱剧烈的物理运动，容易出怪画面。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**单个连续镜头：动作按顺序写，情绪靠呼气和笑来表现，声音和台词放最后。**

```text
Close shot of an old potter at a spinning wheel in a sunlit workshop, clay dust hanging in the window light. Her wet thumbs press into the centre of the clay and a bowl opens, its walls rising slowly between her hands. She stops the wheel, tilts her head, lets out a long breath and smiles. The camera drifts in from the side and settles on the rim of the bowl and her muddy fingers. We hear the wheel slow to a stop and sparrows outside; she says quietly in English with a soft Irish accent, "There you are."
```

**三个镜头，写明硬切；切过去时重新点明人物，声音一直延续。**

```text
Wide shot of a night laundromat, cold fluorescent light on pale green tiles. A young man in a green hoodie sits on a plastic chair, watching a washer tumble. Hard cut to a close-up of the same young man in the green hoodie as the machine stops; he frowns and leans forward. "Come on," he mutters. Hard cut to the washer door swinging open: one red sock lies on top of a pile of pink shirts. The hum of the dryers carries on across every cut, then a single beep.
```

[官方提示指南 ↗](https://docs.ltx.io/api-documentation/implementation-guides/prompting-guide) · [LTX ↗](https://ltx.io/model/ltx-2-5)

## 社区案例（11）

### 🎬 叙事短片与电影感

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1uxxfzo/i_love_ltx23_cant_believe_we_have_free_things/"><img src="https://external-preview.redd.it/d2x0djI1cTE0a2RoMa7lnxwvVO0pW-tWmBwp-5ZRKCHCTYOzRxaambNqFodh.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=264e0a0ee128c65663dde40b56f7a1f7628e116e" alt="复古油画风的餐馆、扶梯与酒馆" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=beautiful_egg6188-1uxxfzo&amp;lang=zh">复古油画风的餐馆、扶梯与酒馆</a></b><br><sub>LTX 2.3 · u/Beautiful_Egg6188 · ♥ 1.7k</sub><br>女人在热闹的餐馆里发呆、乘扶梯、在昏暗酒馆里抽烟，画面是温暖的油画质感。静帧用 Krea 2 加作者自训的 LoRA 生成，再用 LTX 2.3 以 18 帧、720p 做成视频。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tanzim31-1qflmgy&amp;lang=zh">霓虹雨夜达卡的女特工故事</a></b><br><sub>LTX 2 · u/tanzim31 · ♥ 357</sub><br>插画风画面跟着一位神秘女子穿过湿漉漉的街道和天台。用 LTX-2 在 12GB 的 RTX 3060 上生成，每段 8 秒带声音约 12 分钟，文生视频和 Midjourney 静帧图生视频混着用。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=d_studioproject-684644&amp;lang=zh">微缩小镇里的巨人女生</a></b><br><sub>LTX 2.5 · @D_studioproject · 🔖 160</sub><br>巨人女生在屋顶上摆弄一块面板，又躺到泳池边，身旁是粉彩小房子和忙碌的小人。作者用 LTX 2.5 制作，并说一条提示词就能写出带切镜、对白和声音的整段戏。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/EugenioFierro3/status/1983946989462040613"><img src="https://pbs.twimg.com/amplify_video_thumb/1983946747635253248/img/AZApgmOiJQdPs4T4.jpg" alt="女指挥官在战场上鼓舞残部" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=eugeniofierro3-040613&amp;lang=zh">女指挥官在战场上鼓舞残部</a></b><br><sub>LTX 2 · @EugenioFierro3 · 🔖 29</sub><br>穿外骨骼、满脸尘土的女指挥官对着疲惫的士兵喊话动员，镜头随后拉到举着红色战旗的大军。用 LTX-2 Fast 生成，帖子给出了含台词、运镜和声音设计的完整提示词。</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/StableDiffusion/comments/1uz6nza/in_love_with_how_simple_the_process_is_ltx23krea2/"><img src="https://external-preview.redd.it/NzhuNDhxcjJ1dGRoMcF5K-rBEOBDqgc09W81q8UWUJa81cfc2W44DJs-aiab.png?width=320&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=98c202862e314140984949203c532f761a26ebf7" alt="油画质感女生的居家夜晚" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=beautiful_egg6188-1uz6nza&amp;lang=zh">油画质感女生的居家夜晚</a></b><br><sub>LTX 2.3 · u/Beautiful_Egg6188 · ♥ 1.8k</sub><br>油画质感的黑发女生在暖色室内灯光下端着饮料、做饭、看手机，半分钟的短片由 LTX 2.3 配合 Krea 2 做成。</td><td width="33%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/wilzap/status/2106854902035083328"><img src="https://pbs.twimg.com/amplify_video_thumb/2106854075832602625/img/lkRNHT7xJHvUaHoo.jpg" alt="狐狸和熊猫在红鸟居前过招" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=wilzap-083328&amp;lang=zh">狐狸和熊猫在红鸟居前过招</a></b><br><sub>LTX 2.5 · @wilzap · 🔖 3</sub><br>红色鸟居间，穿蓝衣的狐狸和穿红衣的熊猫像功夫片一样过招。作者先在 Blender 里做 3D 参考，再配提示词交给 LTX 2.5，觉得这样出来的效果更好。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1qae922/ltx2_i2v_isnt_perfect_but_its_still_awesome_my/"><img src="https://external-preview.redd.it/cXpvZnQwemd4c2NnMZwB9rY3vv_wVvyDyHFnqKF8-61C7a8m8Asg44S7FFSI.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=35696019bc1fd15bc2644ffe787f71a1e210d909" alt="16G 显存本地跑出的对口型短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yanokusnir-1qae922&amp;lang=zh">16G 显存本地跑出的对口型短片</a></b><br><sub>LTX 2 · u/yanokusnir · ♥ 2.6k</sub><br>本地用 LTX-2 跑的一组图生视频：对视的情侣、抽雪茄的猪老大、对着镜子自拍聊天的两个女生等，首帧都用 Z-Image Turbo 生成。作者公开了 ComfyUI 工作流，以及让 16G 显卡正常出片的启动设置。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/AmirMushich/status/2098464881498370090"><img src="https://pbs.twimg.com/amplify_video_thumb/2098459847088103424/img/8Q85Yp1K30Liqsz0.jpg" alt="用 AI 视频做转场的汽车选配网页" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=amirmushich-370090&amp;lang=zh">用 AI 视频做转场的汽车选配网页</a></b><br><sub>LTX · @AmirMushich · 🔖 598</sub><br>汽车展示网页里，换车漆、开前盖、剥开看底盘电池都是顺滑的视频过渡。作者让编程助手接入 LTX API 生成转场，车色和轮毂用 GPT Images 2.5 做，全程没建 3D 模型，并附上代码仓库和建站提示词。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/deadsun_0/status/2088358218862899247"><img src="https://pbs.twimg.com/amplify_video_thumb/2088350412898222080/img/HIVG6q-ZzSwB5ZBx.jpg" alt="红衣女歌手在暖光舞台献唱" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=deadsun_0-899247&amp;lang=zh">红衣女歌手在暖光舞台献唱</a></b><br><sub>LTX 2.5 · @deadsun_0 · 🔖 1.1k</sub><br>穿红色高领衫的女歌手对着麦克风演唱的近景，歌由 MiniMax Music 3 生成，画面由 LTX 2.5 生成。两样都在一张 RTX 3060 上本地免费跑完。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/AmirMushich/status/2131449211287666918"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2131449162738589696/pu/img/SE6odu0oYtJ2LBrU.jpg" alt="AI 生成的火焰变成网页游戏爆炸" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=amirmushich-666918&amp;lang=zh">AI 生成的火焰变成网页游戏爆炸</a></b><br><sub>LTX 2.5 · @AmirMushich · 🔖 89</sub><br>浏览器里的第一人称射击游戏，爆炸特效来自几秒钟的 LTX 2.5 火焰视频：Claude 把素材切成还能照亮场景的 3D 精灵图，两次生成约花 1 美元，帖子里附提示词。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/comfyui/comments/1tw6zsc/ltx23_union_control_lora_8gb_vram/"><img src="https://external-preview.redd.it/cWg1cXRxNWduNTVoMWQfDSZOYwKhGzpnJzlg3K_BLpWxpbYHVM5rYw5-u4eq.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=cd6c2beb07d640ddb79fe17d6135510ba5ccd396" alt="拿毛巾比划，变成丛林耍蛇人" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bigboss_97-1tw6zsc&amp;lang=zh">拿毛巾比划，变成丛林耍蛇人</a></b><br><sub>LTX 2.3 · u/big-boss_97 · ♥ 602</sub><br>男人在家拿卷起的毛巾比划，LTX-2.3 把同样的动作变成丛林里摆弄大蛇。参考图用 Nano Banana 生成，在 8GB 显存的 RTX 4070 上约跑 900 秒。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
