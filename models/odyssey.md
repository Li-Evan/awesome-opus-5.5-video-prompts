# Odyssey-3

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/odyssey.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=odyssey)

> Odyssey's real-time world model. Describe a scene, move through it with keys and mouse, and change what happens by typing while it runs.

| | |
|---|---|
| **Latest** | 3 |
| **Released** | 2026-10-08 |
| **Status** | Preview |
| **By** | Odyssey |
| **Where to use** | Web research preview; API |
| **Pricing** | Web preview is free |
| **Clip length** | Live; API streams up to 150 s |
| **Resolution** | 832×480; Pro 1280×720 |
| **Sound** | — |
| **Inputs** | Text only, Image to video |

Comes as Odyssey-3, Pro and Flash. The linked tips were written for Odyssey-2 Pro.

## How to prompt Odyssey-3

**Formula**

```text
[Subject] [action or state] in [environment]. [Style]. [Camera position and movement], [framing], [lens]. [Lighting].
```

**Do**

- Open with subject, action and environment, plus style, camera and lighting.
- Mid-stream, describe a state ("is wearing glasses"), not a one-off action.

**Avoid**

- Mid-stream action verbs like "puts on glasses"; the action can loop.

[Official guide ↗](https://documentation.api.odyssey.systems/interaction-tips) · [Odyssey-3 ↗](https://odyssey.systems/meet-odyssey-3)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Sleeping cat script with timed wake-up prompts

A script for an offline simulation job: a starting prompt, then timed interaction prompts that change the scene partway through.

```text
prompt: "A cat sleeping on a couch"
portrait: true
duration: 10s

interactions:
  - time: 3s
    prompt: "The cat wakes up and looks around"
  - time: 6s
    prompt: "The cat stretches and yawns"
```

<sub>[Odyssey Python client examples](https://github.com/odysseyml/odyssey-python-client-example/blob/0236dd738551f1fa584b9092fe019e74c38ed313/simulate/main.py#L515) · [MIT](https://github.com/odysseyml/odyssey-python-client-example/blob/0236dd738551f1fa584b9092fe019e74c38ed313/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Robot dance script with two timed moves

The image-to-video version of the script: an input picture, a first action and two timed moves.

```text
image: ./robot.jpg
prompt: "Robot starts dancing"
portrait: false
duration: 10s
output: robot_dance.mp4

interactions:
  - time: 3s
    prompt: "Robot does a spin move"
  - time: 6s
    prompt: "Robot strikes a dramatic pose"
```

<sub>[Odyssey Python client examples](https://github.com/odysseyml/odyssey-python-client-example/blob/0236dd738551f1fa584b9092fe019e74c38ed313/headless/main.py#L331) · [MIT](https://github.com/odysseyml/odyssey-python-client-example/blob/0236dd738551f1fa584b9092fe019e74c38ed313/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (6)

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/odysseyml/status/2111589148146749616"><img src="https://pbs.twimg.com/amplify_video_thumb/2111589052428500992/img/CH3YgAYosD6Iyh_Y?format=webp&amp;name=small" alt="Fruit fly brain flies through an imagined harbor" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=odysseyml-749616">Fruit fly brain flies through an imagined harbor</a></b><br><sub>Odyssey-3 · @odysseyml · 🔖 6.9k</sub><br>Odyssey wired a fruit fly brain into its Odyssey-3 world model so the insect roams generated scenery on its own. In this clip it cruises over a sunny harbor full of moored boats, with the fly shown in a corner inset.</td><td width="50%" valign="top"><a href="https://x.com/odysseyml/status/2108238380509323436"><img src="https://pbs.twimg.com/amplify_video_thumb/2108238087646248960/img/HATBq77ObTurHJJX?format=webp&amp;name=small" alt="Exploring everyday scenes with live keyboard control" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=odysseyml-323436">Exploring everyday scenes with live keyboard control</a></b><br><sub>Odyssey-3 · @odysseyml · 🔖 144</sub><br>A toddler crossing a city street, first-person hands rolling dough, a car door swung open and a child on a sunken trampoline all respond to the key presses shown on screen. Odyssey says Odyssey-3 creates such interactive places from a prompt, live.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/odysseyml/status/2115558130302267799"><img src="https://pbs.twimg.com/amplify_video_thumb/2115534074559565824/img/GrMZueDujXJ-224L?format=webp&amp;name=small" alt="Steering a rabbit, a dog and a shark dive live" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=odysseyml-267799">Steering a rabbit, a dog and a shark dive live</a></b><br><sub>Odyssey-3 · @odysseyml · 🔖 88</sub><br>A long reel where on-screen keys drive generated scenes: a toddler on a sidewalk, an open car door, a shark seen from inside a dive cage, a rabbit in a park, a small striped animal at a hollow and a dog on a busy beach. It was posted to show Odyssey-3&#x27;s gains in physical accuracy.</td><td width="50%" valign="top"><a href="https://x.com/odysseyml/status/2108238382157767163"><img src="https://pbs.twimg.com/amplify_video_thumb/2108231202343899136/img/Z-mP3Hl-kdZe-nPz?format=webp&amp;name=small" alt="An AI agent pursues goals inside generated scenes" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=odysseyml-767163">An AI agent pursues goals inside generated scenes</a></b><br><sub>Odyssey-3 · @odysseyml · 🔖 39</sub><br>On-screen objectives tell an agent to pick up a green cube, push a box into a blue square, put a blue ball in a yellow bowl, swim to a green ring and walk between cones. It steers with keys while Odyssey-3 generates each scene around its actions.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/cfryant/status/2108718750534963548"><img src="https://pbs.twimg.com/amplify_video_thumb/2108718267296624640/img/dz4lyImpYTjbJEII?format=webp&amp;name=small" alt="Endless drawers of 90s relics in a world model" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cfryant-963548">Endless drawers of 90s relics in a world model</a></b><br><sub>Odyssey-3 · @cfryant · 🔖 14 · <a href="https://x.com/cfryant/status/2108718750534963548">prompt ↗</a></sub><br>A keyboard-steered, first-person Odyssey-3 session where wooden drawers full of tangled cables, game cartridges and old handhelds keep sliding open. The scenario casts the player as a giant hand with no body, rummaging forever.</td><td width="50%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/odysseyml/status/2108238388327592009"><img src="https://pbs.twimg.com/amplify_video_thumb/2108235797094940674/img/VczZfZMOXvYWNDyN?format=webp&amp;name=small" alt="Playing a koala, dragon and beaver live" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=odysseyml-592009">Playing a koala, dragon and beaver live</a></b><br><sub>Odyssey-3 · @odysseyml · 🔖 21</sub><br>Keyboard input steers playful generated scenes: a koala wading in a rocky pond, a red convertible on a city street, a giant yellow plush creature among fountains, a teal baby dragon on a wooden deck and a beaver beside a misty lake, all produced on the fly by Odyssey-3.</td><td width="50%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
