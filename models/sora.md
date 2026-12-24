# Sora

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/sora.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=sora)

> OpenAI closed the Sora app and website on 26 April 2026 and shut down the API on 24 September 2026, with no replacement.

| | |
|---|---|
| **Latest** | 2 |
| **Released** | 2025-09-30 |
| **Status** | Retired |
| **By** | OpenAI |
| **Where to use** | Shut down |
| **Pricing** | Not sold |
| **Clip length** | — |
| **Resolution** | — |
| **Sound** | — |
| **Inputs** | Text only, Image to video, Video editing |

Old creations can be exported at sora.chatgpt.com/sunset before OpenAI deletes them. The Sora 2 prompting guide is still a useful template for other models.

[Official guide ↗](https://developers.openai.com/cookbook/examples/sora/sora2_prompting_guide) · [Sora ↗](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Documentary interview with one spoken line

One sentence is enough: the era-and-genre words pick the lens and grade, and the quoted line is what gets spoken.

```text
In a 90s documentary-style interview, an old Swedish man sits in a study and says, "I still remember when I was young."
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### Dawn commuter platform with a full production brief

A crew-style brief for 4 seconds: lenses, grade, lighting, wardrobe, sound and a two-shot timeline.

```text
Format & Look
Duration 4s; 180° shutter; digital capture emulating 65 mm photochemical contrast; fine grain; subtle halation on speculars; no gate weave.

Lenses & Filtration
32 mm / 50 mm spherical primes; Black Pro-Mist 1/4; slight CPL rotation to manage glass reflections on train windows.

Grade / Palette
Highlights: clean morning sunlight with amber lift.
Mids: balanced neutrals with slight teal cast in shadows.
Blacks: soft, neutral with mild lift for haze retention.

Lighting & Atmosphere
Natural sunlight from camera left, low angle (07:30 AM).
Bounce: 4×4 ultrabounce silver from trackside.
Negative fill from opposite wall.
Practical: sodium platform lights on dim fade.
Atmos: gentle mist; train exhaust drift through light beam.

Location & Framing
Urban commuter platform, dawn.
Foreground: yellow safety line, coffee cup on bench.
Midground: waiting passengers silhouetted in haze.
Background: arriving train braking to a stop.
Avoid signage or corporate branding.

Wardrobe / Props / Extras
Main subject: mid-30s traveler, navy coat, backpack slung on one shoulder, holding phone loosely at side.
Extras: commuters in muted tones; one cyclist pushing bike.
Props: paper coffee cup, rolling luggage, LED departure board (generic destinations).

Sound
Diegetic only: faint rail screech, train brakes hiss, distant announcement muffled (-20 LUFS), low ambient hum.
Footsteps and paper rustle; no score or added foley.

Optimized Shot List (2 shots / 4 s total)

0.00–2.40 — “Arrival Drift” (32 mm, shoulder-mounted slow dolly left)
Camera slides past platform signage edge; shallow focus reveals traveler mid-frame looking down tracks. Morning light blooms across lens; train headlights flare softly through mist. Purpose: establish setting and tone, hint anticipation.

2.40–4.00 — “Turn and Pause” (50 mm, slow arc in)
Cut to tighter over-shoulder arc as train halts; traveler turns slightly toward camera, catching sunlight rim across cheek and phone screen reflection. Eyes flick up toward something unseen. Purpose: create human focal moment with minimal motion.

Camera Notes (Why It Reads)
Keep eyeline low and close to lens axis for intimacy.
Allow micro flares from train glass as aesthetic texture.
Preserve subtle handheld imperfection for realism.
Do not break silhouette clarity with overexposed flare; retain skin highlight roll-off.

Finishing
Fine-grain overlay with mild chroma noise for realism; restrained halation on practicals; warm-cool LUT for morning split tone.
Mix: prioritize train and ambient detail over footstep transients.
Poster frame: traveler mid-turn, golden rim light, arriving train soft-focus in background haze.
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### Four steps to the window, then the curtain

Write motion as countable beats with a time cue instead of 'walks across the room'.

```text
Actor takes four steps to the window, pauses, and pulls the curtain in the final second.
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### Image to video: turn, smile and walk out

With an input image as the first frame, the prompt only says what happens next.

```text
She turns around and smiles, then slowly walks out of the frame.
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### A chubby monster climbs out of the fridge

Two short sentences add a new character to a still image in cause-then-effect order.

```text
The fridge door opens. A cute, chubby purple monster comes out of it.
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### Interrogation room with labelled dialogue

Describe the room in prose, then list lines under 'Dialogue:' with speaker names so each voice lands on the right face.

```text
A cramped, windowless room with walls the color of old ash. A single bare bulb dangles from the ceiling, its light pooling onto the scarred metal table at the center. Two chairs face each other across it. On one side sits the Detective, trench coat draped across the back of his chair, eyes sharp and unblinking. Across from him, the Suspect slouches, cigarette smoke curling lazily toward the ceiling. The silence presses in, broken only by the faint hum of the overhead light.

Dialogue:
- Detective: "You’re lying. I can hear it in your silence."
- Suspect: "Or maybe I’m just tired of talking."
- Detective: "Either way, you’ll talk before the night’s over."
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### Video edit: recolor one character

For video edits, name exactly one change and let everything that already works stay put.

```text
Change the color of the monster to orange
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### Video edit: add a second monster

An edit can add an event to existing footage, not only change how it looks.

```text
A second monster comes out right after
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### A saved dog character runs at sunrise

With the Characters API, naming the uploaded character (the guide's dog, Alfie) keeps it on-model; this request is 720x1280.

```text
A cinematic shot of Alfie running through wet grass at sunrise
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### Nervous workshop robot catches a light bulb

A block template: style, scene prose, cinematography, beat-by-beat actions and background sound.

```text
Style: Hand-painted 2D/3D hybrid animation with soft brush textures, warm tungsten lighting, and a tactile, stop-motion feel. The aesthetic evokes mid-2000s storybook animation — cozy, imperfect, full of mechanical charm. Subtle watercolor wash and painterly textures; warm–cool balance in grade; filmic motion blur for animated realism.

Inside a cluttered workshop, shelves overflow with gears, bolts, and yellowing blueprints. At the center, a small round robot sits on a wooden bench, its dented body patched with mismatched plates and old paint layers. Its large glowing eyes flicker pale blue as it fiddles nervously with a humming light bulb. The air hums with quiet mechanical whirs, rain patters on the window, and the clock ticks steadily in the background.

Cinematography:
Camera: medium close-up, slow push-in with gentle parallax from hanging tools
Lens: 35 mm virtual lens; shallow depth of field to soften background clutter
Lighting: warm key from overhead practical; cool spill from window for contrast
Mood: gentle, whimsical, a touch of suspense

Actions:
- The robot taps the bulb; sparks crackle.
- It flinches, dropping the bulb, eyes widening.
- The bulb tumbles in slow motion; it catches it just in time.
- A puff of steam escapes its chest — relief and pride.
- Robot says quietly: "Almost lost it… but I got it!"

Background Sound:
Rain, ticking clock, soft mechanical hum, faint bulb sizzle.
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### 1970s rooftop dance at golden hour

The same template for live action: a film-stock look, a slow dolly-in, alternating lines and ambience only.

```text
Style: 1970s romantic drama, shot on 35 mm film with natural flares, soft focus, and warm halation. Slight gate weave and handheld micro-shake evoke vintage intimacy. Warm Kodak-inspired grade; light halation on bulbs; film grain and soft vignette for period authenticity.

At golden hour, a brick tenement rooftop transforms into a small stage. Laundry lines strung with white sheets sway in the wind, catching the last rays of sunlight. Strings of mismatched fairy bulbs hum faintly overhead. A young woman in a flowing red silk dress dances barefoot, curls glowing in the fading light. Her partner — sleeves rolled, suspenders loose — claps along, his smile wide and unguarded. Below, the city hums with car horns, subway tremors, and distant laughter.

Cinematography:
Camera: medium-wide shot, slow dolly-in from eye level
Lens: 40 mm spherical; shallow focus to isolate the couple from skyline
Lighting: golden natural key with tungsten bounce; edge from fairy bulbs
Mood: nostalgic, tender, cinematic

Actions:
- She spins; her dress flares, catching sunlight.
- Woman (laughing): "See? Even the city dances with us tonight."
- He steps in, catches her hand, and dips her into shadow.
- Man (smiling): "Only because you lead."
- Sheets drift across frame, briefly veiling the skyline before parting again.

Background Sound:
Natural ambience only: faint wind, fabric flutter, street noise, muffled music. No added score.
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### Matte speaker teaser with a slow orbit

A labelled spec keeps one product, one 20-degree orbit and one lens per clip, then lists what to avoid.

```text
Use case: product teaser
Primary request: close-up of a matte black wireless speaker on a stone pedestal
Scene/background: dark studio cyclorama, subtle haze
Subject: compact speaker with soft fabric texture
Action: slow 20-degree orbit over 4 seconds
Camera: 85mm, shallow depth of field, steady dolly
Lighting/mood: soft key, gentle rim, premium studio feel
Color palette: charcoal, slate, warm amber accents
Constraints: no logos, no text
Avoid: harsh bloom; oversharpening; clutter
```

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L20-L29) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Budgeting app UI demo with verbatim text

For UI demos, lock the camera, script the taps in order and list every on-screen string verbatim.

```text
Use case: UI product demo
Primary request: a clean mobile budgeting app demo showing a weekly spend chart
Scene/background: neutral gradient backdrop
Subject: smartphone UI, centered, screen content crisp and legible
Action: tap the "Add expense" button, modal opens, amount typed, save
Camera: locked-off, straight-on, no tilt
Lighting/mood: soft studio light, minimal reflections
Color palette: off-white, slate, mint accent
Text (verbatim): "Add expense", "$24.50", "Groceries"
Constraints: no brand logos; keep UI text readable; avoid motion blur
```

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L34-L43) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Raindrops sliding down a car hood, macro

Shows how to brief a reflective macro shot: name the 100mm lens, one slow push-in and the artefacts to avoid.

```text
Use case: cinematic product detail
Primary request: macro shot of raindrops sliding across a car hood
Scene/background: night city bokeh, soft rain mist
Subject: glossy hood surface with water beads
Action: slow push-in over 4 seconds
Camera: 100mm macro, shallow depth of field
Lighting/mood: moody, high-contrast reflections, soft speculars
Color palette: deep navy, teal, silver highlights
Constraints: no logos, no text
Avoid: flicker; unstable reflections; excessive noise
```

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L48-L57) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Three-beat coffee subscription ad in six seconds

Splits six seconds into three timed beats and places two short text lines in named corners.

```text
Use case: social ad
Primary request: minimal coffee subscription ad with three quick beats
Scene/background: warm kitchen counter, morning light
Subject: ceramic mug, coffee bag, steam
Action: beat 1 (0-2s) pour coffee; beat 2 (2-4s) steam rises; beat 3 (4-6s) mug slides to center
Camera: 50mm, gentle handheld drift
Lighting/mood: warm, cozy, natural light
Text (verbatim): "Fresh roast" (top-left), "Weekly delivery" (bottom-right)
Constraints: no logos; text must be legible; avoid fast motion
```

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L62-L70) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Teapot mascot jogging through a lantern market

Keeps a mascot consistent by naming it and spelling out which features must not drift.

```text
Use case: mascot continuity
Primary request: Mossy, a moss-covered teapot mascot, rushes through a lantern-lit market at dusk
Scene/background: narrow alley, hanging lanterns, light haze
Subject: Mossy the moss-covered teapot mascot
Action: quick jog through the alley, glances toward camera near the end
Camera: 35mm, shoulder-height tracking shot, smooth lateral move
Lighting/mood: warm dusk practicals, cinematic glow
Color palette: moss green, warm amber, charcoal
Constraints: keep Mossy's silhouette, moss texture, and teapot proportions consistent
Avoid: flicker; warped limbs; identity drift
```

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L75-L84) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Change only the palette, keep the shot

An edit prompt states one change and then lists what stays and what must not appear.

```text
Primary request: same shot and camera move; change only the palette to teal, sand, and rust with a warmer backlight
Constraints: keep the subject, framing, and motion unchanged
Avoid: new objects; reframing; speed changes
```

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L89-L91) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Extend the shot up into a sunrise reveal

To extend a clip, say how the existing camera move continues and which continuity to preserve.

```text
Primary request: continue the same shot as the camera rises above the rooftops and reveals sunrise over the city
Action: maintain the existing motion, then gently tilt upward into the skyline reveal
Lighting/mood: dawn light growing warmer through the extension
Constraints: preserve scene continuity, camera direction, and overall pacing
Avoid: abrupt cuts; jumpy motion; sudden subject changes
```

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L96-L100) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Motion graphics of data filling a dashboard

For motion graphics, reduce the subject to simple shapes and ask for a locked, flat camera with no depth.

```text
Use case: explainer clip
Primary request: clean motion-graphics animation showing data flowing into a dashboard
Scene/background: soft gradient background
Subject: abstract nodes and lines, simple dashboard cards
Action: nodes connect, data pulses, cards fill with charts
Camera: locked-off, no depth, flat design
Lighting/mood: minimal, modern
Color palette: off-white, graphite, teal, coral accents
Constraints: no logos; keep shapes simple; avoid heavy texture
```

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L105-L113) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Looping dawn fog through a pine forest

An ambient loop asks only for slow drift and subtle light change, and bans fast motion and lighting jumps.

```text
Use case: ambient background loop
Primary request: fog drifting through a pine forest at dawn
Scene/background: tall pines, soft fog layers, distant hills
Subject: drifting fog and light rays
Action: slow lateral drift, subtle light change
Camera: wide, locked-off, no tilt
Lighting/mood: calm, soft dawn light
Color palette: muted greens, cool gray, pale gold
Constraints: no text, no logos, no people
Avoid: fast motion; flicker; abrupt lighting shifts
```

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/sample-prompts.md?plain=1#L118-L127) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Lonely cliff cabin in dawn fog

A mood shot built from one subject, one small action (fog rolling past) and one camera move.

```text
Use case: cinematic shot
Primary request: a lone cabin on a cliff above the sea
Scene/background: foggy coastline at dawn, drifting mist
Subject: small wooden cabin with warm window glow
Action: light fog rolls past the cabin
Camera: slow dolly-in, 35mm, steady
Lighting/mood: moody, soft dawn light, subtle contrast
Color palette: deep blue, slate, warm amber
Constraints: no logos, no text, no people
```

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/cinematic-shots.md?plain=1#L31-L39) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Spinning vinyl record in warm lamp light

A locked-off macro lets one tiny action, the record turning, carry the whole shot.

```text
Use case: cinematic detail
Primary request: close-up of a vinyl record spinning
Scene/background: dim room, soft lamp glow
Subject: record grooves and stylus
Action: slow rotation, subtle dust motes
Camera: macro, locked-off
Lighting/mood: warm, low-key, soft highlights
Color palette: warm amber, deep brown, charcoal
Constraints: no logos, no text
```

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/cinematic-shots.md?plain=1#L44-L52) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Cluttered desk turns tidy, before and after

A before/after ad fits in six seconds with three timed beats and a locked top-down camera.

```text
Use case: social ad
Primary request: before/after of a cluttered desk becoming tidy
Scene/background: home office desk, neutral wall
Subject: desk surface, organizer tray
Action: beat 1 (0-2s) cluttered desk; beat 2 (2-4s) quick tidy motion; beat 3 (4-6s) clean desk with organizer
Camera: top-down, locked-off
Lighting/mood: soft daylight
Text (verbatim): "Before", "After"
Constraints: no logos; keep motion minimal; avoid blur
```

<sub>[OpenAI Sora skill (openai/skills)](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/references/social-ads.md?plain=1#L33-L41) · [Apache-2.0](https://github.com/openai/skills/blob/728a3e9ba7240b7dfdda961b67775ec324fd639a/skills/.curated/sora/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (19)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/tokyo_Valentine/status/1975305063900881386"><img src="https://pbs.twimg.com/amplify_video_thumb/1975271445803769857/img/szOndD7cKwu2hRd9?format=webp&amp;name=small" alt="One Illustration Becomes a Fast-Cut Runway Show" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tokyo_valentine-881386">One Illustration Becomes a Fast-Cut Runway Show</a></b><br><sub>Sora 2 · @tokyo_Valentine · 🔖 72 · <a href="https://x.com/tokyo_Valentine/status/1975305063900881386">prompt ↗</a></sub><br>From an attached drawing, Sora 2 invents a whole catwalk collection in related looks and new colors, jumping between models, close-ups and wide shots. The creator posts the prompt for anyone to reuse.</td><td width="50%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/EccentrismArt/status/1976308338230165942"><img src="https://pbs.twimg.com/amplify_video_thumb/1976308088945901572/img/qC4vlOaxEK0wl6dT?format=webp&amp;name=small" alt="From Sci-Fi Pod Room to Anime Forest" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=eccentrismart-165942">From Sci-Fi Pod Room to Anime Forest</a></b><br><sub>Sora 2 · @EccentrismArt · 🔖 1.8k · <a href="https://x.com/EccentrismArt/status/1976308351303811496">prompt ↗</a></sub><br>A Sora 2 anime piece shows a dark-haired girl among pods in a blue-lit room, then out in a sunlit forest, with shot changes set by timecodes in the prompt. The prompt sits in the comments.</td><td width="50%" valign="top"><a href="https://x.com/Diesol/status/1976937649311998203"><img src="https://pbs.twimg.com/amplify_video_thumb/1976937044263026696/img/peVCNcb6fpj2ygFC?format=webp&amp;name=small" alt="Frostbite, a survival short in a frozen world" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=diesol-998203">Frostbite, a survival short in a frozen world</a></b><br><sub>Sora 2 · @Diesol · 🔖 1.3k</sub><br>A three-minute cold-toned drama moves between blizzard-swept streets, a quiet car ride and an old radio blinking red. The creator generated every shot from text in Sora 2 Pro and did the editing and direction.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Framer_X/status/1975945198992802022"><img src="https://pbs.twimg.com/amplify_video_thumb/1975939090555052032/img/Y5WKBChQqHcN_Ed9?format=webp&amp;name=small" alt="Multi-Shot Cartoons Grown From One Collage" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=framer_x-802022">Multi-Shot Cartoons Grown From One Collage</a></b><br><sub>Sora 2 · @Framer_X · 🔖 1.3k · <a href="https://x.com/Framer_X/status/1975945204679995536">prompt ↗</a></sub><br>Characters and locations are packed into a single reference image, and Sora 2 expands it into multi-shot cartoon scenes, with each timed shot line captioned under the footage. The thread collects ten examples with prompts.</td><td width="50%" valign="top"><a href="https://www.reddit.com/r/SoraAi/comments/1qv356h/im_attempting_to_make_a_full_length_sora_2d/"><img src="https://external-preview.redd.it/aWMzbjU4ZG05Y2hnMZYlCRyC-Cte6CAYtpkVKApRs1k0AR_uDCaSe-KVgmV0.png?format=pjpg&amp;auto=webp&amp;s=f1e1b806a0a675b663ef375615a625716bd82fbc" alt="Classic 2D Desert Tale with a Carved Relic" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=winnerthemax-1qv356h">Classic 2D Desert Tale with a Carved Relic</a></b><br><sub>Sora 2 · u/WinnerThemax · ♥ 140</sub><br>The first half minute of a planned 2D animated series: a turbaned man kneels over a large spiral-carved disc in a desert town, and a glowing magic pattern follows. The creator extends scenes in Sora by starting each clip from a screenshot of the previous ending.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://www.bilibili.com/video/BV1mFsPzKEWU/"><img src="https://i0.hdslb.com/bfs/archive/1a4acbaf1a78f8f0cd9794c9f3e44afab7befc27.jpg@640w.webp" alt="A school nightmare shot like phone footage" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1mfspzkewu">A school nightmare shot like phone footage</a></b><br><sub>Sora · @史蒂芬怪 · 🔖 9.9k</sub><br>The second entry in a series where the creator rebuilds a strange dream with Sora, as vertical phone-style clips of a classroom, a night-time sports field and test papers.</td><td width="50%" valign="top"><p align="center"><a href="https://www.bilibili.com/video/BV1z84mzHE9z/"><img src="https://i0.hdslb.com/bfs/archive/d7f135864b0306e77bd785870d1bf44220b792bf.jpg@640w.webp" alt="Eerie urban-village scenes shot like phone footage" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1z84mzhe9z">Eerie urban-village scenes shot like phone footage</a></b><br><sub>Sora 2 · @渣佬晔 · 🔖 2.4k</sub><br>A vertical horror anthology about odd happenings in a Chinese urban village, generated with Sora 2 to look like casual handheld recordings. It is the creator&#x27;s second AI horror experiment.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/SoraAi/comments/1sw7xtt/goodnight_sweet_content_violation/"><img src="https://external-preview.redd.it/a3E0cHpjbHpnanhnMfR_XUU17nBuoxMJ3-9TXaizaClzLcQs7QJe7nDytjs_.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=c71f9bc06d2d1fba9c144a1f3ab1d186b990aa52" alt="Anime Girls Play On as the U.S.S. Sora Sinks" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nu_idolz-1sw7xtt">Anime Girls Play On as the U.S.S. Sora Sinks</a></b><br><sub>Sora 2 · u/Nu_Idolz · ♥ 339</sub><br>A Titanic-style goodbye to Sora: the liner U.S.S. Sora goes down at night while lifeboats pull away and a group of anime girls keeps playing violins and cello on deck. Made with Sora 2 plus Nano Banana, Suno and ElevenLabs, then edited by hand.</td><td width="50%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1s3apq7/farewell_sora_long_live_xerography/"><img src="https://external-preview.redd.it/NDdwM2sycm4wN3JnMeSNo-_rMlVFpHdvadB46q5-SSL6SVthZ6cYJkDZppUM.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=f32419ad25099382d8f2909c196ef8f2ecc53fa3" alt="Wolf and Stag in a Retro Xerox-Style Cartoon" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ulfhelm-1s3apq7">Wolf and Stag in a Retro Xerox-Style Cartoon</a></b><br><sub>Sora 2 · u/ulfhelm · ♥ 286</sub><br>Among rows of filing cabinets, a wolf fusses with a copier and a leaked new script, then talks with a red-shirted stag. Sora 2 made it in a 1960s xerography look, posted as a farewell to the one model the creator felt could imitate that style.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Framer_X/status/2032106929410261393"><img src="https://pbs.twimg.com/amplify_video_thumb/2032106845347983360/img/RjIUX5pqXm7u3Zd4?format=webp&amp;name=small" alt="Anime Temple Elder, Seedance Versus Sora" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=framer_x-261393">Anime Temple Elder, Seedance Versus Sora</a></b><br><sub>Seedance 2.0 · @Framer_X · 🔖 440 · <a href="https://x.com/Framer_X/status/2032106948649500769">prompt ↗</a></sub><br>Stacked panels run one Ghibli-styled prompt, a white-bearded elder at an overgrown temple, through Seedance 2.0 on top and Sora 2 below, making framing and close-up detail easy to compare.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1aR2FBBEgJ/"><img src="https://i2.hdslb.com/bfs/archive/1b7214f9351286c59e601407934a7b5458cb87c8.jpg@640w.webp" alt="Office romance anime adapted from the creator&#x27;s novel" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1ar2fbbegj">Office romance anime adapted from the creator&#x27;s novel</a></b><br><sub>Seedance · @梦核小白 · 🔖 3.4k</sub><br>The creator&#x27;s own novel as an anime drama, built over 30 days with keyframes from CSP and Jimeng, animation from Jimeng 3.0, Sora 2 and Vidu Q2, sets in UE5 and MiniMax voices.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/underwoodxie96/status/2020819034426708042"><img src="https://pbs.twimg.com/amplify_video_thumb/2020818466299858944/img/UzCORvhxBWQLyiB0?format=webp&amp;name=small" alt="Gala Confrontation on Seedance and Sora" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=underwoodxie96-708042">Gala Confrontation on Seedance and Sora</a></b><br><sub>Seedance 2.0 · @underwoodxie96 · 🔖 126 · <a href="https://x.com/underwoodxie96/status/2020879669487411244">prompt ↗</a></sub><br>A tense gala scene between an older woman in jewels and a young man in a suit, made from one prompt: Seedance 2.0 on the left, Sora 2 on the right. The creator finds Seedance splits shots and paces better, while Sora&#x27;s automatic music adds instant polish.</td><td width="50%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/HBCoop_/status/1997700238828568730"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1997700182079574016/pu/img/3WgOmHUz5ujEFJiF?format=webp&amp;name=small" alt="Meteor shower escape compared across eight video models" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=hbcoop_-568730">Meteor shower escape compared across eight video models</a></b><br><sub>Veo 3.1 · @HBCoop_ · 🔖 322 · <a href="https://x.com/HBCoop_/status/1997700238828568730">prompt ↗</a></sub><br>A father and daughter run down a suburban street as meteors streak overhead, rendered by Seedance Pro, Veo 3.1, Kling 2.6, Sora 2 Pro, LTX-2 Pro, Wan 2.5, Ray3 and Hailuo 2.3. Each got four tries on one labelled prompt, and silent clips had audio added with Mirelo and ElevenLabs.</td><td width="50%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/Mho_23/status/2029612118664716753"><img src="https://pbs.twimg.com/amplify_video_thumb/2029611921498947584/img/a_5BY9htvZE5kh7Z?format=webp&amp;name=small" alt="Lifelike AI Creator Chats From Her Bedroom" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mho_23-716753">Lifelike AI Creator Chats From Her Bedroom</a></b><br><sub>Sora 2 · @Mho_23 · 🔖 505</sub><br>A woman who looks like a real creator chats selfie-style, an earphone mic held to her lips. The clip came from Sora 2 Pro, prompted with help from Claude and the Sora guide, then upscaled in Topaz.</td><td width="50%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/emollick/status/2036609949577413085"><img src="https://pbs.twimg.com/amplify_video_thumb/2036609891717267456/img/Rx94gL8PmcUjmdh2?format=webp&amp;name=small" alt="Period romance with a duck on every head" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=emollick-413085">Period romance with a duck on every head</a></b><br><sub>Sora · @emollick · 🔖 590 · <a href="https://x.com/emollick/status/2036609949577413085">prompt ↗</a></sub><br>A couple in period dress face off in a manicured garden, ducks in little hats perched on their heads, while a llama plays the flute. The creator says this prestige-drama parody was their most popular Sora clip and quotes its one-line prompt.</td><td width="50%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1rips97/what_would_happen_if_you_put_a_cat_in_a/"><img src="https://external-preview.redd.it/ZmJhN2s1a3Q0bW1nMYkDZbiz2t277WNQ-kyGDxt0tHk42thIqnC3RVrbGp1q.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=50caf330d04828a6415c0156364b29fae336d761" alt="Cat on an Office Copier Prints Itself" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=minishou-1rips97">Cat on an Office Copier Prints Itself</a></b><br><sub>Sora 2 · u/minishou · ♥ 650</sub><br>A cat perches on an office copier and duplicates of it keep spilling onto the floor, staged like an everyday phone video with Sora 2.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1ra357u/world_finals_speed_cat_petting_championship/"><img src="https://external-preview.redd.it/NG5vandtODl6b2tnMWsCIEomvh7Low4X7WVtDp--dzsds_vSkFo10Qo2L9e6.jpeg?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=ee95faebb295311662e68080bac7a39f8339f190" alt="Televised Final of a Speed Cat-Petting Championship" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=budget_software5533-1ra357u">Televised Final of a Speed Cat-Petting Championship</a></b><br><sub>Sora 2 · u/Budget_Software5533 · ♥ 324</sub><br>Two competitors stroke cats at a divided table in a packed arena while a broadcast scoreboard counts down, a Sora 2 spoof of elite sports coverage.</td><td width="50%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1q0hllu/grandma_gets_fed_up_part_2/"><img src="https://external-preview.redd.it/MGFqMWt6bW5ra2FnMWf9xxIorFW58xtqxsYnyu-BdoECEZ0sMu0g8tSaxRuC.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=f9d3834902627b7a9a54d6f314f07a23443effd2" alt="Grandma Breaks Out of Jail in a Sora Sequel" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=trexmagic37-1q0hllu">Grandma Breaks Out of Jail in a Sora Sequel</a></b><br><sub>Sora 2 · u/trexmagic37 · ♥ 143</sub><br>After a word with her cellmate, a fed-up granny slips out, shoves a guard down a stairwell, swipes through a lock and leaves in a tan uniform shirt, ending on a city night. It is the second part of the series, stitched in Sora 2 around a reusable character.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1q2n903/oh_the_huge_manatee/"><img src="https://external-preview.redd.it/OHV4dTV5NmJ2MmJnMYJ2fF9UCgT_NUh9rudbdsAFSy8rN2c4g36MJm9TZKAo.png?format=pjpg&amp;auto=webp&amp;s=0ba69c765d3ddb351b660df8188003551d58075b" alt="Manatee Airship Burns in a Vintage Newsreel" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=azdesign-1q2n903">Manatee Airship Burns in a Vintage Newsreel</a></b><br><sub>Sora 2 · u/azdesign · ♥ 124</sub><br>A colossal manatee-shaped airship catches fire beside its mooring mast as onlookers in old coats watch, all styled as black-and-white archive film. A deadpan visual pun on a famous disaster broadcast, made with Sora.</td><td width="50%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
