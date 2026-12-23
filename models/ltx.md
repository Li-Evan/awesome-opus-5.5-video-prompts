# LTX

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/ltx.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=ltx)

> An open-weights model that generates video and sound together from text, images, audio or video. Add-on controls handle editing, dubbing and HDR.

| | |
|---|---|
| **Latest** | 2.5 |
| **Released** | 2026-08-11 |
| **Status** | Available |
| **By** | Lightricks |
| **Where to use** | Gated weights on Hugging Face (32 GB+ VRAM), LTX API, ComfyUI |
| **Pricing** | Weights free under $10M yearly revenue; API $0.09-0.39/s |
| **Clip length** | 6-20 s (API) |
| **Resolution** | 720p to 4K |
| **Sound** | Dialogue, music, ambience |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

20 s clips need the Fast model at 720p or 1080p, 24-25 fps; Pro stops at 10 s.

## How to prompt LTX

**Formula**

```text
[Shot size and style] of [subject, with visible details] in [place].
[Light, colours and textures].
[Subject] [first action]. Then [next action], [physical sign of the emotion].
The camera [movement and when], ending on [what we see].
[Ambient sound or music]. [Speaker] says in [language or accent], "[line]".
```

**Do**

- Write one flowing present-tense paragraph of 4 to 8 sentences.
- Show emotion through the body: a tight jaw, a slow exhale.
- Quote spoken lines exactly, name the language or accent, and write pauses as actions.
- For multiple shots, keep to 2-4, name each cut and re-identify who is who.
- Say how the sound carries across cuts.

**Avoid**

- Don't use tag syntax from other models.
- Don't count on on-screen text coming out right.
- Don't ask for chaotic physics; it breaks into artifacts.

### Syntax examples

Written for this list to show the syntax; results will vary.

**One continuous shot: actions in order, emotion shown through breath and a smile, sound and dialogue at the end.**

```text
Close shot of an old potter at a spinning wheel in a sunlit workshop, clay dust hanging in the window light. Her wet thumbs press into the centre of the clay and a bowl opens, its walls rising slowly between her hands. She stops the wheel, tilts her head, lets out a long breath and smiles. The camera drifts in from the side and settles on the rim of the bowl and her muddy fingers. We hear the wheel slow to a stop and sparrows outside; she says quietly in English with a soft Irish accent, "There you are."
```

**Three shots with named cuts; the character is identified again and the sound carries across.**

```text
Wide shot of a night laundromat, cold fluorescent light on pale green tiles. A young man in a green hoodie sits on a plastic chair, watching a washer tumble. Hard cut to a close-up of the same young man in the green hoodie as the machine stops; he frowns and leans forward. "Come on," he mutters. Hard cut to the washer door swinging open: one red sock lies on top of a pile of pink shirts. The hum of the dryers carries on across every cut, then a single beep.
```

[Official guide ↗](https://docs.ltx.io/api-documentation/implementation-guides/prompting-guide) · [LTX ↗](https://ltx.io/model/ltx-2-5)

## Copy-ready prompts from official sources

### Man praising a tool straight to camera

Describes the frame first, then sounds and quoted lines in order, down to the sniffs between sentences.

```text
A medium close-up shot features a Caucasian man with a beard, wearing a green and white baseball cap without any letters on the front, and a light blue shirt over a white t-shirt. He is positioned in the center of the frame, looking intently directly at the camera, his eyes focused on camera. His facial expression is one of deep concentration, with his brow slightly raised. As he looks straight at the camera, a quick sniff sound is heard, and then he speaks with a deep male voice and a satisfied tone, saying, 'I think it's so good.' The camera remains static throughout, maintaining a shallow depth of field, which keeps the man in sharp focus while the background is softly blurred, showing a beige wall behind him. After a brief pause, another short, audible sniff is heard. The man then continues to speak, his voice maintaining the same quality, as he states, 'So good. So good.' He elaborates further, emphasizing his point with a final statement, 'This got to be, it's got to be the best tool I've ever seen.'
```

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/README.md?plain=1#L59) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · Prompts copied unchanged from the README and the LTX-2 trainer's sample configs (YAML line folds joined). © Lightricks, Apache-2.0: the licence of the code repository; model weights are licensed separately.</sub>

### Working at a desk in a home office

Action first, light second, then one dedicated sentence listing every sound.

```text
A woman with long brown hair sits at a wooden desk in a cozy home office, typing on a laptop while occasionally glancing at notes beside her. Soft natural light streams through a large window, casting warm shadows across the room. She pauses to take a sip from a ceramic mug, then continues working with focused concentration. The audio captures the gentle clicking of keyboard keys, the soft rustle of papers, and ambient room tone with occasional distant bird chirps from outside.
```

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/t2v_lora.yaml#L201) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · Prompts copied unchanged from the README and the LTX-2 trainer's sample configs (YAML line folds joined). © Lightricks, Apache-2.0: the licence of the code repository; model weights are licensed separately.</sub>

### Chef plating a dish with tweezers

Pairs precise hand movements with matching kitchen sounds.

```text
A chef in a white uniform stands in a professional kitchen, carefully plating a gourmet dish with precise movements. Steam rises from freshly cooked vegetables as he arranges them with tweezers. The stainless steel surfaces gleam under bright overhead lights, and various pots simmer on the stove behind him. The audio features the sizzling of pans, the clinking of utensils against plates, and the ambient hum of kitchen ventilation.
```

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/t2v_lora.yaml#L208) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · Prompts copied unchanged from the README and the LTX-2 trainer's sample configs (YAML line folds joined). © Lightricks, Apache-2.0: the licence of the code repository; model weights are licensed separately.</sub>

### Stroll along a path in a sunny park

Slow continuous motion plus layered outdoor sound; the repository uses it to validate video-to-video training.

```text
A man in a casual blue jacket walks along a winding path through a lush green park on a bright sunny afternoon. Tall oak trees line the pathway, their leaves rustling gently in the breeze. Dappled sunlight creates shifting patterns on the ground as he strolls at a relaxed pace, occasionally looking up at the scenery around him. The audio captures footsteps on gravel, birds singing in the trees, distant children playing, and the soft whisper of wind through the foliage.
```

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/v2v_ic_lora.yaml#L221) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · Prompts copied unchanged from the README and the LTX-2 trainer's sample configs (YAML line folds joined). © Lightricks, Apache-2.0: the licence of the code repository; model weights are licensed separately.</sub>

### Orange tabby watching birds from a windowsill

Small movements such as ear twitches keep a still subject alive, and the sound stays soft.

```text
A fluffy orange tabby cat sits perfectly still on a wooden windowsill, its green eyes intently tracking small birds hopping on a branch just outside the glass. The cat's ears twitch and rotate, following every movement. Warm afternoon light illuminates its fur, creating a soft golden glow. Behind the cat, a cozy living room with a bookshelf and houseplants is visible. The audio features gentle purring, occasional soft meows, muffled bird chirps through the window, and quiet ambient room sounds.
```

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/v2v_ic_lora.yaml#L232) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · Prompts copied unchanged from the README and the LTX-2 trainer's sample configs (YAML line folds joined). © Lightricks, Apache-2.0: the licence of the code repository; model weights are licensed separately.</sub>

## Community cases (15)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1uxxfzo/i_love_ltx23_cant_believe_we_have_free_things/"><img src="https://external-preview.redd.it/d2x0djI1cTE0a2RoMa7lnxwvVO0pW-tWmBwp-5ZRKCHCTYOzRxaambNqFodh.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=264e0a0ee128c65663dde40b56f7a1f7628e116e" alt="Moody painted scenes from diner to dim bar" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=beautiful_egg6188-1uxxfzo">Moody painted scenes from diner to dim bar</a></b><br><sub>LTX 2.3 · u/Beautiful_Egg6188 · ♥ 1.7k</sub><br>A woman lingers in a busy diner, rides an escalator and shares a smoke in a dim bar, all in warm painterly tones. Stills came from Krea 2 with the creator&#x27;s own LoRA; LTX 2.3 animated them at 18 fps and 720p.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tanzim31-1qflmgy">A spy story in neon, rain-soaked Dhaka</a></b><br><sub>LTX 2 · u/tanzim31 · ♥ 357</sub><br>Illustrated scenes trail a mysterious woman across wet streets and rooftops. LTX-2 on a 12GB RTX 3060 took about 12 minutes per 8-second shot with sound, mixing text-to-video with Midjourney stills.</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/StableDiffusion/comments/1uz6nza/in_love_with_how_simple_the_process_is_ltx23krea2/"><img src="https://external-preview.redd.it/NzhuNDhxcjJ1dGRoMcF5K-rBEOBDqgc09W81q8UWUJa81cfc2W44DJs-aiab.png?width=320&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=98c202862e314140984949203c532f761a26ebf7" alt="A painterly woman moves through a quiet evening" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=beautiful_egg6188-1uz6nza">A painterly woman moves through a quiet evening</a></b><br><sub>LTX 2.3 · u/Beautiful_Egg6188 · ♥ 1.8k</sub><br>A dark-haired character in a painted style holds a drink, cooks and checks her phone under warm indoor light, in a half-minute piece made with LTX 2.3 and Krea 2.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=d_studioproject-684644">LTX 2.5 feature promo with a giant woman in a toy town</a></b><br><sub>LTX 2.5 · @D_studioproject · 🔖 160</sub><br>An LTX 2.5 feature promo: a woman in a cap opens a newspaper in a studio, towers over a pastel toy town and lies in a pool roped by tiny people while big captions pitch multishot, HDR and 8K. The creator made it with LTX 2.5, noting that one prompt can carry a whole scene with cuts, speech and sound.</td><td width="33%" valign="top"><a href="https://x.com/EugenioFierro3/status/1983946989462040613"><img src="https://pbs.twimg.com/amplify_video_thumb/1983946747635253248/img/AZApgmOiJQdPs4T4?format=webp&amp;name=small" alt="Worn commander rallies her troops after battle" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=eugeniofierro3-040613">Worn commander rallies her troops after battle</a></b><br><sub>LTX 2 · @EugenioFierro3 · 🔖 29</sub><br>A dirt-streaked woman in an exosuit turns to her exhausted soldiers and delivers a speech before the view widens to an army carrying red banners. Generated with LTX-2 Fast, with the full prompt covering lines, camera and sound in the post.</td><td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=zshO2oy_s1w"><img src="https://i.ytimg.com/vi/zshO2oy_s1w/maxresdefault.jpg" alt="Moon rover story across four open models" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-zsho2oy_s1w">Moon rover story across four open models</a></b><br><sub>Kandinsky Video 6.0 Lite · @Applied AI Notes</sub><br>A 2x2 split shows an astronaut driving a glowing rover across the moon, stopping beside a rocket and climbing out, with Kandinsky 6.0 Lite in the bottom-right panel. Applied AI Notes says each model continued the next scene from its own last frame, with all clips matched at 720p and no audio.</td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/wilzap/status/2106854902035083328"><img src="https://pbs.twimg.com/amplify_video_thumb/2106854075832602625/img/lkRNHT7xJHvUaHoo?format=webp&amp;name=small" alt="Fox and panda spar on a temple walkway" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=wilzap-083328">Fox and panda spar on a temple walkway</a></b><br><sub>LTX 2.5 · @wilzap · 🔖 3</sub><br>A fox in blue and a panda in red square off in a kung fu style spar between red gates. The creator built a 3D reference in Blender, gave it to LTX 2.5 alongside text instructions and found the result better that way.</td><td width="33%" valign="top"><a href="https://x.com/HBCoop_/status/1997700238828568730"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1997700182079574016/pu/img/3WgOmHUz5ujEFJiF?format=webp&amp;name=small" alt="Meteor shower escape compared across eight video models" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hbcoop_-568730">Meteor shower escape compared across eight video models</a></b><br><sub>Veo 3.1 · @HBCoop_ · 🔖 322</sub><br>A father and daughter run down a suburban street as meteors streak overhead, rendered by Seedance Pro, Veo 3.1, Kling 2.6, Sora 2 Pro, LTX-2 Pro, Wan 2.5, Ray3 and Hailuo 2.3. Each got four tries on one labelled prompt, and silent clips had audio added with Mirelo and ElevenLabs.</td><td width="33%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1qae922/ltx2_i2v_isnt_perfect_but_its_still_awesome_my/"><img src="https://external-preview.redd.it/cXpvZnQwemd4c2NnMZwB9rY3vv_wVvyDyHFnqKF8-61C7a8m8Asg44S7FFSI.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=35696019bc1fd15bc2644ffe787f71a1e210d909" alt="Talking-Character Clips Generated Locally on 16GB VRAM" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yanokusnir-1qae922">Talking-Character Clips Generated Locally on 16GB VRAM</a></b><br><sub>LTX 2 · u/yanokusnir · ♥ 2.6k</sub><br>A montage of LTX-2 image-to-video tests rendered locally from Z-Image Turbo stills, from a couple gazing at each other to a cigar-puffing pig boss and two friends chatting into a mirror. The creator shares the ComfyUI workflow and the launch setting that made it work on a 16GB card.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/AmirMushich/status/2098464881498370090"><img src="https://pbs.twimg.com/amplify_video_thumb/2098459847088103424/img/8Q85Yp1K30Liqsz0?format=webp&amp;name=small" alt="Car configurator site animated by AI video transitions" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=amirmushich-370090">Car configurator site animated by AI video transitions</a></b><br><sub>LTX · @AmirMushich · 🔖 598</sub><br>A demo car website where repainting, opening the hood and peeling down to the battery chassis play as smooth clips, built by a coding agent calling the LTX API, with GPT Images 2.5 for colour and wheel options and no 3D models. The post links the repo and website prompt.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/deadsun_0/status/2088358218862899247"><img src="https://pbs.twimg.com/amplify_video_thumb/2088350412898222080/img/HIVG6q-ZzSwB5ZBx?format=webp&amp;name=small" alt="Singer in red performs under warm club lights" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=deadsun_0-899247">Singer in red performs under warm club lights</a></b><br><sub>LTX 2.5 · @deadsun_0 · 🔖 1.1k</sub><br>A close performance shot of a woman in a red turtleneck singing into a stage mic, with the song from MiniMax Music 3 and the footage from LTX 2.5. Both were run locally for free on an RTX 3060.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2061494730417115402"><img src="https://pbs.twimg.com/amplify_video_thumb/2061494075141091328/img/W480mMydQ2Rv1UW5?format=webp&amp;name=small" alt="Pot boils over: four image-to-video models" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=artificialanlys-115402">Pot boils over: four image-to-video models</a></b><br><sub>Cosmos 3 · @ArtificialAnlys · 🔖 1</sub><br>A four-up grid animates one kitchen still: in the Cosmos panel the pot foams over onto the lit burner, while LTX-2 Pro, Wan 2.2 and HunyuanVideo-1.5 handle it differently. Artificial Analysis made it from a shared start image and a one-line instruction for its image-to-video arena results.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/AmirMushich/status/2131449211287666918"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2131449162738589696/pu/img/SE6odu0oYtJ2LBrU?format=webp&amp;name=small" alt="AI fire footage becomes explosions in a browser game" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=amirmushich-666918">AI fire footage becomes explosions in a browser game</a></b><br><sub>LTX 2.5 · @AmirMushich · 🔖 89</sub><br>A first-person browser shooter sets off blasts built from a few seconds of LTX 2.5 fire, which Claude sliced into 3D sprites that also light the scene. Two generation takes cost about $1, and the prompt is in the post.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=alexfredo87-894104">Depth Maps From AI Video Animate a Game Face</a></b><br><sub>LTX 2 · @alexfredo87 · 🔖 706</sub><br>A game developer generates a talking-face clip with an AI video model such as LTX 2, turns it into a depth map and uses that to displace a face mask, so expressions move in 3D; they report it holds up well on standalone headsets.</td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/comfyui/comments/1tw6zsc/ltx23_union_control_lora_8gb_vram/"><img src="https://external-preview.redd.it/cWg1cXRxNWduNTVoMWQfDSZOYwKhGzpnJzlg3K_BLpWxpbYHVM5rYw5-u4eq.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=cd6c2beb07d640ddb79fe17d6135510ba5ccd396" alt="Towel miming becomes a jungle snake handler" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bigboss_97-1tw6zsc">Towel miming becomes a jungle snake handler</a></b><br><sub>LTX 2.3 · u/big-boss_97 · ♥ 602</sub><br>A man acts with a rolled towel at home, and LTX-2.3 carries the motion into a jungle scene where he handles a big snake. The reference image came from Nano Banana; the run took about 900 seconds on an 8GB RTX 4070.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
