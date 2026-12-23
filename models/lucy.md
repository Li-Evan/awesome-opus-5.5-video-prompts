# Lucy

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/lucy.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=lucy)

> Decart's real-time video editor. Type what to swap, add or restyle, optionally with a reference image, and it changes a live 720p video.

| | |
|---|---|
| **Latest** | 2.6 |
| **Released** | 2026-11-05 |
| **Status** | Available |
| **By** | Decart |
| **Where to use** | Decart API; free credits for new accounts |
| **Pricing** | Live $0.02 per s (fast $0.04); video jobs $0.04 per s |
| **Clip length** | Real-time stream |
| **Resolution** | 720p |
| **Sound** | — |
| **Inputs** | Video editing, Multiple references |

Prompt enhancement is on by default, and self-anchoring keeps long sessions from drifting. The lucy-latest ID points to 2.6.

## How to prompt Lucy

**Formula**

```text
[Command] [edit target] [change]. The output will show [the result], [one or two things already in the video].
```

**Do**

- Start with a command: Substitute (people), Swap (clothes), Set the background, Add, Replace, Remove or Restyle; then the target and change.
- Give visible details: color, material, quantity, placement.
- Keep it short: about 750 English characters fit, often fewer in other languages.
- Keep the thing you are editing visible, well lit and easy to tell apart.
- With a reference image, still say what to take from it and where it goes.

**Avoid**

- Asking for a sequence of actions or a reaction at a set moment.
- Relying on mood or abstract words.

[Official guide ↗](https://docs.platform.decart.ai/models/realtime/lucy-2.6-prompting) · [Lucy ↗](https://decart.ai/lucy)

## Copy-ready prompts from official sources

### Outfit into a white satin wedding gown

After the change verb it lists fabric, fit, sleeves, hem and light, far clearer than 'change the clothes'.

```text
Change the outfit to a white wedding dress with flowing satin fabric, fitted bodice, lace sleeves, soft pleats, delicate embroidery along the neckline, subtle pearl sheen, floor-length hem, natural studio lighting, and centered composition.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/examples/basic-lucy-edit-dev.json) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT.</sub>

### Shirt into a patterned kimono

Uses the 'Change' trigger word for clothing, then names the new garment's shape and fabric.

```text
Change the shirt to a kimono with wide sleeves and patterned fabric.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L187) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT.</sub>

### Person replaced by a striped tiger

'Replace' swaps the whole subject; fur, build and eyes say what the new one looks like.

```text
Replace the person with a tiger, striped orange fur, muscular build, and glowing green eyes.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L192) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT.</sub>

### Person replaced by a 2D anime character

A style word plus a few visible traits; the new character keeps the original motion.

```text
Replace the person with an 2D anime character, big eyes, blue gown and battle scars.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L193) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT.</sub>

### Apple becomes a glowing crystal ball

An object swap at a similar size, which the guide says preserves structure best.

```text
Replace the apple with a glowing crystal ball emitting blue light.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L198) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT.</sub>

### Jacket recoloured to glossy deep red leather

A colour change written with material and finish, which helps one of the less reliable edit types.

```text
Change the jacket color to deep red leather with a glossy finish.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L203) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT.</sub>

### Add a jewelled golden crown

'Add' for a wearable prop, with its material and decoration named.

```text
Add a golden crown on the person’s head, decorated with ornate jewels.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L208) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT.</sub>

### Sunny beach turned into a snowy tundra

'Transform' changes the whole scene; the guide warns it may change the person's look too.

```text
Transform the sunny beach into a snowy tundra with falling snowflakes.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L213) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT.</sub>

### Man replaced by an alien in the same jacket

Keeping 'the same leather jacket' in the sentence holds the outfit while the body changes.

```text
Replace the man with an alien wearing the same leather jacket.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L103) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT. · [▶ Sample clip](https://github.com/user-attachments/assets/0ac94178-ce03-4e9d-9326-676fe6146bc6)</sub>

### Try on a blue denim jacket

The official 'Substitute' pattern: what to replace, then the garment's colour, material and fit.

```text
Substitute the current top with a classic blue denim jacket with a relaxed fit
```

<sub>[Decart virtual try-on examples](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/README.md?plain=1#L92) · [MIT](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/LICENSE) · Prompts copied unchanged from the README; they drive Lucy's real-time try-on model together with a garment image. © 2026 Decart AI, MIT.</sub>

### Try on a red plaid flannel shirt

Names pattern and fabric; 'the current top' works even when you don't know what the person wears.

```text
Substitute the current top with a red plaid flannel shirt with a relaxed fit
```

<sub>[Decart virtual try-on examples](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/README.md?plain=1#L120) · [MIT](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/LICENSE) · Prompts copied unchanged from the README; they drive Lucy's real-time try-on model together with a garment image. © 2026 Decart AI, MIT.</sub>

### Add a wide-brimmed straw hat

'Add' is for items the person isn't wearing yet, with one clear shape detail.

```text
Add a wide-brimmed straw hat to the person's head
```

<sub>[Decart virtual try-on examples](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/README.md?plain=1#L121) · [MIT](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/LICENSE) · Prompts copied unchanged from the README; they drive Lucy's real-time try-on model together with a garment image. © 2026 Decart AI, MIT.</sub>

## Community cases (4)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/DecartAI/status/2118397449978913075"><img src="https://pbs.twimg.com/amplify_video_thumb/2118397362095755264/img/aJn8mKAaZ4FkWHhp?format=webp&amp;name=small" alt="Lucy 2.6 Launch Film" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=decartai-913075">Lucy 2.6 Launch Film</a></b><br><sub>Lucy 2.6 · @DecartAI · 🔖 389</sub><br>Live webcam footage gains a chrome face mask, a coral feather jacket, a white wolf in a flower-trimmed coat and added props such as a chandelier, with side-by-side comparisons against Lucy 2.5. Decart posted it to introduce Lucy 2.6, its real-time video editing model.</td><td width="33%" valign="top"><a href="https://x.com/DecartAI/status/2019907959342370924"><img src="https://pbs.twimg.com/amplify_video_thumb/2019905651447611392/img/cCGd3_aRKunp2KWV?format=webp&amp;name=small" alt="Drag a Product Photo, Try It On Live" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=decartai-370924">Drag a Product Photo, Try It On Live</a></b><br><sub>Lucy 2.0 · @DecartAI · 🔖 2.1k</sub><br>Next to online store pages, people on webcam appear wearing the dragged-in sweaters, suits, dresses and jackets, and an office sofa turns into the white one from a listing. Decart posted it as a Lucy 2.0 real-time virtual try-on demo.</td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/semihdev/status/2085696841782374609"><img src="https://pbs.twimg.com/amplify_video_thumb/2085696441842823169/img/yBtVyFR3T8qzQ_K6?format=webp&amp;name=small" alt="Finger Frame Turns a Face Into a 3D Cartoon" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=semihdev-374609">Finger Frame Turns a Face Into a 3D Cartoon</a></b><br><sub>Lucy 2.5 · @semihdev · 🔖 117</sub><br>Fingers on a webcam form a frame around a face, and only the area inside it becomes a 3D animated-film character that follows the expressions live. Semih Kışlar made it by trying fal&#x27;s Lucy 2.5 in an open-source finger-frame app.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/thesibilev/status/2081845871973425285"><img src="https://pbs.twimg.com/amplify_video_thumb/2081845035356635137/img/aMRW_OyG3lP-bYjY?format=webp&amp;name=small" alt="Lucy Renders a Cinema 4D Viewport Live" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=thesibilev-425285">Lucy Renders a Cinema 4D Viewport Live</a></b><br><sub>Lucy 2.5 · @thesibilev · 🔖 234</sub><br>Beside plain viewport models, a render window shows a car splashing in green slime, an armoured knight with a flaming helmet and a glass flower that follow the scene as it moves. Denis Sibilev built the LucyLive plugin, which feeds the viewport to Lucy 2.5 through fal with prompts and reference images.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
