# Mochi

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/mochi.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=mochi)

> Genmo's 10B open text-to-video model from 2024. The official repos are no longer public and Genmo has moved to robotics; repackaged weights remain on Hugging Face.

| | |
|---|---|
| **Latest** | 1 preview |
| **Released** | 2024-10-22 |
| **Status** | Retired |
| **By** | Genmo |
| **Where to use** | Official repos gone; ComfyUI's repackaged weights on Hugging Face |
| **Pricing** | Free (Apache 2.0) |
| **Clip length** | Up to 5.4 s |
| **Resolution** | 480p, 30 fps |
| **Sound** | None |
| **Inputs** | Text only |

Genmo Playground has closed; downloads end December 28, 2026 (PST). 'Mochi 2' is a robot world model, not a video generator.

## How to prompt Mochi

**Avoid**

- Don't ask for animation or cartoon styles.
- Don't ask for extreme motion; it can warp.

[Mochi ↗](https://www.genmo.ai/blog/mochi-1-a-new-sota-in-open-text-to-video)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Chameleon eye close-up as its skin shifts

Extreme close-up that names the change to show (skin shifting colour) and a resolution tag.

```text
Close-up of a chameleon's eye, with its scaly skin changing color. Ultra high resolution 4k.
```

<sub>[Hugging Face Diffusers Mochi docs](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/docs/source/en/api/pipelines/mochi.md?plain=1#L91) · [Apache-2.0](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Elephant parade seen from above the savannah

Documentary aerial: say it is aerial, what moves and that the landscape should show too.

```text
An aerial shot of a parade of elephants walking across the African savannah. The camera showcases the herd and the surrounding landscape.
```

<sub>[Hugging Face Diffusers Mochi docs](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/docs/source/en/api/pipelines/mochi.md?plain=1#L144) · [Apache-2.0](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Hand tossing a lemon over a wooden bowl

One small hand action, then every prop, the backdrop colour and the light, like a product still life.

```text
A hand with delicate fingers picks up a bright yellow lemon from a wooden bowl filled with lemons and sprigs of mint against a peach-colored background. The hand gently tosses the lemon up and catches it, showcasing its smooth texture. A beige string bag sits beside the bowl, adding a rustic touch to the scene. Additional lemons, one halved, are scattered around the base of the bowl. The even lighting enhances the vibrant colors and creates a fresh, inviting atmosphere.
```

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/demos/gradio_ui.py#L17) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · Prompts copied unchanged from the demo script and the LoRA example configs. Genmo's own repository (genmoai/mochi) is no longer public, so the links point to the same commit kept in its fork network. © 2024 Genmo, Apache-2.0. · [▶ Sample clip](https://cdn-uploads.huggingface.co/production/uploads/647d3f9683cdb93baf76f963/83xA9RMgF4Rx3M1P-deav.mp4)</sub>

### Porcelain teacup shattering on marble

Calm setup, then one sudden verb; a sample prompt from the repository's effect-LoRA config.

```text
A delicate porcelain teacup sits on a marble countertop. The teacup suddenly shatters into hundreds of white ceramic shards that scatter through the air. The scene is bright and crisp with dramatic lighting.
```

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/demos/fine_tuner/configs/lora.yaml#L50) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · Prompts copied unchanged from the demo script and the LoRA example configs. Genmo's own repository (genmoai/mochi) is no longer public, so the links point to the same commit kept in its fork network. © 2024 Genmo, Apache-2.0.</sub>

### Porcelain teacup crumbling into powder

Same cup as the shatter prompt, but 'begins to crumble' turns a burst into a slow dissolve.

```text
A delicate porcelain teacup sits on a marble countertop. The ceramic structure begins to crumble into a fine, chalk-like powder, breaking down into countless microscopic white particles that drift upward in graceful patterns. The scene is bright and crisp with dramatic lighting illuminating the cloud of porcelain dust.
```

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/contrib/modal/lora.yaml#L50) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · Prompts copied unchanged from the demo script and the LoRA example configs. Genmo's own repository (genmoai/mochi) is no longer public, so the links point to the same commit kept in its fork network. © 2024 Genmo, Apache-2.0.</sub>

### Snow globe exploding

Lists what flies out (glass, water, fake snow) and asks for high-speed photography.

```text
A pristine snowglobe featuring a winter scene sits peacefully. The globe violently explodes, sending glass, water, and glittering fake snow in all directions. The scene is captured with high-speed photography.
```

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/demos/fine_tuner/configs/lora.yaml#L46) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · Prompts copied unchanged from the demo script and the LoRA example configs. Genmo's own repository (genmoai/mochi) is no longer public, so the links point to the same commit kept in its fork network. © 2024 Genmo, Apache-2.0. · [▶ Sample clip](https://replicate.delivery/xezq/CfKnavergFottkJmh9Qzizc82XSjm3e081aoeETAyMEsSGcPB/output.mp4)</sub>

### Pocket watch bursting into gears

Names the parts that fly apart and fixes a warm brass colour palette.

```text
A vintage pocket watch ticks quietly on an antique desk. Suddenly, it explodes into gears, springs and metal fragments that scatter through the air. The scene is richly detailed with warm, brass tones.
```

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/demos/fine_tuner/configs/lora.yaml#L47) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · Prompts copied unchanged from the demo script and the LoRA example configs. Genmo's own repository (genmoai/mochi) is no longer public, so the links point to the same commit kept in its fork network. © 2024 Genmo, Apache-2.0.</sub>

### Cello decaying into sawdust

Describes the breakdown in stages: wood, then body, then strings, under a single spotlight.

```text
A cello is propped up against a wall, a single spotlight illuminating it. The wooden surface begins to decay into fine sawdust, the instrument gradually breaking apart as its form disintegrates into a cloud of earthen particles. The strings unravel into delicate fibers that float amidst the swirling wooden dust. The scene is vibrant and colorful.
```

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/contrib/modal/lora.yaml#L48) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · Prompts copied unchanged from the demo script and the LoRA example configs. Genmo's own repository (genmoai/mochi) is no longer public, so the links point to the same commit kept in its fork network. © 2024 Genmo, Apache-2.0.</sub>

## Community cases (5)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/genmoai/status/1848762405779574990"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1848745801926795264/pu/img/ONMVPClUBWNoHmDu?format=webp&amp;name=small" alt="Mochi 1 Preview Launch Reel" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=genmoai-574990">Mochi 1 Preview Launch Reel</a></b><br><sub>Mochi 1 preview · @genmoai · 🔖 1.6k</sub><br>A fast montage of separate photoreal clips: a fur-clad traveller on sea ice, a woman in red among lanterns, a swimmer with sharks, a lava crater, desert dunes, animals and a campfire. Genmo posted it as the launch reel for the open-source Mochi 1 preview.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=KNJ31GwCHKs"><img src="https://i.ytimg.com/vi/KNJ31GwCHKs/maxresdefault.jpg" alt="A Whole City Runs Home to Create" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-knj31gwchks">A Whole City Runs Home to Create</a></b><br><sub>Mochi 1 preview · @AiFicFac</sub><br>Office workers, a police officer, a builder, a nurse and a waitress sprint through city streets until a crowd floods an avenue beneath a Genmo Mochi 1 card. AI Fiction Factory&#x27;s short plays on the idea that everyone is rushing to make videos with the new model.</td><td width="33%" valign="top"><a href="https://x.com/genmoai/status/1901768522495037650"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1901768376818823168/pu/img/pbY_zdWOpN5NVoip?format=webp&amp;name=small" alt="Steaming stew and crusty bread by candlelight" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=genmoai-037650">Steaming stew and crusty bread by candlelight</a></b><br><sub>Mochi 1 · @genmoai · ♥ 3</sub><br>Steam curls off a bowl of stew beside a torn loaf while candles glow in the background. Genmo posted it as a St. Patrick&#x27;s Day clip rendered with Mochi v1.</td><td width="33%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/genmoai/status/1968696629059297558"><img src="https://pbs.twimg.com/amplify_video_thumb/1968694438944710659/img/MZwqjeL_CYNu3njn?format=webp&amp;name=small" alt="Bumblebee working a sunflower in tight macro" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=genmoai-297558">Bumblebee working a sunflower in tight macro</a></b><br><sub>Mochi · @genmoai · 🔖 11</sub><br>A close-up stays on a bumblebee busy across a bright sunflower head, with fine floret texture and small body movements. Genmo shared it alongside a minor Mochi update.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/genmoai/status/1871809405865631833"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1871809107885449216/pu/img/C8VKwK-N5WDRfCsA?format=webp&amp;name=small" alt="Crocheted Christmas Characters Dance in Snow" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=genmoai-631833">Crocheted Christmas Characters Dance in Snow</a></b><br><sub>Mochi 1 preview · @genmoai · 🔖 1</sub><br>Crochet-style elves, a Santa by a campfire, red-nosed reindeer, a white bear and a green doll in a Genmo sweater sway and dance on small holiday sets. Genmo posted it as a Christmas greeting made with Mochi.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
