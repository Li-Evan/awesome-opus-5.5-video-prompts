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

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Anime restyle with neon highlights

A restyle instruction names the target shading and the light accents in one line.

```text
Restyle this footage with anime shading and vibrant neon highlights
```

<sub>[Decart Python SDK](https://github.com/DecartAI/decart-python/blob/a869a5a11ec3d33d740aa02ec78005a625bf5714/README.md?plain=1#L38) · [MIT](https://github.com/DecartAI/decart-python/blob/a869a5a11ec3d33d740aa02ec78005a625bf5714/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Teal-and-orange grade with film grain

Asks for a colour grade in film terms: teal-and-orange and gentle grain.

```text
Add cinematic teal-and-orange grading and gentle film grain
```

<sub>[Decart Python SDK](https://github.com/DecartAI/decart-python/blob/a869a5a11ec3d33d740aa02ec78005a625bf5714/README.md?plain=1#L57) · [MIT](https://github.com/DecartAI/decart-python/blob/a869a5a11ec3d33d740aa02ec78005a625bf5714/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Turn footage into stop-motion miniatures

Asks the footage to feel like stop-motion miniatures and adds the lighting that sells it.

```text
Restyle the scene to feel like stop-motion miniatures with soft practical lighting
```

<sub>[Decart Python SDK](https://github.com/DecartAI/decart-python/blob/a869a5a11ec3d33d740aa02ec78005a625bf5714/examples/queue_example.py#L38) · [MIT](https://github.com/DecartAI/decart-python/blob/a869a5a11ec3d33d740aa02ec78005a625bf5714/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Put the reference hat on the person

With a reference image, the text only points at it and says where the item goes.

```text
Add the hat from the reference image to the person
```

<sub>[Decart JavaScript SDK](https://github.com/DecartAI/sdk/blob/d74178a2e9d013ae90fb8fcfd8b460ebd1d36277/examples/sdk-core/video/video-to-video.ts#L28) · [MIT](https://github.com/DecartAI/sdk/blob/d74178a2e9d013ae90fb8fcfd8b460ebd1d36277/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Superhero outfit guided by a reference image

Describes the person you want to see rather than the edit action, paired with a reference image in real time.

```text
A person wearing a superhero costume
```

<sub>[Decart JavaScript SDK](https://github.com/DecartAI/sdk/blob/d74178a2e9d013ae90fb8fcfd8b460ebd1d36277/examples/sdk-core/realtime/lucy-2.1.ts#L41) · [MIT](https://github.com/DecartAI/sdk/blob/d74178a2e9d013ae90fb8fcfd8b460ebd1d36277/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Renaissance oil painting restyle

A real-time restyle prompt can be just a medium and a period.

```text
Oil painting, renaissance style
```

<sub>[Decart JavaScript SDK](https://github.com/DecartAI/sdk/blob/d74178a2e9d013ae90fb8fcfd8b460ebd1d36277/examples/sdk-core/realtime/lucy-restyle-basic.ts#L42) · [MIT](https://github.com/DecartAI/sdk/blob/d74178a2e9d013ae90fb8fcfd8b460ebd1d36277/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Add a parrot on the shoulder

An added object gets a colour, a position and a small behaviour so it looks alive.

```text
Add a parrot with bright green feathers sitting on the person's shoulder, tilting its head curiously.
```

<sub>[Decart XR for Quest](https://github.com/DecartAI/Decart-XR/blob/c2d78d1a3c6ff08e7aae928b488f8363a3eb308f/DecartAI-Quest-Unity/LocalPackages/com.firedragongamestudio.simplewebrtc/Runtime/Scripts/Connections/WebRTCManager.cs#L155) · [MIT](https://github.com/DecartAI/Decart-XR/blob/c2d78d1a3c6ff08e7aae928b488f8363a3eb308f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Icy platinum hair with metallic sheen

A hair-colour edit specifies the shade and how it catches the light.

```text
Change the hair color to icy platinum blonde, shimmering with metallic sheen.
```

<sub>[Decart XR for Quest](https://github.com/DecartAI/Decart-XR/blob/c2d78d1a3c6ff08e7aae928b488f8363a3eb308f/DecartAI-Quest-Unity/LocalPackages/com.firedragongamestudio.simplewebrtc/Runtime/Scripts/Connections/WebRTCManager.cs#L156) · [MIT](https://github.com/DecartAI/Decart-XR/blob/c2d78d1a3c6ff08e7aae928b488f8363a3eb308f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Swap a uniform for knight armour

Names the garment to replace and adds material details: reflections and engraving.

```text
Change the uniform to a medieval knight's armor with metallic reflections and engraved details.
```

<sub>[Decart XR for Quest](https://github.com/DecartAI/Decart-XR/blob/c2d78d1a3c6ff08e7aae928b488f8363a3eb308f/DecartAI-Quest-Unity/LocalPackages/com.firedragongamestudio.simplewebrtc/Runtime/Scripts/Connections/WebRTCManager.cs#L157) · [MIT](https://github.com/DecartAI/Decart-XR/blob/c2d78d1a3c6ff08e7aae928b488f8363a3eb308f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Worn leather biker jacket swap

Goes beyond the garment to its wear, attitude and the sky it should sit under.

```text
Change the jacket to a leather biker jacket with silver zippers and worn textures, making it look rugged and rebellious under a cloudy sky.
```

<sub>[Decart XR for Quest](https://github.com/DecartAI/Decart-XR/blob/c2d78d1a3c6ff08e7aae928b488f8363a3eb308f/DecartAI-Quest-Unity/LocalPackages/com.firedragongamestudio.simplewebrtc/Runtime/Scripts/Connections/WebRTCManager.cs#L158) · [MIT](https://github.com/DecartAI/Decart-XR/blob/c2d78d1a3c6ff08e7aae928b488f8363a3eb308f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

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

## Community cases (2)

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/semihdev/status/2085696841782374609"><img src="https://pbs.twimg.com/amplify_video_thumb/2085696441842823169/img/yBtVyFR3T8qzQ_K6?format=webp&amp;name=small" alt="Finger Frame Turns a Face Into a 3D Cartoon" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=semihdev-374609">Finger Frame Turns a Face Into a 3D Cartoon</a></b><br><sub>Lucy 2.5 · @semihdev · 🔖 117</sub><br>Fingers on a webcam form a frame around a face, and only the area inside it becomes a 3D animated-film character that follows the expressions live. Semih Kışlar made it by trying fal&#x27;s Lucy 2.5 in an open-source finger-frame app.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Yokohara_h/status/2078133805320380672"><img src="https://pbs.twimg.com/amplify_video_thumb/2078132946201100288/img/JXTU2qNDydQntQIq?format=webp&amp;name=small" alt="One image turns a webcam user into a VTuber" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yokohara_h-380672">One image turns a webcam user into a VTuber</a></b><br><sub>Lucy 2.5 · @Yokohara_h · 🔖 2.4k</sub><br>The person on camera appears as a brown-haired anime girl and then a realistic young woman, while a corner inset shows the actual webcam. The creator tried Lucy 2.5 Realtime from one image and reports little delay.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
