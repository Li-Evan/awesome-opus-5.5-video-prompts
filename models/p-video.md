# P-Video

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/p-video.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=p-video)

> Pruna's low-cost video models with sound, made for API use. 2 takes text, images or audio for up to 20 s; 2 Pro is built on MiniMax H3.

| | |
|---|---|
| **Latest** | 2 / 2 Pro |
| **Released** | 2026-09 |
| **Status** | Available |
| **By** | Pruna AI |
| **Where to use** | Pruna API |
| **Pricing** | 2: $0.025 per s at 720p (draft $0.015); 2 Pro from $0.01 |
| **Clip length** | 2: 1–20 s; 2 Pro: 5–15 s |
| **Resolution** | 2: 720p/1080p; 2 Pro: 480p/768p, upscaled to 4K |
| **Sound** | Generated; 2 also accepts input audio |
| **Inputs** | Text only, Image to video, Multiple references |

Prompt upsampling is on by default. The release month is 2 Pro's, as listed by Artificial Analysis.

## How to prompt P-Video

**Formula**

```text
[Subject] [action] in [environment]. [Shot type and camera move]. [Style]. [Lighting and mood]. Audio: [sound].
```

**Do**

- Cover subject, action, environment, shot type, style and context.
- Describe the shot: angle, camera movement and speed.
- End with an "Audio:" sentence for the sound, as Pruna's examples do.

**Avoid**

- Elements that contradict each other.
- Vague or abstract wording; results become unpredictable.

[Official guide ↗](https://www.pruna.ai/blog/prompting-guide-vision) · [P-Video ↗](https://www.pruna.ai/p-video-2)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Night drift through a neon city

One line covers subject, camera, road surface and sound.

```text
A sports car drifting through a neon-lit city at night, cinematic aerial shot, wet asphalt reflections, engine roar and tire screech.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-prompting.md?plain=1#L28) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Woman delivers one line to camera

Puts the spoken words in quotes and adds a pause before and after for natural lip sync.

```text
A woman faces the camera and says "I'll be there in five." She pauses, delivers the line, then rests. Natural mouth motion, soft window light, camera holds steady.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-prompting.md?plain=1#L40) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Whisper in a 1970s Roman trattoria

The locked-in version: era, light, film grain, blocking, one spoken line, camera move and audio cues.

```text
A narrative film scene, 1970s Roman trattoria at night, warm tungsten, cigarette haze, Super-8 grain. A man and a woman in period clothes sit at a small table with wine. She leans in and quietly says, "Then we leave before sunrise." The camera slowly dollies around the table. Audio: Italian radio pop from a small speaker, plates, low room tone, her line clear and close.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-pro-prompting.md?plain=1#L62) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Lighthouse keeper in an Atlantic storm

Orders the beats (close on the keeper, wave hits, pull back) and asks for water physics and scale.

```text
A dramatic cinematic shot of an isolated lighthouse standing on a rocky cliff during an enormous Atlantic storm at dusk. The camera begins close to the lighthouse keeper standing outside near the railing as violent wind pulls at his coat. He turns toward the ocean just as a massive wave crashes against the cliff and sends water high above the lighthouse. The camera rapidly pulls back to reveal the scale of the storm. Photorealistic water physics, heavy rain, turbulent clouds, realistic human movement, and epic scale.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-pro-prompting.md?plain=1#L70) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Steaming pour-over kettle on a studio sweep

The fast-pass version: subject, setting and one small motion, enough for a first draft.

```text
A matte stainless pour-over kettle sits on a seamless light-gray studio sweep. Thin steam rises from the spout.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-pro-prompting.md?plain=1#L56) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Espresso machine B-roll in three beats

OPEN, MID and CLOSE each say what stays and what moves, ending on a matching product angle.

```text
OPEN: hold on matte-black espresso machine on white marble bar, soft window daylight, steam wisps from portafilter, shallow depth of field, product hero framing.
MID: same machine, slow dolly push-in along the bar; steam curls upward; chrome portafilter catches a soft highlight; marble grain readable.
CLOSE: settle on same machine centered in frame, steam still rising, bokeh cafe window behind — match end product angle.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/prompt-dramaturgy.md?plain=1#L62) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Bellhop walks from an elevator onto a terrace

Names the same person in every beat and ends on a set pose.

```text
OPEN: hold on bellhop in elevator, eye-level, brass reflections, jaw set.
MID: brass doors open; same bellhop walks forward in one shoulder-height track onto the terrace; coat catches wind; neon signs flicker once.
CLOSE: he stops facing camera, city lights soft behind him — match end pose.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/prompt-dramaturgy.md?plain=1#L52) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Swap a T-shirt for a white oxford shirt

Names the item to replace, lists what to keep, and closes by saying nothing else changes.

```text
Replace the olive-green t-shirt the woman is wearing with the white oxford button-down from the reference.
Preserve her face, hair, the earbuds case in her right hand, gestures, speech, studio, lighting, camera, and audio.
Only the top she is wearing should change; everything else stays as the source.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-replace-prompting.md?plain=1#L48) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Swap an earbuds case for a succulent

The same preserve-list pattern for a handheld object.

```text
Replace the matte-black earbuds case in the woman's right hand with the terracotta succulent from the reference.
Preserve her face, hair, olive t-shirt, gestures, speech, studio, lighting, camera, and audio.
Only the object in her hand should change; everything else stays as the source.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-replace-prompting.md?plain=1#L56) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Repaint only the SUV body

'Change only X. Preserve ...' keeps glass, reflections and camera untouched.

```text
Change only the SUV body paint to deep metallic red. Preserve the vehicle geometry, glass, trim, headlights, tires, reflections and shadows. Keep the environment, lighting and camera movement unchanged.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-edit-prompting.md?plain=1#L47) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/pruna-test/documentation-media/resolve/e44745686f3074edb2d05093df969af5b848047f/prompt_guide/p-video-edit/automotive/auto_colorway/output_compressed.mp4)</sub>

### Add a roof box from a reference image

Asks the added part to stay rigidly aligned while the camera moves.

```text
Add the roof cargo box shown in the first reference to the SUV. Match its shape, matte-black material and proportions. Keep it rigidly attached and correctly aligned to the vehicle roof throughout the camera movement. Preserve the vehicle body, windows, trim, wheels, environment and lighting.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-edit-prompting.md?plain=1#L59) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

## Community cases (20)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/lordartcry/status/2125082920931279234"><img src="https://pbs.twimg.com/amplify_video_thumb/2125082665011564544/img/WHSLEvxwpf1oGJfP?format=webp&amp;name=small" alt="Modest fashion film jumps from court to desert" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=lordartcry-279234">Modest fashion film jumps from court to desert</a></b><br><sub>P-Video 2 · @lordartcry · ♥ 6</sub><br>A fast-cut fashion piece jumps from a woman in a magenta satin hijab and jacket on a court to a skateboard wheel in close-up, a camel loaded with bright boxes beside a black car and a red gown in a wheat field. Made with P-Video-2-Pro and P-Video-Upscale.</td><td width="33%" valign="top"><a href="https://x.com/apilpirman/status/2135580985693810840"><img src="https://pbs.twimg.com/amplify_video_thumb/2135580867640827904/img/s6gn7CmpCUdYwDQX?format=webp&amp;name=small" alt="Fifteen runway looks in thirty seconds" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=apilpirman-810840">Fifteen runway looks in thirty seconds</a></b><br><sub>P-Video 2 · @apilpirman · ♥ 3</sub><br>A model poses in black leather, liquid silver, purple tailoring, sculpted navy and feathers against concrete and studio walls, cycling through fifteen outfits under a steady camera. Keyframes came from P Image 2 and the motion from P Video 2 Pro Ref.</td><td width="33%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/PromptSin/status/2128819474954699169"><img src="https://pbs.twimg.com/amplify_video_thumb/2128819449449099264/img/o_eZ9o1JM25RZgq6?format=webp&amp;name=small" alt="Old Press Operator Silences His Oak-Leaf Stamp" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=promptsin-699169">Old Press Operator Silences His Oak-Leaf Stamp</a></b><br><sub>P-Video 2 Pro · @PromptSin · 🔖 1</sub><br>In a workshop, a veteran who has long run a press striking oak-leaf discs shuts it down one morning. Close-ups of copper blanks and the die carry the story, made with PrunaAI&#x27;s P-Video-2-Pro.</td><td width="33%" valign="top"><a href="https://x.com/apilpirman/status/2130686707356119049"><img src="https://pbs.twimg.com/amplify_video_thumb/2130686622710861824/img/WB7lgRjSMAHXwOZs?format=webp&amp;name=small" alt="Retro Japanese Pulp Hero Faces a Glowing-Eyed Beast" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=apilpirman-119049">Retro Japanese Pulp Hero Faces a Glowing-Eyed Beast</a></b><br><sub>P-Video 2 Pro · @apilpirman · 🔖 1</sub><br>A moustached gunman in a zebra-striped suit squares off against a shadowy creature with glowing eyes under a purple dusk, in a 4:3 frame that nods to vintage Japanese cinema. Generated with P-Video-2-Pro&#x27;s reference model.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fikkkfx-013508">Moonlit meeting on a seaside promenade at night</a></b><br><sub>P-Video 2 · @FikkkFX · 🔖 4</sub><br>A night-time mood piece cuts from two people facing each other by the railing to a lone man and a close shot of his upturned face, with moonlight on the water. It was generated with P-Video-2-Pro-Reference.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/teesjnr/status/2119891631767790043"><img src="https://pbs.twimg.com/amplify_video_thumb/2119890856266108928/img/cSfh9jtiblM-UdDO?format=webp&amp;name=small" alt="Woman steps onto an eerie thirteenth floor" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=teesjnr-790043">Woman steps onto an eerie thirteenth floor</a></b><br><sub>P-Video 2 Pro · @teesjnr · 🔖 2</sub><br>A lift display lights up 13 and a woman in a trench coat ends up alone in a dim hospital-like corridor. This short supernatural mystery came from Pruna&#x27;s P-Video-2-Pro.</td><td width="33%" valign="top"><a href="https://x.com/FikkkFX/status/2132089980344573976"><img src="https://pbs.twimg.com/amplify_video_thumb/2132089489304776704/img/V9q0U5CcNzB2stK3?format=webp&amp;name=small" alt="Muted seaside vignette told through close details" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fikkkfx-573976">Muted seaside vignette told through close details</a></b><br><sub>P-Video 2 · @FikkkFX · 🔖 1</sub><br>Washed-out shots move between a curving stone embankment, close-ups of a young man&#x27;s face, his hand on a stone ledge and his seated silhouette before a pale sea, a quiet, reflective short built with P-Video-2-Pro-Reference.</td><td width="33%" valign="top"><a href="https://x.com/apilpirman/status/2127338487716471118"><img src="https://pbs.twimg.com/amplify_video_thumb/2127338396783935488/img/tXftUGZIqKnQX734?format=webp&amp;name=small" alt="Twilight Cherry Blossoms and Kimonos from Six Stills" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=apilpirman-471118">Twilight Cherry Blossoms and Kimonos from Six Stills</a></b><br><sub>P-Video 2 Pro · @apilpirman · 🔖 1</sub><br>Six still images become a 23-second sequence of temple eaves, weeping cherry trees and women in kimono. The creator fed the stills to P-Video-2-Pro&#x27;s reference model as keyframes.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/PlangtonI/status/2128555463990268013"><img src="https://pbs.twimg.com/amplify_video_thumb/2128554750824370176/img/tzJdhp_7zaEiZdCI?format=webp&amp;name=small" alt="Knight Rides Out Through a Frozen Portcullis" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=plangtoni-268013">Knight Rides Out Through a Frozen Portcullis</a></b><br><sub>P-Video 2 Pro · @PlangtonI · ♥ 13</sub><br>A grim winter war vignette: ranks wait in the snow, a rider passes under an iron gate and a knight raises his sword beside a torn banner. Made with PrunaAI&#x27;s P-Video-2-Pro reference model.</td><td width="33%" valign="top"><a href="https://x.com/zeng_wt/status/2130301969117970706"><img src="https://pbs.twimg.com/amplify_video_thumb/2130301804004921345/img/d-g727Se7uE43O_e?format=webp&amp;name=small" alt="Anime girl savors a warm drink at Christmas" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=zeng_wt-970706">Anime girl savors a warm drink at Christmas</a></b><br><sub>P-Video 2 · @zeng_wt · ♥ 7</sub><br>Snow falls as a girl in a red scarf and mittens enjoys a cream-topped drink and beams beneath festive lights and a decorated tree. Made with P-Video-2-Pro.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/PlangtonI/status/2121161754197754253"><img src="https://pbs.twimg.com/amplify_video_thumb/2121161094760898560/img/ICjPxLOkJ7NxgrPA?format=webp&amp;name=small" alt="A tearful search for a lost cat ends happily" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=plangtoni-754253">A tearful search for a lost cat ends happily</a></b><br><sub>P-Video 2 · @PlangtonI · ♥ 2</sub><br>In this vertical short a woman carries a missing-cat flyer through evening streets, breaks down in tears and finally clutches her cat again. Generated with P-Video-2-Pro-Reference.</td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/trivier_web3/status/2077418846848495623"><img src="https://pbs.twimg.com/amplify_video_thumb/2077418786328907776/img/7_0Nb120VEbt1Ese?format=webp&amp;name=small" alt="Anime hero delivers a voiced, captioned monologue" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=trivier_web3-495623">Anime hero delivers a voiced, captioned monologue</a></b><br><sub>P-Video · @trivier_web3 · ♥ 2</sub><br>A fiery-haired original character stares into the lens and gives an impassioned speech while short captions flash on screen, made from anime artwork run through P-Video-Avatar.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/PlangtonI/status/2104837932402221200"><img src="https://pbs.twimg.com/amplify_video_thumb/2104824249571848192/img/ieXp20J-Tg4_229V?format=webp&amp;name=small" alt="Blackout dance routine in a neon-lined studio" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=plangtoni-221200">Blackout dance routine in a neon-lined studio</a></b><br><sub>P-Video 2 · @PlangtonI · ♥ 13</sub><br>A woman in black leads an ensemble through sharp, rippling moves in a studio striped with white light tubes, set to lyrics the creator wrote. Generated with P-Video-2-Pro, with the prompt in a reply.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=zeng_wt-913695">Candlelit Christmas Ballad Sung by a Window</a></b><br><sub>P-Video 2 Pro · @zeng_wt · ♥ 3</sub><br>A one-minute music video with a 35mm look about waiting at a window at Christmas. p-image-2 supplied keyframes and stills, P-Video-2-Pro-Avatar did the lip-synced singing and P-Video-2-Pro made the mood cutaways.</td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/lordartcry/status/2135269920636338202"><img src="https://pbs.twimg.com/amplify_video_thumb/2135269609427423232/img/HrsMWacaoZx9Nb0T?format=webp&amp;name=small" alt="Woman, whale and pyramid from seventeen angles" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=lordartcry-338202">Woman, whale and pyramid from seventeen angles</a></b><br><sub>P-Video 2 · @lordartcry · ♥ 2</sub><br>A dreamlike piece keeps returning to a crowned woman, a floating whale and a pyramid from wildly different viewpoints, including inside a chest, beneath her shoe and from orbit-like heights. Made with P-Video-2-Pro-Reference.</td><td width="33%" valign="top"><a href="https://x.com/lordartcry/status/2122548133993615404"><img src="https://pbs.twimg.com/amplify_video_thumb/2122546919276974080/img/wYBSPxmHh1tWyfra?format=webp&amp;name=small" alt="Solarpunk city perched above waterfalls and clouds" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=lordartcry-615404">Solarpunk city perched above waterfalls and clouds</a></b><br><sub>P-Video 2 · @lordartcry · ♥ 6</sub><br>A concept film glides from a sleek sailing ship to a white spired city over cascading falls, then to a woman on a terrace above the clouds. Made with P-Video-2-Pro-Reference.</td><td width="33%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/moriakunGC/status/2084899452545065029"><img src="https://pbs.twimg.com/amplify_video_thumb/2084894534744637440/img/bzymk8CPeUuQz2_w?format=webp&amp;name=small" alt="Mock fantasy RPG with menus and dragon flight" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=moriakungc-065029">Mock fantasy RPG with menus and dragon flight</a></b><br><sub>P-Video · @moriakunGC · 🔖 1</sub><br>A pretend game reveal moves from a title menu to a torchlit loading screen and a dragon ride over hazy forests with a HUD. The creator made the stills with P-Image-Ideogram and animated them with P-Video.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=lordartcry-513939">Elevator Encounter Gives Grandpa a Giant White Afro</a></b><br><sub>P-Video 2 Pro · @lordartcry · ♥ 17</sub><br>A vertical comedy skit: an older man gapes at a young passenger&#x27;s huge platinum afro in a lift, then reappears beside him with a snow-white one and new clothes. Made with PrunaAI&#x27;s reference model; the timed prompt is in the replies.</td><td width="33%" valign="top"><a href="https://x.com/Danzeronero/status/2132096408048349586"><img src="https://pbs.twimg.com/amplify_video_thumb/2132096277756481536/img/eebHbTgJqUhSr_ra?format=webp&amp;name=small" alt="Two kittens scream and sob through movie night" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=danzeronero-349586">Two kittens scream and sob through movie night</a></b><br><sub>P-Video 2 · @Danzeronero · ♥ 6</sub><br>A gray and an orange kitten share a couch, fretting aloud at a horror movie and then crying over a sad show. Character references kept them consistent across two 15-second p-video-2 clips that were joined and upscaled.</td><td width="33%" valign="top"><a href="https://x.com/teesjnr/status/2120220591253069968"><img src="https://pbs.twimg.com/amplify_video_thumb/2120219866074316800/img/1GTPBKwXyWbKmWgZ?format=webp&amp;name=small" alt="Smart fridge confronts a midnight snacker" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=teesjnr-069968">Smart fridge confronts a midnight snacker</a></b><br><sub>P-Video 2 · @teesjnr · ♥ 3</sub><br>A man creeps into a dim kitchen for a late bite, and the refrigerator screen lights up with a glowing cartoon face to call him out. A comedy beat made with P-Video-2-Pro.</td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
