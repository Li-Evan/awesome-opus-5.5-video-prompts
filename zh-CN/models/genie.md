# Genie

[← 全部模型](../../README.zh-CN.md) · [English](../../models/genie.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=genie&lang=zh)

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

## 官方公开、可直接复制的提示词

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

## 社区案例（3）

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/levelsio/status/2017058034325901809"><img src="https://pbs.twimg.com/amplify_video_thumb/2017057646117818368/img/OPUuWkP3qzoBYZYd?format=webp&amp;name=small" alt="开着荷兰帆船游览17世纪新阿姆斯特丹" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=levelsio-901809&amp;lang=zh">开着荷兰帆船游览17世纪新阿姆斯特丹</a></b><br><sub>Genie 3 · @levelsio · 🔖 671</sub><br>一艘挂荷兰国旗的古帆船自由航行，岸边是木屋和风车，像一个能开着玩的 17 世纪新阿姆斯特丹。作者用 Nano Banana Pro 生成首帧，请别人在 Genie 3 里运行，声音是事后自己配的。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=emollick-334084&amp;lang=zh">一句话生成哥特城市再放出巨龙</a></b><br><sub>Genie 4 · @emollick · 🔖 356</sub><br>第一人称走在一座灰色石城里，街上有机器人和马匹，Genie 4 大约一分钟就按一句话生成出来。之后作者边逛边让它加上巨龙和一个友善的水獭角色。</td><td width="33%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=venturetwins-568324&amp;lang=zh">提灯探洞遇幽灵的可玩世界</a></b><br><sub>Genie 4 · @venturetwins · 🔖 646</sub><br>第三人称探索昏暗洞穴：提灯的冒险者先后撞见紫色光芒和幽灵身影，声音也由模型生成。这是作者用 Genie 4 早期体验版做的，开场提示词定下场景和角色，之后还能用提示词改变世界。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
