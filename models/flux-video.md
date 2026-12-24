# FLUX Video

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/flux-video.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=flux-video)

> Makes 5-20 s videos with sound from text, a start frame or up to eight image, video and audio references, and edits existing clips.

| | |
|---|---|
| **Latest** | 3.1 |
| **Released** | 2026-12-09 |
| **Status** | Available |
| **By** | Black Forest Labs |
| **Where to use** | Black Forest Labs API; weights not public |
| **Pricing** | List $0.10-0.44/s; 50% off to 23 Dec, then 25% off to 6 Jan |
| **Clip length** | 5-20 s, or auto |
| **Resolution** | HD (1280x704) to 4K UHD, 24 fps |
| **Sound** | Always on, synced to the picture |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

FLUX 3 Video (preview) is still served: use it for multi-keyframe clips, draft mode or continuing a video. fal also offers FLUX 3 Max, post-trained by fal with Black Forest Labs. Video weights are licensed to companies and can't be downloaded openly yet.

## How to prompt FLUX Video

**Formula**

```text
[Shot size and camera move] of [subject] [action] in [place]. [Light and style].
0-[x] s: [first beat]. [x]-[y] s: [second beat]. (or: Single continuous shot, no cuts.)
[Speaker] says "[line]". Ambience: [...]. Effects: [...]. Music: [...].
References: image 1 is [who]; image 2 is [place]; video 1 is the motion only, not its [people or setting].
```

**Do**

- Call inputs image 1, video 1, audio 1 (no @) and state each one's role.
- When borrowing motion from a video, say what to ignore, such as its person or stage.
- Quote spoken words, name the speaker and keep each turn under about 12 words.
- Time the beats (0-3 s: …) and mark cuts, or write that it is one continuous shot.
- Write ambience, effects and music separately and name what makes each sound.
- Build longer scenes one short shot at a time, with one to three references.

**Avoid**

- Asking for silence; name the sound you want instead.
- Using a start frame together with references; the API does not allow it.
- Several subjects in one reference image.
- Many references or long action-heavy scenes in one request.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Roles first, then the action, one short line and named sounds.**

```text
image 1 is the chef. image 2 is the kitchen. The chef from image 1 works in the kitchen of image 2, tossing vegetables in a wok as flames jump. Single continuous shot, no cuts, slow push-in. She says "Ninety seconds, that's all it needs." Ambience: extractor fan hum. Effects: oil sizzling.
```

**Timed beats, marked cuts and separate sound layers.**

```text
0-3 s: wide shot of a lighthouse keeper climbing a spiral stair with a lantern. 3-6 s: cut to a close-up of his hand lighting the great lamp. 6-10 s: cut outside as the beam sweeps across a dark, rough sea. Ambience: wind and waves. Effects: boots on iron steps, the lamp catching. Music: low solo cello.
```

[Official guide ↗](https://docs.bfl.ml/guides/prompting_video_overview) · [FLUX Video ↗](https://bfl.ai/blog/flux-3-1-video)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Weather presenter delivers one line to camera

Quote the spoken line, name delivery and lighting, and rule out on-screen text and subtitles.

```text
A weather presenter on camera in front of a stylized storm map, speaking directly to
the lens: "Storm season is here, and this time, we're ready." Confident delivery,
clean studio lighting. No on-screen text, no subtitles.
```

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-audio-dialogue/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · © 2026 Black Forest Labs Inc. (MIT). Prompts copied unchanged from the skill files (list indentation removed); Chinese translations added.</sub>

### Layering a voice over café sound and piano

A mix direction in plain words: voice in front, ambience low, music entering late without masking it.

```text
Her line is foreground and fully intelligible. Café chatter and espresso hiss remain
low and diffuse. A restrained piano pulse enters beneath the final words without
masking them.
```

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-audio-dialogue/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · © 2026 Black Forest Labs Inc. (MIT). Prompts copied unchanged from the skill files (list indentation removed); Chinese translations added.</sub>

### A ceramic cup cracks in sync with its sound

Tie a sound to the exact action ('as the cup hits the tile') to land it on the right frame.

```text
As the cup hits the tile, it cracks with one sharp ceramic snap.
```

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-audio-dialogue/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · © 2026 Black Forest Labs Inc. (MIT). Prompts copied unchanged from the skill files (list indentation removed); Chinese translations added.</sub>

### Closed bud to full bloom between two keyframes

With first and last frames supplied, describe only the motion between them and what must stay put.

```text
The camera continues a slow push-in as the closed flower opens naturally into the final
bloom. The stem remains fixed in place, the same soft morning light holds across the
shot, and a light breeze moves the surrounding leaves without changing the composition.
```

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-keyframes-continuation/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · © 2026 Black Forest Labs Inc. (MIT). Prompts copied unchanged from the skill files (list indentation removed); Chinese translations added.</sub>

### Continue a horseback ride into the fog

A continuation names what carries across the seam: momentum, camera angle and sound.

```text
Continue from the rider's existing forward momentum. The camera keeps the same low
trailing angle as the horse crests the hill and enters dense fog; hoofbeats and wind
carry across the boundary without a reset.
```

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-keyframes-continuation/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · © 2026 Black Forest Labs Inc. (MIT). Prompts copied unchanged from the skill files (list indentation removed); Chinese translations added.</sub>

### Three hard-cut shots of a desert drive

Label each shot, write HARD CUT, contrast scale and place between shots, and run one music bed across them.

```text
SHOT ONE: wide aerial of a desert highway at dawn, a single red car speeding through.
HARD CUT. SHOT TWO: interior close-up, the driver's hands drumming the wheel to the radio.
HARD CUT. SHOT THREE: from the roadside, the car shrinking into the heat haze.
Warm engine hum under one continuous music bed across all three shots.
```

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-prompt-doctor/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · © 2026 Black Forest Labs Inc. (MIT). Prompts copied unchanged from the skill files (list indentation removed); Chinese translations added.</sub>

### 1970s Super 8 home movie look (template)

Name the format's physical flaws (grain, gate corners, weave, splice jumps), not just 'vintage'.

```text
Super 8 home-movie footage from the 1970s. [SUBJECT AND ACTION] in [SETTING], warm
afternoon light. Heavy warm-toned film grain, rounded film-gate corners, blooming
highlights, dust and hair visible in the gate, slight gate weave, occasional splice jump.
Handheld, softly focused, saturated faded film color.
```

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-archival-formats/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · © 2026 Black Forest Labs Inc. (MIT). Prompts copied unchanged from the skill files (list indentation removed); Chinese translations added.</sub>

### 1980s VHS camcorder look (template)

4:3 pillarbox, chroma bleed and a head-switching band are concrete artifacts that sell the era.

```text
1980s VHS camcorder footage, soft and visibly low-resolution, 4:3 pillarboxed.
[SUBJECT AND ACTION] in [SETTING]. Heavy chroma bleed, horizontal scan lines, a magenta
head-switching band along the bottom of frame, tracking-error flicker, washed-out
low-contrast color. Bright sources bloom as a soft haze rather than a sharp flare.
```

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-archival-formats/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · © 2026 Black Forest Labs Inc. (MIT). Prompts copied unchanged from the skill files (list indentation removed); Chinese translations added.</sub>

### 1960s 16mm documentary look (template)

Film-stock color bias, scratches and available light define a period documentary look.

```text
16mm documentary footage from the 1960s. [SUBJECT AND ACTION] in [SETTING]. Muted
green-leaning film stock, handheld weave, visible print wear and vertical scratches,
shallow depth of field from a fast prime, available light only.
```

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-archival-formats/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · © 2026 Black Forest Labs Inc. (MIT). Prompts copied unchanged from the skill files (list indentation removed); Chinese translations added.</sub>

## Community cases (17)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/genel_ai/status/2083477122895733012"><img src="https://pbs.twimg.com/amplify_video_thumb/2083476528659365888/img/yAB9OhxUoCPTIKcZ?format=webp&amp;name=small" alt="Showa-Style Japanese TV Commercial for Barley Tea" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=genel_ai-733012">Showa-Style Japanese TV Commercial for Barley Tea</a></b><br><sub>FLUX Video 3 · @genel_ai · 🔖 72</sub><br>A faded 4:3 spot dressed up as a Showa-era Japanese commercial: two women chat on a wooden veranda with an electric fan and morning glories, then barley tea is poured over ice, the family drinks it outside and a package shot closes it. Made with FLUX 3 Video.</td><td width="50%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/umesh_ai/status/2082010903097311553"><img src="https://pbs.twimg.com/amplify_video_thumb/2082010486925910016/img/mmlugUbnEmrXDugu?format=webp&amp;name=small" alt="Fisherman hauls a sunken bicycle, seen above and below" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=umesh_ai-311553">Fisherman hauls a sunken bicycle, seen above and below</a></b><br><sub>FLUX Video 3 · @umesh_ai · 🔖 144 · <a href="https://x.com/umesh_ai/status/2082010903097311553">prompt ↗</a></sub><br>A dusk split screen pairs an old fisherman straining on a rope with an underwater view of the weed-wrapped bicycle he is slowly lifting. FLUX 3 made it from a prompt timed in segments, and Topaz upscaled it.</td><td width="50%" valign="top"><a href="https://x.com/venturetwins/status/2080318877154852912"><img src="https://pbs.twimg.com/amplify_video_thumb/2080317576668991488/img/ycIuWrrGoD0v19Nz?format=webp&amp;name=small" alt="Poodle, pizza dough and night-street film moments" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=venturetwins-852912">Poodle, pizza dough and night-street film moments</a></b><br><sub>FLUX Video 3 · @venturetwins · 🔖 263</sub><br>Warm, film-like clips include a curly-haired dog peering from a car, a chef tossing pizza dough and vintage cars on a dim street. After weeks of testing FLUX 3, the creator notes that one prompt can yield multi-shot videos as long as 20 seconds.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/umesh_ai/status/2100598282271781096"><img src="https://pbs.twimg.com/amplify_video_thumb/2100596706916388865/img/LyTutCqEc5FWx8hy?format=webp&amp;name=small" alt="Lantern-bearing traveler paddles through a misty swamp" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=umesh_ai-781096">Lantern-bearing traveler paddles through a misty swamp</a></b><br><sub>FLUX Video 3 · @umesh_ai · 🔖 105 · <a href="https://x.com/umesh_ai/status/2100598287544037831">prompt ↗</a></sub><br>A robed figure in a conical hat pushes past hanging roots, glides between towering trunks in fog and raises an oil lantern. It was made with FLUX 3 image-to-video, and the creator posted the prompt.</td><td width="50%" valign="top"><a href="https://x.com/umesh_ai/status/2081664138942529601"><img src="https://pbs.twimg.com/amplify_video_thumb/2081663780132630528/img/mJv_BMsKvm0gNprw?format=webp&amp;name=small" alt="Split screen hides the dog behind the hedge" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=umesh_ai-529601">Split screen hides the dog behind the hedge</a></b><br><sub>FLUX Video 3 · @umesh_ai · 🔖 446 · <a href="https://x.com/umesh_ai/status/2081664138942529601">prompt ↗</a></sub><br>One half trails a red-jacketed walker beside a tall hedge, while the other looks down from above and also sees a golden dog on the far side heading for the gap, until the two meet. FLUX 3 made it from a detailed two-camera prompt, then Topaz upscaled it.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/umesh_ai/status/2081376099519644043"><img src="https://pbs.twimg.com/amplify_video_thumb/2081375350022692864/img/AtIYneTgWh03tbT5?format=webp&amp;name=small" alt="Waiter and cyclist in rain, seen two ways" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=umesh_ai-644043">Waiter and cyclist in rain, seen two ways</a></b><br><sub>FLUX Video 3 · @umesh_ai · 🔖 193 · <a href="https://x.com/umesh_ai/status/2081376099519644043">prompt ↗</a></sub><br>A rainy café terrace plays twice side by side, as a high fixed wide shot and a waist-level tracking view, while a cyclist cuts close to a waiter balancing three drinks. FLUX 3 made it from one detailed prompt, which also asks for a sliding glass to be caught.</td><td width="50%" valign="top"><a href="https://x.com/seeksteve/status/2085582765911625959"><img src="https://pbs.twimg.com/media/HPF6btuXAAASKfo?format=webp&amp;name=small" alt="Birthday candles that make the lights come on" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=seeksteve-625959">Birthday candles that make the lights come on</a></b><br><sub>FLUX Video 3 · @seeksteve · 🔖 71 · <a href="https://x.com/seeksteve/status/2085587042428129744">prompt ↗</a></sub><br>In a grainy home-video scene, a child blows out birthday candles and the room lights switch on, though nobody asked for that. The creator uses it to show FLUX 3 filling in the likely next event; the whole prompt sits in the first comment.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/Lars_pragmata/status/2130758689707700643"><img src="https://pbs.twimg.com/amplify_video_thumb/2130758002395230208/img/UPLGs1Qll0auclmd?format=webp&amp;name=small" alt="One anime sunset prompt, three video models" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=lars_pragmata-700643">One anime sunset prompt, three video models</a></b><br><sub>FLUX Video 3.1 · @Lars_pragmata · 🔖 30</sub><br>Stacked panels put FLUX 3.1 Video on top, Seedance 2.5 in the middle and Black Falcon below, each rendering a girl on a rooftop water tower, a paper plane and a close-up. All ran at 5 seconds and 480p without reference images.</td><td width="50%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2115990516055884194"><img src="https://pbs.twimg.com/amplify_video_thumb/2115990407234637824/img/I876wspj27fbE4Fo?format=webp&amp;name=small" alt="Four-model test: a baby turtle heads to the sea" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artificialanlys-884194">Four-model test: a baby turtle heads to the sea</a></b><br><sub>Utopai X · @ArtificialAnlys · 🔖 1</sub><br>Artificial Analysis gives four models the same start image and prompt: in Utopai X&#x27;s take a hatchling turtle leaves tracks in the sand, gets tumbled by surf and paddles off underwater, then Dreamina Seedance 2.5, MiniMax H3 (768p) and FLUX 3 follow. The post&#x27;s phone-spin and trapeze tests are separate videos that are not shown here.</td><td width="50%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ozansihay/status/2085420070952649179"><img src="https://pbs.twimg.com/amplify_video_thumb/2085419634270851072/img/AG3fNuGcYtKaTg8F?format=webp&amp;name=small" alt="Caveman concert among dinosaurs, seven models compared" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ozansihay-649179">Caveman concert among dinosaurs, seven models compared</a></b><br><sub>Seedance 2.5 · @ozansihay · 🔖 178 · <a href="https://x.com/ozansihay/status/2085420070952649179">prompt ↗</a></sub><br>One Turkish prompt for a documentary-feel concert of cave people, with dinosaurs roaming nearby, is rendered in turn by FLUX 3, Seedance 2.0 and 2.5, MiniMax H3, Kling 3.0, Gemini Omni Flash and Grok Imagine 1.5. The full prompt is in the post.</td><td width="50%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/axsauer/status/2130715552788230307"><img src="https://pbs.twimg.com/amplify_video_thumb/2130715268858916864/img/rlWtMlLlzoHzZEiD?format=webp&amp;name=small" alt="Gray 3D blockout flight becomes photoreal Freiburg" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=axsauer-230307">Gray 3D blockout flight becomes photoreal Freiburg</a></b><br><sub>FLUX Video 3.1 · @axsauer · 🔖 84</sub><br>Side by side, a plain 3D blockout flythrough turns into a sunlit tour of Freiburg&#x27;s rooftops, gate tower and tree avenue, with a giant lynx clambering on a tower. The creator, who led the FLUX 3.1 Video project, used the model as a renderer guided by image references.</td><td width="50%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/cyrildiagne/status/2131312306516869274"><img src="https://pbs.twimg.com/amplify_video_thumb/2131311592482443264/img/enscrvQQ92nnKPWx?format=webp&amp;name=small" alt="Drag a portal seam, the runner changes worlds" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cyrildiagne-869274">Drag a portal seam, the runner changes worlds</a></b><br><sub>FLUX Video 3.1 · @cyrildiagne · 🔖 75</sub><br>On a phone held sideways, a finger drags a portal seam while a looping runner crosses into new worlds, from a snowfield with a huge creature to an office and a cottage. The creator&#x27;s making-of says one image-to-video loop was restyled 91 times with FLUX 3.1 Video, keeping 50 worlds.</td><td width="50%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/umesh_ai/status/2080976216262414442"><img src="https://pbs.twimg.com/amplify_video_thumb/2080976013262254080/img/Ja5-AMiZPXxXrBQP?format=webp&amp;name=small" alt="Four-camera CCTV split of one shop purchase" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=umesh_ai-414442">Four-camera CCTV split of one shop purchase</a></b><br><sub>FLUX Video 3 · @umesh_ai · 🔖 627 · <a href="https://x.com/umesh_ai/status/2080976216262414442">prompt ↗</a></sub><br>A 15-second FLUX 3 clip splits into four security-camera angles around one shelf-to-checkout purchase. The posted prompt demands that all views match; in practice timestamps drift and the wide camera misses the shoppers.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/blue_pen5805/status/2130716393452765460"><img src="https://pbs.twimg.com/amplify_video_thumb/2130716289471741953/img/Dd3qEya3avxYmKPd?format=webp&amp;name=small" alt="Loaf-shaped shiba lounging around a home" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=blue_pen5805-765460">Loaf-shaped shiba lounging around a home</a></b><br><sub>FLUX Video 3.1 · @blue_pen5805 · 🔖 376</sub><br>Vertical phone-style shots follow a shiba whose rounded, striped body looks like a bread loaf as it naps on the floor, sits by the cabinets and settles into the sink. The poster shared it as FLUX 3.1 Video, noting the model&#x27;s reputation for reference-based generation.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.reddit.com/r/SoraAi/comments/1xgcofh/flux_is_very_close_to_being_the_same_as_sora_2/"><img src="https://external-preview.redd.it/a2RjZjRrZG5id3hoMToPwEeL9MIfmifsK4XZMOT7Jql8S0i5eSyrRnkaIYFm.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=267e8073099ad6944480ad86b0d5943f45202e3d" alt="Bodycam Footage of a Chef Buried in Spaghetti" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=elegant_cow454-1xgcofh">Bodycam Footage of a Chef Buried in Spaghetti</a></b><br><sub>FLUX Video · u/Elegant_Cow454 · ♥ 205</sub><br>Body-camera style footage of a car stuffed with spaghetti and a sauce-splattered chef inside, shared as a Flux result the creator rates near Sora 2 despite some glitches.</td><td width="50%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2115990513052705196"><img src="https://pbs.twimg.com/amplify_video_thumb/2115990230390259712/img/0NjCoiLZTLxonYR3?format=webp&amp;name=small" alt="Four-model lip-sync test: a talking brass bird" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artificialanlys-705196">Four-model lip-sync test: a talking brass bird</a></b><br><sub>Utopai X · @ArtificialAnlys · 🔖 1</sub><br>Artificial Analysis gives four models the same start image and prompt for a dialogue and lip-sync task, in which a woman, a man and a butting-in brass bird banter in a hotel lobby. Utopai X goes first, followed by Seedance 2.5, MiniMax H3 and FLUX 3. This video covers only that one task.</td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/KarolineGeorges/status/2102474373819199747"><img src="https://pbs.twimg.com/amplify_video_thumb/2102474008084054016/img/iVVdpozslTliTxnD?format=webp&amp;name=small" alt="Winged Creatures Rebuilt From Lush Embroidery Textures" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=karolinegeorges-199747">Winged Creatures Rebuilt From Lush Embroidery Textures</a></b><br><sub>FLUX Video · @KarolineGeorges · 🔖 30</sub><br>An owl, other ornate birds and a winged fawn-like head appear against black, their skin and plumage looking stitched from flowers, felt and beads. Earlier clips got these new surfaces through FLUX Video Edit on Runway.</td><td width="50%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
