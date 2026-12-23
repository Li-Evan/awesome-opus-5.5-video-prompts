# 提示词模板

[← 返回首页](../../README.zh-CN.md) · [English](../../guide/templates.md) · **简体中文**

24 个填空模板，对应大家最常做的视频。把【】里的内容换成你的，结构保留。模板是本库自己写的；推荐模型按各家公开的时长、声音、参考图能力来选。

| 模板 | 用途 | 适合的模型 |
|---|---|---|
| [产品主视觉特写](#product-hero) | 用一个 8 秒镜头把一件产品拍得很高级。 | Veo、Seedance、可灵 |
| [15 秒产品广告分镜](#product-ad-15s) | 一支有钩子、有使用场景、有收尾的完整小广告。 | Seedance、可灵、万相、海螺（MiniMax H3） |
| [美食解压微距](#food-asmr) | 靠声音撑起一半观感的解压特写。 | Veo、可灵、海螺（MiniMax H3） |
| [时尚大片](#fashion-film) | 像杂志大片动起来的穿搭短片。 | 可灵、Seedance、Veo |
| [真人口播种草](#ugc-testimonial) | 像随手拍的手机口播，看着不像广告。 | Veo、Seedance、Grok Imagine、可灵 |
| [街头采访](#street-interview) | 一问一答加反应的街访。 | Veo、可灵、Gemini Omni |
| [两人对手戏](#dialogue-scene) | 用表情和两句台词撑起张力的小场景。 | Veo、可灵、Seedance |
| [30 秒电影预告](#trailer-30s) | 从安静到爆发、同一个主角贯穿的预告片。 | Seedance、可灵、万相 |
| [一镜到底穿越](#one-take-tour) | 一口气飞过好几个空间的连续镜头。 | Seedance、可灵、Veo |
| [追逐戏](#chase) | 看得清空间关系的追逐。 | Seedance、可灵、海螺（MiniMax H3） |
| [首尾帧变身](#transformation) | 让图 A 有过程地变成图 B。 | 可灵、Vidu、Veo、PixVerse |
| [动漫对决](#anime-fight) | 原创角色的手绘动画风打斗。 | Seedance、Vidu、可灵 |
| [黏土定格小故事](#clay-short) | 三个节拍讲一个手作感的小故事。 | Veo、海螺（MiniMax H3）、PixVerse |
| [自然纪录片瞬间](#nature-doc) | 一个动物行为配上沉稳旁白。 | Veo、可灵 |
| [卡点 MV](#music-video) | 让画面踩在你自己的歌上。 | Seedance、万相 |
| [让照片动起来](#animate-still) | 一张图轻轻动起来，画面内容不变。 | Midjourney 视频、Grok Imagine、可灵、Luma Ray |
| [多场景同一角色](#character-refs) | 一个角色的脸、衣服、道具在小故事里保持一致。 | Seedance、Vidu、HappyHorse、可灵 |
| [实拍视频换风格](#restyle) | 把手机实拍改成另一种画风，动作表演保留。 | Luma Ray、Runway、万相、Gemini Omni |
| [产品发布动效片（代码成片）](#saas-launch) | 全用代码画的 30 秒发布片，改起来很方便。 | Claude Opus、Claude Sonnet、GPT、Gemini |
| [原理讲解动画（代码成片）](#explainer-code) | 图示驱动、细节准确的讲解视频。 | Claude Opus、Claude Sonnet、GPT |
| [动态歌词视频（代码成片）](#lyric-kinetic) | 歌词逐帧踩着音乐动。 | Claude Opus、GPT、Gemini |
| [像素游戏预告](#pixel-game) | 给还不存在的游戏做一支复古预告。 | Claude Opus、Seedance、可灵 |
| [建筑空间漫游](#interior-walkthrough) | 房产宣传级别的安静空间漫游。 | Veo、可灵、Luma Ray |
| [慢热惊悚](#horror-tension) | 一个让人发毛、最后一秒兑现的镜头。 | Veo、可灵、Seedance |

<a id="product-hero"></a>

## 产品主视觉特写

用一个 8 秒镜头把一件产品拍得很高级。

适合: [Veo](../models/veo.md) · [Seedance](../models/seedance.md) · [可灵](../models/kling.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=product-hero&lang=zh)

```text
微距特写：【产品，材质和颜色】立在【台面】上，【暗调 / 亮调】影棚。
运镜：缓慢环绕 90 度，最后正对镜头，Logo 朝前。
光线：左侧一束硬轮廓光，下方柔和补光；一滴水沿着【部位】滑落。
画风：商业产品片，浅景深，不出现人，画面里不加字。
声音：低频铺垫渐强，最后一帧一声干脆的【咔哒 / 倒水声 / 响指】。
```

> Logo 一动就容易变形，让标签正对镜头、尽量不动。

<a id="product-ad-15s"></a>

## 15 秒产品广告分镜

一支有钩子、有使用场景、有收尾的完整小广告。

适合: [Seedance](../models/seedance.md) · [可灵](../models/kling.md) · [万相](../models/wan.md) · [海螺（MiniMax H3）](../models/hailuo.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=product-ad-15s&lang=zh)

```text
15 秒竖屏广告，卖【产品】给【人群】。每个镜头里产品和配色保持一致。
0–3 秒：钩子。【烦人的问题】大特写，快速推近。
3–9 秒：【人物：年龄、穿着】在【场景】里使用产品；中景，手持。
9–13 秒：用完的效果【看得见的变化】，慢动作细节。
13–15 秒：产品单独放在【台面】上，固定机位。
旁白，语气亲切不急：「【不超过 15 个字的一句话】」。轻快配乐，不要字幕。
```

> 模型支持参考图就把产品图传上去，只靠文字描述，产品很容易走样。

<a id="food-asmr"></a>

## 美食解压微距

靠声音撑起一半观感的解压特写。

适合: [Veo](../models/veo.md) · [可灵](../models/kling.md) · [海螺（MiniMax H3）](../models/hailuo.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=food-asmr&lang=zh)

```text
【食物】放在【砧板 / 平底锅 / 盘子】上的超微距。一把【刀 / 勺子 / 手】慢慢地【切开 / 浇上 / 掰开】它。
能看清【质感：酥皮碎裂、馅料拉丝、热气升起】。慢动作，固定机位。
暖色侧光，深色背景。
声音：只要贴近收音的【脆响 / 滋啦声 / 倒液体声】。不要配乐，不要人声。
```

> 只写一个动作、一种声音，两个动作会糊成一团。

<a id="fashion-film"></a>

## 时尚大片

像杂志大片动起来的穿搭短片。

适合: [可灵](../models/kling.md) · [Seedance](../models/seedance.md) · [Veo](../models/veo.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=fashion-film&lang=zh)

```text
模特穿着【服装：面料、颜色】，在【时间】走过【地点】。
镜头 1：低角度全景，衣料被风带起。镜头 2：中景，回头看镜头。镜头 3：【细节】特写。
运镜缓慢平稳，不变焦。胶片感：【35mm / 中画幅】，【低饱和 / 浓郁】色调。
声音：【地点】的环境声加一段缓慢、极简的节拍。
```

> 写清面料怎么动（飘、挺、发亮），视频里卖衣服靠的就是这个。

<a id="ugc-testimonial"></a>

## 真人口播种草

像随手拍的手机口播，看着不像广告。

适合: [Veo](../models/veo.md) · [Seedance](../models/seedance.md) · [Grok Imagine](../models/grok-imagine.md) · [可灵](../models/kling.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=ugc-testimonial&lang=zh)

```text
竖屏手机自拍。【人物：年龄、发型、日常穿着】坐在【生活场景】里，自然窗光，轻微手持晃动。
举起【产品】对着镜头说话，放松、带点笑意：
「【第一句：以前的麻烦】。【第二句：现在的变化】。」
手势自然，低头看一眼产品。只有房间环境声，不要配乐，不要字幕。
```

> 台词要短（每秒三四个字），一长就赶、就糊。

<a id="street-interview"></a>

## 街头采访

一问一答加反应的街访。

适合: [Veo](../models/veo.md) · [可灵](../models/kling.md) · [Gemini Omni](../models/gemini-omni.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=street-interview&lang=zh)

```text
【热闹地点】的街头采访，【时间】。手持镜头，浅景深，话筒伸进画面。
采访者（画外）：「【简短问题】？」
【受访者：年龄、打扮】顿一下，一本正经地说：「【出人意料的回答】。」
采访者轻笑。声音：车流和人声，对白清楚，不要配乐。
```

> 每句台词都写明谁说，否则两句话常常都安在一个人嘴上。

<a id="dialogue-scene"></a>

## 两人对手戏

用表情和两句台词撑起张力的小场景。

适合: [Veo](../models/veo.md) · [可灵](../models/kling.md) · [Seedance](../models/seedance.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=dialogue-scene&lang=zh)

```text
【场景、时间、天气】。【角色甲：长相、穿着】和【角色乙：长相、穿着】【面对面 / 并排】坐着。
镜头 1：从乙身后拍甲。甲低声说：「【台词】。」
镜头 2：乙的脸部特写，长停顿，眼神垂下。乙回答：「【台词】。」
镜头 3：全景，乙起身走出画面。
表演克制，柔和的场景光，【环境声】。最后一镜才进配乐。
```

> 写脸上在做什么（「眼神垂下」），别只写情绪名称。

<a id="trailer-30s"></a>

## 30 秒电影预告

从安静到爆发、同一个主角贯穿的预告片。

适合: [Seedance](../models/seedance.md) · [可灵](../models/kling.md) · [万相](../models/wan.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=trailer-30s&lang=zh)

```text
原创【类型】电影的 30 秒预告。主角每个镜头都出现：【长相、发型、穿着、一个特别的细节】。
0–6 秒：安静地交代【世界】。6–12 秒：【威胁或谜团】第一次露头。
12–20 秒：三个【冲突】快镜头，踩点剪。20–26 秒：主角直面【它】，缓慢推近。
26–30 秒：黑场，然后一个震撼画面，静音收。
配乐：低频铺底渐入打击乐。全片统一【色调】。
```

> 主角描述逐字重复，换个说法脸就变了。

<a id="one-take-tour"></a>

## 一镜到底穿越

一口气飞过好几个空间的连续镜头。

适合: [Seedance](../models/seedance.md) · [可灵](../models/kling.md) · [Veo](../models/veo.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=one-take-tour&lang=zh)

```text
一镜到底的 FPV 无人机镜头，不剪辑。从【开场细节】开始，拉远穿过【门 / 窗】
进入【空间一】，俯冲掠过【物体】，冲出去飞越【空间二】，拉升露出【最后的大全景】。
速度：中段快，揭晓时慢下来。晨光，自然运动模糊。
声音：风声随空间切换而变化。
```

> 按顺序写清每个空间和一个地标，路线含糊就会偷偷切镜头。

<a id="chase"></a>

## 追逐戏

看得清空间关系的追逐。

适合: [Seedance](../models/seedance.md) · [可灵](../models/kling.md) · [海螺（MiniMax H3）](../models/hailuo.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=chase&lang=zh)

```text
【逃跑者】在【有障碍的地点】被【追赶者】追。画面方向始终从左往右。
镜头 1：全景，两人都在画面里。镜头 2：侧面跟拍逃跑者翻过【障碍】。
镜头 3：低角度，追赶者撞穿【物体】。镜头 4：逃跑者特写，喘着粗气，看到【出口】。
手持的紧张感，运动模糊，脚步和撞击声对上画面。
```

> 定死画面方向，否则两人看起来像对着跑。

<a id="transformation"></a>

## 首尾帧变身

让图 A 有过程地变成图 B。

适合: [可灵](../models/kling.md) · [Vidu](../models/vidu.md) · [Veo](../models/veo.md) · [PixVerse](../models/pixverse.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=transformation&lang=zh)

```text
首帧：【图 A】。尾帧：【图 B】。
【主体】位置不动，【从哪里到哪里、一部分一部分地】变成【新形态】：
先【细节】，再【细节】，最后【细节】。固定机位。
一声渐强的闪烁音效，正好在变完那一刻落下。
```

> 两张图构图和大小要对齐，否则模型直接硬切。

<a id="anime-fight"></a>

## 动漫对决

原创角色的手绘动画风打斗。

适合: [Seedance](../models/seedance.md) · [Vidu](../models/vidu.md) · [可灵](../models/kling.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=anime-fight&lang=zh)

```text
手绘日式动画，线条硬朗，有限动画的节奏加夸张拖影。两个原创角色：
【甲：发型、武器、主色】和【乙：发型、武器、主色】站在【场地】上。
镜头 1：对峙，衣角被风吹起。镜头 2：一帧炸开的交锋，冲击线。
镜头 3：【招式】擦脸而过的慢动作。镜头 4：两人背对背落地。
```

> 用自己编的角色，写现成动漫角色名会被拦或照抄版权形象。

<a id="clay-short"></a>

## 黏土定格小故事

三个节拍讲一个手作感的小故事。

适合: [Veo](../models/veo.md) · [海螺（MiniMax H3）](../models/hailuo.md) · [PixVerse](../models/pixverse.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=clay-short&lang=zh)

```text
黏土定格动画，黏土上看得见指纹，略带 12 帧的顿挫感。
【黏土角色】在迷你【布景】里想要【东西】。第一拍：用【第一种办法】，搞笑地失败。
第二拍：灵机一动。第三拍：成功了，但【一个小反转】。
柔和棚灯，微缩景深，俏皮拨弦配乐加黏糊糊的拟音。
```

> 要写「定格动画、12 帧感」，只写 3D 动画会变成光滑塑料。

<a id="nature-doc"></a>

## 自然纪录片瞬间

一个动物行为配上沉稳旁白。

适合: [Veo](../models/veo.md) · [可灵](../models/kling.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=nature-doc&lang=zh)

```text
自然纪录片。黎明时分长焦拍摄【栖息地】里的【动物】，冷空气里能看到呼出的白气。
【动物】正在【一个具体行为】。镜头先定住，再缓缓推向眼睛。
旁白，低沉平静：「【一句事实或悬念】。」
声音：风、远处鸟鸣、动物的动静；不要配乐。
```

> 长焦加固定机位，比大幅运镜更像真纪录片。

<a id="music-video"></a>

## 卡点 MV

让画面踩在你自己的歌上。

适合: [Seedance](../models/seedance.md) · [万相](../models/wan.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=music-video&lang=zh)

```text
给【音频 1】做 MV，【曲风】，【速度】BPM。表演者：【造型】（来自【图片 1】）。
每个重拍切一次镜头。主歌：【安静的画面创意】，慢运镜。副歌：【大场面创意】，快速环绕加光爆。
配色：【两种颜色】。每个镜头里表演者的脸和衣服完全一致。
```

> 直接上传音乐，先剪到要用的那一段（参考音频有时长上限，万相 HappyWan 是 45 秒）；光用文字描述节拍卡不上。

<a id="animate-still"></a>

## 让照片动起来

一张图轻轻动起来，画面内容不变。

适合: [Midjourney 视频](../models/midjourney-video.md) · [Grok Imagine](../models/grok-imagine.md) · [可灵](../models/kling.md) · [Luma Ray](../models/luma-ray.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=animate-still&lang=zh)

```text
让这张图动起来。只有这些在动：【微风吹动头发和衣角】、【蒸汽 / 云 / 水】、
【一个很小的人物动作，比如缓慢眨眼或嘴角上扬】。其他全部保持原样。
运镜：非常缓慢地推近。方便循环：结尾接近开头。
```

> 只写动什么，重新描述画面内容，模型就可能重画一张。

<a id="character-refs"></a>

## 多场景同一角色

一个角色的脸、衣服、道具在小故事里保持一致。

适合: [Seedance](../models/seedance.md) · [Vidu](../models/vidu.md) · [HappyHorse](../models/happyhorse.md) · [可灵](../models/kling.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=character-refs&lang=zh)

```text
【图片 1】是【角色名】，脸、发型、衣服保持完全一致。【图片 2】是【道具】。【图片 3】是【场景】。
场景 1：【角色名】在【场景】里发现【道具】，中景。场景 2：手翻看道具的特写。
场景 3：全景，【角色名】拿着它走远。全片统一调色和镜头焦段。
```

> 每张参考图只派一个用途，每次提到都用同一个编号。

<a id="restyle"></a>

## 实拍视频换风格

把手机实拍改成另一种画风，动作表演保留。

适合: [Luma Ray](../models/luma-ray.md) · [Runway](../models/runway.md) · [万相](../models/wan.md) · [Gemini Omni](../models/gemini-omni.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=restyle&lang=zh)

```text
把输入视频改成【目标风格：水彩动画 / 黏土 / 70 年代胶片 / 雪夜】。
人物、动作、节奏、运镜保持不变。把【材质、光线、背景】改成匹配的样子：
【两三处具体改动】。不增减人物。
```

> 「什么不变」要和「什么改变」写得一样清楚。

<a id="saas-launch"></a>

## 产品发布动效片（代码成片）

全用代码画的 30 秒发布片，改起来很方便。

适合: [Claude Opus](../models/claude-opus.md) · [Claude Sonnet](../models/claude-sonnet.md) · [GPT](../models/gpt.md) · [Gemini](../models/gemini.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=saas-launch&lang=zh)

```text
用 HyperFrames（或 Remotion）给【产品】做一支 30 秒、1920x1080 的发布视频，用 ./assets 里我的真实素材
（Logo、截图、字体）。结构：痛点（0–6 秒）、产品亮相（6–12 秒）、三个功能（12–24 秒）、行动号召（24–30 秒）。
动画之前，每个场景先给我一张静帧。Make visuals look better.
```

> 给真实截图和字体，比任何形容词都管用。

<a id="explainer-code"></a>

## 原理讲解动画（代码成片）

图示驱动、细节准确的讲解视频。

适合: [Claude Opus](../models/claude-opus.md) · [Claude Sonnet](../models/claude-sonnet.md) · [GPT](../models/gpt.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=explainer-code&lang=zh)

```text
用 60 秒动画（Manim 或 HTML Canvas）给【受众】讲清【主题】。先写旁白稿并逐条核对事实，再分五个场景。
每个场景只讲一个点，先演原因再演结果，标注停够看清的时间。配 TTS 旁白，烧录字幕。
```

> 先让它核对事实再画，画得漂亮但错的图比没有还糟。

<a id="lyric-kinetic"></a>

## 动态歌词视频（代码成片）

歌词逐帧踩着音乐动。

适合: [Claude Opus](../models/claude-opus.md) · [GPT](../models/gpt.md) · [Gemini](../models/gemini.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=lyric-kinetic&lang=zh)

```text
用 Remotion 给 ./song.mp3 做 1080x1920 歌词视频。按字级时间戳转写，一次一行，
【关键词】放大换色强调，背景跟着音频波形动。配色【两种颜色】，字体【名称】。先渲三个节拍点的静帧给我确认。
```

> 要字级时间戳才跟得上，只按行对时会飘。

<a id="pixel-game"></a>

## 像素游戏预告

给还不存在的游戏做一支复古预告。

适合: [Claude Opus](../models/claude-opus.md) · [Seedance](../models/seedance.md) · [可灵](../models/kling.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=pixel-game&lang=zh)

```text
给原创游戏【名字】做 16-bit 像素风预告。主角：【像素角色描述】。
镜头：闪烁「PRESS START」的标题画面；横版跑过【关卡】；Boss【描述】登场；升级光效；Logo 结束页。
像素锐利、色板有限，芯片音乐加 8 位打击音效。
```

> 用代码模型时要求固定像素网格、整数倍缩放，否则边缘发虚。

<a id="interior-walkthrough"></a>

## 建筑空间漫游

房产宣传级别的安静空间漫游。

适合: [Veo](../models/veo.md) · [可灵](../models/kling.md) · [Luma Ray](../models/luma-ray.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=interior-walkthrough&lang=zh)

```text
稳定器缓慢走进【风格】的【建筑类型】，材质是【材料】。从【入口】进来，经过【房间】，
停在能看到【景色】的【焦点位置】。黄昏阳光从【窗户】斜照，拉出长影子，光里有浮尘。
没有人。轻微室内环境声加远处【户外声音】。
```

> 写具体材料（橡木、洞石、拉丝钢），只写「现代房子」就很大众。

<a id="horror-tension"></a>

## 慢热惊悚

一个让人发毛、最后一秒兑现的镜头。

适合: [Veo](../models/veo.md) · [可灵](../models/kling.md) · [Seedance](../models/seedance.md) · [看真实案例](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=horror-tension&lang=zh)

```text
夜里的【普通场景】固定机位，只有一盏灯。【人物】在做【日常小事】。
背景里的【某样东西】极慢地【移动 / 变化】，人物没发现。
最后一秒灯闪一下，【小小的揭示】。几乎无声，只有低低的嗡鸣和一声突然的吱呀。
```

> 克制比血腥吓人，变化小到让人倒回去看。

<sub>最后更新于 2026-12-22。</sub>
