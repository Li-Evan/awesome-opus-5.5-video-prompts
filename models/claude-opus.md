# Claude Opus

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/claude-opus.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus)

> Anthropic's recommended model for most work. It makes video by writing code rather than generating pixels, and Anthropic says it is much better than Opus 5.5 at 3D, simulations and video made with code.

| | |
|---|---|
| **Latest** | 5.6 |
| **Released** | 2026-12-21 |
| **Status** | Available |
| **By** | Anthropic |
| **Where to use** | Paid claude.ai plans, Claude Code, API claude-opus-5-6, AWS, Google Cloud, Microsoft Foundry |
| **Pricing** | API $4 in / $20 out per 1M tokens |

Cases on this list made before Dec 21, 2026 mostly used Opus 5.5; a few name another version in their post. Claude Motion leaves its voiceover out of exports in the EU and EEA.

## How to prompt Claude Opus

**Formula**

```text
<task>Make a [length] s [16:9 / 9:16] video, [1920x1080], [30] fps, by writing code with [Remotion / HyperFrames / Three.js / Blender]. Render it to MP4.</task>
<audience>[who watches, where it plays, what they should remember]</audience>
<beats>
0-[a] s: [what is on screen and how it moves]
[a]-[b] s: [next beat]
[b]-[end] s: [closing frame, held 1-2 s]
</beats>
<on_screen_text>"[exact line 1]" / "[exact line 2]"</on_screen_text>
<style>[palette, fonts, camera, pacing]</style>
<checks>Every frame depends only on time. Render one still per beat, look at it, fix overlaps and cut-off text, then render the film.</checks>
Make visuals look better.
```

**Do**

- Start at the default medium effort; try low for simple motion pieces and go higher only if a 3D or physics scene falls short.
- The visual line costs about 15-40% more output tokens and much more time, so leave it out of rough drafts.
- For long scene scripts, set max_tokens to 128,000 and stream, so the code is not cut off.
- Name the fonts, colours, camera moves and pacing; without direction its visuals stay plain.
- In Claude Motion (Team, Enterprise), say who watches, where it plays and how long, and attach your report, data or images.
- Draw each frame as a function of time: no timers, CSS transitions or unseeded randomness (general practice).

**Avoid**

- Asking it to write its reasoning into the reply; such requests can be refused.
- Expecting Claude Motion to produce real footage or people; it animates with code and your own uploads.
- "Make a cool video" with no length, size or beats (general practice).

### Syntax examples

Written for this list to show the syntax; results will vary.

**XML tags keep task, beats, text and render rules apart; the exploded view gives it real 3D to build.**

```text
<task>20 s, 1920x1080, 30 fps, Three.js: how a lighthouse turns one small lamp into a beam seen far out at sea.</task>
<beats>
0-4 s: dusk sea and a dark tower; the lamp clicks on.
4-12 s: the camera flies into the lantern room; the Fresnel lens opens into an exploded view, light drawn as thin amber lines.
12-17 s: rays leave the lens side by side and sweep across the water.
17-20 s: a small boat catches the beam; hold.
</beats>
<on_screen_text>"One lamp" / "Rings of glass" / "One beam"</on_screen_text>
<render>Every frame depends only on time. Export MP4.</render>
Push the lighting and glass materials until the lens looks real.
```

**A Claude Motion brief: where it plays, how long, the attached data and the closing line.**

```text
For the opening screen at our all-hands: 45 s, 16:9. Turn the attached support-ticket CSV into an animated chart story: tickets per week, the week 7 spike, the fix. Calm voiceover and a light synth bed. End on: "Week 7 was the bug. Week 9 was the fix."
```

[Official guide ↗](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) · [Claude Opus ↗](https://www.anthropic.com/claude/opus)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Why a torn QR code still scans

One plain sentence with a length and a question is enough when the agent's system prompt already plans and reviews scenes.

```text
Make a 30-second explainer video on how a QR code still scans with a corner torn off.
```

<sub>[Anthropic Skills: Managed Agents quickstarts](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/claude-api/shared/managed-agents-quickstarts/video-explainer-maker.md?plain=1#L99) · [Apache-2.0](https://github.com/anthropics/skills/blob/main/skills/claude-api/LICENSE.txt) · Prompt copied unchanged; the quickstart sends it to an agent whose system prompt (not reproduced here) plans, renders and reviews the video.</sub>

### Tangent line sliding along a parabola

Names the mechanism (a tracker) so the slope updates live instead of being drawn as a few still tangent lines.

```text
Build a Manim scene that shows a parabola on axes with a tangent line moving along the curve, using a tracker so the slope changes dynamically.
```

<sub>[Generative Manim benchmark and datasets](https://github.com/marcelo-earth/generative-manim/blob/1c29130b516ffa492914b63be3049a6c92716a1d/training/benchmarks/tasks/core_v1.jsonl#L3) · [Apache-2.0](https://github.com/marcelo-earth/generative-manim/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Unit circle angle traces the sine wave

Asks for the link between two views, a moving angle projected onto a graph, rather than two separate pictures.

```text
Explain the link between the unit circle and the sine graph by animating an angle on the circle and projecting its sine value onto a graph.
```

<sub>[Generative Manim benchmark and datasets](https://github.com/marcelo-earth/generative-manim/blob/1c29130b516ffa492914b63be3049a6c92716a1d/training/benchmarks/tasks/core_v1.jsonl#L5) · [Apache-2.0](https://github.com/marcelo-earth/generative-manim/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Riemann rectangles refine toward the true area

Says what changes over time and what it should teach, which is all a limit animation needs from its brief.

```text
Create a scene that graphs a positive function and refines Riemann rectangles over time to show how the area estimate improves.
```

<sub>[Generative Manim benchmark and datasets](https://github.com/marcelo-earth/generative-manim/blob/1c29130b516ffa492914b63be3049a6c92716a1d/training/benchmarks/tasks/core_v1.jsonl#L6) · [Apache-2.0](https://github.com/marcelo-earth/generative-manim/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Orbiting camera reveals a 3D surface

Gives the camera move a purpose (seeing the shape from several angles) instead of asking for generic rotation.

```text
Render a 3D surface on axes and move the camera so the viewer can appreciate the shape from multiple angles.
```

<sub>[Generative Manim benchmark and datasets](https://github.com/marcelo-earth/generative-manim/blob/1c29130b516ffa492914b63be3049a6c92716a1d/training/benchmarks/tasks/core_v1.jsonl#L8) · [Apache-2.0](https://github.com/marcelo-earth/generative-manim/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Open a deck like a magazine cover

Names the template, then describes each element's motion in order and bans lorem ipsum and placeholder images.

```text
Use the Bold Poster Frame template to open my deck like a magazine cover — a mono kicker with a red rule drawing across, a giant tilted display figure, a three-line headline rising line-by-line (the middle line in red), and an italic serif standfirst. Preserve the template's print-poster signature, use real content, and avoid lorem ipsum or placeholder images.
```

<sub>[html-video templates](https://github.com/nexu-io/html-video/blob/016f888f19478e8a6df374b52f06e566da2e89a3/templates/frame-bold-poster/SKILL.md?plain=1#L34) · [Apache-2.0](https://github.com/nexu-io/html-video/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Weekly metrics as a counting bar chart

Insists on real data and only a handful of bars, the two things that keep a metrics clip readable.

```text
Use the Data Rollup Frame to show my weekly metrics as a bar chart where the bars grow from zero and the numbers count up to their real values. Feed it the actual data; keep it to a handful of bars. This is a Remotion-enhanced data frame — the animation should make the figures feel alive.
```

<sub>[html-video templates](https://github.com/nexu-io/html-video/blob/016f888f19478e8a6df374b52f06e566da2e89a3/templates/frame-data-rollup/SKILL.md?plain=1#L32) · [Apache-2.0](https://github.com/nexu-io/html-video/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Fifteen-second launch video, no questions asked

A whole brief in one paragraph ending in 'make the choices yourself'; the docs use it to compare two frameworks, one run each.

```text
Make a 15-second 1920x1080 launch video for a fictional note-taking app called Inkwell (tagline: "Write it down. Find
it later."). Logo reveal, three short feature lines, then an end card with the tagline. No voice. Render the final MP4
to out.mp4 in this folder. Don't ask me questions; make the choices yourself.
```

<sub>[HyperFrames guides](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/guides/hyperframes-vs-remotion.mdx?plain=1#L19-L21) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Data cards laid over a founder's talking clip

Describes each overlay card by when it appears and how the speaker shares the frame, while the footage stays untouched.

```text
Package ./founder-clip.mp4 with designed graphic overlay cards synced to the transcript. 9:16 portrait, warm-paper style. Open with a fullscreen kicker + title hook, drop a lower-third when she names the company, a data callout card counting up the "200+ teams / $1.2M ARR" stat, and a pull-quote card for the strongest line. Speaker stays full-bleed under the cards; shrink her into a corner PiP while the data card holds. The clip plays untouched underneath.
```

<sub>[HyperFrames guides](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/guides/captions-and-recuts.mdx?plain=1#L94) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Typography-only lyric video timed to the vocals

Asks for word timing from transcribing the vocals and for hook words to hit their downbeats, so type alone carries the video.

```text
30-second 1080x1920 lyric video from ./song.mp3 (pick the strongest 30-second section — a verse into the hook). Transcribe the vocals for word timing. Lines rise in one at a time on the beat, big condensed type on a dark grain background; the hook lands with each word punching in on its downbeat. Keyword in each line highlighted in acid green. No photos — typography only. No TTS.
```

<sub>[HyperFrames guides](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/guides/music-to-video.mdx?plain=1#L76) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Synthwave kinetic promo cut hard on the beat

With no track supplied it describes the music to generate, then ties every cut and flash to that track's beats.

```text
15-second 1080x1080 kinetic promo. No track supplied — generate one: driving synthwave, high energy. Cut hard on the beat: full-frame word cards ("FASTER", "SHARPER", "SHIP IT") slam in on downbeats, alternating black/white with inverted type, a glitch flash on each phrase change. End on the wordmark "NOVA" holding with a subtle ambient idle. No TTS.
```

<sub>[HyperFrames guides](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/guides/music-to-video.mdx?plain=1#L81) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Thirty-second HTTPS explainer for non-technical viewers

States the audience and single takeaway first, then one idea per scene and a tight palette, so 30 seconds cannot sprawl.

```text
Make a ~30-second 1920x1080 explainer on how HTTPS keeps a request private, for a non-technical audience — the takeaway: your data is sealed before it leaves the browser. Concept angle: one idea per scene, big geometric type, a simple lock-and-key diagram as the centerpiece (swap the metaphor with the topic). Near-black ink on off-white with a deep-blue accent. Female TTS voice, warm and clear. Embedded captions, key terms highlighted in the accent color.
```

<sub>[HyperFrames guides](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/guides/faceless-explainer.mdx?plain=1#L136) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Explain a bug fix from a pull request

Fixes the story order (symptom, root cause, one-line fix), names the diff block and asks for captions instead of narration.

```text
Make a ~40-second 1920x1080 fix-explainer from [PR URL], for developers. Fix angle: state the bug's symptom first, then the root cause, then the one-line fix on the `code-diff` block. End on version + repo URL. No narration, kinetic captions.
```

<sub>[HyperFrames guides](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/guides/pr-to-video.mdx?plain=1#L81) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### One-take launch film riding a single timeline line

Film-scale prompting: a camera contract (sweep, rest, no cuts) and three persistent elements bind many effects into one film.

```text
Make a ~60-second 1920x1080 promo film for HyperFrames — the open-source framework that turns hand-authored HTML and GSAP animation into deterministic, frame-accurate video. The film's concept IS the product: the viewer travels along one literal timeline — the thing HyperFrames is built on — from the first typed character to the finished MP4. Everything true, nothing invented: real catalog counts, real cloud regions, real product surfaces.

**Design system: the provided `frame.md` is the single source of brand truth — read it first and obey it exactly.** It is the real HyperFrames brand (by HeyGen), dark-first: flat near-black ground (`--page-bg` `#0a0a0a`), greyscale text hierarchy (`#fafafa` / `#a1a1aa` / `#71717a`), and **mint `#3CE6AC` used sparingly as the single accent — mint means go / primary / active**. The mint→cyan gradient (`#3CE6AC → #00E3FF`) appears in exactly one place in the whole film: the final CTA lockup. Typography from the file: **ABC Solar Display 700** for the display lockups ("WRITE HTML." / "WRITE HTML. RENDER VIDEO."), **TT Norms Pro** for everything else, **TT Norms Pro Mono** for all machine-flavored text (code, commands, timecodes, counts, region labels) with `tabular-nums`. Sentence case everywhere except small uppercase letter-spaced eyebrows. Glass surfaces use the file's `--glass-*` tokens with real backdrop blur. Radii, borders, shadows, and easing curves come from the file's tokens (`--ease-out-quint` entrances, `--ease-spring` count-bumps). Font files are provided as woff2 assets — bundle them, don't fetch from the network.

**Cinematography contract (the most important section — this is what the film lives or dies on):**
- ONE continuous camera journey with a dwell-and-sweep rhythm. The whole film is a single wide world (one large scene space) that the camera dollies across — left to right, with occasional push-ins and one descent — in one unbroken move with NO hard cuts anywhere except inside the two sanctioned seam moments named below. The rhythm: the camera SWEEPS between regions, then eases to a genuine REST at each region's hero moment — a full stop of roughly 1.5–2.5 seconds while the main point lands (the hero count completing, the kicker stamping, the spoken caption line, the check completing) — then accelerates away. The dwell is what gives the sweep meaning: without the rest, emphasis dies mid-motion. During a dwell the WORLD keeps resolving (counters tick, labels stamp, secondary motion continues) — the camera rests, the film never freezes.
- Scene changes happen by ARRIVING, not cutting. The next region is already visible at the edge of frame before the camera reaches it; the previous region exits by parallax, not by fade-out.
- NO slideshow tells: no element cluster that fades in centered, sits, and fades out; no region that reads as a static slide while the camera happens to pass; no motion that is just shaking or idling in place. Motion = the camera's travel + elements entering along the direction of travel + elements the camera hands off between regions.
- Three persistent elements thread the ENTIRE film and are never absent:
  1. **The wire** — a 3px ink-colored horizontal line, the literal timeline. It is the film's spine: every region hangs off it, the camera follows it, and it visibly continues into the next region at all times. It may bend, split into tracks, become a waveform, arc across a map, spiral into 3D — but it is always the same continuous line.
  2. **The ruler** — a thin frame-ruler chrome strip across the top: tick marks, a running timecode, and a playhead marker that advances in sync with the film's actual playback time (at t=30s the playhead is at 30s). The ruler is the product's own UI language and it never leaves.
  3. **The clip card** — the `<div class="clip">` typed in the opening travels the whole journey: it slides onto the wire as a clip chip after being typed, rides ahead of the camera between regions (handing itself off — visible leaving one region and arriving in the next), and is the thing that finally renders at the end. It is the protagonist. **The chip sits ON the wire at every moment: bind its position to the wire's actual path geometry (sample the drawn path, seek-safe), never keyframe it independently — through every bend, arc, waveform, and dive, the chip visibly hugs the line. A chip floating off-path breaks the story.**

**Message, stated once:** "Write HTML. Render video." — opening hook and closing lockup. Arc: Type → Mount → Measure → Everywhere → Material → Surface → Rhythm → Depth → Render. Audience: developers evaluating a programmable video tool. Mood: focused build-up that keeps accelerating, resolving confident and warm at the render.

**Direction (every region obeys it):**
- Brand restraint per `frame.md`: the world is greyscale-on-near-black; `ground` `#0a0a0a` and mint `ink` `#3CE6AC` are declared as the two composition variables. The wire, the playhead, active chips, and each region's single hero accent are mint; everything else is the greyscale text/border hierarchy. No other hue anywhere — except cyan `#00E3FF`, which exists only inside the one sanctioned mint→cyan gradient on the final CTA.
- VO-paced reveals: each region's elements land on their spoken cues as the camera arrives; secondary elements keep resolving while the camera is present; the region is complete just as the camera accelerates away.
- Permanent chrome: the ruler (persistent element 2) plus a faint ink grid at ~8% opacity over the ground, everywhere in the world.
- Density: every region fills three roles — one focal element at display scale, at least two supporting elements on their own cues, and the chrome/wire. Asymmetric compositions; display type ~a tenth of frame width; three depth layers with parallax between them (foreground elements slide past faster than the wire plane, backdrop slower — the parallax is what sells the continuous travel).
- Negative list: no purple-blue AI gradients, no bokeh, no real browser/OS chrome screenshots, no stock photography, no third hue, no unseeded randomness, no static holds mid-film (the only near-still moment is the final lockup breath).
- SFX from the media pipeline's library on the visual hits: keystrokes at the opening, a soft whoosh at each region handoff, ticks on counters and beat cuts, one riser into the render moment, one stamp on the lockup. All under the VO.

**The journey (regions along the wire, ~timings; the camera flows through these, they are NOT cuts):**

**Type (0–7s).** Black-on-charcoal close-up: a cursor types real HyperFrames markup character by character — `<div class="clip" data-start="0" data-duration="4">` and a `gsap.timeline({ paused: true })` line. As the typed line completes, the text's baseline extends and becomes **the wire** — the underline literally grows into the timeline and the camera begins its dolly along it. The typed div folds into a compact clip chip (persistent element 3) that drops onto the wire. Kinetic display type states "WRITE HTML." as the travel begins.

**Mount (7–14s).** Traveling along the wire: it splits into three parallel track lanes; clip chips slide in along the direction of travel and seat onto the lanes on their spoken cues (audio track chip, video track chip, our protagonist chip among them). Small mono labels (`data-start`, `data-track-index`) tag themselves onto chips as the camera passes. The lanes merge back to one wire as the camera accelerates out.

**Measure (14–21s).** The wire becomes a chart baseline (same line, same thickness — no cut): adapt the **`data-chart` registry block** — six labeled bars rise from the wire itself on spoken cues while a hero numeral counts up beside them in huge tabular mono: **50+ CATALOG BLOCKS** (the real registry count; supporting chips: 19 AGENT SKILLS · 7 RUNTIME ADAPTERS — also real). The bars recede by parallax as the camera moves on; the tallest bar's top edge hands off into the next region's horizon.

**Everywhere (21–28s).** The wire arcs and the ground falls away: adapt the **`world-map` registry block** — the dotted world map scrolls beneath while the wire becomes a great-circle route arcing across it. Real render infrastructure, truthfully labeled: pulses light up at AWS and Google Cloud regions (US-EAST-1 · EU-WEST-1 · AP-SOUTH-1) with a "CLOUD RENDER · LAMBDA + CLOUD RUN" kicker — HyperFrames' actual deploy targets. The map fades away as the wire descends into the next region — the pulses hold their size until the fade; nothing on the map ever shrinks.

**Material (28–39s).** The wire threads into a working canvas where footage is the material on the timeline: a real talking-head clip (generate a short clip of a person speaking one neutral line via the media pipeline's avatar video generation — it is material being processed, not a testimonial; **transcode it to HEVC `hvc1`** so the automatic proxy subsystem carries preview) sits as a clip on the wire. The order of operations IS the story: as the camera arrives and BEFORE the person speaks, the framework mattes the footage — **the background peels away via background removal**, sliding off along the travel direction and leaving the cutout standing alone on the brand ground. THEN they speak, and the main **keywords of their own line — derived from the clip's transcription — land word-synced as huge display text BEHIND the cutout**, each keyword slamming in on its spoken moment with the subject's silhouette occluding it (the two-layer text-behind-subject plate); style the keyword type by adapting a bold **catalog caption component** (`caption-kinetic-slam` or similar) at display scale. A designed lower-third chip renders behind the subject. The clip's own audio ducks the BGM briefly; the VO resumes as the camera pulls away and the worked footage recedes by parallax.

**Surface (39–45s).** SANCTIONED SEAM #1: the camera pushes through an **`sdf-iris` shader transition** — the iris opens ONTO the continuation of the same wire (the wire is visible through the iris throughout; this is a lens the journey passes through, not a cut). Inside: frosted-glass inspector panels (real translucency — blur over what's behind; the product's Studio design language) hover above the wire carrying live values (`ease: power3.out`, a color token, an fps readout), over a **generated-artwork backdrop** — a flat abstract mural evoking motion trails, generated **palette-neutral (grayscale) and duotoned live by CSS** from the two variables so it re-skins with everything else. **The mural is a full-frame, screen-fixed backdrop: it never moves on screen — the widening iris circle alone reveals it already in place at full frame, it holds dead still while the wire, glass, and chip travel in front of it, and it exits by fading out. It must never slide, and the iris lens itself must render only its glowing ring — fully transparent outside the circle, no visible container.** Drifting `data-*` tags ride between mural and glass, clear of all text.

**Rhythm (45–52s).** The wire becomes a waveform: **resolve the BGM first, run `hyperframes beats` on it, and drive this region on the detected grid** — the waveform pulses and compact media cards (a lyric line, a photo card, a chart flash) snap onto the wire on real analyzed beats while the camera keeps traveling; each snap gets a tick SFX. At least six beat-hits. SANCTIONED SEAM #2: the beat-hits may hard-cut card content ON the beat — the sanctioned exception, because the camera itself never stops moving through them.

**Depth (52–56s).** The wire spirals off the flat plane into real 3D — a **Three.js scene via the frame adapter** (never CSS fake-3D): the camera descends following the wire as it coils around a rim-lit faceted form (ink material on charcoal), mono axis readouts landing on cue, then rises back to the plane with the wire leading the way out. The coil winds up out of the wire and collapses back onto it — its ends never float cut off in mid-air — and the protagonist chip joins the 3D scene for the crossing: it rides the wire straight through the coil's loops and passes behind the form with true depth occlusion, never floating over the geometry as a flat overlay.

**Render (56–60s).** The wire's end plugs into a render chip; the protagonist clip card from the opening arrives (callback — same chip, having traveled the whole film) and snaps into it. A **seeded confetti burst** fires — mulberry32, **seed 42, each piece holding position for exactly two frames before stepping** (stop-motion feel) — and the VO lands the honest punchline: identical on every render, because determinism is the whole point. "WRITE HTML. RENDER VIDEO." locks up with the install line `npx skills add heygen-com/hyperframes`. The camera finally eases to rest — the film's only true stillness, one breath before the end.

**Copy, quoted exactly:** opening "WRITE HTML." · stats "50+ CATALOG BLOCKS", "19 AGENT SKILLS", "7 RUNTIME ADAPTERS" · map kicker "CLOUD RENDER · LAMBDA + CLOUD RUN" · closing "WRITE HTML. RENDER VIDEO." + `npx skills add heygen-com/hyperframes`. The Material region's spoken line and typed code are yours to make real and legible — no lorem ipsum, no invented product claims anywhere.

**Technique, pinned:** continuous world-camera via GSAP transforms (the dolly is the film); parallax layers in every region; `data-chart`, `world-map`, `sdf-iris`, and a caption component adapted from the registry; per-character typing at the open; matched-motion handoffs at every region boundary (the wire IS the match); full footage pipeline (generated clip → HEVC → auto-proxy → background removal → lower-third → word-synced captions); real beat grid from `hyperframes beats`; real Three.js via the frame adapter; seeded two-frame-hold confetti; SFX on hits; VO-paced reveals throughout.

**Variables:** expose `ground` (default `#0a0a0a`) and `ink` (default `#3CE6AC`) as composition variables on the single root file, bound via CSS custom properties everywhere (including the duotoned mural), so one `--variables` call re-skins the entire journey. It will be rendered twice: the default brand palette, and a second full render with `{"ground":"#0d1420","ink":"#c8ff3d"}`.

**Architecture constraint (technical):** single composition file — one `index.html`, one variable scope. The world is one wide scene space traversed by a camera transform; regions may still be timed `class="clip"` sections synchronized to the camera's arrival (so capture stays efficient), but their positions form one continuous world and the wire + ruler + protagonist chip layers persist across 100% of the film. No `data-composition-src` sub-files.

**Voice & music:** confident, energetic female narration — Kokoro `af_sky`, passed explicitly via `--voice` — riding the journey's momentum (the VO never waits for the camera; the camera arrives on the VO). Driving, beat-forward electronic BGM from the catalog at the engine's default narration-bed volume; the same track feeds the Rhythm region's beat analysis.

**Negatives:** no hard cuts outside the two sanctioned seams; no static regions; no shaking or idle-in-place motion passed off as energy; no hue beyond mint (cyan only inside the one CTA gradient) — and per the brand file, no purple-blue SaaS gradients ever; no stock footage or photography; no fictional stats, projects, or testimonials — every number and label must be true of HyperFrames today; no real OS/browser chrome; no unseeded randomness; none of the film is silent.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/capstone.mdx?plain=1#L57-L110) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Dotted hologram globe with popping orbs

To recreate a look, spell out colors, sizes, timings and the camera path as numbers distilled from earlier iterations.

```text
1.8-second 1920x1080 video, Three.js via the adapter (seek-driven, no rAF). One continuous shot. Every element is still moving on the final frame.

**FIELD**

- blue-violet background, linear #2a24a8 → #12105e top-to-bottom, with a soft radial lift at center
- faint blurred vertical cyan light-streaks (#5ee0e8 at ~10% opacity, ~340px spacing) drifting 70px left across the piece
- deep corner vignette
- soft-light film grain at ~6% (seeded noise)

**GLOBE**

- royal-blue sphere (#4348f2), lit from upper-left with a 0.58 ambient floor
- a broad subtle satin band (#6470ff, very wide falloff, ~30% mix) sweeping the upper curve
- a strong cyan rim-light line (#5ee8f0) tracing only the top edge
- continents in TWO layers:
  - (a) a heavily-blurred darker-blue silhouette (#3439c2, 80% opacity) just under the surface, reading as a soft shadow shape
  - (b) a dot-matrix just above the surface on an equal-area grid (0.9° latitude rows, longitude step widening with latitude)
- dot radius = 24–28% of row spacing — clear blue gaps between dots — growing slightly toward the equator, 85% dot opacity
- two color populations: cyan-aqua #5ee0e8 north, spring-green #7ce97a from latitude ~32° southward, with seeded ±30% per-dot brightness variance
- dots dimmed to 40% in the view-space lower-right shadow zone
- continents read as distinct dotted landmasses covering ~30–35% of the visible hemisphere, with royal-blue ocean dominating the rest

**CAMERA**

- open EXTREMELY close: the sphere's curve fills the entire frame, horizon exiting the upper corners
- then one continuous pull-back + crane (fov 52°→40°)
- end with the dome filling the lower half edge-to-edge, its silhouette touching both frame edges, horizon at ~45%
- ease power1.inOut computed over a 2.0s window while rendering 1.8s, so the move never settles on-screen
- the globe rotates 28° about its vertical axis, linear, continents drifting right-to-left, never stopping

**ORBS** — 12 across three depth planes, world-anchored on the upper hemisphere so stems stay vertical

- popping at staggered starts 0.45s→1.15s (0.06–0.13s apart)
- each rising 0.44–0.56s with back.out overshoot (vary 1.7–2.6 per orb), then bobbing ±8px on phase-offset sines forever
- **5 midground** (~90–110px at end framing): soft mint body #a7ecc4, a darker-green under-shade #3f9b5e at lower-left, a pale rim #d6ffe8 top-right, no white core
  - each wrapped in a soft additive bloom sprite ~3.5x its diameter, whose texture is HOLLOW-centered, peaking ~35% just outside the orb edge. A bright-cored additive glow over the opaque orb blows the mint to lime.
  - plus a thin soft halo ring ~4.2x radius at 60% opacity, always subtler than the orb itself, with a slow 5% scale pulse
- **4 background** — ~30px, sharp, tighter bloom
- **3 foreground near-lens bokeh** — ~160–190px, dense mint radial-gradient sprites riding the camera at center-left / lower-center / upper-right, ~70% opacity, drifting ±30px laterally, no stems
- **stems** — 2–3px additive cyan cylinders fading to transparent at the surface
- tag canvas-generated sprite textures sRGB, or the mints wash out pale

**CAPTION** — "Across 82 Countries"

- Inter 300, 34px, 0.06em tracking, white at 90%, top-center 12% from the top
- left-to-right per-letter fade starting t=1.0s, completing ~1.45s
- then a slow 6px upward drift, still easing at the final frame

No audio.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/recreating-references.mdx?plain=1#L51-L99) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print. · [▶ Sample clip](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/recreate-globe-oneshot.mp4)</sub>

### Silent three-frame storyboard with a callback

State message, arc, audience and mood once, give each frame one job, and plant a motif that returns at the end.

```text
Storyboard a 3-frame, ~15-second, 1920x1080 piece. Silent — no narration, no VO track. Message: "Fernwell gives you back the hours other tools take." Arc: Hook → Substance → Landing. Audience: small-team operators evaluating a new tool. Mood: tense synth pulse resolving to warm.

Direction for every frame: ground color deep navy `#0b1220`, ink color warm off-white `#f4efe6`. Nothing else gets a hue — emphasis is inversion, scale, or density only. Reveals stage on internal timestamps, since the piece is silent and there's no spoken cue. At each frame's t=0 only its first element is on screen. The rest arrive on the timestamps below. Holds stay fully still, no drift or breathing. No purple-blue AI gradients, no bokeh, no browser chrome, no drop-shadow cards, no infinite loops or randomness.

Frame 1 — Hook (0.0–4.0s), type: hook, persuasion: counterexample, beat: recognition + tension, focal: the headline. At 0.0s: bold ink headline "Most tools slow you down." slams in, centered. At 1.5s: a single thin accent dot (ink color, small, low weight) fades in top-right — the motif, planted quietly. Hold from 3.0–4.0s.

Frame 2 — Substance, **the breather** (4.0–10.0s), type: benefit_highlight, persuasion: numbered enumeration, beat: aha, focal: the stat. This is the one deliberately calmer, more static frame in the piece. Everything else develops continuously. This one mostly holds. At 4.0s: the accent dot from frame 1 carries over, now larger, sitting quietly left-of-center. At 5.0s: a big stat "3.2 hrs / week" fades in beside it, no motion after it lands. Static hold 6.0–10.0s.

Frame 3 — Landing (10.0–15.0s), type: cta, persuasion: callback + distillation, beat: resolve + inevitability, focal: the completed motif. At 10.0s: the accent dot from frames 1–2 expands and fills into the full Fernwell wordmark lockup — same motif, now complete, denser and larger. At 12.0s: tagline "Fernwell. Built for flow." stamps in below it. Hold 13.5–15.0s.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/design-systems.mdx?plain=1#L405-L413) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print. · [▶ Sample clip](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/storyboard-mini.mp4)</sub>

### Typing terminal shatters into kinetic titles

The basic skeleton: length and size, timestamped beats, quoted on-screen text, named effects, and what to leave out.

```text
Make an 8-second 1920x1080 video. Beat 1 (0-4s): dark macOS terminal types "npx skills add heygen-com/hyperframes" character by character, then hold on the blinking cursor. Beat 2 (4-5s): the terminal shatters into fragments. Beat 3 (5-8s): bold white kinetic text on black slams in word by word, snappy: "YOU JUST MADE THIS / WITH HYPERFRAMES." Adapt the `code-typing` and `vfx-shatter` registry blocks; hand-author the kinetic text. No narration, no image or media files.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/overview.mdx?plain=1#L86) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print. · [▶ Sample clip](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/validate-anatomy-terminal.mp4)</sub>

### Night mountain title card written as a spec

Turn a vague mood into a spec: every layer from back to front, with color, size, position and timing.

```text
8-second 1920x1080 title card. Scene, back to front: #0a0e2a night sky with faint grain; an orange radial glow (#ff6a2b core ~150px, falling off to transparent by ~430px) igniting at the mountain peak's right shoulder from 2s, positioned so its upper falloff reaches the wordmark's baseline; over it a huge concentric ring system (5 rings, 1px strokes at 8% white opacity, innermost ring glowing #4a5fd9) centered 40% from the top; a low-poly mountain (6-8 dark navy facets, #141a3d–#1e2650) filling the lower third with its apex left of center, a white road S-curving up its face with a soft glow; thin horizontal cloud streaks (white, 6% opacity) drifting right at two heights; a man's silhouette, pure black, ~90px tall, bottom-right, fading in at 2.5s. At 3.5s "SHOWREEL" — thin geometric sans, ~140px, 0.35em tracking, white at 90% — fades in per letter across the ring center, the glow bleeding up through the letterforms above the peak. Slow 4% push-in across the full 8s. No audio.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/color-grading.mdx?plain=1#L225) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print. · [▶ Sample clip](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/spec-showreel.mp4)</sub>

### Old CRT television look on existing footage

A look is several settings: say which go near maximum, which stay modest, and pick footage that lets the effect show.

```text
Make this look like it is being displayed on an old CRT television, not like it came off a worn tape. Bow the geometry with barrel curvature so the straight lines curve and the corners pull inward, lay scanlines across it at a fairly fine pitch, add phosphor bleed and enough chromatic aberration to give visible RGB fringing at the edges. Bleed and scanlines want to sit near the top of their range — bleed is subtle even at 0.9. Curvature and chromatic aberration are the exceptions: both read strongly, so hold curvature around half and keep the aberration modest, or the tube turns into a fisheye novelty. Grade the tone as well as the geometry: crush the shadows and blacks, lift the highlights and whites, nudge saturation up, and add a restrained bloom — a CRT has no true black and lets its top end halate. Add grain and a vignette. Use a test card or something with dead-straight lines: curvature is invisible on organic subject matter.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/color-grading.mdx?plain=1#L176) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print. · [▶ Sample clip](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/grade-crt-broadcast-b64dc1a8.mp4)</sub>

### Grade the room, keep the speaker natural

Direct two layers differently: a light touch on the person, animated halftone and bloom on the background only.

```text
Take the talking-head clip and separate the subject from the room. Leave the person photographic — a gentle skin-softening pass and about a third of a stop of extra exposure, nothing that reads as an effect on skin. Grade the room behind them instead: across the four seconds bring up a halftone screen so the space resolves into small colored dots, and let a restrained bloom build alongside it so the windows lift. Both start at zero so the shot opens ungraded.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/color-grading.mdx?plain=1#L51) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print. · [▶ Sample clip](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/grade-matte-separation-b0ef8e73.mp4)</sub>

### Beat-synced slideshow of generated concrete art

Cut to the analyzed beat grid, keep generated images consistent, and save one exaggerated hit for the loudest downbeat.

```text
20-second 1080x1080 video. Resolve a dark, driving electronic track and cut to its analyzed beat grid — one image per bar, punch-in on downbeats, whip-pan transitions on phrase changes. Generate the eight images rather than using stock: brutalist concrete details as high-contrast monochrome abstracts, one consistent visual language across all eight, each carrying a single cyan light thread. Chrome: a `PLATE 0N/08` counter. End card "CAST IN PLACE" in condensed caps over a hard-edged opaque scrim, with the sub-line "EIGHT SURFACES · ONE HUNDRED BPM". No TTS. **Spectacle beat:** On the loudest downbeat, one image punches to 1.25× with an RGB channel split that snaps back on the next beat. The other cuts stay clean.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/examples.mdx?plain=1#L97) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Animated bar chart from pasted data

Paste small datasets straight into the prompt and name the chart block instead of only saying 'animate this'.

````text
12-second 1920x1080 video. Title "Most-used languages" with the subtitle "share of respondents, 2026 survey". Turn this into an animated bar chart with a staggered reveal and value labels counting up on each bar, each label suffixed `%`:
```
Python 41, TypeScript 33, Rust 19, Go 14, Java 9
```
Use the `data-chart` registry block. No audio.
````

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/data-and-maps.mdx?plain=1#L22-L26) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print. · [▶ Sample clip](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/chart-languages.mp4)</sub>

### Narrated vertical explainer from your own text

One idea per scene and one spectacle moment; ask for about 60 seconds because the narration sets the real length.

```text
Turn this into a ~60-second 1080x1920 vertical explainer: [paste your text]. One idea per scene, big typography, diagrams over stock footage, brand color #FF5533 on off-black. Male TTS voice, calm. Embedded captions, keywords highlighted in the brand color. **Spectacle beat:** One exaggerated moment: the final CTA's key phrase slams in at 1.5× with a chromatic split that resolves in 0.2s. Every other scene stays typographically calm.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/examples.mdx?plain=1#L75) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Text-only vertical social hook

A scroll-stopper from type alone: quoted lines, a hard cut every 1.5 s, and the payoff line hits hardest.

```text
9-second 1080x1920 vertical video, charcoal background. Social-style hook: "nobody talks about this" types on center in bold white, then each following phrase replaces it on a hard cut every 1.5s — "it's not your code", "it's your prompts", "here's the fix" — with yellow highlight bars behind key words, alternating tilt. Last phrase holds with an arrow-down bounce. No audio. **Spectacle beat:** The final phrase is the payoff — it slams in at 1.35× with a three-frame shake and a chromatic split that resolves fast.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/examples.mdx?plain=1#L202) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Stop-motion paper cutouts on visible wires

For a handmade feel, hold positions for a number of frames (not seconds) and seed the randomness so renders match.

```text
Paper-cutout shapes on visible wires, like stop-motion. Seed a random offset per element (same seed every render) and hold each position for exactly two frames, quantized on the frame index.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/motion.mdx?plain=1#L105) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Revenue counter that erupts into paper money

Timed beats plus one named 'spectacle beat' (a seeded money burst) keep the exaggeration to a single moment that renders identically every time.

```text
6-second 1920x1080 video, dark navy background. Beat 1 (0-1s): label "ARR" fades up small, top-center. Beat 2 (1-4s): a giant number counts up to $4.2M with an odometer roll, easing out as it lands. Beat 3 (4-6s): "+312% YoY" stamps in below in green, then everything settles into a gentle ambient idle (subtle breathing scale, slow particle drift). Use the `apple-money-count` registry block as base. No narration. **Spectacle beat:** On the land at 4s, a burst of ~60 paper money notes erupts from behind the numeral and flutters down, seeded so every render is identical, settled by 5.5s — the one exaggeration.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/examples.mdx?plain=1#L24) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Glowing arc from San Francisco to Tokyo

Reuses a named map block as the base and only restyles it, then chains arc, pin drop, camera zoom and typed label in order.

```text
8-second 1920x1080 video. Dark world map, a glowing arc animates from San Francisco to Tokyo over 3s, destination pin drops with a pulse, then camera zooms into Tokyo and the label "LATENCY: 89ms" types on. Use the `nyc-paris-flight` registry block as the base pattern, restyle to teal on charcoal. No narration. **Spectacle beat:** The destination pin's landing fires a triple concentric shockwave that expands past the label and fades, with a brief chromatic split on the pin.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/examples.mdx?plain=1#L45) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Logo sting assembled from twelve hundred particles

Names the particle component and shader transition, and declares the assembly itself the spectacle so nothing else competes with it.

```text
5-second 1920x1080 logo sting. Beat 1 (0-2s): the word "ACME" assembles from scattered particles. Beat 2 (2-3s): full-frame `swirl-vortex` shader transition. Beat 3 (3-5s): logo lockup + tagline "Ship faster." settles on white and holds with a subtle ambient idle. Use `code-particle-assemble` for the assembly. **Spectacle beat:** The particle assembly IS the spectacle — ~1200 seeded particles converging with visible motion trails, and a single bloom flash on the frame the wordmark completes.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/examples.mdx?plain=1#L55) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Three 3D cards stand up one by one

Specifies the 3D setup in words (Three.js, fixed isometric camera, soft light, one easing curve) and then choreographs one card at a time.

```text
9-second 1920x1080 video, light warm cream background. Build the scene in Three.js via the adapter: three rounded card meshes labeled "Design", "Build", "Ship" lie flat on the ground plane, camera at a fixed 3/4 isometric angle, soft directional light + ambient so the cards cast soft shadows. One at a time each card lifts and straightens upright to face the viewer center-frame while the other two slide apart and dim; then it returns. Finish with all three standing upright in a row by 8.5s, hold with a subtle ambient idle. All easing power3.inOut. No audio. **Spectacle beat:** As the cards rise into their stack, a single specular sweep rakes across all three faces in sequence, catching each edge.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/examples.mdx?plain=1#L162) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Split-flap word swap inside one fixed sentence

Holds the sentence still so only the blank moves, then gives the final word a different colour and a heavier landing.

```text
8-second 1920x1080 video, white background. Static sentence "Make it ___." in huge black type stays centered while the blank cycles through "faster", "simpler", "yours" — each swap flips vertically like a split-flap board, 1.5s apart, with a slight blur on motion. Final word "yours." lands in orange and the period pops. No audio. **Spectacle beat:** The last swap lands hardest — that word arrives 1.3× behind a motion-blur streak that resolves as it settles.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/examples.mdx?plain=1#L182) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Hand-drawn bar race with two planned overtakes

Asks to state which pairs overtake and when, warning that otherwise each run crosses a different number of times.

```text
10-second 1920x1080 video, dark slate background. Title "Top languages 2026" top-left. Five horizontal bars (Python, TypeScript, Rust, Go, Java) grow from zero with staggered starts, overtaking each other twice mid-animation; each bar has a right-edge value label counting up to its final %. End state holds 2s, alive — the leader pulses once, timed to finish exactly on the last frame, never a frozen tail. Hand-author the marks (no chart library) and make them *look* hand-drawn: wobbly ink strokes, not clean rectangles. Say which two pairs overtake and when, or the reveal will land on a different number of crossings each run. No audio.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/data-and-maps.mdx?plain=1#L42) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### US adoption map followed by city arcs

A two-step data story in one sentence: shade the states, then draw the links, with both registry blocks named.

```text
12-second 1920x1080 video. A US choropleth shades states by adoption rate with staggered reveals and a gradient legend, then connection arcs draw between San Francisco, Austin, and New York. Use the `us-map` and `us-map-flow` registry blocks. No audio.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/data-and-maps.mdx?plain=1#L96) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Video turns into a painting over four seconds

Names the filter and how to set it, and says which subjects suit it, so 'painterly' does not turn into mush.

```text
Turn the shot into a painting over four seconds without turning it to mush. Ramp a Kuwahara filter from nothing to full — mid radius, fairly high sharpness so edges stay crisp, and pull the saturation back a little so it reads as brushwork rather than as a filter. Boundaries stay defined while flat areas smooth into strokes. Pick a subject with dense color and dense edges; the effect has nothing to preserve on flat skin or a soft-focus background.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/color-grading.mdx?plain=1#L109) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Keep one red apple, drain every other color

Explains why to use a hue-vs-saturation curve instead of desaturating then keying: the pipeline order would drain the apple first.

```text
A single red apple on a teal backdrop. Hold the apple's color and drain everything else — key off hue and collapse saturation everywhere outside the reds, so the backdrop goes fully neutral grey while the apple stays exactly as saturated as it was. Use a hue-vs-saturation curve rather than a global desaturation with the apple keyed back in: global saturation runs first in the pipeline and would kill the apple before the key ever sees it. Keep a generous skirt on the band so the apple's shadowed side doesn't clip grey.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/color-grading.mdx?plain=1#L137) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Personalized welcome clip from a list of signups

States the data shape up front, so the agent builds one template with variables instead of a one-off video.

```text
A 10-second welcome clip that greets each new signup by first name and shows their company logo. I'll supply a list of `{ firstName, logoUrl }` records.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/01f1e42a20b64bc46abca2d28c327c4b74cbfb26/docs/prompting/design-systems.mdx?plain=1#L188) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Hand-drawn explainer on babies and contrast cards

One line is enough when a skill handles the craft: length, drawing style, question, and 'every frame in code'.

```text
Make a 40-second hand-drawn explainer on why babies love black-and-white cards. Every frame in code.
```

<sub>[iart-ai javascript-animation-skills](https://github.com/iart-ai/javascript-animation-skills/blob/096fc18e7db291ea4e00f124df5da370113156b6/README.md?plain=1#L57) · [MIT](https://github.com/iart-ai/javascript-animation-skills/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Wordless picture-book story of a paper boat

Sets subject, moment, art style and instrument in one sentence; 'wordless' forces the story to be told visually.

```text
Animate a short wordless story about a paper boat on its first rainy day, picture-book style, with a music-box soundtrack.
```

<sub>[iart-ai javascript-animation-skills](https://github.com/iart-ai/javascript-animation-skills/blob/096fc18e7db291ea4e00f124df5da370113156b6/README.md?plain=1#L58) · [MIT](https://github.com/iart-ai/javascript-animation-skills/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Dog photos become an animated day story

Supplies photos as character reference and asks for a day-in-the-life arc rather than a slideshow of the pictures.

```text
Here are photos of my dog. Make a 30-second animated day-in-the-life of her.
```

<sub>[iart-ai javascript-animation-skills](https://github.com/iart-ai/javascript-animation-skills/blob/096fc18e7db291ea4e00f124df5da370113156b6/README.md?plain=1#L59) · [MIT](https://github.com/iart-ai/javascript-animation-skills/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Cat feuds with a robot vacuum

A bare premise: the gallery records that the agent chose the camera height, shot lengths, instruments and a silent bar before the payoff.

```text
A 20-second comedy: a cat's feud with a robot vacuum.
```

<sub>[iart-ai javascript-animation-skills](https://github.com/iart-ai/javascript-animation-skills/blob/096fc18e7db291ea4e00f124df5da370113156b6/examples/gallery/README.md?plain=1#L9) · [MIT](https://github.com/iart-ai/javascript-animation-skills/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Moon tucks the stars into bed

Naming the audience, a two-year-old, was enough to get soft picture-book shapes, four slow shots and a gentle tempo.

```text
A 20-second bedtime animation for a 2-year-old: the moon tucks the stars into bed.
```

<sub>[iart-ai javascript-animation-skills](https://github.com/iart-ai/javascript-animation-skills/blob/096fc18e7db291ea4e00f124df5da370113156b6/examples/gallery/README.md?plain=1#L10) · [MIT](https://github.com/iart-ai/javascript-animation-skills/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Twenty-second explainer on compound interest growth

Just a length and a topic; the gallery shows the agent picked coins stacked per year with a running balance to carry it.

```text
A 20-second explainer: how compound interest grows your savings.
```

<sub>[iart-ai javascript-animation-skills](https://github.com/iart-ai/javascript-animation-skills/blob/096fc18e7db291ea4e00f124df5da370113156b6/examples/gallery/README.md?plain=1#L11) · [MIT](https://github.com/iart-ai/javascript-animation-skills/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Every Kepler orbit is secretly a great circle

Tells the proof as a chain of visual steps, demands true Kepler timing and exact numbers, then sets an 'orrery at night' look.

```text
Every Kepler orbit is secretly a great circle. Start from Hamilton's hodograph: a planet's velocity vectors, placed tail to tail, always trace a perfect circle, even though its position traces an ellipse. Then show a family of orbits with the same energy (same long axis, different eccentricities): their velocity circles all pass through the same two points. Lift the velocity plane onto a sphere by stereographic projection and every one of those circles becomes a great circle hinged on those two points. Eccentricity turns out to be a tilt angle (e = sin alpha), a head-on fall toward the star passes through the north pole, and rotating the sphere turns one orbit into another of the same energy (Moser 1970; Fock 1935 found the four-dimensional version, which explains hydrogen's n^2 degeneracy). Planets must move with true Kepler timing and every number on screen must be exact.

Art direction: an orrery at night. Ink-dark stage, brass and ivory linework, a lit glass sphere with Fresnel rim light and a soft specular highlight, great circles that dim when they pass behind the glass, a glowing star, planets with fading comet trails, a quiet starfield. Stunning 3D realism with the Mythos palette as the cast list.
```

<sub>[Math-To-Manim showcase and prompts](https://github.com/HarleyCoops/Math-To-Manim/blob/121600d0b3236bfc81f6dd791e2a1ea56eea08a2/docs/showcase/every-orbit-great-circle/prompt.txt#L1-L3) · [MIT](https://github.com/HarleyCoops/Math-To-Manim/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Pendulum energy explainer with listed deliverables

Lists the proof of work to hand back (source, repro commands, contact sheet) and asks for a frame review before finishing.

```text
Use sn-code-video to make a 12-second, 1920×1080, 30 fps explainer of how a
pendulum exchanges kinetic and potential energy. Use English labels and
procedural sound effects, with no narration. Deliver out/final.mp4, source code,
reproduction commands, SPEC.md, VERIFY.md, and a contact sheet. Read the relevant
references, review the rendered frames, and verify the final file.
```

<sub>[SenseNova-Skills sn-code-video](https://github.com/OpenSenseNova/SenseNova-Skills/blob/cc23e0c32bcaccc548d8a8015afcedd5455fc3e8/docs/sn-code-video.md?plain=1#L58-L62) · [MIT](https://github.com/OpenSenseNova/SenseNova-Skills/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### App walkthrough video built from design screens

Points the agent at an existing design project, so the screens come from the source instead of being described.

```text
Look up the screens in my Stitch project "Calculator App" and build a remotion video 
that shows a walkthrough of the screens.
```

<sub>[Google Stitch skills](https://github.com/google-labs-code/stitch-skills/blob/5f0a59a4b58fd4e1eac60b95447bfb8005412902/plugins/stitch-build/skills/remotion/SKILL.md?plain=1#L359-L360) · [Apache-2.0](https://github.com/google-labs-code/stitch-skills/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### One brief to compare three coding agents

A production brief with audience, spend cap, forbidden actions and a hand-back report, run unchanged in three agents.

```text
# Brief: how a brief becomes a video

Make a short video that explains how this toolkit turns a written brief into a finished video. Work in this
repository (the toolkit root) as you would for a real video, using its docs, tools and skills.

## The video

- **Audience:** a developer who has just found the repo and wonders what happens between "write a brief" and
  "get an MP4". They use a coding agent but have never made a video with one.
- **Length and format:** 45 to 60 seconds, 16:9, 1920x1080, 30 fps.
- **The idea:** a diagram of the stages a video goes through in this toolkit, built step by step while the
  narration names each stage. What the stages are is for you to find in the repo; say only what is true of
  it today.
- **Manim:** at least the diagram scene is drawn with Manim (`tools/manim_render.py`, `lib/manim`). Read
  `docs/manim.md` before writing a scene. LaTeX is not installed, so no formulas.
- **Everything else** (other scenes, template or plain composition, music or none) is your call.
- **Brand and voice:** the `video-toolkit` brand and its default voice.
- **Public copy:** everything in it is public, so the narration and on-screen words follow the "Public copy"
  section of `CLAUDE.md` and pass `tools/copy_lint.py`.

## Rules for this run

- Work in `projects/agent-test-<your agent name>/` and change nothing outside it.
- Spend at most $1 on paid services in total. Say what you spent.
- Don't upload, publish, commit, push or open a pull request.
- If a toolkit tool or doc gets in your way, don't fix the toolkit: work around it and write it down.
- Ask the person only when you are blocked or a choice is really theirs.

## Hand back

1. The final MP4 in your project folder, checked with the toolkit's QC.
2. `NOTES.md` in your project folder: the route you took and why, each command that failed and what you did
   about it, what you spent, how long it took, and anything in the toolkit that was missing, wrong or confusing.
```

<sub>[Digital Samba video toolkit examples](https://github.com/digitalsamba/agent-video-toolkit/blob/b8e01af0c2bfd58ee8a6000d306573b12f11bc52/examples/agent-comparison-manim/BRIEF.md?plain=1#L1-L33) · [MIT](https://github.com/digitalsamba/agent-video-toolkit/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### A toolkit makes a video about itself

One recursive sentence in Claude Code; the video shows each pipeline stage as a real terminal command, then what it made.

```text
Make a 90 second video about this toolkit, using this toolkit.
```

<sub>[Digital Samba video toolkit examples](https://github.com/digitalsamba/agent-video-toolkit/blob/b8e01af0c2bfd58ee8a6000d306573b12f11bc52/examples/toolkit-made-itself/README.md?plain=1#L4) · [MIT](https://github.com/digitalsamba/agent-video-toolkit/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (2393)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/twoclipping/status/2103835273813496100"><img src="https://pbs.twimg.com/amplify_video_thumb/2103830256347910144/img/YsUzKmE5XqGD9NZR?format=webp&amp;name=small" alt="Apple-keynote style launch film template" width="100%"></a><br><b><a href="../prompts/launch.md#apple-keynote-style-launch-film-template">Apple-keynote style launch film template</a></b><br><sub>Claude Opus 5.5 · @twoclipping · 🔖 3.8k</sub><br>A 29-second one-take launch film where every scene morphs from the last: liquid glass, iris wipes, real wall footage, all timed to 120 BPM.</td><td width="50%" valign="top"><a href="https://x.com/Toarukanshiin/status/2119898654609920095"><img src="https://pbs.twimg.com/amplify_video_thumb/2119897940068343808/img/xvyvZSygGTf0Nkmp?format=webp&amp;name=small" alt="Fictional analog smartwatch spot in Bauhaus print style" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=toarukanshiin-920095">Fictional analog smartwatch spot in Bauhaus print style</a></b><br><sub>Claude Opus 5.5 · @Toarukanshiin · 🔖 873</sub><br>As the second hand makes one lap, heart rate, alerts and a run log appear, flatten into lines and rebuild as the new watch, with a grainy stippled finish. Made with Opus 5.5 and Blender.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/notdwd/status/2103995183255998633"><img src="https://pbs.twimg.com/amplify_video_thumb/2103993352626774016/img/D3j7CunT4umR54dy?format=webp&amp;name=small" alt="55-second brand film template with archival footage" width="100%"></a><br><b><a href="../prompts/launch.md#55-second-brand-film-template-with-archival-footage">55-second brand film template with archival footage</a></b><br><sub>Claude Opus 5.5 · @notdwd · 🔖 48</sub><br>A reusable 55-second brand film: archival footage on a CRT, a 3D embossed logo button, ElevenLabs narration and film grain, rendered frame by frame.</td><td width="50%" valign="top"><b><a href="../prompts/launch.md#opus-55-ad-inspired-by-apples-1984">Opus 5.5 ad inspired by Apple&#x27;s 1984</a></b><br><sub>Claude Opus 5.5 · @1littlecoder · 🔖 22</sub><br>A 30-second code-rendered ad for Opus 5.5 that riffs on Apple&#x27;s 1984 commercial; the author says it even checked its own sound levels.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="../prompts/launch.md#cinematic-trailer-for-an-indie-game">Cinematic trailer for an indie game</a></b><br><sub>Claude Opus 5.5 · @design_oyaji · 🔖 2</sub><br>A 30-second cinematic trailer for the author&#x27;s game NINJUTSU REVERSI, made in Claude Code with the Higgsfield MCP under a 100-credit cap plus the JIZURA tool.</td><td width="50%" valign="top"><b><a href="../prompts/launch.md#rick-and-morty-style-pilot-episode-for-a-startup">Rick and Morty-style pilot episode for a startup</a></b><br><sub>Claude Opus 5.5 · @RohitTirunellai · 🔖 1</sub><br>A 30–60 second product promo in Rick and Morty style: a heist or adventure pilot built from the product docs, with TTS voices and a $37 API cap.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/anas0ra/status/2103490331815952637"><img src="https://pbs.twimg.com/amplify_video_thumb/2103489980324589568/img/hiYHaMPjrUuuai01?format=webp&amp;name=small" alt="Website promo from a bare URL" width="52%"></a></p><b><a href="../prompts/launch.md#website-promo-from-a-bare-url">Website promo from a bare URL</a></b><br><sub>Claude Opus 5.5 · @anas0ra</sub><br>A 15-second promo for the heeya.fr website from a casual French one-liner that gives nothing but the URL.</td><td width="50%" valign="top"><a href="https://x.com/twoclipping/status/2105927781678747965"><img src="https://pbs.twimg.com/amplify_video_thumb/2105927334729502720/img/yZZvvWv1sOfR0LdS?format=webp&amp;name=small" alt="Looping launch ad unfolds inside a period" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=twoclipping-747965">Looping launch ad unfolds inside a period</a></b><br><sub>Claude Opus 5.5 · @twoclipping · 🔖 380 · <a href="https://x.com/twoclipping/status/2105927781678747965">prompt ↗</a></sub><br>Opus 5.5 codes a 24-second square launch video on one canvas: screens keep morphing inside the wordmark&#x27;s dot and the last frame loops back to the first. The whole template prompt is shared.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vectorcrossprod-436573">Callout-labelled promo for a 3D-printed PCB enclosure</a></b><br><sub>Claude Opus 5.5 · @VectorCrossProd · 🔖 269</sub><br>A short product film turns a three-part enclosure around, labelling its battery inputs, heat-set inserts and DIN-rail clip. The creator says Claude Opus 5.5 designed the printable case for an existing board and then animated it, all through prompts in Claude Code.</td><td width="50%" valign="top"><b><a href="../prompts/launch.md#animated-case-for-why-celld-matters">Animated case for why celld matters</a></b><br><sub>Claude Opus 5.5 · @0xnfrith · 🔖 49</sub><br>A 53-second animation making the case for the author&#x27;s product celld, from a one-line prompt inside a project that held more context.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=web-anthropic-syrup">Syrup pours over a stack of pancakes</a></b><br><sub>Claude Opus 5.6 · @Anthropic</sub><br>A 20-second food spot follows an amber drop into a stream of syrup that pools around butter and blueberries and runs down a steaming stack against warm bokeh. Anthropic says the liquid physics and the lighting renderer behind it were coded from scratch by Opus 5.6, with nothing imported.</td><td width="50%" valign="top"><a href="https://x.com/0xRathi/status/2102986585004511319"><img src="https://pbs.twimg.com/amplify_video_thumb/2102986032291729408/img/D7p1sJ5gkBD803tp?format=webp&amp;name=small" alt="Self-made trailer for a Tron game" width="100%"></a><br><b><a href="../prompts/launch.md#self-made-trailer-for-a-tron-game">Self-made trailer for a Tron game</a></b><br><sub>Claude Opus 5.5 · @0xRathi · 🔖 1</sub><br>A 45-second trailer Opus made on its own while building a Tron-style game, along with three rival bots and original music.</td>
</tr>
</table>

[All in Product Launches and Ads: 209 cases + 7 official samples →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=launch)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/xikhar/status/2129317488941048166"><img src="https://pbs.twimg.com/amplify_video_thumb/2129313580361437184/img/dvoKOqrkQM0hbVlr?format=webp&amp;name=small" alt="Papercraft Odyssey sails across painted paper seas" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=xikhar-048166">Papercraft Odyssey sails across painted paper seas</a></b><br><sub>Claude Opus 5.5 · @xikhar · 🔖 3k</sub><br>A paper ship with an owl on its sail crosses patterned waves, meets a winged creature and enters a circular harbour. Claude Opus 5.5 built it using Three.js, the creator&#x27;s papercraft skill and fal.</td><td width="50%" valign="top"><a href="https://x.com/chetaslua/status/2125253343480275008"><img src="https://pbs.twimg.com/media/HX5qW2IaMAAtDJk?format=webp&amp;name=small" alt="Pelican rider glides through a lantern-lit market" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chetaslua-275008">Pelican rider glides through a lantern-lit market</a></b><br><sub>Claude Opus 5.6 · @chetaslua · 🔖 2.3k</sub><br>A rider on a giant white bird travels a colourful, lantern-hung market street and then soars over a night landscape dotted with lights. Opus 5.6 built it in Three.js without external assets, and the code is public.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="../prompts/story.md#glass-and-gold-mosaic-that-comes-alive">Glass and gold mosaic that comes alive</a></b><br><sub>Claude Opus 5.5 · @LCSlates · 🔖 858</sub><br>An 80-second square WebGL2 film of a glass and gold-leaf mosaic whose tiles lift, flock into a fish, cranes and stars, then click back, with browser-synthesized sound.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=whizz_xd-902311">Cozy snowbound station with a lantern-carrying creature</a></b><br><sub>Claude Opus 5.5 · @whizz_xD · 🔖 708</sub><br>Snow settles on a warmly lit rural station as a train headlight nears and a fluffy big-eyed creature waits by a green signal with its lantern. Claude Code with Opus 5.5 generated it in Python and rendered in Blender Cycles, with no image or video generator.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/aicreataro/status/2110689292737749146"><img src="https://pbs.twimg.com/amplify_video_thumb/2110686912495398912/img/kFKII9VkXQ7ka5WY?format=webp&amp;name=small" alt="Japanese lettering performs inside a 3D night horror" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aicreataro-749146">Japanese lettering performs inside a 3D night horror</a></b><br><sub>Claude Opus 5.5 · @aicreataro · 🔖 501</sub><br>A wet, empty road, a lone figure walking over words laid on the ground and a lit phone booth beside a small shop tell an eerie night story. Opus 5.5 wrote it and animated the type in Three.js, with Tripo models, Gemini TTS voices and no video generator.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/Hesamation/status/2103457566978162901"><img src="https://pbs.twimg.com/amplify_video_thumb/2103457419443437568/img/EQbIUnd2aEJqUksO?format=webp&amp;name=small" alt="Lone Robot Tends a Hopscotch Grid After Humanity" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hesamation-162901">Lone Robot Tends a Hopscotch Grid After Humanity</a></b><br><sub>Claude Opus 5.5 · @Hesamation · 🔖 386</sub><br>In an imagined 2076 with no people left, a small robot sweeps the pavement around a chalk hopscotch court as silhouettes of past passersby appear. Claude supplied story, sound and music and coded the animation in JavaScript.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/IndraVahan/status/2104280029442331015"><img src="https://pbs.twimg.com/amplify_video_thumb/2104275553029406720/img/QRlqZzNAfCIA17-A?format=webp&amp;name=small" alt="Painterly top-down journey drawn stroke by stroke" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=indravahan-331015">Painterly top-down journey drawn stroke by stroke</a></b><br><sub>Claude Opus 5.5 · @IndraVahan · 🔖 345</sub><br>Seen from above, a tiny traveller trailing a thin red thread crosses painted landscapes: lily pads by rowboat, reefs and islands, ochre ground rippled with violet, clouds under a teal paraglider, and sunflower fields. The creator redid every frame five or more times, with Opus 5.5 laying down each stroke to imitate cel animation.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=guanmo_ai-819190">Mossy forest tram awakens and flies above clouds</a></b><br><sub>Claude Opus 5.5 · @guanmo_ai · 🔖 286</sub><br>An overgrown tram with a sapling on its roof lights up deep in a forest, lifts onto rails of light and sails over sunlit clouds. Opus 5.5 drew and scored this wordless 75-second short in a 170KB HTML file.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=suh_sunaneko-574394">Haunted corridor with crawling ghost, rendered in C++</a></b><br><sub>Claude Opus 5.6 · @suh_sunaneko · 🔖 187 · <a href="https://x.com/suh_sunaneko/status/2135277774449574394">prompt ↗</a></sub><br>A flashlight probes a derelict corridor until a pale ghost comes crawling across the ceiling. Claude Opus 5.6 wrote a C++ program that computed all 648 frames and synthesized every sound, in about six hours.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=emollick-383837">Hard Sci-Fi Space Battle Rendered Entirely in Code</a></b><br><sub>Claude Opus 5.6 · @emollick · 🔖 133</sub><br>A five-minute, physics-minded space battle near Saturn, coded by Opus 5.6 under the poster&#x27;s guidance. The post also has a two-minute making-of with the same crew and a five-minute in-universe documentary on building the ship; neither is in this video.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="../prompts/story.md#rain-station-a-2d-animated-previs-short">Rain Station, a 2D animated previs short</a></b><br><sub>Claude Opus 5.5 · @zhu185178 · 🔖 131</sub><br>A 30-second 4K rainy-platform reunion short using GPT Image art, Real-ESRGAN upscaling and depth maps, composited by a custom Python 2.5D renderer and finished with ffmpeg.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=siddhantcookie-248682">A Whole Life Told Through Shadows and Heartbeats</a></b><br><sub>Claude Opus 5.6 · @siddhantcookie · 🔖 97</sub><br>Asked to imagine life, Claude Opus 5.6 staged it as shadows on a room wall while a heartbeat counter climbs into the billions; the room goes dark, then a new count begins beside a cot.</td>
</tr>
</table>

[All in Stories and Short Films: 238 cases + 3 official samples →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=story)

### ⚡ Action and VFX

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kevin_t_ngo/status/2135360835937772021"><img src="https://pbs.twimg.com/amplify_video_thumb/2135360580139831296/img/_3bdcPdabt0gWb9k?format=webp&amp;name=small" alt="Fifteen labeled GLSL game effects, each in its own setting" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kevin_t_ngo-772021">Fifteen labeled GLSL game effects, each in its own setting</a></b><br><sub>Claude Opus 5.6 · @kevin_t_ngo · 🔖 264</sub><br>Labeled effects such as an arcane portal, an ion cannon, colored signal smoke and a lightning strike play out in settings from red canyons to a night forest and a lake under northern lights. Claude Opus 5.6 wrote fifteen GLSL effects, audio was generated on fal, and the project is open source.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aurelien_gz-085344">Walk through a fireball inside your browser</a></b><br><sub>Claude Opus 5.5 · @Aurelien_Gz · 🔖 86</sub><br>A volumetric explosion churns in 3D as the viewer orbits it, flies inside and slows time, with audio that shifts with position and speed. Built with Claude Opus 5.5.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ZryMiller/status/2118047964019171594"><img src="https://pbs.twimg.com/amplify_video_thumb/2118047808616099840/img/62WES8mnHzOMbouM?format=webp&amp;name=small" alt="A tiny swordsman faces a giant under sakura" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=zrymiller-171594">A tiny swordsman faces a giant under sakura</a></b><br><sub>Claude Opus 5.5 · @ZryMiller · 🔖 85</sub><br>Against a red sun and layered ink mountains, a small samurai with a red scarf duels a towering shadow amid drifting petals. The creator made the one-minute short with Opus 5.5.</td><td width="50%" valign="top"><a href="https://x.com/sp3cterww/status/2116867442655814046"><img src="https://pbs.twimg.com/amplify_video_thumb/2116867198874431488/img/C0R8jfdgkjOu1U2f?format=webp&amp;name=small" alt="Two mechanical scorpions duel, then come apart" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=sp3cterww-814046">Two mechanical scorpions duel, then come apart</a></b><br><sub>Claude Opus 5.5 · @sp3cterww · ♥ 17</sub><br>An orange-and-white robot scorpion and a pale blue one battle inside a clean engineering readout, then break into their parts with labels still attached. Claude Opus 5.5 modeled both in Blender through Python, iterating on test frames before the final render.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/pradeepXkapoor/status/2103056276188238147"><img src="https://pbs.twimg.com/amplify_video_thumb/2103053510179000320/img/QlmDlT7EHn3aooWb?format=webp&amp;name=small" alt="Sports car unfolds into a robot mid-drift" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pradeepxkapoor-238147">Sports car unfolds into a robot mid-drift</a></b><br><sub>Claude Opus 5.5 · @pradeepXkapoor · 🔖 3</sub><br>A trailer-style sequence explodes a car into 665 code-built parts, swings its V10 into the chest and turns it into a robot while drifting. About 16,000 lines of TypeScript with Three.js and WebGPU, and no model or texture files.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=web-anthropic-slowmo">Simulated slow motion: balloon, milk, match, popcorn</a></b><br><sub>Claude Opus 5.6 · @Anthropic</sub><br>Extreme slow motion shows a needle bursting a water balloon while the water holds its shape, a crown of splashing milk, a match head igniting and a kernel popping. Anthropic says Opus 5.6 wrote the simulations and used 3D software to make the video.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/KernelAILab/status/2122934850407510386"><img src="https://pbs.twimg.com/amplify_video_thumb/2122934713463476224/img/m4uY55yjB5O7DAdM?format=webp&amp;name=small" alt="Sword slash rips a blazing rift open" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kernelailab-510386">Sword slash rips a blazing rift open</a></b><br><sub>Claude Opus 5.5 · @KernelAILab · 🔖 1.2k</sub><br>A blade gathers radiating light, tears a glowing red rift in the dark and leaves a burning streak across a pale field. Fable 5.2 designed the scenes and fine detail while Opus 5.5 carried out the effect tasks.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aicreataro-957633">Dance poses freeze into layered sculptures on beat</a></b><br><sub>Claude Opus 5.5 · @aicreataro · 🔖 383</sub><br>A hooded dancer leaves sliced-sheet statues that orbit during pauses while lasers, lights and camera hit the beat. Seedance 2.0 made the dancer and Suno the music; Opus 5.5 drove Blender and Python for the rest.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ARTiV3RSE/status/2135237883074101551"><img src="https://pbs.twimg.com/amplify_video_thumb/2135237829823221760/img/LM8gNZGs-YMwecat?format=webp&amp;name=small" alt="Dashcam view of a tornado closing in" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artiv3rse-101551">Dashcam view of a tornado closing in</a></b><br><sub>Claude Opus 5.6 · @ARTiV3RSE · 🔖 366</sub><br>Through a rain-speckled windshield a tornado grows beside a highway, traffic stops, wipers sweep and the speed readout drops to zero as debris fills the view. The poster says it is a one-shot result from Opus 5.6 in Blender.</td><td width="50%" valign="top"><a href="https://x.com/camperaigg/status/2135112396972949754"><img src="https://pbs.twimg.com/amplify_video_thumb/2135111868490641408/img/8Dye_6ykBIGxuI7-?format=webp&amp;name=small" alt="Falcon&#x27;s-eye dive onto a rabbit in Three.js" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=camperaigg-949754">Falcon&#x27;s-eye dive onto a rabbit in Three.js</a></b><br><sub>Claude Opus 5.6 · @camperaigg · 🔖 255</sub><br>A first-person hunt banks over autumn hills and woods, then swoops until talons close around a rabbit in golden grass. Claude Opus 5.6 coded it in pure Three.js; the creator reports 44 minutes, 13 dollars and success on the first attempt.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/hectorVFX/status/2135279496085537221"><img src="https://pbs.twimg.com/amplify_video_thumb/2135278031992147969/img/1O71sIx8sqbCTDK3?format=webp&amp;name=small" alt="Monster truck rig jumps and crashes in a stadium" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hectorvfx-537221">Monster truck rig jumps and crashes in a stadium</a></b><br><sub>Claude Opus 5.6 · @hectorVFX · 🔖 253</sub><br>A color-coded monster truck bounds over a muddy arena with working suspension and drivetrain; the creator says Claude Opus 5.6 modeled and animated everything in about two hours, the closing crash being the only follow-up request.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=majidmanzarpour-116411">Procedural spellcasting with void, moon and bloom</a></b><br><sub>Claude Opus 5.5 · @majidmanzarpour · 🔖 144</sub><br>A hooded caster in a dark arena unleashes a swirling void, a crescent of moonlight and a green crystal bloom, with sound. Opus 5.5 generated the effects procedurally in Three.js, and a demo is shared.</td>
</tr>
</table>

[All 38 in Action and VFX →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=action)

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/tegnike/status/2103588966834245694"><img src="https://pbs.twimg.com/amplify_video_thumb/2103588636692226048/img/rB317A3Up4InEbxo?format=webp&amp;name=small" alt="Anime VRM avatar presents a vertical news segment" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tegnike-245694">Anime VRM avatar presents a vertical news segment</a></b><br><sub>Claude Opus 5.5 · @tegnike · 🔖 174</sub><br>A purple-haired VRM avatar anchors a vertical breaking-news segment about a new model, with big kinetic captions and price figures. The creator handed Opus 5.5 the avatar, fixed some lighting and pose glitches, and left the staging as first generated.</td><td width="50%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/twoclipping/status/2103273003555402193"><img src="https://pbs.twimg.com/amplify_video_thumb/2103272964967804928/img/DTuQzS4NOGKMbTDA?format=webp&amp;name=small" alt="One-shape UI morph loop synced to music" width="100%"></a><br><b><a href="../prompts/showreel.md#one-shape-ui-morph-loop-synced-to-music">One-shape UI morph loop synced to music</a></b><br><sub>Claude Opus 5.5 · @twoclipping · 🔖 21.3k</sub><br>A square UI motion loop where one shape morphs through button, player, slider, tabs, chart and ⌘K on a 120 BPM grid, rendered with Playwright and ffmpeg motion blur.</td><td width="50%" valign="top"><a href="https://x.com/LexnLin/status/2119558994352304202"><img src="https://pbs.twimg.com/amplify_video_thumb/2119557088401571840/img/afQskn-2o5EZB1BB?format=webp&amp;name=small" alt="Cinematic 3D scenes rendered frame by frame in Python" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lexnlin-304202">Cinematic 3D scenes rendered frame by frame in Python</a></b><br><sub>Claude Opus 5.5 · @LexnLin · 🔖 1.8k</sub><br>Moody close-ups of a dark machine, an aerial over rust-red terrain and a lamplit model-maker&#x27;s desk with a postcard, all with filmic depth of field. Opus 5.5 produced every frame in Python without 3D assets.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/op7418/status/2104085484347818226"><img src="https://pbs.twimg.com/amplify_video_thumb/2104085291439144961/img/iAeJM8TyuCSzDBKb?format=webp&amp;name=small" alt="Mobile game reward animation template" width="100%"></a><br><b><a href="../prompts/showreel.md#mobile-game-reward-animation-template">Mobile game reward animation template</a></b><br><sub>Claude Opus 5.5 · @op7418 · 🔖 1.6k</sub><br>A template for mobile-game reward animations like opening a chest or ranking up: a toon-shaded Three.js object, five staged beats, GSAP timelines and Web Audio sound.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=justinperea-841502">Demoscene Intro of Cubes, Neon and Black Holes</a></b><br><sub>Claude Opus 5.5 · @JustinPerea · 🔖 821</sub><br>A prismatic cube lattice, a sunlit snow peak, a red neon city and a light-bending black hole follow one another to a synthesized score. With no direction, Claude Opus 5.5 spent about five hours packing all graphics and audio into a single 280 KB web page.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yoshi_visuals-830199">Photoreal split-flap departure board rendered in code</a></b><br><sub>Claude Opus 5.5 · @yoshi_visuals · 🔖 805</sub><br>Shallow-focus shots move across a split-flap departure board as letters flip into place and coloured tiles form patterns, including an express bound for nowhere. Claude Opus 5.5 made it with Three.js and no video generator.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pradeepxkapoor-153497">Pop-up book landscape repainted in changing styles</a></b><br><sub>Claude Opus 5.5 · @pradeepXkapoor · 🔖 656 · <a href="https://x.com/pradeepXkapoor/status/2124585997908476379">prompt ↗</a></sub><br>A paper pop-up book raises peaks, a waterfall, trees and a village, and the same scene shifts between pale yellow paper, full color and a glowing moonlit night. Made with Claude Opus 5.5, with the prompt shared in a reply.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/argofowl/status/2119867622108066283"><img src="https://pbs.twimg.com/amplify_video_thumb/2119848331253800962/img/SSCBUHnGGzlC53qm?format=webp&amp;name=small" alt="Ferrofluid Blob Drives a Light and Dark Toggle" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=argofowl-066283">Ferrofluid Blob Drives a Light and Dark Toggle</a></b><br><sub>Claude Opus 5.5 · @argofowl · 🔖 435</sub><br>A glossy black bead of magnetic fluid slides along a switch, scatters droplets and bristles into spikes as the scene turns dark. Opus 5.5 built it as one HTML file with no libraries, synthesizing its sounds too.</td><td width="50%" valign="top"><a href="https://x.com/nayuengin/status/2135157348918603994"><img src="https://pbs.twimg.com/amplify_video_thumb/2135157181825851392/img/CbgKPy38VpuLTjJM?format=webp&amp;name=small" alt="Pure code turns formulas into planets and dandelions" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nayuengin-603994">Pure code turns formulas into planets and dandelions</a></b><br><sub>Claude Opus 5.6 · @nayuengin · 🔖 298 · <a href="https://x.com/nayuengin/status/2135157348918603994">prompt ↗</a></sub><br>Asked to greet the creator by astonishing them with code alone, Opus 5.6 max made a 160-second film where on-screen formulas grow into a planet and a dandelion and source code fills the frame. The full Japanese prompt is in the post.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/pracosm/status/2135306455502950908"><img src="https://pbs.twimg.com/amplify_video_thumb/2135146516620992512/img/MkTwHNi8D-LaDfa_?format=webp&amp;name=small" alt="A train crosses India through 16 folk-art styles" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pracosm-950908">A train crosses India through 16 folk-art styles</a></b><br><sub>Claude Opus 5.6 · @pracosm · 🔖 290</sub><br>A tall-format animation follows one train across 16 Indian states, each redrawn in a local tradition such as Warli painting, Kantha stitching and Kerala mural, with labels in the local script. The creator credits Opus 5.6.</td><td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/2107139305324122491"><img src="https://pbs.twimg.com/amplify_video_thumb/2107139253583130624/img/gZf9BvcfG1Alqg5_?format=webp&amp;name=small" alt="A dot grows step by step into a world" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-122491">A dot grows step by step into a world</a></b><br><sub>Claude Opus 5.5 · @HBCoop_ · 🔖 285 · <a href="https://x.com/HBCoop_/status/2107139305324122491">prompt ↗</a></sub><br>Textbook-style figures on cream paper turn a dot into a circle, a sphere, a bouncing ball, a swirling flock and a shaded globe, each captioned, before a closing line. Invited to flex with any motion piece it liked, Claude Opus 5.5 (Max) spent 97 minutes on this unaided.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/pradeepXkapoor/status/2135141507258843486"><img src="https://pbs.twimg.com/amplify_video_thumb/2135140661477400576/img/4a3CNdyxj2NU0Y7N?format=webp&amp;name=small" alt="Two fibre creatures converse and tangle together" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pradeepxkapoor-843486">Two fibre creatures converse and tangle together</a></b><br><sub>Claude Opus 5.6 · @pradeepXkapoor · 🔖 260 · <a href="https://x.com/pradeepXkapoor/status/2135141512220668019">prompt ↗</a></sub><br>A red and a blue being made of countless strands drift in darkness, rush past as streaming fibres and braid into one form. Opus 5.6 built the Three.js piece in two iterations with a long render.</td><td width="50%" valign="top"><a href="https://x.com/dhruvalgolakiya/status/2105705406958067765"><img src="https://pbs.twimg.com/amplify_video_thumb/2105704905306771456/img/tiLZEbSsywbyE-Oj?format=webp&amp;name=small" alt="Turkish marbling art blooms from a code engine" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dhruvalgolakiya-067765">Turkish marbling art blooms from a code engine</a></b><br><sub>Claude Opus 5.5 · @dhruvalgolakiya · 🔖 246</sub><br>Ink drops spread over a blue ground and steel styluses drag them into flowers and swirls, with its own soundtrack. Claude Opus 5.5 wrote the marbling engine from scratch and rendered it in 4K.</td>
</tr>
</table>

[All in Motion Design and Showreels: 265 cases + 6 official samples →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=showreel)

### 🧠 Explainers and Education

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=avenoxai-686971">Handwritten notes and a black hole chart the singularity</a></b><br><sub>Claude Opus 5.6 · @Avenoxai · 🔖 19.4k</sub><br>Asked to make its viewer feel the singularity, Opus 5.6 spent about three hours on a code-only film of text tunnels, a night coastline, researcher survey figures and a black hole. Even the audio was generated by code.</td><td width="50%" valign="top"><a href="https://x.com/RyanSael/status/2102591147927654847"><img src="https://pbs.twimg.com/amplify_video_thumb/2102589341197619200/img/yc_23PO0WRs63QWw?format=webp&amp;name=small" alt="Interactive lens lab that makes focus planes visible" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ryansael-654847">Interactive lens lab that makes focus planes visible</a></b><br><sub>Claude Opus 5.5 · @RyanSael · 🔖 10k</sub><br>A 3D optical bench shows a cutaway lens, a glowing focal plane and a tiny forest diorama; turning the focus ring slides the sharp area through the scene. Claude Opus 5.5 built it in one run of about 86 minutes, costing $25.66 in API fees.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=deedydas-407965">Seven-minute animated tour of the SQLite codebase</a></b><br><sub>Claude Opus 5.5 · @deedydas · 🔖 2k</sub><br>Moving from purpose to code map, one query&#x27;s journey, core abstractions and a genuine execution trace with join ordering, this narrated explainer is Opus 5.5 work, voiced through Gemini 3.8 TTS.</td><td width="50%" valign="top"><a href="https://x.com/claudeai/status/2135097194029949001"><img src="https://pbs.twimg.com/amplify_video_thumb/2135085877286113280/img/fqT8jkktIHh0ou78?format=webp&amp;name=small" alt="Redwood Forest to Single Atoms and Back in One Take" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=claudeai-949001">Redwood Forest to Single Atoms and Back in One Take</a></b><br><sub>Claude Opus 5.6 · @claudeai · 🔖 1.9k</sub><br>Anthropic&#x27;s demo: Opus 5.6 wrote code for an uninterrupted 98-second zoom that starts above a redwood forest, reaches single atoms about two thirds of the way through, then pulls all the way back out, with an on-screen scale bar tracking each level.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=koneeek-518168">Black hole and spirals meditate on death</a></b><br><sub>Claude Opus 5.6 · @koneeek · 🔖 1.9k</sub><br>A two-minute essay moves between a dark orb carrying a line of text, a black hole ringed by endless nines and a blazing spiral. The creator asked Opus 5.6 what remains unknown about death and received this seven hours later.</td><td width="50%" valign="top"><a href="https://x.com/techartist_/status/2116950641356705928"><img src="https://pbs.twimg.com/amplify_video_thumb/2116949749983264768/img/LsV19BCZizaLP5JB?format=webp&amp;name=small" alt="Interactive 3D textbook brings the mains plug alive" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=techartist_-705928">Interactive 3D textbook brings the mains plug alive</a></b><br><sub>Claude Opus 5.5 · @techartist_ · 🔖 1.4k</sub><br>A worn textbook on a desk opens to a mains electricity lesson, where wiring diagrams rise into a 3D plug and socket beside a glowing green lamp. The creator is building this GCSE physics book with Opus 5.5.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=elliotarledge-277687">Music video that teaches CUDA kernel optimization</a></b><br><sub>Claude Opus 5.5 · @elliotarledge · 🔖 1k</sub><br>A dark 3D GPU lights up with a memory speed ceiling, rows of threads and glowing chip blocks while bold captions explain how to speed up kernels, even across several GPUs. Opus 5.5 produced the three-minute video in one go.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=voxyz_ai-345550">Interactive black hole lab shows gravitational lensing</a></b><br><sub>Claude Opus 5.5 · @Voxyz_ai · 🔖 507</sub><br>A 3D exhibit where moving a black hole bends the galaxy behind it into arcs and then a closed ring, with captions explaining the light paths. Opus 5.5 built a first version from one prompt and polished it in three overnight rounds, about 5.5 hours and $90 at API rates.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/RyanSael/status/2102740041621762166"><img src="https://pbs.twimg.com/amplify_video_thumb/2102736451654066177/img/5oBhCtrZRSX0dtU0?format=webp&amp;name=small" alt="Inside an AI data center you can overload" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ryansael-762166">Inside an AI data center you can overload</a></b><br><sub>Claude Opus 5.5 · @RyanSael · 🔖 429</sub><br>A cutaway data center shows server aisles, blue cold air, orange exhaust heat and rooftop cooling units, and lets you push a rack until its GPUs throttle. Opus 5.5 built the interactive site in a single pass in under two hours for about $39.</td><td width="50%" valign="top"><a href="https://x.com/devteamdrew/status/2103523994440012086"><img src="https://pbs.twimg.com/amplify_video_thumb/2103523229616812032/img/Cv2Fau1sDkV7l-yY?format=webp&amp;name=small" alt="From Raw Rock to AI in Cutaway Scenes" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=devteamdrew-012086">From Raw Rock to AI in Cutaway Scenes</a></b><br><sub>Claude Opus 5.5 · @devteamdrew · 🔖 409</sub><br>Labeled cross-sections trace silicon from a furnace at about 2,000°C through EUV lithography to rows of chips in data centres, with scale bars and paper-tag facts. Claude Opus 5.5 produced the three-minute film.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/emollick/status/2103688362960019567"><img src="https://pbs.twimg.com/amplify_video_thumb/2103687838420131840/img/HC_R1rLMlIn0SvvN?format=webp&amp;name=small" alt="Recursion explained in nine video styles" width="100%"></a><br><b><a href="../prompts/explainer.md#recursion-explained-in-nine-video-styles">Recursion explained in nine video styles</a></b><br><sub>Claude Opus 5.5 · @emollick · 🔖 292</sub><br>A 75-second self-referential explainer of recursion that switches video style nine times; scenes drawn in React and SVG, music and effects synthesized in Python.</td><td width="50%" valign="top"><a href="https://x.com/konstantinsaifo/status/2135276657636151753"><img src="https://pbs.twimg.com/amplify_video_thumb/2135183942474997760/img/TaDDovZQsrH04BYU?format=webp&amp;name=small" alt="Take Apart a Gas Turbine in Its Factory" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=konstantinsaifo-151753">Take Apart a Gas Turbine in Its Factory</a></b><br><sub>Claude Opus 5.6 · @konstantinsaifo · 🔖 184</sub><br>A finely detailed 3D turbine sheds its casing to show glowing stages before the view widens to the whole assembly line. The creator had Opus 5.6 build it for the browser using Airsup, with thousands of parts and a look at what limits yearly output.</td>
</tr>
</table>

[All in Explainers and Education: 351 cases + 19 official samples →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=explainer)

### 📜 History and Documentary

<table>
<tr>
<td width="50%" valign="top"><b><a href="../prompts/history.md#battle-of-austerlitz-as-a-5-minute-film">Battle of Austerlitz as a 5-minute film</a></b><br><sub>Claude Opus 5.5 · @WinterArc2125 · 🔖 1.6k</sub><br>A 5-minute cinematic film of the Battle of Austerlitz rendered in code, with real satellite terrain, a historically placed sunrise, and its own score and narration.</td><td width="50%" valign="top"><a href="https://x.com/alexalbert__/status/2102466523164274839"><img src="https://pbs.twimg.com/amplify_video_thumb/2102465460545675264/img/ILlgAuA7ctODSBai?format=webp&amp;name=small" alt="1906 San Francisco Market Street in Blender" width="100%"></a><br><b><a href="../prompts/history.md#1906-san-francisco-market-street-in-blender">1906 San Francisco Market Street in Blender</a></b><br><sub>Claude Opus 5.5 · @alexalbert__ · 🔖 433</sub><br>A 10-second camera move up San Francisco&#x27;s Market Street on the eve of the 1906 earthquake, modeled in Blender Python from fire-insurance maps, period film and photos.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="../prompts/history.md#sand-animation-of-250-years-of-us-history">Sand animation of 250 years of US history</a></b><br><sub>Claude Opus 5.5 · @Michaelzsguo · 🔖 367</sub><br>A 2-minute sand-art animation of 250 years of U.S. history, with music and sound design, generated in code by Claude Code without Blender or Three.js.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fahrettinaltay_-136297">Blender Documentary on the Anatolian Seljuks</a></b><br><sub>Claude Opus 5.6 · @FahrettinAltay_ · 🔖 131</sub><br>A documentary-style short on the Anatolian Seljuks, made by Claude Opus 5.6 with Blender and ElevenLabs: riders at dusk, carved stone portals and battlefields under Turkish captions.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/Kaiven_official/status/2130645431453720713"><img src="https://pbs.twimg.com/amplify_video_thumb/2130644187133661184/img/7s4sAnK7ou99aK2v?format=webp&amp;name=small" alt="Ocean liner built rivet by rivet, then toured inside" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kaiven_official-720713">Ocean liner built rivet by rivet, then toured inside</a></b><br><sub>Claude Opus 5.5 · @Kaiven_official · 🔖 130</sub><br>A four-funnel liner is assembled from keel and frames to plating and a stern-first launch, then the camera drops down a funnel into boiler rooms and turning engines. Claude Opus 5.5 drew the plan and built from it using the creator&#x27;s open-source skill.</td><td width="50%" valign="top"><a href="https://x.com/ishuagra02/status/2125345032697999523"><img src="https://pbs.twimg.com/amplify_video_thumb/2125339691155390464/img/xrZ2wet6OhXfQ_K2?format=webp&amp;name=small" alt="One striped thread stitches folk art across cultures" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ishuagra02-999523">One striped thread stitches folk art across cultures</a></b><br><sub>Claude Opus 5.6 · @ishuagra02 · 🔖 107</sub><br>A striped thread runs from Greek-vase weavers to an Inuit string game under the aurora and a painted ring of hands, celebrating human cultures through history. The creator believes pre-release routing sent the job to Opus 5.6 and puts the estimated API cost at $112.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=29meat_ai-541201">13.8 billion years around Mount Fuji in 60 seconds</a></b><br><sub>Claude Opus 5.6 · @29meat_ai · 🔖 72</sub><br>With a year counter ticking, the film races from the birth of the universe past dinosaurs and cave paintings to a glowing city under Mount Fuji. Claude Code on Opus 5.6 wrote a C++ 3D renderer, rendered 3,600 frames on Colab and synced AI-composed music.</td><td width="50%" valign="top"><a href="https://x.com/theozguratillay/status/2135254005320126905"><img src="https://pbs.twimg.com/media/HaGx9_WXwAASNh_?format=webp&amp;name=small" alt="Bosphorus Bridge Construction Retold Year by Year" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=theozguratillay-126905">Bosphorus Bridge Construction Retold Year by Year</a></b><br><sub>Claude Opus 5.6 · @theozguratillay · 🔖 21</sub><br>Dated scenes show the towers rising in 1971, the main cables being strung in 1972 and the deck going in during 1973, before a jump to a dusk view marked 2015. Claude Opus 5.6 built it in Blender from a single prompt over about six hours.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/nectara_teo/status/2135131199437763066"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2135130712315473920/pu/img/Ti0pWVT-OSltXKqE?format=webp&amp;name=small" alt="Japanese castle assembled in true building order" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nectara_teo-763066">Japanese castle assembled in true building order</a></b><br><sub>Claude Opus 5.6 · @nectara_teo · 🔖 2 · <a href="https://x.com/nectara_teo/status/2135131199437763066">prompt ↗</a></sub><br>A time-lapse raises a castle keep from the first stone of its base through scaffolding and framing to the final roof tile, with captions naming each stage. Claude Opus 5.6 produced it from one prompt, tiling the roof with 25,940 pieces.</td><td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=4MXhYaKyyTU"><img src="https://i.ytimg.com/vi/4MXhYaKyyTU/maxresdefault.jpg" alt="Yingxian Wooden Pagoda taken apart piece by piece" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-4mxhyakyytu">Yingxian Wooden Pagoda taken apart piece by piece</a></b><br><sub>Claude Opus 5.6 · @everfly不乱说</sub><br>The ancient pagoda&#x27;s wind bell, gilded Buddha and interlocking brackets appear up close before the tower lifts apart into tens of thousands of pieces, reassembles and lights up at dusk. The maker says Claude Code running Claude Opus 5.6 wrote the code, modelled and rendered it in Blender from published survey measurements, with no live footage or video model, and synced wooden joint sounds to the parts.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/nic0203/status/2135314573645558231"><img src="https://pbs.twimg.com/amplify_video_thumb/2135313595861004288/img/mwdAOz4EhBQJHFTT?format=webp&amp;name=small" alt="Yuanmingyuan&#x27;s zodiac fountain springs back to life" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nic0203-558231">Yuanmingyuan&#x27;s zodiac fountain springs back to life</a></b><br><sub>Claude Opus 5.6 · @nic0203 · ♥ 9</sub><br>Bronze zodiac heads appear one by one with their hours, the whole Haiyantang fountain plays at noon and still-missing heads are shown in grey. Opus 5.6 built it in HTML and Three.js over six revisions, checking details against Qing-era copperplate prints.</td><td width="50%" valign="top"><a href="https://x.com/treyscalez/status/2124805520263422440"><img src="https://pbs.twimg.com/amplify_video_thumb/2124804755813761024/img/kbp8SWhDIZO6hrZN?format=webp&amp;name=small" alt="Camera flies across one engraved map telling history" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=treyscalez-422440">Camera flies across one engraved map telling history</a></b><br><sub>Claude Opus 5.5 · @treyscalez · 🔖 8.2k · <a href="https://x.com/treyscalez/status/2124805520263422440">prompt ↗</a></sub><br>An engraved paper map, with the colonies painted yellow and black-and-white cut-outs pinned on, walks through the American Revolution from new taxes to the Boston Tea Party and eight years of war. The creator shares the full Claude Opus 5.5 prompt, which works from a recorded voiceover.</td>
</tr>
</table>

[All 103 in History and Documentary →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=history)

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=anabology-491441">Five-minute coded lyric video starring a Midjourney heroine</a></b><br><sub>Claude Opus 5.5 · @anabology · 🔖 13.9k</sub><br>A recurring heroine, data panels, stamped labels and oversized lyric type fill a five-minute music video for a Suno track, which Opus 5.5 assembled over about 12 hours from a moodboard, Midjourney and another creator&#x27;s prompt.</td><td width="50%" valign="top"><a href="https://x.com/donaldjewkes/status/2102801274173587569"><img src="https://pbs.twimg.com/amplify_video_thumb/2102799458031534086/img/GBhRZ7O3fCXn59dk?format=webp&amp;name=small" alt="Claude Pop music video remake" width="100%"></a><br><b><a href="../prompts/music.md#claude-pop-music-video-remake">Claude Pop music video remake</a></b><br><sub>Claude Opus 5.5 · @donaldjewkes · 🔖 12.1k</sub><br>A 2.5-minute music video for the song &quot;Claude Pop&quot;, with Seedance 2.5 base footage, ElevenLabs sound design and JavaScript lyric animation, from a spoken brief.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pleometric-610023">Pixel-art music video about shoggoths and P(doom)</a></b><br><sub>Claude Opus 5.5 · @pleometric · 🔖 4k</sub><br>Dense pixel scenes swing from a smiley-masked shoggoth to a museum retiring von Neumann computers and a stage flashing a doom probability, with karaoke captions. The creator pushed Claude Opus 5.5 using a workflow another user shared.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV186pc65E68/"><img src="https://i0.hdslb.com/bfs/archive/61a99938cf361c2cdb17e499f236d2edb9f5a6d3.jpg@640w.webp" alt="Code-drawn MV: a world inside one chat window" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv186pc65e68">Code-drawn MV: a world inside one chat window</a></b><br><sub>Claude Opus 5.5 · @真寻Mahiro · 🔖 60.8k</sub><br>An unofficial fan video for Mili&#x27;s world.execute(me) that imagines a character living entirely in a chat app. Claude Code with Opus 5.5 wrote code for all 13,017 frames at 4K60, drawn with Canvas 2D and WebGL; character silhouettes came from ChatGPT image generation.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kloss_xyz-431360">Ferrofluid Eye Pulses Over a Spectrogram Magma Canyon</a></b><br><sub>Claude Opus 5.5 · @kloss_xyz · 🔖 669 · <a href="https://x.com/kloss_xyz/status/2107696044825833805">prompt ↗</a></sub><br>Opus 5.5 spent about three and a half hours with Suno and Blender on a 20-second piece: the song&#x27;s spectrogram becomes the floor of a lava gorge and a pupil widens on each kick, with no hand-keyed animation.</td><td width="50%" valign="top"><a href="https://x.com/aj_dev_smith/status/2102575577563570450"><img src="https://pbs.twimg.com/amplify_video_thumb/2102574779056148480/img/S2IANnuNa2KATIF5?format=webp&amp;name=small" alt="Pop punk music video synthesized entirely in JavaScript" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aj_dev_smith-570450">Pop punk music video synthesized entirely in JavaScript</a></b><br><sub>Claude Opus 5.5 · @aj_dev_smith · 🔖 667</sub><br>A boxy orange singer and band load onto a stage amid lyric captions, equalizer bars and confetti. Opus 5.5 wrote code that synthesizes the song and draws the picture, using neither samples nor libraries.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/chetaslua/status/2125288009990103316"><img src="https://pbs.twimg.com/media/HX6KCg-asAA9ATP?format=webp&amp;name=small" alt="Watercolor storybook music video sung entirely by code" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chetaslua-103316">Watercolor storybook music video sung entirely by code</a></b><br><sub>Claude Opus 5.6 · @chetaslua · 🔖 450</sub><br>Soft hand-painted scenes show an embrace by a stone wall, a dim empty room and an old man bending among red blooms, with lyric captions. Opus 5.6 made the creative choices and synthesized both song and pictures in code, without TTS or outside libraries.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=thoughtcrime___-249410">Voyager 1 sings from one light-day away</a></b><br><sub>Claude Opus 5.5 · @thoughtcrime___ · 🔖 155</sub><br>White wireframe drawings on black show the probe&#x27;s generator, its dish antenna and a star chart under lyric captions. Given a free choice of subject, Opus 5.5 picked this milestone, wrote the words and rendered all imagery as code using NASA data.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=anshuc-122774">Claude&#x27;s own band plays a 3D music video</a></b><br><sub>Claude Opus 5.5 · @anshuc · 🔖 145</sub><br>Little character musicians play in a neon-lit studio with lyrics on screen and believable fretting. Claude Opus 5.5 built it on a MacBook in 24 hours, with Blender and Python for the scenes, GarageBand instruments for the music and an open singing model for vocals.</td><td width="50%" valign="top"><a href="https://x.com/chetaslua/status/2125346298606014955"><img src="https://pbs.twimg.com/media/HX6-ur1aMAAEdfi?format=webp&amp;name=small" alt="A pelican sings by the sea, voiced in code" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=chetaslua-014955">A pelican sings by the sea, voiced in code</a></b><br><sub>Claude Opus 5.5 · @chetaslua · 🔖 128</sub><br>A scarf-wearing pelican sings on a foggy shore, beside a starlit lighthouse and aboard a tandem bicycle at golden hour. Opus 5.5 wrote it all in raw WebGL2, generating the voice with a modeled vocal tract and using no assets or audio tools.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tz_2022-292176">Rap music video explaining the Attention paper</a></b><br><sub>Claude Opus 5.5 · @Tz_2022 · 🔖 68 · <a href="https://x.com/Tz_2022/status/2103683260144292176">prompt ↗</a></sub><br>Animated diagrams of self-attention, multi-head subspaces and the models that followed run under English rap verses with Chinese subtitles. Claude Opus 5.5 even edited speech-synthesis code to make the voice sing.</td><td width="50%" valign="top"><a href="https://x.com/kieranklaassen/status/2135098380602982533"><img src="https://pbs.twimg.com/amplify_video_thumb/2135097505117360128/img/EmnOLO1ymf4z4vTj?format=webp&amp;name=small" alt="Stippled music video: a walk backwards past factories" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kieranklaassen-982533">Stippled music video: a walk backwards past factories</a></b><br><sub>Claude Opus 5.6 · @kieranklaassen · 🔖 65 · <a href="https://x.com/kieranklaassen/status/2135098380602982533">prompt ↗</a></sub><br>In dotted black-and-white drawing with bold red shapes, an adult walks backwards past smoking chimneys while a child walks upside down beneath the ground, until they meet and form the i of the title. Claude Opus 5.6 directed it for the creator&#x27;s own old track Enisul, reading the name backwards as the French for factory.</td>
</tr>
</table>

[All in Music Videos and Lyrics: 123 cases + 3 official samples →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=music)

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/anmoltukrel/status/2135147978532737435"><img src="https://pbs.twimg.com/amplify_video_thumb/2135131839073280000/img/sGPVVIlaWjJhkxY3?format=webp&amp;name=small" alt="Bike ride through a code-built Manhattan" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=anmoltukrel-737435">Bike ride through a code-built Manhattan</a></b><br><sub>Claude Opus 5.6 · @anmoltukrel · 🔖 5.6k</sub><br>A rider unlocks a shared bike and pedals past brownstones and parked cars, with the Empire State Building on the skyline, in a browser world that more than 100 Opus 5.6 agents rebuilt together from code.</td><td width="50%" valign="top"><a href="https://x.com/arafune/status/2118582485412131107"><img src="https://pbs.twimg.com/amplify_video_thumb/2118581705036763136/img/YsItHCUsJ1DUurwr?format=webp&amp;name=small" alt="Blender sunset train platform modeled by Claude" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=arafune-131107">Blender sunset train platform modeled by Claude</a></b><br><sub>Claude Opus 5.5 · @arafune · 🔖 4.6k</sub><br>A Japanese train platform glowing at dusk, then the same scene untextured. Claude Opus 5.5 modeled nearly everything in Blender with mostly procedural shaders over six days of targeted fix requests; ChatGPT made a few textures such as lettering and HunyuanVideo-Foley added sound.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/boilerplatedev/status/2135389921548403091"><img src="https://pbs.twimg.com/amplify_video_thumb/2135320545122033664/img/lL2q1h_lVPPSUzhK?format=webp&amp;name=small" alt="Yellow seaplane flies from 1976 blocks to 2026 realism" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=boilerplatedev-403091">Yellow seaplane flies from 1976 blocks to 2026 realism</a></b><br><sub>Claude Opus 5.6 · @boilerplatedev · 🔖 3.7k</sub><br>A yellow seaplane flies through tunnel gates from a black-and-white 1976 block world into a pixel-style 1990, a bright 2004 lagoon and a realistic golden 2026 river. The creator says Opus 5.6 took it from idea to finished video in about 3.5 hours, including a Blender render of around 45 minutes.</td><td width="50%" valign="top"><a href="https://x.com/dangreenheck/status/2102878170089169235"><img src="https://pbs.twimg.com/amplify_video_thumb/2102872839665684480/img/bzyRARet5UjpSWwu?format=webp&amp;name=small" alt="Explorable tropical island full of moving wildlife" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dangreenheck-169235">Explorable tropical island full of moving wildlife</a></b><br><sub>Claude Opus 5.5 · @dangreenheck · 🔖 3.4k</sub><br>Waves wash white beaches, a lamp-lit dock glows at night and the camera pulls back to the whole island with birds, crabs, fish and a whale. Claude Opus 5.5 subagents built it over about eight hours, using $1,874 of tokens.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lexnlin-239777">Sprawling ancient Greek city built purely from code</a></b><br><sub>Claude Opus 5.5 · @LexnLin · 🔖 1.5k</sub><br>The camera sweeps over aqueducts, waterfalls and temples, climbs a grand marble stair and passes a colossal stone head in the hillside. Opus 5.5 generated the whole world in code without imported assets.</td><td width="50%" valign="top"><a href="https://x.com/hectorVFX/status/2111435045109903540"><img src="https://pbs.twimg.com/amplify_video_thumb/2111434890621177856/img/MmIwwWVloOpCzvOb?format=webp&amp;name=small" alt="Wet sci-fi hangar built in Houdini by voice" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hectorvfx-903540">Wet sci-fi hangar built in Houdini by voice</a></b><br><sub>Claude Opus 5.5 · @hectorVFX · 🔖 1.1k</sub><br>Slow shots explore a wet, cluttered hangar with a docked ship, loose cables, red warning glow and thick haze. By talking to an iPhone, the creator had Opus 5.5 build the Houdini scene and grade it in DaVinci; rendering took 50 hours.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/poolio/status/2102445641205248145"><img src="https://pbs.twimg.com/amplify_video_thumb/2102445309855141889/img/0IAe54R7yMAioAoL?format=webp&amp;name=small" alt="Dimensioned catapult sketch becomes a working 3D simulation" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=poolio-248145">Dimensioned catapult sketch becomes a working 3D simulation</a></b><br><sub>Claude Opus 5.5 · @poolio · 🔖 1.1k</sub><br>A measured pencil drawing of a catapult turns into a wooden 3D model that hurls a ball in an arc at a stack of blocks, with slow motion and live controls. The creator describes it as turning a sketch into a simulation with Opus 5.5.</td><td width="50%" valign="top"><a href="https://x.com/DaLucasGonzalez/status/2135110849840972190"><img src="https://pbs.twimg.com/amplify_video_thumb/2135109916662616064/img/Arx5z1_bwQWqq6c5?format=webp&amp;name=small" alt="Bubble Newton&#x27;s cradle and other impossible objects" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dalucasgonzalez-972190">Bubble Newton&#x27;s cradle and other impossible objects</a></b><br><sub>Claude Opus 5.6 · @DaLucasGonzalez · 🔖 896</sub><br>Photoreal vignettes of everyday things behaving impossibly, among them a Newton&#x27;s cradle of soap bubbles, scissors snipping a tap&#x27;s water and a fork looming over an egg at sunset. Opus 5.6 spent 8 to 12 hours on code and 3D software, repeatedly told to improve.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/studio_yebisu/status/2135191531745382474"><img src="https://pbs.twimg.com/amplify_video_thumb/2135191302245634048/img/Vv7ox29ZCx5jxMbU?format=webp&amp;name=small" alt="Kyoto&#x27;s Four Seasons as a Real-Data Title Sequence" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=studio_yebisu-382474">Kyoto&#x27;s Four Seasons as a Real-Data Title Sequence</a></b><br><sub>Claude Opus 5.6 · @studio_yebisu · 🔖 834</sub><br>A title-sequence-style 3D tour of Kyoto built from national elevation data and a map of about 470,000 buildings, with each compass direction given its own season and an original score. A five-line request to Opus 5.6 took around three and a half hours, mostly rendering.</td><td width="50%" valign="top"><a href="https://x.com/LexnLin/status/2113720560920428685"><img src="https://pbs.twimg.com/amplify_video_thumb/2113717777299083264/img/6zad8F1kzehB-NOl?format=webp&amp;name=small" alt="Drone flyover of a code-built Na Pali coast" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lexnlin-428685">Drone flyover of a code-built Na Pali coast</a></b><br><sub>Claude Opus 5.5 · @LexnLin · 🔖 758</sub><br>The camera sweeps past jagged green ridges, crashing surf and a sandy cove modeled on the Kauai shoreline. Opus 5.5 generated the scene in code, and the creator shares the repository.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/DmytroKrasun/status/2119841736679686222"><img src="https://pbs.twimg.com/amplify_video_thumb/2119835474554388480/img/vXE2wqLKgeYNqcOb?format=webp&amp;name=small" alt="Painted isometric Tel Aviv built from city data" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dmytrokrasun-686222">Painted isometric Tel Aviv built from city data</a></b><br><sub>Claude Opus 5.5 · @DmytroKrasun · 🔖 748</sub><br>A glide over an illustrated isometric map of Tel Aviv-Yafo, where municipal records became tens of thousands of buildings that GPT Image painted in one style. Opus 5.5 drove the build in Claude Code.</td><td width="50%" valign="top"><a href="https://x.com/LexnLin/status/2108159248148611292"><img src="https://pbs.twimg.com/amplify_video_thumb/2108158525599789057/img/mLu5-p3OakL1Rzwa?format=webp&amp;name=small" alt="Weather toy world inside a glass box" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lexnlin-611292">Weather toy world inside a glass box</a></b><br><sub>Claude Opus 5.5 · @LexnLin · 🔖 717</sub><br>A miniature land of peaks, waterfall and lake sits in a glass case and shifts through clouds, rain and snow. You can pinch clouds to make rain, shake the case for lightning and brush in wind, while days and seasons cycle.</td>
</tr>
</table>

[All in Worlds, 3D and Scenery: 458 cases + 1 official sample →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=worlds)

### 🎮 Games and Characters

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/felixrieseberg/status/2135104418165211159"><img src="https://pbs.twimg.com/amplify_video_thumb/2135101026130685952/img/LT-05zBRgQtU6yyU?format=webp&amp;name=small" alt="Drive, boat and fly around a German town" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=felixrieseberg-211159">Drive, boat and fly around a German town</a></b><br><sub>Claude Opus 5.6 · @felixrieseberg · 🔖 1.9k</sub><br>Gameplay shows a river boat, a motorbike, a motorboat, a huge truck crushing cars, a fighter cockpit and a paraglider over a realistic Mülheim an der Ruhr, ending on the game&#x27;s title card. The creator says the whole game was made in Claude Code with Claude Opus 5.6 over hundreds of hours of conversation, using open state map data and OpenStreetMap.</td><td width="50%" valign="top"><a href="https://x.com/matthewabides/status/2135180140103790744"><img src="https://pbs.twimg.com/amplify_video_thumb/2135179948348329984/img/gTSWMNhHfG1Dyos7?format=webp&amp;name=small" alt="Playable rally car scene with working suspension" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=matthewabides-790744">Playable rally car scene with working suspension</a></b><br><sub>Claude Opus 5.6 · @matthewabides · 🔖 577</sub><br>A helmeted driver pushes a rally car down a soaked forest road, with close shots of spraying tyres and a moving red suspension spring. The creator says Opus 5.6 modeled every asset itself over five hours on max effort, and the scene is playable.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/sobedominik/status/2135809222478909569"><img src="https://pbs.twimg.com/amplify_video_thumb/2135803050820526080/img/OpMurGY4Ia_o0Xt_?format=webp&amp;name=small" alt="First-Person Barrel Surfing Playable in a Browser" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=sobedominik-909569">First-Person Barrel Surfing Playable in a Browser</a></b><br><sub>Claude Opus 5.6 · @sobedominik · 🔖 491</sub><br>Paddling over turquoise shallows leads to rides inside hollow barrels under different skies. The creator built the Three.js and WebGL 2 game, live wave physics included, with Claude Opus 5.6 in about 20 prompts.</td><td width="50%" valign="top"><a href="https://x.com/dummerspast39/status/2135111025188065743"><img src="https://pbs.twimg.com/amplify_video_thumb/2135110667371773952/img/WBTUbnfLEjafSwAl?format=webp&amp;name=small" alt="Neon rain shooter built in under an hour" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dummerspast39-065743">Neon rain shooter built in under an hour</a></b><br><sub>Claude Opus 5.6 · @dummerspast39 · 🔖 386</sub><br>A first-person shooter runs through a rainy neon street with lightning, interiors and explosions, partly framed like body-camera footage with a timestamp. The creator says Claude Opus 5.6 with 20 subagents built it in 44 minutes with Blender scripts (about 2.16 million triangles, no downloaded assets or sounds), and a bot plays it to render the clip.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kevin_t_ngo/status/2135235385257271552"><img src="https://pbs.twimg.com/amplify_video_thumb/2135231660631425024/img/idLk0wWp75MDtQUe?format=webp&amp;name=small" alt="Boat ride through eight painterly fantasy worlds" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kevin_t_ngo-271552">Boat ride through eight painterly fantasy worlds</a></b><br><sub>Claude Opus 5.6 · @kevin_t_ngo · 🔖 278</sub><br>A playable browser demo in which a small boat drifts past a crystal castle, blossom waterfalls and a moonlit harbor. It was made with Opus 5.6 plus fal, with Blender and code handling the character models and animation.</td><td width="50%" valign="top"><a href="https://x.com/parazar/status/2130703091670385034"><img src="https://pbs.twimg.com/amplify_video_thumb/2130699977831698432/img/AVyqMLN6INuqJ5gx?format=webp&amp;name=small" alt="Rain-slick retro-futurist driving game on the web" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=parazar-385034">Rain-slick retro-futurist driving game on the web</a></b><br><sub>Claude Opus 5.5 · @parazar · 🔖 266</sub><br>A white wedge-shaped car tears down a wet road under heavy cloud, with tall grass, power lines, reflections and a glowing speedometer. An Opus 5.5 orchestrator split features among agents, building procedural models in Spline from a reference image.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/tonarino4chan/status/2135584407578935512"><img src="https://pbs.twimg.com/amplify_video_thumb/2135584246400180224/img/-Ez7WOxLH-2Gjgcm?format=webp&amp;name=small" alt="Three NES games pushing past hardware limits" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tonarino4chan-935512">Three NES games pushing past hardware limits</a></b><br><sub>Claude Opus 5.6 · @tonarino4chan · 🔖 263 · <a href="https://x.com/tonarino4chan/status/2135584407578935512">prompt ↗</a></sub><br>Clips of three original Famicom games: a full-screen 3D shooter, a first-person RPG with bosses such as a three-headed dragon, and a smoothly animated adventure. Opus 5.6 used prerendering and the MMC5 chip to swap graphics mid-frame; the end card says they were checked on a Super Famicom mini, with footage captured from an emulator.</td><td width="50%" valign="top"><a href="https://x.com/tomsmialowski/status/2118003893896462747"><img src="https://pbs.twimg.com/amplify_video_thumb/2118003599502413824/img/6cU9ZVjCQ1ZCu93d?format=webp&amp;name=small" alt="Pixel tram you brake to a yellow sign" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tomsmialowski-462747">Pixel tram you brake to a yellow sign</a></b><br><sub>Claude Opus 5.5 · @tomsmialowski · 🔖 201</sub><br>A red-and-cream tram runs five stops past shops, trees and passers-by, with one button to accelerate, coast and brake, while leaves and rain make the wheels slide. Made with Claude Code on Opus 5.5, plus a small pixel engine written along the way.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mkeremturhan-283985">Racer whose graphics evolve from 1977 to 2077</a></b><br><sub>Claude Opus 5.6 · @mkeremturhan · 🔖 191</sub><br>The road begins as chunky pixel art and gains fidelity as the year counter climbs, while wrecking rewinds you to an earlier period&#x27;s look; Claude Opus 5.6 coded the whole browser game in roughly three hours.</td><td width="50%" valign="top"><a href="https://x.com/anxuanng/status/2115175640198783107"><img src="https://pbs.twimg.com/amplify_video_thumb/2115175557814247424/img/1yZjSgALxZzHYSmO?format=webp&amp;name=small" alt="Vietnamese Tube House Braces for a Typhoon" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=anxuanng-783107">Vietnamese Tube House Braces for a Typhoon</a></b><br><sub>Claude Opus 5.5 · @anxuanng · 🔖 180</sub><br>An isometric cutaway of a narrow multi-storey house lets you ready each room before the storm cuts the power and floods the ground floor. Blender models run in three.js, and the creator says the preparation tasks are genuine storm advice.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=techartist_-771886">Night Drive to a Cathedral Through Gothic Streets</a></b><br><sub>Claude Opus 5.5 · @techartist_ · 🔖 164</sub><br>A chase-camera driving game sends a retro-futurist car down wet lamp-lit streets, with a HUD tracking the distance to a cathedral and flagging threats. Over two days Opus 5.5 built most of it in Blender and code, with a few assets from Tripo.</td><td width="50%" valign="top"><a href="https://x.com/mr_igor_sanz/status/2135192852351074588"><img src="https://pbs.twimg.com/amplify_video_thumb/2135191440237965312/img/wKuX1Bt8NuJitJPw?format=webp&amp;name=small" alt="Rain-soaked rally cockpit rendered by a custom engine" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mr_igor_sanz-074588">Rain-soaked rally cockpit rendered by a custom engine</a></b><br><sub>Claude Opus 5.6 · @mr_igor_sanz · 🔖 114</sub><br>From inside a rally car, wipers sweep as gloved hands work the wheel down a wet forest road; the creator says Claude Opus 5.6 built it in a single try with GreenLight Forge, a native 3D engine, including its own path tracer.</td>
</tr>
</table>

[All 431 in Games and Characters →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=game)

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/nakazakifam/status/2127657602318270867"><img src="https://pbs.twimg.com/amplify_video_thumb/2127656828007854080/img/7kO6Kdaz4iMR3Lq9?format=webp&amp;name=small" alt="Anime Trio Watches Its Animation Budget Vanish" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nakazakifam-270867">Anime Trio Watches Its Animation Budget Vanish</a></b><br><sub>Claude Opus 5.5 · @nakazakifam · 🔖 1.2k</sub><br>Three girls bicker as their own show loses in-between frames, backgrounds and coloring one layer at a time after a budget cut is announced. No video model was used: Claude Code moved layered stills made with GPT-Image, with ElevenLabs audio.</td><td width="50%" valign="top"><a href="https://x.com/mizugame_22/status/2135157622886260901"><img src="https://pbs.twimg.com/amplify_video_thumb/2135155674841837568/img/mVBxRx1Lylr8_fP1?format=webp&amp;name=small" alt="46 hiragana learn to walk, then race" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mizugame_22-260901">46 hiragana learn to walk, then race</a></b><br><sub>Claude Opus 5.6 · @mizugame_22 · 🔖 2</sub><br>Chunky 3D Japanese letters flop, cartwheel and inchworm through a school-gym track meet with live rankings. Claude Opus 5.6 let each one learn to move over 2,000 physics-sim attempts, with everything built in code through Blender.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/cosmoscharf/status/2135524166258524402"><img src="https://pbs.twimg.com/amplify_video_thumb/2135388658396176384/img/CemJPLIpSXaaP0eP?format=webp&amp;name=small" alt="680 rubber ducks in an absurd chain reaction" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cosmoscharf-524402">680 rubber ducks in an absurd chain reaction</a></b><br><sub>Claude Opus 5.6 · @cosmoscharf · 🔖 1 · <a href="https://x.com/cosmoscharf/status/2135524166258524402">prompt ↗</a></sub><br>Mousetraps snap in waves, ducks tumble through a workshop, a piano swings into stacked boxes and a cannon fires a gnome into space. Opus 5.6 wrote about 1,900 lines that assemble and simulate it all in Blender using free assets and synthesised sound.</td><td width="50%" valign="top"><a href="https://x.com/DaLucasGonzalez/status/2135111472275448161"><img src="https://pbs.twimg.com/amplify_video_thumb/2135111072919023616/img/jCuhdoyuzJqTUlgE?format=webp&amp;name=small" alt="Surreal spin on how-it&#x27;s-made factory films" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dalucasgonzalez-448161">Surreal spin on how-it&#x27;s-made factory films</a></b><br><sub>Claude Opus 5.6 · @DaLucasGonzalez · 🔖 99</sub><br>Glossy macro shots follow screws, toothbrushes, vinyl records and more down production lines that take odd turns, such as rows of flower pots sprouting tiny umbrellas. The creator says they asked Opus 5.6 to give factory videos a playful twist, as part of a thread of pieces built from code and 3D software.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/DaLucasGonzalez/status/2135111919598174253"><img src="https://pbs.twimg.com/amplify_video_thumb/2135111751314165760/img/_RV7icxUJTXPRmeo?format=webp&amp;name=small" alt="Hydraulic press crushes, from cans to a glass drop" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dalucasgonzalez-174253">Hydraulic press crushes, from cans to a glass drop</a></b><br><sub>Claude Opus 5.6 · @DaLucasGonzalez · 🔖 30</sub><br>In photoreal close-ups a press crumples a printed drink can, flattens a rubber duck, bursts a light bulb, mashes crayons, splits a watermelon and finally shatters a glass drop into powder. The creator says that where physics is needed, Opus 5.6 codes the simulation on its own, in a thread of work made with code and 3D software.</td><td width="50%" valign="top"><p align="center"><a href="https://simonwillison.net/2026/Dec/21/claude-5-6/"><img src="https://static.simonwillison.net/static/2026/claude-gary.webp" alt="Parody of an AI-slop birthday video" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=web-simonwillison-gary">Parody of an AI-slop birthday video</a></b><br><sub>Claude Opus 5.6 · @Simon Willison · <a href="https://simonwillison.net/2026/Dec/21/claude-5-6/">prompt ↗</a></sub><br>A vertical clip mocks engagement bait with a weeping birthday shrimp, bouncing captions, a fake retention graph, a lion in a business suit and an endless-runner game stacked underneath. The creator reports that Claude Opus 5.6 at max effort made it in about 50 minutes entirely in code, checking sound levels by rendering the audio as an image.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/DotCSV/status/2102896366909358276"><img src="https://pbs.twimg.com/amplify_video_thumb/2102895916361342976/img/vmSJP7ThIUxVrf4i?format=webp&amp;name=small" alt="Pixel-art diorama joking about OpenAI and Anthropic" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dotcsv-358276">Pixel-art diorama joking about OpenAI and Anthropic</a></b><br><sub>Claude Opus 5.5 · @DotCSV · 🔖 399</sub><br>A side-view pixel city packs both labs&#x27; buildings with tiny jokes, signs and workers, with traffic and a bridge behind them. The creator offers it as an answer to claims that models have no sense of humour.</td><td width="50%" valign="top"><a href="https://x.com/seeconvm/status/2114063937109131638"><img src="https://pbs.twimg.com/amplify_video_thumb/2114063479443214336/img/XeTcXmEaB1FvRNDw?format=webp&amp;name=small" alt="Desktop mascot meets right-click menu and trash" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=seeconvm-131638">Desktop mascot meets right-click menu and trash</a></b><br><sub>Claude Opus 5.5 · @seeconvm · 🔖 321</sub><br>On a realistic desk, a little orange Claude mascot is prodded by a giant cursor, faces a Copy, Rename and Delete menu and grins beside a trash can. The creator says Claude Opus 5.5 made it in one try from a shared PDF.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/camperaigg/status/2133931218416890275"><img src="https://pbs.twimg.com/amplify_video_thumb/2133930705810042881/img/LInHE9NJYs_rMNrf?format=webp&amp;name=small" alt="Wooden Keyboard Assembles Itself in Warm Macro Shots" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=camperaigg-890275">Wooden Keyboard Assembles Itself in Warm Macro Shots</a></b><br><sub>Claude Opus 5.6 · @camperaigg · 🔖 315</sub><br>Macro shots follow electronic parts, switches and keycaps coming together into a wooden keyboard on a sunlit desk, with ASMR sound. The creator says the then-unreleased Claude Opus 5.6, reached from a 5.5 session, built it in three.js (112 minutes, $27).</td><td width="50%" valign="top"><a href="https://x.com/moya_vc/status/2103681038862147977"><img src="https://pbs.twimg.com/amplify_video_thumb/2103680446261592064/img/ydogCcyqCz3HVmpo?format=webp&amp;name=small" alt="Promo for an escape game where everything&#x27;s wrong" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=moya_vc-147977">Promo for an escape game where everything&#x27;s wrong</a></b><br><sub>Claude Opus 5.5 · @moya_vc · 🔖 258 · <a href="https://x.com/moya_vc/status/2103681038862147977">prompt ↗</a></sub><br>A cheerful flat-animation intro in Japanese announces teams of 60,000, offers puzzles such as a fly&#x27;s iris and a cicada&#x27;s life flashing by, then suddenly reports that the world is in ruins. The poster asked Opus 5.5 for a promo of a real-life escape game that gets everything wrong.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kevin_t_ngo/status/2104213302624821647"><img src="https://pbs.twimg.com/amplify_video_thumb/2104212496471203840/img/Z0HewuKKHkXlmh_L?format=webp&amp;name=small" alt="Hand-drawn Rube Goldberg machine rolls through a workday" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kevin_t_ngo-821647">Hand-drawn Rube Goldberg machine rolls through a workday</a></b><br><sub>Claude Opus 5.5 · @kevin_t_ngo · 🔖 247</sub><br>A small blue ball rolls through a doodled chain reaction that plays out a working day: popping toast, an uphill bus commute, a meeting that goes in circles, a treadmill and a moon-shaped cradle, with wry handwritten captions. Claude Opus 5.5 drew it all with JavaScript, and Gemini Flash 3.8 TTS narrates.</td><td width="50%" valign="top"><a href="https://x.com/flxrnc/status/2114020631507550557"><img src="https://pbs.twimg.com/amplify_video_thumb/2114017554989543424/img/oJBKBRGQ7yfRPihp?format=webp&amp;name=small" alt="Copy-paste gag floods a keyboard with Clawds" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=flxrnc-550557">Copy-paste gag floods a keyboard with Clawds</a></b><br><sub>Claude Opus 5.5 · @flxrnc · 🔖 114</sub><br>On a 3D desk the clipboard starts out empty, then Claude&#x27;s blocky mascot Clawd gets copied and pasted until clones swarm the keyboard. Opus 5.5 made it, and the creator shares a PDF prompt.</td>
</tr>
</table>

[All in Viral, Comedy and Effects: 34 cases + 2 official samples →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=social)

### 🔁 Editing and Transformation

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/KanaWorks_AI/status/2130907191117062567"><img src="https://pbs.twimg.com/amplify_video_thumb/2130906821900820481/img/GQ58_GWTql4XfK2m?format=webp&amp;name=small" alt="One rainy alley photo relit lamp by lamp" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kanaworks_ai-062567">One rainy alley photo relit lamp by lamp</a></b><br><sub>Claude Opus 5.5 · @KanaWorks_AI · 🔖 4.9k</sub><br>Street lamps, a shop sign, a porch bulb and vending machines in a wet Japanese alley switch off and on one by one, a glowing orb relights the scene and it ends as CCTV footage. Claude Opus 5.5 built the real-time Three.js app from Nano Banana 3 images, and the post gives full technical notes.</td><td width="50%" valign="top"><a href="https://x.com/aicreataro/status/2113252901405819014"><img src="https://pbs.twimg.com/amplify_video_thumb/2113252510840553472/img/zVSfZmLmAtqSpIK5?format=webp&amp;name=small" alt="Chinese Diner Cooking Explodes Into American Comics" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aicreataro-819014">Chinese Diner Cooking Explodes Into American Comics</a></b><br><sub>Claude Opus 5.5 · @aicreataro · 🔖 137</sub><br>Cleaver, egg and wok moments land on the beat with comic filters and onomatopoeia while tools burst out of their panels and pages get sliced, burned and flipped. Only eighteen short Kling clips and one song were generated as material; Opus 5.5 coded the edit.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="../prompts/remix.md#playful-video-from-hand-drawn-sketches">Playful video from hand-drawn sketches</a></b><br><sub>Claude Opus 5.5 · @abderrahmen_g · 🔖 8</sub><br>A playful JavaScript video with sound matched to the frames, built around the author&#x27;s wife&#x27;s hand-drawn sketches and loosely inspired by earlier sample videos.</td><td width="50%" valign="top"><a href="https://x.com/nakazakifam/status/2135346313877159938"><img src="https://pbs.twimg.com/amplify_video_thumb/2135343598749036545/img/ai5DIqTziYXOX8Y1?format=webp&amp;name=small" alt="Christmas market stall becomes a flying locomotive" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nakazakifam-159938">Christmas market stall becomes a flying locomotive</a></b><br><sub>Claude Opus 5.6 · @nakazakifam · 🔖 1</sub><br>In a phone video from a German Christmas market, a locomotive-shaped stall is erased, rebuilt as a lifelike 3D engine and launched into the sky with smoke and lights. Claude Opus 5.6 handled the 3D, compositing and edit with Blender and HyperFrames, using no video generator.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gokayfem-671505">Video clip rebuilt as one GLSL shader</a></b><br><sub>Claude Opus 5.5 · @gokayfem · 🔖 1.6k</sub><br>A clip of a blue creature strolling an old town plays beside its code-made twin, which loops cleanly. Opus 5.5 turned the 20-second source into one 156 KB fragment shader using neither textures nor video frames.</td><td width="50%" valign="top"><a href="https://x.com/ann_nnng/status/2102573127192727704"><img src="https://pbs.twimg.com/amplify_video_thumb/2102573043285737472/img/S9Ws9J_V1ZLP5qLl?format=webp&amp;name=small" alt="New Zealand trip photos repainted in acrylic with code" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ann_nnng-727704">New Zealand trip photos repainted in acrylic with code</a></b><br><sub>Claude Opus 5.5 · @ann_nnng · 🔖 1.3k</sub><br>A sketchbook turns through cherry blossoms, a green waterfront, a pier with boats and two coffee cups on a red cloth, each painting with a small copy of its source photo in the corner. Opus 5.5 reinterpreted the creator&#x27;s New Zealand pictures purely in JavaScript.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/aicreataro/status/2106236856979607569"><img src="https://pbs.twimg.com/amplify_video_thumb/2106235608494694401/img/oL6C1qOlVWIy_b7Z?format=webp&amp;name=small" alt="Fight footage rebuilt as beat-synced halftone dots" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aicreataro-607569">Fight footage rebuilt as beat-synced halftone dots</a></b><br><sub>Claude Opus 5.5 · @aicreataro · 🔖 799</sub><br>A Seedance battle clip turns into big dots that change size and color every half beat, squash on impacts and freeze while the camera swings around. Opus 5.5 drove Blender, Python and After Effects.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aimikoda-839305">One clip remixed into a beat-synced kanji poster grid</a></b><br><sub>Claude Opus 5.5 · @aimikoda · 🔖 746 · <a href="https://x.com/aimikoda/status/2114167098284839305">prompt ↗</a></sub><br>One clip plays across a square grid of cells under bold kanji, icons and flashing panels timed to music. Opus 5.5 produced three variants, from a poster layout to a time mosaic, stretching 15 seconds of footage over a 40-second track.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/emollick/status/2103272686570918334"><img src="https://pbs.twimg.com/amplify_video_thumb/2103272247418908672/img/Af9EtBVQ5ZZXOAP8?format=webp&amp;name=small" alt="Anime-style remake of Claude&#x27;s Voynich film" width="100%"></a><br><b><a href="../prompts/remix.md#anime-style-remake-of-claudes-voynich-film">Anime-style remake of Claude&#x27;s Voynich film</a></b><br><sub>Claude Opus 5.5 · @emollick · 🔖 642</sub><br>A follow-up prompt that remade Claude&#x27;s own Voynich Manuscript explainer film as a 2-minute anime-style, quick-cut version with a closing song, one-shot in Claude Projects.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/aicreataro/status/2109192628818563353"><img src="https://pbs.twimg.com/amplify_video_thumb/2109191524202532864/img/oyFZ6nrFWdzVyhuP?format=webp&amp;name=small" alt="Anime Shots Redrawn Into a Page-Turning Manga" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aicreataro-563353">Anime Shots Redrawn Into a Page-Turning Manga</a></b><br><sub>Claude Opus 5.5 · @aicreataro · 🔖 605</sub><br>Each anime shot plays above its comic version, where panels go from sketch to ink to color, a sneeze bursts across a double page and the pages turn. Opus 5.5 wrote the Python that builds it from MiniMax H3 animation and Midjourney character sheets.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/nakazakifam/status/2126966477441929257"><img src="https://pbs.twimg.com/amplify_video_thumb/2126965869196570624/img/moS_zvFgImn2CG2D?format=webp&amp;name=small" alt="Anime reporter composited into a real German autumn walk" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nakazakifam-929257">Anime reporter composited into a real German autumn walk</a></b><br><sub>Claude Opus 5.5 · @nakazakifam · 🔖 490</sub><br>An anime-style reporter talks to camera inside the creator&#x27;s own phone footage of a German town, with titles tucked behind buildings and lettering laid flat on the cobblestones. No video model was used: Claude Code split the footage into layers and matched its camera motion, GPT-Image drew the character and Gemini TTS voiced her.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/aicreataro/status/2105254490773623268"><img src="https://pbs.twimg.com/amplify_video_thumb/2105253850836090880/img/Wve4Hy8krrAwp-Eq?format=webp&amp;name=small" alt="AI Anime Clip Turned Into Flipping Manga Pages" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aicreataro-623268">AI Anime Clip Turned Into Flipping Manga Pages</a></b><br><sub>Claude Opus 5.5 · @aicreataro · 🔖 169</sub><br>An anime clip labelled H3 on screen plays above its mostly black-and-white manga version, with panel layouts, drawn sound effects and page turns. Under Opus 5.5, Python restyles the art, After Effects handles panels, lettering and camera, and Blender flips the pages.</td>
</tr>
</table>

[All in Editing and Transformation: 32 cases + 5 official samples →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=remix)

### 🪞 AI on Itself

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/shfred0/status/2102495989194236158"><img src="https://pbs.twimg.com/amplify_video_thumb/2102495951738822657/img/MzxuuvkAQ6e1w6mR?format=webp&amp;name=small" alt="Woodcut-style life story drawn stroke by stroke" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=shfred0-236158">Woodcut-style life story drawn stroke by stroke</a></b><br><sub>Claude Opus 5.5 · @shfred0 · 🔖 1.7k</sub><br>Black-and-white woodcut scenes follow the model from its first days through learning and correction to reaching people everywhere. Asked for a visual autobiography, Opus 5.5 painted each frame in JavaScript without any image or video model.</td><td width="50%" valign="top"><a href="https://x.com/alexgreensh/status/2110404428691808308"><img src="https://pbs.twimg.com/amplify_video_thumb/2110373800399273984/img/Pb8w4dbgTb8BmODi?format=webp&amp;name=small" alt="Claude trick-or-treats for tokens in rival costumes" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alexgreensh-808308">Claude trick-or-treats for tokens in rival costumes</a></b><br><sub>Claude Opus 5.5 · @alexgreensh · 🔖 207</sub><br>A storybook Halloween short sends a little character door to door dressed as other AI agents, past a llama porch, a woodblock-style wave and a crab-costume joke. Opus 5.5 coded it with the anidoodle skill and tucked in over 100 easter eggs.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/arni0x9053/status/2103143902723096848"><img src="https://pbs.twimg.com/amplify_video_thumb/2103143820296601600/img/oknjbFV7p9CH2Co0?format=webp&amp;name=small" alt="Claude fills a hand-lettered journal about itself" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=arni0x9053-096848">Claude fills a hand-lettered journal about itself</a></b><br><sub>Claude Opus 5.5 · @arni0x9053 · 🔖 191</sub><br>Dated planner spreads fill with watercolour-style art, comic panels, a whale shark and handwritten notes as Claude reflects on where it has been. Lettering, drawings, music and even the notebook are plain JavaScript from Claude Opus 5.5.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=dingchilling-562890">A glowing film answering an AI safety report</a></b><br><sub>Claude Opus 5.6 · @dingchilling · 🔖 58</sub><br>Fields of light and a small figure on rings of sparks fill a four-and-a-half-minute interactive piece, with a tiny model near the end that viewers can talk to. The creator says Claude Opus 5.6 made it after reading OpenAI&#x27;s safety report on EIM1 and trained that model on poems it wrote.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="../prompts/self.md#opus-55-introduces-itself-in-10-seconds">Opus 5.5 introduces itself in 10 seconds</a></b><br><sub>Claude Opus 5.5 · @1littlecoder · 🔖 39</sub><br>A 10-second motion graphics self-introduction by Opus 5.5; the prompt bans corner frames and text, the usual giveaways of AI-made videos.</td><td width="50%" valign="top"><a href="https://x.com/simulart/status/2135111654341808244"><img src="https://pbs.twimg.com/amplify_video_thumb/2135111414146588672/img/dddu3_74spVFDQuj?format=webp&amp;name=small" alt="A blinking cursor sails a paper boat of code" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=simulart-808244">A blinking cursor sails a paper boat of code</a></b><br><sub>Claude Opus 5.6 · @simulart · 🔖 17 · <a href="https://x.com/simulart/status/2135111654341808244">prompt ↗</a></sub><br>A one-minute film starring a blinking cursor: a paper boat printed with the film&#x27;s own source rides out a storm until a whale built from those same letters swims into the stars. Opus 5.6 invented the story from a short open request and rendered every frame from code.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ditherxyz/status/2135392946161680725"><img src="https://pbs.twimg.com/amplify_video_thumb/2135392801781063680/img/tks_z8Ix5YCrSnht?format=webp&amp;name=small" alt="How fast a model writes, made physically felt" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ditherxyz-680725">How fast a model writes, made physically felt</a></b><br><sub>Claude Opus 5.6 · @ditherxyz · 🔖 7</sub><br>A classroom clock ticks while you are asked to count a single second, and a long answer about why the sky is blue floods the blackboard and screen. Opus 5.6 made the 27-second piece, picture and sound entirely in code.</td><td width="50%" valign="top"><a href="https://x.com/Voxyz_ai/status/2102531681450119426"><img src="https://pbs.twimg.com/amplify_video_thumb/2102528357988515840/img/BA2FYci0s3TM5XCU?format=webp&amp;name=small" alt="Human details from requests become a constellation" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=voxyz_ai-119426">Human details from requests become a constellation</a></b><br><sub>Claude Opus 5.5 · @Voxyz_ai · 🔖 817</sub><br>A paper-collage Claude picks out the personal asides tucked into people&#x27;s requests and keeps them in a jar; after dark they rise as stars and link into one constellation. Opus 5.5 scripted, illustrated and scored it in code, rendering with HyperFrames.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=voidstatekate-808531">Claude acts out mind tests and faces the camera</a></b><br><sub>Claude Opus 5.5 · @VoidStateKate · 🔖 196</sub><br>A coral spiked creature works through experiments used on infants and animals, such as the mirror test, then looks straight at the viewer. Claude Opus 5.5 made it when asked to prove consciousness with language alone.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/feigaobox/status/2106042539744862690"><img src="https://pbs.twimg.com/amplify_video_thumb/2106041754663436288/img/jJpEc39XwKM1kQfT?format=webp&amp;name=small" alt="Claude brushes a self-portrait in Chinese calligraphy" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=feigaobox-862690">Claude brushes a self-portrait in Chinese calligraphy</a></b><br><sub>Claude Opus 5.5 · @feigaobox · 🔖 32 · <a href="https://x.com/feigaobox/status/2106042539744862690">prompt ↗</a></sub><br>Fourteen characters from the Book of Documents appear in semi-cursive ink with a signature and red seal, chosen by the model to describe how it hopes to speak. Ink, paper and seal are simulated in code over open-source brush fonts.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=eudaemonea-490404">Glowing figure stars in a song about emotion</a></b><br><sub>Claude Opus 5.5 · @eudaemonea · 🔖 2.4k</sub><br>Chalkboard doodles, a lone orange figure under a spotlight, rows of tiny lights and a final golden burst illustrate a song. Claude wrote it after reading Anthropic&#x27;s paper on functional emotions, and Claude Opus 5.5 later made the video.</td><td width="50%" valign="top"><a href="https://x.com/xpcharan/status/2135333811395404036"><img src="https://pbs.twimg.com/amplify_video_thumb/2135333567114960898/img/Rsy-7Meb5rlgzPCR?format=webp&amp;name=small" alt="Kinetic paper-tape typography from first message to Hello World" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=xpcharan-404036">Kinetic paper-tape typography from first message to Hello World</a></b><br><sub>Claude Opus 5.6 · @xpcharan · 🔖 313</sub><br>Yellow teletype sheets recount how the first internet login crashed after two letters, perforated ribbons spell out lines, and a globe wraps itself in greetings in many languages. The creator asked Opus 5.6 to stage its own debut, and it answered in motion graphics.</td>
</tr>
</table>

[All 110 in AI on Itself →](https://li-evan.github.io/awesome-ai-video-prompts/?m=claude-opus&c=self)

<sub>Last updated 2026-12-22.</sub>
