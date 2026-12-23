# 万相（Wan）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/wan.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=wan&lang=zh)

> 阿里的视频模型。HappyWan 最多带 70 个参考素材，一次生成最长 45 秒的有声视频；较早的 Wan 2.2 开放权重（Apache 2.0），可自己部署。

| | |
|---|---|
| **最新版本** | HappyWan |
| **发布时间** | 2026-12-07 |
| **状态** | 可用 |
| **厂商** | 阿里巴巴 |
| **哪里能用** | HappyWan 官网、阿里云百炼；Wan 2.2 开源 |
| **价格** | 百炼北京 ¥0.3 / 0.6 / 1.2 每秒（480p/720p/1080p）；Wan 2.2 免费自部署 |
| **单条时长** | 2–45 秒；Wan 2.2 约 5 秒 |
| **分辨率** | 480p–1080p，Prime 版到 4K；2.2 为 480p/720p |
| **声音** | HappyWan 有对白、配乐、音效；2.2 文生/图生视频无声 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

百炼上还有 Wan 3.0（最长 30 秒）和较早的 Wan 2.7（2–15 秒，720p 或 1080p）。Wan 3.0 和 HappyWan 都没开放权重；最新的开源版本是 Wan 2.2 及 Wan-Animate-2 等衍生模型。HappyWan API 的输入视频时长也计费。

## 万相 提示词怎么写

**公式**

```text
[视频类型、主要事件、整体调子]。
素材：@图1 是[角色]，保留[长相、服装]；@音频1 是[角色]的声音。
整体设定：[地点、时间、天气]；[人物]；[光线、色彩、质感]；[配乐和环境声]。不要字幕。
分镜1（0:00–[0:08]）：[主体][动作]；[景别、运镜]；[台词或声音]。
分镜2（[0:08]–[0:15]）：[接下来发生什么]。
```

**要这样写**

- 素材按上传顺序叫 @图1、@视频1、@音频1，写清保留什么、忽略什么。
- 长视频按首尾相接的时间段写分镜，每段写动作、镜头和声音。
- 台词逐字写出并指明谁说；配乐什么时候进、什么时候淡出也写清。
- 要排除就直说：“不要字幕”“无BGM”“不要切镜”。
- 图生视频只写怎么动、怎么运镜；想让镜头不动就写“固定机位”。
- 本地跑 Wan 2.2 时打开提示词扩写（--use_prompt_extend）。

**别这样写**

- 不想要台词或配乐就要写明，否则模型会自己加。
- 别在一个时间段里塞太多，动作会挤、语速会变快。
- 别在提示词里给素材另起名字，一直用 @图1 这类标签。
- 标准版 HappyWan 出不了 4K 或 HDR，要用 Prime 版。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**HappyWan 写法：概要、素材、整体设定、分镜。**

```text
A 20-second quiet comedy: an old fisherman loses a staring contest with a pelican on a wooden pier.
References: @Image1 is the fisherman; keep his face and green knit hat.
Overall: overcast afternoon, grey-green sea, soft light, documentary look; waves and creaking boards. No subtitles, no BGM.
Shot 1 (0:00–0:07): fixed wide shot. The pelican lands beside his bucket.
Shot 2 (0:07–0:14): alternating close-ups. Neither one blinks.
Shot 3 (0:14–0:20): he sighs, hands over a fish and mutters, "Fine. You win."
```

**中文可直接用 @图1 指代素材。**

```text
一支 12 秒的温情短片：清晨，奶奶在阳台给孙女扎辫子。
素材：@图1 是奶奶，保留她的脸和花围裙。
整体设定：老居民楼阳台，清晨侧光，暖色写实；有鸟叫和楼下早点摊的声音；不要字幕，无BGM。
分镜1（0:00–0:06）：固定机位中景，孙女坐在小板凳上，奶奶在身后梳头。
分镜2（0:06–0:12）：缓缓推近两人的手和红头绳，奶奶轻声说："别动，马上就好。"
```

[官方提示指南 ↗](https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-prompt-guide) · [Wan ↗](https://www.happywan.cn/)

## 官方公开、可直接复制的提示词

### 怒海里挣扎的小帆船

先立一个主体，再堆风暴细节，最后指定推镜头和近景收尾。

```text
狂风巨浪的大海，镜头缓缓推进，一艘渺小的帆船在汹涌的波涛中挣扎漂荡。海面上白沫翻滚，帆船时隐时现，仿佛随时可能被巨浪吞噬。天空乌云密布，雷声轰鸣，海鸥在空中盘旋尖叫。帆船上的人们紧紧抓住缆绳，努力保持平衡。画面风格写实，充满紧张和动感。近景特写，强调风浪的冲击力和帆船的摇晃
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L6) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/txt2vid/out_video.mp4)</sub>

### 从首帧续拍：越野车上的电台通联

先描述首帧里已有的人和蒙尘的车，再让镜头推到面部特写。

```text
纪实摄影风格，前景是一位中国越野爱好者坐在越野车上，手持车载电台正在进行通联。他五官清晰，表情专注，眼神坚定地望向前方。越野车停在户外，车身略显脏污，显示出经历过的艰难路况。镜头从车外缓缓拉近，最后定格在人物的面部特写上，展现出他的坚定与热情。中景到近景，动态镜头运镜。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_pipeline.sh#L3) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/firstframe/out_video.mp4)</sub>

### 金凤凰掠过霓虹城市

局部重绘：先把新加的凤凰写细，再写下面城市和人群的反应。

```text
一只巨大的金色凤凰从繁华的城市上空展翅飞过，羽毛如火焰般璀璨，闪烁着温暖的光辉，翅膀雄伟地展开。凤凰高昂着头，目光炯炯，轻轻扇动翅膀，散发出淡淡的光芒。下方是熙熙攘攘的市中心，人群惊叹，车水马龙，红蓝两色的霓虹灯在夜空下闪烁。镜头俯视城市街道，捕捉这一壮丽的景象，营造出既神秘又辉煌的氛围。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L12) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/inpainting/out_video.mp4)</sub>

### 西安城墙化作数据流重组长安城

画面外扩里串起变化：定风格、无人机俯瞰、穿门触发，再从大远景推到特写。

```text
赛博朋克风格，无人机俯瞰视角下的现代西安城墙，镜头穿过永宁门时泛起金色涟漪，城墙砖块化作数据流重组为唐代长安城。周围的街道上流动的人群和飞驰的机械交通工具交织在一起，现代与古代的交融，城墙上的灯光闪烁，形成时空隧道的效果。全息投影技术展现历史变迁，粒子重组特效细腻逼真。大远景逐渐过渡到特写，聚焦于城门特效。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L15) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/outpainting/out_video.mp4)</sub>

### 小番茄落进牛奶的慢镜头

用慢镜头、红白反差、干净背景和垂直俯拍锁住一个瞬间。

```text
纪实摄影风格，一颗鲜红的小番茄缓缓落入盛着牛奶的玻璃杯中，溅起晶莹的水花。画面以慢镜头捕捉这一瞬间，水花在空中绽放，形成美丽的弧线。玻璃杯中的牛奶纯白，番茄的鲜红与之形成鲜明对比。背景简洁，突出主体。近景特写，垂直俯视视角，展现细节之美。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L21) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/flow/out_video.mp4)</sub>

### 给灰度视频上色：秋叶前的长发女孩

给灰度视频上色时，把每样东西的颜色都写出来，从黄裙子到红叶。

```text
镜头缓缓向右平移，身穿淡黄色坎肩长裙的长发女孩面对镜头露出灿烂的漏齿微笑。她的长发随风轻扬，眼神明亮而充满活力。背景是秋天红色和黄色的树叶，阳光透过树叶的缝隙洒下斑驳光影，营造出温馨自然的氛围。画面风格清新自然，仿佛夏日午后的一抹清凉。中景人像，强调自然光效和细腻的皮肤质感。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L24) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/gray/out_video.mp4)</sub>

### 椰树下的家庭庆祝派对

动作由姿态视频控制，文字只写有哪些人、各年龄段在干什么和光线。

```text
在一个热带的庆祝派对上，一家人围坐在椰子树下的长桌旁。桌上摆满了异国风味的美食。长辈们愉悦地交谈，年轻人兴奋地举杯碰撞，孩子们在沙滩上欢乐奔跑。背景中是湛蓝的海洋和明亮的阳光，营造出轻松的气氛。镜头以动态中景捕捉每个开心的瞬间，温暖的阳光映照着他们幸福的面庞。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L27) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/pose/out_video.mp4)</sub>

### 成鸟回巢喂雏鸟

按先后顺序讲动作、机位固定，适合用方框轨迹控制的场景。

```text
视频展示了一只成鸟在树枝上的巢中喂养它的幼鸟。成鸟在喂食的过程中，幼鸟张开嘴巴等待食物。随后，成鸟飞走，幼鸟继续等待。成鸟再次飞回，带回食物喂养幼鸟。整个视频的拍摄角度固定，聚焦于巢穴和鸟类的互动，背景是模糊的绿色植被，强调了鸟类的自然行为和生态环境。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L33) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/layout/out_video.mp4)</sub>

### 宫殿里挥手的银发精灵老人

有人脸参考图时，文字重申关键外貌，再补场景和环绕运镜。

```text
视频展示了一位长着尖耳朵的老人，他有一头银白色的长发和小胡子，穿着一件色彩斑斓的长袍，内搭金色衬衫，散发出神秘与智慧的气息。背景为一个华丽宫殿的内部，金碧辉煌。灯光明亮，照亮他脸上的神采奕奕。摄像机旋转动态拍摄，捕捉老人轻松挥手的动作。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L36) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/face/out_video.mp4)</sub>

### 换上草原骑马的淡紫长发骑手

写明服装、建模画风和固定机位，让换进来的角色融进原画面。

```text
视频展示了一个人在宽阔的草原上骑马。他有淡紫色长发，穿着传统服饰白上衣黑裤子，动画建模画风，看起来像是在进行某种户外活动或者是在进行某种表演。背景是壮观的山脉云的天空，给人一种宁静而广阔的感觉。整个视频的拍摄角度是固定的，重点展示了骑手和他的马。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L45) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。</sub>

### 油画女士戴上红心墨镜

一个清楚的小动作加一件新道具，保持古典油画风和固定机位。

```text
古典油画风格，背景是一条河边，画面中央一位成熟优雅的女人，穿着长裙坐在椅子上。她双手从怀里取出打开的红色心形墨镜戴上。固定机位。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L48) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/expand_anything/out_video.mp4)</sub>

### 小蓝鸟起飞（首尾帧）

首尾两帧已经给定，文字只写中间怎么飞和仰拍机位。

```text
CG animation style, a small blue bird takes off from the ground, flapping its wings. The bird’s feathers are delicate, with a unique pattern on its chest. The background shows a blue sky with white clouds under bright sunshine. The camera follows the bird upward, capturing its flight and the vastness of the sky from a close-up, low-angle perspective.
```

<details><summary>中文译文</summary>

```text
CG 动画风格，一只蓝色小鸟从地面起飞，扇动翅膀。小鸟羽毛细腻，胸前有独特花纹。背景是蓝天白云，阳光明媚。镜头跟着小鸟向上移动，用近景仰视角拍下它的飞翔和天空的辽阔。
```

</details>

<sub>[Wan 2.1 repository](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/README.md?plain=1#L433) · [Apache-2.0](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/LICENSE.txt) · 提示词原样取自 README 里的命令；和 Wan 2.2 重复的示例不再收录。© Wan 团队（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://github.com/user-attachments/assets/d37c589f-4b0f-4aef-bbf8-be854bee78b2)</sub>

### 穿红春服的女孩和卡通蛇过年

多张参考图时，把两个主体串进同一个动作，再加节日布置和光线。

```text
在一个欢乐而充满节日气氛的场景中，穿着鲜艳红色春服的小女孩正与她的可爱卡通蛇嬉戏。她的春服上绣着金色吉祥图案，散发着喜庆的气息，脸上洋溢着灿烂的笑容。蛇身呈现出亮眼的绿色，形状圆润，宽大的眼睛让它显得既友善又幽默。小女孩欢快地用手轻轻抚摸着蛇的头部，共同享受着这温馨的时刻。周围五彩斑斓的灯笼和彩带装饰着环境，阳光透过洒在她们身上，营造出一个充满友爱与幸福的新年氛围。
```

<sub>[Wan 2.1 repository](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/README.md?plain=1#L518) · [Apache-2.0](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/LICENSE.txt) · 提示词原样取自 README 里的命令；和 Wan 2.2 重复的示例不再收录。© Wan 团队（阿里巴巴），Apache-2.0。</sub>

### 聚光灯下的拳击猫

一句话交代主体、穿着、动作和灯光，就够跑一次文生视频。

```text
Two anthropomorphic cats in comfy boxing gear and bright gloves fight intensely on a spotlighted stage.
```

<details><summary>中文译文</summary>

```text
两只拟人化的猫穿着舒适的拳击装备、戴着亮色拳套，在打着聚光灯的舞台上激烈对打。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L147) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。 · [▶ 官方样片](https://github.com/user-attachments/assets/3fe3b273-2702-4297-855d-c040aebbc385)</sub>

### 冲浪板上戴墨镜的猫

图生视频写法：开头先定风格，再依次写主体、背景、姿态和景别。

```text
Summer beach vacation style, a white cat wearing sunglasses sits on a surfboard. The fluffy-furred feline gazes directly at the camera with a relaxed expression. Blurred beach scenery forms the background featuring crystal-clear waters, distant green hills, and a blue sky dotted with white clouds. The cat assumes a naturally relaxed posture, as if savoring the sea breeze and warm sunlight. A close-up shot highlights the feline's intricate details and the refreshing atmosphere of the seaside.
```

<details><summary>中文译文</summary>

```text
夏日海滩度假风格，一只戴墨镜的白猫坐在冲浪板上。毛茸茸的猫咪直视镜头，神情放松。模糊的海滩景色构成背景：清澈见底的海水、远处的青山，以及点缀着白云的蓝天。猫咪姿态自然放松，仿佛在享受海风和暖阳。近景特写突出猫咪的细节和海边清爽的氛围。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L198) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。 · [▶ 官方样片](https://github.com/user-attachments/assets/0c9b1e36-6f3a-440b-8cb6-092a810c3136)</sub>

### 姿态视频和音频驱动的唱歌

有参考图、姿态视频和音频一起驱动时，提示词只需点出动作。

```text
a person is singing
```

<details><summary>中文译文</summary>

```text
一个人在唱歌
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L282) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 高草地里的小女孩和两头小毛驴

Wan 的电影感写法：先排光线、景别、构图标签，再写具体画面。

```text
Edge lighting, medium close-up shot, daylight, left-heavy composition. A young girl around 11-12 years old sits in a field of tall grass, with two fluffy small donkeys standing behind her. She wears a simple floral dress with hair in twin braids, smiling innocently while cross-legged and gently touching wild flowers beside her. The sturdy donkeys have perked ears, curiously gazing toward the camera. Sunlight bathes the field, creating a warm natural atmosphere.
```

<details><summary>中文译文</summary>

```text
边缘光，中近景，日光，左侧重构图。一个约 11、12 岁的小女孩坐在高草丛生的田野里，身后站着两头毛茸茸的小毛驴。她穿着简单的碎花裙子，头发扎成两条麻花辫，盘腿坐着，天真地笑着，轻轻抚摸身边的野花。健壮的小毛驴竖着耳朵，好奇地望向镜头。阳光洒满田野，营造出温暖自然的氛围。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L54) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 俯拍暗水中仰面漂浮的女子

中文标签开头（时间、光源、角度、镜头、色调），再用下摇镜头带出转头动作。

```text
黎明，顶光，俯视角度拍摄，日光，长焦，中心构图，近景，高角度拍摄，荧光，柔光，冷色调，在昏暗的环境中，一个外国白人女子在水中仰面漂浮。俯拍近景镜头中，她有着棕色的短发，脸上有几颗雀斑。随着镜头下摇，她转过头来，面向右侧，水面上泛起一圈涟漪。虚化的背景一片漆黑，只有微弱的光线照亮了女子的脸庞和水面的一部分区域，水面呈现蓝色。女子穿着一件蓝色的吊带，肩膀裸露在外。
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L26) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 烛光桌前说话的女子

过肩火光人像：把手、嘴和道具逐一写出来，动作才有落点。

```text
Right-heavy composition, warm colors, night time, firelight, over-the-shoulder angle. An eye-level close-up of a foreign woman indoors wearing brown clothes with colorful necklace and pink hat. She sits on a charcoal-gray chair, hands on black table, eyes looking left of camera while mouth moves and left hand gestures up/down. White candles with yellow flames sit on the table. Background shows black walls, with blurred black mesh shelf nearby and black crate containing dark items in front.
```

<details><summary>中文译文</summary>

```text
右侧重构图，暖色调，夜晚，火光，过肩角度。室内一位外国女子的平视特写，她穿棕色衣服，戴彩色项链和粉色帽子。她坐在深灰色椅子上，双手放在黑色桌子上，眼睛看向镜头左侧，嘴巴在动，左手上下比划。桌上放着几支燃着黄色火焰的白蜡烛。背景是黑色墙壁，附近是虚化的黑色网状架子，前面是装着深色物品的黑色箱子。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L56) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 两个男人争抢蓝色物件

图生视频的调度写法：每一次运镜都对应人物的一个动作变化。

```text
The camera captures two men fighting. They start lying on the ground, then the camera moves upward as they stand up. The camera shifts left, showing the man on the left holding a blue object while the man on the right tries to grab it, resulting in a fierce back-and-forth struggle.
```

<details><summary>中文译文</summary>

```text
镜头拍摄两个男人打斗。他们一开始躺在地上，随后镜头向上移动，拍他们站起来。镜头向左移，左边的男人拿着一个蓝色的东西，右边的男人试图去抢，两人激烈地来回争夺。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L90) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 后拉露出楼梯上的两个男人

图生视频短句套路：一个运镜、一个动作，再点明谁在左谁在右。

```text
The camera pulls back to show two foreign men walking up the stairs. The man on the left supports the man on the right with his right hand.
```

<details><summary>中文译文</summary>

```text
镜头后拉，露出两个正在上楼梯的外国男人。左边的男人用右手搀扶着右边的男人。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L95) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 说话男子的表情变化

让人像开口说话时，按顺序写表情变化，不用描述长相。

```text
A man talks, his expression shifting from smiling to closing his eyes, reopening them, and finally smiling with closed eyes. His gestures are lively, making various hand motions while speaking.
```

<details><summary>中文译文</summary>

```text
一个男人在说话，表情从微笑变成闭眼，又睁开眼睛，最后闭着眼微笑。他手势活跃，说话时做出各种手部动作。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L97) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 用尺子在纸上画线的手

教学类特写：点名工具、用哪只手、画什么线，动作才不会飘。

```text
A close-up of someone measuring with a ruler and pen, drawing a straight line on paper with a black marker in their right hand.
```

<details><summary>中文译文</summary>

```text
特写：有人用尺子和笔测量，右手用黑色记号笔在纸上画出一条直线。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L98) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 驶过木板的模型车

只交代移动方向和经过的地面即可，画面质感由首帧图提供。

```text
A model car moves on a wooden board, traveling from right to left across grass and wooden structures.
```

<details><summary>中文译文</summary>

```text
一辆模型车在木板上移动，从右向左驶过草地和木制结构。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L99) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 左移后推近防波堤上的人

一句话串起两个运镜，完全不写静态场景。

```text
The camera moves left, then pushes forward to capture a person sitting on a breakwater.
```

<details><summary>中文译文</summary>

```text
镜头左移，然后向前推进，拍到一个坐在防波堤上的人。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L100) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

## 社区案例（59）

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ozansihay/status/2131705089270100352"><img src="https://pbs.twimg.com/amplify_video_thumb/2131704849204985857/img/dJajNILsbSv2nu-o?format=webp&amp;name=small" alt="八十年代土耳其情景剧：外星室友" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ozansihay-100352&amp;lang=zh">八十年代土耳其情景剧：外星室友</a></b><br><sub>Wan HappyWan · @ozansihay · 🔖 1.8k</sub><br>八十年代的学生出租屋里，小胡子男生和绿皮肤外星室友就着红茶斗嘴，片头、配乐、观众笑声一样不缺。作者只给了设定，让 Astra 6.3 自己写剧本，用 GPT Image 做角色和场景，再经 fal 用 HappyWan 生成视频。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tanluai-258070&amp;lang=zh">白模预演驱动的 75 秒古风一镜到底</a></b><br><sub>Wan HappyWan · @TanLuAI · 🔖 1.3k</sub><br>先让 GPT-6.3 Astra 在 Blender 里用方块小人做预演，再把预演和 8 张角色图交给 HappyWan，从雪中庭院一镜走进山洞。分 45 秒和 30 秒两段生成，调速后约 81 秒。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/TanLuAI/status/2133475248846884999"><img src="https://pbs.twimg.com/amplify_video_thumb/2133473853666103296/img/BHyD4Z2dyMxbDYFk?format=webp&amp;name=small" alt="韩屋晚宴长镜头，穿过满堂宾客" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tanluai-884999&amp;lang=zh">韩屋晚宴长镜头，穿过满堂宾客</a></b><br><sub>Wan HappyWan · @TanLuAI · 🔖 661</sub><br>45 秒和 37 秒两段拼成的 82 秒长镜头：白衣女子下楼穿过传统韩屋里的古装晚宴，一路走进洗手间。GPT-6.3 Astra 做白模预演，连同 17 份参考素材交给 HappyWan 生成。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/VictorInFocus/status/2088029679341261198"><img src="https://pbs.twimg.com/amplify_video_thumb/2088023528402526208/img/ttNfGUjGbw9aVzSG?format=webp&amp;name=small" alt="四个彩色西装男的沙漠对峙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=victorinfocus-261198&amp;lang=zh">四个彩色西装男的沙漠对峙</a></b><br><sub>Wan 3.0 · @VictorInFocus · 🔖 163</sub><br>开阔蓝天下，四个穿粉色、米白、铁锈色衣服的中老年男人举枪互指，像晒褪了色的七十年代电影。用 Wan 3.0 生成，人物来自作者此前用 Midjourney V8.2 出的图，提示词在下一条帖子里。</td><td width="33%" valign="top"><a href="https://x.com/leaf_sanren/status/2130234591671910774"><img src="https://pbs.twimg.com/amplify_video_thumb/2130234475292565504/img/HOX-dw0EIRoK1WEC?format=webp&amp;name=small" alt="稻田变成水下世界，男孩潜入" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leaf_sanren-910774&amp;lang=zh">稻田变成水下世界，男孩潜入</a></b><br><sub>Wan HappyWan · @leaf_sanren · 🔖 130</sub><br>稻田变成满是金鱼的清水世界，男孩潜入水中，老农把一条金鱼装进鱼篓；创意改编自另一位作者分享的提示词。36 秒画面由 HappyWan 按 480p 生成，再用 Google Colab 超分到 1080p，只花 0.32 个算力单元。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=henrydaubrez-892597&amp;lang=zh">红发女孩遇上背着发光瓶子的鸟面人</a></b><br><sub>Wan HappyWan · @henrydaubrez · 🔖 85</sub><br>红卷发女孩遇上背着一笼发光瓶子的鸟面怪人，这段 45 秒动画是作者拿自己的素材让 HappyWan 生成的。原帖夸它动作和表演很有生气，但角色设定比 Seedance 2.5 容易走样。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/2004484855925481899"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2004484833477525504/pu/img/25tAl81Yocfd78Ck?format=webp&amp;name=small" alt="带疤朝圣者走向废墟大教堂" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-481899&amp;lang=zh">带疤朝圣者走向废墟大教堂</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 50</sub><br>在 Krea 上用 WAN 2.6 生成的 15 秒哥特短片：斗篷朝圣者穿过大雾里的枯树林，兜帽下露出一张带伤疤的脸，最后镜头升高俯瞰残破的大教堂。分镜提示词在原帖。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=budget_stop9989-1qi6mzz&amp;lang=zh">机器人、月球路牌与火星极光</a></b><br><sub>Wan 2.2 · u/Budget_Stop9989 · ♥ 1.4k</sub><br>98 秒科幻短片，从家用机器人到月球上的路牌，再到火星上空的极光。在一张 5070 Ti 上完成：Z-Image 和 Qwen Image Edit 出图改图，Wan 2.2 做动画，MMAudio 配音效，SeedVR2 超分。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/double_burger_2/status/2132734877330296964"><img src="https://pbs.twimg.com/amplify_video_thumb/2132727858015481856/img/bgX7TmevY8PViQqa?format=webp&amp;name=small" alt="挥舞彩色颜料的孩子与白色巨狮" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=double_burger_2-296964&amp;lang=zh">挥舞彩色颜料的孩子与白色巨狮</a></b><br><sub>Wan HappyWan · @double_burger_2 · 🔖 204</sub><br>45 秒上下对比，Kling 4.5 和 HappyWan 演同一个场面：手持长杆的孩子面对巨大的白狮，彩色颜料像绸带和海浪一样扫过沙漠。作者认为两者差距很大，但没公开提示词。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/socialwithaayan/status/2092581849650593830"><img src="https://pbs.twimg.com/amplify_video_thumb/2092581821540380672/img/6pRIYTz9ReW5dzse?format=webp&amp;name=small" alt="雾气与黄铜里的蒸汽朋克侦探" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=socialwithaayan-593830&amp;lang=zh">雾气与黄铜里的蒸汽朋克侦探</a></b><br><sub>Wan 3.0 · @socialwithaayan · 🔖 187</sub><br>蒸汽朋克悬疑短片：从雾气弥漫的煤气灯街道出发，经过大钟表盘、锅炉房、蒸汽机车和一块怀表，最后走进秘密实验室，一个小胡子男人直盯镜头。作者在 Qwen Create 上用 wan3.0 生成，提示词在回复里。</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/2001948141038293226"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2001948118305136640/pu/img/HboqV-SoC7ndOPXp?format=webp&amp;name=small" alt="荒漠独行者走向远处的古城废墟" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-293226&amp;lang=zh">荒漠独行者走向远处的古城废墟</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 143</sub><br>一条提示词让 Wan 2.6 拍出 15 秒多镜头：披斗篷的旅人踩着沙丘前行，仰拍兜帽下带泪的脸，最后镜头升起，黄昏里露出废墟。完整提示词就在原帖。</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/2005689044789801061"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2005689017644306432/pu/img/9jZddvVHn4ZsibTz?format=webp&amp;name=small" alt="夕阳向日葵田里旋转奔跑的女孩" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-801061&amp;lang=zh">夕阳向日葵田里旋转奔跑的女孩</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 24</sub><br>一条提示词让 Wan 2.6 拍出三段：白裙女孩在夕阳下转圈，手持镜头跟着她穿过高高的向日葵，最后她靠着木栅栏喘口气，镜头慢慢推近。提示词在原帖。</td>
</tr>
</table>

[故事与短片全部：19 个案例 + 8 条官方示例 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=wan&c=story&lang=zh)

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/mattshumer_/status/2130384945474335173"><img src="https://pbs.twimg.com/amplify_video_thumb/2130384718663237632/img/FCeTNllbs5PdUPoS?format=webp&amp;name=small" alt="Blender 白模生成怪兽大战特效" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mattshumer_-335173&amp;lang=zh">Blender 白模生成怪兽大战特效</a></b><br><sub>Wan HappyWan · @mattshumer_ · 🔖 1.4k</sub><br>成片里有带翼巨眼怪、持剑骷髅和城市上空的触手巨兽，下方对照各自的 Blender 白模。作者让 Fable 5.2 通过 Higgsfield MCP 在 Blender 里排镜头、用 HappyWan 生成，跑几个小时攒够十条满意的版本，再亲自挑一条。</td><td width="33%" valign="top"><a href="https://x.com/caravfxaigc/status/2129198755140468867"><img src="https://pbs.twimg.com/amplify_video_thumb/2129197614478577665/img/Ew2d2bxjEDCZXDPO?format=webp&amp;name=small" alt="火海中的尖刺巨兽与闪电巨人" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=caravfxaigc-468867&amp;lang=zh">火海中的尖刺巨兽与闪电巨人</a></b><br><sub>Wan HappyWan · @caravfxaigc · 🔖 200</sub><br>宽银幕画面里，火海中的带刺巨兽、飞石四溅的爆炸和缠着闪电的巨人轮番出场。作者在 Renoise 上试用当时代号 Black Falcon 的 HappyWan，称第一次生成就很惊艳，提示词放在评论区。</td><td width="33%" valign="top"><a href="https://x.com/Dani__oros/status/2084474998459396477"><img src="https://pbs.twimg.com/amplify_video_thumb/2084474303987474432/img/2GZ8LBxzIzHzoroJ?format=webp&amp;name=small" alt="长枪少女战巨汉的三模型对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dani__oros-396477&amp;lang=zh">长枪少女战巨汉的三模型对比</a></b><br><sub>Wan 3.0 · @Dani__oros · 🔖 151</sub><br>手绘动画风的竞技场打斗：持长枪的少女迎战能掀起地砖石板的巨汉。作者把同一份七镜头提示词分别交给抢先体验的 Wan 3.0、Seedance 2.0 和 2.5，提示词在评论里。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fellmentke-504970&amp;lang=zh">小剪刀化作巨剪横扫木偶刺客</a></b><br><sub>Wan 3.0 · @FellMentKE · 🔖 48</sub><br>烛光戏台四周挂着皮影幕布，女主角对着黑铁小剪刀吹一口气，剪刀变成巨剪，随即斩向成群的木偶刺客。用 Qwen Create 上的 Wan 3.0 生成，提示词按时间写了五个镜头，还配了角色参考图。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=finiyang-424853&amp;lang=zh">雨夜竹林白衣枪客独战刺客</a></b><br><sub>Wan HappyWan · @FiniYang · 🔖 30</sub><br>暴雨竹林中，白衣枪客独自迎战一群戴斗笠的刺客，25 秒 21:9 武侠打戏。用当时代号 Black Falcon 的 HappyWan 纯文字生成，提示词按秒写了 10 个机位。</td><td width="33%" valign="top"><a href="https://x.com/HBCoop_/status/1971230761173828065"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1971230737773805568/pu/img/olicNY9HCjE-UHiJ?format=webp&amp;name=small" alt="八个视频模型比拼山路飙车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hbcoop_-828065&amp;lang=zh">八个视频模型比拼山路飙车</a></b><br><sub>Wan 2.5 · @HBCoop_ · 🔖 466</sub><br>九宫格里是同一句第一视角飙车提示词跑出的摩托画面（Seedance 那格变成了跟拍视角），分别来自 Wan 2.5、可灵 2.5、Luma Ray3、Veo 3、Seedance Pro、Hailuo 02、Runway Gen-4 和 PixVerse 5，每个最多跑 4 次。提示词就印在画面正中。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/2016083608503525801"><img src="https://pbs.twimg.com/amplify_video_thumb/2016083529617088513/img/_-vY30DOul7jtYEJ?format=webp&amp;name=small" alt="单板滑手冲下雪脊跃向金色云海" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-525801&amp;lang=zh">单板滑手冲下雪脊跃向金色云海</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 24</sub><br>Wan 2.6 的五镜头滑雪短片：雪脊上立着的滑板、冲开粉雪、板刃切过冰面的特写、跳崖空中转体，最后在暮色林间停下喘气。分镜提示词在原帖。</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/2046684194504351864"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2046684145896583168/pu/img/pbYuGpEOQbACdYNN?format=webp&amp;name=small" alt="巨型机器人在废墟城市对轰坦克群" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-351864&amp;lang=zh">巨型机器人在废墟城市对轰坦克群</a></b><br><sub>Wan 2.7 · @LudovicCreator · 🔖 21</sub><br>15 秒的 Wan 2.7 大场面：巨大机器人顶着坦克炮火走过残破城区，发射导弹还击，最后镜头升空拉远，俯瞰燃烧的街道。分项提示词在原帖。</td><td width="33%" valign="top"><a href="https://x.com/Goodmanprotocol/status/2134716332751135159"><img src="https://pbs.twimg.com/amplify_video_thumb/2134715996439244800/img/RvkLU7kxEIJYcMcd?format=webp&amp;name=small" alt="90 年代动画风红蓝机甲雨夜对决" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=goodmanprotocol-135159&amp;lang=zh">90 年代动画风红蓝机甲雨夜对决</a></b><br><sub>Wan HappyWan · @Goodmanprotocol · 🔖 12</sub><br>带角的暗红机甲和披着披风的蓝白机甲在满月下的雨城里对砍，交锋之间切到驾驶员特写。作者在 Runway 里用 HappyWan 跑一份分场写好的 45 秒提示词。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/AllaAisling/status/2093509473277006226"><img src="https://pbs.twimg.com/amplify_video_thumb/2093509418264498176/img/SEvIsSZjd8AUizLV?format=webp&amp;name=small" alt="沙漠极速赛车冲出音爆" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=allaaisling-006226&amp;lang=zh">沙漠极速赛车冲出音爆</a></b><br><sub>Wan 3.0 · @AllaAisling · 🔖 12</sub><br>试验赛车在沙漠里不断提速，直到车身四周炸开冲击波，镜头在贴地车轮和高空航拍间切换。用 OpenArt 里的 Wan 3.0 生成，长提示词在原帖。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/iam_mian7/status/2095007196258124056"><img src="https://pbs.twimg.com/amplify_video_thumb/2095007126985015296/img/VDdRCv04xWHE9hIp?format=webp&amp;name=small" alt="杂技演员飞身穿火圈落上马背" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=iam_mian7-124056&amp;lang=zh">杂技演员飞身穿火圈落上马背</a></b><br><sub>Wan 3.0 · @iam_mian7 · 🔖 8</sub><br>座无虚席的昏暗马戏场里，红衣女杂技演员飞身穿过燃烧的圆环，落到白马背上。用 Wan 3.0 Prime 生成，竖屏提示词写清了镜头、光线和物理要求。</td><td width="33%" valign="top"><a href="https://x.com/Just_sharon7/status/2051369789504012382"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2051369562906775552/pu/img/xdvLDjLp0M4AiT-k?format=webp&amp;name=small" alt="异星天空下的战士与黑色巨狼" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=just_sharon7-012382&amp;lang=zh">异星天空下的战士与黑色巨狼</a></b><br><sub>Wan 2.7 · @Just_sharon7 · 🔖 6</sub><br>约 40 秒的 Wan 2.7 科幻奇幻片段：长发铠甲战士和黑色巨狼聚在翻涌的异星天空下，长矛插进地面迸出电光。原帖提示词按秒安排了每一段。</td>
</tr>
</table>

[动作与特效全部：14 个案例 + 1 条官方示例 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=wan&c=action&lang=zh)

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/AITalesNBH/status/2092352446676845016"><img src="https://pbs.twimg.com/amplify_video_thumb/2092352395539853312/img/iHj-5_6fcO_CjyWG?format=webp&amp;name=small" alt="英国游客在孟买吃街头小吃" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aitalesnbh-845016&amp;lang=zh">英国游客在孟买吃街头小吃</a></b><br><sub>Wan 3.0 · @AITalesNBH · 🔖 140</sub><br>手持拍摄的美食 Vlog：一个英国游客在孟买街头看摊主现做 pav bhaji（蔬菜咖喱配黄油面包），边吃边聊。用 Wan 3.0 生成，提示词分两条发在回复里，游客、城市和菜品都能换。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/simonecanciello/status/2127898999416045731"><img src="https://pbs.twimg.com/amplify_video_thumb/2127898973893533696/img/baUFDpr71bLKJRc9?format=webp&amp;name=small" alt="捏着耳机麦闲聊的竖屏口播" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=simonecanciello-045731&amp;lang=zh">捏着耳机麦闲聊的竖屏口播</a></b><br><sub>Wan 3.0 · @simonecanciello · 🔖 4.6k</sub><br>穿针织衫的女生窝在扶手椅里，捏着耳机麦对镜头聊天，是一条 15 秒的自拍口播。用一张参考图加 Wan 3.0 Prime 生成，花费约 1 美元，完整提示词就在帖子里。</td><td width="33%" valign="top"><a href="https://x.com/hellorob/status/1974867680617451748"><img src="https://pbs.twimg.com/amplify_video_thumb/1974867604293525505/img/BLZG7VEcbLf27UIM?format=webp&amp;name=small" alt="产品口播换固定面孔的并排对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hellorob-451748&amp;lang=zh">产品口播换固定面孔的并排对比</a></b><br><sub>Wan · @hellorob · 🔖 1.7k</sub><br>画面并排对比：Sora 2 先把产品图做成达人口播，再用 Wan Animate 换成选定的 AI 面孔，让同一个出镜人可以反复使用。步骤写在帖子串里。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/twoclipping/status/2124837689786552462"><img src="https://pbs.twimg.com/amplify_video_thumb/2124837586149560320/img/5LFfvXb5a_DoHNqY?format=webp&amp;name=small" alt="一张设定图做出厨房自拍口播" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=twoclipping-552462&amp;lang=zh">一张设定图做出厨房自拍口播</a></b><br><sub>Wan 3.0 · @twoclipping · 🔖 540</sub><br>11 秒视频通话风口播：女子在厨房对着镜头聊天。先用 GPT Image 2 做角色设定图，再连脚本交给 Wan 3.0 Prime，总价不到 2 美元。</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/Seedance_AI/comments/1vwymax/wan_30_head_to_head_comparison_on_prompt_with/"><img src="https://external-preview.redd.it/N2tma2hjZnZyYWxoMct-5mI15moaGJLoCrzFCsvH9SupiFhRRIJ9UmWZGuJU.png?format=pjpg&amp;auto=webp&amp;s=243274bd02da0be4aee089b33b3f03ec8fb19969" alt="首尔夏日随手拍，两个模型同题对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mementomori2344323-1vwymax&amp;lang=zh">首尔夏日随手拍，两个模型同题对比</a></b><br><sub>Wan 3.0 · u/mementomori2344323 · ♥ 81</sub><br>左右对照：首尔老街区里一个年轻人平常的夏日，窄巷、小卖部、篮球框。Wan 3.0 和 Seedance 2.5 用同一段长提示词生成，提示词就在原帖里。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/PrometheanAIX/status/2114378955180458476"><img src="https://pbs.twimg.com/amplify_video_thumb/2114372891852537856/img/JEUyIhj0vtdNrers?format=webp&amp;name=small" alt="手持跟拍曼哈顿夜游，终点是天台" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=prometheanaix-458476&amp;lang=zh">手持跟拍曼哈顿夜游，终点是天台</a></b><br><sub>Wan 3.0 · @PrometheanAIX · 🔖 1</sub><br>15 秒五场景的 Wan 3 夜游短片：一对男女穿过曼哈顿热闹的街头，上天台和朋友碰杯，以指定图片做首帧。原帖长提示词锁定了长相和穿搭，还要求不配乐。</td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1mYd8BqELa/"><img src="https://i2.hdslb.com/bfs/archive/79d6c00ab5eb27bdb837c42b703f725476d37810.jpg@640w.webp" alt="用手边小物讲人类飞天梦" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1myd8bqela&amp;lang=zh">用手边小物讲人类飞天梦</a></b><br><sub>Wan 2.7 · @冒牌行星 · 🔖 712</sub><br>三分多钟的历史短片，用墨盘里的羽毛、指间的小火箭、笔记本旁的相机这些特写，讲人类上天的千年执念；与通义万相合作，用 Wan 2.7 制作。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ai_lifehack55/status/2117450061915578482"><img src="https://pbs.twimg.com/amplify_video_thumb/2117449754674417664/img/ego2_NDdp_fx5cE3?format=webp&amp;name=small" alt="脚步唤醒黑白古城里的色彩" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ai_lifehack55-578482&amp;lang=zh">脚步唤醒黑白古城里的色彩</a></b><br><sub>Wan 3.0 · @ai_lifehack55 · 🔖 34</sub><br>女人每走一步，和裙子同色的三道色带就从脚下铺开，给黑白古城上色。同一套提示词放了两遍，前半段是调过的 Wan 3.0，后半段是没调过的 Seedance。</td><td width="33%" valign="top"><a href="https://x.com/churvikv/status/2115009555364975049"><img src="https://pbs.twimg.com/amplify_video_thumb/2115009204968620032/img/7l8g1eD4AVBw3o2Q?format=webp&amp;name=small" alt="贴着河面穿越到秋色中的城堡" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=churvikv-975049&amp;lang=zh">贴着河面穿越到秋色中的城堡</a></b><br><sub>Wan 3.0 · @churvikv · 🔖 4</sub><br>10 秒穿越机视角：贴着碧绿河水掠过秋天的树林，再抬升到洒满阳光的童话城堡。用 Wan 3 和 GPT Image 2.5 Flare 在 ImagineArt 上制作，视频提示词在原帖里。</td><td width="33%" valign="top"><a href="https://x.com/MrDasCreates/status/2102339127123550354"><img src="https://pbs.twimg.com/amplify_video_thumb/2102337842068471808/img/J7Gj01VmzUu-WzOu?format=webp&amp;name=small" alt="夕阳海崖上的动画少女" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mrdascreates-550354&amp;lang=zh">夕阳海崖上的动画少女</a></b><br><sub>Wan 3.0 · @MrDasCreates · 🔖 4</sub><br>白裙少女迎风站在俯瞰海边村庄的山崖上，随后沿小路奔跑，镜头环绕跟拍，最后停在夕阳铺满海面的大远景。用 PixVerse 上的 Wan 3.0 生成，提示词在回复里。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2061494730417115402"><img src="https://pbs.twimg.com/amplify_video_thumb/2061494075141091328/img/W480mMydQ2Rv1UW5?format=webp&amp;name=small" alt="沸水溢锅：四个图生视频模型同场对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=artificialanlys-115402&amp;lang=zh">沸水溢锅：四个图生视频模型同场对比</a></b><br><sub>Cosmos 3 · @ArtificialAnlys · 🔖 1</sub><br>四宫格把同一张厨房静图动起来：Cosmos 那格里锅中泡沫漫出、浇到点燃的灶眼上，LTX-2 Pro、Wan 2.2 和 HunyuanVideo-1.5 的处理各不相同。Artificial Analysis 用同一张首帧加一句指令制作，随图生视频榜单结果一起发布。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Inshrah_ali_/status/2100809690850664865"><img src="https://pbs.twimg.com/amplify_video_thumb/2100809599503003648/img/TRRCs14lWqMQLiwP?format=webp&amp;name=small" alt="霓虹街头帮派混战，带全套游戏界面" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=inshrah_ali_-664865&amp;lang=zh">霓虹街头帮派混战，带全套游戏界面</a></b><br><sub>Wan 3.0 · @Inshrah_ali_ · 🔖 20</sub><br>霓虹街头的第三人称帮派群架，做得像开放世界游戏的实机录屏：血条、体力条、小地图、任务提示一样不少。提示词逐一指定了界面元素的位置，由 Wan 3.0 生成。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/1littlecoder/status/2000914574338613316"><img src="https://pbs.twimg.com/amplify_video_thumb/2000914387566215168/img/5zNBJo3Qc8z_r_XC?format=webp&amp;name=small" alt="针织刀切开毛线汉堡" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=1littlecoder-613316&amp;lang=zh">针织刀切开毛线汉堡</a></b><br><sub>Wan 2.6 · @1littlecoder · 🔖 330</sub><br>针织刀切开毛线汉堡，肉饼、番茄、生菜一层层露出来。这是 Wan 2.6 纯文字生成的 ASMR 小片，提示词在回复里。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/TaliaAariz/status/2093213718540636649"><img src="https://pbs.twimg.com/amplify_video_thumb/2093213500445265920/img/-1mTooxT_lWPlWnR?format=webp&amp;name=small" alt="珠宝小动物一踩就变高跟鞋" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=taliaaariz-636649&amp;lang=zh">珠宝小动物一踩就变高跟鞋</a></b><br><sub>Wan 3.0 · @TaliaAariz · 🔖 39</sub><br>大理石宫殿里，红宝石蜗牛、蓝宝石蜻蜓和祖母绿甲虫被脚一踩，依次变成同色系的珠宝高跟鞋。用 Wan 3.0 生成的时装 CG 短片。</td><td width="33%" valign="top"><a href="https://x.com/iam_mian7/status/2111024524313706753"><img src="https://pbs.twimg.com/amplify_video_thumb/2111023309156716544/img/0y3UarWUoRpcBSVK?format=webp&amp;name=small" alt="念力女生把踢椅背男扔进丧尸片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=iam_mian7-706753&amp;lang=zh">念力女生把踢椅背男扔进丧尸片</a></b><br><sub>Wan 3.0 · @iam_mian7 · 🔖 32</sub><br>电影院里男人把鞋搭在前排椅背上，提醒了也不收，被前排女生用念力甩进银幕上的丧尸片。用 Wan 3.0 从一张首帧图往下生成，分镜按秒写。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/TanLuAI/status/2096214239815823822"><img src="https://pbs.twimg.com/amplify_video_thumb/2096209593684938752/img/zMn3it9cI-tYG8ko?format=webp&amp;name=small" alt="25 张静图剪出的定格换装" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tanluai-823822&amp;lang=zh">25 张静图剪出的定格换装</a></b><br><sub>Wan 3.0 · @TanLuAI · 🔖 39</sub><br>女生踩着节拍不断换装，每套单品排在画面上方。只有开头 4 秒用 Wan 3.0 首尾帧生成视频，后面是 Codex 生成的静图按节奏剪成的定格效果。</td><td width="33%" valign="top"><a href="https://x.com/Rosey_watson/status/2122208493793153103"><img src="https://pbs.twimg.com/amplify_video_thumb/2122208408929529856/img/2L-VT1kwUhpueCgb?format=webp&amp;name=small" alt="电视里爬出个鬼，只为抢口冰淇淋" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rosey_watson-153103&amp;lang=zh">电视里爬出个鬼，只为抢口冰淇淋</a></b><br><sub>Wan 3.0 · @Rosey_watson · 🔖 36</sub><br>女孩和白色波斯猫窝在沙发上吃冰淇淋，电视里突然爬出个骷髅鬼，不是来吓人的，而是来抢甜点，最后还钻回剧情里吃得很香。用 BudgetPixel 上的 Wan 3.0 生成。</td><td width="33%" valign="top"><a href="https://x.com/iam_mian7/status/2112484546734346612"><img src="https://pbs.twimg.com/amplify_video_thumb/2112484369197572096/img/YwCwmWOxuOq-sXei?format=webp&amp;name=small" alt="哥特女王在漫天南瓜灯中变身" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=iam_mian7-346612&amp;lang=zh">哥特女王在漫天南瓜灯中变身</a></b><br><sub>Wan 3.0 · @iam_mian7 · 🔖 33</sub><br>女巫从紫色烟雾中现身古堡，黑色长裙化作熔岩纹羽衣，漫天南瓜灯和火焰将她环绕。用 BudgetPixel 上的 Wan 3.0 按时间段分场提示词生成。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Just_sharon7/status/2049137646191137137"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2049137278908502016/pu/img/kAETTHLS3LcPSxRP?format=webp&amp;name=small" alt="红衣女子施法让虎斑猫飘起来" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=just_sharon7-137137&amp;lang=zh">红衣女子施法让虎斑猫飘起来</a></b><br><sub>Wan 2.7 · @Just_sharon7 · 🔖 8</sub><br>约 40 秒的 Wan 2.7 挑战作品：穿红皮衣的女子掌心凝出光球，把一脸不屑的虎斑猫慢动作托到半空。分镜头提示词写在原帖里。</td><td width="33%" valign="top"><a href="https://x.com/riotboy2024/status/2092217560788000816"><img src="https://pbs.twimg.com/amplify_video_thumb/2092215626962190336/img/VSOTkTNsv8yUxFfS?format=webp&amp;name=small" alt="四款模型同题做手绘巧克力面包" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=riotboy2024-000816&amp;lang=zh">四款模型同题做手绘巧克力面包</a></b><br><sub>Seedance 2.5 · @riotboy2024 · 🔖 1.7k</sub><br>同一段只拍双手的六镜头烘焙提示词，分别交给 Grok、MiniMax H3、Seedance 2.5 和 Wan 3.0。作者认为 Seedance 最好，并指出 H3 跑成了实拍、Wan 擅自加了配乐。</td><td width="33%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2108689815399281035"><img src="https://pbs.twimg.com/amplify_video_thumb/2108689245472964608/img/ZWbzEVcPE8c7yNCq?format=webp&amp;name=small" alt="玻璃碗里的草莓冰淇淋融化（四模型对比）" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=artificialanlys-281035&amp;lang=zh">玻璃碗里的草莓冰淇淋融化（四模型对比）</a></b><br><sub>HiDream-O1-Video 1.0 · @ArtificialAnlys · ♥ 6</sub><br>从一张带薄荷叶的草莓冰淇淋照片开始，冰淇淋球像延时拍摄一样化开，变成一碗发亮的粉色液体，草莓碎块露在里面。先放 HiDream 的结果，后面是 Wan 3.0、MiniMax H3 Max 和 Dreamina Seedance 2.0。由 Artificial Analysis 发布。</td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/Framer_X/status/2101324357108658433"><img src="https://pbs.twimg.com/amplify_video_thumb/2101323459963875328/img/YR5BGhcX9PjuAhLD?format=webp&amp;name=small" alt="同一段动作换机位重拍" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=framer_x-658433&amp;lang=zh">同一段动作换机位重拍</a></b><br><sub>Wan 3.0 · @Framer_X · 🔖 876</sub><br>用 Wan 3.0 的视频编辑功能，给一段拟人狼的街头动画换上近景、侧面、俯视等新机位，动作保持不变，并和原片上下对照。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/simonecanciello/status/2125999824369528973"><img src="https://pbs.twimg.com/amplify_video_thumb/2125999509339611137/img/faaVxkQ6lVSdOIB1?format=webp&amp;name=small" alt="惊讶自拍反应片段，主角可替换" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=simonecanciello-528973&amp;lang=zh">惊讶自拍反应片段，主角可替换</a></b><br><sub>Wan 3.0 · @simonecanciello · 🔖 1.1k</sub><br>戴眼镜的女生对着自拍镜头一脸惊讶。配套做法是先用 GPT Image 2.6 画角色设定图，再让 Wan 3.0 Prime 把视频里的人换成自己的 AI 角色，作者说花费约 0.2 美元。</td><td width="33%" valign="top"><a href="https://x.com/leaf_sanren/status/2132460613477789805"><img src="https://pbs.twimg.com/amplify_video_thumb/2132455861369126912/img/MWPdqE-ZVLX0ns97?format=webp&amp;name=small" alt="爆款猫咪视频原样换成另一只猫" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leaf_sanren-789805&amp;lang=zh">爆款猫咪视频原样换成另一只猫</a></b><br><sub>Wan HappyWan · @leaf_sanren · 🔖 331</sub><br>左边是爆款原片，右边换成一只白猫，动作、运镜和剪辑点照搬。用 Codex 里的 GPT-6.3 拆解原片、按猫照做两张定妆照，再调 HappyWan 编辑模式出片，保留原声。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/hulipanpan1/status/2133088103388631281"><img src="https://pbs.twimg.com/amplify_video_thumb/2133087344467337216/img/MrOrbgmFEGbpBLxR?format=webp&amp;name=small" alt="用自家橘猫翻拍爆款视频" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hulipanpan1-631281&amp;lang=zh">用自家橘猫翻拍爆款视频</a></b><br><sub>Wan HappyWan · @hulipanpan1 · 🔖 188</sub><br>自家橘猫连同分身在白底上翻拍一条抖音爆款，动作、运镜和原声都照搬。用 GPT-6.3 Astra 根据生活照做两张定妆照，再调 HappyWan 编辑模式生成，花了约 2 美元，完整提示词在帖里。</td><td width="33%" valign="top"><a href="https://x.com/op7418/status/1949831628244525088"><img src="https://pbs.twimg.com/amplify_video_thumb/1949830554029080576/img/cFWJC69nl9UMLxgI?format=webp&amp;name=small" alt="图上写指令，牛群边牧照着动" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=op7418-525088&amp;lang=zh">图上写指令，牛群边牧照着动</a></b><br><sub>Wan 2.2 · @op7418 · 🔖 93</sub><br>先是一段粉色背景的卡通示例，接着是写了编号指令和箭头的雾中牧场图，Wan 2.2 照着让牛往前走、边牧跑出来。作者是在试 Veo 3 刚流行起来的图上标注玩法。</td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
