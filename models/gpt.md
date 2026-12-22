# GPT

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/gpt.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=gpt)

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

## Community cases (11)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/pradeepXkapoor/status/2131778739776401645"><img src="https://pbs.twimg.com/amplify_video_thumb/2131777901209272320/img/xZNtNEXYXfRhn7RQ.jpg" alt="Paper-craft boat voyage past a lantern bridge" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=pradeepxkapoor-401645">Paper-craft boat voyage past a lantern bridge</a></b><br><sub>GPT 6.3 · @pradeepXkapoor · 🔖 1.1k</sub><br>A red paper boat drifts down a layered-paper river, under a lantern-strung bridge and into a toy town where a child raises a star, rendered in code by GPT 6.3 Astra. The creator says no Blender or imported assets were used.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/CrazyKaomei/status/2132311549654229183"><img src="https://pbs.twimg.com/amplify_video_thumb/2132311014675013632/img/fCpllU9ATmAB4L6D.jpg" alt="Code-only montage in popular explainer channel styles" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=crazykaomei-229183">Code-only montage in popular explainer channel styles</a></b><br><sub>GPT 6.3 · @CrazyKaomei · 🔖 270</sub><br>A quick mix jumps from an electric motor diagram to a fleet of ancient ships and a sci-fi cargo craft, each drawn like a different explainer channel. It demos the creator&#x27;s open-source explainer skill, rendered purely with code by GPT-6.3 Astra.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/gabrielchua/status/2131510090822029437"><img src="https://pbs.twimg.com/amplify_video_thumb/2131508087584690176/img/lScYyT6puw6QFeeZ.jpg" alt="A butterfly travels from blossom to orbit" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gabrielchua-029437">A butterfly travels from blossom to orbit</a></b><br><sub>GPT 6.3 · @gabrielchua · 🔖 433</sub><br>Asked to greet the world, GPT-6.3 Astra follows a red butterfly from sunlit blossoms through a giant brass orrery to a swarm above Earth&#x27;s night side. The creator says it took a single attempt and posted the prompt.</td><td width="33%" valign="top"><a href="https://x.com/j4kcdq/status/2131519395314925694"><img src="https://pbs.twimg.com/amplify_video_thumb/2131507674412142592/img/e0kC2RFbm10HNOJD.jpg" alt="Ink-wash Chinese dragon flying through misty peaks" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=j4kcdq-925694">Ink-wash Chinese dragon flying through misty peaks</a></b><br><sub>GPT 6.3 · @j4kcdq · 🔖 256</sub><br>A dark dragon with golden horns sweeps out of ink-painted mountains under a red sun, its body curling like a single thick brush stroke. The creator says GPT-6.3 Astra made it purely with code.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/Mulight/status/2132084621676630219"><img src="https://pbs.twimg.com/amplify_video_thumb/2132083896292696065/img/1gZteBCXNKwR3Heg.jpg" alt="Suzhou drone shot rebuilt as a Blender scene" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mulight-630219">Suzhou drone shot rebuilt as a Blender scene</a></b><br><sub>GPT 6.3 · @Mulight · 🔖 208</sub><br>A split screen sets real dusk footage of Suzhou&#x27;s Gate of the Orient above a 3D version that follows the same flight path. The creator says Codex got only that clip, and GPT-6.3 rebuilt the scene and camera move in Blender in a little over ten minutes.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Dimillian/status/2132850781275505054"><img src="https://pbs.twimg.com/amplify_video_thumb/2132850451800285184/img/QDinj2zTl_0TVlhw.jpg" alt="Indoor swimming pool with convincing underwater views" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dimillian-505054">Indoor swimming pool with convincing underwater views</a></b><br><sub>GPT 6.3 · @Dimillian · 🔖 192</sub><br>A float-filled indoor pool is seen from the deck, at water level and from underwater looking up. The creator says GPT-6.3 Astra studied reference clips for movement on land and in water, and underwater photography for the shader.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/BlendiByl/status/2134358303241384348"><img src="https://pbs.twimg.com/amplify_video_thumb/2134353920612823040/img/Lszzb151mZaIdzWI.jpg" alt="AI video clips rebuilt as rigged 3D creatures" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=blendibyl-384348">AI video clips rebuilt as rigged 3D creatures</a></b><br><sub>GPT 6.3 · @BlendiByl · 🔖 1.3k</sub><br>A dragon, a spider-like creature and a gloved fist move in a playable demo, with AI footage shown beside its 3D version. The creator made reference footage in Kling 4.5 as well as Seedance 2.6, then had GPT-6.3 Astra rebuild each movement on 3D rigs one frame at a time.</td><td width="33%" valign="top"><a href="https://x.com/mattshumer_/status/2131474253505573013"><img src="https://pbs.twimg.com/amplify_video_thumb/2131474037519921152/img/wh2qEhDb9W9OmStM.jpg" alt="First-person demolition game with collapsing city buildings" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mattshumer_-573013">First-person demolition game with collapsing city buildings</a></b><br><sub>GPT 6.3 · @mattshumer_ · 🔖 10.9k</sub><br>Gameplay from a first-person shooter where explosive shots tear chunks out of office blocks above a wet city street. The creator says GPT-6.3 Astra built the game in a single attempt and links a playable version.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=re7_ai-497137">HD-2D pixel RPG with lantern towns and boss fights</a></b><br><sub>GPT 6.3 · @Re7_AI · 🔖 1.7k</sub><br>Pixel heroes walk through a lantern-lit town and a glowing forest, then fight a boss with a turn-order bar on screen. The creator says the playable game took two days with no prior Godot experience, built with GPT-6.3 Astra and Nano Banana 3.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rionaifantasy-702027">Submarine adventure game with giant sea monsters</a></b><br><sub>GPT 6.3 · @rionaifantasy · 🔖 10</sub><br>A trailer for a browser 3D game based on Jules Verne&#x27;s submarine novel: brass instruments on board, a sea serpent in shafts of light and a mech firing at a huge beast. Over 17 days the creator combined GPT 6.3 Astra with Opus 5.6, Gemini 4 and Tripo to make it.</td><td width="33%" valign="top"><a href="https://x.com/benwerner/status/2133045441348440513"><img src="https://pbs.twimg.com/amplify_video_thumb/2133043359346511872/img/_sHsc99oSbyka3mv.jpg" alt="Rifle soldier animated using AI video as mocap" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=benwerner-440513">Rifle soldier animated using AI video as mocap</a></b><br><sub>GPT · @benwerner · 🔖 957</sub><br>A soldier model aims and shifts stance with a rifle on a bare test range. Instead of using a mocap suit, the creator generated motion clips with Seedance 2.5 and pointed Astra at an open-source RGB mocap tool.</td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
