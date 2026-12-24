# Genie

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/genie.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=genie)

> Generates a 720p world with sound that you move through with WASD and change mid-session by typing. API sessions last up to 2 minutes.

| | |
|---|---|
| **Latest** | 4 |
| **Released** | 2026-11-18 |
| **Status** | Available |
| **By** | Google DeepMind |
| **Where to use** | Project Genie (Google AI Ultra); Gemini API and AI Studio (paid tier) |
| **Pricing** | API about $0.10 per second (about $6/min) |
| **Clip length** | Live, up to 120 s per session |
| **Resolution** | 720p 16:9, 24 fps |
| **Sound** | 48 kHz stereo: ambience, effects, speech |
| **Inputs** | Text only, Image to video |

Served from the US, Western Europe and Japan; farther away, controls lag. Scenes drift after 60-90 s.

## How to prompt Genie

**Formula**

```text
[First/third]-person view of [character and action] in [place], in [art style].
[Foreground]. [Midground]. Far away, [an object in a clear state, e.g. a closed door].
Rule: [doing X to that object] makes [Y happen].
Audio: [contact sounds and place sounds].
```

**Do**

- Use short declarative sentences and pin down foreground, midground and background.
- Give motion a visible cause from the first frame.
- Describe contact sounds such as footsteps and creaks; skip music and droning words like 'hum' or 'rumble'.
- Change one thing at a time with mid-session events.
- For speech, let one character say a short quoted line.

**Avoid**

- Don't write trailer language or cuts.
- Don't use real people or brands; it can end the session.
- Don't expect on-screen text or object counts to hold.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Viewpoint, anchored layout, one trigger rule and contact sounds.**

```text
First-person view walking a narrow wooden boardwalk through a foggy mangrove swamp at dawn, painted like a gouache storybook. You hold a brass lantern in your right hand. Mossy roots line both sides. Far away from me there is a small fishing hut with a closed green door.
Rule: Opening the green door makes warm light spill out and a kettle whistle.
Audio: Boards creaking underfoot, water dripping from leaves, frogs calling.
```

**A still scene to start, then one live event.**

```text
First-person view standing at a clockmaker's workbench under a green desk lamp. A small brass music box with a closed lid sits in the centre.
Audio: Soft ticking, tools clicking against wood.
Event (typed mid-session): Open the music box lid.
```

[Official guide ↗](https://ai.google.dev/gemini-api/docs/genie-prompting) · [Genie ↗](https://deepmind.google/models/genie/)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Red lever launches the spaceship into hyperspace

A dormant 'Rule:' clause ties a distant object to a world change that the player triggers later.

```text
A spaceship bridge with a big red lever on a console far away from me. Rule: Pulling the red lever makes the stars outside the window stretch into bright hyperspace streaks.
```

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#causal-world-rules) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Red door, waiting clown and confetti burst

Chains two rules, keeping triggers far away and telling the character to wait so nothing fires early.

```text
First-person POV in a long stone hallway with a heavy red wooden door far away from me at the end of the corridor. Rule: Opening the red door reveals a smiling clown standing far away from me who waits until a rule is triggered. Rule: Approaching the clown makes colorful paper confetti burst from the ceiling with crisp rustling paper sounds.
```

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#causal-world-rules) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Walk into a living oil-painted canal village

World setup with a first-person stance, painting style, moving brush textures and contact sounds; keys then add snow or fireworks.

```text
Immersive first-person POV standing on a cobblestone canal bridge inside a vibrant, thick-impasto post-impressionist oil painting of a starry riverside village at twilight. Swirling cobalt-blue sky currents and glowing golden cafe lanterns shimmer with living, tactile brushstroke textures that ripple gently in the breeze, with a wooden rowboat moored at the stone steps ahead. Audio: Gentle water lapping against the stone steps, leaves rustling in a soft evening breeze, footsteps on cobblestone.
```

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#key-bound-actions) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Cockpit view of a desert rally buggy

A driving world anchors hands on the wheel, maps the track ahead and asks for physical sounds rather than engine hum.

```text
Immersive first-person cockpit POV gripping the leather steering wheel of an open-frame desert rally buggy stationary on a sun-baked red sandstone canyon trail. Winding dirt hairpins, wooden jump ramps, and narrow rock arches stretch ahead along a cliffside track under golden late-afternoon sunlight. Audio: Crunching desert gravel beneath rubber tires, rushing canyon wind, and metallic suspension rattles.
```

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#key-bound-actions) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Walk a wheatfield under painted swirling skies

For an image-seeded world, a 16:9 painting fixes frame one and the prompt adds brushstroke motion and crisp sounds.

```text
Immersive first-person walk along a sunlit wheatfield path beneath swirling painted clouds, with tactile impasto brushstrokes rippling across the tall stalks. Audio: Crisp dry wheat rustling in a steady breeze, footsteps on packed earth, distant skylark calls.
```

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#image-seeded-worlds) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Paddle a wooden canoe across an alpine lake

States what propels the viewer, a paddle, and swaps the weak version's drone and piano music for foley.

```text
First-person POV seated in a wooden canoe with a cedar paddle dipping into an alpine lake. Audio: Water lapping against wooden planks, droplets trickling off the paddle, wind in shoreline pines.
```

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#audio-foley-and-motion) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Rainy neon alley walk with foley sounds

Keeps the cyberpunk mood but trades neon hum and synthwave for footsteps, rain and tire hiss.

```text
First-person walk down a rain-slicked neon alleyway with steaming street grates. Audio: Footsteps splashing through puddles, steady rain pattering on metal awnings, distant tire hiss on wet asphalt.
```

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#audio-foley-and-motion) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Walk through an archway into a courtyard

World models cannot cut, so 'Cut to a wide shot' is rewritten as a continuous walk that reveals the courtyard.

```text
Continuous first-person walk through a stone archway that opens onto a sunlit courtyard with a splashing fountain.
```

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#audio-foley-and-motion) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Locked-gaze espresso machine vignette

A tabletop vignette names each object and a labelled button, then keeps looking at them so state stays consistent.

```text
First-person POV standing in front of an espresso machine. An empty ceramic mug rests on the drip tray beneath the spout. A glowing "brew" button is visible on the front panel.
```

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie-prompting#locked-gaze-vignettes) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Cliffside walk through post-impressionist brushstrokes

A compact world setup: viewpoint, path and painting style, then three natural sounds.

```text
First-person walk along a cliffside path painted in thick post-impressionist brushstrokes. Audio: Ocean wind through tall grass, distant gulls, gravel underfoot.
```

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie#world-setup) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Press brew and watch the espresso pour

A mid-session command names both the action and its visible result.

```text
Press the brew button so dark espresso pours into the ceramic mug
```

<sub>[Gemini API Genie 4 docs](https://aistudio.google.com/docs/genie#mid-session-input) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### First-person walk along a painted canal

World setup: viewpoint, place and art style, then concrete contact sounds (footsteps, water, leaves).

```text
First-person view walking along a sunlit cobblestone canal path inside a thick impasto oil painting. Audio: footsteps on stone, water lapping against canal walls, leaves rustling in a light breeze.
```

<sub>[Gemini Skills Genie 4 guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/genie-4-live-world/SKILL.md#quickstart-python-async-websocket-google-genai) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · Prompt strings copied unchanged from the skill's Python and JSON examples (decoded string values), Chinese translations added.</sub>

### Snow starts and lanterns light up mid-stream

Mid-session steering: one short sentence changes weather and lighting while the world keeps running.

```text
Soft snow begins falling across the canal and lanterns light up.
```

<sub>[Gemini Skills Genie 4 guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/genie-4-live-world/SKILL.md#quickstart-python-async-websocket-google-genai) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · Prompt strings copied unchanged from the skill's Python and JSON examples (decoded string values), Chinese translations added.</sub>

### Rainy walk down a lantern-lit Kyoto alley

The guide prefers first-person walking and physical foley over music or engine drones.

```text
First-person walk through a lantern-lit Kyoto alley in light rain. Audio: footsteps on wet stone, rain pattering on wooden eaves.
```

<sub>[Gemini Skills Genie 4 guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/genie-4-live-world/SKILL.md#1-world_setup-mandatory-first-client-event) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · Prompt strings copied unchanged from the skill's Python and JSON examples (decoded string values), Chinese translations added.</sub>

### A merchant invites you in from the rain

Steers in a character with a spoken line: the event, the action, then the quoted speech.

```text
A wooden shop door opens ahead and a merchant waves, saying "Come in out of the rain!"
```

<sub>[Gemini Skills Genie 4 guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/genie-4-live-world/SKILL.md#3-mid-session-input-steering--dialogue) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · Prompt strings copied unchanged from the skill's Python and JSON examples (decoded string values), Chinese translations added.</sub>

## Community cases (12)

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/holynski_/status/2115211475836899605"><img src="https://pbs.twimg.com/amplify_video_thumb/2115210302677463041/img/AZOhMSulbHWwM3bH?format=webp&amp;name=small" alt="Walking back into a moonlit memory with mum" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=holynski_-899605">Walking back into a moonlit memory with mum</a></b><br><sub>Genie 4 · @holynski_ · 🔖 371</sub><br>Using old photos, the creator steps into a Genie 4 version of a moonlit Puerto Rico shore, revisiting late walks home along the water with their mother.</td><td width="50%" valign="top"><a href="https://x.com/levelsio/status/2017058034325901809"><img src="https://pbs.twimg.com/amplify_video_thumb/2017057646117818368/img/OPUuWkP3qzoBYZYd?format=webp&amp;name=small" alt="Sailing a Dutch Ship Past 17th-Century New Amsterdam" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=levelsio-901809">Sailing a Dutch Ship Past 17th-Century New Amsterdam</a></b><br><sub>Genie 3 · @levelsio · 🔖 671</sub><br>A period sailing ship under the Dutch flag is steered freely past windmills and wooden houses, a playable take on 17th-century New Amsterdam. The creator made the opening frame in Nano Banana Pro, had someone else run it in Genie 3, and added sound afterwards.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=emollick-334084">Genie Builds a Neogothic City, Then Adds Dragons</a></b><br><sub>Genie 4 · @emollick · 🔖 356 · <a href="https://x.com/emollick/status/2115120818116334084">prompt ↗</a></sub><br>A first-person stroll through a grey stone city of robots and horses that Genie 4 produced in about a minute from one typed line. The creator then requested dragons and an otter character while exploring it live.</td><td width="50%" valign="top"><a href="https://x.com/bilawalsidhu/status/2115115421611249944"><img src="https://pbs.twimg.com/amplify_video_thumb/2115115284239470592/img/Kp5bqgW-LRa-S027?format=webp&amp;name=small" alt="Black triangle craft looms over desert mountains" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bilawalsidhu-249944">Black triangle craft looms over desert mountains</a></b><br><sub>Genie 4 · @bilawalsidhu · 🔖 88</sub><br>In a live Genie 4 session, the creator adds to a scene step by step around a dark triangular craft above desert hills, capturing fresh takes from new angles with changing light.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/holynski_/status/1953180527454007769"><img src="https://pbs.twimg.com/amplify_video_thumb/1953159810167521280/img/c_f7nRvBSQU7zuar?format=webp&amp;name=small" alt="Virtual stroll along a Puerto Rico hometown street" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=holynski_-007769">Virtual stroll along a Puerto Rico hometown street</a></b><br><sub>Genie 3 · @holynski_ · 🔖 86</sub><br>Genie 3 renders a sunny cobbled lane of pale colonial houses modelled on the creator&#x27;s home city, San Juan, explored from a moving first-person view.</td><td width="50%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/shlomifruchter/status/2016933375790239810"><img src="https://pbs.twimg.com/amplify_video_thumb/2016933294479388672/img/wfVzrft8oRv8CNYE?format=webp&amp;name=small" alt="Plush duck toy waddles around the house" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=shlomifruchter-239810">Plush duck toy waddles around the house</a></b><br><sub>Genie 3 · @shlomifruchter · 🔖 121</sub><br>A stuffed duck with a yellow scarf, one of the creator&#x27;s children&#x27;s toys, walks across the wooden floor as a steerable Genie character.</td><td width="50%" valign="top"><a href="https://x.com/emollick/status/2115273222061015169"><img src="https://pbs.twimg.com/amplify_video_thumb/2115272646942167040/img/2zdQ3Kb8av5H6Etz?format=webp&amp;name=small" alt="Victorian mouse at high tea, redirected live" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=emollick-015169">Victorian mouse at high tea, redirected live</a></b><br><sub>Genie 4 · @emollick · 🔖 106 · <a href="https://x.com/emollick/status/2115273222061015169">prompt ↗</a></sub><br>Genie 4 renders a dressed-up mouse on a tea table that the creator can walk around, then typed events bring in a porcupine, give the mouse wings and send it to a cup.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/jparkerholder/status/1952732999193096392"><img src="https://pbs.twimg.com/amplify_video_thumb/1952732704413290496/img/AlSTQR3-M49HugHv?format=webp&amp;name=small" alt="Playable low-sun beach walk with a dog" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jparkerholder-096392">Playable low-sun beach walk with a dog</a></b><br><sub>Genie 3 · @jparkerholder · 🔖 1.5k</sub><br>A brown dog trots over wet, glinting sand beside the sea while arrow-key presses steer the scene in real time, generated by Genie 3.</td><td width="50%" valign="top"><a href="https://x.com/GoogleLabs/status/2016974664158089425"><img src="https://pbs.twimg.com/amplify_video_thumb/2016973844368805888/img/XanYLk7KjqZoYKWO?format=webp&amp;name=small" alt="Pet photos become playable explorers at home" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=googlelabs-089425">Pet photos become playable explorers at home</a></b><br><sub>Genie 3 · @GoogleLabs · 🔖 966</sub><br>A pet photo plus a written setting turns a cat or a lizard into a character you steer around a high-rise flat, shown by Google Labs with Project Genie.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=venturetwins-568324">Playable Lantern-Lit Cavern With a Glowing Ghost</a></b><br><sub>Genie 4 · @venturetwins · 🔖 646</sub><br>Third-person exploration of a murky cavern where a lantern carrier comes across a purple light and a spectral figure, with audio from the model itself. The creator tried Genie 4 ahead of release, with one opening prompt setting the place and character and later prompts changing the world.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=googlelabs-637602">Pipe cleaner figure explores photoreal worlds</a></b><br><sub>Genie 3 · @GoogleLabs · 🔖 211</sub><br>Pipe-cleaner figures, made into characters from snapshots, move around a desk and above a city skyline in Google&#x27;s Project Genie.</td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/holynski_/status/1953882726656094622"><img src="https://pbs.twimg.com/amplify_video_thumb/1953880121984892928/img/0ItH5hUK4YLVCxQd?format=webp&amp;name=small" alt="Walking inside David&#x27;s painting The Death of Socrates" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=holynski_-094622">Walking inside David&#x27;s painting The Death of Socrates</a></b><br><sub>Genie 3 · @holynski_ · 🔖 927</sub><br>Genie 3 turns the Jacques-Louis David canvas into a space you can move through with arrow keys, backing away from and circling the figures around Socrates.</td><td width="50%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
