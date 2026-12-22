# Gemini

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/gemini.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=gemini)

> Google's flagship for big jobs, with stronger 3D, creative coding and motion design, according to Google. Gemini Helium (Dec 18) is cheaper, is the default for the Gemini agent and has a free API tier.

| | |
|---|---|
| **Latest** | 4 Carbon |
| **Released** | 2026-11-10 |
| **Status** | Available |
| **By** | Google |
| **Where to use** | Gemini app, AI Mode and Antigravity (Google AI Ultra); API and AI Studio (paid tier) |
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

## Community cases (5)

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chetaslua-718647">Code-only showreel from a Gemini arena checkpoint</a></b><br><sub>Gemini 4 · @chetaslua · 🔖 82</sub><br>Kinetic type, a spinning shape, a shader dashboard and an iridescent ribbon cycle through in 15 seconds. The poster ran a short résumé-showreel brief through an unreleased Gemini model nicknamed Krypton, asking for pure code.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mengto-478619">Moody title cards animated from an HTML page</a></b><br><sub>Gemini 3.1 · @MengTo · 🔖 1.1k</sub><br>Elegant title cards, a drifting golden line and spinning rings make up a dark, cinematic motion piece. The creator says Gemini 3.1 Pro turned an HTML page into it with a single prompt.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=cheerselflin-634996">Kinetic type promo with a particle ring</a></b><br><sub>Gemini 4 · @cheerselflin · 🔖 227</sub><br>An 18-second promo types a line onto white, then flies words through a ring of colored particles and sets them beside a social-post card. The creator says Gemini 4 produced it from a single prompt.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=iamemily2050-320012">Editorial motion reel on parallax and sound</a></b><br><sub>Gemini 4 · @IamEmily2050 · 🔖 158</sub><br>Magazine-dense layouts demonstrate motion principles with layered parallax cards and audio-reactive frequency charts. Gemini 4 Argon in Antigravity built it from a one-line 45-second showreel request, and the creator shared the source on GitHub.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/leaf_sanren/status/2127700121794359434"><img src="https://pbs.twimg.com/amplify_video_thumb/2127699813932343296/img/aui4r4PeVjbg_jzd.jpg" alt="Robot blade test redrawn as a cartoon" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leaf_sanren-359434">Robot blade test redrawn as a cartoon</a></b><br><sub>Gemini 4 · @leaf_sanren · 🔖 303</sub><br>Side by side, footage of a bladed robot attacking training dummies is rebuilt as a thick-outlined adult-animation cartoon with matching camera, positions and timing. Gemini 4 coded it with Canvas2D and HyperFrames from a detailed five-step prompt.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
