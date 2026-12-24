# FLUX Video

[← 全部模型](../../README.zh-CN.md) · [English](../../models/flux-video.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=flux-video&lang=zh)

> 用文字、首帧图，或最多 8 个图片、视频、音频参考生成 5 到 20 秒的有声视频，也能直接改现成片段。

| | |
|---|---|
| **最新版本** | 3.1 |
| **发布时间** | 2026-12-09 |
| **状态** | 可用 |
| **厂商** | Black Forest Labs |
| **哪里能用** | Black Forest Labs API；权重不公开 |
| **价格** | 原价每秒 0.10–0.44 美元；12 月 23 日前五折，之后到 1 月 6 日七五折 |
| **单条时长** | 5–20 秒，或自动 |
| **分辨率** | HD（1280×704）到 4K，24 帧 |
| **声音** | 一定带声音，和画面同步 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

FLUX 3 Video（预览版）仍可用：要多关键帧、草稿模式或续写视频就用它。fal 还提供它和 Black Forest Labs 合作后训练的 FLUX 3 Max。视频模型权重目前只对企业授权，还不能公开下载。

## FLUX Video 提示词怎么写

**公式**

```text
[景别和运镜]：[主体] 在 [地点] [动作]。[光线和风格]。
0–[x] 秒：[第一段动作]。[x]–[y] 秒：[第二段]。（不切镜就写 Single continuous shot, no cuts.）
[谁] 说：“[台词]”。环境声：[…]。音效：[…]。配乐：[…]。
参考：image 1 是[人物]；image 2 是[场景]；video 1 只取动作，不要里面的[人或背景]。
```

**要这样写**

- 素材写作 image 1、video 1、audio 1（不加 @），逐个说明用途。
- 参考视频只借动作时，写清不要里面的人和场景。
- 台词加引号并写明谁说，英文每句约 12 个词以内。
- 按时间段写动作（0–3 秒：……），切镜要标出来，不切就写明一镜到底。
- 环境声、音效、配乐分开写，说清声音从哪里来。
- 长内容拆成短镜头逐个做，每次用 1 到 3 个参考。

**别这样写**

- 别写“保持安静”，直接写想听到什么声音。
- start_frame 不能和参考素材一起用。
- 一张参考图只放一个主体，别把好几个人挤在一起。
- 别一次塞太多参考，也别指望长段打斗戏能稳。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**先分工，再写动作、一句短台词和具体声音。**

```text
image 1 is the chef. image 2 is the kitchen. The chef from image 1 works in the kitchen of image 2, tossing vegetables in a wok as flames jump. Single continuous shot, no cuts, slow push-in. She says "Ninety seconds, that's all it needs." Ambience: extractor fan hum. Effects: oil sizzling.
```

**按时间段分镜，声音分层写。**

```text
0-3 s: wide shot of a lighthouse keeper climbing a spiral stair with a lantern. 3-6 s: cut to a close-up of his hand lighting the great lamp. 6-10 s: cut outside as the beam sweeps across a dark, rough sea. Ambience: wind and waves. Effects: boots on iron steps, the lamp catching. Music: low solo cello.
```

[官方提示指南 ↗](https://docs.bfl.ml/guides/prompting_video_overview) · [FLUX Video ↗](https://bfl.ai/blog/flux-3-1-video)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 气象主播对镜头说一句话

引号写台词，点明语气和灯光，并明确不要画面文字和字幕。

```text
A weather presenter on camera in front of a stylized storm map, speaking directly to
the lens: "Storm season is here, and this time, we're ready." Confident delivery,
clean studio lighting. No on-screen text, no subtitles.
```

<details><summary>中文译文</summary>

```text
一位气象主播站在风格化的风暴地图前，直视镜头说：“风暴季来了，这一次，我们准备好了。”语气自信，演播室灯光干净。画面里不要任何文字，不要字幕。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-audio-dialogue/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

### 人声、咖啡馆环境声与钢琴的分层

用大白话写混音：人声在前，环境声压低，音乐后段进入且不盖人声。

```text
Her line is foreground and fully intelligible. Café chatter and espresso hiss remain
low and diffuse. A restrained piano pulse enters beneath the final words without
masking them.
```

<details><summary>中文译文</summary>

```text
她的台词在前景，清晰可辨。咖啡馆的交谈声和浓缩咖啡机的嘶嘶声保持低而散。最后几个词响起时，一段克制的钢琴律动在人声之下进入，但不盖住人声。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-audio-dialogue/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

### 瓷杯落地与碎裂声同步

把声音绑在具体动作上（“杯子撞上瓷砖时”），让声音落在正确的帧上。

```text
As the cup hits the tile, it cracks with one sharp ceramic snap.
```

<details><summary>中文译文</summary>

```text
杯子撞上瓷砖的瞬间裂开，发出一声清脆的陶瓷脆响。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-audio-dialogue/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

### 首尾帧之间的花苞绽放

给了首尾帧，就只写中间怎么动、哪些东西必须不变。

```text
The camera continues a slow push-in as the closed flower opens naturally into the final
bloom. The stem remains fixed in place, the same soft morning light holds across the
shot, and a light breeze moves the surrounding leaves without changing the composition.
```

<details><summary>中文译文</summary>

```text
摄影机继续缓慢推近，闭合的花朵自然绽放成最终盛开的样子。花茎位置不动，同样柔和的晨光贯穿整个镜头，微风拂动周围的叶子，但不改变构图。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-keyframes-continuation/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

### 续写：骑马冲进浓雾

续写提示词要点明跨过接缝延续什么：动势、机位和声音。

```text
Continue from the rider's existing forward momentum. The camera keeps the same low
trailing angle as the horse crests the hill and enters dense fog; hoofbeats and wind
carry across the boundary without a reset.
```

<details><summary>中文译文</summary>

```text
顺着骑手原有的前冲势头继续。马匹翻过山脊进入浓雾时，摄影机保持同样的低位尾随角度；蹄声和风声跨过接缝延续，不重新开始。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-keyframes-continuation/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

### 沙漠公路的三镜硬切

给每个镜头编号、写明 HARD CUT，镜头间拉开景别和场所差异，音乐底贯穿全程。

```text
SHOT ONE: wide aerial of a desert highway at dawn, a single red car speeding through.
HARD CUT. SHOT TWO: interior close-up, the driver's hands drumming the wheel to the radio.
HARD CUT. SHOT THREE: from the roadside, the car shrinking into the heat haze.
Warm engine hum under one continuous music bed across all three shots.
```

<details><summary>中文译文</summary>

```text
镜头一：黎明时分沙漠公路的大远景航拍，一辆红色汽车飞驰而过。
硬切。镜头二：车内特写，司机的手跟着收音机敲打方向盘。
硬切。镜头三：从路边看去，汽车在热浪里越缩越小。
温暖的引擎嗡鸣垫在同一条音乐底下，贯穿三个镜头。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-prompt-doctor/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

### 70 年代 Super 8 家庭录像（模板）

写出这种介质的物理缺陷（颗粒、圆角片门、抖动、接片跳帧），别只说“复古”。

```text
Super 8 home-movie footage from the 1970s. [SUBJECT AND ACTION] in [SETTING], warm
afternoon light. Heavy warm-toned film grain, rounded film-gate corners, blooming
highlights, dust and hair visible in the gate, slight gate weave, occasional splice jump.
Handheld, softly focused, saturated faded film color.
```

<details><summary>中文译文</summary>

```text
1970 年代的 Super 8 家庭录像画面。[主体与动作]在[场景]里，午后暖光。浓重的暖色胶片颗粒、圆角片门、高光泛开、片门里的灰尘和毛发、轻微片门抖动、偶尔的接片跳帧。手持、焦点偏软、饱和但褪色的胶片色彩。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-archival-formats/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

### 80 年代 VHS 摄像机画面（模板）

4:3 黑边、色彩渗色、磁头切换带这些具体瑕疵，才能让年代感成立。

```text
1980s VHS camcorder footage, soft and visibly low-resolution, 4:3 pillarboxed.
[SUBJECT AND ACTION] in [SETTING]. Heavy chroma bleed, horizontal scan lines, a magenta
head-switching band along the bottom of frame, tracking-error flicker, washed-out
low-contrast color. Bright sources bloom as a soft haze rather than a sharp flare.
```

<details><summary>中文译文</summary>

```text
1980 年代 VHS 家用摄像机画面，柔和、清晰度明显很低，4:3 两侧黑边。[主体与动作]在[场景]里。严重的色彩渗色、横向扫描线、画面底部一条品红色磁头切换带、跟踪误差闪烁、发白的低对比色彩。亮光源晕成一团柔雾，而不是锐利眩光。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-archival-formats/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

### 60 年代 16mm 纪录片质感（模板）

胶片偏色、划痕和现场光共同定义年代纪录片质感。

```text
16mm documentary footage from the 1960s. [SUBJECT AND ACTION] in [SETTING]. Muted
green-leaning film stock, handheld weave, visible print wear and vertical scratches,
shallow depth of field from a fast prime, available light only.
```

<details><summary>中文译文</summary>

```text
1960 年代的 16mm 纪录片画面。[主体与动作]在[场景]里。偏绿的低饱和胶片、手持晃动、明显的拷贝磨损和竖向划痕、大光圈定焦镜头带来的浅景深、只用现场光。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-archival-formats/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

## 社区案例（17）

### 🚀 产品发布与广告

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/genel_ai/status/2083477122895733012"><img src="https://pbs.twimg.com/amplify_video_thumb/2083476528659365888/img/yAB9OhxUoCPTIKcZ?format=webp&amp;name=small" alt="昭和味十足的日本麦茶广告" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=genel_ai-733012&amp;lang=zh">昭和味十足的日本麦茶广告</a></b><br><sub>FLUX Video 3 · @genel_ai · 🔖 72</sub><br>仿昭和年代的 4:3 电视广告：两位女子坐在摆着电扇、爬着牵牛花的木廊下聊天，随后麦茶倒进加冰的杯子，一家人在廊下喝起来，最后定格在产品包装上。用 FLUX 3 Video 制作。</td><td width="50%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/umesh_ai/status/2082010903097311553"><img src="https://pbs.twimg.com/amplify_video_thumb/2082010486925910016/img/mmlugUbnEmrXDugu?format=webp&amp;name=small" alt="渔夫拉起沉水自行车，水上水下同步" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=umesh_ai-311553&amp;lang=zh">渔夫拉起沉水自行车，水上水下同步</a></b><br><sub>FLUX Video 3 · @umesh_ai · 🔖 144 · <a href="https://x.com/umesh_ai/status/2082010903097311553">提示词 ↗</a></sub><br>黄昏分屏里，一边是老渔夫吃力地拉绳，另一边是水下缠着水草的自行车被一点点拽起。用 FLUX 3 按分段计时的提示词生成，再用 Topaz 放大。</td><td width="50%" valign="top"><a href="https://x.com/venturetwins/status/2080318877154852912"><img src="https://pbs.twimg.com/amplify_video_thumb/2080317576668991488/img/ycIuWrrGoD0v19Nz?format=webp&amp;name=small" alt="卷毛狗、抛面团、夜街老车的电影感片段" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=venturetwins-852912&amp;lang=zh">卷毛狗、抛面团、夜街老车的电影感片段</a></b><br><sub>FLUX Video 3 · @venturetwins · 🔖 263</sub><br>几段暖色电影感画面：车窗里探头的卷毛狗、抛披萨面团的厨师、昏暗街道上的老式汽车。作者试用 FLUX 3 几周后说，一个提示词就能生成最长 20 秒的多镜头视频。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/umesh_ai/status/2100598282271781096"><img src="https://pbs.twimg.com/amplify_video_thumb/2100596706916388865/img/LyTutCqEc5FWx8hy?format=webp&amp;name=small" alt="浓雾沼泽里提灯划舟的旅人" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=umesh_ai-781096&amp;lang=zh">浓雾沼泽里提灯划舟的旅人</a></b><br><sub>FLUX Video 3 · @umesh_ai · 🔖 105 · <a href="https://x.com/umesh_ai/status/2100598287544037831">提示词 ↗</a></sub><br>戴斗笠、穿长袍的人拨开垂根，在浓雾里从巨树之间划过，举起一盏油灯。用 FLUX 3 图生视频制作，作者公开了提示词。</td><td width="50%" valign="top"><a href="https://x.com/umesh_ai/status/2081664138942529601"><img src="https://pbs.twimg.com/amplify_video_thumb/2081663780132630528/img/mJv_BMsKvm0gNprw?format=webp&amp;name=small" alt="树篱分屏：一边看不见狗，一边全看见" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=umesh_ai-529601&amp;lang=zh">树篱分屏：一边看不见狗，一边全看见</a></b><br><sub>FLUX Video 3 · @umesh_ai · 🔖 446 · <a href="https://x.com/umesh_ai/status/2081664138942529601">提示词 ↗</a></sub><br>半边跟拍穿红外套的女子沿高树篱走路，另一半从高处还能看到树篱那头的金毛朝缺口跑去，最后狗钻出来和她碰面。用 FLUX 3 按详细的双机位提示词生成，再用 Topaz 放大。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/umesh_ai/status/2081376099519644043"><img src="https://pbs.twimg.com/amplify_video_thumb/2081375350022692864/img/AtIYneTgWh03tbT5?format=webp&amp;name=small" alt="雨中侍者与单车，双机位同步分屏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=umesh_ai-644043&amp;lang=zh">雨中侍者与单车，双机位同步分屏</a></b><br><sub>FLUX Video 3 · @umesh_ai · 🔖 193 · <a href="https://x.com/umesh_ai/status/2081376099519644043">提示词 ↗</a></sub><br>雨中的露天咖啡座左右同步呈现：一边是高处固定全景，一边是齐腰跟拍，骑车人从端着三杯饮料的侍者身边擦过。整条由 FLUX 3 按一段详细提示词生成，提示词里还写了接住快滑落的酒杯。</td><td width="50%" valign="top"><a href="https://x.com/seeksteve/status/2085582765911625959"><img src="https://pbs.twimg.com/media/HPF6btuXAAASKfo?format=webp&amp;name=small" alt="吹灭生日蜡烛，房间灯自己亮了" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=seeksteve-625959&amp;lang=zh">吹灭生日蜡烛，房间灯自己亮了</a></b><br><sub>FLUX Video 3 · @seeksteve · 🔖 71 · <a href="https://x.com/seeksteve/status/2085587042428129744">提示词 ↗</a></sub><br>颗粒感的老式家庭录像里，小女孩吹灭蜡烛后房间灯亮了起来，提示词里并没要求。作者借此说明 FLUX 3 会按常识补上下一步，完整提示词在首条评论里。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/Lars_pragmata/status/2130758689707700643"><img src="https://pbs.twimg.com/amplify_video_thumb/2130758002395230208/img/UPLGs1Qll0auclmd?format=webp&amp;name=small" alt="动漫黄昏镜头的三模型同题对比" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lars_pragmata-700643&amp;lang=zh">动漫黄昏镜头的三模型同题对比</a></b><br><sub>FLUX Video 3.1 · @Lars_pragmata · 🔖 30</sub><br>上中下三格分别是 FLUX 3.1 Video、Seedance 2.5 和 Black Falcon 按同一提示做的动漫场景：楼顶水塔上的少女、纸飞机和面部特写。统一 5 秒、480p，不给参考图。</td><td width="50%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2115990516055884194"><img src="https://pbs.twimg.com/amplify_video_thumb/2115990407234637824/img/I876wspj27fbE4Fo?format=webp&amp;name=small" alt="四个模型同题对比：小海龟下海" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artificialanlys-884194&amp;lang=zh">四个模型同题对比：小海龟下海</a></b><br><sub>Utopai X · @ArtificialAnlys · 🔖 1</sub><br>评测机构 Artificial Analysis 让四个模型用同一张首帧和同一段提示词出题：Utopai X 版里小海龟在沙滩上爬出一串印子，被浪一卷，接着在水下游走，后面依次是 Dreamina Seedance 2.5、MiniMax H3（768p）和 FLUX 3。原帖里手机打转和空中飞人两题是另外的视频，这条里看不到。</td><td width="50%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ozansihay/status/2085420070952649179"><img src="https://pbs.twimg.com/amplify_video_thumb/2085419634270851072/img/AG3fNuGcYtKaTg8F?format=webp&amp;name=small" alt="原始人恐龙演唱会：七个模型对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ozansihay-649179&amp;lang=zh">原始人恐龙演唱会：七个模型对比</a></b><br><sub>Seedance 2.5 · @ozansihay · 🔖 178 · <a href="https://x.com/ozansihay/status/2085420070952649179">提示词 ↗</a></sub><br>用同一条土耳其语提示词，让 FLUX 3、Seedance 2.0 和 2.5、MiniMax H3、Kling 3.0、Gemini Omni Flash、Grok Imagine 1.5 依次生成一场纪录片质感的原始人演唱会，恐龙就在附近走动。原帖附完整提示词。</td><td width="50%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/axsauer/status/2130715552788230307"><img src="https://pbs.twimg.com/amplify_video_thumb/2130715268858916864/img/rlWtMlLlzoHzZEiD?format=webp&amp;name=small" alt="灰模飞行渲成写实弗莱堡，还有巨型猞猁" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=axsauer-230307&amp;lang=zh">灰模飞行渲成写实弗莱堡，还有巨型猞猁</a></b><br><sub>FLUX Video 3.1 · @axsauer · 🔖 84</sub><br>左边是简单的 3D 灰模飞行，右边变成阳光下的弗莱堡：屋顶、城门塔楼、林荫道，还有一只巨型猞猁扒在塔上。作者是 FLUX 3.1 Video 项目负责人，把模型当渲染器用，再配参考图控制画面。</td><td width="50%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/cyrildiagne/status/2131312306516869274"><img src="https://pbs.twimg.com/amplify_video_thumb/2131311592482443264/img/enscrvQQ92nnKPWx?format=webp&amp;name=small" alt="拖动传送门，奔跑小人瞬间换世界" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cyrildiagne-869274&amp;lang=zh">拖动传送门，奔跑小人瞬间换世界</a></b><br><sub>FLUX Video 3.1 · @cyrildiagne · 🔖 75</sub><br>横拿的手机上，手指拖动传送门分界线，一个不停奔跑的小人穿过去就换了世界：有巨兽的雪地、办公室、林间小屋。作者在制作拆解里说，先用图生视频做一段跑步循环，再用 FLUX 3.1 Video 改风格做出 91 版，留下 50 个世界。</td><td width="50%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/umesh_ai/status/2080976216262414442"><img src="https://pbs.twimg.com/amplify_video_thumb/2080976013262254080/img/Ja5-AMiZPXxXrBQP?format=webp&amp;name=small" alt="便利店四分屏监控拍下一次购物" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=umesh_ai-414442&amp;lang=zh">便利店四分屏监控拍下一次购物</a></b><br><sub>FLUX Video 3 · @umesh_ai · 🔖 627 · <a href="https://x.com/umesh_ai/status/2080976216262414442">提示词 ↗</a></sub><br>15 秒的 FLUX 3 视频分成四个监控机位，拍一位顾客从货架到收银台的过程。提示词要求四个画面完全同步，实际时间戳对不齐，广角机位里也看不到顾客。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/blue_pen5805/status/2130716393452765460"><img src="https://pbs.twimg.com/amplify_video_thumb/2130716289471741953/img/Dd3qEya3avxYmKPd?format=webp&amp;name=small" alt="像面包一样的柴犬在家躺平" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=blue_pen5805-765460&amp;lang=zh">像面包一样的柴犬在家躺平</a></b><br><sub>FLUX Video 3.1 · @blue_pen5805 · 🔖 376</sub><br>像手机随手拍的竖屏镜头里，一只身形像面包的条纹柴犬在地板上打盹、靠着橱柜坐着、趴进水槽。作者发布时提到 FLUX 3.1 Video 据说很擅长参考生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/SoraAi/comments/1xgcofh/flux_is_very_close_to_being_the_same_as_sora_2/"><img src="https://external-preview.redd.it/a2RjZjRrZG5id3hoMToPwEeL9MIfmifsK4XZMOT7Jql8S0i5eSyrRnkaIYFm.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=267e8073099ad6944480ad86b0d5943f45202e3d" alt="执法记录仪拍到被意面淹没的厨师" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=elegant_cow454-1xgcofh&amp;lang=zh">执法记录仪拍到被意面淹没的厨师</a></b><br><sub>FLUX Video · u/Elegant_Cow454 · ♥ 205</sub><br>执法记录仪视角：一辆车塞满意大利面，满身酱汁的厨师坐在里面。作者用 Flux 生成，认为虽有瑕疵但已接近 Sora 2。</td><td width="50%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2115990513052705196"><img src="https://pbs.twimg.com/amplify_video_thumb/2115990230390259712/img/0NjCoiLZTLxonYR3?format=webp&amp;name=small" alt="四个模型同题对比：会说话的黄铜鸟" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artificialanlys-705196&amp;lang=zh">四个模型同题对比：会说话的黄铜鸟</a></b><br><sub>Utopai X · @ArtificialAnlys · 🔖 1</sub><br>评测机构 Artificial Analysis 让四个模型用同一张首帧和同一段提示词做一道对白口型题：酒店大堂里一男一女和一只爱插嘴的黄铜机械鸟聊天。先放 Utopai X 的版本，接着是 Seedance 2.5、MiniMax H3 和 FLUX 3。这段视频只有这一道题。</td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/KarolineGeorges/status/2102474373819199747"><img src="https://pbs.twimg.com/amplify_video_thumb/2102474008084054016/img/iVVdpozslTliTxnD?format=webp&amp;name=small" alt="刺绣花布质感的珍禽异兽" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=karolinegeorges-199747&amp;lang=zh">刺绣花布质感的珍禽异兽</a></b><br><sub>FLUX Video · @KarolineGeorges · 🔖 30</sub><br>黑底上出现猫头鹰、几只华丽的鸟，还有一个长着翅膀的小鹿脑袋，通体像用绣花、毛毡和珠片一层层缝出来的。作者在 Runway 里用 FLUX Video Edit 给旧作换上了新材质。</td><td width="50%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
