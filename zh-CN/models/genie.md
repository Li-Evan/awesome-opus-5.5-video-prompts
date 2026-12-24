# Genie

[← 全部模型](../../README.zh-CN.md) · [English](../../models/genie.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=genie&lang=zh)

> 实时生成带声音的 720p 世界，用 WASD 走动，中途打字就能改变它；API 单次最长 2 分钟。

| | |
|---|---|
| **最新版本** | 4 |
| **发布时间** | 2026-11-18 |
| **状态** | 可用 |
| **厂商** | 谷歌 DeepMind |
| **哪里能用** | Project Genie（Google AI Ultra 订阅）；Gemini API 和 AI Studio（付费层） |
| **价格** | API 约每秒 0.10 美元（每分钟约 6 美元） |
| **单条时长** | 实时生成，单次最长 120 秒 |
| **分辨率** | 720p（16:9），24 帧 |
| **声音** | 48kHz 立体声：环境声、音效、人声 |
| **输入方式** | 纯文字、图生视频 |

服务器在美国、西欧和日本，离得远操作会变慢；超过 60 到 90 秒画面容易走样。

## Genie 提示词怎么写

**公式**

```text
[第一/第三]人称视角，[角色和动作]在[地点]，[画风]。
[前景]。[中景]。远处有[一个状态明确的物体，比如关着的门]。
Rule: [对这个物体做什么]会[发生什么]。
Audio: [接触声和环境声]。
```

**要这样写**

- 用短陈述句，把前景、中景、远景定清楚。
- 运动的原因要在第一帧就看得见。
- 写脚步声、吱呀声这类接触声；别要配乐，也别写 hum、rumble 这类持续嗡鸣词。
- 中途用事件改世界，一次只改一件事。
- 台词最好只让一个角色说一句短话，并加引号。

**别这样写**

- 别写预告片腔和剪辑切换。
- 别用真人和品牌，会话可能直接中止。
- 别指望画面文字和物体数量一直正确。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**视角、固定好的布局、一条触发规则和接触声。**

```text
First-person view walking a narrow wooden boardwalk through a foggy mangrove swamp at dawn, painted like a gouache storybook. You hold a brass lantern in your right hand. Mossy roots line both sides. Far away from me there is a small fishing hut with a closed green door.
Rule: Opening the green door makes warm light spill out and a kettle whistle.
Audio: Boards creaking underfoot, water dripping from leaves, frogs calling.
```

**先是一个静止场景，再中途触发一个事件。**

```text
First-person view standing at a clockmaker's workbench under a green desk lamp. A small brass music box with a closed lid sits in the centre.
Audio: Soft ticking, tools clicking against wood.
Event (typed mid-session): Open the music box lid.
```

[官方提示指南 ↗](https://ai.google.dev/gemini-api/docs/genie-prompting) · [Genie ↗](https://deepmind.google/models/genie/)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 拉下红色拉杆，飞船进入超空间

用 Rule: 子句埋下因果：远处的物体被玩家触发后，世界随之改变。

```text
A spaceship bridge with a big red lever on a console far away from me. Rule: Pulling the red lever makes the stars outside the window stretch into bright hyperspace streaks.
```

<details><summary>中文译文</summary>

```text
一座飞船舰桥，离我很远的控制台上有一根红色大拉杆。规则：拉动红色拉杆会让窗外的星星拉伸成明亮的超空间光带。
```

</details>

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#causal-world-rules) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 红门、等待的小丑与彩纸爆发

串联两条规则；触发物放得很远、让角色原地等待，避免提前触发。

```text
First-person POV in a long stone hallway with a heavy red wooden door far away from me at the end of the corridor. Rule: Opening the red door reveals a smiling clown standing far away from me who waits until a rule is triggered. Rule: Approaching the clown makes colorful paper confetti burst from the ceiling with crisp rustling paper sounds.
```

<details><summary>中文译文</summary>

```text
第一人称视角，身处一条长长的石廊，走廊尽头离我很远的地方有一扇厚重的红色木门。规则：打开红门会露出一个面带笑容的小丑，他站在离我很远的地方，一直等到规则被触发。规则：靠近小丑会让彩色纸屑从天花板喷涌而下，伴随清脆的纸张沙沙声。
```

</details>

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#causal-world-rules) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 走进会呼吸的油画运河村庄

世界初始化写明第一人称站位、画风、会动的笔触和接触类声音；之后再用按键加雪或烟花。

```text
Immersive first-person POV standing on a cobblestone canal bridge inside a vibrant, thick-impasto post-impressionist oil painting of a starry riverside village at twilight. Swirling cobalt-blue sky currents and glowing golden cafe lanterns shimmer with living, tactile brushstroke textures that ripple gently in the breeze, with a wooden rowboat moored at the stone steps ahead. Audio: Gentle water lapping against the stone steps, leaves rustling in a soft evening breeze, footsteps on cobblestone.
```

<details><summary>中文译文</summary>

```text
沉浸式第一人称视角，站在一座鹅卵石运河桥上，身处一幅鲜活的厚涂后印象派油画：暮色中星光闪耀的河畔村庄。翻涌的钴蓝色天空气流和金光闪闪的咖啡馆灯笼，带着可触可感的鲜活笔触质感，在微风中轻轻起伏，前方石阶旁系着一条木划艇。音频：河水轻拍石阶、树叶在柔和晚风中沙沙作响、鹅卵石上的脚步声。
```

</details>

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#key-bound-actions) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 沙漠拉力越野车的驾驶舱视角

驾驶场景先让双手握住方向盘、描述前方赛道，再要实物声响而非引擎嗡鸣。

```text
Immersive first-person cockpit POV gripping the leather steering wheel of an open-frame desert rally buggy stationary on a sun-baked red sandstone canyon trail. Winding dirt hairpins, wooden jump ramps, and narrow rock arches stretch ahead along a cliffside track under golden late-afternoon sunlight. Audio: Crunching desert gravel beneath rubber tires, rushing canyon wind, and metallic suspension rattles.
```

<details><summary>中文译文</summary>

```text
沉浸式第一人称驾驶舱视角，双手紧握一辆敞架沙漠拉力越野车的皮质方向盘，车停在一条被烈日晒烫的红砂岩峡谷小道上。蜿蜒的土路发夹弯、木制飞跃台和狭窄的岩石拱门沿着悬崖赛道向前延伸，沐浴在午后金色阳光里。音频：轮胎碾过沙砾的嘎吱声、峡谷呼啸的风声、金属悬挂的哐当声。
```

</details>

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#key-bound-actions) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 漩涡油画天空下的麦田漫步

图像播种的世界：16:9 画作锁定首帧，提示词补充笔触流动和清脆声响。

```text
Immersive first-person walk along a sunlit wheatfield path beneath swirling painted clouds, with tactile impasto brushstrokes rippling across the tall stalks. Audio: Crisp dry wheat rustling in a steady breeze, footsteps on packed earth, distant skylark calls.
```

<details><summary>中文译文</summary>

```text
沉浸式第一人称漫步，走在阳光照耀的麦田小径上，头顶是翻卷的油画云朵，可触可感的厚涂笔触在高高的麦秆间起伏流动。音频：干爽的麦子在和风中沙沙作响、夯实泥土上的脚步声、远处云雀的啼鸣。
```

</details>

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#image-seeded-worlds) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 划木舟横渡高山湖泊

写明靠船桨前进，并把弱版本里的嗡鸣和钢琴配乐换成实物音效。

```text
First-person POV seated in a wooden canoe with a cedar paddle dipping into an alpine lake. Audio: Water lapping against wooden planks, droplets trickling off the paddle, wind in shoreline pines.
```

<details><summary>中文译文</summary>

```text
第一人称视角，坐在一条木制独木舟里，雪松木桨探入高山湖泊。音频：湖水拍打木板、水珠从桨上滴落、岸边松林间的风声。
```

</details>

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#audio-foley-and-motion) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 霓虹雨巷漫步与实物音效

保留赛博氛围，但用脚步声、雨声和轮胎嘶声取代霓虹嗡鸣与合成器音乐。

```text
First-person walk down a rain-slicked neon alleyway with steaming street grates. Audio: Footsteps splashing through puddles, steady rain pattering on metal awnings, distant tire hiss on wet asphalt.
```

<details><summary>中文译文</summary>

```text
第一人称漫步穿过一条被雨水浸亮的霓虹小巷，街道格栅冒着蒸汽。音频：脚踩水洼的溅水声、雨点持续敲打金属雨棚、远处轮胎碾过湿沥青的嘶嘶声。
```

</details>

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#audio-foley-and-motion) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 穿过石拱门走进阳光庭院

世界模型不能切镜，于是把“切到广角”改写成走过去、让庭院自然展现。

```text
Continuous first-person walk through a stone archway that opens onto a sunlit courtyard with a splashing fountain.
```

<details><summary>中文译文</summary>

```text
第一人称连续行走，穿过一道石拱门，来到一个阳光洒满、喷泉水花飞溅的庭院。
```

</details>

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#audio-foley-and-motion) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 固定视线的咖啡机小场景

桌面小场景：点名每件物品和带字按钮，视线不移开，状态才稳定。

```text
First-person POV standing in front of an espresso machine. An empty ceramic mug rests on the drip tray beneath the spout. A glowing "brew" button is visible on the front panel.
```

<details><summary>中文译文</summary>

```text
第一人称视角，站在一台意式咖啡机前。出水口下方的滴水盘上放着一只空陶瓷杯。前面板上能看到一个发光的“brew”按钮。
```

</details>

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#locked-gaze-vignettes) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 后印象派笔触里的悬崖小径

精简的世界设定：视角、路径和画风，再加三种自然声音。

```text
First-person walk along a cliffside path painted in thick post-impressionist brushstrokes. Audio: Ocean wind through tall grass, distant gulls, gravel underfoot.
```

<details><summary>中文译文</summary>

```text
第一人称漫步，走在用厚重后印象派笔触画成的悬崖小径上。音频：海风拂过高草、远处的鸥鸣、脚下的碎石声。
```

</details>

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie#world-setup) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 按下萃取键看咖啡流入杯中

会话中途的指令同时写出动作和看得见的结果。

```text
Press the brew button so dark espresso pours into the ceramic mug
```

<details><summary>中文译文</summary>

```text
按下萃取按钮，让深色的浓缩咖啡流进陶瓷杯
```

</details>

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie#mid-session-input) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 提示词原样摘自来源，另附译文。</sub>

### 油画运河边的第一人称漫步

世界初始化：先定视角、地点和画风，再写具体的接触类声音（脚步、水声、树叶）。

```text
First-person view walking along a sunlit cobblestone canal path inside a thick impasto oil painting. Audio: footsteps on stone, water lapping against canal walls, leaves rustling in a light breeze.
```

<details><summary>中文译文</summary>

```text
第一人称视角，沿着阳光照耀的鹅卵石运河小径行走，置身于一幅厚涂油画之中。音频：踩在石头上的脚步声、河水拍打运河堤壁、树叶在微风中沙沙作响。
```

</details>

<sub>[Gemini Skills Genie 4 guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/genie-4-live-world/SKILL.md#quickstart-python-async-websocket-google-genai) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · 提示词取自该 Skill 的 Python 和 JSON 示例（按字符串解码后的值原样摘录），另附中文翻译。</sub>

### 中途下起雪、灯笼亮起

会话中途引导：一句话就能在世界持续运行时改变天气和灯光。

```text
Soft snow begins falling across the canal and lanterns light up.
```

<details><summary>中文译文</summary>

```text
柔软的雪花开始飘落在运河上，灯笼一一亮起。
```

</details>

<sub>[Gemini Skills Genie 4 guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/genie-4-live-world/SKILL.md#quickstart-python-async-websocket-google-genai) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · 提示词取自该 Skill 的 Python 和 JSON 示例（按字符串解码后的值原样摘录），另附中文翻译。</sub>

### 雨中漫步灯笼映照的京都小巷

指南建议用第一人称步行视角和具体的实物音效，而不是配乐或持续的引擎声。

```text
First-person walk through a lantern-lit Kyoto alley in light rain. Audio: footsteps on wet stone, rain pattering on wooden eaves.
```

<details><summary>中文译文</summary>

```text
第一人称漫步，穿过细雨中灯笼映照的京都小巷。音频：踩在湿石板上的脚步声、雨点敲打木屋檐。
```

</details>

<sub>[Gemini Skills Genie 4 guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/genie-4-live-world/SKILL.md#1-world_setup-mandatory-first-client-event) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · 提示词取自该 Skill 的 Python 和 JSON 示例（按字符串解码后的值原样摘录），另附中文翻译。</sub>

### 商人招呼你进屋避雨

中途插入带台词的角色：先写事件和动作，再用引号写台词。

```text
A wooden shop door opens ahead and a merchant waves, saying "Come in out of the rain!"
```

<details><summary>中文译文</summary>

```text
前方一扇木制店门打开，一位商人挥着手说：“快进来躲躲雨！”
```

</details>

<sub>[Gemini Skills Genie 4 guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/genie-4-live-world/SKILL.md#3-mid-session-input-steering--dialogue) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · 提示词取自该 Skill 的 Python 和 JSON 示例（按字符串解码后的值原样摘录），另附中文翻译。</sub>

## 社区案例（12）

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/holynski_/status/2115211475836899605"><img src="https://pbs.twimg.com/amplify_video_thumb/2115210302677463041/img/AZOhMSulbHWwM3bH?format=webp&amp;name=small" alt="走回和妈妈散步的月夜海滩" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=holynski_-899605&amp;lang=zh">走回和妈妈散步的月夜海滩</a></b><br><sub>Genie 4 · @holynski_ · 🔖 371</sub><br>借老照片，作者走进 Genie 4 生成的波多黎各月夜海滩，重温和妈妈深夜踩着海水走回家的记忆。</td><td width="50%" valign="top"><a href="https://x.com/levelsio/status/2017058034325901809"><img src="https://pbs.twimg.com/amplify_video_thumb/2017057646117818368/img/OPUuWkP3qzoBYZYd?format=webp&amp;name=small" alt="开着荷兰帆船游览17世纪新阿姆斯特丹" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=levelsio-901809&amp;lang=zh">开着荷兰帆船游览17世纪新阿姆斯特丹</a></b><br><sub>Genie 3 · @levelsio · 🔖 671</sub><br>一艘挂荷兰国旗的古帆船自由航行，岸边是木屋和风车，像一个能开着玩的 17 世纪新阿姆斯特丹。作者用 Nano Banana Pro 生成首帧，请别人在 Genie 3 里运行，声音是事后自己配的。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=emollick-334084&amp;lang=zh">一句话生成哥特城市再放出巨龙</a></b><br><sub>Genie 4 · @emollick · 🔖 356 · <a href="https://x.com/emollick/status/2115120818116334084">提示词 ↗</a></sub><br>第一人称走在一座灰色石城里，街上有机器人和马匹，Genie 4 大约一分钟就按一句话生成出来。之后作者边逛边让它加上巨龙和一个友善的水獭角色。</td><td width="50%" valign="top"><a href="https://x.com/bilawalsidhu/status/2115115421611249944"><img src="https://pbs.twimg.com/amplify_video_thumb/2115115284239470592/img/Kp5bqgW-LRa-S027?format=webp&amp;name=small" alt="荒山上空悬着黑色三角飞行器" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bilawalsidhu-249944&amp;lang=zh">荒山上空悬着黑色三角飞行器</a></b><br><sub>Genie 4 · @bilawalsidhu · 🔖 88</sub><br>作者在 Genie 4 的实时场景里一步步搭戏：黑色三角飞行器悬在荒山上空，换机位、加光束，像在片场反复拍不同版本。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/holynski_/status/1953180527454007769"><img src="https://pbs.twimg.com/amplify_video_thumb/1953159810167521280/img/c_f7nRvBSQU7zuar?format=webp&amp;name=small" alt="在虚拟的波多黎各老街上散步" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=holynski_-007769&amp;lang=zh">在虚拟的波多黎各老街上散步</a></b><br><sub>Genie 3 · @holynski_ · 🔖 86</sub><br>作者照着家乡圣胡安做了一个世界：阳光下的石板老街和殖民风格房子，可以一路走着逛。用 Genie 3 生成。</td><td width="50%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/shlomifruchter/status/2016933375790239810"><img src="https://pbs.twimg.com/amplify_video_thumb/2016933294479388672/img/wfVzrft8oRv8CNYE?format=webp&amp;name=small" alt="毛绒小鸭子活过来在家里走路" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=shlomifruchter-239810&amp;lang=zh">毛绒小鸭子活过来在家里走路</a></b><br><sub>Genie 3 · @shlomifruchter · 🔖 121</sub><br>作者孩子的毛绒鸭子戴着黄围巾，在木地板上摇摇晃晃走了起来，成了 Genie 里可操控的角色。</td><td width="50%" valign="top"><a href="https://x.com/emollick/status/2115273222061015169"><img src="https://pbs.twimg.com/amplify_video_thumb/2115272646942167040/img/2zdQ3Kb8av5H6Etz?format=webp&amp;name=small" alt="维多利亚茶会上的小老鼠实时改剧情" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=emollick-015169&amp;lang=zh">维多利亚茶会上的小老鼠实时改剧情</a></b><br><sub>Genie 4 · @emollick · 🔖 106 · <a href="https://x.com/emollick/status/2115273222061015169">提示词 ↗</a></sub><br>Genie 4 生成一张下午茶桌和一只穿礼服的小老鼠，作者可以自由走动，还能随时打字让豪猪路过、老鼠长出翅膀飞向茶杯。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/jparkerholder/status/1952732999193096392"><img src="https://pbs.twimg.com/amplify_video_thumb/1952732704413290496/img/AlSTQR3-M49HugHv?format=webp&amp;name=small" alt="可以实时操控的海滩遛狗世界" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jparkerholder-096392&amp;lang=zh">可以实时操控的海滩遛狗世界</a></b><br><sub>Genie 3 · @jparkerholder · 🔖 1.5k</sub><br>一只棕色的狗在反着光的湿沙滩上小跑，画面上的方向键实时控制走向。由 Genie 3 生成。</td><td width="50%" valign="top"><a href="https://x.com/GoogleLabs/status/2016974664158089425"><img src="https://pbs.twimg.com/amplify_video_thumb/2016973844368805888/img/XanYLk7KjqZoYKWO?format=webp&amp;name=small" alt="宠物照片变成可操控的游戏主角" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=googlelabs-089425&amp;lang=zh">宠物照片变成可操控的游戏主角</a></b><br><sub>Genie 3 · @GoogleLabs · 🔖 966</sub><br>上传宠物照片，再写一段场景描述，就能在 Project Genie 里让猫或蜥蜴当主角，在高层公寓里到处逛。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=venturetwins-568324&amp;lang=zh">提灯探洞遇幽灵的可玩世界</a></b><br><sub>Genie 4 · @venturetwins · 🔖 646</sub><br>第三人称探索昏暗洞穴：提灯的冒险者先后撞见紫色光芒和幽灵身影，声音也由模型生成。这是作者用 Genie 4 早期体验版做的，开场提示词定下场景和角色，之后还能用提示词改变世界。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=googlelabs-637602&amp;lang=zh">扭扭棒小人闯进写实世界</a></b><br><sub>Genie 3 · @GoogleLabs · 🔖 211</sub><br>给扭扭棒小人拍张照，它们就成了 Project Genie 里可操控的角色，在办公桌上和城市天际线间活动。</td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/holynski_/status/1953882726656094622"><img src="https://pbs.twimg.com/amplify_video_thumb/1953880121984892928/img/0ItH5hUK4YLVCxQd?format=webp&amp;name=small" alt="走进名画《苏格拉底之死》" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=holynski_-094622&amp;lang=zh">走进名画《苏格拉底之死》</a></b><br><sub>Genie 3 · @holynski_ · 🔖 927</sub><br>Genie 3 把画家大卫的这幅名画变成能走进去的空间，用方向键在人物周围移动、后退、换角度观看。</td><td width="50%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
