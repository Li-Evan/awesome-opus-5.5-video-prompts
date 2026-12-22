# Sora（Sora）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/sora.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=sora&lang=zh)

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
| **输入方式** | 纯文字, 图生视频, 视频输入与编辑 |

以前生成的内容可到 sora.chatgpt.com/sunset 导出，之后会被删除。Sora 2 提示词指南用在别的模型上仍有参考价值。

[官方提示指南 ↗](https://developers.openai.com/cookbook/examples/sora/sora2_prompting_guide) · [Sora ↗](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation)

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

## 社区案例（8）

### 🎬 叙事短片与电影感

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/EccentrismArt/status/1976308338230165942"><img src="https://pbs.twimg.com/amplify_video_thumb/1976308088945901572/img/qC4vlOaxEK0wl6dT.jpg" alt="动画少女从科幻舱室走到阳光森林" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=eccentrismart-165942&amp;lang=zh">动画少女从科幻舱室走到阳光森林</a></b><br><sub>Sora 2 · @EccentrismArt · 🔖 1.8k</sub><br>Sora 2 生成的动画片段，黑发女孩先在蓝光舱室里走动，随后来到阳光森林。镜头何时切换由提示词里的时间码决定，提示词放在评论区。</td><td width="33%" valign="top"><a href="https://x.com/Framer_X/status/1975945198992802022"><img src="https://pbs.twimg.com/amplify_video_thumb/1975939090555052032/img/Y5WKBChQqHcN_Ed9.jpg" alt="一张拼贴图生成多镜头卡通" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=framer_x-802022&amp;lang=zh">一张拼贴图生成多镜头卡通</a></b><br><sub>Sora 2 · @Framer_X · 🔖 1.3k</sub><br>把角色和场景拼进一张参考图，Sora 2 就能展开成多镜头卡通段落，画面下方标着每个时间段的镜头描述。帖子串里附了 10 个例子和提示词。</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/SoraAi/comments/1sw7xtt/goodnight_sweet_content_violation/"><img src="https://external-preview.redd.it/a3E0cHpjbHpnanhnMfR_XUU17nBuoxMJ3-9TXaizaClzLcQs7QJe7nDytjs_.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=c71f9bc06d2d1fba9c144a1f3ab1d186b990aa52" alt="Sora 号沉没时，少女们仍在拉琴" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nu_idolz-1sw7xtt&amp;lang=zh">Sora 号沉没时，少女们仍在拉琴</a></b><br><sub>Sora 2 · u/Nu_Idolz · ♥ 339</sub><br>给 Sora 的泰坦尼克式告别：夜里“U.S.S. Sora”号沉入冰海，救生艇划远，几个动画少女仍在甲板上拉小提琴和大提琴。画面用 Sora 2 生成，配合 Nano Banana、Suno、ElevenLabs，再手动剪辑。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1s3apq7/farewell_sora_long_live_xerography/"><img src="https://external-preview.redd.it/NDdwM2sycm4wN3JnMeSNo-_rMlVFpHdvadB46q5-SSL6SVthZ6cYJkDZppUM.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=f32419ad25099382d8f2909c196ef8f2ecc53fa3" alt="复古手绘动画：档案室里的灰狼和公鹿" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ulfhelm-1s3apq7&amp;lang=zh">复古手绘动画：档案室里的灰狼和公鹿</a></b><br><sub>Sora 2 · u/ulfhelm · ♥ 286</sub><br>两排档案柜之间，灰狼摆弄着复印机和一份外泄的新剧本，随后和穿红衣的公鹿聊了起来。用 Sora 2 做出六十年代复印线稿手绘风，作为告别作发布：作者认为当时只有 Sora 能较好还原这种画风。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/Mho_23/status/2029612118664716753"><img src="https://pbs.twimg.com/amplify_video_thumb/2029611921498947584/img/a_5BY9htvZE5kh7Z.jpg" alt="AI 女生在卧室自拍口播" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mho_23-716753&amp;lang=zh">AI 女生在卧室自拍口播</a></b><br><sub>Sora 2 · @Mho_23 · 🔖 505</sub><br>一个很像真人的女生在房间里自拍口播，把耳机麦克风举在嘴边说话。作者让 Claude 参照 Sora 指南写提示词，用 Sora 2 Pro 生成，再用 Topaz 放大。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1rips97/what_would_happen_if_you_put_a_cat_in_a/"><img src="https://external-preview.redd.it/ZmJhN2s1a3Q0bW1nMYkDZbiz2t277WNQ-kyGDxt0tHk42thIqnC3RVrbGp1q.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=50caf330d04828a6415c0156364b29fae336d761" alt="猫坐上复印机，印出一地小猫" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=minishou-1rips97&amp;lang=zh">猫坐上复印机，印出一地小猫</a></b><br><sub>Sora 2 · u/minishou · ♥ 650</sub><br>猫蹲在办公室复印机上，一只只复制猫不断涌到地上，拍得像随手录的手机视频。Sora 2 生成。</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1ra357u/world_finals_speed_cat_petting_championship/"><img src="https://external-preview.redd.it/NG5vandtODl6b2tnMWsCIEomvh7Low4X7WVtDp--dzsds_vSkFo10Qo2L9e6.jpeg?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=ee95faebb295311662e68080bac7a39f8339f190" alt="一本正经的撸猫速度世界总决赛" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=budget_software5533-1ra357u&amp;lang=zh">一本正经的撸猫速度世界总决赛</a></b><br><sub>Sora 2 · u/Budget_Software5533 · ♥ 324</sub><br>座无虚席的场馆里，两名选手隔着挡板飞快撸猫，下方是实时比分和倒计时。Sora 2 做的体育直播恶搞。</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1q0hllu/grandma_gets_fed_up_part_2/"><img src="https://external-preview.redd.it/MGFqMWt6bW5ra2FnMWf9xxIorFW58xtqxsYnyu-BdoECEZ0sMu0g8tSaxRuC.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=f9d3834902627b7a9a54d6f314f07a23443effd2" alt="暴脾气奶奶越狱记（续集）" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=trexmagic37-1q0hllu&amp;lang=zh">暴脾气奶奶越狱记（续集）</a></b><br><sub>Sora 2 · u/trexmagic37 · ♥ 143</sub><br>忍无可忍的奶奶和狱友说完话，溜出牢房，把狱警推下楼梯，刷开门禁，换上狱警的衣服脱身，最后出现在城市夜色里。这是系列第二部，作者用自己做的角色在 Sora 2 里分段生成再拼接。</td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
