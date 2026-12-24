# GPT

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/gpt.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=gpt)

> OpenAI's flagship writes animation code in ChatGPT and Codex. OpenAI says motion looks more natural, scenes follow your storyboard more closely, and it can watch and listen to what it builds.

| | |
|---|---|
| **Latest** | 6.3 Astra |
| **Released** | 2026-12-11 |
| **Status** | Available |
| **By** | OpenAI |
| **Where to use** | ChatGPT and Codex (Plus gets Light and Medium effort); API gpt-6.3-astra |
| **Pricing** | API $8 in / $40 out per 1M; GPT-6.2 Sol is $2 / $10 |

Above 272K input tokens the price rises to $16 in / $60 out per 1M.

## How to prompt GPT

**Formula**

```text
Goal: [what the viewer should understand or feel]
Format: [length] s, [1920x1080 / 1080x1920], [fps] fps, MP4
Stack: [Remotion / canvas / Blender] (say if these are only examples)
Storyboard:
0-[a] s: [what appears] - how it moves: [path, speed, weight]
[a]-[end] s: [...]
On-screen text (exact): "[...]"
Look: [palette, type, light, camera]
Check: render, look at the motion between frames ([e.g. feet stay planted]), fix, export.
If something cannot be done as written, ask before changing it.
```

**Do**

- Describe how things should move, not only what is in the frame.
- If WebGL or Blender are just suggestions, say they are examples, not requirements.
- If it can view its renders, ask it to check motion between frames, such as a foot staying planted until the next step.
- For unattended runs, say how to verify the result and have it ask before swapping in a different one.
- Reusing an old prompt? Remove broad style and front-end rules one at a time, keeping real requirements.

**Avoid**

- Stacking old front-end style rules on top of the brief.
- Persistent mode for small tweaks; it can use far more tokens.
- Naming a tool as if required when you meant it only as an example.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Says how each part moves and ends with a concrete frame-to-frame check.**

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

[Official guide ↗](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra) · [GPT ↗](https://developers.openai.com/api/docs/models/gpt-6.3-astra)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Chaotic double pendulum that traces its path

Fixes every colour (orange balls, white rods, blue trail, black ground), leaving only the physics to solve.

```text
Make a video of a double pendulum with orange balls and white rods on a black background. Animate the pendulum swinging in a chaotic motion, and show blue lines tracing its path.
```

<sub>[Generative Manim benchmark and datasets](https://github.com/marcelo-earth/generative-manim/blob/1c29130b516ffa492914b63be3049a6c92716a1d/datasets/physics-01.jsonl#L4) · [Apache-2.0](https://github.com/marcelo-earth/generative-manim/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Light rays bending through two lenses

Puts a convex and a concave lens in one video for comparison and assigns each element its own colour.

```text
Create a video showing light rays passing through a convex and a concave lens on a black background. Show how the rays bend as they pass through the lenses. Use purple for the rays and yellow for the lenses.
```

<sub>[Generative Manim benchmark and datasets](https://github.com/marcelo-earth/generative-manim/blob/1c29130b516ffa492914b63be3049a6c92716a1d/datasets/physics-01.jsonl#L36) · [Apache-2.0](https://github.com/marcelo-earth/generative-manim/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Morse theory on a torus with rising water

Pins down audience and definitions, asks to verify the parametrization before coding, and gives each colour a meaning.

```text
Create a 75-100 second cinematic 3D explainer of Morse theory through a vertically oriented torus and a rising horizontal waterline. This topic is new to our repo.
Teach an ambitious undergraduate who knows derivatives but not topology. Define sublevel sets M_a={p in T^2:h(p)<=a}, critical points, index, and Euler characteristic. Use a genuine Morse height with FOUR isolated critical points, not the degenerate height of a horizontal donut. Mathematically verify a parametrization and the four critical heights and indices before implementation. Show disk -> cylinder -> punctured torus -> closed torus as successive sublevel surfaces. Explain that the topology changes at critical levels, with Euler characteristic 1-2+1=0. Distinguish the topology of the surface sublevel set from the liquid volume and from the number of boundary curves.
Art direction: midnight blue background, luminous teal and cyan surface mesh, warm gold scanning plane, coral critical points, violet saddles. Shape and motion carry the explanation. Use ambitious but purposeful camera orbits, slow push-ins at saddles, pullbacks to restore orientation, color transitions encoding the included surface, and beautifully legible fixed on-screen LaTeX formulas. Preserve a clean hierarchy and large negative space. One main formula at a time. Use actual MathTex, 3D geometry and evolving cross-sections; no walls of text or generic slides. End with a strong view of the entire torus and the Morse relation chi(T^2)=m_0-m_1+m_2=1-2+1=0. No narration required.
Use your local Python interpreter for numerical verification and Manim API inspection if needed. Installed Manim CE is 0.20.1. Research primary references where necessary. Return a complete working scene for 1920x1080 at 60fps; use efficient surfaces to keep rendering practical.
```

<sub>[Math-To-Manim showcase and prompts](https://github.com/HarleyCoops/Math-To-Manim/blob/121600d0b3236bfc81f6dd791e2a1ea56eea08a2/docs/prompts/astra-morse-torus.md?plain=1#L1-L4) · [MIT](https://github.com/HarleyCoops/Math-To-Manim/blob/main/LICENSE) · Prompts copied from the source with one machine-specific interpreter path removed; translations added.</sub>

### A polynomial proof sculpted as 3D terrain

Combines exact math, a six-beat plan, a hard production contract and acceptance checks, so 'done' can be verified.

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

<sub>[Math-To-Manim showcase and prompts](https://github.com/HarleyCoops/Math-To-Manim/blob/121600d0b3236bfc81f6dd791e2a1ea56eea08a2/docs/prompts/erdos-1038-off-white-3d.md?plain=1#L1-L153) · [MIT](https://github.com/HarleyCoops/Math-To-Manim/blob/main/LICENSE) · Prompts copied from the source with one machine-specific interpreter path removed; translations added.</sub>

## Community cases (154)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/RohoQinAI/status/2131908207232590311"><img src="https://pbs.twimg.com/amplify_video_thumb/2131822101715939328/img/x4_sGiLJQ5db3Kn5?format=webp&amp;name=small" alt="Shenzhen told through one recurring arc" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rohoqinai-590311">Shenzhen told through one recurring arc</a></b><br><sub>GPT 6.3 · @RohoQinAI · 🔖 49 · <a href="https://x.com/RohoQinAI/status/2131908207232590311">prompt ↗</a></sub><br>One curved edge carries from a woven Hakka hat to a glazed roast pigeon, a circuit board, a gold relief and a lit Ferris wheel, each captioned in fine type. GPT-6.3 Astra made it in about eight minutes after being asked for a Shenzhen take on a viral arc-style promo.</td><td width="50%" valign="top"><a href="https://x.com/lb1800/status/2131726333952815340"><img src="https://pbs.twimg.com/amplify_video_thumb/2131725027926241281/img/Ekf0Vx7ybDWr3xEP?format=webp&amp;name=small" alt="Chongqing city film in monochrome with red accents" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lb1800-815340">Chongqing city film in monochrome with red accents</a></b><br><sub>GPT 6.3 · @lb1800 · 🔖 1 · <a href="https://x.com/lb1800/status/2131726333952815340">prompt ↗</a></sub><br>Rain-beaded red umbrella ribs, a monorail running past stacked towers and a red bridge beside lit riverside skyscrapers, in monochrome with red accents. GPT-6.3 Astra made this ad-style Chongqing film from a one-sentence request quoted in the post.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Adefola_/status/2131676620469760353"><img src="https://pbs.twimg.com/amplify_video_thumb/2131676480761417728/img/hJxhkmsEGApnO2Is?format=webp&amp;name=small" alt="Luxury watch assembles itself gear by gear" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=adefola_-760353">Luxury watch assembles itself gear by gear</a></b><br><sub>GPT 6.3 · @Adefola_ · ♥ 15 · <a href="https://x.com/Adefola_/status/2131676620469760353">prompt ↗</a></sub><br>Gears settle into a rose-gold case, then the teal dial, hands and bracelet fly into place against a dark studio backdrop. GPT-6.3 produced it from a single short line.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/shenfanlaogou/status/2131550071242281022"><img src="https://pbs.twimg.com/amplify_video_thumb/2131549926006091776/img/p3nd6-vaGaogLvZs?format=webp&amp;name=small" alt="Code-only vertical iced Americano commercial" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=shenfanlaogou-281022">Code-only vertical iced Americano commercial</a></b><br><sub>GPT 6.3 · @shenfanlaogou · 🔖 23 · <a href="https://x.com/shenfanlaogou/status/2131550071242281022">prompt ↗</a></sub><br>Droplets bead on dark glass before a full iced Americano with a Chinese title settles against a warm backdrop. A one-sentence prompt asked for a realistic-looking vertical ad made purely with code.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/hqmank/status/2131965904611336278"><img src="https://pbs.twimg.com/amplify_video_thumb/2131965762927763456/img/HfHaeWgzjQ2LiLgb?format=webp&amp;name=small" alt="Launch video for a browser-clicking agent skill" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hqmank-336278">Launch video for a browser-clicking agent skill</a></b><br><sub>GPT 6.3 · @hqmank · 🔖 23 · <a href="https://x.com/hqmank/status/2131965904611336278">prompt ↗</a></sub><br>Oversized type and a red dotted globe introduce the open-source skill, then a cursor works through NASA&#x27;s planet menu until Saturn fills the screen. GPT-6.3 Astra made the 20-second piece from the brief shared in the post.</td><td width="50%" valign="top"><a href="https://x.com/vincentzhangzx/status/2131972847174119522"><img src="https://pbs.twimg.com/amplify_video_thumb/2131972167256649728/img/tr9mNm62kbj4WOrC?format=webp&amp;name=small" alt="Waterfall, embroidery and molten-iron sparks of China" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vincentzhangzx-119522">Waterfall, embroidery and molten-iron sparks of China</a></b><br><sub>GPT 6.3 · @vincentzhangzx · 🔖 10 · <a href="https://x.com/vincentzhangzx/status/2131972847174119522">prompt ↗</a></sub><br>A misty mountain waterfall, red thread and dragon embroidery, then a column of molten-iron sparks beside old roofs, each captioned. GPT-6.3 Astra made this China promo from one prompt asking it to outdo a much-discussed Claude video in its own style.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/sibucho_labo/status/2131886821898678758"><img src="https://pbs.twimg.com/amplify_video_thumb/2131784640356917248/img/xGtOzxtOHyPIxXGF?format=webp&amp;name=small" alt="Toy lathe design with its own promo video" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=sibucho_labo-678758">Toy lathe design with its own promo video</a></b><br><sub>GPT 6.3 · @sibucho_labo · 🔖 5 · <a href="https://x.com/sibucho_labo/status/2131886821898678758">prompt ↗</a></sub><br>A colorful 3D toy lathe turns a paper roll while a marker lays down colored rings, with Japanese captions explaining the play. From a one-line brief, GPT-6.3 Astra handled concept, detailed design and the intro video.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/chetaslua/status/2135152253741011212"><img src="https://pbs.twimg.com/media/HaGVjRMb0AA6FV4?format=webp&amp;name=small" alt="Thread Knits a Sneaker in Code-Rendered Ad" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chetaslua-011212">Thread Knits a Sneaker in Code-Rendered Ad</a></b><br><sub>Claude Opus 5.6 · @chetaslua · 🔖 441 · <a href="https://x.com/chetaslua/status/2135152253741011212">prompt ↗</a></sub><br>A 36-second sneaker spot rendered purely in code by GPT Ada (top, taken from Higgsfield arena) and Claude Opus 5.6 (bottom) from one brief: yarn builds up the shoe&#x27;s upper, the mould inside slides away and someone steps in. The poster prefers Ada&#x27;s taste.</td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lanshu-085869">Zhuangzi&#x27;s giant fish becomes the soaring Peng</a></b><br><sub>GPT 6.3 · @lanshu · 🔖 441</sub><br>A colossal fish glides through undersea light and a vast bird soars over sunlit cloud seas, captioned with Zhuangzi&#x27;s lines in Chinese and English. The creator says GPT-6.3 Astra rendered it in original code and synthesized the music and ambience.</td><td width="50%" valign="top"><a href="https://x.com/CuiMao/status/2131624880613577041"><img src="https://pbs.twimg.com/amplify_video_thumb/2131624287073411072/img/eBE8sRkMuJjpORux?format=webp&amp;name=small" alt="A family story set inside the Qingming scroll" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cuimao-577041">A family story set inside the Qingming scroll</a></b><br><sub>GPT 6.3 · @CuiMao · 🔖 275</sub><br>A child wonders why three cups are set while father is still away, and the tale moves from that table to a crowded quay and a rice boat the whole city awaits, with bilingual subtitles. GPT 6.3 modelled and rendered it in Blender in about four hours, using 9,840 objects across roughly 1.5 square kilometres.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/gavinpurcell/status/2131545110831911318"><img src="https://pbs.twimg.com/amplify_video_thumb/2131544800595959808/img/BxDRN1kCHstsQFNu?format=webp&amp;name=small" alt="Animal chefs buried in popcorn, made in Blender" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gavinpurcell-911318">Animal chefs buried in popcorn, made in Blender</a></b><br><sub>GPT 6.3 · @gavinpurcell · 🔖 16</sub><br>A wide-eyed raccoon chef and a rabbit colleague fuss around a busy kitchen until popcorn swamps the whole team. GPT-6.3 Astra built it in a single pass in headless Blender, taking about 90 minutes on high.</td><td width="50%" valign="top"><a href="https://x.com/pradeepXkapoor/status/2131778739776401645"><img src="https://pbs.twimg.com/amplify_video_thumb/2131777901209272320/img/xZNtNEXYXfRhn7RQ?format=webp&amp;name=small" alt="Paper-craft boat voyage past a lantern bridge" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pradeepxkapoor-401645">Paper-craft boat voyage past a lantern bridge</a></b><br><sub>GPT 6.3 · @pradeepXkapoor · 🔖 1.1k · <a href="https://x.com/pradeepXkapoor/status/2131778744964845914">prompt ↗</a></sub><br>A red paper boat drifts down a layered-paper river, under a lantern-strung bridge and into a toy town where a child raises a star, rendered in code by GPT 6.3 Astra. The creator says no Blender or imported assets were used.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=teddyaisi-138338">J-horror last train as code-rendered camcorder footage</a></b><br><sub>GPT 6.2 · @teddyaisi · 🔖 776</sub><br>A camcorder-style look through an empty late-night carriage and a flooded station with burned-in timestamps, coded in Three.js with GPT Astra, Gemini and Claude models plus ElevenLabs audio.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gregisenberg-341854">Moonlit city and red umbrella answer life&#x27;s meaning</a></b><br><sub>GPT 6.3 · @gregisenberg · 🔖 523</sub><br>Asked what the meaning of life is, GPT 6.3 Astra replies with a 1080p animation: a moonlit skyline across water, a figure under a red umbrella and serif lines that speak to the viewer.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/gota_bara/status/2131732145635017167"><img src="https://pbs.twimg.com/amplify_video_thumb/2131729526887755776/img/4IHuEEaGOse5agEQ?format=webp&amp;name=small" alt="Big-eyed bee stars in a one-minute cartoon" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gota_bara-017167">Big-eyed bee stars in a one-minute cartoon</a></b><br><sub>GPT 6.3 · @gota_bara · 🔖 131 · <a href="https://x.com/gota_bara/status/2131732145635017167">prompt ↗</a></sub><br>A fuzzy bee mugs for the camera and drifts across a bright flower field in glossy 3D, with its own music. GPT-6.3 Astra made it from one open brief that let it set up any tools it wanted and aim for studio-cartoon quality.</td><td width="50%" valign="top"><a href="https://x.com/ai_teikoku/status/2131555385811341375"><img src="https://pbs.twimg.com/amplify_video_thumb/2131555284053336064/img/M5y3h_ew6UpU9Ox-?format=webp&amp;name=small" alt="Three-minute fantasy manga with speech bubbles and action" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ai_teikoku-341375">Three-minute fantasy manga with speech bubbles and action</a></b><br><sub>GPT 6.3 · @ai_teikoku · 🔖 9 · <a href="https://x.com/ai_teikoku/status/2131555385811341375">prompt ↗</a></sub><br>A boy in bed points out a black dragon beyond his window and a girl swings over a lamplit city, told in painted manga panels with speech bubbles. GPT-6.3 Astra picked the story and handled art, edit, music and effects from one short request.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/RainG999/status/2131554335557607767"><img src="https://pbs.twimg.com/amplify_video_thumb/2131551947132145664/img/hdHEQ8XW5fBBHZ3k?format=webp&amp;name=small" alt="Hooded flame guardian faces a colossal golden deity" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=raing999-607767">Hooded flame guardian faces a colossal golden deity</a></b><br><sub>GPT 6.3 · @RainG999 · 🔖 7 · <a href="https://x.com/RainG999/status/2131557488197791883">prompt ↗</a></sub><br>A hooded figure walks a rain-swept pier toward eye-bearing golden rings and a towering robed giant with a glowing halo. GPT-6.3 Astra built the 3D short, a little over two minutes long, entirely in code.</td><td width="50%" valign="top"><a href="https://x.com/FatherPhi/status/2131790748198821991"><img src="https://pbs.twimg.com/media/HZWj9DfbwAACEyg?format=webp&amp;name=small" alt="A little diving robot finally sees the sky" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fatherphi-821991">A little diving robot finally sees the sky</a></b><br><sub>GPT 6.3 · @FatherPhi · 🔖 7 · <a href="https://x.com/FatherPhi/status/2131790748198821991">prompt ↗</a></sub><br>A captioned film of about ten minutes follows Rook, a small lamp-lit robot in a painterly deep sea, to its first sight of the sky. The creator spent their remaining usage on an open request for the best story video GPT-6.3 Astra could make, done in one go.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/TheXSami/status/2131667096740245705"><img src="https://pbs.twimg.com/amplify_video_thumb/2131666918297759745/img/CfaIRZMOM7whW-Ae?format=webp&amp;name=small" alt="Wordless love story under autumn leaves and comets" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=thexsami-245705">Wordless love story under autumn leaves and comets</a></b><br><sub>GPT 6.3 · @TheXSami · 🔖 6 · <a href="https://x.com/TheXSami/status/2131667096740245705">prompt ↗</a></sub><br>Two young silhouettes share a bench at sunset under autumn branches; later an older pair sits under a red umbrella as two streaks of light draw together. GPT-6.3 Astra packed particles, cloth, water and score into one HTML file.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=raing999-412461">Planet-sized excavator swallows a moon&#x27;s mountains</a></b><br><sub>GPT 6.3 · @RainG999 · ♥ 11 · <a href="https://x.com/RainG999/status/2135273623359480281">prompt ↗</a></sub><br>A tiny amber-lit rover crosses a barren moon before three peaks rise and turn out to be ore in a colossal bucket wheel. GPT-6.3 Astra wrote the 41-second single-take short in Three.js and WebGL from a timed brief posted in the replies.</td>
</tr>
</table>

[All 16 in Stories and Short Films →](https://li-evan.github.io/awesome-ai-video-prompts/?m=gpt&c=story)

### ⚡ Action and VFX

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/cfenghub/status/2131925320290943045"><img src="https://pbs.twimg.com/amplify_video_thumb/2131864622886260736/img/SB3ZgGNGix7nvuzj?format=webp&amp;name=small" alt="Comet impact animated over generated still plates" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cfenghub-943045">Comet impact animated over generated still plates</a></b><br><sub>GPT 6.3 · @cfenghub · 🔖 36 · <a href="https://x.com/cfenghub/status/2131925320693661834">prompt ↗</a></sub><br>A comet drops from orbit, burns through the atmosphere as a glowing rock and ends in a vast fireball. The model made six background stills, then animated them frame by frame at 4K with Python, ModernGL and hand-written GLSL in under 22 minutes.</td><td width="50%" valign="top"><a href="https://x.com/PikoCosmicPanda/status/2131507544271245449"><img src="https://pbs.twimg.com/amplify_video_thumb/2131507444807598080/img/OI1TvL72x-VW8foN?format=webp&amp;name=small" alt="Kraken rising around a ship in a storm" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pikocosmicpanda-245449">Kraken rising around a ship in a storm</a></b><br><sub>GPT 6.3 · @PikoCosmicPanda · 🔖 5</sub><br>A ship cuts across dark water seen from above, a colossal tentacle rears up in a storm and a giant amber eye fills the frame. Made with GPT-6.3 Astra.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/camperaigg/status/2134707572410351933"><img src="https://pbs.twimg.com/amplify_video_thumb/2134707040497078272/img/EMFrW7uNCYBfzH3L?format=webp&amp;name=small" alt="Arctic wolves chase across a frozen lake" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=camperaigg-351933">Arctic wolves chase across a frozen lake</a></b><br><sub>GPT 6.3 · @camperaigg · 🔖 40</sub><br>White wolves race over glassy ice toward a low sun between snowy peaks. GPT Astra 6.3 built it entirely in Three.js; the creator reports 37 minutes of work costing $11.90.</td><td width="50%" valign="top"><a href="https://x.com/penginzmfe/status/2131883952625664228"><img src="https://pbs.twimg.com/amplify_video_thumb/2131883906102378496/img/sMZrGPqULrpcn8U6?format=webp&amp;name=small" alt="Starfighters dogfight past warships above a planet" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=penginzmfe-664228">Starfighters dogfight past warships above a planet</a></b><br><sub>GPT 6.3 · @penginzmfe · 🔖 8 · <a href="https://x.com/penginzmfe/status/2131883952625664228">prompt ↗</a></sub><br>Angular fighters weave between large warships and red and blue laser fire over a planet, with the camera chasing close behind. GPT-6.3 Astra produced it on the first try from a casual one-line request.</td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/kloss_xyz/status/2131917480549634217"><img src="https://pbs.twimg.com/amplify_video_thumb/2131879258838745088/img/EFidG2k5LILuMJhW?format=webp&amp;name=small" alt="Galloping horse that exists only in moving noise" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kloss_xyz-634217">Galloping horse that exists only in moving noise</a></b><br><sub>GPT 6.3 · @kloss_xyz · 🔖 48 · <a href="https://x.com/kloss_xyz/status/2131917609637675395">prompt ↗</a></sub><br>The frame is pure colored static, yet a galloping stallion appears while it plays and vanishes when paused. The creator says GPT-6.3 Astra reverse-engineered a viral style and coded the 16-second film in nine minutes.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=notjazii-515461">Bold poster type and a stitched butterfly reel</a></b><br><sub>GPT 6.3 · @notjazii · 🔖 642</sub><br>Giant letters slide around a red disc, a butterfly that looks like needlework fills the frame and a warped 3D word bends across a starry sky. The creator says GPT-6.3 Astra coded it all in about 15 minutes without outside assets.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/FornYapayZeka/status/2131821027994845539"><img src="https://pbs.twimg.com/amplify_video_thumb/2131820962769215488/img/sAzO-ZVGIarM6AZx?format=webp&amp;name=small" alt="Blue One-Eyed Mascot Fronts a Snappy Motion Edit" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fornyapayzeka-845539">Blue One-Eyed Mascot Fronts a Snappy Motion Edit</a></b><br><sub>GPT · @FornYapayZeka · 🔖 75</sub><br>A recurring one-eyed blue character moves through paper cards, app windows and a glowing fingerprint dial in a brisk motion-graphics edit. The creator cut it with Astra and rates the results best when Fable advises.</td><td width="50%" valign="top"><a href="https://x.com/lepadphone/status/2131492057311314319"><img src="https://pbs.twimg.com/amplify_video_thumb/2131490625912721408/img/0fYZPfIsmC5Qx91f?format=webp&amp;name=small" alt="Word tunnel and spinning star motion reel" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lepadphone-314319">Word tunnel and spinning star motion reel</a></b><br><sub>GPT 6.3 · @lepadphone · 🔖 47</sub><br>Repeated words swirl into a tunnel, huge distorted lettering sits behind a coiled ring and a faceted star spins on black. The creator says GPT-6.3 Astra finished the 16-second piece in under four minutes.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Leviwoyun/status/2131632369488851168"><img src="https://pbs.twimg.com/amplify_video_thumb/2131632102592708608/img/kp3woAJREAT9fafo?format=webp&amp;name=small" alt="Chrome blades bloom around a glossy red sphere" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leviwoyun-851168">Chrome blades bloom around a glossy red sphere</a></b><br><sub>GPT 6.3 · @Leviwoyun · 🔖 36 · <a href="https://x.com/Leviwoyun/status/2131632369488851168">prompt ↗</a></sub><br>Polished metal blades fan open like a turbine flower around a red ball, cutting between black and cream backdrops. GPT-6.3 Astra made it from an open brief to prove its motion-design skill in 15 seconds.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jun1228909-411045">Procedural promo from particle waves to ringed planet</a></b><br><sub>GPT 6.3 · @jun1228909 · 🔖 29 · <a href="https://x.com/jun1228909/status/2131492617477411045">prompt ↗</a></sub><br>A 30-second promo sweeps from shimmering particle waves through a blazing sun to a ringed planet above the sea, with music. GPT-6.3 Astra built it procedurally after being asked to show off without any media generators.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/abdulkadirkls/status/2135293909500567980"><img src="https://pbs.twimg.com/amplify_video_thumb/2135293878576074752/img/xUbHj93U6CAi0BuR?format=webp&amp;name=small" alt="One-word title cards tour Istanbul from airport to mosque" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=abdulkadirkls-567980">One-word title cards tour Istanbul from airport to mosque</a></b><br><sub>GPT 6.3 · @abdulkadirkls · 🔖 16</sub><br>After a plane and a yellow taxi at the airport, slim serif captions name a loaded kumpir, a dolphin leaping in the Bosphorus and a white ferry, ending on a domed mosque with tulips at sunset. The creator polished the prompt with Claude Opus 5.6 and had GPT-6.3 Astra generate the piece.</td><td width="50%" valign="top"><a href="https://x.com/baran__robin/status/2131832887301329112"><img src="https://pbs.twimg.com/amplify_video_thumb/2131832739468840960/img/R9wm6EQNQRE1HRSz?format=webp&amp;name=small" alt="Kinetic Type Self-Introduction by an AI Model" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=baran__robin-329112">Kinetic Type Self-Introduction by an AI Model</a></b><br><sub>GPT 6.3 · @baran__robin · 🔖 148 · <a href="https://x.com/baran__robin/status/2131832887301329112">prompt ↗</a></sub><br>Chunky 3D lettering, smoky textures and sliding colour blocks present what the model can do in a 30-second reel. The entire brief to GPT-6.3 Astra is a one-line self-introduction request shown in the post.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Suzacque/status/2131677079234339094"><img src="https://pbs.twimg.com/amplify_video_thumb/2131676738891796480/img/SvIsO0XGfAG42bTy?format=webp&amp;name=small" alt="One train rides on as whole worlds swap around it" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=suzacque-339094">One train rides on as whole worlds swap around it</a></b><br><sub>GPT 6.3 · @Suzacque · 🔖 5 · <a href="https://x.com/Suzacque/status/2131677079234339094">prompt ↗</a></sub><br>A train keeps to its rails as the scenery flips from a bridge above the clouds to chunky pixels, an undersea bridge, a neon city and deep space, with dizzying camera work. GPT-6.3 Astra made it inside the creator&#x27;s own Codex video setup.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1vbSKzHEkw/"><img src="https://i1.hdslb.com/bfs/archive/83d20928992c149370d004e4fec63179de093224.jpg@640w.webp" alt="Four Models Animate a Clock, Sea and Crane" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1vbskzhekw">Four Models Animate a Clock, Sea and Crane</a></b><br><sub>Claude Opus 5.6 · @是科学吖 · 🔖 3</sub><br>A two-minute code-only face-off between Opus 5.6, Opus 5.5, Fable 5.2 and GPT-6.3 Astra at max effort, each building offline web pages for a Song-era water clock, a storm in a bottle and a self-folding paper crane. Opus 5.6 also wrote the briefs and cut the video; listed totals put it at about 81 minutes and an estimated $25.90.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/jaimintf/status/2135147743366857013"><img src="https://pbs.twimg.com/amplify_video_thumb/2135147642653216768/img/K1mv_53L8f-FHS6A?format=webp&amp;name=small" alt="Three models animate onboarding from one prompt" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jaimintf-857013">Three models animate onboarding from one prompt</a></b><br><sub>Claude Opus 5.6 · @jaimintf · 🔖 802 · <a href="https://x.com/jaimintf/status/2135149226640470346">prompt ↗</a></sub><br>Side-by-side phone mockups compare Fable 5.2, GPT 6.3 Astra and Opus 5.6 on an identical prompt, each animating a splash screen and onboarding with little objects tumbling into place, all from code.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ai_masaou-697600">Four Models Build Identical Demos Side by Side</a></b><br><sub>Claude Opus 5.6 · @AI_masaou · 🔖 11</sub><br>A two-minute split screen running the same prompts through Sonnet 5.6, Opus 5.6, Opus 5.5 and GPT-6.3 Astra: a pre-dawn highway animation, a 3D fighting game, an MMORPG website, a sushi counter and more. The poster rates Opus 5.6 the clear winner.</td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=omarsar0-801925">Attention in LLMs Explained with Two Bats</a></b><br><sub>GPT 6.3 · @omarsar0 · 🔖 148 · <a href="https://x.com/omarsar0/status/2131836634903801925">prompt ↗</a></sub><br>Tokens, number vectors and query arrows animate step by step to show how context decides whether &quot;bat&quot; means the animal or the baseball bat. GPT-6.3 Astra produced the explainer from one short request.</td><td width="50%" valign="top"><a href="https://x.com/nicekate8888/status/2131603301489864815"><img src="https://pbs.twimg.com/amplify_video_thumb/2131602388645728256/img/MluHeobzZePNXA1_?format=webp&amp;name=small" alt="Lanting Preface brushwork rebuilt stroke by stroke" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nicekate8888-864815">Lanting Preface brushwork rebuilt stroke by stroke</a></b><br><sub>GPT 6.3 · @nicekate8888 · 🔖 152</sub><br>The scroll writes itself, then a study of the character 永 breaks its five brush landings into order and timing. GPT-6.3 Astra reverse-engineered the motion from one still copybook, reaching 89.19% ink overlap on that character.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/CrazyKaomei/status/2131632746955210886"><img src="https://pbs.twimg.com/amplify_video_thumb/2131632379336990720/img/BC9nZFrjc_rWqIEJ?format=webp&amp;name=small" alt="Code-drawn explainer scenes: vault, front page, army" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=crazykaomei-210886">Code-drawn explainer scenes: vault, front page, army</a></b><br><sub>GPT 6.3 · @CrazyKaomei · 🔖 143</sub><br>A vault floor plan with laser beams, a newspaper pinned to a case board and a map of an encircled army show off the creator&#x27;s open-source explainer skill. GPT-6.3 Astra ran it, drawing with Three.js and Canvas.</td><td width="50%" valign="top"><a href="https://x.com/gabrielchua/status/2122772868270579949"><img src="https://pbs.twimg.com/amplify_video_thumb/2122772170048946176/img/mJufzWpUxRjvWWw6?format=webp&amp;name=small" alt="GPT Explains How It Rebuilt All of Singapore" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gabrielchua-579949">GPT Explains How It Rebuilt All of Singapore</a></b><br><sub>GPT 6.2 · @gabrielchua · 🔖 83</sub><br>A two-minute explainer that GPT-6.2 Astra made about its own 1:1 Singapore replica, showing mapped streets, 120,000-plus streetlights and agents posting updates in Slack. The build ran 100+ Codex threads for over 100 hours.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/KevinVaghasiya5/status/2131762067904643442"><img src="https://pbs.twimg.com/amplify_video_thumb/2131761719878045696/img/4iSbNxGt72fAr0VI?format=webp&amp;name=small" alt="Glossy 3D explainer short with chunky captions" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kevinvaghasiya5-643442">Glossy 3D explainer short with chunky captions</a></b><br><sub>GPT 6.3 · @KevinVaghasiya5 · 🔖 78</sub><br>A vertical explainer about how a house can float: photo-like 3D shots of the house on water, a concrete block over a pool, a hull cutaway with lifting arrows, an anchor post and flexible pipes run under chunky captions. Made with GPT-6.3 Astra, Blender and ElevenLabs after studying popular 3D explainer videos, with the skill linked in a reply.</td><td width="50%" valign="top"><a href="https://x.com/CrazyKaomei/status/2132311549654229183"><img src="https://pbs.twimg.com/amplify_video_thumb/2132311014675013632/img/fCpllU9ATmAB4L6D?format=webp&amp;name=small" alt="Code-only montage in popular explainer channel styles" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=crazykaomei-229183">Code-only montage in popular explainer channel styles</a></b><br><sub>GPT 6.3 · @CrazyKaomei · 🔖 270</sub><br>A quick mix jumps from a 3D Roman forum to a night flight over the North Pole, a blueprint floor plan, a Cannae battle diagram and a transformer-layers graphic, each drawn like a different explainer channel, and ends on a wall of style samples. It demos the creator&#x27;s open-source explainer skill, rendered purely with code by GPT-6.3 Astra.</td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Jimosax/status/2132180309798183023"><img src="https://pbs.twimg.com/amplify_video_thumb/2132179645202345984/img/P5L839HZWjBZXhxb?format=webp&amp;name=small" alt="1848 Cincinnati Riverfront Rebuilt From One Daguerreotype" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jimosax-183023">1848 Cincinnati Riverfront Rebuilt From One Daguerreotype</a></b><br><sub>GPT 6.3 · @Jimosax · 🔖 966</sub><br>Starting from a single period photograph, a team of GPT-6.3 Astra agents rebuilt the city&#x27;s steamboat landing and streets, writing their own GPU path tracer and physics-based sound engine instead of using a video model or Blender.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aravsrinivas-702097">Voyager 1 ray-traced from launch to interstellar space</a></b><br><sub>GPT 6.3 · @AravSrinivas · 🔖 58</sub><br>A two-minute documentary-style flight passes Jupiter, drifts through Saturn&#x27;s ring ice and reaches the Pale Blue Dot, with dated captions. Inside Perplexity Computer, agents running Opus 5.6 and Astra 6.3 wrote a C++ and Vulkan ray tracer and scored the film with real plasma-wave recordings.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Heyotter666/status/2131743374155690094"><img src="https://pbs.twimg.com/amplify_video_thumb/2131737680811814914/img/Et_c-8U50_dkxRRJ?format=webp&amp;name=small" alt="1860s San Francisco Chinatown rebuilt in 3D" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=heyotter666-690094">1860s San Francisco Chinatown rebuilt in 3D</a></b><br><sub>GPT 6.3 · @Heyotter666 · 🔖 6</sub><br>Lantern-strung shopfronts with Chinese signs, a remittance office and a close-up of a letter home, captioned to follow a labourer sending money to parents in Xinning. Built with GPT-6.3 Astra and Blender in about two hours.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=delroy715-625329">The Old Summer Palace rebuilt for a walkthrough</a></b><br><sub>GPT 6.3 · @Delroy715 · 🔖 342 · <a href="https://x.com/Delroy715/status/2131678339857625329">prompt ↗</a></sub><br>Camera passes drift by lakeside halls with grey tiled roofs, blossoming trees and a white pavilion atop a rockery. The creator says GPT-6.3 Astra studied the Forty Scenes paintings and historical records, modelled in Blender and animated in Three.js for a seven-minute tour.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/cnyzgkc/status/2131784953285538126"><img src="https://pbs.twimg.com/amplify_video_thumb/2131784777963548672/img/IsTAkBTleIGJ5Sm7?format=webp&amp;name=small" alt="Qingming Scroll rebuilt as a 3D river city" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cnyzgkc-538126">Qingming Scroll rebuilt as a 3D river city</a></b><br><sub>GPT 6.3 · @cnyzgkc · 🔖 41</sub><br>A boat sits under the arched bridge and the view travels past shopfronts to the city gate in soft painterly light. GPT-6.3 Astra built it in Blender in one pass from a shared reconstruction prompt that asks for a city without people.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tomiyasu16-745268">Battle of Sekigahara Rebuilt as a 3D Documentary</a></b><br><sub>GPT 6.3 · @tomiyasu16 · 🔖 33 · <a href="https://x.com/tomiyasu16/status/2131950039425745268">prompt ↗</a></sub><br>GPT-6.3 Astra, asked for a realistic 3D take on Sekigahara, staged cavalry, dust and hoofbeats under Japanese captions. When the creator asked how, it said it had built its own 3D engine in C++.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/AkshikaW/status/2131841432574886272"><img src="https://pbs.twimg.com/amplify_video_thumb/2131841246351998977/img/fUJBhu0jgUNP3XcK?format=webp&amp;name=small" alt="Sigiriya rock fortress brought back to life" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=akshikaw-886272">Sigiriya rock fortress brought back to life</a></b><br><sub>GPT 6.3 · @AkshikaW · 🔖 31</sub><br>A vertical captioned short retells Prince Kashyapa&#x27;s story at Sigiriya through golden views of the rock fortress, its water gardens and an army at sunset, produced in ChatGPT.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dpkomiseri-424559">1453 siege of Constantinople in captioned 3D</a></b><br><sub>GPT 6.3 · @dpkomiseri · 🔖 29 · <a href="https://x.com/dpkomiseri/status/2131493726673424559">prompt ↗</a></sub><br>City walls, tent camps, ships and massed troops pass through dated scenes with Turkish captions recounting the conquest, all produced from a one-line request.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kunal_twts/status/2131724956014711037"><img src="https://pbs.twimg.com/amplify_video_thumb/2131724541898674176/img/ulE8N4V6C3JFTe48?format=webp&amp;name=small" alt="French pit headframes, from intact to war ruins" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kunal_twts-711037">French pit headframes, from intact to war ruins</a></b><br><sub>GPT 6.3 · @kunal_twts · 🔖 2 · <a href="https://x.com/kunal_twts/status/2131724956014711037">prompt ↗</a></sub><br>Two tall steel towers at a northern French coal pit stand whole, the camera skims through their fiery wartime collapse, and the clip settles on a 1919 panorama of ruined Lens. It was made with GPT 6.3 Astra.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/harryworld/status/2103495753335460295"><img src="https://pbs.twimg.com/amplify_video_thumb/2103495077926707200/img/YYBGxFDPsxfA6HGx?format=webp&amp;name=small" alt="Sand animation of 100 years of Hong Kong" width="52%"></a></p><b><a href="../prompts/history.md#sand-animation-of-100-years-of-hong-kong">Sand animation of 100 years of Hong Kong</a></b><br><sub>Claude Opus 5.5 · @harryworld · 🔖 1</sub><br>A 2-minute sand-animation-style story of a century of Hong Kong history with music and sound design, shown in the lower half of the video, with GPT-6 Astra&#x27;s version on top.</td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/ZryMiller/status/2131553235622375444"><img src="https://pbs.twimg.com/amplify_video_thumb/2131552203215441920/img/a_ZdcnDukr-mLoiR?format=webp&amp;name=small" alt="Liquid silver droplets playing an invented harp" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=zrymiller-375444">Liquid silver droplets playing an invented harp</a></b><br><sub>GPT 6.3 · @ZryMiller · 🔖 23</sub><br>Metal strings twist into a figure-eight harp floating in space while silver drops travel along and sound them, with a song written for the instrument. The creator reports 3 hours 18 minutes and $32.75.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nayuengin-832968">One-shot humanity song with painterly lyric video</a></b><br><sub>GPT 6.3 · @nayuengin · 🔖 694 · <a href="https://x.com/nayuengin/status/2131495293971832968">prompt ↗</a></sub><br>Warm painterly shots of a sleeping child held close, a glowing fingertip and feet beside a lit doorway play under Japanese lyrics. From one open request, GPT-6.3 Astra wrote a moving song about humanity with SunoMCP, kept the take it liked and made the video.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=colooooors-121084">Virtual Hands Play Any MIDI File on Piano</a></b><br><sub>GPT 6.3 · @colooooors · 🔖 95</sub><br>Two lifelike hands work a piano keyboard as coloured notes rain down, driven by whatever MIDI file is loaded. The browser project was built partly with Astra 6.3 and partly with Claude Opus 5.6.</td><td width="50%" valign="top"><a href="https://x.com/rascal8023/status/2131959400462180772"><img src="https://pbs.twimg.com/amplify_video_thumb/2131945056160653312/img/QWm8e1Rd0LcvZYH5?format=webp&amp;name=small" alt="Candy-bright lyric video for a gyaru girl" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rascal8023-180772">Candy-bright lyric video for a gyaru girl</a></b><br><sub>GPT 6.3 · @rascal8023 · 🔖 54 · <a href="https://x.com/rascal8023/status/2131959400462180772">prompt ↗</a></sub><br>A gyaru-style anime heroine, drawn both chibi and in close-up, poses in a café booth and pink patterned scenes with a melon soda float, cherries and hearts while Japanese lyrics pop in. GPT-6.3 Astra built it in about 20 minutes from three images and a short brief, making the song through Suno.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/noel_ai_lab/status/2131985164964348211"><img src="https://pbs.twimg.com/amplify_video_thumb/2131985131946831872/img/CjbPkY77iXCTi2Ja?format=webp&amp;name=small" alt="Lyrics stack into a neon city that explodes" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=noel_ai_lab-348211">Lyrics stack into a neon city that explodes</a></b><br><sub>GPT 6.3 · @noel_ai_lab · 🔖 34 · <a href="https://x.com/noel_ai_lab/status/2131985164964348211">prompt ↗</a></sub><br>Japanese lyric characters pile into a 3D city on each kick drum, the camera yanks back and the chorus blows everything apart. GPT-6.3 Astra got a song made through Suno, analysed its beat and vocal timing, then rendered it all in code.</td><td width="50%" valign="top"><a href="https://x.com/notoro_ai/status/2131923256752193733"><img src="https://pbs.twimg.com/amplify_video_thumb/2131920907350482944/img/jvrfmgPtTv0VwZ1o?format=webp&amp;name=small" alt="Pop anime lyric video from one illustration" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=notoro_ai-193733">Pop anime lyric video from one illustration</a></b><br><sub>GPT 6.3 · @notoro_ai · 🔖 23 · <a href="https://x.com/notoro_ai/status/2131923256752193733">prompt ↗</a></sub><br>A blonde character in a red beret and striped top appears among stars, stripes and bouncing Japanese lyrics. The 3:45 video came from one drawing, a song and its lyrics in about 30 minutes.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mmmryo-310367">Lo-fi pixel MV about a town of urban legends</a></b><br><sub>GPT 6.3 · @mmmryo · 🔖 8 · <a href="https://x.com/mmmryo/status/2131973104763310367">prompt ↗</a></sub><br>Ghosts crowd a convenience store, the urban-legend caller Mary rings a phone and a station sign reads Kisaragi in a night-to-dawn pixel MV that returns to the shop for its finale. GPT-6.3 Astra animated a song from ACE Music v1 Flash, and the brief is posted.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kuga_rage-966995">Only the Right Shoulder, a rainy anime ballad</a></b><br><sub>GPT 6.3 · @kuga_rage · 🔖 4 · <a href="https://x.com/kuga_rage/status/2131864402873966995">prompt ↗</a></sub><br>Warm anime stills of a teary smile, a lone figure outside a lit diner and an umbrella on a rain-soaked crossing carry Japanese lyrics. Asked only for a tear-jerking video, GPT-6.3 Astra handled lyrics, the Suno song, artwork and editing.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=red8358-497205">Anime girl, rain and glowing fish music video</a></b><br><sub>GPT 6.3 · @REd8358 · 🔖 4 · <a href="https://x.com/REd8358/status/2131902168026497205">prompt ↗</a></sub><br>A girl in headphones reaches for a luminous fish in a rainy city, drifts underwater and sheds a tear that mirrors the sunset. GPT-6.3 Astra analyzed the creator&#x27;s Suno track, then made 48 drawings and cut them into 118 shots.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=guriham_lab-478475">A music video starring its own synth formulas</a></b><br><sub>GPT 6.3 · @guriham_lab · 🔖 3 · <a href="https://x.com/guriham_lab/status/2131659509307478475">prompt ↗</a></sub><br>Each layer of a 136-second electronic track, from lead to bass and pad, appears as its equation beside a live waveform and a looping trace. GPT-6.3 Astra was asked simply to make music with mathematics.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=wenwen11703261-665999">Erupting volcano diorama spinning on a record player</a></b><br><sub>GPT 6.3 · @wenwen11703261 · 🔖 1</sub><br>A vinyl turntable carries a miniature volcano wrapped in glowing spiral tracks and drifting embers, themed on a favourite song. GPT-6.3 Astra built it, and the creator says one usage window now covered about five rounds of changes.</td><td width="50%" valign="top"><a href="https://x.com/imjustnewatai/status/2131510792445206581"><img src="https://pbs.twimg.com/amplify_video_thumb/2131510411820154881/img/CWl3IsCR-6gAWQ9N?format=webp&amp;name=small" alt="Original Sonata in Early-Beethoven Style With Live Score" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=imjustnewatai-206581">Original Sonata in Early-Beethoven Style With Live Score</a></b><br><sub>GPT 6.3 · @imjustnewatai · 🔖 928</sub><br>GPT-6.3 Astra was challenged to write an original piano movement in strict sonata form, modeled on early Beethoven; the video plays all 144 measures with a lit keyboard and the score running underneath.</td>
</tr>
</table>

[All 16 in Music Videos and Lyrics →](https://li-evan.github.io/awesome-ai-video-prompts/?m=gpt&c=music)

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/dkundel/status/2131537806073684464"><img src="https://pbs.twimg.com/amplify_video_thumb/2131537682861879296/img/BXnfhK8tswbDWYcF?format=webp&amp;name=small" alt="Photoreal sunset forest drive from a homemade renderer" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dkundel-684464">Photoreal sunset forest drive from a homemade renderer</a></b><br><sub>GPT 6.3 · @dkundel · 🔖 1.2k · <a href="https://x.com/dkundel/status/2131537806073684464">prompt ↗</a></sub><br>From the driver&#x27;s seat, a wet road winds through sparse autumn trees toward a low sun, with lens flares and reflections on the glass. On a six-hour budget, one GPT-6.3 Astra run wrote its own GPU renderer to make the 40 seconds.</td><td width="50%" valign="top"><a href="https://www.reddit.com/r/ChatGPT/comments/1ykeeo2/gpt63_astra_ran_blender_on_my_macbook_and_made_a/"><img src="https://external-preview.redd.it/Y3lqN3Vma25mZzdpMfja_fvepXB94iqi4EaN6lVn__O9w-90ho9wnBta_wBq.png?format=pjpg&amp;auto=webp&amp;s=52c8c0085494d8fd8bf31212c93c61cfdd8fd416" alt="Hyderabad rebuilt as a miniature title-sequence city" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=skyrams1894-1ykeeo2">Hyderabad rebuilt as a miniature title-sequence city</a></b><br><sub>GPT 6.3 · u/skyrams1894 · ♥ 3.8k</sub><br>A fantasy-series-style opening that sweeps over Hyderabad&#x27;s lake, cable bridge and towers in miniature. GPT-6.3 Astra gathered reference photos, scripted the scene and drove Blender on a MacBook, condensing OpenStreetMap data on 727,586 buildings into 5,310 miniatures. No video model was used.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/BlendiByl/status/2133409253071171844"><img src="https://pbs.twimg.com/amplify_video_thumb/2133408974728781824/img/IapOz-p0nhGc6U0G?format=webp&amp;name=small" alt="Browser Tornado Simulation With Live Vortex Readouts" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=blendibyl-171844">Browser Tornado Simulation With Live Vortex Readouts</a></b><br><sub>GPT 6.3 · @BlendiByl · 🔖 691</sub><br>A storm chaser&#x27;s drive toward a twister over farmland, with overlays exposing its rotating rings, wind speed and humidity. GPT-6.3 researched tornado physics to simulate updrafts and pressure drops in a browser, and the project is open source.</td><td width="50%" valign="top"><a href="https://x.com/DerekNee/status/2131346725185175783"><img src="https://pbs.twimg.com/amplify_video_thumb/2131334357331972096/img/yQlHhgNUkP7xpqKK?format=webp&amp;name=small" alt="Flight through 570 ink-painted mountain peaks in 3D" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dereknee-175783">Flight through 570 ink-painted mountain peaks in 3D</a></b><br><sub>GPT 6.3 · @DerekNee · 🔖 436</sub><br>The camera glides 10 km over misty Chinese-ink summits from pale daylight into a moonlit night. Seventeen Nano Banana 3 paintings were expanded in code into 570 true 3D peaks and path-traced in Blender by GPT-6.3 Astra working with Opus 5.5, with no video model, and it is also an open-source flyable web game.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/gabrielchua/status/2131510090822029437"><img src="https://pbs.twimg.com/amplify_video_thumb/2131508087584690176/img/lScYyT6puw6QFeeZ?format=webp&amp;name=small" alt="A butterfly travels from blossom to orbit" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gabrielchua-029437">A butterfly travels from blossom to orbit</a></b><br><sub>GPT 6.3 · @gabrielchua · 🔖 433 · <a href="https://x.com/gabrielchua/status/2131510093833531459">prompt ↗</a></sub><br>Asked to greet the world, GPT-6.3 Astra follows a red butterfly from sunlit blossoms through a giant brass orrery to a swarm above Earth&#x27;s night side. The creator says it took a single attempt and posted the prompt.</td><td width="50%" valign="top"><a href="https://x.com/Toshi_nyaruo_AI/status/2131588636546322864"><img src="https://pbs.twimg.com/amplify_video_thumb/2131587668404559872/img/VYnNoedTdstNvrpR?format=webp&amp;name=small" alt="Code-only reef dive past jellyfish and whale shark" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=toshi_nyaruo_ai-322864">Code-only reef dive past jellyfish and whale shark</a></b><br><sub>GPT 6.3 · @Toshi_nyaruo_AI · 🔖 130 · <a href="https://x.com/Toshi_nyaruo_AI/status/2131588636546322864">prompt ↗</a></sub><br>The camera swims over a coral reef, through glowing jellyfish and beneath a whale shark in shafts of light. GPT-6.3 Astra built it procedurally with an original score, using no stock, generated or recorded media.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/lucian__03/status/2131599875028730286"><img src="https://pbs.twimg.com/amplify_video_thumb/2131599579934228480/img/QzRn7qBnL6tpAgrD?format=webp&amp;name=small" alt="Translucent jellyfish pulsing through deep blue water" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lucian__03-730286">Translucent jellyfish pulsing through deep blue water</a></b><br><sub>GPT 6.3 · @lucian__03 · 🔖 20 · <a href="https://x.com/lucian__03/status/2131599875028730286">prompt ↗</a></sub><br>An interactive jellyfish showcase where an Aequorea crystal jelly and a Cyanea lion&#x27;s mane pulse through deep blue water, long tentacles trailing, each named on screen. The creator says GPT-6.3 Astra coded all of it in Three.js in about 20 minutes from one open request.</td><td width="50%" valign="top"><a href="https://x.com/OpenAI/status/2135014455620846027"><img src="https://pbs.twimg.com/amplify_video_thumb/2135011436892196864/img/aixrjHZXRd40k2Xl?format=webp&amp;name=small" alt="Rally car cockpit built in Blender from text" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=openai-846027">Rally car cockpit built in Blender from text</a></b><br><sub>GPT Ada · @OpenAI · 🔖 7.1k</sub><br>From inside a rally car, wipers clear rain off the windshield on a wet forest road, then a breakdown view shows the driver, roll cage and reflective glass. OpenAI says its Voyager model GPT-Ada built the scene in Blender from a written description.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/studio_yebisu/status/2131579293029597259"><img src="https://pbs.twimg.com/amplify_video_thumb/2131579184141185025/img/qwXyeJ6WtQ8EdRGQ?format=webp&amp;name=small" alt="Photoreal summer scenes written in C++ by Astra" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=studio_yebisu-597259">Photoreal summer scenes written in C++ by Astra</a></b><br><sub>GPT 6.3 · @studio_yebisu · 🔖 3.6k</sub><br>Misty mountains, a quiet street with a small truck and red postbox, a canal, a level crossing, flooded paddies at sunset and a firefly on a leaf, with no live footage: GPT-6.3 Astra wrote C++ that was rendered in Angelo, a Blender fork. The creator reports 19 shots, about 32 million polygons and roughly an hour of work.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/venturetwins/status/2131605814012154240"><img src="https://pbs.twimg.com/amplify_video_thumb/2131605771993718784/img/gHEnhysn52Gsgl5X?format=webp&amp;name=small" alt="Narrated 3D house tour built from a listing" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=venturetwins-154240">Narrated 3D house tour built from a listing</a></b><br><sub>GPT 6.3 · @venturetwins · 🔖 2.1k</sub><br>A vertical walkthrough glides past bedrooms, a bathroom and hallways with a spoken tour. The creator says GPT-6.3 Astra built the 3D render from a Zillow link, placed rooms according to the floor plan and went back to fix mistakes it noticed itself.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/prasenx/status/2131815679796052441"><img src="https://pbs.twimg.com/amplify_video_thumb/2131814774266892288/img/YCcyCIjUpO-GNZiL?format=webp&amp;name=small" alt="Trawler fights home through a stormy night sea" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=prasenx-052441">Trawler fights home through a stormy night sea</a></b><br><sub>GPT 6.3 · @prasenx · 🔖 1.2k</sub><br>Seen from the wheel and from behind, a small red boat rides heavy swell past a lighthouse into a lit harbor. GPT-6.3 Astra built it in three.js without model files in about 40 minutes, orchestrated by Opus 5.5.</td><td width="50%" valign="top"><a href="https://x.com/alin_zone/status/2131613273611247986"><img src="https://pbs.twimg.com/amplify_video_thumb/2131612695732572161/img/lTIIihDhev0zFl7Y?format=webp&amp;name=small" alt="Sea-crossing train rendered to pass as real footage" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alin_zone-247986">Sea-crossing train rendered to pass as real footage</a></b><br><sub>GPT 6.3 · @alin_zone · 🔖 899</sub><br>A red-and-white railcar crosses open water, followed by its green-benched interior and a sunset run. GPT-6.3 Astra reworked the Blender scene under a prompt to keep re-rendering until reviewing sub-agents judge it real.</td>
</tr>
</table>

[All 51 in Worlds, 3D and Scenery →](https://li-evan.github.io/awesome-ai-video-prompts/?m=gpt&c=worlds)

### 🎮 Games and Characters

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/TokenGremlin/status/2131553197080576035"><img src="https://pbs.twimg.com/amplify_video_thumb/2131553070819446785/img/o0dI1g4WJSqz8Q2_?format=webp&amp;name=small" alt="Caped cyclist rides through a painterly sunflower valley" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tokengremlin-576035">Caped cyclist rides through a painterly sunflower valley</a></b><br><sub>GPT 6.3 · @TokenGremlin · 🔖 5.3k</sub><br>A playable countryside with sunflower fields, a windmill, turquoise water and a floating rock, explored by bicycle with a speed dial and minimap. GPT-6.3 Astra built it in about 71 minutes as one HTML page below 15 MB with nothing loaded from outside.</td><td width="50%" valign="top"><a href="https://x.com/BlendiByl/status/2134358303241384348"><img src="https://pbs.twimg.com/amplify_video_thumb/2134353920612823040/img/Lszzb151mZaIdzWI?format=webp&amp;name=small" alt="AI video clips rebuilt as rigged 3D creatures" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=blendibyl-384348">AI video clips rebuilt as rigged 3D creatures</a></b><br><sub>GPT 6.3 · @BlendiByl · 🔖 1.3k</sub><br>A dragon, a spider-like creature, a white beast, a scarfed ninja and a caped warrior move through a playable demo, with AI footage shown beside its 3D version. The creator made reference footage in Kling 4.5 as well as Seedance 2.6, then had GPT-6.3 Astra rebuild each movement on 3D rigs one frame at a time.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/mattshumer_/status/2131474253505573013"><img src="https://pbs.twimg.com/amplify_video_thumb/2131474037519921152/img/wh2qEhDb9W9OmStM?format=webp&amp;name=small" alt="First-person demolition game with collapsing city buildings" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mattshumer_-573013">First-person demolition game with collapsing city buildings</a></b><br><sub>GPT 6.3 · @mattshumer_ · 🔖 10.9k</sub><br>Gameplay from a first-person shooter where explosive shots tear chunks out of office blocks above a wet city street. The post calls it a one-shot and links a playable version; the creator&#x27;s video review shows it took rounds of feedback, with Claude Opus directing GPT-6.3 agents for under a day.</td><td width="50%" valign="top"><a href="https://x.com/Alex_Vainshtein/status/2134643403908432040"><img src="https://pbs.twimg.com/amplify_video_thumb/2134642895944605696/img/tecxqLsZgt8tLHKI?format=webp&amp;name=small" alt="Photoreal zero-gravity salvage game in first person" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alex_vainshtein-432040">Photoreal zero-gravity salvage game in first person</a></b><br><sub>GPT 6.3 · @Alex_Vainshtein · 🔖 1.8k</sub><br>Gloved hands work a glowing cockpit, then float past station panels and a cluttered repair bench. GPT 6.3 Astra assembled the playable slice in Unreal Engine 5.9 with Blender, and Opus 5.5 did the realism polish and recording.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=re7_ai-497137">HD-2D pixel RPG with lantern towns and boss fights</a></b><br><sub>GPT 6.3 · @Re7_AI · 🔖 1.7k</sub><br>Pixel heroes walk through a lantern-lit town and a glowing forest, then fight a boss with a turn-order bar on screen. The creator says the playable game took two days with no prior Godot experience, built with GPT-6.3 Astra and Nano Banana 3.</td><td width="50%" valign="top"><a href="https://x.com/quadcode_ai/status/2103959994685128846"><img src="https://pbs.twimg.com/amplify_video_thumb/2103959807036153856/img/37noZp_PzewJfHuz?format=webp&amp;name=small" alt="First-person crossbow fight against a sea leviathan" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=quadcode_ai-128846">First-person crossbow fight against a sea leviathan</a></b><br><sub>GPT 6 · @quadcode_ai · 🔖 1.1k</sub><br>From a pitching boat, the player fires a crossbow at glowing weak points on a rocky sea monster until a slain banner appears. The creator credits GPT-6 Sol and Opus 5.5 working with Unreal and Blender.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/op7418/status/2134840940666003521"><img src="https://pbs.twimg.com/amplify_video_thumb/2134840802262351872/img/nwwYuVechEJSutEP?format=webp&amp;name=small" alt="Wuxia Action Game With Waterfalls and Rune Arenas" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=op7418-003521">Wuxia Action Game With Waterfalls and Rune Arenas</a></b><br><sub>GPT 6.3 · @op7418 · 🔖 999</sub><br>A wuxia action game with waterfall platforms, fire-lit duels and circular arenas. GPT-6.3 Astra ran for 37 hours in persistent mode, building 27 maps and 108 starting loadouts in Three.js; the creator also used Tripo, Jimeng, Midjourney and Suno.</td><td width="50%" valign="top"><a href="https://x.com/BlendiByl/status/2131676043299921976"><img src="https://pbs.twimg.com/amplify_video_thumb/2131675399860133888/img/1wd3OvWMPUv8RLsr?format=webp&amp;name=small" alt="Explore the Rooms of a Strolling Mechanical House" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=blendibyl-921976">Explore the Rooms of a Strolling Mechanical House</a></b><br><sub>GPT 6.3 · @BlendiByl · 🔖 749</sub><br>A playable browser world where you explore a house from the inside as it walks across a painterly countryside. First built in one shot with GPT-6.3 Astra and then refined; the creator names Howl&#x27;s Moving Castle as the inspiration.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/op7418/status/2132077646934888751"><img src="https://pbs.twimg.com/amplify_video_thumb/2132077094800859136/img/ZtuP2EmbaA0MlGJB?format=webp&amp;name=small" alt="Mecha Flight Game Soaring Between Floating Islands" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=op7418-888751">Mecha Flight Game Soaring Between Floating Islands</a></b><br><sub>GPT 6.3 · @op7418 · 🔖 698</sub><br>A playable flying game where a mech dives past cliffs, sunbeams and cloud-wrapped floating islands. GPT-6.3 Astra built it during a six-hour persistent run.</td><td width="50%" valign="top"><a href="https://x.com/RezAIT00/status/2131490871396663501"><img src="https://pbs.twimg.com/amplify_video_thumb/2131490352137646080/img/lGs-sf2kwV26eIiC?format=webp&amp;name=small" alt="Night-Time Sci-Fi Shooter With Red Attack Drones" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rezait00-663501">Night-Time Sci-Fi Shooter With Red Attack Drones</a></b><br><sub>GPT 6.3 · @RezAIT00 · 🔖 536 · <a href="https://x.com/RezAIT00/status/2131490871396663501">prompt ↗</a></sub><br>A first-person shooter with red drones, muzzle flashes and fiery blasts in an industrial compound. GPT-6.3 Astra built the game and a trailer in about 18 minutes from the one-line prompt given in the post.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/dashiAIxz/status/2125104711863091427"><img src="https://pbs.twimg.com/amplify_video_thumb/2125097940817756160/img/WJo5oT47S_fuBtos?format=webp&amp;name=small" alt="Photoreal racing footage an agent built in Blender" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dashiaixz-091427">Photoreal racing footage an agent built in Blender</a></b><br><sub>GPT 6.2 · @dashiAIxz · 🔖 227 · <a href="https://x.com/dashiAIxz/status/2125104711863091427">prompt ↗</a></sub><br>Race cars chase and drift around a realistic circuit in footage an agent assembled in Blender with Sketchfab and Tripo3D assets. The short open-ended Chinese prompt is in the post; GPT 6.2 Astra, Opus 5.5 and DeepSeek V4 Flash each ran it.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=remoteugur-576620">Self-Playing First-Person WWI Trench in Pure Code</a></b><br><sub>GPT 6.3 · @remoteugur · 🔖 51 · <a href="https://x.com/remoteugur/status/2131566944507576620">prompt ↗</a></sub><br>Smoke columns, shattered trees and distant fires surround a first-person rifleman as a First World War trench scene plays by itself. GPT-6.3 Astra wrote it in Three.js in 18 minutes from a single Turkish sentence, with no external models or textures.</td>
</tr>
</table>

[All 21 in Games and Characters →](https://li-evan.github.io/awesome-ai-video-prompts/?m=gpt&c=game)

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/justalexoki/status/2131879405341524323"><img src="https://pbs.twimg.com/amplify_video_thumb/2131879044752826368/img/xDH44vZmPO2lXeOy?format=webp&amp;name=small" alt="Deliberate AI-Slop Parody Starring a Cartoon Granny" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=justalexoki-524323">Deliberate AI-Slop Parody Starring a Cartoon Granny</a></b><br><sub>GPT 6.3 · @justalexoki · 🔖 29 · <a href="https://x.com/justalexoki/status/2131879405341524323">prompt ↗</a></sub><br>Told to produce the most over-the-top AI slop it could, GPT-6.3 Astra returned a vertical fever dream with a bespectacled grandma, a talking gadget mascot and shouting captions.</td><td width="50%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/Kiana_Liang0609/status/2103035980068557220"><img src="https://pbs.twimg.com/amplify_video_thumb/2103035308782870528/img/meLCmoOBQTiCIoXQ?format=webp&amp;name=small" alt="Parkour jump with frame-by-frame look swaps" width="52%"></a></p><b><a href="../prompts/remix.md#parkour-jump-with-frame-by-frame-look-swaps">Parkour jump with frame-by-frame look swaps</a></b><br><sub>Claude Opus 5.5 · @Kiana_Liang0609 · 🔖 1</sub><br>A 10-second bullet-time parkour jump generated with Seedance 2.5, then restyled frame by frame; Opus redrew 189 frames across 11 looks. In the video Opus 5.5&#x27;s result is on top and GPT-6 Sol&#x27;s is below.</td><td width="50%"></td>
</tr>
</table>

### 🪞 AI on Itself

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/TuyetloanP81840/status/2131968360615125440"><img src="https://pbs.twimg.com/amplify_video_thumb/2131965636897370112/img/84AfU9vGeeifOlrH?format=webp&amp;name=small" alt="A glass whale flies from ocean to Saturn" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tuyetloanp81840-125440">A glass whale flies from ocean to Saturn</a></b><br><sub>GPT 6.3 · @TuyetloanP81840 · 🔖 98 · <a href="https://x.com/TuyetloanP81840/status/2131968360615125440">prompt ↗</a></sub><br>In one 44-second take, a translucent whale swims up from the sea, soars over a sunlit city and reaches Saturn, with sound, piano and Chinese narration. GPT-6.3 Astra generated it all in code in about 21 minutes.</td><td width="50%" valign="top"><a href="https://x.com/gabrielchua/status/2131494213598777642"><img src="https://pbs.twimg.com/amplify_video_thumb/2131493842314817536/img/HrpDWSfsnrio4WFb?format=webp&amp;name=small" alt="Surreal Plastic Chairs on a White Salt Flat" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gabrielchua-777642">Surreal Plastic Chairs on a White Salt Flat</a></b><br><sub>GPT 6.3 · @gabrielchua · 🔖 14 · <a href="https://x.com/gabrielchua/status/2131494216870338751">prompt ↗</a></sub><br>Rows of white plastic chairs fill a bright salt flat, one takes to the air near a lone red chair, and chairs later stack into a tall form. GPT-6.3 Astra made the film after being asked to introduce itself in a way nobody could scroll past.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gabrielchua-021740">Star-flecked whales drift from deep sea to clouds</a></b><br><sub>GPT 6.3 · @gabrielchua · 🔖 232 · <a href="https://x.com/gabrielchua/status/2131468192241565812">prompt ↗</a></sub><br>Told to introduce itself cinematically without image generation, GPT-6.3 Astra rendered whales gliding through shafts of ocean light, then over sunset clouds beside a tiny boat carrying a red-clad figure. The open-ended prompt is in a reply.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mayuu_france-983643">AI introduces itself through iris, eclipse and face</a></b><br><sub>GPT 6.3 · @Mayuu_France · 🔖 11 · <a href="https://x.com/Mayuu_France/status/2131589130005983643">prompt ↗</a></sub><br>A one-minute film of GPT-6.3 Astra presenting itself moves from a glowing iris to an eclipse over water and a face made of particles. The brief demanded a self-written C++23 renderer and procedural assets throughout, with no game engines or generated imagery.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/FiniYang/status/2131997338805936492"><img src="https://pbs.twimg.com/amplify_video_thumb/2131980215392112640/img/8naQEs30e4jUp2OK?format=webp&amp;name=small" alt="One-take paper-bird flight from future city to stars" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=finiyang-936492">One-take paper-bird flight from future city to stars</a></b><br><sub>GPT 6.3 · @FiniYang · 🔖 5 · <a href="https://x.com/FiniYang/status/2131997338805936492">prompt ↗</a></sub><br>A glowing orange paper bird leads one unbroken flight past a waterfront structure and spiralling towers into a starfield, as GPT-6.3 Astra&#x27;s self-introduction. The shared prompt bans image generation and allows no on-screen text except the model name at the end.</td><td width="50%" valign="top"><a href="https://x.com/manju_summoner/status/2131546948188659731"><img src="https://pbs.twimg.com/amplify_video_thumb/2131546129418637313/img/Edizeiokquz1pvbF?format=webp&amp;name=small" alt="GPT-6.3 Astra introduces itself with a star mascot" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=manju_summoner-659731">GPT-6.3 Astra introduces itself with a star mascot</a></b><br><sub>GPT 6.3 · @manju_summoner · 🔖 208</sub><br>A smiling star presents the model as a video-making helper over night skies, subtitles and a script, caption and audio timeline graphic. GPT-6.3 Astra assembled it through an MCP link to Yukkuri MovieMaker 4.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=maxifirtman-161073">A knot, a butterfly and a fingerprint answer a skeptic</a></b><br><sub>GPT 6.3 · @maxifirtman · 🔖 75 · <a href="https://x.com/maxifirtman/status/2131574080411161073">prompt ↗</a></sub><br>Glowing gold and blue points form a twisting knot, a butterfly and a fingerprint between short Spanish captions in a 48-second piece by GPT-6.3 Astra. The single Spanish prompt asked it to win over someone who doubts it has anything distinctive, and the model added an interactive web version.</td><td width="50%" valign="top"><a href="https://x.com/vib3coded/status/2103257687492374597"><img src="https://pbs.twimg.com/amplify_video_thumb/2103257546735669248/img/cLNAAk1jkUjTZ-zV?format=webp&amp;name=small" alt="Claude&#x27;s own medieval kingdom in 3D" width="100%"></a><br><b><a href="../prompts/self.md#claudes-own-medieval-kingdom-in-3d">Claude&#x27;s own medieval kingdom in 3D</a></b><br><sub>Claude Opus 5.5 · @vib3coded · 🔖 16</sub><br>An interactive Three.js castle kingdom that expresses Opus 5.5&#x27;s identity through heraldry and architecture, with patrolling guards, a working drawbridge and day-night lighting. The video shows it on the left, beside GPT-6 Astra&#x27;s castle on the right.</td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
