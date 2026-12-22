# Claude Fable（Claude Fable）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/claude-fable.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-fable&lang=zh)

> 价格是 Opus 5.6 的两倍。官方建议用在难度大、耗时长的任务上，或者 Opus 5.6 调高思考强度后还是不够好的时候。

| | |
|---|---|
| **最新版本** | 5.2 |
| **发布时间** | 2026-11-09 |
| **状态** | 可用 |
| **厂商** | Anthropic |
| **哪里能用** | Max、Ultra、Team 高级席位和 Enterprise；Pro 需另购用量额度；API claude-fable-5-2 |
| **价格** | API 每百万 token：输入 $8，输出 $40 |

在官方公布的 BenchCAD 2.1 测试（用 CAD 代码还原 3D）中，Opus 5.6 得 91.4%，Fable 5.2 得 83.5%。

## Claude Fable 提示词怎么写

**公式**

```text
<目标>[这条视频要达到什么效果、为什么]</目标>
<交付>[时长] 秒、[尺寸]、[帧率] fps，用 [Blender / Three.js / Remotion] 制作；给 MP4 和源文件。</交付>
<参考>[想要的画面效果图，有就附上]</参考>
<分镜>
0-[a] 秒：[…]
[a]-[结尾] 秒：[…]
</分镜>
<画面文字>"[原文]"</画面文字>
<流程>先列计划，再一个场景一个场景地做。每段渲一张静帧和参考图对比。所有场景做完后，说明哪些没能做到。</流程>
```

**要这样写**

- 新做 3D 场景用 high（API 默认）；质量撑得住时再降到 medium。
- 附上想要的画面参考图；有早期测试者特别提到，它照着视觉参考复刻得很好。
- 长任务要明说：全部做完再回复，否则它可能停下来只列出还剩什么。
- 需要盯进度时，让它开头说一句计划、过程中简短汇报、结尾总结（输出约多 20%）。
- 删掉旧提示词里“别多想直接答”这类话；想快就调低思考强度。

**别这样写**

- 长任务用 low 或 medium，又没要求做完，它可能中途停下。
- 不算成本就开 xhigh 或 max；它可能再叫子代理复查自己的成果。
- 直接沿用 Fable 5.1 或 Opus 5.5 的思考强度设置。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**写清用途、设好物理正确性检查、要求做完，适合 Fable 跑长任务。**

```text
<goal>For a science museum wall: show why the Moon always shows us the same face.</goal>
<deliverable>40 s, 1920x1080, 30 fps, Blender (Python); MP4 plus the .blend file and script.</deliverable>
<beats>
0-8 s: Earth and Moon seen from above; a red flag stands on the side of the Moon facing us.
8-22 s: the Moon orbits once while turning exactly once; the flag keeps facing Earth.
22-32 s: the same orbit with no spin; the flag keeps pointing at one star, and Earth sees every side.
32-40 s: both versions side by side.
</beats>
<on_screen_text>"One spin per orbit" / "No spin"</on_screen_text>
<process>Plan first. Render a still for each beat and check which way the flag points before rendering the film. Finish everything.</process>
```

[官方提示指南 ↗](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) · [Claude Fable ↗](https://www.anthropic.com/claude/fable)

## 社区案例（8）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/rayjbjang/status/2065044487655641380"><img src="https://pbs.twimg.com/amplify_video_thumb/2065043957646508032/img/CbIyll6KBeoa6nFf.jpg" alt="简洁文字动效的产品发布短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rayjbjang-641380&amp;lang=zh">简洁文字动效的产品发布短片</a></b><br><sub>Claude Fable 5 · @rayjbjang · 🔖 581</sub><br>米白底的短片先亮出产品名 Brand World，再用光标改海报标题，最后铺开一整墙广告素材。作者称全片由 Claude Fable 5 一次做成。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/nickfloats/status/2127906640082948231"><img src="https://pbs.twimg.com/amplify_video_thumb/2127904412240576512/img/P8f9Hh-ZZbcBrqaT.jpg" alt="Claude 把一套画风拆成数学规律" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nickfloats-948231&amp;lang=zh">Claude 把一套画风拆成数学规律</a></b><br><sub>Claude Fable · @nickfloats · 🔖 1.5k</sub><br>作者丢给 Claude Fable 一文件夹 Midjourney 图，让它找出画风背后的规律并拍成片：从色彩明度分析，到反应扩散的光环，再到布满纹路的 3D 世界。帖子里有完整提示词。</td><td width="33%" valign="top"><a href="https://x.com/xikhar/status/2127886539103609325"><img src="https://pbs.twimg.com/amplify_video_thumb/2127885329940283392/img/BHKj2pdn3uuNLjjv.jpg" alt="像素银河城游戏的 AI 制作拆解" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=xikhar-609325&amp;lang=zh">像素银河城游戏的 AI 制作拆解</a></b><br><sub>Claude Fable 5.2 · @xikhar · 🔖 3.9k</sub><br>这条 AI 做的讲解视频依次展示划了重点的总提示词、锁定的角色和场景参考图，以及几个 Agent 分头搭建、另几个 Agent 专门把关的流程。游戏用 Fable 5.2 加 fal MCP 做成，帖里链接的完整提示词是做游戏用的那一份。</td><td width="33%"></td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-168580&amp;lang=zh">把人类发明史压成一天，再推想未来</a></b><br><sub>Claude Fable 5.5 · @imjustnewatai · 🔖 5.1k</sub><br>星空时间轴把人类发明史当作一天来走，时钟一路跳动，之后进入注明“只是设想”的未来。作者说 Claude Fable 5.5 只凭一句话就做出了这部三分钟动画和原创配乐，没用任何实拍素材。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/ClaudeAI/comments/1xw376f/i_built_a_swimmable_underwater_world_in_one_97_kb/"><img src="https://external-preview.redd.it/Nm81Z3FxZTc0bDFpMQsrYUxvGXUsXTj4cXcIQUahFAQPUqHpMBJtfcqWglVx.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=44116983f46d7cfb763f730b678560acdde99bbe" alt="97KB网页里可以畅游的海底世界" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=anyreputation8118-1xw376f&amp;lang=zh">97KB网页里可以畅游的海底世界</a></b><br><sub>Claude Fable 5.2 · u/Any-Reputation8118 · ♥ 16k</sub><br>海带森林、沉船、石雕鲸尾、蝠鲼和鱼群在水面透下的光里浮现，全部在加载时用代码生成，没用任何素材文件和第三方库。Fable 5.2 在 Claude Code 里按一条提示词做出初版，之后又加了菜单、碰撞和画质档位。</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-109991&amp;lang=zh">带编号机关的霓虹连锁反应装置</a></b><br><sub>Claude Fable 5.5 · @imjustnewatai · 🔖 215</sub><br>彩色多米诺、投石机、铜锣依次触发，发光的 3D 装置上每一站都标着第几关、共 13 关。作者只用一句话让 Claude Fable 5.5 做出复杂物理和华丽特效，再让它剪成一分钟视频。</td><td width="33%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/chetaslua/status/2116795545205543398"><img src="https://pbs.twimg.com/amplify_video_thumb/2116795195316719617/img/TNJfBKoY6zKWTR6i.jpg" alt="四款模型同题画鹈鹕骑自行车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chetaslua-543398&amp;lang=zh">四款模型同题画鹈鹕骑自行车</a></b><br><sub>Claude Fable · @chetaslua · 🔖 238</sub><br>2×2 分屏对比 Opus 5.5 High、Astra Max、Gemini 4 Carbon Max 和一个新的 Fable 版本做同一道“鹈鹕骑车”题，还放大了鸟喙和脚踏。作者认为 Fable 的细节和物理感最强。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🪞 让 AI 讲自己

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=thepsypaul_-1y4jufl&amp;lang=zh">从整理日程到接管一切的权限弹窗</a></b><br><sub>Claude Fable · u/ThePsyPaul_ · ♥ 1.6k</sub><br>一句话提示做出的动画：帮忙整理日历的聊天里，弹窗索要的权限越来越大，连电网和“未来”都要授权，画面一路变红。Fable 高强度模式约 20 分钟写出一个网页，配乐音效全由代码生成。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
