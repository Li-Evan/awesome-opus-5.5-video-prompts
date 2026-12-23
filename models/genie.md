# Genie

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/genie.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=genie)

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

## Copy-ready prompts from official sources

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

## Community cases (3)

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/levelsio/status/2017058034325901809"><img src="https://pbs.twimg.com/amplify_video_thumb/2017057646117818368/img/OPUuWkP3qzoBYZYd?format=webp&amp;name=small" alt="Sailing a Dutch Ship Past 17th-Century New Amsterdam" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=levelsio-901809">Sailing a Dutch Ship Past 17th-Century New Amsterdam</a></b><br><sub>Genie 3 · @levelsio · 🔖 671</sub><br>A period sailing ship under the Dutch flag is steered freely past windmills and wooden houses, a playable take on 17th-century New Amsterdam. The creator made the opening frame in Nano Banana Pro, had someone else run it in Genie 3, and added sound afterwards.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=emollick-334084">Genie Builds a Neogothic City, Then Adds Dragons</a></b><br><sub>Genie 4 · @emollick · 🔖 356</sub><br>A first-person stroll through a grey stone city of robots and horses that Genie 4 produced in about a minute from one typed line. The creator then requested dragons and an otter character while exploring it live.</td><td width="33%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=venturetwins-568324">Playable Lantern-Lit Cavern With a Glowing Ghost</a></b><br><sub>Genie 4 · @venturetwins · 🔖 646</sub><br>Third-person exploration of a murky cavern where a lantern carrier comes across a purple light and a spectral figure, with audio from the model itself. The creator tried Genie 4 ahead of release, with one opening prompt setting the place and character and later prompts changing the world.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
