# Gemini

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/gemini.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=gemini)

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

## Community cases (15)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/thtbee_/status/2113662031379464549"><img src="https://pbs.twimg.com/amplify_video_thumb/2113657347436576768/img/fMU6BCa9U2Dy315-?format=webp&amp;name=small" alt="An ink cat chases a butterfly into night" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=thtbee_-464549">An ink cat chases a butterfly into night</a></b><br><sub>Gemini 4 · @thtbee_ · 🔖 402</sub><br>A fluffy ink cat trails a tiny butterfly across white paper until blue washes turn the frame into a ringed night sky. Gemini 4 Carbon spent 57 minutes building it with Three.js, though the creator found the audio noisy.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chetaslua-718647">Code-only showreel from a Gemini arena checkpoint</a></b><br><sub>Gemini 4 · @chetaslua · 🔖 82</sub><br>Kinetic type, a spinning shape, a shader dashboard and an iridescent ribbon cycle through in 15 seconds. The poster ran a short résumé-showreel brief through an unreleased Gemini model nicknamed Krypton, asking for pure code.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mengto-478619">Moody title cards animated from an HTML page</a></b><br><sub>Gemini 3.1 · @MengTo · 🔖 1.1k</sub><br>Elegant title cards, a drifting golden line and spinning rings make up a dark, cinematic motion piece. The creator says Gemini 3.1 Pro turned an HTML page into it with a single prompt.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=cheerselflin-634996">Kinetic type promo with a particle ring</a></b><br><sub>Gemini 4 · @cheerselflin · 🔖 227</sub><br>An 18-second promo types a line onto white, then flies words through a ring of colored particles and sets them beside a social-post card. The creator says Gemini 4 produced it from a single prompt.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=iamemily2050-320012">Editorial motion reel on parallax and sound</a></b><br><sub>Gemini 4 · @IamEmily2050 · 🔖 158</sub><br>Magazine-dense layouts demonstrate motion principles with layered parallax cards and audio-reactive frequency charts. Gemini 4 Argon in Antigravity built it from a one-line 45-second showreel request, and the creator shared the source on GitHub.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leslienooteboom-563872">Lost Coventry Cathedral rebuilt as a 3D walkthrough</a></b><br><sub>Gemini 4 · @LeslieNooteboom · 🔖 17</sub><br>Rooftop views, an archive photo and a floor plan lead into a rebuilt nave with tall windows, pews and chandeliers. Gemini 4 Carbon reconstructed the destroyed cathedral after studying historic plans and photographs.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/IamEmily2050/status/2120605361615073681"><img src="https://pbs.twimg.com/amplify_video_thumb/2120604980159959040/img/Zijz4TsaWKwHskw5?format=webp&amp;name=small" alt="A moonlit solo violin recital on seamless loop" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=iamemily2050-073681">A moonlit solo violin recital on seamless loop</a></b><br><sub>Gemini 4 · @IamEmily2050 · 🔖 41</sub><br>A violinist in a navy gown plays in a moonlit Paris salon, cutting between full shots and close-ups of bow and strings. The long prompt asks Gemini 4 Carbon for Blender assets, Three.js rendering, sampled violin audio and a three-minute seamless loop.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/fofrAI/status/2120188535152222407"><img src="https://pbs.twimg.com/amplify_video_thumb/2120186628467511296/img/S2-y1UYhSaQ1b3ap?format=webp&amp;name=small" alt="Fish schools and a manta beneath sunlit waves" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fofrai-222407">Fish schools and a manta beneath sunlit waves</a></b><br><sub>Gemini 4 · @fofrAI · 🔖 180</sub><br>Seen from below, sunbeams ripple through the surface as dense fish schools gather and split and a manta ray drifts in. Gemini 4 Carbon rendered it with a CUDA C++ effects engine of its own making.</td><td width="33%" valign="top"><a href="https://x.com/PokeBenchTV/status/2123666452863472042"><img src="https://pbs.twimg.com/amplify_video_thumb/2123664331745185792/img/j6d5c1E6BkH43hQA?format=webp&amp;name=small" alt="A flight through golden rings toward a black hole" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=pokebenchtv-472042">A flight through golden rings toward a black hole</a></b><br><sub>Gemini 4 · @PokeBenchTV · 🔖 1</sub><br>The view passes dark pillars and turning gold rings, then drifts close to a warped accretion disk. Asked to impress without media generators, Gemini 4 Neon built its own engine, modeled the black hole with general relativity and generated the sound mathematically, all in 24 minutes.</td><td width="33%" valign="top"><a href="https://x.com/Adidotdev/status/2120208990089175300"><img src="https://pbs.twimg.com/amplify_video_thumb/2120208900280782848/img/9FgucXXlRSSaAdAF?format=webp&amp;name=small" alt="A bleached coral reef reawakens in color" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=adidotdev-175300">A bleached coral reef reawakens in color</a></b><br><sub>Gemini 4 · @Adidotdev · 🔖 3</sub><br>A pale, lifeless reef floods with color around a glowing pearl, fish pour in and the camera rises out of the sea. Gemini 4 Carbon wrote the 32-second short in Three.js and GLSL and synthesized its orchestral score in code.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=sunset_evm-812198">Neon marble run that plays its own notes</a></b><br><sub>Gemini 4 · @sunset_evm · 🔖 1</sub><br>Steel balls spiral down colored tubes, spin a small paddle wheel and hop down chiming xylophone plates until an elevator returns them to the top. Gemini 4 Carbon, in swarm mode, built it as a single Three.js file.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=som_samantray-1ybi0lt">Rain-slick neon alley with bodycam HUD in JavaScript</a></b><br><sub>Gemini Neon · u/som_samantray · ♥ 751</sub><br>A first-person walk down a wet neon alley under a recording-style overlay, animated entirely in code. Gemini Neon agents studied Nano Banana concept images and rebuilt the scene in HTML and JavaScript at 60 FPS, reaching this stage in about an hour and a half.</td><td width="33%" valign="top"><a href="https://x.com/thebuggeddev/status/2121637379090055185"><img src="https://pbs.twimg.com/amplify_video_thumb/2121635142943080448/img/cQ2vvWNxALYuQT1y?format=webp&amp;name=small" alt="A mossy stone giant rigged for combat" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=thebuggeddev-055185">A mossy stone giant rigged for combat</a></b><br><sub>Gemini 4 · @thebuggeddev · 🔖 22</sub><br>A moss-covered golem idles, strikes and slams the ground in a custom viewer ringed by standing stones. Gemini 4 Carbon rigged a Tripo model with 66 bones in headless Blender, wrote IK and cloth solvers and baked eight animation clips, devising the combat moves itself.</td><td width="33%" valign="top"><a href="https://x.com/chetaslua/status/2116795545205543398"><img src="https://pbs.twimg.com/amplify_video_thumb/2116795195316719617/img/TNJfBKoY6zKWTR6i?format=webp&amp;name=small" alt="Four models animate a pelican on a bicycle" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chetaslua-543398">Four models animate a pelican on a bicycle</a></b><br><sub>Claude Fable · @chetaslua · 🔖 238</sub><br>A 2x2 grid shows Opus 5.5 High, Astra Max, Gemini 4 Carbon Max and a new Fable checkpoint handling one pelican-on-a-bicycle brief, with close-ups of beak and pedals. The poster argues that Fable leads on detail and physics.</td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/leaf_sanren/status/2127700121794359434"><img src="https://pbs.twimg.com/amplify_video_thumb/2127699813932343296/img/aui4r4PeVjbg_jzd?format=webp&amp;name=small" alt="Robot blade test redrawn as a cartoon" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leaf_sanren-359434">Robot blade test redrawn as a cartoon</a></b><br><sub>Gemini 4 · @leaf_sanren · 🔖 303</sub><br>Side by side, footage of a bladed robot attacking training dummies is rebuilt as a thick-outlined adult-animation cartoon with matching camera, positions and timing. Gemini 4 coded it with Canvas2D and HyperFrames from a detailed five-step prompt.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
