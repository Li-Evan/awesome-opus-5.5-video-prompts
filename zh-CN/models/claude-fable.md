# Claude Fable

[← 全部模型](../../README.zh-CN.md) · [English](../../models/claude-fable.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-fable&lang=zh)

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
- 不算成本就开 xhigh 或 max；它可能再叫子 Agent 复查自己的成果。
- 直接沿用 Fable 5.1 或 Opus 5.5 的思考强度设置。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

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

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 讲清一个考拉兹猜想仓库的三维影片

逐条列出观众看完必须带走什么，再给画面点子，并说明可以照用，也可以做得更好。

```text
Explain what this repository is: https://github.com/anotb/collatz-density (attached: both papers, the README and the K = 8 Lean statement).

Make it a stunning, cinematic 3D film. Every scene is a real 3D scene with a moving camera, depth, lighting and full LaTeX for every formula.

What the viewer must leave with:
- The Collatz rule, and that the conjecture is still open.
- What this result proves: for every N, at least floor(N / 2^(2^253)) odd numbers between N/5 and N reach 1 within about 10.43 ln n steps. A share that is never zero, but impossibly small.
- The ladder of explicit bounds 1/2^(2^(2^K)), from K = 163 down to K = 8, and what changed at each rung.
- The key idea behind K = 8: walk backward through the Collatz inverse tree to build one seed number in a chosen residue class modulo a power of 3, and weight binary forms with fewer terms so the cost drops from 2560 to 253 in the exponent.
- That the K = 8 theorem is checked in Lean 4, and who did what.

Visual ideas the agents are free to use or beat: the inverse tree growing backward from 1 as a glowing 3D structure; residue classes mod 3^k as colored rings or a clock that the backward paths light up one by one; the K ladder as a descending staircase of power towers; the size of 2^(2^253) shown by scale.
```

<details><summary>中文译文</summary>

```text
解释这个仓库是什么：https://github.com/anotb/collatz-density（附件：两篇论文、README，以及 K = 8 的 Lean 命题）。

做成一支惊艳的电影感三维影片。每个场景都是真正的三维场景，有运动的相机、纵深、光照，每个公式都用完整的 LaTeX。

观众看完必须带走：
- 考拉兹规则，以及这个猜想至今未解决。
- 这个结果证明了什么：对每个 N，N/5 到 N 之间至少有 floor(N / 2^(2^253)) 个奇数会在大约 10.43 ln n 步内到达 1。一个永远不为零、但小得不可思议的比例。
- 从 K = 163 一路降到 K = 8 的显式下界阶梯 1/2^(2^(2^K))，以及每一级改了什么。
- K = 8 背后的关键想法：沿考拉兹逆向树往回走，在模 3 某次幂的指定剩余类里构造出一个种子数；再给项数较少的二进制形式更高权重，使指数里的代价从 2560 降到 253。
- K = 8 定理已在 Lean 4 中验证，以及谁做了什么。

下面的画面点子，各个 Agent 可以照用，也可以做得更好：逆向树从 1 向后生长，呈现为发光的三维结构；模 3^k 的剩余类画成彩色圆环或一面时钟，被逆向路径一个个点亮；K 阶梯做成层层下降的幂塔台阶；用尺度感展示 2^(2^253) 有多大。
```

</details>

<sub>[Math-To-Manim showcase and prompts](https://github.com/HarleyCoops/Math-To-Manim/blob/121600d0b3236bfc81f6dd791e2a1ea56eea08a2/docs/showcase/a-share-that-is-never-zero/prompt.txt#L1-L12) · [MIT](https://github.com/HarleyCoops/Math-To-Manim/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 三条曲线叠加后极点为何还在

把精确公式、证明要点和源文件链接一起给出，再要求一个连续的三维世界、每个公式都推近。

```text
Use the Fable pipeline.

Build 3 copies of a curve, shift 2 of them by log 2 and log 4, then add them with weights -1, 3 and -2. Explain and visualize within a gorgeous 3D space why a pole inside the critical strip survives that mix.

Original context: https://github.com/leecrossley/prime-window-rh-criterion/blob/main/results/dirichlet-window-transfer/DelayedPole.lean (Lean 4: delay, compactDifference, symbol, compactDifference_poleData). The mix is D(u) = -g(u) + 3 g(u - log 2) - 2 g(u - log 4) with zero-extended delays. On the Laplace side it multiplies the transform by m(s) = (1 - 2^(-s)) (2*2^(-s) - 1). For 0 < Re s < 1 we have 1/2 < |2^(-s)| < 1, so m has no zero there and every simple pole keeps a nonzero residue m(rho) r.

Art direction: maximize art, explanation, space and zooming into formulas. One continuous 3D world on the dark Mythos stage; the camera flies between stations; every formula gets a zoom.

Beyond the film, the run also produces a PhD-level LaTeX explanation of the mathematics for publication and a computational Lean file (companions: paper, lean).
```

<details><summary>中文译文</summary>

```text
使用 Fable 流水线。

构造一条曲线的 3 个副本，把其中 2 个分别平移 log 2 和 log 4，然后按权重 -1、3、-2 相加。在一个华丽的三维空间里解释并可视化：为什么临界带内的极点在这次混合之后依然存在。

原始背景：https://github.com/leecrossley/prime-window-rh-criterion/blob/main/results/dirichlet-window-transfer/DelayedPole.lean（Lean 4：delay、compactDifference、symbol、compactDifference_poleData）。混合为 D(u) = -g(u) + 3 g(u - log 2) - 2 g(u - log 4)，延迟部分做零延拓。在拉普拉斯变换一侧，它给变换乘上 m(s) = (1 - 2^(-s)) (2*2^(-s) - 1)。当 0 < Re s < 1 时有 1/2 < |2^(-s)| < 1，所以 m 在那里没有零点，每个单极点都保留非零留数 m(rho) r。

美术指导：把艺术感、讲解、空间和推近公式做到极致。在深色的 Mythos 舞台上做一个连续的三维世界；相机在各个站点之间飞行；每个公式都给一次推近。

除了影片，本次运行还要产出一份达到发表水准的博士级 LaTeX 数学讲解，以及一个可计算的 Lean 文件（配套产物：paper、lean）。
```

</details>

<sub>[Math-To-Manim showcase and prompts](https://github.com/HarleyCoops/Math-To-Manim/blob/121600d0b3236bfc81f6dd791e2a1ea56eea08a2/docs/showcase/pole-survives-the-mix/prompt.txt#L1-L9) · [MIT](https://github.com/HarleyCoops/Math-To-Manim/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 把数学论文拍成三维影片

值得照抄的事实约束：数字全部出自原文，新结论要说「论文称」，结尾说明影片不等于证明。用的时候像 README 那样，把论文的摘要和引言接在提示词后面。

```text
Make a visually stunning 3D film about the main theorem of the paper below.
Build every object the viewer needs before the theorem appears. Then follow the
paper's own sketch of the proof and show why the argument works.

Take every statement, name and number from the source text. Say "the paper
states" for its new results, and keep them apart from the earlier theorems it
cites. Close by saying that this is an OpenAI preprint and that the film
explains the argument but does not prove it.
```

<details><summary>中文译文</summary>

```text
围绕下面这篇论文的主定理做一支视觉惊艳的三维影片。在定理出现之前，先把观众需要的每一个对象都搭建出来。然后沿着论文自己的证明梗概走，展示这个论证为什么成立。

所有陈述、人名和数字都取自原文。介绍它的新结果时说“论文称”，并把它们和文中引用的已有定理区分开。结尾说明这是一篇 OpenAI 预印本，影片只是解释论证，并不构成证明。
```

</details>

<sub>[Math-To-Manim showcase and prompts](https://github.com/HarleyCoops/Math-To-Manim/blob/121600d0b3236bfc81f6dd791e2a1ea56eea08a2/README.md?plain=1#L80-L87) · [MIT](https://github.com/HarleyCoops/Math-To-Manim/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（148）

### 🚀 产品发布与广告

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/rayjbjang/status/2065044487655641380"><img src="https://pbs.twimg.com/amplify_video_thumb/2065043957646508032/img/CbIyll6KBeoa6nFf?format=webp&amp;name=small" alt="简洁文字动效的产品发布短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rayjbjang-641380&amp;lang=zh">简洁文字动效的产品发布短片</a></b><br><sub>Claude Fable 5 · @rayjbjang · 🔖 581</sub><br>米白底的短片亮出产品名 Brand World，用光标改海报标题，中段铺开一整墙广告素材，接近结尾切过几张大字短句卡。作者称全片由 Claude Fable 5 一次做成。</td><td width="50%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/anstapnever/status/2118700618915397795"><img src="https://pbs.twimg.com/amplify_video_thumb/2118699406379843584/img/20HMkCM5Mwj2Yfve?format=webp&amp;name=small" alt="风车小镇与雷电机器人动画短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=anstapnever-397795&amp;lang=zh">风车小镇与雷电机器人动画短片</a></b><br><sub>Claude Fable 5.5 · @anstapnever · 🔖 454 · <a href="https://x.com/anstapnever/status/2118700623004848474">提示词 ↗</a></sub><br>92 秒动画短片：瀑布倾泻的浮空岛、风车小镇，还有被闪电劈中、抓着巨链荡进浪里的敦实黄色机器人，共 43 个镜头，配乐是合成的管弦乐。作者称多个 Fable 5.5 代理并行用 Blender 和 Python 渲染，再由脚本逐帧勾线上色，没用任何生图或视频模型。</td><td width="50%" valign="top"><a href="https://x.com/JacobMolBio/status/2120648796334178374"><img src="https://pbs.twimg.com/amplify_video_thumb/2120643700003082240/img/RbJvPs9soaiyXvM1?format=webp&amp;name=small" alt="背着穹窿体壳的小螃蟹遭遇噬菌体" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jacobmolbio-178374&amp;lang=zh">背着穹窿体壳的小螃蟹遭遇噬菌体</a></b><br><sub>Claude Fable 5.2 · @JacobMolBio · 🔖 238</sub><br>背着条纹穹窿体半壳的 Claude 小螃蟹生活在幽暗的微观世界，直到噬菌体降临。Fable 5.2 带着一队 Fable 和 Opus 智能体写了约 2.8 万行 Python，在 Blender 里搭建，用 fal 云端渲染，音乐和音效来自 ElevenLabs。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/dfeinition/status/2119892208937517201"><img src="https://pbs.twimg.com/amplify_video_thumb/2119891424564895744/img/CeBQvT5xp2bY5Dl_?format=webp&amp;name=small" alt="黏土长条切出96帧定格动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dfeinition-517201&amp;lang=zh">黏土长条切出96帧定格动画</a></b><br><sub>Claude Fable 5.2 · @dfeinition · 🔖 71</sub><br>案板上一根暗藏图案的黏土条被切成 96 块，切面一排排读下来就是一段小动画，每排正好一秒。作者是在考 Claude Fable 5.2 能不能做黏土定格。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jimosax-993640&amp;lang=zh">雨夜街灯下的小橙鸟故事</a></b><br><sub>Claude Fable 5.2 · @Jimosax · 🔖 177</sub><br>圆滚滚的小橙鸟、淌着雨的街灯、反光的石板路和清晨薄雾，凑成一个小故事。作者说是测试时 Claude Fable 5.2 只凭一条提示词、纯写代码做出来的。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/dfeinition/status/2119881243990859818"><img src="https://pbs.twimg.com/amplify_video_thumb/2119871816848084993/img/iwCvRzsCMZn8UIG9?format=webp&amp;name=small" alt="柏油路上的粉笔小人玩跷跷板" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dfeinition-859818&amp;lang=zh">柏油路上的粉笔小人玩跷跷板</a></b><br><sub>Claude Fable 5.2 · @dfeinition · 🔖 95</sub><br>画在地面上的粉笔小人动了起来，在跷跷板上一上一下，周围冒出音符和小花。这幅粉笔画由 Claude Fable 5.2 做成动画。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bubblebrain-332057&amp;lang=zh">小人架梯子爬上月亮的动画故事</a></b><br><sub>Claude Fable 5.5 · @BubbleBrain · 🔖 41</sub><br>两分钟绘本风动画：戴毛线帽的小人穿过夜晚的城市，经过亮灯的大街和工地，架梯子爬向一个带睡脸的月亮。原帖写的是 Claude Fable 5.5，Anthropic 并没有发布过这个版本。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aura_uniiiii-026403&amp;lang=zh">鹈鹕从单细胞一路骑到宇宙</a></b><br><sub>Claude Fable 5.5 · @aura_uniiiii · 🔖 22</sub><br>骑单车的鹈鹕沿时间轴从原始海洋里的单细胞一路骑到今天的海面，最后冲进星河，左上角的年代条一直在走。原帖写的是 Fable 5.5 灰测，Anthropic 并没有发布过这个版本。</td><td width="50%" valign="top"><a href="https://x.com/rileybrown/status/2119902109709537708"><img src="https://pbs.twimg.com/amplify_video_thumb/2119897796736131072/img/uYa4QI709MAYcBH3?format=webp&amp;name=small" alt="书桌上的 Clawd 从黄昏跳到日出" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rileybrown-537708&amp;lang=zh">书桌上的 Clawd 从黄昏跳到日出</a></b><br><sub>Claude Fable 5.2 · @rileybrown · 🔖 7.3k</sub><br>书桌上的 Clawd 吉祥物绕着笔记本蹦跳，13 个镜头里光线从傍晚换到清晨。Fable 5.2 只凭一句提示写出 Blender 场景和动画，租 GPU 渲染，声音用 ElevenLabs。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chetaslua-916732&amp;lang=zh">纯代码画出的苔藓巨人动画</a></b><br><sub>Claude Fable 5.5 · @chetaslua · 🔖 5.9k · <a href="https://x.com/chetaslua/status/2117169800271270124">提示词 ↗</a></sub><br>手绘动画质感的森林里，有阳光、蓝色小鸟和爬满苔藓的巨人，最后停在树叶环绕的发光空地上。作者说这是 Claude Fable 5.5 纯代码一次做成的，回复里附了代码仓库和提示词。</td><td width="50%" valign="top"><a href="https://x.com/cherry_mx_reds/status/2105825930799432073"><img src="https://pbs.twimg.com/amplify_video_thumb/2105822170077069313/img/k4UXR4Q7JijgTXOj?format=webp&amp;name=small" alt="一个小红点变成动画主角" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cherry_mx_reds-432073&amp;lang=zh">一个小红点变成动画主角</a></b><br><sub>Claude Fable 5.5 · @cherry_mx_reds · 🔖 2.5k</sub><br>一个蹦跳的红点长出眼睛，拉长身子爬上纸片太阳下的手绘山坡，最后在彩纸屑里写出花体字。作者只要了一个点，就得到这段小故事。原帖写的是 Fable 5.5，Anthropic 并没有发布过这个版本。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/rileybrown/status/2121642720045261185"><img src="https://pbs.twimg.com/amplify_video_thumb/2121634141472997376/img/v5glSWVbjAW63STu?format=webp&amp;name=small" alt="Clawd 主演的 Blender 短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rileybrown-261185&amp;lang=zh">Clawd 主演的 Blender 短片</a></b><br><sub>Claude Fable 5.2 · @rileybrown · 🔖 2.2k</sub><br>Claude 的方块小吉祥物和一只蛋形小伙伴，穿行在微缩模型般的场景里，全片约两分钟。作者说只给 Fable 5.2 一个提示词，它用 Python 在 Blender 里做出全部素材和 52 个镜头，租 GPU 渲染花了 20 美元出头。</td><td width="50%" valign="top"><a href="https://x.com/0xMovez/status/2117987052419428576"><img src="https://pbs.twimg.com/amplify_video_thumb/2117986819476250624/img/WnsBM9lPaW0g_L8T?format=webp&amp;name=small" alt="纯代码渲染的巨型海兽动画短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=0xmovez-428576&amp;lang=zh">纯代码渲染的巨型海兽动画短片</a></b><br><sub>Claude Fable 5.5 · @0xMovez · 🔖 968 · <a href="https://x.com/0xMovez/status/2117987057599402312">提示词 ↗</a></sub><br>巨兽布满尖牙的大口从明亮的海面破水而出，红色货船被浪掀得几乎竖起，随后它嶙峋的背脊像山一样隆起。这部多镜头赛璐璐风短片用 Three.js 做成，声音也是合成的；原帖写的是 Fable 5.5，Anthropic 并没有发布过这个版本。</td>
</tr>
</table>

[故事与短片 全部 25 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-fable&c=story&lang=zh)

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/anstapnever/status/2119772039037014524"><img src="https://pbs.twimg.com/amplify_video_thumb/2119770418265612288/img/It8kV_Z-pqhkbeIG?format=webp&amp;name=small" alt="纯 Three.js 渲染的动画大决战" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=anstapnever-014524&amp;lang=zh">纯 Three.js 渲染的动画大决战</a></b><br><sub>Claude Fable 5.5 · @anstapnever · 🔖 231 · <a href="https://x.com/anstapnever/status/2119772039037014524">提示词 ↗</a></sub><br>31 个镜头的赛璐璐风大决战：军阀、水豚和巨型蜂巢战舰，舞台是环绕行星的环形城市。6 组智能体并行写出每一帧，全部是 Three.js 代码，没用任何图像或视频生成模型；原帖写的是 Claude Fable 5.5，Anthropic 并没有发布过这个版本。</td><td width="50%" valign="top"><a href="https://x.com/seeconvm/status/2119052317227987018"><img src="https://pbs.twimg.com/amplify_video_thumb/2118987638866591744/img/gjrzAXFyvF8gcjDD?format=webp&amp;name=small" alt="纯代码动画：方块英雄拦下陨石" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=seeconvm-987018&amp;lang=zh">纯代码动画：方块英雄拦下陨石</a></b><br><sub>Claude Fable 5.5 · @seeconvm · 🔖 610 · <a href="https://x.com/seeconvm/status/2119052321795551415">提示词 ↗</a></sub><br>橙色方块主角从晴朗的海边小镇出发，化身巨大机甲迎向坠落的陨石，全片赛璐璐画风。六个并行 Agent 小组写出 36 个镜头，没用任何图像或视频模型；原帖写的是 Claude Fable 5.5，Anthropic 并没有发布过这个版本。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=camperaigg-026969&amp;lang=zh">火柴人持剑对决，带动画冲击帧</a></b><br><sub>Claude Fable 5.5 · @camperaigg · 🔖 101 · <a href="https://x.com/camperaigg/status/2117717189059026969">提示词 ↗</a></sub><br>两个披斗篷的火柴人在黄昏战场上对砍，一个使雷刀，一个使火焰巨剑，不时插入黑白和橙蓝撞色的冲击闪帧。Claude Fable 5.5 按一句话写出骨架、布料斗篷、配乐和卡帧的刀剑声。</td><td width="50%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=suna_gaku-697063&amp;lang=zh">分形、星系与巨字的能力秀</a></b><br><sub>Claude Fable 5.2 · @suna_gaku · 🔖 4.1k · <a href="https://x.com/suna_gaku/status/2119952985933697063">提示词 ↗</a></sub><br>纯数学绘制的三维分形、百万颗星的星系碰撞和大号标题字轮番登场。作者让 Fable 5.2 拿出最强实力，画面上的统计写着全片 3030 行代码，没用任何图片和音频素材。</td><td width="50%" valign="top"><a href="https://x.com/cherry_mx_reds/status/2105816670896009224"><img src="https://pbs.twimg.com/amplify_video_thumb/2105815801198501888/img/ykn_wTXzU2IN_ooi?format=webp&amp;name=small" alt="同一个小人坐着穿越多种画风" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cherry_mx_reds-009224&amp;lang=zh">同一个小人坐着穿越多种画风</a></b><br><sub>Claude Fable · @cherry_mx_reds · 🔖 879</sub><br>一个戴毛线帽的小人坐着喝东西，周围世界依次变成蓝图、代尔夫特瓷砖和简洁线稿。作者只给了 Fable 一个开放的小要求，大约 15 分钟拿到结果；原帖写的是 Fable 5.5，Anthropic 并没有发布过这个版本。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/crtvTeknologist/status/2119894073024606617"><img src="https://pbs.twimg.com/amplify_video_thumb/2119894021472473089/img/8ioC_TfaPGYPa7ip?format=webp&amp;name=small" alt="密码越强，像素城堡越坚固" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=crtvteknologist-606617&amp;lang=zh">密码越强，像素城堡越坚固</a></b><br><sub>Claude Fable 5.2 · @crtvTeknologist · 🔖 493</sub><br>密码越输越复杂，像素场景就从空地变成木栅栏，再升级成有巨龙守卫的石头城堡。这是用 Fable 5.2 做的趣味输入框。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=saccc_c-761094&amp;lang=zh">一句话做出的 15 秒动效作品集</a></b><br><sub>Claude Fable · @Saccc_c · 🔖 421 · <a href="https://x.com/Saccc_c/status/2106376222309761094">提示词 ↗</a></sub><br>同心圆环、压在大字上的红色软团、成群的三原色几何体快速轮番登场。作者公开了整段中文提示词，让模型像做个人作品集那样尽情发挥；帖子称用的是 Fable 5.5，而 Anthropic 并未发布这一版本。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/AmirMushich/status/2119903338078564844"><img src="https://pbs.twimg.com/amplify_video_thumb/2119902373770334209/img/dbvXER4f0lozPod_?format=webp&amp;name=small" alt="合成器微距短片配手机实录音效" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=amirmushich-564844&amp;lang=zh">合成器微距短片配手机实录音效</a></b><br><sub>Claude Fable 5.2 · @AmirMushich · 🔖 219</sub><br>暗场里的微距镜头扫过小型合成器的按键、旋钮和圆形表盘。Fable 5.2 配合 Blender 和 Reaper 制作，音效大多是作者用 iPhone 录下后交给它的。</td><td width="50%" valign="top"><a href="https://x.com/seanaiux/status/2119888254753505512"><img src="https://pbs.twimg.com/amplify_video_thumb/2119872724013326336/img/oySJpmzYS94Ad8Yw?format=webp&amp;name=small" alt="像素开关从月夜切到明亮海底" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=seanaiux-505512&amp;lang=zh">像素开关从月夜切到明亮海底</a></b><br><sub>Claude Fable 5.2 · @seanaiux · 🔖 208</sub><br>胶囊形开关里装着一个像素小世界，切换时从月夜画面变成阳光下有鱼的海底。由 Fable 5.2 制作，作者在帖子下方免费给出提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Leviwoyun/status/2119955625820258308"><img src="https://pbs.twimg.com/amplify_video_thumb/2119953670280478720/img/9NinE40IaxT0iRLr?format=webp&amp;name=small" alt="缓动曲线、网点和大字的动效集" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leviwoyun-258308&amp;lang=zh">缓动曲线、网点和大字的动效集</a></b><br><sub>Claude Fable 5.2 · @Leviwoyun · 🔖 121 · <a href="https://x.com/Leviwoyun/status/2119955625820258308">提示词 ↗</a></sub><br>动效设计作品集：从标注清楚的缓动曲线，切到网点拼成的大弧线，再到红底大字猛地压上来。Fable 5.2 按一句话需求，约 24 分钟做完动画和配乐。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=techfren-539056&amp;lang=zh">吸引子、斑图与鸟群的数学动画</a></b><br><sub>Claude Fable 5.2 · @techfren · 🔖 21</sub><br>分章节呈现奇异吸引子、反应扩散斑纹，后段是 4 万只鸟的群飞模拟。Fable 5.2 用大约 5000 行 Python 和 GLSL 自写渲染器，在作者的显卡上渲出约 4600 帧。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yuki0_0maru-679892&amp;lang=zh">粒子、生物斑纹与公式画出的落日</a></b><br><sub>Claude Fable 5.2 · @Yuki0_0Maru · 🔖 13 · <a href="https://x.com/Yuki0_0Maru/status/2120024879055679892">提示词 ↗</a></sub><br>带字幕的段落依次展示逐个计算的 60 万粒子、逐帧求解的生物斑纹方程，以及纯靠数学画出的海上落日。作者只用一句话请 Fable 5.2 拿出看家本领。</td><td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/2111818785590284571"><img src="https://pbs.twimg.com/amplify_video_thumb/2111818585480073216/img/kq78e2SkDoNCaeWH?format=webp&amp;name=small" alt="虚构惊悚片的档案风片头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-284571&amp;lang=zh">虚构惊悚片的档案风片头</a></b><br><sub>Claude Fable 5.1 · @HBCoop_ · 🔖 4 · <a href="https://x.com/HBCoop_/status/2111818785590284571">提示词 ↗</a></sub><br>涂黑的文件、步枪结构图和手绘路线地图，串起虚构末世惊悚片《HOLLOW SEASON》的片头字幕。Claude Fable 5.1 独自跑了 32 分钟，画面和声音都用代码做，原帖附提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=repodoting-765513&amp;lang=zh">开关滑块里的迷你动画世界</a></b><br><sub>Claude Fable 5.2 · @repodoting · 🔖 2</sub><br>一组滑块开关，每个里面都藏着一个小场景，滑钮越往前拖，故事走得越远，有机房冷启动、雨夜小摊，也有重新通电的飞船。作者说用 Claude Fable 5.2 几分钟就做出来了。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chrisgpt-218494&amp;lang=zh">用动效片向剪辑师下战书</a></b><br><sub>Claude Fable 5.2 · @ChrisGPT · 🔖 1.1k</sub><br>竖屏动效片依次切换挤压拉伸的弹跳球、网点漫画风剪刀、会笑的声波小脸，末尾还补一句配乐也是自己做的。作者说这是 Fable 5.2 给剪辑师的宣言：这活儿它要接手了。</td>
</tr>
</table>

[动效设计与作品集 全部 16 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-fable&c=showreel&lang=zh)

### 🧠 科普与讲解

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/dfeinition/status/2119870838606381391"><img src="https://pbs.twimg.com/amplify_video_thumb/2119870421478567936/img/odUx_-Y53-zw9S4v?format=webp&amp;name=small" alt="盐湖机器人讲解动作融合原理" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dfeinition-381391&amp;lang=zh">盐湖机器人讲解动作融合原理</a></b><br><sub>Claude Fable 5.2 · @dfeinition · 🔖 36</sub><br>小机器人在镜面般的盐湖上站立、行走、对话，画面上同步显示姿势帧、过渡时间线和决定下一步动作的状态图。整个场景由 Claude Fable 5.2 用代码搭建，用来讲游戏角色切换动作时怎么做到不突兀。</td><td width="50%" valign="top"><a href="https://x.com/dfeinition/status/2119892210376176088"><img src="https://pbs.twimg.com/amplify_video_thumb/2119891672477679616/img/Xu7VSeeNvCSB3A1v?format=webp&amp;name=small" alt="转盘演示弹跳如何变成动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dfeinition-176088&amp;lang=zh">转盘演示弹跳如何变成动画</a></b><br><sub>Claude Fable 5.2 · @dfeinition · 🔖 9</sub><br>切割垫上，圆盘插满顶着红球的细针，把一次弹跳拆成十二个姿势，每拍一张转一格，小球就动了起来。由 Claude Fable 5.2 制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/nickfloats/status/2127906640082948231"><img src="https://pbs.twimg.com/amplify_video_thumb/2127904412240576512/img/P8f9Hh-ZZbcBrqaT?format=webp&amp;name=small" alt="Claude 把一套画风拆成数学规律" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nickfloats-948231&amp;lang=zh">Claude 把一套画风拆成数学规律</a></b><br><sub>Claude Fable · @nickfloats · 🔖 1.5k · <a href="https://x.com/nickfloats/status/2127906640082948231">提示词 ↗</a></sub><br>作者丢给 Claude Fable 一文件夹 Midjourney 图，让它找出画风背后的规律并拍成片：从色彩明度分析，到反应扩散的光环，再到布满纹路的 3D 世界。帖子里有完整提示词。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hyuki-993504&amp;lang=zh">三角形照镜子，照出群论之美</a></b><br><sub>Claude Fable 5.2 · @hyuki · 🔖 40 · <a href="https://x.com/hyuki/status/2120029845572993504">提示词 ↗</a></sub><br>一个三角形不断镜像铺满平面，再变成双曲圆盘和层层嵌套的阿波罗尼奥斯垫片，每一步配日文说明。Claude Code 用 Fable 5.2 按一句话要求，纯代码生成了画面和音乐。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/earthtojake/status/2095352925597884465"><img src="https://pbs.twimg.com/amplify_video_thumb/2095352678494658565/img/Ypb2TxFek38dzGpl?format=webp&amp;name=small" alt="四涡轮 W16 发动机建模与拆解动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=earthtojake-884465&amp;lang=zh">四涡轮 W16 发动机建模与拆解动画</a></b><br><sub>Claude Fable 5.1 · @earthtojake · 🔖 662 · <a href="https://x.com/earthtojake/status/2095373912271901113">提示词 ↗</a></sub><br>活塞、齿轮和皮带的特写之后，整台 16 缸发动机在黑色背景上分解展开。CAD 模型和动画都由 Fable 5.1 一次完成。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/ashen_one/status/2119889741600424363"><img src="https://pbs.twimg.com/amplify_video_thumb/2119889619286110208/img/72LmMplc2Kl3c3Xu?format=webp&amp;name=small" alt="如果月球离地面只有三米" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ashen_one-424363&amp;lang=zh">如果月球离地面只有三米</a></b><br><sub>Claude Fable 5.2 · @ashen_one · 🔖 178</sub><br>竖屏插画科普设想月亮低到头顶：有人爬梯子去够它，太空视角标出约 3 米的间距，海水高高堆成一座水山。由 Fable 5.2 制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/syakkin3/status/2095070141046497630"><img src="https://pbs.twimg.com/amplify_video_thumb/2095069524538347520/img/Rst6YVTBeU5Tyn2w?format=webp&amp;name=small" alt="电视新闻式三维演示尼泊尔冰川崩塌洪水" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=syakkin3-497630&amp;lang=zh">电视新闻式三维演示尼泊尔冰川崩塌洪水</a></b><br><sub>Claude Fable 5.1 · @syakkin3 · 🔖 34 · <a href="https://x.com/syakkin3/status/2095070141046497630">提示词 ↗</a></sub><br>三维呈现的尼泊尔山谷鸟瞰画面里，冰川崩塌堵住河道后决口的洪水一路下泄，配经过时间和日文说明。作者用一小段日语提示词，要求 Claude Fable 5.1 做出能上电视、多角度、看得懂原理的演示。</td><td width="50%" valign="top"><a href="https://x.com/_nogu66/status/2120033079721070594"><img src="https://pbs.twimg.com/amplify_video_thumb/2120033046355439616/img/jc50IejACAdiZ_zX?format=webp&amp;name=small" alt="一个个公式搭出灯塔小岛" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=_nogu66-070594&amp;lang=zh">一个个公式搭出灯塔小岛</a></b><br><sub>Claude Fable 5.2 · @_nogu66 · 🔖 24 · <a href="https://x.com/_nogu66/status/2120033079721070594">提示词 ↗</a></sub><br>从一个球和它的公式开始，逐步长出小岛、树、灯塔、海水和月夜，画面旁标着代码表达式和日语字幕。提示词只让它拿出最强的视频。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=maxleiter-652487&amp;lang=zh">把代码编译进康威生命游戏</a></b><br><sub>Claude Fable 5.2 · @maxleiter · 🔖 9</sub><br>视频先讲滑翔机枪，再把一段程序变成近 90 万个细胞的图案，运行后由细胞自己解出迷宫。背后的编译器是作者让 Fable 5.2 写的。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tekonburns-660260&amp;lang=zh">420个蛋白亚基拼成病毒外壳</a></b><br><sub>Claude Fable 5.2 · @TekonBurns · 🔖 3</sub><br>发光的蛋白亚基在黑暗中聚拢，先扣成12个五聚体，再补齐60个六聚体，最后合成 T=7 病毒衣壳。Fable 5.2 凭一条提示词做成单个 HTML 动画。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/imjustnewatai/status/2121036119999475934"><img src="https://pbs.twimg.com/amplify_video_thumb/2121036047274397696/img/6R9UgCk6UzX2ghTP?format=webp&amp;name=small" alt="小机器人摔了几千次终于学会走路" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=imjustnewatai-475934&amp;lang=zh">小机器人摔了几千次终于学会走路</a></b><br><sub>Claude Fable 5.2 · @imjustnewatai · 🔖 3</sub><br>关节小机器人在标着米数的跑道上一次次摔倒、踉跄，尝试次数不断上涨，Claude 小吉祥物在角落里吐槽。作者让 Claude Fable 5.2 教一个 AI 走路，得到了这段动画。</td><td width="50%" valign="top"><a href="https://x.com/xikhar/status/2127886539103609325"><img src="https://pbs.twimg.com/amplify_video_thumb/2127885329940283392/img/BHKj2pdn3uuNLjjv?format=webp&amp;name=small" alt="像素银河城游戏的 AI 制作拆解" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=xikhar-609325&amp;lang=zh">像素银河城游戏的 AI 制作拆解</a></b><br><sub>Claude Fable 5.2 · @xikhar · 🔖 3.9k</sub><br>这条 AI 做的讲解视频依次展示划了重点的总提示词、锁定的角色和场景参考图，以及几个 Agent 分头搭建、另几个 Agent 专门把关的流程。游戏用 Fable 5.2 加 fal MCP 做成，帖里链接的完整提示词是做游戏用的那一份。</td>
</tr>
</table>

[科普与讲解全部：20 个案例 + 3 条官方示例 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-fable&c=explainer&lang=zh)

### 📜 历史与纪录

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=emollick-241122&amp;lang=zh">从宇宙大爆炸一路演到宇宙终结</a></b><br><sub>Claude Fable 5.2 · @emollick · 🔖 1.2k · <a href="https://x.com/emollick/status/2128906869754241122">提示词 ↗</a></sub><br>约 8 分钟的长片从 138 亿年前的宇宙大爆炸讲起，经过十亿年后搬动地球轨道的工程和黑洞时代的宇宙级建设，画面标着年份和论文出处。画面由 Fable 5.2 用代码做成，旁白用 ElevenLabs 配音；主提示词贴在帖里，作者说后来只稍微指点过几句。</td><td width="50%" valign="top"><a href="https://x.com/cherry_mx_reds/status/2106095190285144331"><img src="https://pbs.twimg.com/amplify_video_thumb/2106095106004570112/img/5996q48lBINY-B-o?format=webp&amp;name=small" alt="15 秒看完 4 万年艺术史，猫全程陪跑" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cherry_mx_reds-144331&amp;lang=zh">15 秒看完 4 万年艺术史，猫全程陪跑</a></b><br><sub>Claude Fable · @cherry_mx_reds · 🔖 855</sub><br>同一个有女子和猫的温馨室内场景被各个时代一遍遍重画，经过 1874 年的印象派，落在 2026 年的扁平矢量插画。整段 15 秒动画出自 Fable；原帖写的是 Fable 5.5，Anthropic 并没有发布过这个版本。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yanqingcheng-269728&amp;lang=zh">代码动画讲述古希腊塞基洛斯墓志铭</a></b><br><sub>Claude Fable 5.5 · @YanqingCheng · 🔖 46</sub><br>让模型自选一件人类身上值得赞叹的事来做动画，它选了塞基洛斯墓志铭：刻字、拓印、传唱依次呈现，画面和音乐全由单个 HTML 里的 JavaScript 生成。原帖写的是 Claude Fable 5.5，Anthropic 并没有发布过这个版本。</td><td width="50%" valign="top"><a href="https://x.com/oalanicolas/status/2107958931230241037"><img src="https://pbs.twimg.com/amplify_video_thumb/2107956735025500160/img/-P_YJ25lEZwgL6z1?format=webp&amp;name=small" alt="涂鸦画人类史，一个时代一种画法" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=oalanicolas-241037&amp;lang=zh">涂鸦画人类史，一个时代一种画法</a></b><br><sub>Claude Fable · @oalanicolas · 🔖 101</sub><br>涂鸦小人沿着长卷穿过 16 个时代，从远古图画、金字塔、航海图到 8 位电脑和早期网络，画法和音乐随时代切换。原帖称由 Fable 5.5 制作，Anthropic 当时并未发布这个版本。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=imjustnewatai-168580&amp;lang=zh">把人类发明史压成一天，再推想未来</a></b><br><sub>Claude Fable · @imjustnewatai · 🔖 5.1k · <a href="https://x.com/imjustnewatai/status/2106081142143168580">提示词 ↗</a></sub><br>星空时间轴把人类发明史当作一天来走，时钟一路跳动，之后进入注明“只是设想”的未来。作者说 Claude Fable 5.5 只凭一句话就做出了这部三分钟动画和原创配乐，没用任何实拍素材。原帖写的是 Fable 5.5，Anthropic 并没有发布过这个版本。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=imjustnewatai-197771&amp;lang=zh">代码动画讲述人类未来 150 年</a></b><br><sub>Claude Fable · @imjustnewatai · 🔖 604</sub><br>Claude Fable 5.5 一手包办剧本、代码动画和配乐，做出 4 分钟时间线短片：从卢德分子砸机器、1986 年数学老师抗议计算器，一直讲到 2176 年一个觉得核聚变很无聊的孩子。原帖写的是 Fable 5.5，Anthropic 并没有发布过这个版本。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ziwenxu_/status/2105983571848741045"><img src="https://pbs.twimg.com/amplify_video_thumb/2105974025167982592/img/FOfKC5764KT75uQi?format=webp&amp;name=small" alt="从洞穴壁画到今天的代码版文明史" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ziwenxu_-741045&amp;lang=zh">从洞穴壁画到今天的代码版文明史</a></b><br><sub>Claude Fable 5.5 · @ziwenxu_ · 🔖 219 · <a href="https://x.com/ziwenxu_/status/2105983571848741045">提示词 ↗</a></sub><br>三分钟短片用章节卡串起赭红岩画、石刻象形文字、印刷书页、冒烟的工厂、月面和此刻的地球，画面全部由代码生成，给模型的只有一句挑战。原帖写的是 Claude Fable 5.5，Anthropic 并没有发布过这个版本。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=blueemi99-655748&amp;lang=zh">低多边形动画穿越人类文明史</a></b><br><sub>Claude Fable 5.5 · @blueemi99 · 🔖 83</sub><br>带章节字幕的低多边形画面，从埃及金字塔、冒烟的工厂一路走到轨道上看见的灯火地球。作者说模型和动画都由 Fable 5.5 用代码写成，花了大约一小时。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=imjustnewatai-956427&amp;lang=zh">三分钟 3D 讲清原子弹怎么来的</a></b><br><sub>Claude Fable 5.5 · @imjustnewatai · 🔖 73</sub><br>原子球团、标出秘密城市的地图、新墨西哥试验场，配字幕讲述原子弹的诞生。Claude Fable 5.5 自己写了渲染器，连配乐都是合成的。</td><td width="50%" valign="top"><a href="https://x.com/kplikethebird/status/2119900775727902732"><img src="https://pbs.twimg.com/amplify_video_thumb/2119900521687314432/img/W5YriXBU4c7l51fi?format=webp&amp;name=small" alt="能走进去逛的古代耶路撒冷" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kplikethebird-902732&amp;lang=zh">能走进去逛的古代耶路撒冷</a></b><br><sub>Claude Fable 5.2 · @kplikethebird · 🔖 22 · <a href="https://x.com/kplikethebird/status/2119900775727902732">提示词 ↗</a></sub><br>从空中到街头游览古代耶路撒冷，经过圣殿、希律王宫等地标时打出名字。作者一句话让 Claude Fable 5.2 用 Blender 建出来，网页上还能自己逛。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=akokoi1-491817&amp;lang=zh">一镜到底走完人类艺术史</a></b><br><sub>Claude Fable 5.2 · @akokoi1 · 🔖 4 · <a href="https://x.com/akokoi1/status/2119986791474491817">提示词 ↗</a></sub><br>镜头从昏暗的洞穴壁画出发，经过海边柱廊里的希腊陶瓶、水墨山水和铺着棋盘格地砖的明亮大厅，角落标着年份。这支 60 秒短片是 Fable 5.2 按一句提示词做出来的。</td><td width="50%" valign="top"><a href="https://x.com/wshuyi/status/2120014892040417720"><img src="https://pbs.twimg.com/amplify_video_thumb/2120014231450034176/img/dDRJCDH_K5Kdoafm?format=webp&amp;name=small" alt="纯代码动画：残雪草原上的剑齿虎捕猎" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=wshuyi-417720&amp;lang=zh">纯代码动画：残雪草原上的剑齿虎捕猎</a></b><br><sub>Claude Fable 5.2 · @wshuyi · 🔖 4 · <a href="https://x.com/wshuyi/status/2120014892040417720">提示词 ↗</a></sub><br>金色薄雾里，剑齿虎在松树和残雪间悄悄逼近，扑向像野牛一样的猎物，连音效都是代码生成的。提示词很短：要一段纯代码做的捕猎动画，不用任何技能、不配旁白，半分钟以内。</td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=imjustnewatai-729410&amp;lang=zh">像训练模型一样长出来的交响曲</a></b><br><sub>Claude Fable 5.2 · @imjustnewatai · 🔖 4.6k</sub><br>让 Fable 5.2 发明一种新曲式，它写出一首按训练过程展开的交响乐：从随机噪声起步，一轮轮找到调性、节拍、和声和旋律，画面里的 loss 曲线跟着下降，最后还奏出一段训练里没见过的曲子。</td><td width="50%" valign="top"><a href="https://x.com/ishuagra02/status/2106369929813594134"><img src="https://pbs.twimg.com/amplify_video_thumb/2106125175821389824/img/g6YosFFGjYb6Twxr?format=webp&amp;name=small" alt="Claude 吉祥物踩点换场景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ishuagra02-594134&amp;lang=zh">Claude 吉祥物踩点换场景</a></b><br><sub>Claude Fable · @ishuagra02 · 🔖 550</sub><br>橙色小吉祥物先在小书桌前写字，又冲进漫画放射背景，最后泼着颜料完成一幅“杰作”，画面踩着节拍切换。原帖写的是 Fable 5.5，Anthropic 并没有发布过这个版本。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=imjustnewatai-258787&amp;lang=zh">Claude 谱交响曲，光轨奔向日出</a></b><br><sub>Claude Fable 5.2 · @imjustnewatai · 🔖 473</sub><br>作者让 Claude Fable 5.2 尽全力写一首交响曲，得到约 4 分钟的成品，画面由代码绘制：彩色音符轨道涌向波形地平线，结尾迎来日出。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/parhelion318/status/2127619858322079827"><img src="https://pbs.twimg.com/amplify_video_thumb/2127619632391700480/img/0Q8hUAVI9w6ziW2z?format=webp&amp;name=small" alt="弹珠机风格的极繁噪音合成器" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=parhelion318-079827&amp;lang=zh">弹珠机风格的极繁噪音合成器</a></b><br><sub>Claude Fable 5.2 · @parhelion318 · 🔖 333</sub><br>高耸的合成器塞满模块、缠绕线缆和闪个不停的弹珠机画面，触发效果时整屏故障抖动。作者用 Fable 5.2、Opus 5.5 和 Astra 6.2 做出这台可自由插线、预设能随机切换的乐器。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=imjustnewatai-462070&amp;lang=zh">四乐章交响曲逐音可视化</a></b><br><sub>Claude Fable · @imjustnewatai · 🔖 316 · <a href="https://x.com/imjustnewatai/status/2109191246715462070">提示词 ↗</a></sub><br>音符化成一道道光带横在海天之上，天色随乐章依次变化，全长近十分钟。作者只让它先写交响曲、再录成视频；帖子称用的是 Fable 5.5，而 Anthropic 并未发布这一版本。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV11vsD6mEHA/"><img src="https://i1.hdslb.com/bfs/archive/dc3506f10b81895c52c0d3be27b049ed72920f28.jpg@640w.webp" alt="像素小火车边开边编出一首歌" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv11vsd6meha&amp;lang=zh">像素小火车边开边编出一首歌</a></b><br><sub>Claude Fable 5.2 · @该用个什么名字好呢 · 🔖 1.1k</sub><br>像素火车一节节加上乐器，Claude 小人一路编曲，从白天到黑夜，再迎来清晨。动画、声音和封面都是 Fable 5.2 纯代码写出来的，只有小人素材借自他人。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/cryptoninjanime/status/2120030522395296118"><img src="https://pbs.twimg.com/amplify_video_thumb/2120027480451096576/img/z5ux7lWl_dBioOzu?format=webp&amp;name=small" alt="书法汉字跟着歌声一笔笔写出来" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cryptoninjanime-296118&amp;lang=zh">书法汉字跟着歌声一笔笔写出来</a></b><br><sub>Claude Fable 5.2 · @cryptoninjanime · 🔖 8 · <a href="https://x.com/cryptoninjanime/status/2120030522395296118">提示词 ↗</a></sub><br>纸上的大字一笔笔写成，旁边是竖排歌词，节奏跟着人声走。歌词和程序由 Claude Fable 5.2 写，歌由 ElevenLabs 生成，笔墨全用 Python 画出，没用图像模型。</td><td width="50%" valign="top"><a href="https://x.com/imjustnewatai/status/2119919644836347926"><img src="https://pbs.twimg.com/amplify_video_thumb/2119919333140840449/img/1bWcC8kST3MVOg2v?format=webp&amp;name=small" alt="AI 作曲并渲染的贝多芬风奏鸣曲" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=imjustnewatai-347926&amp;lang=zh">AI 作曲并渲染的贝多芬风奏鸣曲</a></b><br><sub>Claude Fable 5.2 · @imjustnewatai · 🔖 861</sub><br>作者让 Claude Fable 5.2 写一段贝多芬风格的奏鸣曲乐章，它用 LilyPond 记谱、合成声音，再做成乐谱和琴键同步点亮的视频。</td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/ClaudeAI/comments/1xw376f/i_built_a_swimmable_underwater_world_in_one_97_kb/"><img src="https://external-preview.redd.it/Nm81Z3FxZTc0bDFpMQsrYUxvGXUsXTj4cXcIQUahFAQPUqHpMBJtfcqWglVx.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=44116983f46d7cfb763f730b678560acdde99bbe" alt="97KB 网页里可以畅游的海底世界" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=anyreputation8118-1xw376f&amp;lang=zh">97KB 网页里可以畅游的海底世界</a></b><br><sub>Claude Fable 5.2 · u/Any-Reputation8118 · ♥ 16k</sub><br>海带森林、沉船、石雕鲸尾、蝠鲼和鱼群在水面透下的光里浮现，全部在加载时用代码生成，没用任何素材文件和第三方库。Fable 5.2 在 Claude Code 里按一条提示词做出初版，之后又加了菜单、碰撞和画质档位。</td><td width="50%" valign="top"><a href="https://x.com/xikhar/status/2122682962647122403"><img src="https://pbs.twimg.com/amplify_video_thumb/2122681462378139648/img/tOK8vGnGhVJhI0E7?format=webp&amp;name=small" alt="边走边立起的无尽纸艺世界" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=xikhar-122403&amp;lang=zh">边走边立起的无尽纸艺世界</a></b><br><sub>Claude Fable 5.2 · @xikhar · 🔖 2.3k</sub><br>纸做的树木、小屋和河流随着前进一层层立起来，场景从绿色松林换到秋日村落，再到黄沙地。用 Fable 5.2 和 Opus 5.5 写 Three.js，浏览器里就能跑，提示词和步骤放在回复里。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kevin_t_ngo/status/2119868968307695818"><img src="https://pbs.twimg.com/amplify_video_thumb/2119868394363367424/img/OARGnHXgicPmtCwd?format=webp&amp;name=small" alt="小船漂过八个梦境世界" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kevin_t_ngo-695818&amp;lang=zh">小船漂过八个梦境世界</a></b><br><sub>Claude Fable 5.2 · @kevin_t_ngo · 🔖 1.8k</sub><br>小船依次划过黄昏里的摩天轮、被水淹没的书库大厅和满天星斗的湖面。这是 Fable 5.2 做的浏览器可玩游戏演示，一路穿过八个梦境。</td><td width="50%" valign="top"><a href="https://x.com/emollick/status/2119918307457577163"><img src="https://pbs.twimg.com/amplify_video_thumb/2119916822719840256/img/z6Umv8d4gNiB_Caz?format=webp&amp;name=small" alt="穿过传送门漫游数百个代码世界" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=emollick-577163&amp;lang=zh">穿过传送门漫游数百个代码世界</a></b><br><sub>Claude Fable 5.2 · @emollick · 🔖 1.1k</sub><br>镜头自动穿过一道道传送门，进入一个又一个世界：晚霞里的白塔、白垩纪最后一个早晨、像拉链一样拉开的山谷、抽屉堆成的悬崖，结尾字卡标着 424 个世界。作者说 Fable 5.2 调动了 2.5 万个 Agent 用代码造出它们，可在线体验，代码也开源了。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/camperaigg/status/2119052253982306393"><img src="https://pbs.twimg.com/amplify_video_thumb/2119016604457717761/img/_Ec7-HtzCr2bnnCF?format=webp&amp;name=small" alt="跟着闪电从云里劈到草原" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=camperaigg-306393&amp;lang=zh">跟着闪电从云里劈到草原</a></b><br><sub>Claude Fable · @camperaigg · 🔖 829</sub><br>镜头跟着闪电先导的尖端穿过雷暴云劈向地面，最后停在草丛里烧出的焦痕上。风暴由 Claude Code 模拟、声音全部合成，作者只下了一次指令；原帖称用的是 Fable 5.5，Anthropic 并没有发布过这个版本。</td><td width="50%" valign="top"><a href="https://x.com/camperaigg/status/2119429740041732118"><img src="https://pbs.twimg.com/amplify_video_thumb/2119423111137525760/img/Ujd46p24bbcw0NVg?format=webp&amp;name=small" alt="一路坠进光线追踪的黑洞" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=camperaigg-732118&amp;lang=zh">一路坠进光线追踪的黑洞</a></b><br><sub>Claude Fable 5.5 · @camperaigg · 🔖 74</sub><br>镜头绕着黑洞飞旋，发光的吸积盘和银河被引力弯成弧线，随后越过视界向深处俯冲，管弦乐层层推高。Claude Fable 5.5 用 three.js 写出弯曲时空的光线追踪，配乐则用公有领域的管弦采样编成。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=camperaigg-009336&amp;lang=zh">代码模拟划火柴的超慢动作微距</a></b><br><sub>Claude Fable 5.5 · @camperaigg · 🔖 73</sub><br>微距镜头下火柴擦燃、蹿起火苗，再沿着木棍往下烧，火星四溅，焦黑处裂出发光的鳞纹。Claude Fable 5.5 根据一句要求，用 three.js 写出 GPU 燃烧模拟、粒子、镜头虚化和全部声音。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=camperaigg-056373&amp;lang=zh">机械心脏开壳露出泵油活塞</a></b><br><sub>Claude Fable 5.5 · @camperaigg · 🔖 30 · <a href="https://x.com/camperaigg/status/2118002649929056373">提示词 ↗</a></sub><br>钢与黄铜做的心脏被点燃后开始搏动，跳动中打开外壳，两根活塞推着金色机油在玻璃缸里流动。Claude Fable 5.5 通过 Claude Code，只凭一句话就在 Blender 里完成建模、渲染和配乐。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=imjustnewatai-109991&amp;lang=zh">带编号机关的霓虹连锁反应装置</a></b><br><sub>Claude Fable · @imjustnewatai · 🔖 215 · <a href="https://x.com/imjustnewatai/status/2105889407056109991">提示词 ↗</a></sub><br>彩色多米诺、投石机、铜锣依次触发，发光的 3D 装置上每一站都标着第几关、共 13 关。作者只用一句话让 Claude Fable 5.5 做出复杂物理和华丽特效，再让它剪成一分钟视频。原帖写的是 Fable 5.5，Anthropic 并没有发布过这个版本。</td><td width="50%" valign="top"><a href="https://x.com/dfeinition/status/2119886262211625062"><img src="https://pbs.twimg.com/amplify_video_thumb/2119885405017231360/img/3zOxzdC4-5JI5Nyf?format=webp&amp;name=small" alt="逆光里晾衣绳上的衣衫" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dfeinition-625062&amp;lang=zh">逆光里晾衣绳上的衣衫</a></b><br><sub>Claude Fable 5.2 · @dfeinition · 🔖 80</sub><br>草地上的衣服在晾衣绳上轻摆，低斜的阳光透过布料，两个人影在旁看着。布褶、光线、运镜和声音全由 Claude Fable 5.2 写代码完成。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=petergyang-854431&amp;lang=zh">纯代码做的伏见稻荷秋日广告</a></b><br><sub>Claude Fable 5.2 · @petergyang · 🔖 45</sub><br>镜头从朱红楼门穿过层层鸟居，停在红叶与和伞映衬的夕阳看台上。这支 20 秒的神社秋季广告连配乐在内，全是 Claude Fable 5.2 用代码做的。</td><td width="50%" valign="top"><a href="https://x.com/petergostev/status/2119877733488394520"><img src="https://pbs.twimg.com/amplify_video_thumb/2119876740310835201/img/uioIm9Mnuyr1ZKcL?format=webp&amp;name=small" alt="代码搭出的伊斯坦布尔金角湾" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=petergostev-394520&amp;lang=zh">代码搭出的伊斯坦布尔金角湾</a></b><br><sub>Claude Fable 5.2 · @petergostev · 🔖 864</sub><br>阳光下的 3D 伊斯坦布尔沿金角湾铺开，圣索菲亚、桥梁、船只和电车清晰可见，视角从高空一直压到水面附近。作者用 Claude Fable 5.2（Max 档）做成。</td>
</tr>
</table>

[世界观、3D 与风景 全部 34 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-fable&c=worlds&lang=zh)

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ChrisGPT/status/2117381015069212910"><img src="https://pbs.twimg.com/amplify_video_thumb/2117380949671292928/img/rqCTh_0GR66cOsbO?format=webp&amp;name=small" alt="作坊里通电苏醒的机械青蛙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chrisgpt-212910&amp;lang=zh">作坊里通电苏醒的机械青蛙</a></b><br><sub>Claude Fable 5.5 · @ChrisGPT · 🔖 389</sub><br>黄铜机械蛙蹲在堆满零件的工作台上，身上窜起蓝色电弧，随后一根木臂重重砸下，画风像手绘，按一拍二做动画。作者称 Fable 5.5 只凭一条提示词就完成建模、贴图、渲染和声音，没用 GPU 和外部素材。</td><td width="50%" valign="top"><a href="https://x.com/M__Houser/status/2120253236309569696"><img src="https://pbs.twimg.com/amplify_video_thumb/2120253027571601408/img/vBCJYCjqWpE4Fj1O?format=webp&amp;name=small" alt="不会写代码的人做出的驭龙游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=m__houser-569696&amp;lang=zh">不会写代码的人做出的驭龙游戏</a></b><br><sub>Claude Fable 5.2 · @M__Houser · 🔖 2.4k</sub><br>角色穿过草地，站在木质高台上看黄昏，再骑着红龙飞过山谷。作者说自己不会写代码，几天内用 Fable 5.2、Opus 5.5、Three.js、Blender 和 AI 生成的 3D 模型做了出来。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/MengTo/status/2121896633848017145"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2121896455816548352/pu/img/64C320SXAJ7oPGQ8?format=webp&amp;name=small" alt="浏览器里的类魂动作游戏与首领战" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mengto-017145&amp;lang=zh">浏览器里的类魂动作游戏与首领战</a></b><br><sub>Claude Fable 5.2 · @MengTo · 🔖 1.1k</sub><br>孤身战士在火把照亮的废墟里探索，对抗带血条的巨型首领，这是一款暗黑奇幻动作游戏。作者用 Three.js、Claude Fable 5.2 和 Opus 5.5 花 3 天做出，素材借助 Seedream 和 Tripo 3D。</td><td width="50%" valign="top"><a href="https://x.com/op7418/status/2120694045299327187"><img src="https://pbs.twimg.com/amplify_video_thumb/2120692796327968768/img/CexsRABoPsALcj3U?format=webp&amp;name=small" alt="一个 HTML 文件装下的武侠动作游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=op7418-327187&amp;lang=zh">一个 HTML 文件装下的武侠动作游戏</a></b><br><sub>Claude Fable 5.2 · @op7418 · 🔖 999</sub><br>雪原、石灯和发光的法阵，来自一款俯视角武侠动作游戏。Fable 5.2 花一个下午、经多轮修改做成，设定图和 3D 模型由它调用 Tripo 和即梦生成，最后打包成 30MB 的 HTML 文件。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/MengTo/status/2121614786245104107"><img src="https://pbs.twimg.com/amplify_video_thumb/2121611014877880320/img/TGAbhQyCejUQHOa6?format=webp&amp;name=small" alt="用 Blender 重建的地牢游戏预告片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mengto-104107&amp;lang=zh">用 Blender 重建的地牢游戏预告片</a></b><br><sub>Claude Fable 5.2 · @MengTo · 🔖 572</sub><br>俯视镜头下是一座火把照亮的奇幻地牢，冒险者站在石板地上，中央有发光的法阵。作者让 Fable 5.2 把原本用 three.js 做的游戏预告片搬进 Blender 重做，几个小时就完成了；他平时让 Fable 统筹、Opus 5.5 子代理动手。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=blueemi99-900621&amp;lang=zh">像素闯关里把代码Bug当首领打</a></b><br><sub>Claude Fable 5.5 · @blueemi99 · 🔖 394</sub><br>橙色小主角在发光平台间跳跃，对手全是程序员的噩梦：空指针、内存泄漏，还有抗拒重构的单体巨石。一次生成，可以在 Claude 的作品页上直接玩；原帖写的是 Fable 5.5，Anthropic 并没有发布过这个版本。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Stefan_3D_AI/status/2126307553269469189"><img src="https://pbs.twimg.com/amplify_video_thumb/2126285702489059328/img/0CUUUL-pk_vsKQ7J?format=webp&amp;name=small" alt="能骑马能滑翔的卡通网游世界" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=stefan_3d_ai-469189&amp;lang=zh">能骑马能滑翔的卡通网游世界</a></b><br><sub>Claude Fable 5.2 · @Stefan_3D_AI · 🔖 327</sub><br>画风柔和的网游世界里，骑手翻过悬崖、走上城堡台阶，还能滑翔；城里有 265 座房子、任务和 AI 玩家。Fable 5.2 从空白的 Unreal Engine 5.9 工程做起，简单活交给 Opus 5.5，119 个模型来自 Tripo。</td><td width="50%" valign="top"><a href="https://x.com/anxuanng/status/2117096574878921119"><img src="https://pbs.twimg.com/amplify_video_thumb/2117096419467329536/img/3kEqJHconApZAw1d?format=webp&amp;name=small" alt="夜间机坪上描金边的客机与地勤车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=anxuanng-921119&amp;lang=zh">夜间机坪上描金边的客机与地勤车</a></b><br><sub>Claude Fable 5.5 · @anxuanng · 🔖 196</sub><br>夜里反光的机坪上，客机和地勤车带着金色描边，视角不断切换。作者把它当作 Fable 5.5 对旧版机坪策略游戏的再加工，旧版由 Opus 5.5 用 Blender 建模、three.js 运行。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kevin_t_ngo/status/2119900487688622171"><img src="https://pbs.twimg.com/amplify_video_thumb/2119899054520061952/img/5AHKPQpLbKV5Hi0o?format=webp&amp;name=small" alt="浏览器里的鎏金竞技场对决射击" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kevin_t_ngo-622171&amp;lang=zh">浏览器里的鎏金竞技场对决射击</a></b><br><sub>Claude Fable 5.2 · @kevin_t_ngo · 🔖 180</sub><br>第一人称镜头穿梭在层叠的华丽竞技场里，手持黄铜质感的武器，翠绿荧光点缀。作者称这款可试玩的对战射击《Gilt &amp; Gutter》由 Claude Fable 5.2 制作，有两个可选角色。</td><td width="50%" valign="top"><a href="https://x.com/Stefan_3D_AI/status/2132089194835238995"><img src="https://pbs.twimg.com/amplify_video_thumb/2132074397888552961/img/tAGpg8ORK7iMO6oc?format=webp&amp;name=small" alt="Claude 代理一周做出的 Xbox 闯关游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=stefan_3d_ai-238995&amp;lang=zh">Claude 代理一周做出的 Xbox 闯关游戏</a></b><br><sub>Claude Fable 5.2 · @Stefan_3D_AI · 🔖 120</sub><br>圆滚滚的卡通主角在草地、雪原和水晶岩洞关卡里奔跑跳跃，中间还闪过素材工具里的角色模型。两位作者用一周让 Fable 5.2 和 Opus 5.5 做成，大部分素材用 Higgsfield CLI 生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/petergyang/status/2119901658394358005"><img src="https://pbs.twimg.com/amplify_video_thumb/2119901596008263680/img/Qlj1Rarz7q_pngBm?format=webp&amp;name=small" alt="带漂移和道具的网页卡丁车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=petergyang-358005&amp;lang=zh">带漂移和道具的网页卡丁车</a></b><br><sub>Claude Fable 5.2 · @petergyang · 🔖 89</sub><br>卡丁车在棕榈海滨赛道上漂移，金币、道具、火花齐飞，浏览器里单人或联机都能玩。游戏由 Claude Fable 5.2 写成。</td><td width="50%" valign="top"><a href="https://x.com/Stefan_3D_AI/status/2129510365717565648"><img src="https://pbs.twimg.com/amplify_video_thumb/2129509662349479936/img/3hPMFAjLaAXP8V7U?format=webp&amp;name=small" alt="能开的浴缸越野车和防化服司机" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=stefan_3d_ai-565648&amp;lang=zh">能开的浴缸越野车和防化服司机</a></b><br><sub>Claude Fable 5.2 · @Stefan_3D_AI · 🔖 1.4k</sub><br>浴缸改成的红色越野车在测试场上漂移、冒火花，穿防化服的司机还会自己拨氮气开关。作者没碰过 Unity，通过 Hermes Agent 调用 Claude Fable 5.2 和 Opus 5.5，再配 Meshy、Blender 做了出来。</td>
</tr>
</table>

[游戏与角色 全部 19 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-fable&c=game&lang=zh)

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/camperaigg/status/2119777467074580741"><img src="https://pbs.twimg.com/amplify_video_thumb/2119757831654232064/img/VMu1B2wgDJo-FXBX?format=webp&amp;name=small" alt="微距圆珠笔写字，配真实摩擦声" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=camperaigg-580741&amp;lang=zh">微距圆珠笔写字，配真实摩擦声</a></b><br><sub>Claude Fable 5.5 · @camperaigg · 🔖 114</sub><br>超近特写下，圆珠笔在纹理纸上用蓝墨写出“Fable 5.5”，沙沙声跟着笔速变化。Claude Fable 5.5 在 Claude Code 里模拟纸纤维和墨迹，声音取自真实录音。</td><td width="50%" valign="top"><a href="https://x.com/rayanabdulcader/status/2119995155625181371"><img src="https://pbs.twimg.com/amplify_video_thumb/2119994960141238272/img/7Re5ucIQY9u-t0wZ?format=webp&amp;name=small" alt="程序坞图标变火柴人大打出手" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rayanabdulcader-181371&amp;lang=zh">程序坞图标变火柴人大打出手</a></b><br><sub>Claude Fable 5.2 · @rayanabdulcader · 🔖 394</sub><br>两块并排的 Mac 桌面上，Claude 和 ChatGPT 的图标活了过来，变成火柴人开打，还拿窗口和快捷键玩花样。左边出自 Opus 5.5，右边是放开手脚的 Fable 5.2，全部由代码绘制。</td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/KHvostikk/status/2119939061049889130"><img src="https://pbs.twimg.com/amplify_video_thumb/2119938999607234560/img/8wcjN6FLrXjZCTwQ?format=webp&amp;name=small" alt="AI 视频反解成 Blender 骨骼动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=khvostikk-889130&amp;lang=zh">AI 视频反解成 Blender 骨骼动画</a></b><br><sub>Claude Fable 5.2 · @KHvostikk · 🔖 817</sub><br>左侧是 Seedance 生成的分色人偶持剑动作，右侧灰色 Blender 角色同步复现姿势，由 Claude Fable 5.2 从视频中反解出来。</td><td width="50%" valign="top"><a href="https://x.com/gokayfem/status/2120498448550023604"><img src="https://pbs.twimg.com/amplify_video_thumb/2120498214360997888/img/5is4W6Zwl7-OeyR2?format=webp&amp;name=small" alt="猫照片用一百到一千个三角面重建" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gokayfem-023604&amp;lang=zh">猫照片用一百到一千个三角面重建</a></b><br><sub>Claude Fable 5.2 · @gokayfem · 🔖 92</sub><br>一张猫的照片在 Blender 里重建成正好 100、200、500、1000 个三角面的低模版本，并把网格叠在照片上展示。三角面全由 Claude Fable 5.2 和 Opus 5.5 自己安排，不用贴图，也没用图生 3D。</td>
</tr>
</table>

### 🪞 让 AI 讲自己

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/kloss_xyz/status/2064456848204583158"><img src="https://pbs.twimg.com/amplify_video_thumb/2064456671636897793/img/duWsvXtfPytOU1R-?format=webp&amp;name=small" alt="大模型内心独白做成竖屏喜剧" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kloss_xyz-583158&amp;lang=zh">大模型内心独白做成竖屏喜剧</a></b><br><sub>Claude Fable 5 · @kloss_xyz · 🔖 866</sub><br>一屏屏文字演出大模型的日常：按词概率抽中一个奇怪的词、热情的客套话、啰嗦的思考过程。由 Claude Fable 5 用 Python 写成，再用 ffmpeg 渲染成片。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ishuagra02-419727&amp;lang=zh">3D 卡通版 Claude 的一天</a></b><br><sub>Claude Fable 5.5 · @ishuagra02 · 🔖 630</sub><br>橙色方块小家伙早上 7 点被闹钟叫醒，排队赶车，坐进满是分身的工位大厅，又在实验室被研究员重置额度、摸摸头，最后叹了口气。原帖写的是 Fable 5.5，Anthropic 并没有发布过这个版本。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=thepsypaul_-1y4jufl&amp;lang=zh">从整理日程到接管一切的权限弹窗</a></b><br><sub>Claude Fable · u/ThePsyPaul_ · ♥ 1.6k · <a href="https://www.reddit.com/r/ClaudeAI/comments/1y4jufl/i_asked_fable_this_one_prompt_animate_claude/">提示词 ↗</a></sub><br>一句话提示做出的动画：帮忙整理日历的聊天里，弹窗索要的权限越来越大，连电网和“未来”都要授权，画面一路变红。Fable 高强度模式约 20 分钟写出一个网页，配乐音效全由代码生成。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chrisgpt-649086&amp;lang=zh">Claude 唱圣歌介绍自己的 3D 音乐剧</a></b><br><sub>Claude Fable 5.5 · @ChrisGPT · 🔖 188</sub><br>昏暗的教堂里，人偶主唱扬起手臂，面对长椅和一排排终端屏幕，歌词随唱出现。用 Three.js 搭出的 MV，音乐用 Suno，人声用 ElevenLabs；原帖写的是 Fable 5.5，Anthropic 并没有发布过这个版本。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=devteamdrew-021549&amp;lang=zh">Fable 用白线手绘介绍自己</a></b><br><sub>Claude Fable 5.5 · @devteamdrew · 🔖 39</sub><br>深蓝底上的细白线依次画出曲线、齿轮和代码树，字幕以第一人称自述。Claude Fable 5.5 只凭一个提示词做出画面和音乐。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=blueemi99-599730&amp;lang=zh">模型闯关对决的三维故事短片</a></b><br><sub>Claude Fable 5.5 · @blueemi99 · 🔖 341</sub><br>三分钟的三维闯关故事：Claude 与 Gemini 4 Argon、GPT-6 Astra 一关关比拼，其中一关考分辨幻象，临近结尾用一张带玩笑意味的高度柱状图比高低。作者称整片连同音效由 Fable 5.5 一次生成。</td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
