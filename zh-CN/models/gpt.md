# GPT

[← 全部模型](../../README.zh-CN.md) · [English](../../models/gpt.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=gpt&lang=zh)

> OpenAI 的旗舰模型，在 ChatGPT 和 Codex 里写动画代码。官方称动作更自然、更贴着分镜走，还能自己看、自己听做出来的成品。

| | |
|---|---|
| **最新版本** | 6.3 Astra |
| **发布时间** | 2026-12-11 |
| **状态** | 可用 |
| **厂商** | OpenAI |
| **哪里能用** | ChatGPT 和 Codex（Plus 只能用 Light、Medium 两档强度）；API gpt-6.3-astra |
| **价格** | API 每百万 token 输入 $8、输出 $40；更便宜的 GPT-6.2 Sol 是 $2 / $10 |

输入超过 272K token 时，价格升到每百万输入 $16、输出 $60。

## GPT 提示词怎么写

**公式**

```text
目标：[观众该看懂什么、感受到什么]
格式：[时长] 秒，[1920x1080 / 1080x1920]，[帧率] fps，MP4
技术：[Remotion / canvas / Blender]（如果只是举例，请写明）
分镜：
0-[a] 秒：[出现什么]，怎么动：[路径、速度、重量感]
[a]-[结尾] 秒：[…]
画面文字（原样）："[…]"
画面风格：[配色、字体、光线、镜头]
检查：渲染后看帧间动作（[例如脚踩地不打滑]），改好再导出。
照这样做不到的地方，先问我，不要自己换方案。
```

**要这样写**

- 写清东西怎么动，而不只是画面里有什么。
- WebGL、Blender 如果只是随口举例，要说明不是硬性要求。
- 它能看到渲染结果时，让它检查帧间动作，比如脚落地后到迈下一步前不能滑动。
- 让它长时间自己跑时，说清怎么验收；做法可以让它换着试，但想改交别的结果，得先问你。
- 沿用旧提示词时，把笼统的风格、前端规定一条条删掉试试，真正的要求保留。

**别这样写**

- 把旧的一大段前端风格规定原样叠在需求上。
- 小改动也开 Persistent 持续模式，token 消耗可能大得多。
- 只是举例的工具，写得像硬性要求。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**写清每个部件怎么动，最后给一条具体的帧间检查。**

```text
Goal: show 8-year-olds how a zipper works.
Format: 15 s, 1080x1080, 30 fps, MP4. Canvas is fine; Three.js is only an option, not a requirement.
Storyboard:
0-3 s: a closed zipper fills the frame; the slider moves down and the teeth part behind it.
3-9 s: zoom in on three teeth; each has a bump that nests into the hollow of the next tooth on the other side.
9-13 s: the slider climbs back, drawn see-through, its Y-shaped channel pressing the two rows together.
13-15 s: zipped; hold.
On-screen text: "Bump" / "Hollow" / "The slider squeezes them in"
Check between frames: teeth must never pass through each other.
```

[官方提示指南 ↗](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra) · [GPT ↗](https://developers.openai.com/api/docs/models/gpt-6.3-astra)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 画出轨迹的混沌双摆

颜色全部写死（橙球、白杆、蓝色轨迹、黑底），剩下要解决的只有物理。

```text
Make a video of a double pendulum with orange balls and white rods on a black background. Animate the pendulum swinging in a chaotic motion, and show blue lines tracing its path.
```

<details><summary>中文译文</summary>

```text
做一段黑色背景上的双摆视频，小球为橙色、连杆为白色。让摆做混沌运动，并用蓝线画出它的轨迹。
```

</details>

<sub>[Generative Manim benchmark and datasets](https://github.com/marcelo-earth/generative-manim/blob/1c29130b516ffa492914b63be3049a6c92716a1d/datasets/physics-01.jsonl#L4) · [Apache-2.0](https://github.com/marcelo-earth/generative-manim/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 光线穿过两种透镜发生折射

凸透镜和凹透镜放进同一段视频对照，并给每类元素指定颜色。

```text
Create a video showing light rays passing through a convex and a concave lens on a black background. Show how the rays bend as they pass through the lenses. Use purple for the rays and yellow for the lenses.
```

<details><summary>中文译文</summary>

```text
做一段视频：黑色背景上，光线分别穿过一个凸透镜和一个凹透镜，展示光线经过透镜时如何弯折。光线用紫色，透镜用黄色。
```

</details>

<sub>[Generative Manim benchmark and datasets](https://github.com/marcelo-earth/generative-manim/blob/1c29130b516ffa492914b63be3049a6c92716a1d/datasets/physics-01.jsonl#L36) · [Apache-2.0](https://github.com/marcelo-earth/generative-manim/blob/main/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 用上升水面讲环面上的莫尔斯理论

把受众和数学定义说清，要求动手前先验证参数化，并让每种颜色都有含义。

```text
Create a 75-100 second cinematic 3D explainer of Morse theory through a vertically oriented torus and a rising horizontal waterline. This topic is new to our repo.
Teach an ambitious undergraduate who knows derivatives but not topology. Define sublevel sets M_a={p in T^2:h(p)<=a}, critical points, index, and Euler characteristic. Use a genuine Morse height with FOUR isolated critical points, not the degenerate height of a horizontal donut. Mathematically verify a parametrization and the four critical heights and indices before implementation. Show disk -> cylinder -> punctured torus -> closed torus as successive sublevel surfaces. Explain that the topology changes at critical levels, with Euler characteristic 1-2+1=0. Distinguish the topology of the surface sublevel set from the liquid volume and from the number of boundary curves.
Art direction: midnight blue background, luminous teal and cyan surface mesh, warm gold scanning plane, coral critical points, violet saddles. Shape and motion carry the explanation. Use ambitious but purposeful camera orbits, slow push-ins at saddles, pullbacks to restore orientation, color transitions encoding the included surface, and beautifully legible fixed on-screen LaTeX formulas. Preserve a clean hierarchy and large negative space. One main formula at a time. Use actual MathTex, 3D geometry and evolving cross-sections; no walls of text or generic slides. End with a strong view of the entire torus and the Morse relation chi(T^2)=m_0-m_1+m_2=1-2+1=0. No narration required.
Use your local Python interpreter for numerical verification and Manim API inspection if needed. Installed Manim CE is 0.20.1. Research primary references where necessary. Return a complete working scene for 1920x1080 at 60fps; use efficient surfaces to keep rendering practical.
```

<details><summary>中文译文</summary>

```text
用一个竖直放置的环面和一条上升的水平水位线，做一支 75-100 秒的电影感三维莫尔斯理论讲解片。这个主题在我们仓库里还是新的。
讲给一位懂导数、不懂拓扑、但肯钻研的本科生听。定义下水平集 M_a={p in T^2:h(p)<=a}、临界点、指标和欧拉示性数。使用一个真正的、恰有四个孤立临界点的莫尔斯高度函数，而不是水平放置的甜甜圈那种退化高度。实现之前，先用数学方法验证参数化以及四个临界高度和指标。依次展示作为下水平集曲面的圆盘 -> 圆柱 -> 挖孔环面 -> 闭合环面。解释拓扑在临界高度处发生变化，欧拉示性数为 1-2+1=0。分清曲面下水平集的拓扑，它和液体体积、边界曲线条数不是一回事。
美术指导：午夜蓝背景，发光的青蓝色曲面网格，暖金色扫描平面，珊瑚色临界点，紫色鞍点。讲解主要靠形状和运动。使用大胆但有目的的相机环绕、在鞍点处缓慢推近、拉远以重新建立方位、用颜色过渡表示已纳入的曲面，以及固定在屏幕上、清晰漂亮的 LaTeX 公式。保持干净的层级和大面积留白。一次只放一个主公式。使用真正的 MathTex、三维几何和不断演变的截面；不要大段文字墙，也不要通用幻灯片。结尾给出整个环面和莫尔斯关系式 chi(T^2)=m_0-m_1+m_2=1-2+1=0 的有力画面。不需要旁白。
如有需要，用本地 Python 解释器做数值验证和 Manim API 检查。已安装的 Manim CE 版本是 0.20.1。必要时查阅一手资料。交付一个完整可运行的场景，1920x1080、60fps；使用高效的曲面，让渲染保持可行。
```

</details>

<sub>[Math-To-Manim showcase and prompts](https://github.com/HarleyCoops/Math-To-Manim/blob/121600d0b3236bfc81f6dd791e2a1ea56eea08a2/docs/prompts/astra-morse-torus.md?plain=1#L1-L4) · [MIT](https://github.com/HarleyCoops/Math-To-Manim/blob/main/LICENSE) · 提示词摘自来源，只删掉了一处原作者电脑上的解释器路径，另附译文。</sub>

### 把多项式证明雕成三维地形

精确数学、六拍结构、硬性制作约定和验收清单一起写，「做完了」可以逐条核对。

```text
# ERDŐS 1038 — THE POTENTIAL LANDSCAPE

Use the complete GPT-5.6 Sol film pipeline to create a gorgeous,
mathematically faithful explanation of the proposed complete solution to
Erdős Problem 1038.

The problem. Let \(f\) range over all nonconstant monic real polynomials
whose roots, counted with multiplicity, lie in \([-1,1]\):
\[
f(x)=\prod_{j=1}^{n}(x-r_j),\qquad r_j\in[-1,1].
\]
Determine the infimum and supremum of
\[
E_f=\{x\in\mathbb R:|f(x)|<1\},\qquad |E_f|.
\]

The answer the film must earn is
\[
\inf_f |E_f|=L=1.834430475762661\ldots,
\qquad
\sup_f |E_f|=2\sqrt{2}.
\]
The lower value is not attained by any finite polynomial. It is the exact
number \(L=\Lambda(q_*)\), where \(q_*\) is the unique certified minimizer
described below. The upper value is attained exactly by
\[
f(x)=(x^2-1)^m,\qquad m\ge1.
\]

Use the proof's actual potential-theoretic spine. Introduce
\[
\mu_f=\frac1n\sum_{j=1}^{n}\delta_{r_j}
\]
and transform the polynomial into
\[
V_{\mu_f}(x)
=\int\log|x-t|\,d\mu_f(t)
=\frac1n\log|f(x)|.
\]
Therefore
\[
E_f=\{x:V_{\mu_f}(x)<0\}.
\]
Make this the central visual mechanism: roots become physical sources,
\(V_{\mu_f}\) becomes a sculpted 3D landscape, level \(0\) becomes a
translucent plane, and the footprint below it is exactly \(E_f\).

Visualize simultaneous component atomization. Root mass in each sublevel
component collapses to its barycentre. The potential outside rises, so the
negative region cannot grow:
\[
E_{\widetilde\mu}\subseteq E_\mu.
\]
Show an actual geometric before-and-after transformation.

Morph the finite atoms into the one-cut limiting measure
\[
\mu_q=A(q)\delta_{-1}+
\frac{t+1-2A(q)s(q)}
{\pi(t+1)\sqrt{(t-a(q))(1-t)}}
\mathbf 1_{(a(q),1)}\,dt,
\]
where
\[
H(q)=\frac{2q}{(1+q)^2},\qquad
s(q)=\frac{1-q}{1+q},\qquad
A(q)=\frac{\log H(q)}{\log q}.
\]
Give the endpoint atom and continuous density different but coherent 3D
forms.

Build
\[
\Lambda(q)=H(q)\left(
u_-(q)+u_-(q)^{-1}
-u_+(q)-u_+(q)^{-1}
\right)
\]
as a physical raised curve or valley. Travel along it and isolate
\[
0.025715536866527<q_*<0.025715536866528
\]
before revealing
\[
1.834430475762661<L<1.834430475762662.
\]
Explain that global comparison, circle rearrangement, and uniform parameter
certificates prove no finite root configuration can do better. The enclosure
is certified by directed outward interval arithmetic, not a sampled graph.
Do not imply that the scalar plot alone proves global optimality.

For the opposite extreme, transform the scene into equal endpoint masses at
\(-1\) and \(1\). Show that
\[
f(x)=(x^2-1)^m
\]
reduces the condition to
\[
|x^2-1|<1
\]
and gives width \(2\sqrt{2}\). Contrast the attained maximum with the
unattained lower limit in the final tableau.

Beat plan:

1. "The question has a shape." Introduce roots and \(E_f\).
2. "A polynomial becomes terrain." Reveal the potential, zero plane, and
   below-zero footprint.
3. "Collapse without expansion." Animate atomization and
   \(E_{\widetilde\mu}\subseteq E_\mu\).
4. "The limiting one-cut shape." Morph atoms into endpoint mass plus density.
5. "The certified floor." Travel along \(\Lambda(q)\), mark \(q_*\), reveal
   \(L\), state non-attainment, and name the certificate boundary.
6. "The opposite extreme." Expand to the endpoint-root maximizer and finish
   with both extremal values.

Hard production contract:

- Produce one self-contained Manim `ThreeDScene`, 60–90 seconds.
- It must read as true 3D. Class inheritance alone does not count. Use
  meaningful depth, raised root pillars or wells, a genuine potential surface
  or extruded ribbon, a translucent zero plane, a sculpted one-cut density,
  and a raised \(\Lambda(q)\) valley.
- Use at least four perspective-changing calls to `move_camera()` or
  `set_camera_orientation()` so parallax is unmistakable. Never call
  `.animate` on `self.camera`.
- Set every frame to archival off-white near `#f3ecd8`. Use dark sepia
  `#241a12` for text and axes, with muted oxide red, verdigris, indigo, and
  old gold accents.
- Do not use a starfield, stars, black background, cosmic void, nebula, or
  deep-space motif. Do not flash through a dark fallback between scenes.
- All displayed mathematics must use complete valid LaTeX. Build important
  formulas from addressable `MathTex` parts.
- Headline before symbols. Zoom into the active term or 3D object, then pull
  back to restore context and create whitespace.
- Keep at most one headline or two short text blocks visible. Replace
  captions; never stack them.
- Geometry must carry the argument; do not place paragraphs on screen.
- Keep labels readable at a 720-pixel-wide README size.
- End on a strong off-white 3D master frame containing the potential
  landscape, certified lower value, and endpoint-root maximum.

Render and inspect the film. Record frame/contact-sheet evidence and any
repairs in `review.json`. The result is acceptable only when:

- the background remains off-white throughout with no stars or dark flashes;
- perspective, depth, and parallax make the film unmistakably 3D;
- the zero plane and potential surface make \(E_f\) geometrically legible;
- atomization, \(\Lambda(q)\), the certified enclosure, non-attainment,
  \(2\sqrt{2}\), and \((x^2-1)^m\) appear accurately;
- every formula fits with complete LaTeX;
- camera pull-backs create whitespace;
- the final frame works as a README showcase image.
```

<details><summary>中文译文</summary>

```text
# ERDŐS 1038——势能地形

使用完整的 GPT-5.6 Sol 影片流水线，为 Erdős 第 1038 号问题所提出的完整解答做一段华丽且数学上忠实的讲解。

问题。设 \(f\) 取遍所有非常数、首一、实系数、且根（按重数计）都位于 \([-1,1]\) 内的多项式：
\[
f(x)=\prod_{j=1}^{n}(x-r_j),\qquad r_j\in[-1,1].
\]
求下式的下确界和上确界：
\[
E_f=\{x\in\mathbb R:|f(x)|<1\},\qquad |E_f|.
\]

影片必须让观众信服地得到的答案是
\[
\inf_f |E_f|=L=1.834430475762661\ldots,
\qquad
\sup_f |E_f|=2\sqrt{2}.
\]
下界不被任何有限次多项式取到。它是精确的数 \(L=\Lambda(q_*)\)，其中 \(q_*\) 是下文描述的唯一经过认证的极小点。上界恰好由下式取到：
\[
f(x)=(x^2-1)^m,\qquad m\ge1.
\]

沿用证明本身的位势论主干。引入
\[
\mu_f=\frac1n\sum_{j=1}^{n}\delta_{r_j}
\]
并把多项式转化为
\[
V_{\mu_f}(x)
=\int\log|x-t|\,d\mu_f(t)
=\frac1n\log|f(x)|.
\]
因此
\[
E_f=\{x:V_{\mu_f}(x)<0\}.
\]
把它做成核心视觉机制：根变成实体的源，\(V_{\mu_f}\) 变成雕塑般的三维地形，\(0\) 水平面变成半透明平面，它下方的投影正是 \(E_f\)。

可视化各分量同时原子化。每个下水平集分量里的根质量收缩到其重心。外部的位势升高，所以负值区域不会变大：
\[
E_{\widetilde\mu}\subseteq E_\mu.
\]
展示一个真实的几何前后对比变换。

把有限个原子渐变成单割极限测度
\[
\mu_q=A(q)\delta_{-1}+
\frac{t+1-2A(q)s(q)}
{\pi(t+1)\sqrt{(t-a(q))(1-t)}}
\mathbf 1_{(a(q),1)}\,dt,
\]
其中
\[
H(q)=\frac{2q}{(1+q)^2},\qquad
s(q)=\frac{1-q}{1+q},\qquad
A(q)=\frac{\log H(q)}{\log q}.
\]
让端点原子和连续密度呈现不同但协调的三维形态。

构造
\[
\Lambda(q)=H(q)\left(
u_-(q)+u_-(q)^{-1}
-u_+(q)-u_+(q)^{-1}
\right)
\]
作为一条实体隆起的曲线或山谷。沿着它前行，锁定
\[
0.025715536866527<q_*<0.025715536866528
\]
然后才揭示
\[
1.834430475762661<L<1.834430475762662.
\]
解释全局比较、圆周重排和一致参数认证证明了任何有限根配置都无法做得更好。这个包围区间由向外定向舍入的区间算术认证，而不是来自采样作图。不要暗示单凭这张标量图就能证明全局最优。

对于另一个极端，把场景变换为 \(-1\) 和 \(1\) 两个端点上的等质量。展示
\[
f(x)=(x^2-1)^m
\]
把条件化简为
\[
|x^2-1|<1
\]
并给出宽度 \(2\sqrt{2}\)。在最后的定格画面中对比可取到的最大值和取不到的下限。

节拍规划：

1. “问题有了形状。”引入根和 \(E_f\)。
2. “多项式变成地形。”揭示位势、零平面和零下投影。
3. “收缩但不扩张。”动画展示原子化和 \(E_{\widetilde\mu}\subseteq E_\mu\)。
4. “极限单割形状。”原子渐变为端点质量加密度。
5. “认证过的底线。”沿 \(\Lambda(q)\) 行进，标出 \(q_*\)，揭示 \(L\)，说明它取不到，并指明认证的边界。
6. “另一个极端。”展开到端点根的极大者，以两个极值收尾。

硬性制作约定：

- 产出一个自包含的 Manim `ThreeDScene`，时长 60-90 秒。
- 必须看起来是真三维。仅靠类继承不算数。要有有意义的纵深、隆起的根柱或势阱、真实的位势曲面或挤出的缎带、半透明零平面、雕塑化的单割密度，以及隆起的 \(\Lambda(q)\) 山谷。
- 至少使用四次改变视角的 `move_camera()` 或 `set_camera_orientation()` 调用，让视差清晰可辨。绝不要在 `self.camera` 上调用 `.animate`。
- 每一帧都用接近 `#f3ecd8` 的档案米白底色。文字和坐标轴用深褐色 `#241a12`，点缀用柔和的氧化红、铜绿、靛蓝和旧金色。
- 不要用星野、星星、黑色背景、宇宙虚空、星云或深空母题。场景之间不要闪过深色的兜底画面。
- 屏幕上显示的所有数学内容都要用完整有效的 LaTeX。重要公式由可单独寻址的 `MathTex` 部件拼成。
- 先亮标题再出符号。推近到当前讨论的项或三维物体，再拉远恢复上下文、留出空白。
- 最多同时保留一个标题或两段短文字。字幕用替换的方式，绝不叠放。
- 论证必须由几何承载；不要把段落放到屏幕上。
- 标签在 720 像素宽的 README 尺寸下仍要清晰可读。
- 最后停在一个有力的米白底三维主画面上，包含位势地形、经认证的下界值和端点根的最大者。

渲染并检查影片。把抽帧/缩略图总览证据以及所有修复记录在 `review.json` 中。只有满足以下条件，结果才算合格：

- 全程背景保持米白，没有星星或深色闪帧；
- 透视、纵深和视差让影片毫无疑问是三维的；
- 零平面和位势曲面让 \(E_f\) 在几何上一目了然；
- 原子化、\(\Lambda(q)\)、认证包围区间、取不到、\(2\sqrt{2}\) 以及 \((x^2-1)^m\) 都准确呈现；
- 每个公式都能以完整 LaTeX 放进画面；
- 相机拉远能带出留白；
- 最后一帧能直接当 README 展示图。
```

</details>

<sub>[Math-To-Manim showcase and prompts](https://github.com/HarleyCoops/Math-To-Manim/blob/121600d0b3236bfc81f6dd791e2a1ea56eea08a2/docs/prompts/erdos-1038-off-white-3d.md?plain=1#L1-L153) · [MIT](https://github.com/HarleyCoops/Math-To-Manim/blob/main/LICENSE) · 提示词摘自来源，只删掉了一处原作者电脑上的解释器路径，另附译文。</sub>

## 社区案例（154）

### 🚀 产品发布与广告

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/RohoQinAI/status/2131908207232590311"><img src="https://pbs.twimg.com/amplify_video_thumb/2131822101715939328/img/x4_sGiLJQ5db3Kn5?format=webp&amp;name=small" alt="一道圆弧串起深圳城市名片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rohoqinai-590311&amp;lang=zh">一道圆弧串起深圳城市名片</a></b><br><sub>GPT 6.3 · @RohoQinAI · 🔖 49 · <a href="https://x.com/RohoQinAI/status/2131908207232590311">提示词 ↗</a></sub><br>同一道圆弧从客家凉帽过渡到油亮的乳鸽、电路板、黄金浮雕和亮灯的摩天轮，每一幕配一行秀气的名称。作者让 GPT-6.3 Astra 仿照热门的圆弧宣传片做深圳版，约 8 分钟完成。</td><td width="50%" valign="top"><a href="https://x.com/lb1800/status/2131726333952815340"><img src="https://pbs.twimg.com/amplify_video_thumb/2131725027926241281/img/Ekf0Vx7ybDWr3xEP?format=webp&amp;name=small" alt="黑白点红的重庆城市宣传片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lb1800-815340&amp;lang=zh">黑白点红的重庆城市宣传片</a></b><br><sub>GPT 6.3 · @lb1800 · 🔖 1 · <a href="https://x.com/lb1800/status/2131726333952815340">提示词 ↗</a></sub><br>挂着雨珠的红伞骨、贴楼穿行的单轨、江边灯火楼群旁的红色大桥，黑白画面里只留红色。GPT-6.3 Astra 按一句话要求做出这支广告质感的重庆宣传片，原帖附提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Adefola_/status/2131676620469760353"><img src="https://pbs.twimg.com/amplify_video_thumb/2131676480761417728/img/hJxhkmsEGApnO2Is?format=webp&amp;name=small" alt="豪华腕表从齿轮开始自动组装" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=adefola_-760353&amp;lang=zh">豪华腕表从齿轮开始自动组装</a></b><br><sub>GPT 6.3 · @Adefola_ · ♥ 15 · <a href="https://x.com/Adefola_/status/2131676620469760353">提示词 ↗</a></sub><br>齿轮先落进玫瑰金表壳，接着青蓝表盘、指针和表链依次飞入合体，背景是深色影棚。GPT-6.3 只凭一句很短的话就做了出来。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/shenfanlaogou/status/2131550071242281022"><img src="https://pbs.twimg.com/amplify_video_thumb/2131549926006091776/img/p3nd6-vaGaogLvZs?format=webp&amp;name=small" alt="纯代码做的竖屏冰美式广告" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=shenfanlaogou-281022&amp;lang=zh">纯代码做的竖屏冰美式广告</a></b><br><sub>GPT 6.3 · @shenfanlaogou · 🔖 23 · <a href="https://x.com/shenfanlaogou/status/2131550071242281022">提示词 ↗</a></sub><br>深色画面上先凝起水珠，随后一杯冰美式带着中文标题定格在暖色背景前。提示词只有一句话：用纯代码做一支有实拍感的竖屏广告。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/hqmank/status/2131965904611336278"><img src="https://pbs.twimg.com/amplify_video_thumb/2131965762927763456/img/HfHaeWgzjQ2LiLgb?format=webp&amp;name=small" alt="网页自动点击技能的发布短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hqmank-336278&amp;lang=zh">网页自动点击技能的发布短片</a></b><br><sub>GPT 6.3 · @hqmank · 🔖 23 · <a href="https://x.com/hqmank/status/2131965904611336278">提示词 ↗</a></sub><br>超大字号和红色点阵地球先亮出这个开源技能，光标再在 NASA 行星菜单里一步步点到土星。GPT-6.3 Astra 按帖子里公开的提示词做出这支 20 秒短片。</td><td width="50%" valign="top"><a href="https://x.com/vincentzhangzx/status/2131972847174119522"><img src="https://pbs.twimg.com/amplify_video_thumb/2131972167256649728/img/tr9mNm62kbj4WOrC?format=webp&amp;name=small" alt="瀑布刺绣与打铁花的中国短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vincentzhangzx-119522&amp;lang=zh">瀑布刺绣与打铁花的中国短片</a></b><br><sub>GPT 6.3 · @vincentzhangzx · 🔖 10 · <a href="https://x.com/vincentzhangzx/status/2131972847174119522">提示词 ↗</a></sub><br>云雾里的山间瀑布、红线与龙纹刺绣、古建旁冲天而起的打铁花，每段都有题字。创作者让 GPT-6.3 Astra 参考热议中的 Claude 宣传片，用自己的风格做一支超过它的作品，一句话直出。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/sibucho_labo/status/2131886821898678758"><img src="https://pbs.twimg.com/amplify_video_thumb/2131784640356917248/img/xGtOzxtOHyPIxXGF?format=webp&amp;name=small" alt="儿童玩具车床的设计与介绍片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=sibucho_labo-678758&amp;lang=zh">儿童玩具车床的设计与介绍片</a></b><br><sub>GPT 6.3 · @sibucho_labo · 🔖 5 · <a href="https://x.com/sibucho_labo/status/2131886821898678758">提示词 ↗</a></sub><br>彩色玩具车床带着纸筒旋转，马克笔在上面画出一圈圈色环，日文字幕讲解玩法。作者只给了一句需求，概念、详细设计和介绍视频都由 GPT-6.3 Astra 完成。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/chetaslua/status/2135152253741011212"><img src="https://pbs.twimg.com/media/HaGVjRMb0AA6FV4?format=webp&amp;name=small" alt="纯代码织出一只球鞋的广告对决" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chetaslua-011212&amp;lang=zh">纯代码织出一只球鞋的广告对决</a></b><br><sub>Claude Opus 5.6 · @chetaslua · 🔖 441 · <a href="https://x.com/chetaslua/status/2135152253741011212">提示词 ↗</a></sub><br>同一段需求，GPT Ada（上，取自 Higgsfield arena）和 Claude Opus 5.6（下）各用纯代码做 36 秒球鞋广告：毛线织成鞋面、鞋楦抽出，最后有人穿上踩实。发帖人更喜欢 Ada 的审美。</td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lanshu-085869&amp;lang=zh">代码渲染《逍遥游》鲲化为鹏</a></b><br><sub>GPT 6.3 · @lanshu · 🔖 441</sub><br>巨鱼在水下光柱间游过，大鹏掠过日照云海，配《庄子》原文和英文字幕。作者称三维画面、配乐和环境声都由 GPT-6.3 Astra 用代码写成。</td><td width="50%" valign="top"><a href="https://x.com/CuiMao/status/2131624880613577041"><img src="https://pbs.twimg.com/amplify_video_thumb/2131624287073411072/img/eBE8sRkMuJjpORux?format=webp&amp;name=small" alt="清明上河图里的三维家庭故事" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cuimao-577041&amp;lang=zh">清明上河图里的三维家庭故事</a></b><br><sub>GPT 6.3 · @CuiMao · 🔖 275</sub><br>爹还没回来，桌上为何摆了三只杯？故事从孩子这一问讲起，一路走到热闹的河埠头和全城盼着的米船，配中英字幕。GPT 6.3 在 Blender 里花约四小时建模渲染，场景约 1.5 平方公里，物体多达 9840 个。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/gavinpurcell/status/2131545110831911318"><img src="https://pbs.twimg.com/amplify_video_thumb/2131544800595959808/img/BxDRN1kCHstsQFNu?format=webp&amp;name=small" alt="动物厨师的爆米花灾难 3D 动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gavinpurcell-911318&amp;lang=zh">动物厨师的爆米花灾难 3D 动画</a></b><br><sub>GPT 6.3 · @gavinpurcell · 🔖 16</sub><br>大眼睛的浣熊主厨和兔子搭档在热闹的厨房里手忙脚乱，最后整队人都被爆米花淹没。GPT-6.3 Astra 在无界面的 Blender 里一次做成，高档位跑了约 90 分钟。</td><td width="50%" valign="top"><a href="https://x.com/pradeepXkapoor/status/2131778739776401645"><img src="https://pbs.twimg.com/amplify_video_thumb/2131777901209272320/img/xZNtNEXYXfRhn7RQ?format=webp&amp;name=small" alt="纸艺小船穿过灯笼桥的童话航程" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pradeepxkapoor-401645&amp;lang=zh">纸艺小船穿过灯笼桥的童话航程</a></b><br><sub>GPT 6.3 · @pradeepXkapoor · 🔖 1.1k · <a href="https://x.com/pradeepXkapoor/status/2131778744964845914">提示词 ↗</a></sub><br>红色纸船沿着层叠纸片做的河漂下，穿过挂灯笼的拱桥，驶进玩具般的小镇，孩子举起一颗星星。由 GPT 6.3 Astra 写代码渲染，作者称没用 Blender 和任何现成素材。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=teddyaisi-138338&amp;lang=zh">DV 质感的日式恐怖末班车</a></b><br><sub>GPT 6.2 · @teddyaisi · 🔖 776</sub><br>手持 DV 视角扫过深夜空车厢和积水车站，画面带时间戳；用 Three.js 写成，动用了 GPT Astra、Gemini、Claude 和 ElevenLabs。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gregisenberg-341854&amp;lang=zh">红伞与月夜回答人生的意义</a></b><br><sub>GPT 6.3 · @gregisenberg · 🔖 523</sub><br>问它人生的意义是什么，GPT 6.3 Astra 用一段 1080p 动画作答：隔水相望的月下城市、撑红伞的人影，配上对观众说话的衬线字幕。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/gota_bara/status/2131732145635017167"><img src="https://pbs.twimg.com/amplify_video_thumb/2131729526887755776/img/4IHuEEaGOse5agEQ?format=webp&amp;name=small" alt="大眼小蜜蜂的一分钟动画短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gota_bara-017167&amp;lang=zh">大眼小蜜蜂的一分钟动画短片</a></b><br><sub>GPT 6.3 · @gota_bara · 🔖 131 · <a href="https://x.com/gota_bara/status/2131732145635017167">提示词 ↗</a></sub><br>毛茸茸的小蜜蜂对着镜头挤眉弄眼，在花海里穿行，画面是精致的 3D 动画，还自带配乐。GPT-6.3 Astra 只拿到一句开放要求：环境自己搭，全力做出动画大厂的质感。</td><td width="50%" valign="top"><a href="https://x.com/ai_teikoku/status/2131555385811341375"><img src="https://pbs.twimg.com/amplify_video_thumb/2131555284053336064/img/M5y3h_ew6UpU9Ox-?format=webp&amp;name=small" alt="带对话气泡的三分钟奇幻漫画短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ai_teikoku-341375&amp;lang=zh">带对话气泡的三分钟奇幻漫画短片</a></b><br><sub>GPT 6.3 · @ai_teikoku · 🔖 9 · <a href="https://x.com/ai_teikoku/status/2131555385811341375">提示词 ↗</a></sub><br>床上的男孩指着窗外的黑龙，女孩荡过灯火通明的城市，整个故事用带对话气泡的漫画分镜讲完。题材、画稿、剪辑和声音都交给 GPT-6.3 Astra，只提了一句要求。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/RainG999/status/2131554335557607767"><img src="https://pbs.twimg.com/amplify_video_thumb/2131551947132145664/img/hdHEQ8XW5fBBHZ3k?format=webp&amp;name=small" alt="风暴长堤上，护火者直面金色巨神" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=raing999-607767&amp;lang=zh">风暴长堤上，护火者直面金色巨神</a></b><br><sub>GPT 6.3 · @RainG999 · 🔖 7 · <a href="https://x.com/RainG999/status/2131557488197791883">提示词 ↗</a></sub><br>披斗篷的人走在风雨中的长堤上，前方是带眼睛的金色圆环和头顶光轮的巨大神像。这部两分多钟的 3D 短片全由 GPT-6.3 Astra 用代码做成。</td><td width="50%" valign="top"><a href="https://x.com/FatherPhi/status/2131790748198821991"><img src="https://pbs.twimg.com/media/HZWj9DfbwAACEyg?format=webp&amp;name=small" alt="深海小机器人第一次看见天空" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fatherphi-821991&amp;lang=zh">深海小机器人第一次看见天空</a></b><br><sub>GPT 6.3 · @FatherPhi · 🔖 7 · <a href="https://x.com/FatherPhi/status/2131790748198821991">提示词 ↗</a></sub><br>约十分钟的带字幕故事片：深海里的小机器人 Rook 最终第一次看到天空。创作者把剩余额度全交给 GPT-6.3 Astra，让它尽全力做一支有剧情的长片，一次完成。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/TheXSami/status/2131667096740245705"><img src="https://pbs.twimg.com/amplify_video_thumb/2131666918297759745/img/CfaIRZMOM7whW-Ae?format=webp&amp;name=small" alt="不用一个字讲爱情的代码短片" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=thexsami-245705&amp;lang=zh">不用一个字讲爱情的代码短片</a></b><br><sub>GPT 6.3 · @TheXSami · 🔖 6 · <a href="https://x.com/TheXSami/status/2131667096740245705">提示词 ↗</a></sub><br>夕阳秋叶下，两个年轻人并肩坐在长椅上；后来换成撑红伞的老两口，看两道彗星般的光彼此靠近。GPT-6.3 Astra 把粒子、布料、水面和配乐全写进了一个 HTML 文件。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=raing999-412461&amp;lang=zh">行星级采矿机铲起整座山</a></b><br><sub>GPT 6.3 · @RainG999 · ♥ 11 · <a href="https://x.com/RainG999/status/2135273623359480281">提示词 ↗</a></sub><br>亮着琥珀灯的小矿车在荒凉卫星上行驶，三座山峰忽然升起，原来只是巨型斗轮铲起的矿石。GPT-6.3 Astra 按回复里分时段的提示词，用 Three.js 和 WebGL 写出这段 41 秒一镜到底短片。</td>
</tr>
</table>

[故事与短片 全部 16 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=gpt&c=story&lang=zh)

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/cfenghub/status/2131925320290943045"><img src="https://pbs.twimg.com/amplify_video_thumb/2131864622886260736/img/SB3ZgGNGix7nvuzj?format=webp&amp;name=small" alt="彗星撞地球：静帧底图加手写着色器" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cfenghub-943045&amp;lang=zh">彗星撞地球：静帧底图加手写着色器</a></b><br><sub>GPT 6.3 · @cfenghub · 🔖 36 · <a href="https://x.com/cfenghub/status/2131925320693661834">提示词 ↗</a></sub><br>彗星从太空坠下，冲进大气层烧成通红的巨石，最后炸出一团巨大火球。GPT-6.3 Astra 先生成 6 张静止背景，再靠 Python（ModernGL）和 GLSL 着色器让画面一帧帧动起来，以 4K 输出，用时约 22 分钟。</td><td width="50%" valign="top"><a href="https://x.com/PikoCosmicPanda/status/2131507544271245449"><img src="https://pbs.twimg.com/amplify_video_thumb/2131507444807598080/img/OI1TvL72x-VW8foN?format=webp&amp;name=small" alt="风暴中海怪缠上一艘船" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pikocosmicpanda-245449&amp;lang=zh">风暴中海怪缠上一艘船</a></b><br><sub>GPT 6.3 · @PikoCosmicPanda · 🔖 5</sub><br>先俯瞰一艘船驶过墨色海面，接着巨型触手在风暴中竖起，最后一只琥珀色巨眼占满画面。由 GPT-6.3 Astra 制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/camperaigg/status/2134707572410351933"><img src="https://pbs.twimg.com/amplify_video_thumb/2134707040497078272/img/EMFrW7uNCYBfzH3L?format=webp&amp;name=small" alt="雪原冰面上的北极狼追逐" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=camperaigg-351933&amp;lang=zh">雪原冰面上的北极狼追逐</a></b><br><sub>GPT 6.3 · @camperaigg · 🔖 40</sub><br>几只白狼在反光的冰面上狂奔，雪山之间挂着低低的太阳。全部由 GPT Astra 6.3 用 Three.js 写成，作者称耗时 37 分钟、花了 11.9 美元。</td><td width="50%" valign="top"><a href="https://x.com/penginzmfe/status/2131883952625664228"><img src="https://pbs.twimg.com/amplify_video_thumb/2131883906102378496/img/sMZrGPqULrpcn8U6?format=webp&amp;name=small" alt="星球上空的战机与星舰混战" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=penginzmfe-664228&amp;lang=zh">星球上空的战机与星舰混战</a></b><br><sub>GPT 6.3 · @penginzmfe · 🔖 8 · <a href="https://x.com/penginzmfe/status/2131883952625664228">提示词 ↗</a></sub><br>棱角分明的战机在大型战舰和红蓝激光之间穿插，背景是星球弧线，镜头紧追机尾。只给了一句随口的要求，GPT-6.3 Astra 一次就做出来了。</td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/kloss_xyz/status/2131917480549634217"><img src="https://pbs.twimg.com/amplify_video_thumb/2131879258838745088/img/EFidG2k5LILuMJhW?format=webp&amp;name=small" alt="一暂停就消失的噪点奔马" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kloss_xyz-634217&amp;lang=zh">一暂停就消失的噪点奔马</a></b><br><sub>GPT 6.3 · @kloss_xyz · 🔖 48 · <a href="https://x.com/kloss_xyz/status/2131917609637675395">提示词 ↗</a></sub><br>画面乍看全是彩色噪点，一播放就有骏马在奔跑，按下暂停马就不见了。作者让 GPT-6.3 Astra 反推一种爆红画风，称它九分钟就用代码做出了这支 16 秒短片。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=notjazii-515461&amp;lang=zh">大字海报与刺绣蝴蝶动效短片</a></b><br><sub>GPT 6.3 · @notjazii · 🔖 642</sub><br>超大字母绕着红色圆盘切换，像刺绣一样的蝴蝶铺满画面，接着一个立体大词在星空里扭曲划过。作者称 GPT-6.3 Astra 用约 15 分钟纯代码做完，没用任何外部素材。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/FornYapayZeka/status/2131821027994845539"><img src="https://pbs.twimg.com/amplify_video_thumb/2131820962769215488/img/sAzO-ZVGIarM6AZx?format=webp&amp;name=small" alt="蓝色独眼吉祥物串场的动效剪辑" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fornyapayzeka-845539&amp;lang=zh">蓝色独眼吉祥物串场的动效剪辑</a></b><br><sub>GPT · @FornYapayZeka · 🔖 75</sub><br>一个蓝色独眼角色穿梭在纸卡、软件窗口和发光的指纹转盘之间，整段动效节奏很快。作者用 Astra 做剪辑，并说让 Fable 当顾问时效果最好。</td><td width="50%" valign="top"><a href="https://x.com/lepadphone/status/2131492057311314319"><img src="https://pbs.twimg.com/amplify_video_thumb/2131490625912721408/img/0fYZPfIsmC5Qx91f?format=webp&amp;name=small" alt="文字隧道与旋转立体星动效短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lepadphone-314319&amp;lang=zh">文字隧道与旋转立体星动效短片</a></b><br><sub>GPT 6.3 · @lepadphone · 🔖 47</sub><br>重复的单词旋成隧道，扭曲大字衬在弹簧状圆环后面，最后一颗多面立体星在黑底上旋转。作者说 GPT-6.3 Astra 不到 4 分钟就做出这条 16 秒动效。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Leviwoyun/status/2131632369488851168"><img src="https://pbs.twimg.com/amplify_video_thumb/2131632102592708608/img/kp3woAJREAT9fafo?format=webp&amp;name=small" alt="银色叶片绕红球旋开的动效秀" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leviwoyun-851168&amp;lang=zh">银色叶片绕红球旋开的动效秀</a></b><br><sub>GPT 6.3 · @Leviwoyun · 🔖 36 · <a href="https://x.com/Leviwoyun/status/2131632369488851168">提示词 ↗</a></sub><br>镀铬叶片像涡轮花朵一样绕着红球旋开，黑底和米白底交替切换。GPT-6.3 Astra 按一个开放命题生成：把自己当动效设计师，做一段 15 秒作品集。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jun1228909-411045&amp;lang=zh">纯代码短片：从粒子波浪到光环行星</a></b><br><sub>GPT 6.3 · @jun1228909 · 🔖 29 · <a href="https://x.com/jun1228909/status/2131492617477411045">提示词 ↗</a></sub><br>30 秒短片从闪烁的粒子波浪出发，穿过炽烈的太阳，来到海面上空带光环的行星前，配有背景音乐。作者要求 GPT-6.3 Astra 放开秀实力，而且只用程序化代码，不用任何素材生成工具。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/abdulkadirkls/status/2135293909500567980"><img src="https://pbs.twimg.com/amplify_video_thumb/2135293878576074752/img/xUbHj93U6CAi0BuR?format=webp&amp;name=small" alt="从机场到清真寺的伊斯坦布尔单词片头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=abdulkadirkls-567980&amp;lang=zh">从机场到清真寺的伊斯坦布尔单词片头</a></b><br><sub>GPT 6.3 · @abdulkadirkls · 🔖 16</sub><br>开场是机场上空的飞机和黄色出租车，随后细衬线字幕依次点出土耳其烤土豆、博斯普鲁斯海峡跃起的海豚和白色渡轮，最后停在夕阳下郁金香环绕的清真寺。作者先用 Claude Opus 5.6 打磨提示词，再交给 GPT-6.3 Astra 生成。</td><td width="50%" valign="top"><a href="https://x.com/baran__robin/status/2131832887301329112"><img src="https://pbs.twimg.com/amplify_video_thumb/2131832739468840960/img/R9wm6EQNQRE1HRSz?format=webp&amp;name=small" alt="AI 用大字动效做自我介绍" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=baran__robin-329112&amp;lang=zh">AI 用大字动效做自我介绍</a></b><br><sub>GPT 6.3 · @baran__robin · 🔖 148 · <a href="https://x.com/baran__robin/status/2131832887301329112">提示词 ↗</a></sub><br>立体大字、烟雾质感和滑动色块，在 30 秒里展示模型自己的本事。给 GPT-6.3 Astra 的全部要求就是帖里那一句自我介绍指令。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Suzacque/status/2131677079234339094"><img src="https://pbs.twimg.com/amplify_video_thumb/2131676738891796480/img/SvIsO0XGfAG42bTy?format=webp&amp;name=small" alt="一列火车一路飞驰，周围世界轮番切换" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=suzacque-339094&amp;lang=zh">一列火车一路飞驰，周围世界轮番切换</a></b><br><sub>GPT 6.3 · @Suzacque · 🔖 5 · <a href="https://x.com/Suzacque/status/2131677079234339094">提示词 ↗</a></sub><br>列车始终沿着铁轨前行，四周从云上高架切到像素世界、海底铁桥、霓虹城市再到太空，镜头又快又猛。由 GPT-6.3 Astra 在作者自建的 Codex 视频流程里做成。</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1vbSKzHEkw/"><img src="https://i1.hdslb.com/bfs/archive/83d20928992c149370d004e4fec63179de093224.jpg@640w.webp" alt="四模型同题：天文钟、瓶中海、纸鹤" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1vbskzhekw&amp;lang=zh">四模型同题：天文钟、瓶中海、纸鹤</a></b><br><sub>Claude Opus 5.6 · @是科学吖 · 🔖 3</sub><br>两分钟纯代码对决：Opus 5.6、Opus 5.5、Fable 5.2 和 GPT-6.3 Astra 按 max 档分别写单文件离线网页，题目是宋代水运天文钟、瓶中风暴和自己折成的纸鹤。出题和剪辑的也是 Opus 5.6；片中列出用时与花费（它三题约 81 分钟、估算 25.9 美元）。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/jaimintf/status/2135147743366857013"><img src="https://pbs.twimg.com/amplify_video_thumb/2135147642653216768/img/K1mv_53L8f-FHS6A?format=webp&amp;name=small" alt="三个模型按同一提示词做引导动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jaimintf-857013&amp;lang=zh">三个模型按同一提示词做引导动画</a></b><br><sub>Claude Opus 5.6 · @jaimintf · 🔖 802 · <a href="https://x.com/jaimintf/status/2135149226640470346">提示词 ↗</a></sub><br>三台手机样机并排，对比 Fable 5.2、GPT 6.3 Astra 和 Opus 5.6 按同一提示词做的开屏和引导页动画，小物件纷纷落入画面，全部由代码生成。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ai_masaou-697600&amp;lang=zh">四个模型同题做演示的四宫格对比</a></b><br><sub>Claude Opus 5.6 · @AI_masaou · 🔖 11</sub><br>两分钟四宫格：Sonnet 5.6、Opus 5.6、Opus 5.5 和 GPT-6.3 Astra 用相同提示词做“黎明前的高速公路”动画、3D 格斗游戏、网游官网、寿司店等演示，发帖人认为 Opus 5.6 明显最强。</td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=omarsar0-801925&amp;lang=zh">用两种 bat 讲透大模型注意力</a></b><br><sub>GPT 6.3 · @omarsar0 · 🔖 148 · <a href="https://x.com/omarsar0/status/2131836634903801925">提示词 ↗</a></sub><br>词元、向量和查询箭头一步步动起来，展示上下文如何决定 bat 指蝙蝠还是球棒。GPT-6.3 Astra 根据一条简短要求做出整支讲解片。</td><td width="50%" valign="top"><a href="https://x.com/nicekate8888/status/2131603301489864815"><img src="https://pbs.twimg.com/amplify_video_thumb/2131602388645728256/img/MluHeobzZePNXA1_?format=webp&amp;name=small" alt="逆向还原《兰亭序》的运笔" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nicekate8888-864815&amp;lang=zh">逆向还原《兰亭序》的运笔</a></b><br><sub>GPT 6.3 · @nicekate8888 · 🔖 152</sub><br>长卷上的字一笔笔写出来，再单独拆解「永」字五次落笔的顺序和时间。GPT-6.3 Astra 根据一张静止的字帖反推运笔，「永」字墨迹重合度做到 89.19%。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/CrazyKaomei/status/2131632746955210886"><img src="https://pbs.twimg.com/amplify_video_thumb/2131632379336990720/img/BC9nZFrjc_rWqIEJ?format=webp&amp;name=small" alt="纯代码解说片：金库、头版和军阵" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=crazykaomei-210886&amp;lang=zh">纯代码解说片：金库、头版和军阵</a></b><br><sub>GPT 6.3 · @CrazyKaomei · 🔖 143</sub><br>带激光线的立体金库、钉在线索板上的报纸头版、被合围的军阵图，展示作者开源的解说视频 Skill。这次用 GPT-6.3 Astra 跑，画面靠 Three.js 和 Canvas 代码画出。</td><td width="50%" valign="top"><a href="https://x.com/gabrielchua/status/2122772868270579949"><img src="https://pbs.twimg.com/amplify_video_thumb/2122772170048946176/img/mJufzWpUxRjvWWw6?format=webp&amp;name=small" alt="GPT 讲解如何复刻整个新加坡" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gabrielchua-579949&amp;lang=zh">GPT 讲解如何复刻整个新加坡</a></b><br><sub>GPT 6.2 · @gabrielchua · 🔖 83</sub><br>GPT-6.2 Astra 给自己做的新加坡 1:1 复刻拍了支两分钟讲解片：街区地图、12 万多盏路灯、在 Slack 里汇报进度的一群智能体。整个项目用了 100 多个 Codex 线程，跑了 100 多个小时。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/KevinVaghasiya5/status/2131762067904643442"><img src="https://pbs.twimg.com/amplify_video_thumb/2131761719878045696/img/4iSbNxGt72fAr0VI?format=webp&amp;name=small" alt="大字幕写实 3D 科普短视频" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kevinvaghasiya5-643442&amp;lang=zh">大字幕写实 3D 科普短视频</a></b><br><sub>GPT 6.3 · @KevinVaghasiya5 · 🔖 78</sub><br>竖屏科普讲房子怎么浮起来：写实 3D 画面依次是水上的房子、泳池上方的混凝土块、带向上箭头的船体剖面、锚固桩和软管线，配粗大字幕。作者参照热门 3D 科普视频，用 GPT-6.3 Astra、Blender 和 ElevenLabs 做成，并在回复里放出 Skill。</td><td width="50%" valign="top"><a href="https://x.com/CrazyKaomei/status/2132311549654229183"><img src="https://pbs.twimg.com/amplify_video_thumb/2132311014675013632/img/fCpllU9ATmAB4L6D?format=webp&amp;name=small" alt="纯代码复刻热门科普频道画风" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=crazykaomei-229183&amp;lang=zh">纯代码复刻热门科普频道画风</a></b><br><sub>GPT 6.3 · @CrazyKaomei · 🔖 270</sub><br>混剪从三维古罗马广场跳到飞越北极的夜航、蓝图平面图、坎尼会战示意图和 Transformer 层结构图，每段模仿一种科普频道的画风，最后停在一整面风格样片墙上。这是作者开源讲解视频 Skill 的演示，由 GPT-6.3 Astra 纯代码渲染。</td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Jimosax/status/2132180309798183023"><img src="https://pbs.twimg.com/amplify_video_thumb/2132179645202345984/img/P5L839HZWjBZXhxb?format=webp&amp;name=small" alt="从 1848 年老照片复原辛辛那提河岸" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jimosax-183023&amp;lang=zh">从 1848 年老照片复原辛辛那提河岸</a></b><br><sub>GPT 6.3 · @Jimosax · 🔖 966</sub><br>只给了一张 1848 年的老照片，一群 GPT-6.3 Astra 智能体自己写出显卡路径追踪渲染器和物理声音引擎，重建了码头、蒸汽船和街道，没用视频模型，也没用 Blender。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aravsrinivas-702097&amp;lang=zh">旅行者一号从发射到星际空间</a></b><br><sub>GPT 6.3 · @AravSrinivas · 🔖 58</sub><br>两分钟纪录片式飞行：掠过木星、穿过土星环的碎冰，直到“暗淡蓝点”，配带日期的字幕。Perplexity Computer 里的 Astra 6.3 与 Opus 5.6 多智能体写出 C++/Vulkan 光追渲染器，还把真实的等离子波录音做进配乐。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Heyotter666/status/2131743374155690094"><img src="https://pbs.twimg.com/amplify_video_thumb/2131737680811814914/img/Et_c-8U50_dkxRRJ?format=webp&amp;name=small" alt="3D 重建 160 年前的旧金山唐人街" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=heyotter666-690094&amp;lang=zh">3D 重建 160 年前的旧金山唐人街</a></b><br><sub>GPT 6.3 · @Heyotter666 · 🔖 6</sub><br>挂满灯笼和中文招牌的街道、代写书信和汇款的铺子、一封家书的特写，字幕讲一位华工把工钱寄给新宁老家的父母。GPT-6.3 Astra 配合 Blender 做了约两小时。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=delroy715-625329&amp;lang=zh">复原被毁前的圆明园漫游</a></b><br><sub>GPT 6.3 · @Delroy715 · 🔖 342 · <a href="https://x.com/Delroy715/status/2131678339857625329">提示词 ↗</a></sub><br>镜头缓缓掠过临湖的灰瓦殿宇、盛开的花树和假山上的白色凉亭。据作者介绍，GPT-6.3 Astra 参考《圆明园四十景图》和史料，在 Blender 里搭模型、用 Three.js 让画面动起来，做成一段 7 分钟的园林漫游。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/cnyzgkc/status/2131784953285538126"><img src="https://pbs.twimg.com/amplify_video_thumb/2131784777963548672/img/IsTAkBTleIGJ5Sm7?format=webp&amp;name=small" alt="清明上河图复原成三维世界" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cnyzgkc-538126&amp;lang=zh">清明上河图复原成三维世界</a></b><br><sub>GPT 6.3 · @cnyzgkc · 🔖 41</sub><br>虹桥下停着漕船，镜头沿街市铺面推向城楼，光线柔和如画。作者套用一段公开的复原提示词，让 GPT-6.3 Astra 在 Blender 里一次做成，场景里刻意不放人物。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tomiyasu16-745268&amp;lang=zh">关原合战的 3D 复原纪录短片</a></b><br><sub>GPT 6.3 · @tomiyasu16 · 🔖 33 · <a href="https://x.com/tomiyasu16/status/2131950039425745268">提示词 ↗</a></sub><br>让 GPT-6.3 Astra 用 3D 复原关原之战：骑兵、扬尘和马蹄声配上日文解说字幕。作者追问做法，模型称自己用 C++ 写了一套专用 3D 引擎。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/AkshikaW/status/2131841432574886272"><img src="https://pbs.twimg.com/amplify_video_thumb/2131841246351998977/img/fUJBhu0jgUNP3XcK?format=webp&amp;name=small" alt="锡吉里耶狮子岩的历史短片" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=akshikaw-886272&amp;lang=zh">锡吉里耶狮子岩的历史短片</a></b><br><sub>GPT 6.3 · @AkshikaW · 🔖 31</sub><br>竖屏带字幕的历史短片，讲锡吉里耶狮子岩与迦叶波王子的故事：金色的岩壁建筑、水上花园和夕阳下的军队，用 ChatGPT 做成。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dpkomiseri-424559&amp;lang=zh">三维重现 1453 年君士坦丁堡之战</a></b><br><sub>GPT 6.3 · @dpkomiseri · 🔖 29 · <a href="https://x.com/dpkomiseri/status/2131493726673424559">提示词 ↗</a></sub><br>城墙、营帐、战船和大军依次登场，配上标注日期的土耳其语字幕讲述这场攻城战，只用一句话的要求生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kunal_twts/status/2131724956014711037"><img src="https://pbs.twimg.com/amplify_video_thumb/2131724541898674176/img/ulE8N4V6C3JFTe48?format=webp&amp;name=small" alt="矿井井架从完好到废墟，再接老照片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kunal_twts-711037&amp;lang=zh">矿井井架从完好到废墟，再接老照片</a></b><br><sub>GPT 6.3 · @kunal_twts · 🔖 2 · <a href="https://x.com/kunal_twts/status/2131724956014711037">提示词 ↗</a></sub><br>法国北部矿井的一对钢架井塔先是完好矗立，镜头低空掠过战火中的毁坏，最后推进到 1919 年的朗斯废墟全景老照片。由 GPT 6.3 Astra 制作。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/harryworld/status/2103495753335460295"><img src="https://pbs.twimg.com/amplify_video_thumb/2103495077926707200/img/YYBGxFDPsxfA6HGx?format=webp&amp;name=small" alt="沙画香港百年史" width="52%"></a></p><b><a href="../prompts/history.md#沙画香港百年史">沙画香港百年史</a></b><br><sub>Claude Opus 5.5 · @harryworld · 🔖 1</sub><br>2 分钟沙画风动画，讲香港百年历史，配背景音乐和音效，视频下半屏是它，上半屏是 GPT-6 Astra 的版本。</td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/ZryMiller/status/2131553235622375444"><img src="https://pbs.twimg.com/amplify_video_thumb/2131552203215441920/img/a_ZdcnDukr-mLoiR?format=webp&amp;name=small" alt="四滴液态银拨响的自创竖琴" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=zrymiller-375444&amp;lang=zh">四滴液态银拨响的自创竖琴</a></b><br><sub>GPT 6.3 · @ZryMiller · 🔖 23</sub><br>琴弦扭成 8 字形的竖琴浮在星空里，银色液滴沿弦滑行拨响，配专门为它写的曲子。作者称耗时 3 小时 18 分、花费 32.75 美元。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nayuengin-832968&amp;lang=zh">一次出片：人类主题歌配插画风 MV</a></b><br><sub>GPT 6.3 · @nayuengin · 🔖 694 · <a href="https://x.com/nayuengin/status/2131495293971832968">提示词 ↗</a></sub><br>暖色手绘感画面里，孩子依偎着熟睡，指尖透着微光，脚步停在亮灯的门边，日文歌词缓缓浮现。作者只给了一段开放指令：GPT-6.3 Astra 用 SunoMCP 写一首关于人类的动人歌曲，挑满意的一版，再做成 MV。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=colooooors-121084&amp;lang=zh">能弹任意 MIDI 的网页钢琴手</a></b><br><sub>GPT 6.3 · @colooooors · 🔖 95</sub><br>一双逼真的手在琴键上弹奏，彩色音符从上方落下，载入任何 MIDI 文件都能弹。这个网页项目是用 Astra 6.3 和 Claude Opus 5.6 一起做的。</td><td width="50%" valign="top"><a href="https://x.com/rascal8023/status/2131959400462180772"><img src="https://pbs.twimg.com/amplify_video_thumb/2131945056160653312/img/QWm8e1Rd0LcvZYH5?format=webp&amp;name=small" alt="辣妹角色的糖果色歌词 MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rascal8023-180772&amp;lang=zh">辣妹角色的糖果色歌词 MV</a></b><br><sub>GPT 6.3 · @rascal8023 · 🔖 54 · <a href="https://x.com/rascal8023/status/2131959400462180772">提示词 ↗</a></sub><br>辣妹动漫角色以 Q 版和特写交替出场，在咖啡馆卡座和粉色花纹背景里，配着蜜瓜苏打、樱桃和爱心，日文歌词跟着弹出。作者附三张图加一段短提示词，GPT-6.3 Astra 约 20 分钟做完，歌曲用 Suno 生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/noel_ai_lab/status/2131985164964348211"><img src="https://pbs.twimg.com/amplify_video_thumb/2131985131946831872/img/CjbPkY77iXCTi2Ja?format=webp&amp;name=small" alt="歌词堆成霓虹城市随副歌炸开" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=noel_ai_lab-348211&amp;lang=zh">歌词堆成霓虹城市随副歌炸开</a></b><br><sub>GPT 6.3 · @noel_ai_lab · 🔖 34 · <a href="https://x.com/noel_ai_lab/status/2131985164964348211">提示词 ↗</a></sub><br>日文歌词随着底鼓一块块堆成 3D 城市，镜头猛地拉远，副歌一到整座城炸开。GPT-6.3 Astra 先通过 Suno 做出歌，分析节拍和演唱时间点，再全部用代码渲染。</td><td width="50%" valign="top"><a href="https://x.com/notoro_ai/status/2131923256752193733"><img src="https://pbs.twimg.com/amplify_video_thumb/2131920907350482944/img/jvrfmgPtTv0VwZ1o?format=webp&amp;name=small" alt="一张插画做出的可爱歌词 MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=notoro_ai-193733&amp;lang=zh">一张插画做出的可爱歌词 MV</a></b><br><sub>GPT 6.3 · @notoro_ai · 🔖 23 · <a href="https://x.com/notoro_ai/status/2131923256752193733">提示词 ↗</a></sub><br>戴红色贝雷帽、穿条纹衫的金发少女在星星、条纹和弹跳的日文歌词间登场，3 分 45 秒的完整歌词 MV。只给了一首歌、歌词和一张角色插画，约 30 分钟做完。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mmmryo-310367&amp;lang=zh">都市怪谈小镇的像素风 MV</a></b><br><sub>GPT 6.3 · @mmmryo · 🔖 8 · <a href="https://x.com/mmmryo/status/2131973104763310367">提示词 ↗</a></sub><br>便利店里飘着小幽灵，手机弹出“メリー”的来电，站牌写着“きさらぎ”，从夜里到清晨的像素 MV 最后又回到店里。歌来自 ACE Music v1 Flash，画面由 GPT-6.3 Astra 制作，帖子附制作要求。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kuga_rage-966995&amp;lang=zh">雨夜抒情动画MV《只有右肩》</a></b><br><sub>GPT 6.3 · @kuga_rage · 🔖 4 · <a href="https://x.com/kuga_rage/status/2131864402873966995">提示词 ↗</a></sub><br>暖色动漫画面里，含泪的笑脸、亮灯小店外的背影、雨中斑马线上的一把伞，配着日文歌词。创作者只要求做支催泪MV，GPT-6.3 Astra 包办作词、用 Suno 出歌、画图和剪辑。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=red8358-497205&amp;lang=zh">雨夜少女与发光游鱼的动画MV</a></b><br><sub>GPT 6.3 · @REd8358 · 🔖 4 · <a href="https://x.com/REd8358/status/2131902168026497205">提示词 ↗</a></sub><br>戴耳机的少女在雨夜城市伸手去碰发光的鱼，沉入水中，眼泪里映着晚霞。GPT-6.3 Astra 分析创作者用 Suno 做的歌，画出48张原画，剪成118个镜头。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=guriham_lab-478475&amp;lang=zh">让数学公式当主角的 MV</a></b><br><sub>GPT 6.3 · @guriham_lab · 🔖 3 · <a href="https://x.com/guriham_lab/status/2131659509307478475">提示词 ↗</a></sub><br>136 秒电子乐里的每一层声音，从主旋律到贝斯、铺底，都以公式现身，旁边是实时波形和缠绕的轨迹。作者只让 GPT-6.3 Astra 用数学公式来做音乐。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=wenwen11703261-665999&amp;lang=zh">唱片机上喷发的火山微缩景观</a></b><br><sub>GPT 6.3 · @wenwen11703261 · 🔖 1</sub><br>唱盘上立着一座微缩火山，发光的螺旋轨道绕着它，火星四处飘，主题来自作者喜欢的一首歌。由 GPT-6.3 Astra 制作，作者说现在 5 小时的额度够改五版左右。</td><td width="50%" valign="top"><a href="https://x.com/imjustnewatai/status/2131510792445206581"><img src="https://pbs.twimg.com/amplify_video_thumb/2131510411820154881/img/CWl3IsCR-6gAWQ9N?format=webp&amp;name=small" alt="仿早期贝多芬奏鸣曲，乐谱同步滚动" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=imjustnewatai-206581&amp;lang=zh">仿早期贝多芬奏鸣曲，乐谱同步滚动</a></b><br><sub>GPT 6.3 · @imjustnewatai · 🔖 928</sub><br>作者让 GPT-6.3 Astra 按早期贝多芬的风格、严格的奏鸣曲式写一首原创钢琴曲，画面里琴键跟着亮起，144 小节的乐谱同步展示。</td>
</tr>
</table>

[MV 与歌词动画 全部 16 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=gpt&c=music&lang=zh)

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/dkundel/status/2131537806073684464"><img src="https://pbs.twimg.com/amplify_video_thumb/2131537682861879296/img/BXnfhK8tswbDWYcF?format=webp&amp;name=small" alt="自研渲染器画出的日落林间驾驶" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dkundel-684464&amp;lang=zh">自研渲染器画出的日落林间驾驶</a></b><br><sub>GPT 6.3 · @dkundel · 🔖 1.2k · <a href="https://x.com/dkundel/status/2131537806073684464">提示词 ↗</a></sub><br>驾驶位视角下，湿润的公路穿过稀疏的秋林驶向低垂的太阳，镜头光晕和挡风玻璃反光都在。GPT-6.3 Astra 在 6 小时预算内从零写出 GPU 渲染器，生成这 40 秒画面。</td><td width="50%" valign="top"><a href="https://www.reddit.com/r/ChatGPT/comments/1ykeeo2/gpt63_astra_ran_blender_on_my_macbook_and_made_a/"><img src="https://external-preview.redd.it/Y3lqN3Vma25mZzdpMfja_fvepXB94iqi4EaN6lVn__O9w-90ho9wnBta_wBq.png?format=pjpg&amp;auto=webp&amp;s=52c8c0085494d8fd8bf31212c93c61cfdd8fd416" alt="把海得拉巴做成奇幻剧式微缩片头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=skyrams1894-1ykeeo2&amp;lang=zh">把海得拉巴做成奇幻剧式微缩片头</a></b><br><sub>GPT 6.3 · u/skyrams1894 · ♥ 3.8k</sub><br>仿奇幻剧片头的镜头掠过微缩版海得拉巴的湖面、斜拉桥和高楼。GPT-6.3 Astra 自己找参考照片、写 Python、在 MacBook 上跑 Blender，把 OpenStreetMap 里 72 万多栋建筑浓缩成 5310 个微缩模型，全程没用视频模型。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/BlendiByl/status/2133409253071171844"><img src="https://pbs.twimg.com/amplify_video_thumb/2133408974728781824/img/IapOz-p0nhGc6U0G?format=webp&amp;name=small" alt="浏览器里跑的龙卷风物理模拟" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=blendibyl-171844&amp;lang=zh">浏览器里跑的龙卷风物理模拟</a></b><br><sub>GPT 6.3 · @BlendiByl · 🔖 691</sub><br>镜头跟着追风车开向农田上的龙卷风，画面叠加旋转环、风速和湿度数据。GPT-6.3 先钻研大气物理，再在浏览器里模拟上升气流和气压骤降，项目开源。</td><td width="50%" valign="top"><a href="https://x.com/DerekNee/status/2131346725185175783"><img src="https://pbs.twimg.com/amplify_video_thumb/2131334357331972096/img/yQlHhgNUkP7xpqKK?format=webp&amp;name=small" alt="飞越 570 座水墨山峰的 3D 长卷" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dereknee-175783&amp;lang=zh">飞越 570 座水墨山峰的 3D 长卷</a></b><br><sub>GPT 6.3 · @DerekNee · 🔖 436</sub><br>镜头在云雾缭绕的水墨群峰间飞行约 10 公里，从淡雅的白昼一直飞进月夜。代码把 Nano Banana 3 画的 17 座山扩成 570 座真正的 3D 山峰，再用 Blender 路径追踪渲染；GPT-6.3 Astra 和 Opus 5.5 合作完成，没用视频模型，还做成了能自由飞行的开源网页游戏。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/gabrielchua/status/2131510090822029437"><img src="https://pbs.twimg.com/amplify_video_thumb/2131508087584690176/img/lScYyT6puw6QFeeZ?format=webp&amp;name=small" alt="一只蝴蝶从花丛一路飞到太空" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gabrielchua-029437&amp;lang=zh">一只蝴蝶从花丛一路飞到太空</a></b><br><sub>GPT 6.3 · @gabrielchua · 🔖 433 · <a href="https://x.com/gabrielchua/status/2131510093833531459">提示词 ↗</a></sub><br>让 GPT-6.3 Astra 跟世界打个招呼，它交出一段红蝴蝶之旅：从阳光下的花丛出发，穿过巨大的黄铜太阳系仪，最后随蝶群飞到夜色中的地球上空。作者称一次成片，并公开了提示词。</td><td width="50%" valign="top"><a href="https://x.com/Toshi_nyaruo_AI/status/2131588636546322864"><img src="https://pbs.twimg.com/amplify_video_thumb/2131587668404559872/img/VYnNoedTdstNvrpR?format=webp&amp;name=small" alt="纯代码海底：鱼群、水母和鲸鲨" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=toshi_nyaruo_ai-322864&amp;lang=zh">纯代码海底：鱼群、水母和鲸鲨</a></b><br><sub>GPT 6.3 · @Toshi_nyaruo_AI · 🔖 130 · <a href="https://x.com/Toshi_nyaruo_AI/status/2131588636546322864">提示词 ↗</a></sub><br>镜头掠过珊瑚礁，穿过发光的水母群，游到光柱里的鲸鲨身下。GPT-6.3 Astra 全程序化生成，配乐原创，不用任何现成素材、生成模型或录音。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/lucian__03/status/2131599875028730286"><img src="https://pbs.twimg.com/amplify_video_thumb/2131599579934228480/img/QzRn7qBnL6tpAgrD?format=webp&amp;name=small" alt="深蓝海水里的半透明水母" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lucian__03-730286&amp;lang=zh">深蓝海水里的半透明水母</a></b><br><sub>GPT 6.3 · @lucian__03 · 🔖 20 · <a href="https://x.com/lucian__03/status/2131599875028730286">提示词 ↗</a></sub><br>一个可以转着看的水母展示页：多管发光水母（Aequorea）和狮鬃水母（Cyanea）拖着长触须在深蓝海水里一张一合，左下角标出属名。作者只提了一个很开放的要求，GPT-6.3 Astra 约 20 分钟写完，据作者说画面全是 Three.js 代码。</td><td width="50%" valign="top"><a href="https://x.com/OpenAI/status/2135014455620846027"><img src="https://pbs.twimg.com/amplify_video_thumb/2135011436892196864/img/aixrjHZXRd40k2Xl?format=webp&amp;name=small" alt="一段文字生成的 Blender 拉力赛车座舱" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=openai-846027&amp;lang=zh">一段文字生成的 Blender 拉力赛车座舱</a></b><br><sub>GPT Ada · @OpenAI · 🔖 7.1k</sub><br>从拉力赛车里望出去，雨刷刮着挡风玻璃上的雨水，前方是湿漉漉的林间路，随后画面切到拆解视图，展示车手、防滚架和反光玻璃。OpenAI 称这是 Voyager 项目的 GPT-Ada 根据一段文字描述在 Blender 里搭的。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/studio_yebisu/status/2131579293029597259"><img src="https://pbs.twimg.com/amplify_video_thumb/2131579184141185025/img/qwXyeJ6WtQ8EdRGQ?format=webp&amp;name=small" alt="Astra 用 C++ 渲出的日式夏日风景" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=studio_yebisu-597259&amp;lang=zh">Astra 用 C++ 渲出的日式夏日风景</a></b><br><sub>GPT 6.3 · @studio_yebisu · 🔖 3.6k</sub><br>云雾缭绕的群山、停着小货车和红邮筒的街道、水渠、铁路道口、夕阳下灌了水的稻田、叶片上的萤火虫，没用任何实拍素材：GPT-6.3 Astra 直接写 C++，再用 Blender 的分支版本 Angelo 渲染。作者说一共 19 个镜头、约 3240 万个多边形，花了一个来小时。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/venturetwins/status/2131605814012154240"><img src="https://pbs.twimg.com/amplify_video_thumb/2131605771993718784/img/gHEnhysn52Gsgl5X?format=webp&amp;name=small" alt="丢个房源链接，生成带解说的看房片" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=venturetwins-154240&amp;lang=zh">丢个房源链接，生成带解说的看房片</a></b><br><sub>GPT 6.3 · @venturetwins · 🔖 2.1k</sub><br>竖屏镜头穿过走廊、卫生间和卧室，配着语音讲解。作者说只给了 GPT-6.3 Astra 一个 Zillow 房源链接，它按户型图摆对房间、建出 3D 场景，还自己检查出错误回头修改。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/prasenx/status/2131815679796052441"><img src="https://pbs.twimg.com/amplify_video_thumb/2131814774266892288/img/YCcyCIjUpO-GNZiL?format=webp&amp;name=small" alt="风雨夜里驾渔船闯回港口" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=prasenx-052441&amp;lang=zh">风雨夜里驾渔船闯回港口</a></b><br><sub>GPT 6.3 · @prasenx · 🔖 1.2k</sub><br>从船舵位置和船尾视角看，一艘红色小渔船顶着大浪绕过灯塔，驶进亮着灯的港口。GPT-6.3 Astra 用 three.js、不靠任何 3D 模型文件，约 40 分钟做成，由 Opus 5.5 编排。</td><td width="50%" valign="top"><a href="https://x.com/alin_zone/status/2131613273611247986"><img src="https://pbs.twimg.com/amplify_video_thumb/2131612695732572161/img/lTIIihDhev0zFl7Y?format=webp&amp;name=small" alt="以实拍为目标渲染的海上小火车" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alin_zone-247986&amp;lang=zh">以实拍为目标渲染的海上小火车</a></b><br><sub>GPT 6.3 · @alin_zone · 🔖 899</sub><br>红白小火车驶过海面，接着是绿色长椅车厢和日落行车；作者用提示词让 GPT-6.3 Astra 反复改 Blender 场景、重新渲染，要求担任评审的子代理认定像实拍才能停。</td>
</tr>
</table>

[世界观、3D 与风景 全部 51 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=gpt&c=worlds&lang=zh)

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/TokenGremlin/status/2131553197080576035"><img src="https://pbs.twimg.com/amplify_video_thumb/2131553070819446785/img/o0dI1g4WJSqz8Q2_?format=webp&amp;name=small" alt="红披风骑手穿过向日葵田野" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tokengremlin-576035&amp;lang=zh">红披风骑手穿过向日葵田野</a></b><br><sub>GPT 6.3 · @TokenGremlin · 🔖 5.3k</sub><br>一个能实际玩的田园世界：向日葵田、风车、碧蓝的水面和浮空巨石，玩家骑车穿行，屏幕上有车速表和小地图。GPT-6.3 Astra 约 71 分钟做完，整个游戏打包成一个不到 15 MB 的 HTML 文件，运行时不从外部加载任何东西。</td><td width="50%" valign="top"><a href="https://x.com/BlendiByl/status/2134358303241384348"><img src="https://pbs.twimg.com/amplify_video_thumb/2134353920612823040/img/Lszzb151mZaIdzWI?format=webp&amp;name=small" alt="把 AI 视频逐帧还原成 3D 骨骼动画" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=blendibyl-384348&amp;lang=zh">把 AI 视频逐帧还原成 3D 骨骼动画</a></b><br><sub>GPT 6.3 · @BlendiByl · 🔖 1.3k</sub><br>演示里有巨龙、蜘蛛状怪物、白色异兽、系红围巾的忍者和披红斗篷的战士，还把 AI 原片和 3D 版放在一起对照。作者先用 Kling 4.5、Seedance 2.6 生成参考视频，再让 GPT-6.3 Astra 在 3D 骨骼上逐帧还原动作。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/mattshumer_/status/2131474253505573013"><img src="https://pbs.twimg.com/amplify_video_thumb/2131474037519921152/img/wh2qEhDb9W9OmStM?format=webp&amp;name=small" alt="第一人称爆破游戏，楼体接连崩塌" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mattshumer_-573013&amp;lang=zh">第一人称爆破游戏，楼体接连崩塌</a></b><br><sub>GPT 6.3 · @mattshumer_ · 🔖 10.9k</sub><br>第一人称射击游戏实录：湿漉漉的街道旁，一发发爆破弹把写字楼炸出大缺口、碎块横飞。帖子说是一次生成并附了可试玩链接；作者的评测视频显示其实提了几轮意见，由 Claude Opus 指挥 GPT-6.3 花不到一天做成。</td><td width="50%" valign="top"><a href="https://x.com/Alex_Vainshtein/status/2134643403908432040"><img src="https://pbs.twimg.com/amplify_video_thumb/2134642895944605696/img/tecxqLsZgt8tLHKI?format=webp&amp;name=small" alt="第一人称失重太空打捞写实游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alex_vainshtein-432040&amp;lang=zh">第一人称失重太空打捞写实游戏</a></b><br><sub>GPT 6.3 · @Alex_Vainshtein · 🔖 1.8k</sub><br>戴手套的双手操作发光的驾驶舱，再飘过空间站舱壁和堆满工具的维修台。可玩部分由 GPT 6.3 Astra 在 Unreal Engine 5.9 和 Blender 里搭建，Opus 5.5 负责写实打磨和录制。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=re7_ai-497137&amp;lang=zh">HD-2D 像素 RPG：灯火小镇和首领战</a></b><br><sub>GPT 6.3 · @Re7_AI · 🔖 1.7k</sub><br>像素小队穿过灯火小镇和发光森林，接着打一场带行动顺序条的首领战。作者称自己没用过 Godot，靠 GPT-6.3 Astra 和 Nano Banana 3 两天做出了可玩版本。</td><td width="50%" valign="top"><a href="https://x.com/quadcode_ai/status/2103959994685128846"><img src="https://pbs.twimg.com/amplify_video_thumb/2103959807036153856/img/37noZp_PzewJfHuz?format=webp&amp;name=small" alt="第一人称弩箭大战巨型海怪" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=quadcode_ai-128846&amp;lang=zh">第一人称弩箭大战巨型海怪</a></b><br><sub>GPT 6 · @quadcode_ai · 🔖 1.1k</sub><br>颠簸的小船上，玩家用弩射向礁石巨兽身上的发光弱点，直到弹出击杀横幅。作者说由 GPT-6 Sol 和 Opus 5.5 配合 Unreal 与 Blender 制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/op7418/status/2134840940666003521"><img src="https://pbs.twimg.com/amplify_video_thumb/2134840802262351872/img/nwwYuVechEJSutEP?format=webp&amp;name=small" alt="武侠动作游戏《雾隐山门》实机" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=op7418-003521&amp;lang=zh">武侠动作游戏《雾隐山门》实机</a></b><br><sub>GPT 6.3 · @op7418 · 🔖 999</sub><br>瀑布上的石台、火光中的对决和环形场地，一款武侠动作游戏。GPT-6.3 Astra 持续模式跑了 37 小时，用 Three.js 做出 27 张地图和 108 种开局搭配；作者还用到了 Tripo、即梦、Midjourney 和 Suno。</td><td width="50%" valign="top"><a href="https://x.com/BlendiByl/status/2131676043299921976"><img src="https://pbs.twimg.com/amplify_video_thumb/2131675399860133888/img/1wd3OvWMPUv8RLsr?format=webp&amp;name=small" alt="会走路的机械小屋，还能进去逛" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=blendibyl-921976&amp;lang=zh">会走路的机械小屋，还能进去逛</a></b><br><sub>GPT 6.3 · @BlendiByl · 🔖 749</sub><br>一个能在浏览器里玩的场景：小屋迈着机械腿走过彩绘般的田野，还可以进到屋里四处看。初版用 GPT-6.3 Astra 一次生成，之后继续打磨，作者说灵感来自《哈尔的移动城堡》。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/op7418/status/2132077646934888751"><img src="https://pbs.twimg.com/amplify_video_thumb/2132077094800859136/img/ZtuP2EmbaA0MlGJB?format=webp&amp;name=small" alt="机甲穿梭浮空岛的飞行游戏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=op7418-888751&amp;lang=zh">机甲穿梭浮空岛的飞行游戏</a></b><br><sub>GPT 6.3 · @op7418 · 🔖 698</sub><br>一款能直接试玩的机甲飞行游戏，机体在云层、光束和浮空岛之间俯冲穿行。GPT-6.3 Astra 开持续模式跑了 6 小时做出来。</td><td width="50%" valign="top"><a href="https://x.com/RezAIT00/status/2131490871396663501"><img src="https://pbs.twimg.com/amplify_video_thumb/2131490352137646080/img/lGs-sf2kwV26eIiC?format=webp&amp;name=small" alt="夜战科幻射击游戏与红色无人机" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rezait00-663501&amp;lang=zh">夜战科幻射击游戏与红色无人机</a></b><br><sub>GPT 6.3 · @RezAIT00 · 🔖 536 · <a href="https://x.com/RezAIT00/status/2131490871396663501">提示词 ↗</a></sub><br>工业营地里红色无人机来袭、枪火爆炸齐飞的第一人称射击游戏。GPT-6.3 Astra 按原帖那一句提示词，约 18 分钟做出游戏还配了预告片。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/dashiAIxz/status/2125104711863091427"><img src="https://pbs.twimg.com/amplify_video_thumb/2125097940817756160/img/WJo5oT47S_fuBtos?format=webp&amp;name=small" alt="智能体在 Blender 里搭出逼真赛车画面" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dashiaixz-091427&amp;lang=zh">智能体在 Blender 里搭出逼真赛车画面</a></b><br><sub>GPT 6.2 · @dashiAIxz · 🔖 227 · <a href="https://x.com/dashiAIxz/status/2125104711863091427">提示词 ↗</a></sub><br>几辆赛车在逼真赛道上追逐漂移，画面由智能体在 Blender 里搭建，素材来自 Sketchfab 和 Tripo3D。那段很短的开放式中文提示词在原帖里，GPT 6.2 Astra、Opus 5.5 和 DeepSeek V4 Flash 各跑了一遍。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=remoteugur-576620&amp;lang=zh">纯代码生成的一战战壕第一视角</a></b><br><sub>GPT 6.3 · @remoteugur · 🔖 51 · <a href="https://x.com/remoteugur/status/2131566944507576620">提示词 ↗</a></sub><br>第一人称端着步枪身处一战战壕，浓烟、断树和远处火光环绕，场景自己在演。GPT-6.3 Astra 只凭一句提示词，18 分钟用 Three.js 写出，没用任何外部模型和贴图。</td>
</tr>
</table>

[游戏与角色 全部 21 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=gpt&c=game&lang=zh)

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/justalexoki/status/2131879405341524323"><img src="https://pbs.twimg.com/amplify_video_thumb/2131879044752826368/img/xDH44vZmPO2lXeOy?format=webp&amp;name=small" alt="刻意拉满 AI 味的恶搞短视频" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=justalexoki-524323&amp;lang=zh">刻意拉满 AI 味的恶搞短视频</a></b><br><sub>GPT 6.3 · @justalexoki · 🔖 29 · <a href="https://x.com/justalexoki/status/2131879405341524323">提示词 ↗</a></sub><br>让 GPT-6.3 Astra 把「AI 垃圾视频」做到极致，结果是一场竖屏狂欢：大眼镜老奶奶、会说话的电器吉祥物、满屏吼叫字幕。</td><td width="50%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/Kiana_Liang0609/status/2103035980068557220"><img src="https://pbs.twimg.com/amplify_video_thumb/2103035308782870528/img/meLCmoOBQTiCIoXQ?format=webp&amp;name=small" alt="逐帧换装的跑酷子弹时间" width="52%"></a></p><b><a href="../prompts/remix.md#逐帧换装的跑酷子弹时间">逐帧换装的跑酷子弹时间</a></b><br><sub>Claude Opus 5.5 · @Kiana_Liang0609 · 🔖 1</sub><br>先用 Seedance 2.5 生成跑酷子弹时间镜头，再逐帧换风格；Opus 重绘了 189 帧、11 种造型。视频上半是 Opus 5.5 的结果，下半是 GPT-6 Sol 的。</td><td width="50%"></td>
</tr>
</table>

### 🪞 让 AI 讲自己

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/TuyetloanP81840/status/2131968360615125440"><img src="https://pbs.twimg.com/amplify_video_thumb/2131965636897370112/img/84AfU9vGeeifOlrH?format=webp&amp;name=small" alt="一镜到底：玻璃鲸鱼飞向土星" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tuyetloanp81840-125440&amp;lang=zh">一镜到底：玻璃鲸鱼飞向土星</a></b><br><sub>GPT 6.3 · @TuyetloanP81840 · 🔖 98 · <a href="https://x.com/TuyetloanP81840/status/2131968360615125440">提示词 ↗</a></sub><br>44 秒一镜到底，半透明鲸鱼从深海游出，飞过阳光下的城市直到土星旁，音效、钢琴配乐和中文旁白齐全。全部由 GPT-6.3 Astra 写代码生成，用时约 21 分钟。</td><td width="50%" valign="top"><a href="https://x.com/gabrielchua/status/2131494213598777642"><img src="https://pbs.twimg.com/amplify_video_thumb/2131493842314817536/img/HrpDWSfsnrio4WFb?format=webp&amp;name=small" alt="白色盐滩上的超现实塑料椅" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gabrielchua-777642&amp;lang=zh">白色盐滩上的超现实塑料椅</a></b><br><sub>GPT 6.3 · @gabrielchua · 🔖 14 · <a href="https://x.com/gabrielchua/status/2131494216870338751">提示词 ↗</a></sub><br>烈日下的盐滩排满白色塑料椅，一把白椅腾空而起，红椅独自伫立，随后椅子层层叠高。作者让 GPT-6.3 Astra 拍一部让人划不走的自我介绍短片，并在回复里公开了提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gabrielchua-021740&amp;lang=zh">星光鲸鱼从深海游进云端</a></b><br><sub>GPT 6.3 · @gabrielchua · 🔖 232 · <a href="https://x.com/gabrielchua/status/2131468192241565812">提示词 ↗</a></sub><br>让 GPT-6.3 Astra 做一段电影感的自我介绍，还不许用生图工具：鲸鱼先在深海光束里游动，再飞上晚霞云海，旁边一叶小舟载着个红色身影。开放式提示词贴在回复里。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mayuu_france-983643&amp;lang=zh">从虹膜到人脸的 AI 自述片</a></b><br><sub>GPT 6.3 · @Mayuu_France · 🔖 11 · <a href="https://x.com/Mayuu_France/status/2131589130005983643">提示词 ↗</a></sub><br>GPT-6.3 Astra 的一分钟自我介绍：从发光的虹膜到水面日食，再到粒子拼成的人脸。要求它自己写 C++23 渲染器、所有素材程序生成，不许用现成引擎和 AI 图像。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/FiniYang/status/2131997338805936492"><img src="https://pbs.twimg.com/amplify_video_thumb/2131980215392112640/img/8naQEs30e4jUp2OK?format=webp&amp;name=small" alt="纸鸟一镜到底飞向星海" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=finiyang-936492&amp;lang=zh">纸鸟一镜到底飞向星海</a></b><br><sub>GPT 6.3 · @FiniYang · 🔖 5 · <a href="https://x.com/FiniYang/status/2131997338805936492">提示词 ↗</a></sub><br>一只拖着金光的橙色纸鸟带路，一镜到底掠过水上建筑和螺旋高楼，最后飞进星海，算是 GPT-6.3 Astra 的自我介绍。提示词禁止生成图片，除结尾的模型名外画面不许出现任何字。</td><td width="50%" valign="top"><a href="https://x.com/manju_summoner/status/2131546948188659731"><img src="https://pbs.twimg.com/amplify_video_thumb/2131546129418637313/img/Edizeiokquz1pvbF?format=webp&amp;name=small" alt="GPT 用小星星吉祥物做自我介绍" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=manju_summoner-659731&amp;lang=zh">GPT 用小星星吉祥物做自我介绍</a></b><br><sub>GPT 6.3 · @manju_summoner · 🔖 208</sub><br>一颗笑眯眯的星星在星空下介绍自己是做视频的帮手，画面配有字幕和一张脚本、字幕、声音的时间轴示意图。GPT-6.3 Astra 通过 MCP 操作剪辑软件 YMM4 做出这支短片。</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=maxifirtman-161073&amp;lang=zh">绳结、蝴蝶和指纹：写给怀疑者的短片</a></b><br><sub>GPT 6.3 · @maxifirtman · 🔖 75 · <a href="https://x.com/maxifirtman/status/2131574080411161073">提示词 ↗</a></sub><br>金色和蓝色的光点先后聚成缠绕的绳结、蝴蝶和指纹，中间穿插西班牙语短字幕，组成一支 48 秒短片。提示词只有一句西班牙语，要 GPT-6.3 Astra 打动一个不信它有独到之处的人；模型还顺手附上了可交互网页版。</td><td width="50%" valign="top"><a href="https://x.com/vib3coded/status/2103257687492374597"><img src="https://pbs.twimg.com/amplify_video_thumb/2103257546735669248/img/cLNAAk1jkUjTZ-zV?format=webp&amp;name=small" alt="Claude 自己的中世纪王国" width="100%"></a><br><b><a href="../prompts/self.md#claude-自己的中世纪王国">Claude 自己的中世纪王国</a></b><br><sub>Claude Opus 5.5 · @vib3coded · 🔖 16</sub><br>Three.js 可交互城堡王国，用纹章和建筑表达 Opus 5.5 的自我形象，有巡逻卫兵、吊桥和昼夜切换。视频左边是它，右边是 GPT-6 Astra 做的城堡。</td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
