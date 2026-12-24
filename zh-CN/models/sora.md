# Sora

[← 全部模型](../../README.zh-CN.md) · [English](../../models/sora.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=sora&lang=zh)

> OpenAI 在 2026 年 4 月 26 日关停了 Sora 应用和网页版，9 月 24 日停掉 API，没有替代产品。

| | |
|---|---|
| **最新版本** | 2 |
| **发布时间** | 2025-09-30 |
| **状态** | 已下线 |
| **厂商** | OpenAI |
| **哪里能用** | 已关停 |
| **价格** | 已停售 |
| **单条时长** | — |
| **分辨率** | — |
| **声音** | — |
| **输入方式** | 纯文字、图生视频、视频输入与编辑 |

以前生成的内容可到 sora.chatgpt.com/sunset 导出，之后会被删除。Sora 2 提示词指南用在别的模型上仍有参考价值。

[官方提示指南 ↗](https://developers.openai.com/cookbook/examples/sora/sora2_prompting_guide) · [Sora ↗](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 纪录片式采访里的一句台词

一句话就够：年代和类型词决定镜头与调色，引号里的台词会照着说。

```text
In a 90s documentary-style interview, an old Swedish man sits in a study and says, "I still remember when I was young."
```

<details><summary>中文译文</summary>

```text
一段 90 年代纪录片风格的采访：一位瑞典老人坐在书房里说：“我还记得自己年轻的时候。”
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 黎明通勤站台的完整拍摄单

像剧组拍摄单一样写 4 秒：镜头、调色、灯光、服化道、声音和两个镜头的时间轴。

```text
Format & Look
Duration 4s; 180° shutter; digital capture emulating 65 mm photochemical contrast; fine grain; subtle halation on speculars; no gate weave.

Lenses & Filtration
32 mm / 50 mm spherical primes; Black Pro-Mist 1/4; slight CPL rotation to manage glass reflections on train windows.

Grade / Palette
Highlights: clean morning sunlight with amber lift.
Mids: balanced neutrals with slight teal cast in shadows.
Blacks: soft, neutral with mild lift for haze retention.

Lighting & Atmosphere
Natural sunlight from camera left, low angle (07:30 AM).
Bounce: 4×4 ultrabounce silver from trackside.
Negative fill from opposite wall.
Practical: sodium platform lights on dim fade.
Atmos: gentle mist; train exhaust drift through light beam.

Location & Framing
Urban commuter platform, dawn.
Foreground: yellow safety line, coffee cup on bench.
Midground: waiting passengers silhouetted in haze.
Background: arriving train braking to a stop.
Avoid signage or corporate branding.

Wardrobe / Props / Extras
Main subject: mid-30s traveler, navy coat, backpack slung on one shoulder, holding phone loosely at side.
Extras: commuters in muted tones; one cyclist pushing bike.
Props: paper coffee cup, rolling luggage, LED departure board (generic destinations).

Sound
Diegetic only: faint rail screech, train brakes hiss, distant announcement muffled (-20 LUFS), low ambient hum.
Footsteps and paper rustle; no score or added foley.

Optimized Shot List (2 shots / 4 s total)

0.00–2.40 — “Arrival Drift” (32 mm, shoulder-mounted slow dolly left)
Camera slides past platform signage edge; shallow focus reveals traveler mid-frame looking down tracks. Morning light blooms across lens; train headlights flare softly through mist. Purpose: establish setting and tone, hint anticipation.

2.40–4.00 — “Turn and Pause” (50 mm, slow arc in)
Cut to tighter over-shoulder arc as train halts; traveler turns slightly toward camera, catching sunlight rim across cheek and phone screen reflection. Eyes flick up toward something unseen. Purpose: create human focal moment with minimal motion.

Camera Notes (Why It Reads)
Keep eyeline low and close to lens axis for intimacy.
Allow micro flares from train glass as aesthetic texture.
Preserve subtle handheld imperfection for realism.
Do not break silhouette clarity with overexposed flare; retain skin highlight roll-off.

Finishing
Fine-grain overlay with mild chroma noise for realism; restrained halation on practicals; warm-cool LUT for morning split tone.
Mix: prioritize train and ambient detail over footstep transients.
Poster frame: traveler mid-turn, golden rim light, arriving train soft-focus in background haze.
```

<details><summary>中文译文</summary>

```text
格式与画面观感
时长 4 秒；180° 快门；数字拍摄，模拟 65 mm 胶片的反差；细颗粒；高光处有轻微光晕；无片门抖动。

镜头与滤镜
32 mm / 50 mm 球面定焦；Black Pro-Mist 1/4 柔光镜；稍微转动 CPL 偏振镜，控制车窗玻璃反光。

调色 / 色板
高光：干净的晨光，带一点琥珀色提亮。
中间调：均衡的中性色，阴影里略带青色。
黑位：柔和、中性，稍微抬高以保留雾气。

灯光与氛围
自然阳光从摄影机左侧低角度射入（早上 7:30）。
补光：轨道一侧用 4×4 银面反光布。
对面墙做减光。
实景光源：站台钠灯缓缓变暗。
氛围：薄雾；列车排气飘过光束。

场景与构图
城市通勤站台，黎明。
前景：黄色安全线，长椅上的咖啡杯。
中景：雾气里候车乘客的剪影。
背景：进站列车刹车停下。
避免出现招牌或公司品牌。

服装 / 道具 / 群演
主角：三十多岁的旅客，深蓝色大衣，单肩背包，手机随意垂在身侧。
群演：衣着素淡的通勤者；一个推着自行车的骑行者。
道具：纸咖啡杯、拉杆行李箱、LED 发车显示屏（目的地用通用名称）。

声音
只用现场声：轻微的铁轨尖啸、刹车的嘶声、远处模糊的广播（-20 LUFS）、低沉的环境嗡鸣。
脚步声和纸张沙沙声；不加配乐，不另加拟音。

优化分镜表（2 个镜头 / 共 4 秒）

0.00–2.40 — “进站漂移”（32 mm，肩扛，缓慢向左移）
摄影机滑过站台指示牌边缘；浅景深露出画面中央的旅客，正望向铁轨远处。晨光在镜头上晕开；车头灯在雾里泛出柔光。用意：交代环境和基调，暗示期待。

2.40–4.00 — “转头停顿”（50 mm，缓慢弧线推近）
列车停稳时切到更近的过肩弧形运镜；旅客微微转向镜头，脸颊被阳光勾出一道轮廓光，映着手机屏幕的反光。目光忽然抬向画外某处。用意：用最少的动作做出一个有人味的焦点时刻。

运镜说明（为什么看得懂）
视线保持偏低并贴近镜头轴线，营造亲近感。
允许车窗玻璃产生细微眩光，当作画面质感。
保留轻微的手持不完美，增加真实感。
别让过曝眩光破坏剪影清晰度；保留皮肤高光的自然过渡。

后期收尾
叠加细颗粒和少量彩色噪点增加真实感；实景光源的光晕要克制；用冷暖 LUT 做清晨分离色调。
混音：列车和环境细节优先于脚步的瞬态声。
封面帧：旅客转身到一半、金色轮廓光、进站列车在背景雾气中虚化。
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 走四步到窗前，最后一秒拉帘

把动作写成可数的节拍并指明发生时间，别只写“走过房间”。

```text
Actor takes four steps to the window, pauses, and pulls the curtain in the final second.
```

<details><summary>中文译文</summary>

```text
演员朝窗户走四步，停下，在最后一秒拉动窗帘。
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 图生视频：转身微笑后走出画面

有首帧图片时，提示词只需写接下来发生什么。

```text
She turns around and smiles, then slowly walks out of the frame.
```

<details><summary>中文译文</summary>

```text
她转过身微笑，然后慢慢走出画面。
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 胖乎乎的小怪物从冰箱里出来

两句短话按“先开门、再出现”的顺序，给静态图加进新角色。

```text
The fridge door opens. A cute, chubby purple monster comes out of it.
```

<details><summary>中文译文</summary>

```text
冰箱门打开，一只可爱的胖乎乎的紫色小怪物从里面出来。
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 带角色标注对白的审讯室

先用散文描述房间，再在“Dialogue:”下按角色列台词，让每句话对上正确的人。

```text
A cramped, windowless room with walls the color of old ash. A single bare bulb dangles from the ceiling, its light pooling onto the scarred metal table at the center. Two chairs face each other across it. On one side sits the Detective, trench coat draped across the back of his chair, eyes sharp and unblinking. Across from him, the Suspect slouches, cigarette smoke curling lazily toward the ceiling. The silence presses in, broken only by the faint hum of the overhead light.

Dialogue:
- Detective: "You’re lying. I can hear it in your silence."
- Suspect: "Or maybe I’m just tired of talking."
- Detective: "Either way, you’ll talk before the night’s over."
```

<details><summary>中文译文</summary>

```text
一间狭窄、没有窗户的房间，墙是陈旧的灰烬色。天花板上垂下一只裸灯泡，光线洒在正中那张划痕累累的金属桌上。两把椅子隔桌相对。一边坐着探长，风衣搭在椅背上，目光锐利、一眨不眨。对面的嫌疑人瘫坐着，香烟的烟雾懒懒地飘向天花板。寂静压过来，只有头顶灯泡微弱的嗡鸣打破它。

对白：
- 探长：“你在撒谎。从你的沉默里我就听得出来。”
- 嫌疑人：“也可能只是我懒得再说了。”
- 探长：“不管怎样，今晚过完之前你一定会开口。”
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 视频编辑：给角色换颜色

改视频时只点名一处改动，其他已经对的部分保持不动。

```text
Change the color of the monster to orange
```

<details><summary>中文译文</summary>

```text
把怪物的颜色改成橙色
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 视频编辑：再钻出一只怪物

编辑不只能改外观，也能给已有画面追加一件事。

```text
A second monster comes out right after
```

<details><summary>中文译文</summary>

```text
紧接着又出来第二只怪物
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 已保存的小狗角色在晨光里奔跑

用角色接口时，在提示词里直接叫角色名（指南里的小狗 Alfie）即可保持长相；请求尺寸是 720x1280 竖屏。

```text
A cinematic shot of Alfie running through wet grass at sunrise
```

<details><summary>中文译文</summary>

```text
日出时分，Alfie 在湿漉漉的草地上奔跑的电影感镜头
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 工坊里的小机器人接住灯泡

分块模板：风格、场景描述、摄影、逐拍动作和背景声。

```text
Style: Hand-painted 2D/3D hybrid animation with soft brush textures, warm tungsten lighting, and a tactile, stop-motion feel. The aesthetic evokes mid-2000s storybook animation — cozy, imperfect, full of mechanical charm. Subtle watercolor wash and painterly textures; warm–cool balance in grade; filmic motion blur for animated realism.

Inside a cluttered workshop, shelves overflow with gears, bolts, and yellowing blueprints. At the center, a small round robot sits on a wooden bench, its dented body patched with mismatched plates and old paint layers. Its large glowing eyes flicker pale blue as it fiddles nervously with a humming light bulb. The air hums with quiet mechanical whirs, rain patters on the window, and the clock ticks steadily in the background.

Cinematography:
Camera: medium close-up, slow push-in with gentle parallax from hanging tools
Lens: 35 mm virtual lens; shallow depth of field to soften background clutter
Lighting: warm key from overhead practical; cool spill from window for contrast
Mood: gentle, whimsical, a touch of suspense

Actions:
- The robot taps the bulb; sparks crackle.
- It flinches, dropping the bulb, eyes widening.
- The bulb tumbles in slow motion; it catches it just in time.
- A puff of steam escapes its chest — relief and pride.
- Robot says quietly: "Almost lost it… but I got it!"

Background Sound:
Rain, ticking clock, soft mechanical hum, faint bulb sizzle.
```

<details><summary>中文译文</summary>

```text
风格：手绘质感的 2D/3D 混合动画，柔和笔触纹理、暖色钨丝灯光，带手工定格动画的触感。美术气质让人想起 2000 年代中期的绘本动画——温馨、不完美、充满机械的可爱劲儿。淡淡的水彩晕染与绘画质感；调色冷暖平衡；电影感运动模糊让动画更真实。

杂乱的工作坊里，架子上堆满齿轮、螺栓和发黄的蓝图。正中的木凳上坐着一个小小的圆机器人，凹凸不平的身体补着不配套的铁皮和一层层旧漆。它发光的大眼睛闪着淡蓝色，正紧张地摆弄一只嗡嗡作响的灯泡。空气里是轻微的机械呼呼声，雨点敲打窗户，钟表在背景里稳稳滴答。

摄影：
机位：中近景，缓慢推近，悬挂的工具带出轻微视差
镜头：35 mm 虚拟镜头；浅景深虚化背景杂物
灯光：头顶实景灯作暖色主光；窗户漏进冷光做对比
情绪：温柔、奇趣，带一丝悬念

动作：
- 机器人轻敲灯泡；火花噼啪作响。
- 它一哆嗦，灯泡脱手，眼睛瞪大。
- 灯泡慢动作翻滚下落；它在最后一刻接住。
- 胸口噗地冒出一股蒸汽——松了口气，又有点得意。
- 机器人小声说：“差点就摔了……不过我接住啦！”

背景声：
雨声、钟表滴答、轻柔的机械嗡鸣、灯泡微弱的滋滋声。
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 70 年代天台黄昏共舞

同一套模板用于真人画面：胶片质感、缓慢推近、两人交替台词、只留环境声。

```text
Style: 1970s romantic drama, shot on 35 mm film with natural flares, soft focus, and warm halation. Slight gate weave and handheld micro-shake evoke vintage intimacy. Warm Kodak-inspired grade; light halation on bulbs; film grain and soft vignette for period authenticity.

At golden hour, a brick tenement rooftop transforms into a small stage. Laundry lines strung with white sheets sway in the wind, catching the last rays of sunlight. Strings of mismatched fairy bulbs hum faintly overhead. A young woman in a flowing red silk dress dances barefoot, curls glowing in the fading light. Her partner — sleeves rolled, suspenders loose — claps along, his smile wide and unguarded. Below, the city hums with car horns, subway tremors, and distant laughter.

Cinematography:
Camera: medium-wide shot, slow dolly-in from eye level
Lens: 40 mm spherical; shallow focus to isolate the couple from skyline
Lighting: golden natural key with tungsten bounce; edge from fairy bulbs
Mood: nostalgic, tender, cinematic

Actions:
- She spins; her dress flares, catching sunlight.
- Woman (laughing): "See? Even the city dances with us tonight."
- He steps in, catches her hand, and dips her into shadow.
- Man (smiling): "Only because you lead."
- Sheets drift across frame, briefly veiling the skyline before parting again.

Background Sound:
Natural ambience only: faint wind, fabric flutter, street noise, muffled music. No added score.
```

<details><summary>中文译文</summary>

```text
风格：1970 年代浪漫剧情片，35 mm 胶片拍摄，自然眩光、柔焦、暖色光晕。轻微的片门抖动和手持微晃，带出复古的亲密感。仿柯达的暖色调色；灯泡周围有淡淡光晕；胶片颗粒和柔和暗角，还原年代感。

黄金时刻，一栋砖砌公寓楼的天台变成了一方小舞台。挂满白床单的晾衣绳在风里摇晃，接住最后几缕阳光。头顶一串串大小不一的小彩灯发出轻微嗡嗡声。一位身穿飘逸红色丝裙的年轻女子赤脚起舞，卷发在渐暗的光里发亮。她的舞伴——袖子卷起、背带松垮——拍手打着节拍，笑得开怀毫无防备。楼下的城市传来汽车喇叭、地铁震动和远处的笑声。

摄影：
机位：中远景，从平视高度缓慢推近
镜头：40 mm 球面镜头；浅景深把这对舞伴从天际线中分离出来
灯光：金色自然主光配钨丝反射光；小彩灯勾边
情绪：怀旧、温柔、电影感

动作：
- 她旋转；裙摆扬起，接住阳光。
- 女子（笑着）：“看到没？今晚连这座城市都在陪我们跳舞。”
- 他上前一步，握住她的手，让她下腰沉进阴影。
- 男子（微笑）：“那是因为你在领舞。”
- 床单飘过画面，短暂遮住天际线，又缓缓分开。

背景声：
只用自然环境声：微风、布料拍动、街道噪音、隐约的音乐。不另加配乐。
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 哑光音箱缓慢环绕预热片

分字段写：一件产品、一次 20 度环绕、一个焦段，最后单列要避免的问题。

```text
Use case: product teaser
Primary request: close-up of a matte black wireless speaker on a stone pedestal
Scene/background: dark studio cyclorama, subtle haze
Subject: compact speaker with soft fabric texture
Action: slow 20-degree orbit over 4 seconds
Camera: 85mm, shallow depth of field, steady dolly
Lighting/mood: soft key, gentle rim, premium studio feel
Color palette: charcoal, slate, warm amber accents
Constraints: no logos, no text
Avoid: harsh bloom; oversharpening; clutter
```

<details><summary>中文译文</summary>

```text
用途：产品预热短片
主要需求：石质底座上一只哑光黑无线音箱的特写
场景/背景：暗色影棚弧形背景，淡淡的薄雾
主体：带柔软织物质感的小巧音箱
动作：4 秒内缓慢环绕 20 度
镜头：85mm，浅景深，平稳移动拍摄
光线/氛围：柔和主光、轻柔轮廓光，高级影棚质感
配色：炭黑、石板灰、暖琥珀色点缀
限制：不要 logo，不要文字
避免：刺眼的光晕；过度锐化；杂乱
```

</details>

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L20-L29) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 记账 App 界面操作演示

做界面演示要锁定机位、按顺序写清点击步骤，并逐字列出屏幕上的文字。

```text
Use case: UI product demo
Primary request: a clean mobile budgeting app demo showing a weekly spend chart
Scene/background: neutral gradient backdrop
Subject: smartphone UI, centered, screen content crisp and legible
Action: tap the "Add expense" button, modal opens, amount typed, save
Camera: locked-off, straight-on, no tilt
Lighting/mood: soft studio light, minimal reflections
Color palette: off-white, slate, mint accent
Text (verbatim): "Add expense", "$24.50", "Groceries"
Constraints: no brand logos; keep UI text readable; avoid motion blur
```

<details><summary>中文译文</summary>

```text
用途：界面产品演示
主要需求：一个简洁的手机记账 App 演示，展示每周支出图表
场景/背景：中性渐变背景
主体：居中的智能手机界面，屏幕内容清晰可读
动作：点击“Add expense”按钮，弹窗打开，输入金额，保存
镜头：固定机位，正对拍摄，不倾斜
光线/氛围：柔和影棚光，尽量少反光
配色：米白、石板灰、薄荷绿点缀
文字（逐字照用）：“Add expense”、“$24.50”、“Groceries”
限制：不要品牌 logo；界面文字保持可读；避免运动模糊
```

</details>

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L34-L43) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 引擎盖上滑落的雨滴微距

高反光微距镜头的写法：写明 100mm 焦段和一次缓推，再列出要避免的瑕疵。

```text
Use case: cinematic product detail
Primary request: macro shot of raindrops sliding across a car hood
Scene/background: night city bokeh, soft rain mist
Subject: glossy hood surface with water beads
Action: slow push-in over 4 seconds
Camera: 100mm macro, shallow depth of field
Lighting/mood: moody, high-contrast reflections, soft speculars
Color palette: deep navy, teal, silver highlights
Constraints: no logos, no text
Avoid: flicker; unstable reflections; excessive noise
```

<details><summary>中文译文</summary>

```text
用途：电影感产品细节
主要需求：雨滴沿汽车引擎盖滑落的微距镜头
场景/背景：城市夜景虚化光斑，细密雨雾
主体：挂着水珠的亮面引擎盖
动作：4 秒内缓慢推近
镜头：100mm 微距，浅景深
光线/氛围：情绪浓郁，高反差反射，柔和高光
配色：深海军蓝、青色、银色高光
限制：不要 logo，不要文字
避免：闪烁；反射不稳定；噪点过多
```

</details>

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L48-L57) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 六秒三拍的咖啡订阅广告

把 6 秒切成三个带时间的节拍，并指定两句短文字分别放在哪个角。

```text
Use case: social ad
Primary request: minimal coffee subscription ad with three quick beats
Scene/background: warm kitchen counter, morning light
Subject: ceramic mug, coffee bag, steam
Action: beat 1 (0-2s) pour coffee; beat 2 (2-4s) steam rises; beat 3 (4-6s) mug slides to center
Camera: 50mm, gentle handheld drift
Lighting/mood: warm, cozy, natural light
Text (verbatim): "Fresh roast" (top-left), "Weekly delivery" (bottom-right)
Constraints: no logos; text must be legible; avoid fast motion
```

<details><summary>中文译文</summary>

```text
用途：社交媒体广告
主要需求：三个快节拍的极简咖啡订阅广告
场景/背景：温暖的厨房台面，晨光
主体：陶瓷杯、咖啡袋、热气
动作：节拍 1（0–2 秒）倒咖啡；节拍 2（2–4 秒）热气升起；节拍 3（4–6 秒）杯子滑到画面中央
镜头：50mm，轻微手持漂移
光线/氛围：温暖舒适的自然光
文字（逐字照用）：“Fresh roast”（左上角）、“Weekly delivery”（右下角）
限制：不要 logo；文字必须清晰可读；避免快速运动
```

</details>

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L62-L70) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 茶壶吉祥物穿过灯笼集市

给吉祥物起名字，并写明哪些特征不能走样，从而保持角色一致。

```text
Use case: mascot continuity
Primary request: Mossy, a moss-covered teapot mascot, rushes through a lantern-lit market at dusk
Scene/background: narrow alley, hanging lanterns, light haze
Subject: Mossy the moss-covered teapot mascot
Action: quick jog through the alley, glances toward camera near the end
Camera: 35mm, shoulder-height tracking shot, smooth lateral move
Lighting/mood: warm dusk practicals, cinematic glow
Color palette: moss green, warm amber, charcoal
Constraints: keep Mossy's silhouette, moss texture, and teapot proportions consistent
Avoid: flicker; warped limbs; identity drift
```

<details><summary>中文译文</summary>

```text
用途：吉祥物角色一致性
主要需求：长满青苔的茶壶吉祥物 Mossy 在黄昏时分挂着灯笼的集市里匆匆穿行
场景/背景：窄巷、悬挂的灯笼、淡淡薄雾
主体：长青苔的茶壶吉祥物 Mossy
动作：在巷子里快步小跑，临近结尾时瞥一眼镜头
镜头：35mm，肩高跟拍，平稳横移
光线/氛围：黄昏的暖色实景灯光，电影感光晕
配色：苔绿、暖琥珀、炭黑
限制：保持 Mossy 的轮廓、青苔质感和茶壶比例一致
避免：闪烁；肢体扭曲；形象漂移
```

</details>

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L75-L84) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 只换配色、镜头保持不变

编辑提示词只写一处改动，再列出要保持什么、不能出现什么。

```text
Primary request: same shot and camera move; change only the palette to teal, sand, and rust with a warmer backlight
Constraints: keep the subject, framing, and motion unchanged
Avoid: new objects; reframing; speed changes
```

<details><summary>中文译文</summary>

```text
主要需求：同一镜头、同样的运镜；只把配色改成青色、沙色和铁锈色，并换成更暖的逆光
限制：主体、构图和运动保持不变
避免：新增物体；重新构图；速度变化
```

</details>

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L89-L91) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 续拍上升，揭示城市日出

续写视频时，写清原有运镜怎么延续，以及哪些连贯性要保住。

```text
Primary request: continue the same shot as the camera rises above the rooftops and reveals sunrise over the city
Action: maintain the existing motion, then gently tilt upward into the skyline reveal
Lighting/mood: dawn light growing warmer through the extension
Constraints: preserve scene continuity, camera direction, and overall pacing
Avoid: abrupt cuts; jumpy motion; sudden subject changes
```

<details><summary>中文译文</summary>

```text
主要需求：延续同一镜头，摄影机升到屋顶上方，展现城市日出
动作：保持现有运动，再缓缓向上仰起，揭示天际线
光线/氛围：黎明光线在延长段中逐渐变暖
限制：保持场景连贯、运镜方向和整体节奏
避免：突兀切换；画面跳动；主体突然变化
```

</details>

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L96-L100) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 数据涌入仪表盘的动态图形

动态图形要把主体简化为基本形状，并要求固定、扁平、无景深的镜头。

```text
Use case: explainer clip
Primary request: clean motion-graphics animation showing data flowing into a dashboard
Scene/background: soft gradient background
Subject: abstract nodes and lines, simple dashboard cards
Action: nodes connect, data pulses, cards fill with charts
Camera: locked-off, no depth, flat design
Lighting/mood: minimal, modern
Color palette: off-white, graphite, teal, coral accents
Constraints: no logos; keep shapes simple; avoid heavy texture
```

<details><summary>中文译文</summary>

```text
用途：讲解短片
主要需求：干净的动态图形动画，展示数据流入仪表盘
场景/背景：柔和渐变背景
主体：抽象的节点和连线，简单的仪表盘卡片
动作：节点相连，数据脉冲流动，卡片逐渐填满图表
镜头：固定机位，无景深，扁平设计
光线/氛围：极简、现代
配色：米白、石墨色、青色、珊瑚色点缀
限制：不要 logo；形状保持简单；避免厚重纹理
```

</details>

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L105-L113) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 松林晨雾氛围循环

做氛围循环只要缓慢漂移和细微光线变化，并禁掉快速运动和光线突变。

```text
Use case: ambient background loop
Primary request: fog drifting through a pine forest at dawn
Scene/background: tall pines, soft fog layers, distant hills
Subject: drifting fog and light rays
Action: slow lateral drift, subtle light change
Camera: wide, locked-off, no tilt
Lighting/mood: calm, soft dawn light
Color palette: muted greens, cool gray, pale gold
Constraints: no text, no logos, no people
Avoid: fast motion; flicker; abrupt lighting shifts
```

<details><summary>中文译文</summary>

```text
用途：氛围背景循环
主要需求：黎明时分薄雾飘过松林
场景/背景：高大松树、层层柔雾、远处山丘
主体：飘动的雾气和光束
动作：缓慢横向漂移，光线细微变化
镜头：广角，固定机位，不俯仰
光线/氛围：宁静柔和的晨光
配色：灰绿、冷灰、淡金
限制：不要文字、logo 和人物
避免：快速运动；闪烁；光线突变
```

</details>

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L118-L127) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 晨雾中的悬崖孤屋

一个主体、一个小动作（雾气滚过）、一个运镜，就能做出情绪镜头。

```text
Use case: cinematic shot
Primary request: a lone cabin on a cliff above the sea
Scene/background: foggy coastline at dawn, drifting mist
Subject: small wooden cabin with warm window glow
Action: light fog rolls past the cabin
Camera: slow dolly-in, 35mm, steady
Lighting/mood: moody, soft dawn light, subtle contrast
Color palette: deep blue, slate, warm amber
Constraints: no logos, no text, no people
```

<details><summary>中文译文</summary>

```text
用途：电影感镜头
主要需求：海边悬崖上一座孤零零的小屋
场景/背景：黎明时分雾气弥漫的海岸，薄雾飘移
主体：窗里透出暖光的小木屋
动作：轻雾从小屋旁滚过
镜头：缓慢推近，35mm，稳定
光线/氛围：有情绪的柔和晨光，细微反差
配色：深蓝、石板灰、暖琥珀
限制：不要 logo、文字和人物
```

</details>

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/cinematic-shots.md?plain=1#L31-L39) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 暖灯下旋转的黑胶唱片

固定机位的微距，让唱片旋转这样的小动作撑起整个镜头。

```text
Use case: cinematic detail
Primary request: close-up of a vinyl record spinning
Scene/background: dim room, soft lamp glow
Subject: record grooves and stylus
Action: slow rotation, subtle dust motes
Camera: macro, locked-off
Lighting/mood: warm, low-key, soft highlights
Color palette: warm amber, deep brown, charcoal
Constraints: no logos, no text
```

<details><summary>中文译文</summary>

```text
用途：电影感细节
主要需求：旋转中的黑胶唱片特写
场景/背景：昏暗房间，柔和的台灯光晕
主体：唱片纹路和唱针
动作：缓慢旋转，细小浮尘
镜头：微距，固定机位
光线/氛围：温暖、低调、柔和高光
配色：暖琥珀、深棕、炭黑
限制：不要 logo，不要文字
```

</details>

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/cinematic-shots.md?plain=1#L44-L52) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

### 书桌整理前后对比广告

用三个计时节拍和固定俯拍机位，6 秒做完“整理前后对比”广告。

```text
Use case: social ad
Primary request: before/after of a cluttered desk becoming tidy
Scene/background: home office desk, neutral wall
Subject: desk surface, organizer tray
Action: beat 1 (0-2s) cluttered desk; beat 2 (2-4s) quick tidy motion; beat 3 (4-6s) clean desk with organizer
Camera: top-down, locked-off
Lighting/mood: soft daylight
Text (verbatim): "Before", "After"
Constraints: no logos; keep motion minimal; avoid blur
```

<details><summary>中文译文</summary>

```text
用途：社交媒体广告
主要需求：凌乱书桌变整洁的前后对比
场景/背景：居家办公桌，素色墙面
主体：桌面、收纳托盘
动作：节拍 1（0–2 秒）凌乱的书桌；节拍 2（2–4 秒）快速收拾；节拍 3（4–6 秒）放着收纳盘的整洁桌面
镜头：俯拍，固定机位
光线/氛围：柔和日光
文字（逐字照用）：“Before”、“After”
限制：不要 logo；动作尽量少；避免模糊
```

</details>

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/social-ads.md?plain=1#L33-L41) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（19）

### 🚀 产品发布与广告

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/tokyo_Valentine/status/1975305063900881386"><img src="https://pbs.twimg.com/amplify_video_thumb/1975271445803769857/img/szOndD7cKwu2hRd9?format=webp&amp;name=small" alt="一张插画生成快剪时装秀" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tokyo_valentine-881386&amp;lang=zh">一张插画生成快剪时装秀</a></b><br><sub>Sora 2 · @tokyo_Valentine · 🔖 72 · <a href="https://x.com/tokyo_Valentine/status/1975305063900881386">提示词 ↗</a></sub><br>只给一张插画，Sora 2 就推演出一整场风格相近、配色换新的时装秀，走秀、特写和全景来回快切。作者公开了提示词，可以直接套用。</td><td width="50%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/EccentrismArt/status/1976308338230165942"><img src="https://pbs.twimg.com/amplify_video_thumb/1976308088945901572/img/qC4vlOaxEK0wl6dT?format=webp&amp;name=small" alt="动画少女从科幻舱室走到阳光森林" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=eccentrismart-165942&amp;lang=zh">动画少女从科幻舱室走到阳光森林</a></b><br><sub>Sora 2 · @EccentrismArt · 🔖 1.8k · <a href="https://x.com/EccentrismArt/status/1976308351303811496">提示词 ↗</a></sub><br>Sora 2 生成的动画片段，黑发女孩先在蓝光舱室里走动，随后来到阳光森林。镜头何时切换由提示词里的时间码决定，提示词放在评论区。</td><td width="50%" valign="top"><a href="https://x.com/Diesol/status/1976937649311998203"><img src="https://pbs.twimg.com/amplify_video_thumb/1976937044263026696/img/peVCNcb6fpj2ygFC?format=webp&amp;name=small" alt="冰封世界里的求生短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=diesol-998203&amp;lang=zh">冰封世界里的求生短片</a></b><br><sub>Sora 2 · @Diesol · 🔖 1.3k</sub><br>近三分钟的冷色调短片：暴风雪里的街道、车里的侧脸、亮着红灯的旧收音机，讲一个寒冬求生的故事。作者用 Sora 2 Pro 纯文字生成全部画面，再自己剪辑执导。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Framer_X/status/1975945198992802022"><img src="https://pbs.twimg.com/amplify_video_thumb/1975939090555052032/img/Y5WKBChQqHcN_Ed9?format=webp&amp;name=small" alt="一张拼贴图生成多镜头卡通" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=framer_x-802022&amp;lang=zh">一张拼贴图生成多镜头卡通</a></b><br><sub>Sora 2 · @Framer_X · 🔖 1.3k · <a href="https://x.com/Framer_X/status/1975945204679995536">提示词 ↗</a></sub><br>把角色和场景拼进一张参考图，Sora 2 就能展开成多镜头卡通段落，画面下方标着每个时间段的镜头描述。帖子串里附了 10 个例子和提示词。</td><td width="50%" valign="top"><a href="https://www.reddit.com/r/SoraAi/comments/1qv356h/im_attempting_to_make_a_full_length_sora_2d/"><img src="https://external-preview.redd.it/aWMzbjU4ZG05Y2hnMZYlCRyC-Cte6CAYtpkVKApRs1k0AR_uDCaSe-KVgmV0.png?format=pjpg&amp;auto=webp&amp;s=f1e1b806a0a675b663ef375615a625716bd82fbc" alt="老派手绘风沙漠奇幻故事开篇" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=winnerthemax-1qv356h&amp;lang=zh">老派手绘风沙漠奇幻故事开篇</a></b><br><sub>Sora 2 · u/WinnerThemax · ♥ 140</sub><br>一部计划中的 2D 动画的前半分钟：裹头巾的男子在沙漠小城里跪地摆弄一块刻着螺旋纹的大圆盘，接着出现发光的法阵。作者用 Sora 制作，把每段结尾截图当作下一段的开头接着生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://www.bilibili.com/video/BV1mFsPzKEWU/"><img src="https://i0.hdslb.com/bfs/archive/1a4acbaf1a78f8f0cd9794c9f3e44afab7befc27.jpg@640w.webp" alt="像手机随拍的校园怪梦" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1mfspzkewu&amp;lang=zh">像手机随拍的校园怪梦</a></b><br><sub>Sora · @史蒂芬怪 · 🔖 9.9k</sub><br>作者用 Sora 重现一场离奇的梦，这是系列第二篇：教室、夜里的操场、摊开的卷子，全是竖屏手机随手拍的质感。</td><td width="50%" valign="top"><p align="center"><a href="https://www.bilibili.com/video/BV1z84mzHE9z/"><img src="https://i0.hdslb.com/bfs/archive/d7f135864b0306e77bd785870d1bf44220b792bf.jpg@640w.webp" alt="手机视角的城中村怪事恐怖短片" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1z84mzhe9z&amp;lang=zh">手机视角的城中村怪事恐怖短片</a></b><br><sub>Sora 2 · @渣佬晔 · 🔖 2.4k</sub><br>竖屏恐怖短片，串起城中村日常里的种种怪事，画面像路人随手拍下的视频。用 Sora 2 生成，是作者第二个 AI 恐怖短片尝试。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/SoraAi/comments/1sw7xtt/goodnight_sweet_content_violation/"><img src="https://external-preview.redd.it/a3E0cHpjbHpnanhnMfR_XUU17nBuoxMJ3-9TXaizaClzLcQs7QJe7nDytjs_.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=c71f9bc06d2d1fba9c144a1f3ab1d186b990aa52" alt="Sora 号沉没时，少女们仍在拉琴" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nu_idolz-1sw7xtt&amp;lang=zh">Sora 号沉没时，少女们仍在拉琴</a></b><br><sub>Sora 2 · u/Nu_Idolz · ♥ 339</sub><br>给 Sora 的泰坦尼克式告别：夜里“U.S.S. Sora”号沉入冰海，救生艇划远，几个动画少女仍在甲板上拉小提琴和大提琴。画面用 Sora 2 生成，配合 Nano Banana、Suno、ElevenLabs，再手动剪辑。</td><td width="50%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1s3apq7/farewell_sora_long_live_xerography/"><img src="https://external-preview.redd.it/NDdwM2sycm4wN3JnMeSNo-_rMlVFpHdvadB46q5-SSL6SVthZ6cYJkDZppUM.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=f32419ad25099382d8f2909c196ef8f2ecc53fa3" alt="复古手绘动画：档案室里的灰狼和公鹿" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ulfhelm-1s3apq7&amp;lang=zh">复古手绘动画：档案室里的灰狼和公鹿</a></b><br><sub>Sora 2 · u/ulfhelm · ♥ 286</sub><br>两排档案柜之间，灰狼摆弄着复印机和一份外泄的新剧本，随后和穿红衣的公鹿聊了起来。用 Sora 2 做出六十年代复印线稿手绘风，作为告别作发布：作者认为当时只有 Sora 能较好还原这种画风。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Framer_X/status/2032106929410261393"><img src="https://pbs.twimg.com/amplify_video_thumb/2032106845347983360/img/RjIUX5pqXm7u3Zd4?format=webp&amp;name=small" alt="古寺白须老人的双模型对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=framer_x-261393&amp;lang=zh">古寺白须老人的双模型对比</a></b><br><sub>Seedance 2.0 · @Framer_X · 🔖 440 · <a href="https://x.com/Framer_X/status/2032106948649500769">提示词 ↗</a></sub><br>同一条吉卜力风提示词的上下分屏对比：藤蔓缠绕的古寺前坐着一位白胡子老人。上面是 Seedance 2.0，下面是 Sora 2，构图和特写细节一眼就能比出来。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1aR2FBBEgJ/"><img src="https://i2.hdslb.com/bfs/archive/1b7214f9351286c59e601407934a7b5458cb87c8.jpg@640w.webp" alt="自创小说改编的都市恋爱动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1ar2fbbegj&amp;lang=zh">自创小说改编的都市恋爱动画</a></b><br><sub>Seedance · @梦核小白 · 🔖 3.4k</sub><br>作者花一个月把原创小说拍成动画：用优动漫和即梦出关键帧，交给即梦 3.0、Sora 2、Vidu Q2 生成，场景用 UE5 搭建，配音用 MiniMax。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/underwoodxie96/status/2020819034426708042"><img src="https://pbs.twimg.com/amplify_video_thumb/2020818466299858944/img/UzCORvhxBWQLyiB0?format=webp&amp;name=small" alt="宴会对峙短剧的双模型对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=underwoodxie96-708042&amp;lang=zh">宴会对峙短剧的双模型对比</a></b><br><sub>Seedance 2.0 · @underwoodxie96 · 🔖 126 · <a href="https://x.com/underwoodxie96/status/2020879669487411244">提示词 ↗</a></sub><br>同一提示词生成的宴会对峙戏：戴珠宝的年长女士和西装青年，左边是 Seedance 2.0，右边是 Sora 2。作者觉得 Seedance 分镜和节奏更好，Sora 自动配的音乐则让成片一下子更精致。</td><td width="50%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/1997700238828568730"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1997700182079574016/pu/img/3WgOmHUz5ujEFJiF?format=webp&amp;name=small" alt="八个模型同拍流星雨大逃亡" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-568730&amp;lang=zh">八个模型同拍流星雨大逃亡</a></b><br><sub>Veo 3.1 · @HBCoop_ · 🔖 322 · <a href="https://x.com/HBCoop_/status/1997700238828568730">提示词 ↗</a></sub><br>父女俩在郊区街道上狂奔，头顶流星划过。同一份分栏提示词分别跑 Veo 3.1、Sora 2 Pro、可灵 2.6、Ray3、Wan 2.5、Hailuo 2.3、LTX-2 Pro 和 Seedance Pro，各抽 4 次挑最好的，没声音的用 Mirelo 和 ElevenLabs 补音效。</td><td width="50%"></td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/Mho_23/status/2029612118664716753"><img src="https://pbs.twimg.com/amplify_video_thumb/2029611921498947584/img/a_5BY9htvZE5kh7Z?format=webp&amp;name=small" alt="AI 女生在卧室自拍口播" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mho_23-716753&amp;lang=zh">AI 女生在卧室自拍口播</a></b><br><sub>Sora 2 · @Mho_23 · 🔖 505</sub><br>一个很像真人的女生在房间里自拍口播，把耳机麦克风举在嘴边说话。作者让 Claude 参照 Sora 指南写提示词，用 Sora 2 Pro 生成，再用 Topaz 放大。</td><td width="50%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/emollick/status/2036609949577413085"><img src="https://pbs.twimg.com/amplify_video_thumb/2036609891717267456/img/Rx94gL8PmcUjmdh2?format=webp&amp;name=small" alt="人人头顶鸭子的摄政时代爱情剧" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=emollick-413085&amp;lang=zh">人人头顶鸭子的摄政时代爱情剧</a></b><br><sub>Sora · @emollick · 🔖 590 · <a href="https://x.com/emollick/status/2036609949577413085">提示词 ↗</a></sub><br>修剪整齐的花园里，一对摄政时代打扮的男女对视交谈，头上各顶一只戴小帽的鸭子，旁边羊驼在吹长笛。作者说这是自己最火的一条 Sora 视频，一句话提示词就贴在帖里。</td><td width="50%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1rips97/what_would_happen_if_you_put_a_cat_in_a/"><img src="https://external-preview.redd.it/ZmJhN2s1a3Q0bW1nMYkDZbiz2t277WNQ-kyGDxt0tHk42thIqnC3RVrbGp1q.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=50caf330d04828a6415c0156364b29fae336d761" alt="猫坐上复印机，印出一地小猫" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=minishou-1rips97&amp;lang=zh">猫坐上复印机，印出一地小猫</a></b><br><sub>Sora 2 · u/minishou · ♥ 650</sub><br>猫蹲在办公室复印机上，一只只复制猫不断涌到地上，拍得像随手录的手机视频。Sora 2 生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1ra357u/world_finals_speed_cat_petting_championship/"><img src="https://external-preview.redd.it/NG5vandtODl6b2tnMWsCIEomvh7Low4X7WVtDp--dzsds_vSkFo10Qo2L9e6.jpeg?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=ee95faebb295311662e68080bac7a39f8339f190" alt="一本正经的撸猫速度世界总决赛" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=budget_software5533-1ra357u&amp;lang=zh">一本正经的撸猫速度世界总决赛</a></b><br><sub>Sora 2 · u/Budget_Software5533 · ♥ 324</sub><br>座无虚席的场馆里，两名选手隔着挡板飞快撸猫，下方是实时比分和倒计时。Sora 2 做的体育直播恶搞。</td><td width="50%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1q0hllu/grandma_gets_fed_up_part_2/"><img src="https://external-preview.redd.it/MGFqMWt6bW5ra2FnMWf9xxIorFW58xtqxsYnyu-BdoECEZ0sMu0g8tSaxRuC.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=f9d3834902627b7a9a54d6f314f07a23443effd2" alt="暴脾气奶奶越狱记（续集）" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=trexmagic37-1q0hllu&amp;lang=zh">暴脾气奶奶越狱记（续集）</a></b><br><sub>Sora 2 · u/trexmagic37 · ♥ 143</sub><br>忍无可忍的奶奶和狱友说完话，溜出牢房，把狱警推下楼梯，刷开门禁，换上狱警的衣服脱身，最后出现在城市夜色里。这是系列第二部，作者用自己做的角色在 Sora 2 里分段生成再拼接。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1q2n903/oh_the_huge_manatee/"><img src="https://external-preview.redd.it/OHV4dTV5NmJ2MmJnMYJ2fF9UCgT_NUh9rudbdsAFSy8rN2c4g36MJm9TZKAo.png?format=pjpg&amp;auto=webp&amp;s=0ba69c765d3ddb351b660df8188003551d58075b" alt="黑白新闻片里的海牛飞艇失事" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=azdesign-1q2n903&amp;lang=zh">黑白新闻片里的海牛飞艇失事</a></b><br><sub>Sora 2 · u/azdesign · ♥ 124</sub><br>海牛造型的巨型飞艇在系留塔旁起火，穿旧式大衣的人群在下面张望，整段做成黑白老胶片。用 Sora 制作，配合帖子标题，把那句著名的飞艇空难解说玩成了英文谐音梗。</td><td width="50%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
