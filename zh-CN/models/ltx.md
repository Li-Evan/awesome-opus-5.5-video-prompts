# LTX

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
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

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

本站按官方写法写的语法示例，效果因次而异。

**单个连续镜头：动作按顺序写，情绪靠呼气和笑来表现，声音和台词放最后。**

```text
Close shot of an old potter at a spinning wheel in a sunlit workshop, clay dust hanging in the window light. Her wet thumbs press into the centre of the clay and a bowl opens, its walls rising slowly between her hands. She stops the wheel, tilts her head, lets out a long breath and smiles. The camera drifts in from the side and settles on the rim of the bowl and her muddy fingers. We hear the wheel slow to a stop and sparrows outside; she says quietly in English with a soft Irish accent, "There you are."
```

**三个镜头，写明硬切；切过去时重新点明人物，声音一直延续。**

```text
Wide shot of a night laundromat, cold fluorescent light on pale green tiles. A young man in a green hoodie sits on a plastic chair, watching a washer tumble. Hard cut to a close-up of the same young man in the green hoodie as the machine stops; he frowns and leans forward. "Come on," he mutters. Hard cut to the washer door swinging open: one red sock lies on top of a pile of pink shirts. The hum of the dryers carries on across every cut, then a single beep.
```

[官方提示指南 ↗](https://docs.ltx.io/api-documentation/implementation-guides/prompting-guide) · [LTX ↗](https://ltx.io/model/ltx-2-5)

## 官方公开、可直接复制的提示词

### 对镜头夸“最好用的工具”

先描述画面，再按顺序写声音和台词，连两句话之间的吸鼻声都写上。

```text
A medium close-up shot features a Caucasian man with a beard, wearing a green and white baseball cap without any letters on the front, and a light blue shirt over a white t-shirt. He is positioned in the center of the frame, looking intently directly at the camera, his eyes focused on camera. His facial expression is one of deep concentration, with his brow slightly raised. As he looks straight at the camera, a quick sniff sound is heard, and then he speaks with a deep male voice and a satisfied tone, saying, 'I think it's so good.' The camera remains static throughout, maintaining a shallow depth of field, which keeps the man in sharp focus while the background is softly blurred, showing a beige wall behind him. After a brief pause, another short, audible sniff is heard. The man then continues to speak, his voice maintaining the same quality, as he states, 'So good. So good.' He elaborates further, emphasizing his point with a final statement, 'This got to be, it's got to be the best tool I've ever seen.'
```

<details><summary>中文译文</summary>

```text
中近景：一个留胡子的白人男子，戴一顶正面没有任何字样的绿白相间棒球帽，白 T 恤外面套一件浅蓝衬衫。他位于画面中央，专注地直视镜头，眼睛盯着镜头。神情非常专注，眉毛微微挑起。他直视镜头时，传来一声很快的吸鼻声，然后他用低沉的男声、满意的语气说：'I think it's so good.' 全程镜头固定，浅景深，人物清晰、背景柔和虚化，身后能看到一面米色墙。停顿片刻后又传来一声短促清楚的吸鼻声。接着他用同样的声音继续说：'So good. So good.' 他进一步强调，最后说：'This got to be, it's got to be the best tool I've ever seen.'
```

</details>

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/README.md?plain=1#L59) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · 提示词原样取自 README 和 LTX-2 训练器的示例配置（YAML 折行已合并）。© Lightricks，Apache-2.0，这是代码仓库的许可证；模型权重另有许可证。</sub>

### 在家办公的书桌一角

先写动作，再写光线，最后单独一句把所有声音列出来。

```text
A woman with long brown hair sits at a wooden desk in a cozy home office, typing on a laptop while occasionally glancing at notes beside her. Soft natural light streams through a large window, casting warm shadows across the room. She pauses to take a sip from a ceramic mug, then continues working with focused concentration. The audio captures the gentle clicking of keyboard keys, the soft rustle of papers, and ambient room tone with occasional distant bird chirps from outside.
```

<details><summary>中文译文</summary>

```text
一位棕色长发的女子坐在温馨家庭办公室的木书桌前，敲着笔记本电脑，偶尔瞄一眼旁边的笔记。柔和的自然光从大窗户照进来，在房间里投下暖色的影子。她停下来端起陶瓷马克杯喝了一口，然后继续专心工作。声音里有轻轻的键盘敲击声、纸张的沙沙声、房间的环境底噪，偶尔传来窗外远处的鸟鸣。
```

</details>

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/t2v_lora.yaml#L201) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · 提示词原样取自 README 和 LTX-2 训练器的示例配置（YAML 折行已合并）。© Lightricks，Apache-2.0，这是代码仓库的许可证；模型权重另有许可证。</sub>

### 厨师用镊子摆盘

精细的手部动作，配上对得上的后厨声音。

```text
A chef in a white uniform stands in a professional kitchen, carefully plating a gourmet dish with precise movements. Steam rises from freshly cooked vegetables as he arranges them with tweezers. The stainless steel surfaces gleam under bright overhead lights, and various pots simmer on the stove behind him. The audio features the sizzling of pans, the clinking of utensils against plates, and the ambient hum of kitchen ventilation.
```

<details><summary>中文译文</summary>

```text
一位穿白色厨师服的厨师站在专业厨房里，动作精准地给一道精致菜肴摆盘。他用镊子摆放刚出锅的蔬菜，热气升腾。不锈钢台面在明亮的顶灯下发亮，身后灶台上几口锅正小火炖着。声音里有煎锅的滋滋声、餐具碰盘子的叮当声和厨房排风扇的嗡嗡声。
```

</details>

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/t2v_lora.yaml#L208) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · 提示词原样取自 README 和 LTX-2 训练器的示例配置（YAML 折行已合并）。© Lightricks，Apache-2.0，这是代码仓库的许可证；模型权重另有许可证。</sub>

### 晴天公园里的小路漫步

舒缓连续的动作，加上一层层户外声音；仓库里用来验证视频到视频训练。

```text
A man in a casual blue jacket walks along a winding path through a lush green park on a bright sunny afternoon. Tall oak trees line the pathway, their leaves rustling gently in the breeze. Dappled sunlight creates shifting patterns on the ground as he strolls at a relaxed pace, occasionally looking up at the scenery around him. The audio captures footsteps on gravel, birds singing in the trees, distant children playing, and the soft whisper of wind through the foliage.
```

<details><summary>中文译文</summary>

```text
一个穿蓝色休闲夹克的男人，在晴朗的午后沿着郁郁葱葱的公园里一条蜿蜒小路走着。高大的橡树立在路两旁，树叶在微风里轻轻作响。阳光透过树叶在地上投下晃动的光斑，他悠闲地走着，偶尔抬头看看周围的风景。声音里有踩在碎石路上的脚步声、树上的鸟叫、远处孩子的嬉闹和风吹树叶的沙沙声。
```

</details>

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/v2v_ic_lora.yaml#L221) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · 提示词原样取自 README 和 LTX-2 训练器的示例配置（YAML 折行已合并）。© Lightricks，Apache-2.0，这是代码仓库的许可证；模型权重另有许可证。</sub>

### 窗台上盯着小鸟的橘猫

耳朵抖动这类小动作让静坐的猫活起来，声音保持轻柔。

```text
A fluffy orange tabby cat sits perfectly still on a wooden windowsill, its green eyes intently tracking small birds hopping on a branch just outside the glass. The cat's ears twitch and rotate, following every movement. Warm afternoon light illuminates its fur, creating a soft golden glow. Behind the cat, a cozy living room with a bookshelf and houseplants is visible. The audio features gentle purring, occasional soft meows, muffled bird chirps through the window, and quiet ambient room sounds.
```

<details><summary>中文译文</summary>

```text
一只毛茸茸的橘色虎斑猫一动不动地坐在木窗台上，绿眼睛紧盯着玻璃外树枝上蹦跳的小鸟。猫耳朵不时抖动、转向，跟着小鸟的每一个动作。午后暖光照在它的毛上，泛出柔和的金色。猫身后是一间有书架和绿植的温馨客厅。声音里有轻轻的呼噜声、偶尔的小声喵叫、隔着窗户闷闷的鸟鸣和安静的室内环境声。
```

</details>

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/v2v_ic_lora.yaml#L232) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · 提示词原样取自 README 和 LTX-2 训练器的示例配置（YAML 折行已合并）。© Lightricks，Apache-2.0，这是代码仓库的许可证；模型权重另有许可证。</sub>

## 社区案例（15）

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1uxxfzo/i_love_ltx23_cant_believe_we_have_free_things/"><img src="https://external-preview.redd.it/d2x0djI1cTE0a2RoMa7lnxwvVO0pW-tWmBwp-5ZRKCHCTYOzRxaambNqFodh.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=264e0a0ee128c65663dde40b56f7a1f7628e116e" alt="复古油画风的餐馆、扶梯与酒馆" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=beautiful_egg6188-1uxxfzo&amp;lang=zh">复古油画风的餐馆、扶梯与酒馆</a></b><br><sub>LTX 2.3 · u/Beautiful_Egg6188 · ♥ 1.7k</sub><br>女人在热闹的餐馆里发呆、乘扶梯、在昏暗酒馆里抽烟，画面是温暖的油画质感。静帧用 Krea 2 加作者自训的 LoRA 生成，再用 LTX 2.3 以 18 帧、720p 做成视频。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tanzim31-1qflmgy&amp;lang=zh">霓虹雨夜达卡的女特工故事</a></b><br><sub>LTX 2 · u/tanzim31 · ♥ 357</sub><br>插画风画面跟着一位神秘女子穿过湿漉漉的街道和天台。用 LTX-2 在 12GB 的 RTX 3060 上生成，每段 8 秒带声音约 12 分钟，文生视频和 Midjourney 静帧图生视频混着用。</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/StableDiffusion/comments/1uz6nza/in_love_with_how_simple_the_process_is_ltx23krea2/"><img src="https://external-preview.redd.it/NzhuNDhxcjJ1dGRoMcF5K-rBEOBDqgc09W81q8UWUJa81cfc2W44DJs-aiab.png?width=320&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=98c202862e314140984949203c532f761a26ebf7" alt="油画质感女生的居家夜晚" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=beautiful_egg6188-1uz6nza&amp;lang=zh">油画质感女生的居家夜晚</a></b><br><sub>LTX 2.3 · u/Beautiful_Egg6188 · ♥ 1.8k</sub><br>油画质感的黑发女生在暖色室内灯光下端着饮料、做饭、看手机，半分钟的短片由 LTX 2.3 配合 Krea 2 做成。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=d_studioproject-684644&amp;lang=zh">微缩小镇里的巨人女生：LTX 2.5 功能宣传</a></b><br><sub>LTX 2.5 · @D_studioproject · 🔖 160</sub><br>LTX 2.5 的功能宣传片：戴帽子的女生先在棚里翻报纸，再变成巨人站在粉彩小镇里、躺在泳池中被小人拉绳捆住，大字标题介绍多镜头、HDR 和 8K。作者用 LTX 2.5 制作，并说一条提示词就能写出带切镜、对白和声音的整段戏。</td><td width="33%" valign="top"><a href="https://x.com/EugenioFierro3/status/1983946989462040613"><img src="https://pbs.twimg.com/amplify_video_thumb/1983946747635253248/img/AZApgmOiJQdPs4T4?format=webp&amp;name=small" alt="女指挥官在战场上鼓舞残部" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=eugeniofierro3-040613&amp;lang=zh">女指挥官在战场上鼓舞残部</a></b><br><sub>LTX 2 · @EugenioFierro3 · 🔖 29</sub><br>穿外骨骼、满脸尘土的女指挥官对着疲惫的士兵喊话动员，镜头随后拉到举着红色战旗的大军。用 LTX-2 Fast 生成，帖子给出了含台词、运镜和声音设计的完整提示词。</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=zshO2oy_s1w"><img src="https://i.ytimg.com/vi/zshO2oy_s1w/maxresdefault.jpg" alt="月球车故事：四个开源模型同题对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-zsho2oy_s1w&amp;lang=zh">月球车故事：四个开源模型同题对比</a></b><br><sub>Kandinsky Video 6.0 Lite · @Applied AI Notes</sub><br>四宫格画面里，宇航员驾着发光月球车驶过月面，在火箭旁停车下来，右下角一格是 Kandinsky 6.0 Lite。作者 Applied AI Notes 说，各模型都从自己上一场的尾帧接着生成下一场，统一为 720p、无声。</td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/wilzap/status/2106854902035083328"><img src="https://pbs.twimg.com/amplify_video_thumb/2106854075832602625/img/lkRNHT7xJHvUaHoo?format=webp&amp;name=small" alt="狐狸和熊猫在红鸟居前过招" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=wilzap-083328&amp;lang=zh">狐狸和熊猫在红鸟居前过招</a></b><br><sub>LTX 2.5 · @wilzap · 🔖 3</sub><br>红色鸟居间，穿蓝衣的狐狸和穿红衣的熊猫像功夫片一样过招。作者先在 Blender 里做 3D 参考，再配提示词交给 LTX 2.5，觉得这样出来的效果更好。</td><td width="33%" valign="top"><a href="https://x.com/HBCoop_/status/1997700238828568730"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1997700182079574016/pu/img/3WgOmHUz5ujEFJiF?format=webp&amp;name=small" alt="八个模型同拍流星雨大逃亡" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hbcoop_-568730&amp;lang=zh">八个模型同拍流星雨大逃亡</a></b><br><sub>Veo 3.1 · @HBCoop_ · 🔖 322</sub><br>父女俩在郊区街道上狂奔，头顶流星划过。同一份分栏提示词分别跑 Veo 3.1、Sora 2 Pro、可灵 2.6、Ray3、Wan 2.5、Hailuo 2.3、LTX-2 Pro 和 Seedance Pro，各抽 4 次挑最好的，没声音的用 Mirelo 和 ElevenLabs 补音效。</td><td width="33%"></td>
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
<td width="33%" valign="top"><a href="https://x.com/AmirMushich/status/2098464881498370090"><img src="https://pbs.twimg.com/amplify_video_thumb/2098459847088103424/img/8Q85Yp1K30Liqsz0?format=webp&amp;name=small" alt="用 AI 视频做转场的汽车选配网页" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=amirmushich-370090&amp;lang=zh">用 AI 视频做转场的汽车选配网页</a></b><br><sub>LTX · @AmirMushich · 🔖 598</sub><br>汽车展示网页里，换车漆、开前盖、剥开看底盘电池都是顺滑的视频过渡。作者让编程助手接入 LTX API 生成转场，车色和轮毂用 GPT Images 2.5 做，全程没建 3D 模型，并附上代码仓库和建站提示词。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/deadsun_0/status/2088358218862899247"><img src="https://pbs.twimg.com/amplify_video_thumb/2088350412898222080/img/HIVG6q-ZzSwB5ZBx?format=webp&amp;name=small" alt="红衣女歌手在暖光舞台献唱" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=deadsun_0-899247&amp;lang=zh">红衣女歌手在暖光舞台献唱</a></b><br><sub>LTX 2.5 · @deadsun_0 · 🔖 1.1k</sub><br>穿红色高领衫的女歌手对着麦克风演唱的近景，歌由 MiniMax Music 3 生成，画面由 LTX 2.5 生成。两样都在一张 RTX 3060 上本地免费跑完。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2061494730417115402"><img src="https://pbs.twimg.com/amplify_video_thumb/2061494075141091328/img/W480mMydQ2Rv1UW5?format=webp&amp;name=small" alt="沸水溢锅：四个图生视频模型同场对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=artificialanlys-115402&amp;lang=zh">沸水溢锅：四个图生视频模型同场对比</a></b><br><sub>Cosmos 3 · @ArtificialAnlys · 🔖 1</sub><br>四宫格把同一张厨房静图动起来：Cosmos 那格里锅中泡沫漫出、浇到点燃的灶眼上，LTX-2 Pro、Wan 2.2 和 HunyuanVideo-1.5 的处理各不相同。Artificial Analysis 用同一张首帧加一句指令制作，随图生视频榜单结果一起发布。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/AmirMushich/status/2131449211287666918"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2131449162738589696/pu/img/SE6odu0oYtJ2LBrU?format=webp&amp;name=small" alt="AI 生成的火焰变成网页游戏爆炸" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=amirmushich-666918&amp;lang=zh">AI 生成的火焰变成网页游戏爆炸</a></b><br><sub>LTX 2.5 · @AmirMushich · 🔖 89</sub><br>浏览器里的第一人称射击游戏，爆炸特效来自几秒钟的 LTX 2.5 火焰视频：Claude 把素材切成还能照亮场景的 3D 精灵图，两次生成约花 1 美元，帖子里附提示词。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=alexfredo87-894104&amp;lang=zh">用 AI 视频深度图驱动游戏面部</a></b><br><sub>LTX 2 · @alexfredo87 · 🔖 706</sub><br>开发者用 LTX 2 这类 AI 生成说话的表情视频，再提取深度图去推动面具顶点，让游戏角色的脸随台词动起来；作者称在一体机 VR 里效果不错。</td><td width="33%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/comfyui/comments/1tw6zsc/ltx23_union_control_lora_8gb_vram/"><img src="https://external-preview.redd.it/cWg1cXRxNWduNTVoMWQfDSZOYwKhGzpnJzlg3K_BLpWxpbYHVM5rYw5-u4eq.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=cd6c2beb07d640ddb79fe17d6135510ba5ccd396" alt="拿毛巾比划，变成丛林耍蛇人" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bigboss_97-1tw6zsc&amp;lang=zh">拿毛巾比划，变成丛林耍蛇人</a></b><br><sub>LTX 2.3 · u/big-boss_97 · ♥ 602</sub><br>男人在家拿卷起的毛巾比划，LTX-2.3 把同样的动作变成丛林里摆弄大蛇。参考图用 Nano Banana 生成，在 8GB 显存的 RTX 4070 上约跑 900 秒。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
