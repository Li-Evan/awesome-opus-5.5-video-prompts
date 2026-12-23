# SkyReels

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/skyreels.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=skyreels)

> Makes 3-15 s videos from text, images or tagged references, with optional sound, and can extend or edit footage. V4 is hosted only; the open weights stop at V3.

| | |
|---|---|
| **Latest** | V4 |
| **Released** | 2026-03-27 |
| **Status** | Available |
| **By** | Skywork AI (Kunlun Tech) |
| **Where to use** | skyreels.ai and its API; V3 weights on Hugging Face |
| **Pricing** | $0.08-0.35 per second; $0.15-0.63 with video input |
| **Clip length** | 3-15 s |
| **Resolution** | 480p, 720p or 1080p |
| **Sound** | Optional and off by default; none with a video reference |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

The open V3 release covers video from 1-4 reference images, video extension and talking avatars.

## How to prompt SkyReels

**Formula**

```text
The [person] in @image1 [action] in [place from @image2].
Camera: [shot size and movement]. Look: [light, style].
Sound (switch it on): [ambience, effects].
```

**Do**

- Refer to references by @ tag and say what each one contributes.
- Switch sound on; it is off by default.
- Turn off prompt_optimizer to stop your prompt being expanded.
- For exact timing, attach keyframe images with the second each should appear.
- To copy motion, say which video to imitate and which image gives the person and background.
- With the open V3 shot-switching extension, start with a tag such as [ZOOM_IN_CUT].

**Avoid**

- Expecting sound when you pass a reference video.
- More than one reference video, or one longer than 15 s.
- Chinese prompts over 1,000 characters on the website; they are refused.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Every tag is used and has one job; switch sound on.**

```text
The woman in @image1 walks through the night market in @image2, stops at a stall and picks up the paper fan from @image3. Handheld medium shot that follows her, warm lantern light. Sounds of chatter and sizzling food.
```

[SkyReels ↗](https://www.skyreels.ai/)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Cat in sunglasses works as lifeguard

SkyReels V1 prompts start with 'FPS-24, ' because the frame rate was part of its training conditioning.

```text
FPS-24, A cat wearing sunglasses and working as a lifeguard at a pool
```

<sub>[SkyReels-V1 README](https://github.com/SkyworkAI/SkyReels-V1/blob/cb0ceaa2bef25772ba3096d740922f596b660c17/README.md?plain=1#L141) · [Apache-2.0](https://github.com/SkyworkAI/SkyReels-V1/blob/cb0ceaa2bef25772ba3096d740922f596b660c17/LICENSE.txt) · Prompts copied unchanged from the source; translations added.</sub>

### Four-shot family drama with tagged dialogue

Assigns each line to a referenced actor and voice with &lt;dialogue> tags, and scripts the music change across shots with &lt;bgm>.

```text
In an elegantly decorated indoor environment with warm, intimate lighting, two people sit facing each other across a dark wooden table. The camera first focuses on @Actor-0, looking weary, says softly, <dialogue>I’m a little tired, I’m going back to my room to rest.</dialogue>@Audio-0. @Actor-1 sits across from @Actor-0, hands clasped on the table, and says with determination, <dialogue>I will pay a visit to your parents tomorrow.</dialogue>@Audio-1. Then @Actor-0 in another room, by the window, holds her phone to her ear and speaks, <dialogue>Mom, Li Zeting said he’s coming to our house tomorrow.</dialogue>@Audio-0. The scene shifts to another location—a warm-toned home interior, with a red fabric sofa visible in the background. @Actor-2, sitting tensely with phone to her ear, worries, <dialogue>But with our family’s situation, do you think he might look down on us?</dialogue>@Audio-2. <bgm>Soft, sorrowful music plays during the first two shots, transitioning to slow, melancholic tense music for the last two shots.</bgm>
```

<sub>[SkyReels-V4 technical report](https://arxiv.org/html/2602.21818v3#A1.F6.2) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Two referenced people copy a dance

Gives each reference one job: the images decide who appears, the video decides the moves and the stage.

```text
The medical professional in @image_1 and the curly-haired woman from @image_2 execute the dance movements demonstrated in @video_1, all set within the same stage environment as @video_1.
```

<sub>[SkyReels-V4 technical report](https://arxiv.org/html/2602.21818v3#A1.SS1.SSS2.p3.1) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Fill two masks with cat and woman

Maps each masked region to a specific reference image, so the model knows what goes where.

```text
Replace the right mask area in @video_1 with the cat from @image_1 and the left mask area in @video_1 with the woman from @image_2, ensuring a harmonious and natural scene.
```

<sub>[SkyReels-V4 technical report](https://arxiv.org/html/2602.21818v3#A1.SS2.SSS2.p3.1) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Add a bench beside the path rock

An add-object edit pins down material, parts and an exact spot using landmarks already in the footage.

```text
Place a wooden bench with black metal armrests and legs on the grass next to the large rock on the right side of the path in @video_1.
```

<sub>[SkyReels-V4 technical report](https://arxiv.org/html/2602.21818v3#A1.SS3.SSS1.Px2.p2.1) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Re-shoot footage with a rightward pan

A camera edit names the move with a standard film term and points at the source clip.

```text
Re-render @video_1 with a Pan Right camera movement.
```

<sub>[SkyReels-V4 technical report](https://arxiv.org/html/2602.21818v3#A1.SS3.SSS2.Px2.p2.1) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

### Transfer a diamond morph to new subject

An effect transfer names the effect, the clip it comes from and the image that receives it.

```text
Transfer the diamond morphing effect from @video_1 onto the subject in @image_1.
```

<sub>[SkyReels-V4 technical report](https://arxiv.org/html/2602.21818v3#A1.SS3.SSS3.Px4.p2.1) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (4)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=FaKpfEHijOY"><img src="https://i.ytimg.com/vi/FaKpfEHijOY/maxresdefault.jpg" alt="Strange creatures caught in shafts of light" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-fakpfehijoy">Strange creatures caught in shafts of light</a></b><br><sub>SkyReels · @Mauricio Tonon</sub><br>A quiet series of odd animals, among them a blue-winged dragon, a glowing-eyed lemur and a luminous jellyfish, each alone against near-black. Google Imagen stills were animated with SkyReels, and the creator says no shot was rerun.</td><td width="33%" valign="top"><a href="https://x.com/seiiiiiiiiiiru/status/1894618859099099190"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1894618661274750976/pu/img/BAN23A9WX2XfcFtv?format=webp&amp;name=small" alt="Anime cyclist pedals along a summer field path" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=seiiiiiiiiiiru-099190">Anime cyclist pedals along a summer field path</a></b><br><sub>SkyReels 1 · @seiiiiiiiiiiru · 🔖 53</sub><br>A bright anime countryside shot follows a rider with a backpack down a dirt lane between green fields under towering clouds, a test of the SkyReels V1 web app.</td><td width="33%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/SkyReels/status/1914154092324376867"><img src="https://pbs.twimg.com/amplify_video_thumb/1914153315203747841/img/aSSS1K0ryT1rkuX7?format=webp&amp;name=small" alt="Sea turtle glides beneath a rippling blue surface" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=skyreels-376867">Sea turtle glides beneath a rippling blue surface</a></b><br><sub>SkyReels 2 · @SkyReels · 🔖 4</sub><br>The view stays with one turtle swimming just under the surface for half a minute, a sample SkyReels posted to show long-form generation with its V2 model.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2034149355540897941"><img src="https://pbs.twimg.com/amplify_video_thumb/2034147258342772740/img/rEAF0BDqYYXiJx2u?format=webp&amp;name=small" alt="Newton&#x27;s cradle swinging beside a potted plant" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=artificialanlys-897941">Newton&#x27;s cradle swinging beside a potted plant</a></b><br><sub>SkyReels 4 · @ArtificialAnlys · 🔖 6</sub><br>Steel balls swing on a tabletop cradle next to a small plant in soft studio light, a SkyReels V4 sample shared by Artificial Analysis.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
