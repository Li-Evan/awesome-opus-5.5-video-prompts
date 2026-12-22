# Luma Ray

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/luma-ray.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=luma-ray)

> Strongest at reworking real footage of up to 20 s, keeping movement and faces while keyframes steer the look. It also makes silent 5 or 10 s clips from text or images.

| | |
|---|---|
| **Latest** | Ray3.2 |
| **Released** | 2026-06-09 |
| **Status** | Available |
| **By** | Luma AI |
| **Where to use** | lumalabs.ai and the Luma API |
| **Pricing** | Plans $30-300/month in credits; 5 s at 720p costs 100 |
| **Clip length** | 5 or 10 s; video editing up to 20 s |
| **Resolution** | 360p-1080p, with HDR and EXR |
| **Sound** | None from text or images; editing keeps the source audio |
| **Inputs** | Text only, Image to video, Video editing |

Luma has deprecated Dream Machine and Ray2.

## How to prompt Luma Ray

**Formula**

```text
Restyle footage:
[Finished frame: subject, setting, materials, light, style]. Preserve all other elements including subject identity, pose, and lighting.
Text or image to video:
[Shot type and camera move] on [subject] [action] in [environment], [lighting], [mood].
```

**Do**

- Describe the end result: “A purple sky over the mountain landscape.”
- Finish with what must stay: identity, pose, lighting.
- Make keyframes by editing frames taken from your own clip.
- Turn Enhance off when you have already written the prompt carefully.
- For text or image to video, lead with shot type and camera move.

**Avoid**

- Commands such as “make”, “turn”, “change” or “transform”.
- Time words such as “then”, “gradually” or “over time” when editing video.
- Negations such as “no” or “without”; name what you want.
- Editing shaky, very fast, dark, blurry or crowded footage.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Text to video: camera first, then subject, action, place, light and mood.**

```text
Slow push-in on a courier in a mustard rain jacket checking a paper map under a flickering station sign, wet platform, cold blue evening light with one warm lamp, quiet and tense.
```

**Video edit: describe the finished frame, then what to keep.**

```text
A 1970s diner painted in thick gouache: teal booths, cream tile, amber ceiling lamps, visible brush strokes on every surface. Preserve all other elements including subject identity, pose, and camera movement.
```

[Official guide ↗](https://lumalabs.ai/learning-center/articles/ray-3-2-video-to-video) · [Luma Ray ↗](https://lumalabs.ai/ray)

## Community cases (12)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1980729576624927193"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1980729553585643520/pu/img/UZSNn04K_UtFVxFt.jpg" alt="Lone biker reaches an abandoned desert gas station" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-927193">Lone biker reaches an abandoned desert gas station</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 61</sub><br>A motorcyclist rides a cracked highway at golden hour, pulls up at a rusting station and ends in a close-up with the helmet off. Luma Ray3, with the drone-shot prompt in the post.</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1990166757470883852"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1990166737090744321/pu/img/YCiVSXysX_XbNdIo.jpg" alt="Cyborg woman waits by a vending machine in rain" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-883852">Cyborg woman waits by a vending machine in rain</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 50</sub><br>A woman with a metallic faceplate leans beside a glowing vending machine while neon signs shine off the wet street and a figure passes in the distance. A Luma Ray3 clip with its prompt in the post.</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1995602579452014659"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1995602555728977920/pu/img/grZx-b0TsK8xkzja.jpg" alt="Rooftop swordswoman overlooks a neon city under red sky" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-014659">Rooftop swordswoman overlooks a neon city under red sky</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 22</sub><br>Seen from behind, a long-haired girl with a glowing katana on her back watches drones and giant screens fill a future Tokyo beneath a crimson sky as the view creeps closer. Luma Ray3, prompt in the post.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1976203498409595244"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1976203479849816064/pu/img/jzetLVAasXxlDnta.jpg" alt="Two students stand among drifting petals at sunset" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-595244">Two students stand among drifting petals at sunset</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 16</sub><br>A soft watercolor rooftop moment with a boy and girl in profile as petals float past, lens flares bloom and the view eases closer. Made with Luma Ray3 from the prompt in the post.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ShadeLurk/status/2000998102724120889"><img src="https://pbs.twimg.com/amplify_video_thumb/2000997613475434496/img/q_EP-t__iXhV4JK5.jpg" alt="FPV camera chases a flying mecha through combat" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=shadelurk-120889">FPV camera chases a flying mecha through combat</a></b><br><sub>Luma Ray 3 · @ShadeLurk · 🔖 75</sub><br>A humanoid combat robot jets, twists and unloads missiles while the view chases it from behind at racing-drone speed. Luma Ray3 made it from a prompt split into camera, action, effects, atmosphere and technical lines, shared in the post.</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1997776903948640373"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1997776882788417536/pu/img/ySdfXWKL7U1mqNxB.jpg" alt="Motorcycle flees armored vehicles through empty city streets" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-640373">Motorcycle flees armored vehicles through empty city streets</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 63</sub><br>A black bike throws sparks through a corner, an armoured convoy closes in and the view jumps to an overhead shot of the crossing. Made with Luma Ray3 from the long chase prompt in the post.</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1971247091688083833"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1971247071282794497/pu/img/QJZMltKAmMQlxyMB.jpg" alt="Giant brush kanji slam around a lone swordsman" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-083833">Giant brush kanji slam around a lone swordsman</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 46</sub><br>A caped warrior stands on a ruined field with a sword planted while ink lines burst outward and huge brush characters crash across the frame like a manga finishing move. Luma Ray3, prompt in the post.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1986365462217682967"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1986365439811698688/pu/img/mGxNPZxCKcbU1qYO.jpg" alt="Ice palace shatters around the word FRACTURE" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-682967">Ice palace shatters around the word FRACTURE</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 43</sub><br>A crystalline ice palace breaks apart in floating shards while the word FRACTURE forms in the mist and swells toward the viewer. Made with Luma Ray3; the prompt is in the post.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1987630042185072882"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1987630022648045568/pu/img/pdAnPNmwpzWp5xBm.jpg" alt="Dusk falls over old Japanese rooftops in timelapse" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-072882">Dusk falls over old Japanese rooftops in timelapse</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 23</sub><br>A locked wide view over tiled roofs, hanging laundry and a distant train as lanterns and windows light up and the sky cools from pink to blue. A Luma Ray3 timelapse with the prompt in the post.</td><td width="33%" valign="top"><a href="https://x.com/KanaWorks_AI/status/1968937683415408677"><img src="https://pbs.twimg.com/amplify_video_thumb/1968935212735414273/img/lNXUMJxK8ywjqEEC.jpg" alt="Six models animate a Pegasus herd under stars" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kanaworks_ai-408677">Six models animate a Pegasus herd under stars</a></b><br><sub>Luma Ray 3 · @KanaWorks_AI · 🔖 37</sub><br>A shonen-style herd of winged horses races over a glowing sea, rendered by Seedance Pro 1, Veo 3, Ray3, Kling 2.1, Runway Gen-4 and Hailuo 02 from one prompt and one start frame. Each model&#x27;s best of five takes is shown.</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1992703471368216816"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1992703452292546561/pu/img/TCbQ8jNWiqP-5iSx.jpg" alt="Color-shifting forest surrounds a man and his shadows" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-216816">Color-shifting forest surrounds a man and his shadows</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 19</sub><br>A figure in a long coat enters a misty forest of hanging roots whose leaves turn from red to blue to green while shadows ahead echo him. Luma Ray3; the prompt is in the post.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/1985640685760823708"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1985640664831328256/pu/img/CtHE8PZUh9p1yENN.jpg" alt="Monk meditates above misty valleys at sunrise" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-823708">Monk meditates above misty valleys at sunrise</a></b><br><sub>Luma Ray 3 · @LudovicCreator · 🔖 16</sub><br>A young monk sits on a cliff beside fluttering prayer flags as birds settle nearby and fog fills the valleys below. Luma Ray3, with the prompt in the post.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
