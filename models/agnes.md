# Agnes Video

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/agnes.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=agnes)

> Video model from Agnes AI, built by Singapore's Sapiens Technology. 3.0 Preview is text-to-video only, up to 15 s at 1080p with sound; 2.5 also takes frames and references.

| | |
|---|---|
| **Latest** | 3.0 Preview |
| **Released** | 2026-12 |
| **Status** | Preview |
| **By** | Agnes AI |
| **Where to use** | Agnes API |
| **Pricing** | API $0.08 per s (3.0); from $0.025 (2.5) |
| **Clip length** | 3.0: up to 15 s; 2.5: 4–12 s |
| **Resolution** | 3.0: 1080p; 2.5: 720p–2K |
| **Sound** | Generated with the video |
| **Inputs** | Text only, Image to video, Multiple references |

Artificial Analysis lists 3.0 as built on MiniMax H3 and 2.5 on LTX-2.5. The prompt guide is for 2.5.

## How to prompt Agnes Video

**Formula**

```text
[Subject and setting]. [Action and change]. Camera: [move or shot size]. Style: [light, color, mood]. Sound: [ambience or action sounds]. Keep [what must not change].
```

**Do**

- Write in order: subject and setting, action, camera, style, sound, what must stay the same.
- Name the camera move or shot size: push, pan, tracking, fixed.
- In reference mode, name each file and its job, e.g. "Use <Picture 1> as the character reference."

**Avoid**

- Uploading references without saying how to use them.

[Official guide ↗](https://wiki.agnes-ai.com/en/docs/agnes-video-25) · [Agnes Video ↗](https://platform.agnes-ai.com)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Small sailboat on a calm sunset lake

The model's quick-start prompt: a subject, a place and a time of day in one line.

```text
A small sailboat crossing a calm lake at sunset.
```

<sub>[Agnes Video 2.0 model card](https://huggingface.co/Agnes-AI/Agnes-Video-2.0-MoE/blob/96782683494d011586f62873c87f90449f9a6c99/README.md?code=true#L76) · [Apache-2.0](https://huggingface.co/Agnes-AI/Agnes-Video-2.0-MoE/blob/96782683494d011586f62873c87f90449f9a6c99/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (15)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2133860233831387460"><img src="https://pbs.twimg.com/amplify_video_thumb/2133860173068529664/img/7Po2YzBL1eKMX-1_?format=webp&amp;name=small" alt="A passing rain shower across Singapore" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-387460">A passing rain shower across Singapore</a></b><br><sub>Agnes Video 3.0 Preview · @agnesai_sapiens · 🔖 2</sub><br>A 30-second short about home, set on a rainy day in Singapore: a red umbrella, a bus splashing through puddles, a food centre, coffee being poured, shophouses, a train, Marina Bay and an older couple by the water. Agnes 3.0 Pro directed it and Agnes Video 3.0 Preview generated the scenes.</td><td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2068197212673151426"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2068197188585340928/pu/img/0PMq2r6UJV3ZHidw?format=webp&amp;name=small" alt="Opened book floods an old library with light" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-151426">Opened book floods an old library with light</a></b><br><sub>Agnes Video 2.0 · @agnesai_sapiens · 🔖 1</sub><br>A boy at a desk handles a huge dusty volume, and golden light spreads outward until the shelves around him glow. Made with Agnes Video 2.0.</td><td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2064573341441155170"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2064573319903322112/pu/img/ZiQeXv1A8r8JGqz0?format=webp&amp;name=small" alt="Two men chat over a map on a sidewalk" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-155170">Two men chat over a map on a sidewalk</a></b><br><sub>Agnes Video 2.0 · @agnesai_sapiens · 🔖 5</sub><br>Two men stand face to face on a busy pavement while one holds a paper map. The Agnes team uses it to show spoken lines and mouth movement in Agnes Video 2.0.</td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2071138894549008398"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2071138868238188544/pu/img/r2w9G_t3VM7Yq1XK?format=webp&amp;name=small" alt="Surfer rides inside a barrel, camera following" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-008398">Surfer rides inside a barrel, camera following</a></b><br><sub>Agnes Video 2.5 · @agnesai_sapiens · 🔖 3</sub><br>A surfer catches a wave and threads through its curling tube while the viewpoint travels with them. Posted by the Agnes team for Agnes Video 2.5 Preview.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2065660491360256508"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2065660469889613824/pu/img/hFEPi9B_1nYA1JKb?format=webp&amp;name=small" alt="Tree frog turns on a stem to face the camera" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-256508">Tree frog turns on a stem to face the camera</a></b><br><sub>Agnes Video 2.0 · @agnesai_sapiens · 🔖 3</sub><br>A nature-documentary style close-up: a green tree frog perched on a brown stem beside a broad leaf turns from profile to face the lens as the view moves closer, against a soft green blur. An Agnes Video 2.0 sample from the Agnes team.</td><td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2066747668341129279"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2066747646191038464/pu/img/bAju6QTXSXR-WyYD?format=webp&amp;name=small" alt="One street jumps from past to future" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-129279">One street jumps from past to future</a></b><br><sub>Agnes Video 2.0 · @agnesai_sapiens · 🔖 1</sub><br>A continuous time journey along one street, from a market with carts and smoking chimneys to modern traffic and billboards and on to a future city. Made with Agnes Video 2.0.</td><td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2072209311640522886"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2072209281613459456/pu/img/Z7h5R-jz7JRRBQb2?format=webp&amp;name=small" alt="Snow leopard springs off a frozen ridge" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-522886">Snow leopard springs off a frozen ridge</a></b><br><sub>Agnes Video 2.5 Preview · @agnesai_sapiens · ♥ 17</sub><br>Close on a snow leopard&#x27;s amber eyes and frosted paw among lichen-covered rocks, then a long leap off a snowy ridge with blue mountains behind, and paws landing in powder snow. The clip ends on a promo card for the Agnes API.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2072609721559777717"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2072609697887117312/pu/img/aMaWA6mxr66R5FHC?format=webp&amp;name=small" alt="Wild horses wade through an autumn forest stream" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-777717">Wild horses wade through an autumn forest stream</a></b><br><sub>Agnes Video 2.5 · @agnesai_sapiens · ♥ 7</sub><br>A dark bay horse pushes past the leaves and steps into a shallow creek among autumn trees, with others nearby. The Agnes team presents it as a water and motion test of Agnes Video 2.5 Preview.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2068559599616004477"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2068559578942357504/pu/img/m-_MYGY4-qOmSaRp?format=webp&amp;name=small" alt="Vintage suitcase opens into a miniature airport" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-004477">Vintage suitcase opens into a miniature airport</a></b><br><sub>Agnes Video 2.0 · @agnesai_sapiens · ♥ 2</sub><br>Inside an old suitcase sits a tiny airport with terminals, a control tower, aircraft and travellers, and the camera moves in among them. Made with Agnes Video 2.0.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2072953434681008367"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2072953408902860801/pu/img/pD1hH1u4ke3C4FOa?format=webp&amp;name=small" alt="Fawn walks toward camera through a mushroom forest" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-008367">Fawn walks toward camera through a mushroom forest</a></b><br><sub>Agnes Video 2.5 · @agnesai_sapiens · ♥ 17</sub><br>One unbroken 3D-animated shot of a spotted fawn stepping among mushrooms in shafts of sunlight until it is close to the lens, posted by the Agnes team for Agnes Video 2.5 Preview.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/agnesai_sapiens/status/2070837389946200316"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2070837363920523264/pu/img/w5gVCSA3hhn6sJf0?format=webp&amp;name=small" alt="Two cats cook dinner in a home kitchen" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-200316">Two cats cook dinner in a home kitchen</a></b><br><sub>Agnes Video 2.5 Preview · @agnesai_sapiens · 🔖 2</sub><br>A vertical clip in which an orange tabby in a tomato-print apron stirs noodles beside a fluffy white cat, chops carrots with a kitchen knife and tastes the soup with its eyes shut. It ends on a promo card for the Agnes API.</td><td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2068938993257881846"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2068938967962009600/pu/img/fIlHtNta2ZD_0NVX?format=webp&amp;name=small" alt="Dandelion seeds drift off and become butterflies" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-881846">Dandelion seeds drift off and become butterflies</a></b><br><sub>Agnes Video 2.0 · @agnesai_sapiens · 🔖 2</sub><br>Wind strips a dandelion head in a backlit meadow, and the floating tufts gradually turn into pale butterflies. Made with Agnes Video 2.0.</td><td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2067472438523253077"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2067472417430102016/pu/img/8bY4DXI0ru8Gq6JE?format=webp&amp;name=small" alt="Painted lady steps out of her gilded frame" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-253077">Painted lady steps out of her gilded frame</a></b><br><sub>Agnes Video 2.0 · @agnesai_sapiens · ♥ 1</sub><br>A classical museum portrait of a woman and her page starts to move, and she pushes past the gold frame into the real room. Made with Agnes Video 2.0.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2065298100613214675"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2065298079939436544/pu/img/T6bvDX976Nx0pjCi?format=webp&amp;name=small" alt="Ginger kitten peeks out of a denim pocket" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-214675">Ginger kitten peeks out of a denim pocket</a></b><br><sub>Agnes Video 2.0 · @agnesai_sapiens · 🔖 11</sub><br>A ginger kitten peeks out of a denim jacket pocket, looks around, then lifts a small red heart with its paws. The Agnes team posted it as a sample from Agnes Video 2.0.</td><td width="33%" valign="top"><a href="https://x.com/agnesai_sapiens/status/2071488398687154331"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2071488372296589312/pu/img/kLAFHrAdXc7FjJef?format=webp&amp;name=small" alt="Knife halves an avocado on a wooden board" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=agnesai_sapiens-154331">Knife halves an avocado on a wooden board</a></b><br><sub>Agnes Video 2.5 · @agnesai_sapiens · 🔖 2</sub><br>A kitchen sequence follows a single avocado from resting whole on a wooden board, through a close-up of the blade pressing into its bumpy skin, to two open halves. The Agnes team shares it for Agnes Video 2.5 Preview.</td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
