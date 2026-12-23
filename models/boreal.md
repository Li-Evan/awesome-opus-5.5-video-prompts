# Boreal

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/boreal.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=boreal)

> Creatify's ad-focused video model, post-trained on MiniMax H3. It makes 1–15 s clips with sound from text, first and last frames, or reference images, video and audio.

| | |
|---|---|
| **Latest** | H3 |
| **Released** | 2026-09-28 |
| **Status** | Available |
| **By** | Creatify |
| **Where to use** | Creatify and its API |
| **Pricing** | $0.04 / $0.12 / $0.26 per s (768p/1088p/2K) |
| **Clip length** | 1–15 s (default 10) |
| **Resolution** | 768p, 1088p, 2K |
| **Sound** | Dialogue and sound |
| **Inputs** | Text only, Image to video, Multiple references |

The older Boreal model runs up to 60 s at 720p for about 1 cent a second. On the API, any request with reference images or videos costs about 4x more.

## How to prompt Boreal

**Formula**

```text
[Subject] [action]. Camera: [movement]. [Speaker] says "[line]". Sound: [effects].
```

**Do**

- Describe the subject, action, camera and any dialogue or sound.
- With references, name them by type and order: Image 1, Video 1, Audio 1.
- Prompts are rewritten for ads by default; set prompt_enhancement to general or none for other work.

[Official guide ↗](https://docs.creatify.ai/api-documentation/boreal/model-boreal-h3) · [Boreal ↗](https://labs.creatify.ai/models/boreal-h3)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Keep a web page perfectly still on screen

For showing a real web page in an ad, a long list of what must not happen keeps the interface untouched.

```text
flat, perfectly static screen capture of this exact page; nothing moves or changes; no people, no room, no reflections, no added graphics, no cursor, no typing
```

<sub>[Creatify ad agent skill](https://github.com/creatify-ai/creatify-ad-agent-skill/blob/28517ce4e5e83eacaaacf34239bb3db2bd008dcb/ad-agent/skills/ad-agent/references/product-fidelity.md?plain=1#L13) · [MIT](https://github.com/creatify-ai/creatify-ad-agent-skill/blob/28517ce4e5e83eacaaacf34239bb3db2bd008dcb/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Dolly push-in that never moves the product

A product-motion template: move the camera, not the product, and name the detail to push toward (&lt;detail> is a slot).

```text
Smooth continuous dolly push-in toward <detail>, visible parallax, the product itself does not move or change
```

<sub>[Creatify ad agent skill](https://github.com/creatify-ai/creatify-ad-agent-skill/blob/28517ce4e5e83eacaaacf34239bb3db2bd008dcb/ad-agent/skills/ad-agent/references/dynamism.md?plain=1#L17) · [MIT](https://github.com/creatify-ai/creatify-ad-agent-skill/blob/28517ce4e5e83eacaaacf34239bb3db2bd008dcb/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (3)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Creatify_Labs/status/2105345755590644058"><img src="https://pbs.twimg.com/amplify_video_thumb/2105345684694331392/img/b81cV-6i8qv-glxa?format=webp&amp;name=small" alt="Boreal-H3 launch film made with Creatify&#x27;s ad agent" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=creatify_labs-644058">Boreal-H3 launch film made with Creatify&#x27;s ad agent</a></b><br><sub>Boreal H3 · @Creatify_Labs · 🔖 180</sub><br>A 46-second launch film with title cards: a wingsuit dive, a splashing perfume bottle, a drifting red sports car, leggings ads built from flat product photos, a camera lens pulled apart, one young man across kitchen shots and a building going from day to night. Near the end it shows the agent chat that produced it, then a &quot;Your turn&quot; card.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Creatify_Labs/status/2105345835211030741"><img src="https://pbs.twimg.com/amplify_video_thumb/2105345792877948928/img/1zeNYMmayCtNbU2v?format=webp&amp;name=small" alt="Wingsuit jump that ends with a hot dog" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=creatify_labs-030741">Wingsuit jump that ends with a hot dog</a></b><br><sub>Boreal H3 · @Creatify_Labs · 🔖 5</sub><br>In one 14-second take, a man jumps off a cliff in a wingsuit, flies low between sailboats and yachts, lands on a busy beach, walks to a food cart and bites into a hot dog.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Creatify_Labs/status/2100366073644433875"><img src="https://pbs.twimg.com/amplify_video_thumb/2100365724044943360/img/pKhDS3iRP3YQMh61?format=webp&amp;name=small" alt="Duckling in a blue jacket explores the world" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=creatify_labs-433875">Duckling in a blue jacket explores the world</a></b><br><sub>Boreal · @Creatify_Labs · 🔖 4</sub><br>A tiny duckling in a blue jacket goes from a windowsill to a wicker basket, waddles down a dirt path past a backpack, paddles a tub across a pond and ends up gnawing a long fry in a diner. A Boreal showcase from its maker.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
