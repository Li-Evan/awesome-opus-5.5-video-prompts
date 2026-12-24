# Odyssey-3

[← 全部模型](../../README.zh-CN.md) · [English](../../models/odyssey.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=odyssey&lang=zh)

> Odyssey 的实时世界模型。用文字描述场景，用键盘和鼠标在里面移动，运行中还能打字改变剧情。

| | |
|---|---|
| **最新版本** | 3 |
| **发布时间** | 2026-10-08 |
| **状态** | 预览 |
| **厂商** | Odyssey |
| **哪里能用** | 网页研究预览版；另有 API |
| **价格** | 网页预览版免费 |
| **单条时长** | 实时生成；API 单次最长 150 秒 |
| **分辨率** | 832×480；Pro 版 1280×720 |
| **声音** | — |
| **输入方式** | 纯文字、图生视频 |

有 Odyssey-3、Pro、Flash 三个版本。所附技巧原本是给 Odyssey-2 Pro 写的。

## Odyssey-3 提示词怎么写

**公式**

```text
[环境]里，[主体][动作或状态]。[风格]。[机位和运镜]，[景别]，[镜头焦段]。[光线]。
```

**要这样写**

- 开场写主体、动作、环境，再加风格、镜头和光线。
- 中途加指令写状态（如 is wearing glasses），别写一次性动作。

**别这样写**

- 中途写 puts on glasses 这类动作词，画面可能反复循环这个动作。

[官方提示指南 ↗](https://documentation.api.odyssey.systems/interaction-tips) · [Odyssey-3 ↗](https://odyssey.systems/meet-odyssey-3)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 睡猫脚本：定时唤醒

离线模拟任务的脚本：先给起始提示词，再按时间插入交互提示词，让画面中途发生变化。

```text
prompt: "A cat sleeping on a couch"
portrait: true
duration: 10s

interactions:
  - time: 3s
    prompt: "The cat wakes up and looks around"
  - time: 6s
    prompt: "The cat stretches and yawns"
```

<details><summary>中文译文</summary>

```text
prompt: "一只猫睡在沙发上"
portrait: true
duration: 10s

interactions:
  - time: 3s
    prompt: "猫醒来，四处张望"
  - time: 6s
    prompt: "猫伸懒腰、打哈欠"
```

</details>

<sub>[Odyssey Python client examples](https://github.com/odysseyml/odyssey-python-client-example/blob/0236dd738551f1fa584b9092fe019e74c38ed313/simulate/main.py#L515) · [MIT](https://github.com/odysseyml/odyssey-python-client-example/blob/0236dd738551f1fa584b9092fe019e74c38ed313/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 定时加动作的机器人舞蹈脚本

脚本的图生视频版：一张输入图、起始动作，加两个定时动作。

```text
image: ./robot.jpg
prompt: "Robot starts dancing"
portrait: false
duration: 10s
output: robot_dance.mp4

interactions:
  - time: 3s
    prompt: "Robot does a spin move"
  - time: 6s
    prompt: "Robot strikes a dramatic pose"
```

<details><summary>中文译文</summary>

```text
image: ./robot.jpg
prompt: "机器人开始跳舞"
portrait: false
duration: 10s
output: robot_dance.mp4

interactions:
  - time: 3s
    prompt: "机器人做一个旋转动作"
  - time: 6s
    prompt: "机器人摆出一个夸张的姿势"
```

</details>

<sub>[Odyssey Python client examples](https://github.com/odysseyml/odyssey-python-client-example/blob/0236dd738551f1fa584b9092fe019e74c38ed313/headless/main.py#L331) · [MIT](https://github.com/odysseyml/odyssey-python-client-example/blob/0236dd738551f1fa584b9092fe019e74c38ed313/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（6）

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/odysseyml/status/2111589148146749616"><img src="https://pbs.twimg.com/amplify_video_thumb/2111589052428500992/img/CH3YgAYosD6Iyh_Y?format=webp&amp;name=small" alt="果蝇大脑在虚构海港里自己飞" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=odysseyml-749616&amp;lang=zh">果蝇大脑在虚构海港里自己飞</a></b><br><sub>Odyssey-3 · @odysseyml · 🔖 6.9k</sub><br>Odyssey 把果蝇大脑接进 Odyssey-3 世界模型，让它在生成出来的场景里自己飞。这段飞过阳光下停满船只的港湾，角落小窗显示那只果蝇。</td><td width="50%" valign="top"><a href="https://x.com/odysseyml/status/2108238380509323436"><img src="https://pbs.twimg.com/amplify_video_thumb/2108238087646248960/img/HATBq77ObTurHJJX?format=webp&amp;name=small" alt="用键盘实时玩转日常场景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=odysseyml-323436&amp;lang=zh">用键盘实时玩转日常场景</a></b><br><sub>Odyssey-3 · @odysseyml · 🔖 144</sub><br>过马路的幼童、第一视角擀面的双手、拉开的车门、站在嵌地蹦床上的孩子，画面都跟着屏幕上显示的按键实时变化。Odyssey 称这类可交互场景由 Odyssey-3 根据提示词即时生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/odysseyml/status/2115558130302267799"><img src="https://pbs.twimg.com/amplify_video_thumb/2115534074559565824/img/GrMZueDujXJ-224L?format=webp&amp;name=small" alt="实时操控兔子、狗狗，还能潜水看鲨鱼" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=odysseyml-267799&amp;lang=zh">实时操控兔子、狗狗，还能潜水看鲨鱼</a></b><br><sub>Odyssey-3 · @odysseyml · 🔖 88</sub><br>一段长演示里，屏幕上的按键操控着生成场景：人行道上的幼童、打开的车门、潜水笼里看到的鲨鱼、公园里的兔子、钻进树洞的带条纹小动物，还有热闹沙滩上的狗。官方用它展示 Odyssey-3 在物理准确度上的提升。</td><td width="50%" valign="top"><a href="https://x.com/odysseyml/status/2108238382157767163"><img src="https://pbs.twimg.com/amplify_video_thumb/2108231202343899136/img/Z-mP3Hl-kdZe-nPz?format=webp&amp;name=small" alt="AI智能体在生成世界里做任务" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=odysseyml-767163&amp;lang=zh">AI智能体在生成世界里做任务</a></b><br><sub>Odyssey-3 · @odysseyml · 🔖 39</sub><br>画面上写明任务目标：拿起绿色方块、把盒子推进蓝色方框、把蓝球放进黄碗、游向绿色圆环、从两个锥桶中间走过。智能体自己按键去完成，场景由 Odyssey-3 随着它的动作实时生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/cfryant/status/2108718750534963548"><img src="https://pbs.twimg.com/amplify_video_thumb/2108718267296624640/img/dz4lyImpYTjbJEII?format=webp&amp;name=small" alt="世界模型里翻不完的90年代旧物抽屉" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cfryant-963548&amp;lang=zh">世界模型里翻不完的90年代旧物抽屉</a></b><br><sub>Odyssey-3 · @cfryant · 🔖 14 · <a href="https://x.com/cfryant/status/2108718750534963548">提示词 ↗</a></sub><br>用键盘操控的 Odyssey-3 第一人称实时画面：木抽屉一个接一个拉开，塞满缠成团的线缆、游戏卡带和老掌机。设定是玩家化身一只没有身体的巨手，没完没了地翻找。</td><td width="50%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/odysseyml/status/2108238388327592009"><img src="https://pbs.twimg.com/amplify_video_thumb/2108235797094940674/img/VczZfZMOXvYWNDyN?format=webp&amp;name=small" alt="实时操控考拉、小飞龙和河狸" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=odysseyml-592009&amp;lang=zh">实时操控考拉、小飞龙和河狸</a></b><br><sub>Odyssey-3 · @odysseyml · 🔖 21</sub><br>用键盘操控一个个生成场景：在石头水池里蹚水的考拉、街头的红色敞篷车、喷泉广场上的黄色大玩偶、木台上的青绿色小飞龙、薄雾湖边的河狸，全由 Odyssey-3 实时生成。</td><td width="50%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
