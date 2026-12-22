# Sora

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/sora.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=sora)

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

## Community cases (8)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/EccentrismArt/status/1976308338230165942"><img src="https://pbs.twimg.com/amplify_video_thumb/1976308088945901572/img/qC4vlOaxEK0wl6dT.jpg" alt="From Sci-Fi Pod Room to Anime Forest" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=eccentrismart-165942">From Sci-Fi Pod Room to Anime Forest</a></b><br><sub>Sora 2 · @EccentrismArt · 🔖 1.8k</sub><br>A Sora 2 anime piece shows a dark-haired girl among pods in a blue-lit room, then out in a sunlit forest, with shot changes set by timecodes in the prompt. The prompt sits in the comments.</td><td width="33%" valign="top"><a href="https://x.com/Framer_X/status/1975945198992802022"><img src="https://pbs.twimg.com/amplify_video_thumb/1975939090555052032/img/Y5WKBChQqHcN_Ed9.jpg" alt="Multi-Shot Cartoons Grown From One Collage" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=framer_x-802022">Multi-Shot Cartoons Grown From One Collage</a></b><br><sub>Sora 2 · @Framer_X · 🔖 1.3k</sub><br>Characters and locations are packed into a single reference image, and Sora 2 expands it into multi-shot cartoon scenes, with each timed shot line captioned under the footage. The thread collects ten examples with prompts.</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/SoraAi/comments/1sw7xtt/goodnight_sweet_content_violation/"><img src="https://external-preview.redd.it/a3E0cHpjbHpnanhnMfR_XUU17nBuoxMJ3-9TXaizaClzLcQs7QJe7nDytjs_.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=c71f9bc06d2d1fba9c144a1f3ab1d186b990aa52" alt="Anime Girls Play On as the U.S.S. Sora Sinks" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nu_idolz-1sw7xtt">Anime Girls Play On as the U.S.S. Sora Sinks</a></b><br><sub>Sora 2 · u/Nu_Idolz · ♥ 339</sub><br>A Titanic-style goodbye to Sora: the liner U.S.S. Sora goes down at night while lifeboats pull away and a group of anime girls keeps playing violins and cello on deck. Made with Sora 2 plus Nano Banana, Suno and ElevenLabs, then edited by hand.</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1s3apq7/farewell_sora_long_live_xerography/"><img src="https://external-preview.redd.it/NDdwM2sycm4wN3JnMeSNo-_rMlVFpHdvadB46q5-SSL6SVthZ6cYJkDZppUM.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=f32419ad25099382d8f2909c196ef8f2ecc53fa3" alt="Wolf and Stag in a Retro Xerox-Style Cartoon" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ulfhelm-1s3apq7">Wolf and Stag in a Retro Xerox-Style Cartoon</a></b><br><sub>Sora 2 · u/ulfhelm · ♥ 286</sub><br>Among rows of filing cabinets, a wolf fusses with a copier and a leaked new script, then talks with a red-shirted stag. Sora 2 made it in a 1960s xerography look, posted as a farewell to the one model the creator felt could imitate that style.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/Mho_23/status/2029612118664716753"><img src="https://pbs.twimg.com/amplify_video_thumb/2029611921498947584/img/a_5BY9htvZE5kh7Z.jpg" alt="Lifelike AI Creator Chats From Her Bedroom" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mho_23-716753">Lifelike AI Creator Chats From Her Bedroom</a></b><br><sub>Sora 2 · @Mho_23 · 🔖 505</sub><br>A woman who looks like a real creator chats selfie-style, an earphone mic held to her lips. The clip came from Sora 2 Pro, prompted with help from Claude and the Sora guide, then upscaled in Topaz.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1rips97/what_would_happen_if_you_put_a_cat_in_a/"><img src="https://external-preview.redd.it/ZmJhN2s1a3Q0bW1nMYkDZbiz2t277WNQ-kyGDxt0tHk42thIqnC3RVrbGp1q.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=50caf330d04828a6415c0156364b29fae336d761" alt="Cat on an Office Copier Prints Itself" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=minishou-1rips97">Cat on an Office Copier Prints Itself</a></b><br><sub>Sora 2 · u/minishou · ♥ 650</sub><br>A cat perches on an office copier and duplicates of it keep spilling onto the floor, staged like an everyday phone video with Sora 2.</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1ra357u/world_finals_speed_cat_petting_championship/"><img src="https://external-preview.redd.it/NG5vandtODl6b2tnMWsCIEomvh7Low4X7WVtDp--dzsds_vSkFo10Qo2L9e6.jpeg?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=ee95faebb295311662e68080bac7a39f8339f190" alt="Televised Final of a Speed Cat-Petting Championship" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=budget_software5533-1ra357u">Televised Final of a Speed Cat-Petting Championship</a></b><br><sub>Sora 2 · u/Budget_Software5533 · ♥ 324</sub><br>Two competitors stroke cats at a divided table in a packed arena while a broadcast scoreboard counts down, a Sora 2 spoof of elite sports coverage.</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/SoraAi/comments/1q0hllu/grandma_gets_fed_up_part_2/"><img src="https://external-preview.redd.it/MGFqMWt6bW5ra2FnMWf9xxIorFW58xtqxsYnyu-BdoECEZ0sMu0g8tSaxRuC.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=f9d3834902627b7a9a54d6f314f07a23443effd2" alt="Grandma Breaks Out of Jail in a Sora Sequel" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=trexmagic37-1q0hllu">Grandma Breaks Out of Jail in a Sora Sequel</a></b><br><sub>Sora 2 · u/trexmagic37 · ♥ 143</sub><br>After a word with her cellmate, a fed-up granny slips out, shoves a guard down a stairwell, swipes through a lock and leaves in a tan uniform shirt, ending on a city night. It is the second part of the series, stitched in Sora 2 around a reusable character.</td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
