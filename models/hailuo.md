# Hailuo (MiniMax H3)

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/hailuo.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=hailuo)

> MiniMax's model, sold as Hailuo and released with open weights. 4-15 s with native stereo sound, multi-reference generation and editing, up to 2K.

| | |
|---|---|
| **Latest** | H3 |
| **Released** | 2026-07-31 |
| **Status** | Available |
| **By** | MiniMax |
| **Where to use** | Hailuo AI, MiniMax API; open weights (not licensed in US/EU/UK/KR) |
| **Pricing** | API $0.08/s (768p), $0.13/s (2K); Lite from $0.025/s |
| **Clip length** | 4-15 s |
| **Resolution** | 768p, 2K |
| **Sound** | Native stereo; 11 dialogue languages |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

Open-weight license excludes the US, EU, UK and South Korea; over $20M yearly revenue needs permission, and commercial products must show 'MiniMax H3'. 2K and the Context-IR rewriter are not in the open release. Cheaper Highspeed and Lite API variants were added on 2026-11-26. The H3 repo ships official prompt skills: one prompt writer and eight style generators.

## How to prompt Hailuo (MiniMax H3)

**Formula**

```text
integrated_multimodal_description: [Shot 1] [style], [framing], [subject] [action]. The camera [move] with [small/large] amplitude at [slow/fast] speed. The [voice description] (S1) says: <d>[Language] [line]</d> [Shot 2] At [00:05.000], the camera cuts to [new view].

overall_soundscape: [ambient and action sounds].

non_diegetic_music: [instruments, tempo, changes, or N/A].
```

**Do**

- Fit shots to the clip length; from Shot 2 on, give a cut time like 'At 00:05.000'.
- Write camera moves as move + amplitude + speed: 'pushes in with small amplitude at slow speed'.
- Number speakers S1, S2; inside <d> put only the language tag and the exact words.
- Put visible signs and text in double quotes, in the original language.
- Write the description in English; keep dialogue and lyrics in their own language.
- Use concrete sights and sounds, not 'cinematic' or 'beautiful'.

**Avoid**

- Mood words for music; name instruments, tempo and volume changes, or write N/A.
- First/last frames plus reference files in one API call; they can't be mixed.
- Letting a label like <Subject 1> mean different things in different sections.

### Syntax examples

Written for this list to show the syntax; results will vary.

**H3's official three-field format; set 10 s.**

```text
integrated_multimodal_description: [Shot 1] Live-action, a medium shot frames a ferry ticket clerk counting coins in a small booth on a grey afternoon. The camera holds a static shot. The elderly man with a dry, slow voice (S1) says without looking up: <d>[English] Last boat's at six.</d> [Shot 2] At 00:05.000, the camera cuts to a wide view of the empty pier as a horn sounds offshore.

overall_soundscape: Coins click on the wooden counter, gulls call outside and water slaps against the pilings.

non_diegetic_music: A single slow accordion line that fades out near the end.
```

**Plain description for Hailuo or the API; pick length and ratio in settings.**

```text
傍晚的理发店里，老师傅给一个紧张的小男孩剪头发。镜头缓慢推近到男孩的眼睛。师傅用低沉温和的声音说："别怕，剪完请你吃冰棍。"背景是电风扇声和街上的车铃，没有配乐。
```

[Official guide ↗](https://github.com/MiniMax-AI/MiniMax-H3/tree/main/skills/h3-prompt-writing) · [Hailuo (MiniMax H3) ↗](https://hailuoai.video/)

## Community cases (30)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/aimikoda/status/2094279178602283013"><img src="https://pbs.twimg.com/amplify_video_thumb/2094278802457124864/img/mZNzZnzYJhMtslYf.jpg" alt="Floating burger layers with type woven between them" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aimikoda-283013">Floating burger layers with type woven between them</a></b><br><sub>Hailuo (MiniMax H3) H3 · @aimikoda · 🔖 478</sub><br>A burger splits into hovering layers above a wooden table while big white words curve around the patty, cheese and onion rings. Text-to-video in MiniMax H3 from a full prompt that the creator says adapts to other foods.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/aimikoda/status/2090556776156742071"><img src="https://pbs.twimg.com/amplify_video_thumb/2090556650885144576/img/X6puWjJ4R4I9tBW1.jpg" alt="Anime barista makes latte art from a storyboard" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aimikoda-742071">Anime barista makes latte art from a storyboard</a></b><br><sub>Hailuo (MiniMax H3) H3 · @aimikoda · 🔖 642</sub><br>An anime barista tamps espresso, steams milk and pours leaf-shaped latte art while narrating the steps in Japanese, matching the nine-panel sketch shown below. MiniMax H3 worked from a GPT Image 2 storyboard and character reference; the text prompt deliberately leaves the shots undescribed.</td><td width="33%" valign="top"><a href="https://x.com/doctorwasif/status/2128366969837793574"><img src="https://pbs.twimg.com/amplify_video_thumb/2128366891882196992/img/0Vg8A5TXcsXQeUP3.jpg" alt="VHS skate tape curdles into analog horror" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=doctorwasif-793574">VHS skate tape curdles into analog horror</a></b><br><sub>Hailuo (MiniMax H3) H3 · @doctorwasif · 🔖 14</sub><br>A sunny 90s skate montage glitches on a landing into an eerie 3:33 night broadcast with warning screens and a stare into the lens. Fifteen seconds from the Swift version of MiniMax H3 on OpenArt, using a character image and an audio track for timing.</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/comfyui/comments/1vxi9r6/skater_girl_90s_style_anime_using_minimax_h3/"><img src="https://external-preview.redd.it/bXNobXVtZzZrZWxoMQ7kmlYcwl0bnAx2xCQHXeaDxghmHftPM3Nul8ZwMU5q.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=3eafc2a868670557259449baffb8416f2551e377" alt="A 90s-anime skater glides down a sunny alley" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=timead7720-1vxi9r6">A 90s-anime skater glides down a sunny alley</a></b><br><sub>Hailuo (MiniMax H3) H3 · u/Time-Ad-7720 · ♥ 508</sub><br>A hand-drawn style girl with headphones and a Walkman at her hip skates downhill through a Japanese neighbourhood in a 15-second multi-shot sequence. The post shares the full prompt and ComfyUI workflow, built on four references.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/comfyui/comments/1vq17gu/meow_47_minimax_h3_fully_local_in_comfyui/"><img src="https://external-preview.redd.it/bXc2M3YxeXNocmpoMbUHO2CXJlsCz9OQKEsQls4uNJqZkKFnIFdyJD85Txrk.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=bd52073fb4b39e1ad03e428a2305b2284e43aceb" alt="A dark cat plays a high-rise hitman" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=axonkailab-1vq17gu">A dark cat plays a high-rise hitman</a></b><br><sub>Hailuo (MiniMax H3) H3 · u/AxonkaiLab · ♥ 432</sub><br>A cat rides a crane load, handles a sniper rifle on a rooftop and slips down a stairwell in a short of over two minutes, made locally with MiniMax H3 in ComfyUI.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/PixelAigc/status/2130343496665928187"><img src="https://pbs.twimg.com/amplify_video_thumb/2130343414067568641/img/ZVm5DCkZYkQD2Pfg.jpg" alt="Candlelit period-drama scene, three H3 setups compared" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=pixelaigc-928187">Candlelit period-drama scene, three H3 setups compared</a></b><br><sub>Hailuo (MiniMax H3) H3 · @PixelAigc · 🔖 95</sub><br>A locally run test of one prompt at 20 seconds per clip: pi-H3 1.0 and 1.5 at two steps each, and MiniMax H3 with a turbo LoRA at six. The creator sees seams in 1.0, a better trade-off in 1.5 and the steadiest long-clip results from the LoRA setup.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=parul_gautam7-408321">Gothic sorcerer writes and conjures blue light</a></b><br><sub>Hailuo (MiniMax H3) H3 · @Parul_Gautam7 · 🔖 9</sub><br>In a candlelit library, a hatted sorcerer writes with a quill and then pulls arcs of blue light between his hands. The creator says one written prompt plus reference material produced this unbroken 15-second shot.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1ve5qas/minimax_is_out_so_you_know_what_this_means/"><img src="https://external-preview.redd.it/OWEwMmhzaXh2M2hoMYbAa_g8ZycmNiZ-lgYWo1NCAEUluE7hbU-xO-2xZ437.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=4cf42281e9458a80376c8c7565be8c69db3716da" alt="Villagers chat before a giant armored knight appears" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=sixhaunt-1ve5qas">Villagers chat before a giant armored knight appears</a></b><br><sub>Hailuo (MiniMax H3) · u/Sixhaunt · ♥ 1.3k</sub><br>Two peasants talk in a muddy thatched village, then a wide shot reveals a towering knight in full plate standing beside them. A 15-second MiniMax clip.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/azed_ai/status/2087932469479870552"><img src="https://pbs.twimg.com/amplify_video_thumb/2087932445131976704/img/Ekq0W1rMDfcf-xlT.jpg" alt="Glowing doodle dragon morphs around a bedroom" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=azed_ai-870552">Glowing doodle dragon morphs around a bedroom</a></b><br><sub>Hailuo (MiniMax H3) H3 · @azed_ai · 🔖 94</sub><br>Neon hand-drawn lines gather into a spiky dragon that prowls a dim bedroom and breaks back into loose strokes. Generated in Hailuo H3 as one unbroken phone take whose camera reacts a beat late; the prompt is shared.</td><td width="33%" valign="top"><a href="https://x.com/beginnersblog1/status/2083039412506743096"><img src="https://pbs.twimg.com/amplify_video_thumb/2083039329493135360/img/G2Jr6XxTw8dP-SZ3.jpg" alt="Driver in red face paint tears through wasteland" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=beginnersblog1-743096">Driver in red face paint tears through wasteland</a></b><br><sub>Hailuo (MiniMax H3) H3 · @beginnersblog1 · 🔖 11</sub><br>A driver with a red-painted face guns a buggy through a rusted desert refinery as wreckage flies past. After a full storyboard sheet gave uneven results, the creator made one reference image each for the person, the car, the setting, the action and the key shot, then added a time-coded prompt posted in the comments.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/opener_ai/status/2084814342772691127"><img src="https://pbs.twimg.com/amplify_video_thumb/2084813664536903680/img/abuqhwrgdlt8K1mu.jpg" alt="Red crayon drawings bloom onto rainy streets" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=opener_ai-691127">Red crayon drawings bloom onto rainy streets</a></b><br><sub>Hailuo (MiniMax H3) H3 · @opener_ai · 🔖 98</sub><br>A hand with a red crayon sketches swirls and flowers that cling to umbrellas and wet street scenes, with MiniMax H3 on top and Seedance 2.5 below. The creator compares how differently the two read similar prompts and shares the prompt.</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/KrevixAi/status/2084198339537502507"><img src="https://pbs.twimg.com/amplify_video_thumb/2084197777290969088/img/GzxJuLpURmSCqlrn.jpg" alt="Two models, one storyboard: rock throw to spaceship" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=krevixai-502507">Two models, one storyboard: rock throw to spaceship</a></b><br><sub>Hailuo (MiniMax H3) H3 · @KrevixAi · 🔖 40</sub><br>One storyboard and prompt run through MiniMax H3 and Seedance 2.0, shown stacked: an ape hurls a rock, a giant projectile streaks over a desert army, then come a fighter jet and a spacecraft. The creator prefers the Seedance take and offers the exact prompt below.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/kaanakz/status/2127016109127692586"><img src="https://pbs.twimg.com/amplify_video_thumb/2127016091033423873/img/95q-WKGY9u8N7wen.jpg" alt="Headphone review ad rendered locally on 8GB" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kaanakz-692586">Headphone review ad rendered locally on 8GB</a></b><br><sub>Hailuo (MiniMax H3) H3 · @kaanakz · 🔖 208</sub><br>A young woman at home shows off over-ear headphones in a talking-to-camera ad in Turkish. It ran in ComfyUI on an 8GB card in about 120 seconds, using the few-step pi-H3 version of MiniMax H3, a GPT-written prompt and no reference image.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ponzponz15/status/2091678685984329849"><img src="https://pbs.twimg.com/amplify_video_thumb/2091676427271954432/img/cMYP6Dyuns_ktitl.jpg" alt="Japanese flat-design motion graphic for a labour consultancy" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ponzponz15-329849">Japanese flat-design motion graphic for a labour consultancy</a></b><br><sub>Hailuo (MiniMax H3) H3 · @ponzponz15 · 🔖 176</sub><br>Big Japanese headlines over vector office scenes explain that hiring staff brings more rules to follow, under a consultancy logo. MiniMax H3 generated the 15-second piece on Runway&#x27;s unlimited plan, with the prompt given in the thread.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=stellakjbk-502502">Noir opening titles built from split comic panels</a></b><br><sub>Hailuo (MiniMax H3) H3 · @Stellakjbk · 🔖 166</sub><br>Silhouettes, a subway, a watch and a bridge flash through split panels with bold type and invented cast names. Made with MiniMax H3; the creator finds its light and camera work strong, but overly detailed prompts made results drift.</td><td width="33%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/umesh_ai/status/2084227244533411987"><img src="https://pbs.twimg.com/amplify_video_thumb/2084226947924819968/img/fuXdL1m6LgGMDr4V.jpg" alt="Chunky 3D alphabet lesson with toys and animals" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=umesh_ai-411987">Chunky 3D alphabet lesson with toys and animals</a></b><br><sub>Hailuo (MiniMax H3) H3 · @umesh_ai · 🔖 527</sub><br>Glossy 3D letters take turns on a clean studio backdrop; an object such as a beach ball or a walking duckling takes the capital&#x27;s spot, with the word spelled underneath. Made with MiniMax H3, and the prompt is shared with the post.</td><td width="33%" valign="top"><a href="https://x.com/BennyDaBall_OG/status/2124643039654093293"><img src="https://pbs.twimg.com/amplify_video_thumb/2124642242371403777/img/XUxywl9sf3aQmUt2.jpg" alt="MiniMax H3 speed-ups compared with on-screen timings" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bennydaball_og-093293">MiniMax H3 speed-ups compared with on-screen timings</a></b><br><sub>Hailuo (MiniMax H3) H3 · @BennyDaBall_OG · 🔖 170</sub><br>Diner and bakery clips play beside their render timings as the distilled pi-H3 goes up against other MiniMax H3 accelerators. On a single RTX 5090 its 2-step mode made a 5-second 1344x768 clip with audio in 13.3 seconds, against 131.8 for stock H3.</td><td width="33%" valign="top"><a href="https://x.com/ItsmeAjayKV/status/2116238764695810400"><img src="https://pbs.twimg.com/amplify_video_thumb/2116236229369032704/img/LE2suDHUnhPNiuFS.jpg" alt="Slider comparison of two MiniMax H3 speed-ups" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=itsmeajaykv-810400">Slider comparison of two MiniMax H3 speed-ups</a></b><br><sub>Hailuo (MiniMax H3) H3 · @ItsmeAjayKV · 🔖 105</sub><br>A misty valley village plays under a sliding split that compares two acceleration add-ons for MiniMax H3. On an RTX 3090 with 64 GB of RAM, the 6-step Pika H3 Flex finished in 666 seconds, ahead of the 8-step VDN-H3, though the creator liked VDN&#x27;s sound better.</td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1wi85by/for_anyone_wondering_how_i_manage_to_do_this/"><img src="https://external-preview.redd.it/OWluenowaWh1eHBoMbOEAuNyBn8r_xymiuN8dIAn5xNBzt6a6UIPaIHVEDuh.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=3a8bc6b8b9f5d843a42218e28ca4118ca9e261a4" alt="Turning an AI orbit shot into a Gaussian splat" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=manyad6225-1wi85by">Turning an AI orbit shot into a Gaussian splat</a></b><br><sub>Hailuo (MiniMax H3) · u/Many-Ad-6225 · ♥ 1.5k</sub><br>MiniMax orbits a motionless character, COLMAP recovers the camera positions from the frames, and Gaussian splatting software turns them into a 3D model. The post walks through every step and includes the video prompt.</td><td width="33%" valign="top"><a href="https://x.com/GeekCatX/status/2091813717721940275"><img src="https://pbs.twimg.com/amplify_video_thumb/2091794659618197504/img/vhM-aDWzPHSQosES.jpg" alt="Quiet Japanese Cafe Under Cherry Blossoms" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=geekcatx-940275">Quiet Japanese Cafe Under Cherry Blossoms</a></b><br><sub>Hailuo (MiniMax H3) H3 · @GeekCatX · 🔖 574</sub><br>An illustrated green cafe with a bicycle, flower pots and a blossoming tree holds nearly still for a calm, slow-living mood, made with MiniMax H3. The prompt is in the comments.</td><td width="33%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1vyhy6qeu3">Black cat mascot acts out 32 comic emotions</a></b><br><sub>Hailuo (MiniMax H3) H3 · @Miorning喵咛 · 🔖 1.6k</sub><br>A plush black cat performs 32 manga-style reactions, from a furious chibi tantrum to sagging under a giant sweat drop, each captioned with its core prompt. The demos use first and last frames, which the creator finds steadier than text alone.</td><td width="33%" valign="top"><a href="https://x.com/itsshara_ai/status/2084571189117366484"><img src="https://pbs.twimg.com/amplify_video_thumb/2084571169555206144/img/Z_ZOzExEZVOsr8Se.jpg" alt="Sci-fi weapon menu cuts into city gameplay" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=itsshara_ai-366484">Sci-fi weapon menu cuts into city gameplay</a></b><br><sub>Hailuo (MiniMax H3) H3 · @itsshara_ai · 🔖 31</sub><br>A mock game menu swaps parts on a glowing arm blade, confirms the build and drops the character onto a rainy neon street with a game HUD. Made with MiniMax H3 and GPT Image 2, with the prompt posted.</td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ai_artworkgen/status/2098415995408818272"><img src="https://pbs.twimg.com/amplify_video_thumb/2098415372818890762/img/26v5v09ZXD1eh3rN.jpg" alt="Cracked-skin ogre rants about skincare up close" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ai_artworkgen-818272">Cracked-skin ogre rants about skincare up close</a></b><br><sub>Hailuo (MiniMax H3) H3 · @ai_artworkgen · 🔖 104</sub><br>A grey, deeply fissured creature with gold teeth fumes that his complexion needs no products while the framing jumps between eyes and mouth. A Midjourney image set the face, the creator&#x27;s own scary-voice recording drove speech, and the prompt timestamps every cut.</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1vgynd7/2d_chibi_girl_added_just_a_pinch_minimax_h3/"><img src="https://external-preview.redd.it/OGZlNXRtdm53cGhoMezAMwuCvcwEOrPXPjwBqVnEAy1n8m9wsibVD_Wukqan.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=06caad94d744aada25c83645bdab0e84af399b54" alt="Cartoon girl over-seasons a photoreal kitchen wok" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=devajyoti1231-1vgynd7">Cartoon girl over-seasons a photoreal kitchen wok</a></b><br><sub>Hailuo (MiniMax H3) H3 · u/Devajyoti1231 · ♥ 2k</sub><br>A flat, sticker-like chibi character stands on a photoreal kitchen counter, dumps far too much chili into a wok, then turns bright red with swirling eyes. Made with MiniMax H3.</td><td width="33%" valign="top"><a href="https://x.com/Strength04_X/status/2101868703482876376"><img src="https://pbs.twimg.com/amplify_video_thumb/2101868371692388352/img/DWQM2XfMDP5DWRMS.jpg" alt="Cat wrecks a computer desktop, then tidies up" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=strength04_x-876376">Cat wrecks a computer desktop, then tidies up</a></b><br><sub>Hailuo (MiniMax H3) H3 · @Strength04_X · 🔖 157</sub><br>A headphone-wearing tabby sneezes app icons off a Mac-style desktop, then paws them back into place as if nothing occurred. Generated with Hailuo H3 Max through ImagineArt, with the prompt in the comments.</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/StableDiffusion/comments/1vgxf4x/minimax_h3_turbo_lora/"><img src="https://external-preview.redd.it/bzY4M284bmRqcGhoMQu-IclgHTwByCDHSd6PHyVJetUDAlSjAOIxJd38jfsc.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=e2f3f72a966a893b3aeff214c8d045afb57c89d4" alt="A barber gives a bald eagle a haircut" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=organix33-1vgxf4x">A barber gives a bald eagle a haircut</a></b><br><sub>Hailuo (MiniMax H3) H3 · u/Organix33 · ♥ 1.6k</sub><br>Phone-style vertical footage of a barber spraying and snipping a wig-like mop on a caped bald eagle, shown with a ComfyUI-ready conversion of a MiniMax H3 Turbo LoRA.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1yikyur/we_built_casual_exo2ego_to_generate_firstperson/"><img src="https://external-preview.redd.it/a293ODVvZ2lrejZpMRuTjWWTLlWyD8smMCARSZiI2S7VyzQxcSEzSfFX76Ms.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=aa02aa19eadfcbd2e85daa5bb19549ff7e255ce2" alt="Turning third-person clips into first-person views" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mlshih-1yikyur">Turning third-person clips into first-person views</a></b><br><sub>Hailuo (MiniMax H3) H3 · u/MLShih · ♥ 1.5k</sub><br>Split screens show a parkour run, a violinist and a kitesurfer next to generated point-of-view versions of each. The authors built the method on MiniMax H3 and released code, weights and a local demo.</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/StableDiffusion/comments/1vp9nvj/pushing_minimax_h3_v2v_to_the_absolute_limit/"><img src="https://external-preview.redd.it/ampuNWZzYWN3a2poMSiQEnX1F9TA1NxReRPzvHNK5RjaGkUnHplZA8vNtfAj.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=1300f93aef673e37fc41ed15f1b22ff94a5e3486" alt="Home performance transformed into a night-time raptor" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hojenaia-1vp9nvj">Home performance transformed into a night-time raptor</a></b><br><sub>Hailuo (MiniMax H3) H3 · u/Hoje-Na-IA · ♥ 1.4k</sub><br>The creator films a dinosaur impression indoors, and MiniMax H3 turns the performer into a raptor while relighting the house as night. A split screen compares the iPhone original with the result, doors and toys included.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/GeekCatX/status/2102984305924559272"><img src="https://pbs.twimg.com/amplify_video_thumb/2102983852423831552/img/s4qnY1zIkRXlpnh0.jpg" alt="Dancing cat video rebuilt as a clay-grey model" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=geekcatx-559272">Dancing cat video rebuilt as a clay-grey model</a></b><br><sub>Hailuo (MiniMax H3) H3 · @GeekCatX · 🔖 707</sub><br>A cat clip (middle) is turned into untextured grey-model animation by MiniMax H3 (top) and Seedance 2.5 (bottom). The creator judges the two close, with H3 far cheaper, and puts the prompt in a reply.</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/magnific/status/2090423731055448271"><img src="https://pbs.twimg.com/amplify_video_thumb/2090423708116779008/img/QsaLulB1KeUi1Zxj.jpg" alt="One crosswalk moment seen from three camera angles" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=magnific-448271">One crosswalk moment seen from three camera angles</a></b><br><sub>Hailuo (MiniMax H3) H3 · @magnific · 🔖 329</sub><br>A woman on a busy Japanese crosswalk is shown in a side close-up, a wide frontal view and from behind. The demo uses MiniMax H3 to change viewpoint on existing video without reshooting, with a prompt breakdown in the thread.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
