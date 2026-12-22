# Runway

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/runway.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=runway)

> Gen-4.5 makes 2-10 s, 720p clips from text or an image. Aleph 2.0 edits existing video of up to 30 s from written instructions.

| | |
|---|---|
| **Latest** | Gen-4.5, Aleph 2.0 |
| **Released** | 2026-05-21 |
| **Status** | Available |
| **By** | Runway |
| **Where to use** | runway.com paid plans, or API (gen4.5, aleph2) |
| **Pricing** | Plans from $12/month billed yearly; API $0.12/s (Gen-4.5), $0.28/s (Aleph 2.0) |
| **Clip length** | 2-10 s; Aleph edits up to 30 s |
| **Resolution** | 720p; Aleph up to 1080p |
| **Sound** | — |
| **Inputs** | Text only, Image to video, Video editing |

Runway's own pages disagree on whether Gen-4.5 generates sound, so test before relying on it. The platform also offers other companies' models.

## How to prompt Runway

**Formula**

```text
Text to video:
[Shot type], [camera movement]: [subject] [action] in [environment]. [Light, style, extra detail].
Image to video:
The [subject] [action]. The camera [movement]. Then [next action].
```

**Do**

- For text-to-video, lead with shot type and camera, then subject, action, setting and extra detail.
- For image-to-video, describe only motion: what the subject does and how the camera moves.
- Order events with “then” or time marks such as [00:01].
- In Aleph, open with a verb (add, remove, change, replace, re-light, re-style) and describe the result.
- Say what you want to happen rather than what you do not want.

**Avoid**

- Tight cause-and-effect chains; Runway lists effects arriving before causes as a Gen-4.5 flaw.
- API prompts over 1,000 characters.
- Re-describing what the input image already shows.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Camera first, then subject, action, place and light.**

```text
Low-angle tracking shot: a courier on a yellow bicycle weaves through a flooded market street at dawn, spray fanning from the wheels. Warm light breaks between the awnings, handheld feel.
```

**Aleph: a verb plus the result, then what stays.**

```text
Re-light the scene as late evening: the street lamps switch on and the sky turns deep blue. Keep the people, their movement and the framing as they are.
```

[Official guide ↗](https://help.runwayml.com/hc/en-us/articles/47313737321107-Text-to-Video-Prompting-Guide) · [Runway ↗](https://runway.com/research/introducing-runway-gen-4.5)

## Copy-ready prompts from official sources

### Golden retriever in a wildflower field at sunset

Gen-4.5 text-to-video: subject, action, place and light in one sentence.

```text
A golden retriever running through a field of wildflowers at sunset
```

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · © 2026 RunwayML, Inc. (MIT). Prompt strings copied unchanged from code samples in the rw-integrate-video skill at commit 16353db (since replaced); Chinese translations added.</sub>

### Bring a still to life with a gentle wind

Image-to-video: the still carries the content; add one soft motion.

```text
The scene comes to life with gentle wind
```

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · © 2026 RunwayML, Inc. (MIT). Prompt strings copied unchanged from code samples in the rw-integrate-video skill at commit 16353db (since replaced); Chinese translations added.</sub>

### Slow pan right to reveal mountains

One named camera move and what it reveals.

```text
Camera slowly pans right revealing a mountain range
```

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · © 2026 RunwayML, Inc. (MIT). Prompt strings copied unchanged from code samples in the rw-integrate-video skill at commit 16353db (since replaced); Chinese translations added.</sub>

### Restyle footage as a cartoon

Gen-4 Aleph video-to-video restyle: one instruction over existing footage.

```text
Transform into an animated cartoon style
```

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · © 2026 RunwayML, Inc. (MIT). Prompt strings copied unchanged from code samples in the rw-integrate-video skill at commit 16353db (since replaced); Chinese translations added.</sub>

### Day to night at a mountain cabin

First and last frame images plus one transition sentence (the sample runs Seedance 2 through Runway).

```text
Smooth transition from day to night in a cozy mountain cabin
```

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · © 2026 RunwayML, Inc. (MIT). Prompt strings copied unchanged from code samples in the rw-integrate-video skill at commit 16353db (since replaced); Chinese translations added.</sub>

## Community cases (7)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/genel_ai/status/2014611775627653487"><img src="https://pbs.twimg.com/amplify_video_thumb/2014610435547574272/img/U8Ffkvh22ChAqOw_.jpg" alt="Winter seaside road trip with a quiet heroine" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=genel_ai-653487">Winter seaside road trip with a quiet heroine</a></b><br><sub>Runway 4.5 · @genel_ai · 🔖 163</sub><br>A woman dozes in a moving car, stands on a snowy shore and gazes into the evening light under a cool film grade. Made with Runway Gen-4.5 image-to-video; the creator praises its camerawork and colour but says prompt fidelity and consistency still slip.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/MayorKingAI/status/2015893708751962176"><img src="https://pbs.twimg.com/amplify_video_thumb/2015893631841009665/img/oDNJo17BFHYYYimZ.jpg" alt="Kling 2.6 and Gen-4.5 action shots head-to-head" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mayorkingai-962176">Kling 2.6 and Gen-4.5 action shots head-to-head</a></b><br><sub>Runway 4.5 · @MayorKingAI · 🔖 174</sub><br>A soldier fleeing a blast, a fire-breathing dragon and a lightning-lit gargoyle appear in stacked comparisons of Kling 2.6 and Runway Gen-4.5. Source stills came from Nano Banana Pro, and the thread lists the prompts for all nine tests.</td><td width="33%" valign="top"><a href="https://x.com/0xInk_/status/2014248415291715716"><img src="https://pbs.twimg.com/amplify_video_thumb/2014247869830852608/img/7-O6IRwHLMTEOpmg.jpg" alt="Rider drifts a sci-fi bike across a white void" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=0xink_-715716">Rider drifts a sci-fi bike across a white void</a></b><br><sub>Runway 4.5 · @0xInk_ · 🔖 68</sub><br>A woman in a hoodie and wraparound shades leans into a futuristic motorbike as it kicks up thick dust on a seamless white stage. The eight-second shot is an early experiment with Runway Gen-4.5.</td><td width="33%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/JoelKwartler/status/1995530996960391612"><img src="https://pbs.twimg.com/amplify_video_thumb/1995530243277533184/img/dYA5H-DY4ILAQdc9.jpg" alt="Same prompts on Runway Gen-2 and Gen-4.5" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=joelkwartler-391612">Same prompts on Runway Gen-2 and Gen-4.5</a></b><br><sub>Runway 4.5 · @JoelKwartler · 🔖 78</sub><br>Stacked clips of a bird, a jogger with an apple and a passing train set Runway&#x27;s 2023 model against Gen-4.5. Both generations ran identical short text prompts, printed on screen.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/rayisdoingfilm/status/1950923736619610297"><img src="https://pbs.twimg.com/amplify_video_thumb/1950922025796513792/img/SlmG0yqiHFkL2y7n.jpg" alt="Mushroom-capped creature wanders a glowing blue forest" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rayisdoingfilm-610297">Mushroom-capped creature wanders a glowing blue forest</a></b><br><sub>Runway Aleph · @rayisdoingfilm · 🔖 347</sub><br>A round yellow creature with a mossy cap and glowing cheeks explores a bioluminescent woodland over several shots. All of it came from Runway Aleph, reusing one starting clip as the character reference.</td><td width="33%" valign="top"><a href="https://x.com/AiFreak_tool/status/2014224727603359951"><img src="https://pbs.twimg.com/amplify_video_thumb/2014222657063976960/img/qHOjoDE02028NNKp.jpg" alt="Yellow tortoise surfs a cloud past floating towers" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aifreak_tool-359951">Yellow tortoise surfs a cloud past floating towers</a></b><br><sub>Runway 4.5 · @AiFreak_tool · 🔖 53</sub><br>A cartoon tortoise with a little bird sidekick rides a cloud between brick towers hanging in the sky. The creator tried Runway Gen-4.5 right at release and felt the 3D animation was close to cinema quality.</td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/jerrod_lew/status/1951640088414146688"><img src="https://pbs.twimg.com/amplify_video_thumb/1951639907081863168/img/WzIlLTaFE3Rc5tEd.jpg" alt="Aleph adds sweeping camera transitions to existing shots" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jerrod_lew-146688">Aleph adds sweeping camera transitions to existing shots</a></b><br><sub>Runway Aleph · @jerrod_lew · 🔖 251</sub><br>Side-by-side views show an explosion, a waterfall and a subway platform before and after Runway Aleph swings the camera to a new viewpoint, with no closing frame to guide it. The creator was trying out a prompt approach another user had shared.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
