# Atlas

[← 全部模型](../../README.zh-CN.md) · [English](../../models/atlas.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=atlas&lang=zh)

> World Labs 的世界模型：从你的图片出发，按你设定的机位路径生成新视角、视频和 3D。文字只描述场景，运镜在工具里设。

| | |
|---|---|
| **最新版本** | Atlas |
| **发布时间** | 2026-11-12 |
| **状态** | 可用 |
| **厂商** | World Labs |
| **哪里能用** | Atlas 网页版和开发者 API |
| **价格** | 按积分计费（1 美元 = 1000 积分）；Frameboy 实时漫游一次最长 1 分钟，0.5 美元 |
| **单条时长** | 单条视频最长 1 分钟 |
| **分辨率** | API 出 720p 级尺寸；官方称最高 1440p |
| **声音** | 无声 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

2026 年 12 月 21 日公布的 Martel 能从一张图生成可保存的 3D 世界，目前只是研究发布。

## Atlas 提示词怎么写

**公式**

```text
[地点]，[时间和光线]，[材质和物件]，[画面风格]。
（镜头路径：在 Atlas 网页里摆机位，或在 API 里传 targetCameras。）
```

**要这样写**

- 只写场景里有什么、长什么样。
- 给清晰、互相有重叠、曝光一致的多角度照片。
- 整段视频一次请求生成，一帧一个机位，别分批。
- 镜头路径走空旷处，别离已有视角太远。
- 记下返回的 promptUsed，关掉提示词增强后复用，风格更稳定。

**别这样写**

- 别写“绕着人转”这类运镜指令。
- 别写“加一辆车”这类修改要求，改局部用蒙版编辑。
- 别把人群或走动的人当主角。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**只描述场景，运镜另外设置。**

```text
A narrow stone alley in an old hill town just after rain, warm lamps in the doorways, a blue evening sky, weathered ochre walls, realistic photograph.
```

[官方提示指南 ↗](https://docs.atlas.worldlabs.ai/atlas-generate) · [Atlas ↗](https://www.worldlabs.ai/blog/atlas)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 走进照片里的房间并绕桌一圈

一张照片做穿越镜头：说清怎么进场、绕什么转。

```text
Make a video that moves into the room in this photo and circles the table.
```

<details><summary>中文译文</summary>

```text
做一段视频：镜头走进这张照片里的房间，并绕桌子环绕。
```

</details>

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/README.md) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · 版权归 World Labs Technologies, Inc.（Apache-2.0）；需求原样摘自 README 和 atlas-flythrough 的评测用例，另附中文翻译。</sub>

### 书店里的 8 秒环绕

写明时长和“一圈”，环绕的幅度就定下来了。

```text
Make an 8-second video that goes into the room in evals/files/bookshop.jpg and circles the display table once.
```

<details><summary>中文译文</summary>

```text
做一段 8 秒视频：走进 evals/files/bookshop.jpg 里的房间，绕陈列桌转一圈。
```

</details>

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/skills/atlas-flythrough/evals/evals.json) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · 版权归 World Labs Technologies, Inc.（Apache-2.0）；需求原样摘自 README 和 atlas-flythrough 的评测用例，另附中文翻译。</sub>

### 书店自由穿越飞行

开放式需求：技能先把房间补全，再挑一条结束在新视角的路线。

```text
Make a flythrough video of the room in evals/files/bookshop.jpg.
```

<details><summary>中文译文</summary>

```text
给 evals/files/bookshop.jpg 里的房间做一段穿越飞行视频。
```

</details>

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/skills/atlas-flythrough/evals/evals.json) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · 版权归 World Labs Technologies, Inc.（Apache-2.0）；需求原样摘自 README 和 atlas-flythrough 的评测用例，另附中文翻译。</sub>

### 4 秒推近并略微右转

说清方向、时长和“不用确认”，一次拿到短推镜。

```text
From evals/files/bookshop.jpg, make a 4-second push toward the display table with a slight turn to the right. Don't check in with me, just deliver the video.
```

<details><summary>中文译文</summary>

```text
以 evals/files/bookshop.jpg 为起点，做一段 4 秒的推镜，朝陈列桌推近并略微右转。不用跟我确认，直接把视频交给我。
```

</details>

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/skills/atlas-flythrough/evals/evals.json) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · 版权归 World Labs Technologies, Inc.（Apache-2.0）；需求原样摘自 README 和 atlas-flythrough 的评测用例，另附中文翻译。</sub>

### 绕桌飞到反向视角

测试用例说明：要求反向视角，就逼着工具先建出整个房间，而不只是看得见的一面。

```text
Make a flythrough from `room.jpg` around the table to the reverse view.
```

<details><summary>中文译文</summary>

```text
从 `room.jpg` 出发做一段穿越飞行，绕过桌子飞到反向视角。
```

</details>

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/tests/scenarios.md?plain=1#L13) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · 版权归 World Labs Technologies, Inc.（Apache-2.0）；需求原样摘自 README 和 atlas-flythrough 的评测用例，另附中文翻译。</sub>

### 先建泼溅模型，再绕桌拍摄

一次请求同时要三维重建和环绕视频，让两者复用同一组视角。

```text
Make splats from `room.jpg`, then a video orbiting the table.
```

<details><summary>中文译文</summary>

```text
用 `room.jpg` 生成 3D 高斯泼溅模型，再做一段环绕桌子的视频。
```

</details>

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/tests/scenarios.md?plain=1#L24) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · 版权归 World Labs Technologies, Inc.（Apache-2.0）；需求原样摘自 README 和 atlas-flythrough 的评测用例，另附中文翻译。</sub>

## 社区案例（8）

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/theworldlabs/status/2094839764335902927"><img src="https://pbs.twimg.com/amplify_video_thumb/2094838566400753664/img/mrwhsWaIhXSTV4Ml?format=webp&amp;name=small" alt="草莓砸进牛奶的子弹时间环绕" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=theworldlabs-902927&amp;lang=zh">草莓砸进牛奶的子弹时间环绕</a></b><br><sub>Atlas · @theworldlabs · 🔖 290</sub><br>草莓落进一碗牛奶，飞溅的瞬间定格住，视角绕着它转。World Labs 称只靠几台普通相机，Atlas 就补出了这些新角度。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/smallfly/status/2114837539542483433"><img src="https://pbs.twimg.com/amplify_video_thumb/2114837143868555264/img/OS6Az8F4Li4O2whg?format=webp&amp;name=small" alt="显示器变成通往异世界走廊的窗口" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=smallfly-483433&amp;lang=zh">显示器变成通往异世界走廊的窗口</a></b><br><sub>Atlas · @smallfly · 🔖 241</sub><br>镜头绕着办公桌上的显示器移动，屏幕像一扇带蓝色光边的传送门，通向它背后那条走廊的另一个版本。作者用 World Labs 的 Atlas 和 Marble 2 改造自己扫描的走廊，再以高斯泼溅实时渲染。</td><td width="33%" valign="top"><a href="https://x.com/theworldlabs/status/2094839761290866969"><img src="https://pbs.twimg.com/amplify_video_thumb/2094830673563619328/img/IxKcaB6X77F6adxE?format=webp&amp;name=small" alt="手工画运镜路线串起七张参考图" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=theworldlabs-866969&amp;lang=zh">手工画运镜路线串起七张参考图</a></b><br><sub>Atlas · @theworldlabs · 🔖 201</sub><br>团队手工画好镜头路线，让 Atlas 根据七张参考图生成一分钟 1440p 视频，依次飞过村庄水井、科幻控制室和巨大的树洞。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=theworldlabs-684577&amp;lang=zh">一张图走进藤蔓覆盖的钢架街区</a></b><br><sub>Atlas · @theworldlabs · 🔖 118</sub><br>镜头在藤蔓和钢架间穿行，整个场景由一张图经 Atlas viewfinder 向外扩展而成，还能导出高斯泼溅和碰撞网格，放进浏览器里走动。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=theworldlabs-740747&amp;lang=zh">一张图扩成能飞着逛的大场景</a></b><br><sub>Atlas · @theworldlabs · 🔖 231</sub><br>官方演示全流程：Atlas 从一张图扩出大型 3D 空间，在点云里画好路线，再沿着路线生成飞行镜头。</td><td width="33%" valign="top"><a href="https://x.com/smallfly/status/2117805436246032583"><img src="https://pbs.twimg.com/amplify_video_thumb/2117804885789782017/img/Pj5ccn0-p_388NZO?format=webp&amp;name=small" alt="办公室走廊变身老旧生物实验室" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=smallfly-032583&amp;lang=zh">办公室走廊变身老旧生物实验室</a></b><br><sub>Atlas · @smallfly · 🔖 52</sub><br>还是那套把显示器当窗口的装置，办公室走廊变成了一座破旧的生物技术研究所，墙体位置仍和现实对得上。作者拿现有的走廊扫描，用自己开发的工具 Ailleurs（基于 World Labs 的 Atlas 和 Marble 2）生成。</td><td width="33%" valign="top"><a href="https://x.com/smallfly/status/2114005935999864855"><img src="https://pbs.twimg.com/amplify_video_thumb/2114005415193178112/img/t7TE-028TwKqsiFw?format=webp&amp;name=small" alt="真实走廊里打开一扇发光传送门" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=smallfly-864855&amp;lang=zh">真实走廊里打开一扇发光传送门</a></b><br><sub>Atlas · @smallfly · 🔖 12</sub><br>自家走廊的画面里亮起一圈蓝光，圈里是走廊的另一个版本。场景用 World Labs 的模型生成，再在 Vitre 里和实地对齐。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/smallfly/status/2118433214247162117"><img src="https://pbs.twimg.com/amplify_video_thumb/2118432950450561024/img/b8l64L841UcPapnC?format=webp&amp;name=small" alt="真实走廊被改造成彩色新版本" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=smallfly-162117&amp;lang=zh">真实走廊被改造成彩色新版本</a></b><br><sub>Atlas · @smallfly · 🔖 10</sub><br>作者先把自家走廊扫描成高斯泼溅模型，再用自己开发的工具调用 Atlas，生成配色鲜艳的翻新版，尺寸和位置都和实地对得上。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
