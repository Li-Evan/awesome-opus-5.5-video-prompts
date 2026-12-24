# Gemini

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/gemini.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=gemini)

> Google's flagship for big jobs, with stronger 3D, creative coding and motion design, according to Google. Gemini Helium (Dec 18) is cheaper, is the default for the Gemini agent and has a free API tier.

| | |
|---|---|
| **Latest** | 4 Carbon |
| **Released** | 2026-11-10 |
| **Status** | Available |
| **By** | Google |
| **Where to use** | Gemini app (Google AI Ultra); AI Mode and Antigravity (AI Pro and Ultra); API and AI Studio (paid tier) |
| **Pricing** | Carbon $4 in / $20 out per 1M; Helium $1.50 / $7.50 |

## How to prompt Gemini

**Formula**

```text
## Output rules
[length] s, [size], [fps] fps, [Three.js / canvas / Remotion]; one runnable project and the render command.
## Goal
[what the viewer should take away]
## Beats
- 0-[a] s: [...]
- [a]-[end] s: [...]
## On-screen text (verbatim)
"[...]"
## Look
[palette drawn from the subject, type, light, camera]
## Verify
Take screenshots at [t1], [t2], [t3]; fix overlaps and clipped text before you finish.
```

**Do**

- State size, length, fps and stack plainly and precisely; skip persuasive language.
- Use XML tags or Markdown headings, one style throughout, and put output rules at the start.
- With long scripts or assets as context, put them first and your request after them.
- For long render code, set max_output_tokens to at least 32,768 and client timeouts to 15 minutes or more.
- Take colours from the subject and review screenshots; models drift to the same few looks (Google's front-end design skill).

**Avoid**

- Sending temperature, top_p or top_k to Carbon; they are ignored.
- Pep talk such as "you are a world-class animator" instead of concrete rules.
- A low output cap on long scripts; thinking draws from the same budget.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Markdown headings with rules first, one consistent structure and a clear ask for detail.**

```text
## Output rules
12 s, 1920x1080, 30 fps, Three.js, one HTML file that plays on load.
## Goal
Show why most coasts get two high tides a day.
## Beats
- 0-3 s: Earth seen from above the North Pole, with a thin blue ocean around it.
- 3-7 s: the Moon appears; the ocean stretches into two bulges, one toward the Moon and one away.
- 7-12 s: Earth turns once; a tiny harbour passes through both bulges while a tide gauge draws two peaks.
## On-screen text (verbatim)
"Two bulges" / "Two high tides a day"
## Look
Deep navy, chalk-white labels, one warm orange for the harbour.
Build in as much detail as the idea can carry.
```

[Official guide ↗](https://aistudio.google.com/docs/prompting-strategies) · [Gemini ↗](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Diffusion score fields and one-step consistency in 3D

Writes the storyline as one chain of 'how, why, how', with every equation given in plain text so nothing is left to guess.

```text
Explain Continuous-Time Score SDEs, the Probability Flow ODE, and OpenAI's Consistency Models in 3D space.

Show how a bimodal data distribution p_0(x) dissolves under a forward continuous-time SDE dx = f(x,t)dt + g(t)dw_t into a wide Gaussian marginal p_t(x), why the score vector field grad_x log p_t(x) points back toward the data modes, how the deterministic Probability Flow ODE dx = [f(x,t) - 1/2 g(t)^2 grad_x log p_t(x)] dt shares the exact same marginals p_t(x) without stochastic jitter, and how OpenAI's Consistency Models (Song, Dhariwal, Chen, & Sutskever, 2023) collapse every entire Probability Flow ODE trajectory into a single one-step consistency map f_theta(x_t, t) = f_theta(x_t', t') = x_epsilon with exact boundary parametrization c_skip(epsilon) = 1, c_out(epsilon) = 0.
```

<sub>[Math-To-Manim showcase and prompts](https://github.com/HarleyCoops/Math-To-Manim/blob/121600d0b3236bfc81f6dd791e2a1ea56eea08a2/docs/showcase/score-sde-consistency/prompt.txt#L1-L3) · [MIT](https://github.com/HarleyCoops/Math-To-Manim/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (18)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/thtbee_/status/2113662031379464549"><img src="https://pbs.twimg.com/amplify_video_thumb/2113657347436576768/img/fMU6BCa9U2Dy315-?format=webp&amp;name=small" alt="An ink cat chases a butterfly into night" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=thtbee_-464549">An ink cat chases a butterfly into night</a></b><br><sub>Gemini 4 · @thtbee_ · 🔖 402</sub><br>A fluffy ink cat trails a tiny butterfly across white paper until blue washes turn the frame into a ringed night sky. Gemini 4 Carbon spent 57 minutes building it with Three.js, though the creator found the audio noisy.</td><td width="50%" valign="top"><a href="https://x.com/lemomo_ai/status/2123403304868937733"><img src="https://pbs.twimg.com/amplify_video_thumb/2123402595935162368/img/mfv1TL60NEIYPpne?format=webp&amp;name=small" alt="Ink café street blooms into soft watercolor" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lemomo_ai-937733">Ink café street blooms into soft watercolor</a></b><br><sub>Gemini Neon · @lemomo_ai · 🔖 37</sub><br>A French café street appears as pen lines, fills with warm washes and comes alive with passers-by set to music. The creator made it with Gemini Neon in Antigravity CLI using a video style library, after one round of changes.</td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chetaslua-718647">Code-only showreel from a Gemini arena checkpoint</a></b><br><sub>Gemini 4 · @chetaslua · 🔖 82 · <a href="https://x.com/chetaslua/status/2121584421807718647">prompt ↗</a></sub><br>Kinetic type, a spinning shape, a shader dashboard and an iridescent ribbon cycle through in 15 seconds. The poster ran a short résumé-showreel brief through an unreleased Gemini model nicknamed Krypton, asking for pure code.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=iamemily2050-320012">Editorial motion reel on parallax and sound</a></b><br><sub>Gemini 4 · @IamEmily2050 · 🔖 158 · <a href="https://x.com/IamEmily2050/status/2111381391246320012">prompt ↗</a></sub><br>Magazine-dense layouts demonstrate motion principles with layered parallax cards and audio-reactive frequency charts. Gemini 4 Argon in Antigravity built it from a one-line 45-second showreel request, and the creator shared the source on GitHub.</td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=akokoi1-369472">Exploded Electric Motor Explainer in Three.js</a></b><br><sub>Gemini 4 · @akokoi1 · 🔖 20 · <a href="https://x.com/akokoi1/status/2120407931351163029">prompt ↗</a></sub><br>A 3D motor comes apart into its components and focuses on the commutator, with captioned panels explaining how motors and generators work. Gemini 4 Carbon on High built it over about three hours using only Three.js.</td><td width="50%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leslienooteboom-563872">Lost Coventry Cathedral rebuilt as a 3D walkthrough</a></b><br><sub>Gemini 4 · @LeslieNooteboom · 🔖 17</sub><br>Rooftop views, an archive photo and a floor plan lead into a rebuilt nave with tall windows, pews and chandeliers. Gemini 4 Carbon reconstructed the destroyed cathedral after studying historic plans and photographs.</td><td width="50%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/IamEmily2050/status/2120605361615073681"><img src="https://pbs.twimg.com/amplify_video_thumb/2120604980159959040/img/Zijz4TsaWKwHskw5?format=webp&amp;name=small" alt="A moonlit solo violin recital on seamless loop" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=iamemily2050-073681">A moonlit solo violin recital on seamless loop</a></b><br><sub>Gemini 4 · @IamEmily2050 · 🔖 41 · <a href="https://x.com/IamEmily2050/status/2120605361615073681">prompt ↗</a></sub><br>A violinist in a navy gown plays in a moonlit Paris salon, cutting between full shots and close-ups of bow and strings. The long prompt asks Gemini 4 Carbon for Blender assets, Three.js rendering, sampled violin audio and a three-minute seamless loop.</td><td width="50%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/fofrAI/status/2120188535152222407"><img src="https://pbs.twimg.com/amplify_video_thumb/2120186628467511296/img/S2-y1UYhSaQ1b3ap?format=webp&amp;name=small" alt="Fish schools and a manta beneath sunlit waves" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fofrai-222407">Fish schools and a manta beneath sunlit waves</a></b><br><sub>Gemini 4 · @fofrAI · 🔖 180</sub><br>Seen from below, sunbeams ripple through the surface as dense fish schools gather and split and a manta ray drifts in. Gemini 4 Carbon rendered it with a CUDA C++ effects engine of its own making.</td><td width="50%" valign="top"><a href="https://x.com/PokeBenchTV/status/2123666452863472042"><img src="https://pbs.twimg.com/amplify_video_thumb/2123664331745185792/img/j6d5c1E6BkH43hQA?format=webp&amp;name=small" alt="A flight through golden rings toward a black hole" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pokebenchtv-472042">A flight through golden rings toward a black hole</a></b><br><sub>Gemini 4 · @PokeBenchTV · 🔖 1</sub><br>The view passes dark pillars and turning gold rings, then drifts close to a warped accretion disk. Asked to impress without media generators, Gemini 4 Neon built its own engine, modeled the black hole with general relativity and generated the sound mathematically, all in 24 minutes.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=simonw-037732">Yonkers stands up as a mech over NYC</a></b><br><sub>Gemini 4 · @simonw · 🔖 75 · <a href="https://x.com/simonw/status/2120258951594037732">prompt ↗</a></sub><br>A Three.js animation on real OpenStreetMap data: the city of Yonkers hauls itself up into a giant robot and walks through Manhattan, Queens and Brooklyn, with district names and playback controls. Written by Gemini 4 Carbon.</td><td width="50%" valign="top"><a href="https://x.com/cfenghub/status/2123162154132242885"><img src="https://pbs.twimg.com/amplify_video_thumb/2123161112254308352/img/ixGrQsRXxcZAoOdd?format=webp&amp;name=small" alt="Floating Pagoda Islands of a Celestial Palace" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cfenghub-242885">Floating Pagoda Islands of a Celestial Palace</a></b><br><sub>Gemini 4 · @cfenghub · 🔖 44 · <a href="https://x.com/cfenghub/status/2123162324810829983">prompt ↗</a></sub><br>Lantern-lit halls and pagodas sit on floating rock islands as the sky moves from amber dusk to deep night, with a glowing ring behind the main palace. Gemini 4 Neon wrote the Three.js and GLSL scene in 2 minutes 40 seconds.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Adidotdev/status/2120208990089175300"><img src="https://pbs.twimg.com/amplify_video_thumb/2120208900280782848/img/9FgucXXlRSSaAdAF?format=webp&amp;name=small" alt="A bleached coral reef reawakens in color" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=adidotdev-175300">A bleached coral reef reawakens in color</a></b><br><sub>Gemini 4 · @Adidotdev · 🔖 3</sub><br>A pale, lifeless reef floods with color around a glowing pearl, fish pour in and the camera rises out of the sea. Gemini 4 Carbon wrote the 32-second short in Three.js and GLSL and synthesized its orchestral score in code.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=sunset_evm-812198">Neon marble run that plays its own notes</a></b><br><sub>Gemini 4 · @sunset_evm · 🔖 1</sub><br>Steel balls spiral down colored tubes, spin a small paddle wheel and hop down chiming xylophone plates until an elevator returns them to the top. Gemini 4 Carbon, in swarm mode, built it as a single Three.js file.</td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=som_samantray-1ybi0lt">Rain-slick neon alley with bodycam HUD in JavaScript</a></b><br><sub>Gemini Neon · u/som_samantray · ♥ 751</sub><br>A first-person walk down a wet neon alley under a recording-style overlay, animated entirely in code. Gemini Neon agents studied Nano Banana concept images and rebuilt the scene in HTML and JavaScript at 60 FPS, reaching this stage in about an hour and a half.</td><td width="50%" valign="top"><a href="https://x.com/thebuggeddev/status/2121637379090055185"><img src="https://pbs.twimg.com/amplify_video_thumb/2121635142943080448/img/cQ2vvWNxALYuQT1y?format=webp&amp;name=small" alt="A mossy stone giant rigged for combat" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=thebuggeddev-055185">A mossy stone giant rigged for combat</a></b><br><sub>Gemini 4 · @thebuggeddev · 🔖 22</sub><br>A moss-covered golem idles, strikes and slams the ground in a custom viewer ringed by standing stones. Gemini 4 Carbon rigged a Tripo model with 66 bones in headless Blender, wrote IK and cloth solvers and baked eight animation clips, devising the combat moves itself.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/abhinavflac/status/2120930722307551527"><img src="https://pbs.twimg.com/amplify_video_thumb/2120930410763014144/img/5BNCd8k93fy1-Hud?format=webp&amp;name=small" alt="Finely drawn pelican pedaling a bicycle by the sea" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=abhinavflac-551527">Finely drawn pelican pedaling a bicycle by the sea</a></b><br><sub>Gemini 4 · @abhinavflac · 🔖 3</sub><br>A richly feathered pelican pedals a teal bike with fish in the basket past a lighthouse at sunset, then appears against a plain studio backdrop. It is the creator&#x27;s go at the classic pelican test with Gemini 4 Hydrogen.</td><td width="50%" valign="top"><a href="https://x.com/chetaslua/status/2116795545205543398"><img src="https://pbs.twimg.com/amplify_video_thumb/2116795195316719617/img/TNJfBKoY6zKWTR6i?format=webp&amp;name=small" alt="Four models animate a pelican on a bicycle" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chetaslua-543398">Four models animate a pelican on a bicycle</a></b><br><sub>Claude Fable · @chetaslua · 🔖 238</sub><br>A 2x2 grid shows Opus 5.5 High, Astra Max, Gemini 4 Carbon Max and a new Fable checkpoint handling one pelican-on-a-bicycle brief, with close-ups of beak and pedals. The poster argues that Fable leads on detail and physics.</td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/leaf_sanren/status/2127700121794359434"><img src="https://pbs.twimg.com/amplify_video_thumb/2127699813932343296/img/aui4r4PeVjbg_jzd?format=webp&amp;name=small" alt="Robot blade test redrawn as a cartoon" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leaf_sanren-359434">Robot blade test redrawn as a cartoon</a></b><br><sub>Gemini 4 · @leaf_sanren · 🔖 303 · <a href="https://x.com/leaf_sanren/status/2127700121794359434">prompt ↗</a></sub><br>Side by side, footage of a bladed robot attacking training dummies is rebuilt as a thick-outlined adult-animation cartoon with matching camera, positions and timing. Gemini 4 coded it with Canvas2D and HyperFrames from a detailed five-step prompt.</td><td width="50%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
