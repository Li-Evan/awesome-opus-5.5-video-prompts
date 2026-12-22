# Wan

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/wan.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=wan)

> Alibaba's video line. HappyWan makes up to 45 s with sound from up to 70 references; the older Wan 2.2 weights are open (Apache 2.0).

| | |
|---|---|
| **Latest** | HappyWan |
| **Released** | 2026-12-07 |
| **Status** | Available |
| **By** | Alibaba |
| **Where to use** | HappyWan site, Alibaba Cloud Model Studio; open Wan 2.2 |
| **Pricing** | API $0.05 / $0.10 / $0.20 per s (480p/720p/1080p); Wan 2.2 free |
| **Clip length** | 2-45 s; Wan 2.2 about 5 s |
| **Resolution** | 480p-1080p, 4K on Prime; 2.2: 480p/720p |
| **Sound** | HappyWan: dialogue, music, SFX; 2.2 text/image modes silent |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

Model Studio also sells Wan 3.0 (up to 30 s) and the older Wan 2.7 (2–15 s, 720p or 1080p). Neither Wan 3.0 nor HappyWan has open weights; the newest open releases are Wan 2.2 and add-ons such as Wan-Animate-2. The HappyWan API also bills input video seconds.

## How to prompt Wan

**Formula**

```text
[Video type, main event, tone].
References: @Image1 is [who], keep [face and clothes]. @Audio1 is [who]'s voice.
Overall: [place, time, weather]; [characters]; [light, colour, texture]; [music and ambience]. No subtitles.
Shot 1 (0:00–[0:08]): [subject] [action]; [shot size, camera move]; [dialogue or sound].
Shot 2 ([0:08]–[0:15]): [what happens next].
```

**Do**

- Call files by upload order (@Image1, @Video1, @Audio1) and say what to keep or ignore.
- For long clips, write shots with connected time ranges, each with action, camera and sound.
- Write exact dialogue and who says it; say when music comes in or fades.
- State exclusions plainly: 'No subtitles', 'No BGM', 'no cuts'.
- Image-to-video: describe only motion and camera; 'fixed camera' holds it still.
- Running open Wan 2.2, turn on prompt extension (--use_prompt_extend).

**Avoid**

- Staying silent about speech or music you don't want; the model adds its own.
- Overfilling a time range; actions bunch up and speech speeds up.
- Renaming uploads in the prompt; keep their @ labels.
- Asking standard HappyWan for 4K or HDR; only Prime offers them.

### Syntax examples

Written for this list to show the syntax; results will vary.

**HappyWan structure: overview, references, overall setup, timed shots.**

```text
A 20-second quiet comedy: an old fisherman loses a staring contest with a pelican on a wooden pier.
References: @Image1 is the fisherman; keep his face and green knit hat.
Overall: overcast afternoon, grey-green sea, soft light, documentary look; waves and creaking boards. No subtitles, no BGM.
Shot 1 (0:00–0:07): fixed wide shot. The pelican lands beside his bucket.
Shot 2 (0:07–0:14): alternating close-ups. Neither one blinks.
Shot 3 (0:14–0:20): he sighs, hands over a fish and mutters, "Fine. You win."
```

**Chinese labels such as @图1 are accepted.**

```text
一支 12 秒的温情短片：清晨，奶奶在阳台给孙女扎辫子。
素材：@图1 是奶奶，保留她的脸和花围裙。
整体设定：老居民楼阳台，清晨侧光，暖色写实；有鸟叫和楼下早点摊的声音；不要字幕，无BGM。
分镜1（0:00–0:06）：固定机位中景，孙女坐在小板凳上，奶奶在身后梳头。
分镜2（0:06–0:12）：缓缓推近两人的手和红头绳，奶奶轻声说："别动，马上就好。"
```

[Official guide ↗](https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-prompt-guide) · [Wan ↗](https://www.happywan.cn/)

## Copy-ready prompts from official sources

### Boxing cats under a stage spotlight

Subject, outfit, action and lighting in one sentence are enough for a quick text-to-video test.

```text
Two anthropomorphic cats in comfy boxing gear and bright gloves fight intensely on a spotlighted stage.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L147) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Cat in sunglasses on a surfboard

Image-to-video prompt that opens with the style, then covers subject, background, posture and shot size in order.

```text
Summer beach vacation style, a white cat wearing sunglasses sits on a surfboard. The fluffy-furred feline gazes directly at the camera with a relaxed expression. Blurred beach scenery forms the background featuring crystal-clear waters, distant green hills, and a blue sky dotted with white clouds. The cat assumes a naturally relaxed posture, as if savoring the sea breeze and warm sunlight. A close-up shot highlights the feline's intricate details and the refreshing atmosphere of the seaside.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L198) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Pose and audio driven singing

With an image, a pose video and an audio track doing the driving, the speech-to-video prompt only names the action.

```text
a person is singing
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L282) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Girl with two donkeys in tall grass

Wan's cinematic formula: lighting, shot size and composition tags first, then a concrete scene description.

```text
Edge lighting, medium close-up shot, daylight, left-heavy composition. A young girl around 11-12 years old sits in a field of tall grass, with two fluffy small donkeys standing behind her. She wears a simple floral dress with hair in twin braids, smiling innocently while cross-legged and gently touching wild flowers beside her. The sturdy donkeys have perked ears, curiously gazing toward the camera. Sunlight bathes the field, creating a warm natural atmosphere.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L54) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Overhead shot of a woman floating in dark water

Chinese tag preamble (time, light, angle, lens, colour), then a tilt-down that leads into the head turn.

```text
黎明，顶光，俯视角度拍摄，日光，长焦，中心构图，近景，高角度拍摄，荧光，柔光，冷色调，在昏暗的环境中，一个外国白人女子在水中仰面漂浮。俯拍近景镜头中，她有着棕色的短发，脸上有几颗雀斑。随着镜头下摇，她转过头来，面向右侧，水面上泛起一圈涟漪。虚化的背景一片漆黑，只有微弱的光线照亮了女子的脸庞和水面的一部分区域，水面呈现蓝色。女子穿着一件蓝色的吊带，肩膀裸露在外。
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L26) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Candlelit woman talking at a table

Over-the-shoulder firelight portrait that names hands, mouth and props so the gesture has something to act on.

```text
Right-heavy composition, warm colors, night time, firelight, over-the-shoulder angle. An eye-level close-up of a foreign woman indoors wearing brown clothes with colorful necklace and pink hat. She sits on a charcoal-gray chair, hands on black table, eyes looking left of camera while mouth moves and left hand gestures up/down. White candles with yellow flames sit on the table. Background shows black walls, with blurred black mesh shelf nearby and black crate containing dark items in front.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L56) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Two men struggle over a blue object

Image-to-video choreography: each camera move is tied to a change in what the people are doing.

```text
The camera captures two men fighting. They start lying on the ground, then the camera moves upward as they stand up. The camera shifts left, showing the man on the left holding a blue object while the man on the right tries to grab it, resulting in a fierce back-and-forth struggle.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L90) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Pull-back reveals two men on the stairs

Short image-to-video pattern: one camera move, one action, and who is on which side.

```text
The camera pulls back to show two foreign men walking up the stairs. The man on the left supports the man on the right with his right hand.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L95) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### A man's changing expressions while talking

For talking-head image-to-video, spell out the expression changes in order instead of describing the face.

```text
A man talks, his expression shifting from smiling to closing his eyes, reopening them, and finally smiling with closed eyes. His gestures are lively, making various hand motions while speaking.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L97) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Hand ruling a line on paper

Tutorial-style close-up: name the tool, the hand and the stroke so the motion stays physical.

```text
A close-up of someone measuring with a ruler and pen, drawing a straight line on paper with a black marker in their right hand.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L98) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Model car crossing a wooden board

Give the travel direction and the ground it crosses; the still image already supplies the look.

```text
A model car moves on a wooden board, traveling from right to left across grass and wooden structures.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L99) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Camera slides left, then pushes in on a breakwater

Two chained camera moves in a single sentence, with no static description at all.

```text
The camera moves left, then pushes forward to capture a person sitting on a breakwater.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L100) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

## Community cases (32)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tanluai-258070">75-second wuxia one-take driven by block previz</a></b><br><sub>Wan · @TanLuAI · 🔖 1.3k</sub><br>GPT-6.3 Astra built a block-figure Blender previz, and HappyWan turned it, with eight character images, into a long take from a snowy courtyard to a cave. It was generated as 45- and 30-second passes, then retimed to about 81 seconds.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/TanLuAI/status/2133475248846884999"><img src="https://pbs.twimg.com/amplify_video_thumb/2133473853666103296/img/BHyD4Z2dyMxbDYFk.jpg" alt="Hanok banquet one-take threads past dozens of guests" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tanluai-884999">Hanok banquet one-take threads past dozens of guests</a></b><br><sub>Wan · @TanLuAI · 🔖 661</sub><br>An 82-second take joined from 45- and 37-second renders follows a woman in white down through a costumed gathering in a Korean wooden house to a restroom. A GPT-6.3 Astra previz and 17 reference assets guide HappyWan.</td><td width="33%" valign="top"><a href="https://x.com/VictorInFocus/status/2088029679341261198"><img src="https://pbs.twimg.com/amplify_video_thumb/2088023528402526208/img/ttNfGUjGbw9aVzSG.jpg" alt="Bright-suited men face off in the desert" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=victorinfocus-261198">Bright-suited men face off in the desert</a></b><br><sub>Wan 3.0 · @VictorInFocus · 🔖 163</sub><br>Four older men in pink, cream and rust outfits aim revolvers at each other under a wide blue sky, in a sun-bleached 1970s movie look. Made with Wan 3.0 from the creator&#x27;s earlier Midjourney V8.2 characters, with the prompt in a follow-up post.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/leaf_sanren/status/2130234591671910774"><img src="https://pbs.twimg.com/amplify_video_thumb/2130234475292565504/img/HOX-dw0EIRoK1WEC.jpg" alt="Boy swims through a rice field turned ocean" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leaf_sanren-910774">Boy swims through a rice field turned ocean</a></b><br><sub>Wan · @leaf_sanren · 🔖 130</sub><br>A paddy becomes clear water full of goldfish, a boy dives in and an old farmer bags a golden fish, a rural-China twist on another creator&#x27;s prompt. HappyWan made the 36 seconds at 480p, upscaled to 1080p on Google Colab for 0.32 compute units.</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/2004484855925481899"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2004484833477525504/pu/img/25tAl81Yocfd78Ck.jpg" alt="Scarred pilgrim approaches a ruined cathedral" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-481899">Scarred pilgrim approaches a ruined cathedral</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 50</sub><br>A 15-second gothic multi-shot made with WAN 2.6 on Krea: a cloaked pilgrim trudges through a foggy dead forest, the camera closes on a scarred face under the hood, then climbs over a ruined cathedral. The shot list is in the post.</td><td width="33%" valign="top"><a href="https://x.com/ethan_walker_ai/status/2130077992194068964"><img src="https://pbs.twimg.com/amplify_video_thumb/2130077879228923904/img/u0gCrhHWFEi11oJ6.jpg" alt="Radio host&#x27;s final broadcast as a fireball looms" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ethan_walker_ai-068964">Radio host&#x27;s final broadcast as a fireball looms</a></b><br><sub>Wan · @ethan_walker_ai · 🔖 7</sub><br>An ageing broadcaster leans into his microphone while a burning red fireball bears down on the skyline and the city answers him. HappyWan on Pika produced the 45-second disaster short, sound included, from a single prompt.</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/VibeEverything/status/2130237120338080024"><img src="https://pbs.twimg.com/amplify_video_thumb/2130236234677325824/img/9DTVwE9MEPV4t4uC.jpg" alt="Skewer-eating girl: HappyWan against Seedance 2.5" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=vibeeverything-080024">Skewer-eating girl: HappyWan against Seedance 2.5</a></b><br><sub>Wan · @VibeEverything · 🔖 692</sub><br>One prompt run on HappyWan (top) and Seedance 2.5 (bottom), stacked so both takes of a young woman snacking on grilled skewers in a warm room can be compared. The poster says HappyWan costs about a third as much.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/double_burger_2/status/2132734877330296964"><img src="https://pbs.twimg.com/amplify_video_thumb/2132727858015481856/img/bgX7TmevY8PViQqa.jpg" alt="Paint-wielding kid meets a giant white lion" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=double_burger_2-296964">Paint-wielding kid meets a giant white lion</a></b><br><sub>Wan · @double_burger_2 · 🔖 204</sub><br>A 45-second stacked comparison of Kling 4.5 and HappyWan: a child with a long staff faces an enormous white lion while ribbons and waves of vivid paint sweep across a desert. The poster sees a big quality gap but shares no prompt.</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/2001948141038293226"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2001948118305136640/pu/img/HboqV-SoC7ndOPXp.jpg" alt="Lone desert wanderer gazes toward ancient ruins" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-293226">Lone desert wanderer gazes toward ancient ruins</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 143</sub><br>A single Wan 2.6 prompt yields 15 seconds of several shots: a cloaked traveler trudging over dunes, a tearful low-angle face under the hood and a rising view of ruins at dusk. The full prompt is in the post.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/2005689044789801061"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2005689017644306432/pu/img/9jZddvVHn4ZsibTz.jpg" alt="Girl spins and runs through a sunset sunflower field" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-801061">Girl spins and runs through a sunset sunflower field</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 24</sub><br>A 15-second, three-beat Wan 2.6 sequence: a girl in white twirls at golden hour, runs through tall sunflowers with a handheld follow, then pauses by a wooden fence as the camera moves in. The prompt is in the post.</td><td width="33%" valign="top"><a href="https://x.com/Just_sharon7/status/2052034241509429526"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2052033772393283584/pu/img/Aa0Vll2P-In3I4aV.jpg" alt="Convenience store visit with floating hand-drawn doodles" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=just_sharon7-429526">Convenience store visit with floating hand-drawn doodles</a></b><br><sub>Wan 2.7 · @Just_sharon7 · 🔖 6</sub><br>A 96-second Wan 2.7 challenge entry follows a young woman browsing a convenience store and checking out with a basket while sketched hearts and symbols float around her, then sitting outdoors at dusk with chocolate and her phone.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/loukidefi/status/2131050892312912324"><img src="https://pbs.twimg.com/amplify_video_thumb/2131050679988867072/img/RpCNK8Q-7tpghX6w.jpg" alt="Blizzard monk gets a light from a dragon" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=loukidefi-912324">Blizzard monk gets a light from a dragon</a></b><br><sub>Wan · @loukidefi · 🔖 1</sub><br>A stacked same-prompt test: HappyWan spins a seven-shot anime story of a snowbound monk in blue glasses lighting up with a dragon&#x27;s help, while Wan 3 leaves him standing motionless. No prompt is shared.</td>
</tr>
</table>

[All 13 in Stories and Short Films →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=wan&c=story)

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/mattshumer_/status/2130384945474335173"><img src="https://pbs.twimg.com/amplify_video_thumb/2130384718663237632/img/FCeTNllbs5PdUPoS.jpg" alt="Blender blockout turned into monster VFX battle" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mattshumer_-335173">Blender blockout turned into monster VFX battle</a></b><br><sub>Wan · @mattshumer_ · 🔖 1.4k</sub><br>Finished shots of a winged eyeball beast, a sword-wielding skeleton and a tentacled creature over a city play above their Blender blockouts. Fable 5.2 staged the scenes through the Higgsfield MCP and animated them with HappyWan, generating for a couple of hours until ten takes passed.</td><td width="33%" valign="top"><a href="https://x.com/caravfxaigc/status/2129198755140468867"><img src="https://pbs.twimg.com/amplify_video_thumb/2129197614478577665/img/Ew2d2bxjEDCZXDPO.jpg" alt="Spiked kaiju and a lightning-wreathed giant amid explosions" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=caravfxaigc-468867">Spiked kaiju and a lightning-wreathed giant amid explosions</a></b><br><sub>Wan · @caravfxaigc · 🔖 200</sub><br>Widescreen shots move between a spiked monster amid flames, a blast full of flying debris and a giant crackling with lightning. The creator tried the model then codenamed Black Falcon on Renoise, praised its very first take and put the prompt in the comments.</td><td width="33%" valign="top"><a href="https://x.com/hq4ai/status/2130162426842845551"><img src="https://pbs.twimg.com/amplify_video_thumb/2130161968917118976/img/lyj3LqUm5nAsev03.jpg" alt="Wuxia fights from wine hall to open battlefield" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hq4ai-845551">Wuxia fights from wine hall to open battlefield</a></b><br><sub>Wan · @hq4ai · 🔖 187</sub><br>A 142-second wuxia showcase, the creator&#x27;s first collaboration with HappyWan: a red-clad fighter leaps past a wine banner and duels among hanging cloth, and soldiers later take on hulking giants in the open. The post reports 45-second single takes and support for up to 50 reference images.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=finiyang-424853">Spearman takes on hatted assassins in rainy bamboo</a></b><br><sub>Wan · @FiniYang · 🔖 30</sub><br>A white-robed spear fighter faces assassins in straw hats under heavy rain, in a 25-second 21:9 wuxia sequence. The model codenamed Black Falcon generated it from text alone, with ten camera setups written out second by second.</td><td width="33%" valign="top"><a href="https://x.com/HBCoop_/status/1971230761173828065"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1971230737773805568/pu/img/olicNY9HCjE-UHiJ.jpg" alt="Eight video models ride the same mountain road" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hbcoop_-828065">Eight video models ride the same mountain road</a></b><br><sub>Wan 2.5 · @HBCoop_ · 🔖 466</sub><br>A grid of motorbike rides generated from one first-person racing prompt on Veo 3, Kling 2.5, PixVerse 5, Wan 2.5, Runway Gen-4, Luma Ray3, Hailuo 02 and Seedance Pro, with up to four tries each. The prompt is printed in the middle of the frame.</td><td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/2016083608503525801"><img src="https://pbs.twimg.com/amplify_video_thumb/2016083529617088513/img/_-vY30DOul7jtYEJ.jpg" alt="Snowboarder leaps off a ridge into golden clouds" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-525801">Snowboarder leaps off a ridge into golden clouds</a></b><br><sub>Wan 2.6 · @LudovicCreator · 🔖 24</sub><br>A five-shot Wan 2.6 sequence moves from a lone board on a windy peak through powder carving, an ice-edge close-up and a cliff spin to a quiet twilight stop. The labeled shot prompt is in the post.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/2046684194504351864"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2046684145896583168/pu/img/pbYuGpEOQbACdYNN.jpg" alt="Giant robot answers tanks with a missile barrage" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-351864">Giant robot answers tanks with a missile barrage</a></b><br><sub>Wan 2.7 · @LudovicCreator · 🔖 21</sub><br>A 15-second Wan 2.7 shot: a towering machine wades into tank fire in a shattered city and unleashes missiles before the view pulls up over burning streets. The labeled prompt is in the post.</td><td width="33%" valign="top"><a href="https://x.com/Just_sharon7/status/2051369789504012382"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2051369562906775552/pu/img/xdvLDjLp0M4AiT-k.jpg" alt="Armored warriors and black wolves under alien skies" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=just_sharon7-012382">Armored warriors and black wolves under alien skies</a></b><br><sub>Wan 2.7 · @Just_sharon7 · 🔖 6</sub><br>A roughly 40-second Wan 2.7 sci-fi fantasy: armored long-haired warriors and huge dark wolves gather under a swirling alien sky, and a spear driven into the floor sets off crackling light. The prompts in the post time each segment second by second.</td><td width="33%" valign="top"><a href="https://x.com/ShamiWeb3/status/2049160690179649937"><img src="https://pbs.twimg.com/amplify_video_thumb/2049147170549567489/img/Rt5S0FqSgeBwRfq9.jpg" alt="Wine-spitting fighter shrinks a lava giant to a puppy" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=shamiweb3-649937">Wine-spitting fighter shrinks a lava giant to a puppy</a></b><br><sub>Wan 2.7 · @ShamiWeb3 · 🔖 1</sub><br>A 10-second Wan 2.7 action comedy: a young woman drinks, spits a glowing orb, leaps at a lava-cracked giant and strolls off with it shrunk into a leashed dog. The structured prompt is in the post.</td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/hellorob/status/1974867680617451748"><img src="https://pbs.twimg.com/amplify_video_thumb/1974867604293525505/img/BLZG7VEcbLf27UIM.jpg" alt="Side-by-Side Recast of a Sora Product Clip" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hellorob-451748">Side-by-Side Recast of a Sora Product Clip</a></b><br><sub>Wan · @hellorob · 🔖 1.7k</sub><br>Side-by-side panels show a product photo turned into a creator-style clip by Sora 2, then re-cast with a chosen AI face through Wan Animate so the same presenter can return. Steps are laid out in the thread.</td><td width="33%" valign="top"><a href="https://x.com/Timmysofine/status/2130077632926548439"><img src="https://pbs.twimg.com/amplify_video_thumb/2130077209524047872/img/nwm93ngaz97IJTH9.jpg" alt="A single self-photo becomes a lip-synced street walk" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=timmysofine-548439">A single self-photo becomes a lip-synced street walk</a></b><br><sub>Wan · @Timmysofine · 🔖 31</sub><br>The creator walks down a tree-lined brownstone street, smiling and speaking to the camera, all generated from a single picture and one prompt with HappyWan on Pika. The prompt is posted in the replies.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/PrometheanAIX/status/2114378955180458476"><img src="https://pbs.twimg.com/amplify_video_thumb/2114372891852537856/img/JEUyIhj0vtdNrers.jpg" alt="Handheld Manhattan night out ending on a rooftop" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=prometheanaix-458476">Handheld Manhattan night out ending on a rooftop</a></b><br><sub>Wan 3 · @PrometheanAIX · 🔖 1</sub><br>A 15-second, five-scene Wan 3 vlog: a couple stroll busy Manhattan streets and join friends for a rooftop toast, starting from a supplied first frame. The long prompt in the post fixes faces and outfits and rules out added music.</td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1mYd8BqELa/"><img src="https://i2.hdslb.com/bfs/archive/79d6c00ab5eb27bdb837c42b703f725476d37810.jpg@640w.webp" alt="Humanity&#x27;s flight dream told through close-up objects" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1myd8bqela">Humanity&#x27;s flight dream told through close-up objects</a></b><br><sub>Wan 2.7 · @冒牌行星 · 🔖 712</sub><br>A three-minute history short about reaching the sky, told through close-ups such as a feather dipped in ink, a tiny rocket held in hand and a camera beside a notebook. Made with Wan 2.7 in a collaboration with Tongyi Wanxiang.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/churvikv/status/2115009555364975049"><img src="https://pbs.twimg.com/amplify_video_thumb/2115009204968620032/img/7l8g1eD4AVBw3o2Q.jpg" alt="FPV river flight ending at an autumn castle" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=churvikv-975049">FPV river flight ending at an autumn castle</a></b><br><sub>Wan 3 · @churvikv · 🔖 4</sub><br>A 10-second FPV-style flight skims a turquoise river past autumn trees and rises to a storybook castle in shafts of sunlight. It was made on ImagineArt with Wan 3 and GPT Image 2.5 Flare, and the video prompt is in the post.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Just_sharon7/status/2049137646191137137"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2049137278908502016/pu/img/kAETTHLS3LcPSxRP.jpg" alt="Sorceress floats an unimpressed tabby cat" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=just_sharon7-137137">Sorceress floats an unimpressed tabby cat</a></b><br><sub>Wan 2.7 · @Just_sharon7 · 🔖 8</sub><br>A roughly 40-second Wan 2.7 challenge entry: a woman in a red leather jacket conjures a glowing orb and lifts a doubtful tabby into a slow-motion arc. The shot-by-shot prompts are in the post.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/simonecanciello/status/2125999824369528973"><img src="https://pbs.twimg.com/amplify_video_thumb/2125999509339611137/img/faaVxkQ6lVSdOIB1.jpg" alt="Shocked selfie reaction with a swappable AI character" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=simonecanciello-528973">Shocked selfie reaction with a swappable AI character</a></b><br><sub>Wan 3.0 · @simonecanciello · 🔖 1.1k</sub><br>A bespectacled woman gapes at the camera in a selfie reaction, shared with a recipe for recasting it: a GPT Image 2.6 character sheet plus Wan 3.0 Prime. The creator puts the cost near $0.20.</td><td width="33%" valign="top"><a href="https://x.com/leaf_sanren/status/2132460613477789805"><img src="https://pbs.twimg.com/amplify_video_thumb/2132455861369126912/img/MWPdqE-ZVLX0ns97.jpg" alt="Viral kitten clip remade with a white cat" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leaf_sanren-789805">Viral kitten clip remade with a white cat</a></b><br><sub>Wan · @leaf_sanren · 🔖 331</sub><br>The viral original plays on the left while a white cat repeats its moves, framing and cuts on the right. Codex on GPT-6.3 broke the clip down, made two portraits from a cat photo and ran HappyWan&#x27;s edit mode, keeping the original sound.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/hulipanpan1/status/2133088103388631281"><img src="https://pbs.twimg.com/amplify_video_thumb/2133087344467337216/img/MrOrbgmFEGbpBLxR.jpg" alt="Viral clip recreated with the creator&#x27;s orange cat" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hulipanpan1-631281">Viral clip recreated with the creator&#x27;s orange cat</a></b><br><sub>Wan · @hulipanpan1 · 🔖 188</sub><br>The creator&#x27;s orange tabby, with copies of itself, acts out a viral Douyin clip on white, keeping the original moves, camera and sound. GPT-6.3 Astra made two studio stills from pet photos and drove HappyWan&#x27;s edit mode for about $2; the full prompt is in the post.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/op7418/status/1949831628244525088"><img src="https://pbs.twimg.com/amplify_video_thumb/1949830554029080576/img/cFWJC69nl9UMLxgI.jpg" alt="Notes on an Image Direct the Animation" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=op7418-525088">Notes on an Image Direct the Animation</a></b><br><sub>Wan 2.2 · @op7418 · 🔖 93</sub><br>After a short cartoon example, numbered notes and arrows written onto a foggy pasture picture steer Wan 2.2: cows walk forward and a border collie appears. The creator was trying an annotation trick that had just caught on with Veo 3.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
