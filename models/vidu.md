# Vidu

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/vidu.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=vidu)

> Shengshu's model. Q4 Preview builds 3-16 s clips with sound from up to 15 images and 3 reference voices, up to 4K.

| | |
|---|---|
| **Latest** | Q4 Preview |
| **Released** | 2026-10-07 |
| **Status** | Preview |
| **By** | Shengshu Technology |
| **Where to use** | vidu.com / vidu.cn and API |
| **Pricing** | Q4 API $0.045/s (540p), $0.08 (720p/1080p), $0.32 (4K) |
| **Clip length** | 3-16 s |
| **Resolution** | 540p to 4K |
| **Sound** | Dialogue, SFX; up to 3 reference voices |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

The prompt guide is hosted by Alibaba Cloud and is not Q4-specific. Q4 text-to-video appears in the API docs but not on the product page. Open-weight Vidu S3 (2026-12) is a separate real-time avatar and live-editing model; its license excludes the US, EU, UK and South Korea.

## How to prompt Vidu

**Formula**

```text
[Subject] [action] in [scene], [surroundings], [art style or medium].
Camera: [push in / static / aerial], [shot size], [angle]. Motion: [大动态 / 中等动态 / 小动态].
Reference mode: [@reference_image_1] uses [reference_audio_1] to say: "[line]".
```

**Do**

- Build from subject or scene, scene details, surroundings, then art style.
- Set motion size with 大动态, 中等动态 or 小动态 (large, medium, small motion).
- Name camera moves and framing plainly: push in, pull out, static, aerial, close-up, low angle.
- Show direction with size changes: the bus grows while the trees behind it shrink.
- Repeat the key style in different words at the start and end.
- In reference mode, address files by tag: [@reference_image_1], [reference_audio_1].

**Avoid**

- Many or scattered subjects.
- Vague words and flowery narration.
- Director styles on live action; the guide keeps them for anime text-to-video.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Guide formula plus a motion-size word.**

```text
一位老钟表匠在堆满齿轮的小铺里给铜钟上发条，窗外下着雨，暖色写实胶片风格。镜头缓缓推近到他的手指，小动态。
```

**Reference-to-video: people and voice are addressed by tag.**

```text
In a sunlit kitchen, [@reference_image_1] pours tea for [@reference_image_2], then uses [reference_audio_1] to say: "Sit down, it's still hot." Static medium shot, warm film look, small motion.
```

[Official guide ↗](https://help.aliyun.com/zh/model-studio/vidu-video-generation-prompt-guide) · [Vidu ↗](https://www.vidu.com/vidu-q4)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Astronaut walking through fog, fashion-photo style

Leads with a photo style and a two-colour palette, then the subject, then the background mood.

```text
In an ultra-realistic fashion photography style featuring light blue and pale amber tones, an astronaut in a spacesuit walks through the fog. The background consists of enchanting white and golden lights, creating a minimalist still life and an impressive panoramic scene.
```

<sub>[Vidu MCP server](https://github.com/shengshu-ai/vidu-mcp/blob/3dac293c297f82997e28c571194e05f2235585a9/README.md?plain=1#L127) · [MIT](https://github.com/shengshu-ai/vidu-mcp/blob/3dac293c297f82997e28c571194e05f2235585a9/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Night skyline request with explicit settings

Shows how to hand an agent the scene plus explicit settings for duration, aspect ratio and motion strength.

```text
Generate a night cityscape video with the following parameters:
Prompt: Skyscraper lights twinkling under the night sky, with car lights forming streaks on the road
Model: viduq1
Style: general
Duration: 5 seconds
Aspect Ratio: 16:9
Resolution: 1080p
Movement Amplitude: middle
```

<sub>[Vidu MCP server](https://github.com/shengshu-ai/vidu-mcp/blob/3dac293c297f82997e28c571194e05f2235585a9/README.md?plain=1#L132-L139) · [MIT](https://github.com/shengshu-ai/vidu-mcp/blob/3dac293c297f82997e28c571194e05f2235585a9/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (24)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1YgCwBiEad/"><img src="https://i0.hdslb.com/bfs/archive/68e04f2ffb3b5a0f937c6222b8d357603958ee05.jpg@640w.webp" alt="Monochrome goddess myth as darkness swallows a universe" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1ygcwbiead">Monochrome goddess myth as darkness swallows a universe</a></b><br><sub>Vidu · @柔树特效 · 🔖 24k</sub><br>Episode ten of the creator&#x27;s twelve-gods saga, in glowing black and white: a devouring spirit smothers a universe and a fallen deity offers its remains to summon a creator. Storyboarded in Midjourney, animated in Vidu and finished in After Effects.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1Z2g56YELp/"><img src="https://i1.hdslb.com/bfs/archive/5b4cec525b265e0c311bcf377dd5e35bb2cb78ec.jpg@640w.webp" alt="Subway, convertible and waltz: five camera-motion setups" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1z2g56yelp">Subway, convertible and waltz: five camera-motion setups</a></b><br><sub>Vidu · @Vidu-AI · 🔖 4k · <a href="https://www.bilibili.com/video/BV1Z2g56YELp/">prompt ↗</a></sub><br>A Vidu prompt lesson on five ways camera and subject can move, from tracking alongside a running woman to a locked-off view of waltzing dancers smeared by motion blur, with prompts shown on screen.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/TomLikesRobots/status/2109770987319472311"><img src="https://pbs.twimg.com/amplify_video_thumb/2109769808153579520/img/laC2s9IygauX2DRw?format=webp&amp;name=small" alt="Two kids and white critters under giant walkers" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tomlikesrobots-472311">Two kids and white critters under giant walkers</a></b><br><sub>Vidu Q4 · @TomLikesRobots · 🔖 16</sub><br>A first Vidu Q4 test: a boy and a little girl with plump white animals cross a hazy wasteland beneath towering rusted walking machines. The creator asked for jump cuts, mistyped one word in the prompt, and was still impressed by the animation.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1o3VNz4EVd/"><img src="https://i1.hdslb.com/bfs/archive/8473565c68ca50d70cb20a6a63e3e99caa065a9a.jpg@640w.webp" alt="Original anime mystery opens on an observer paradox" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1o3vnz4evd">Original anime mystery opens on an observer paradox</a></b><br><sub>Vidu · @柔树特效 · 🔖 17.5k</sub><br>The first episode of an original anime mystery, moving from questions in a stark white space to a police inquiry, with Chinese and Japanese subtitles. Generated with Vidu.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/genel_ai/status/1972619362738852281"><img src="https://pbs.twimg.com/amplify_video_thumb/1972614091660578816/img/STAIw8AjzYiSgx3n?format=webp&amp;name=small" alt="Painterly girl kneads dough and admires a croissant" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=genel_ai-852281">Painterly girl kneads dough and admires a croissant</a></b><br><sub>Vidu Q2 · @genel_ai · 🔖 566</sub><br>A soft, brush-textured girl kneads bread and lifts a croissant in Vidu Q2&#x27;s Cinematic mode. The creator says it kept the texture and natural movement that they could not get from Wan 2.5, Hailuo or PixVerse.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1syJtzREQb/"><img src="https://i1.hdslb.com/bfs/archive/2d47207e32ef7fe0111aa2d8736fca6734229bd8.jpg@640w.webp" alt="Anime episode ponders observers and endless pi" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1syjtzreqb">Anime episode ponders observers and endless pi</a></b><br><sub>Vidu · @柔树特效 · 🔖 7.1k</sub><br>The first episode, about six and a half minutes, of an original series on an observer paradox. Characters were built as turnaround sheets, fed to Vidu as subjects, cleaned up in After Effects and scored with Suno and DeepSeek.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/genel_ai/status/1971532122059128985"><img src="https://pbs.twimg.com/amplify_video_thumb/1971531685901873152/img/8v2YLTyHzoOTr6AZ?format=webp&amp;name=small" alt="Sketch-style office worker&#x27;s day comes to life" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=genel_ai-128985">Sketch-style office worker&#x27;s day comes to life</a></b><br><sub>Vidu Q2 · @genel_ai · 🔖 440</sub><br>A loose line-art woman sips coffee at her desk, walks by and unwinds in a bath, animated with Vidu Q2&#x27;s Cinematic mode, which the creator says puts keeping the drawing style first.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/seiiiiiiiiiiru/status/2017025846205435954"><img src="https://pbs.twimg.com/amplify_video_thumb/2017020726549811200/img/3ZQynfmbSdbZIdMW?format=webp&amp;name=small" alt="Woodblock-style calligrapher seen from shifting angles" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=seiiiiiiiiiiru-435954">Woodblock-style calligrapher seen from shifting angles</a></b><br><sub>Vidu Q3 · @seiiiiiiiiiiru · 🔖 163</sub><br>An illustrated calligrapher in a kimono is framed from a brush close-up to a high view of the whole scroll. The creator shows that Vidu Q3 can steer camera angles, not only cuts.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1s8L165ETs/"><img src="https://i0.hdslb.com/bfs/archive/a0a7d5427eeeb07e5f8f8aae36a71b6368388ec5.jpg@640w.webp" alt="Dolly zoom, whip pan and crane-out from keyframes" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1s8l165ets">Dolly zoom, whip pan and crane-out from keyframes</a></b><br><sub>Vidu · @Vidu-AI · 🔖 1.1k</sub><br>Three classic moves demonstrated with first and last frames in Vidu: a space-warping dolly zoom, a whip pan that joins two places and a crane pull-back that leaves a figure behind. Scenes include a candy-pink motel and white sea cliffs.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV14SjR6LEXq/"><img src="https://i1.hdslb.com/bfs/archive/c5553eeff14a373143baa18df584d8cbf93f0f05.jpg@640w.webp" alt="Noir, neon, teal-orange and vintage color recipes" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv14sjr6lexq">Noir, neon, teal-orange and vintage color recipes</a></b><br><sub>Vidu · @Vidu-AI · 🔖 972</sub><br>A Vidu mini-guide to four film looks (black-and-white noir, magenta-cyan neon, teal and orange, warm vintage), pairing sample shots with keyword lists.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1PHpX6EEy6/"><img src="https://i2.hdslb.com/bfs/archive/eb647779447fd9fb349da507c9342b997a19549d.jpg@640w.webp" alt="Cartoon pig and sheep build a borrowed-money empire" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1phpx6eey6">Cartoon pig and sheep build a borrowed-money empire</a></b><br><sub>Vidu Q4 · @叫我聪明羊羊 · 🔖 300</sub><br>A comic allegory where a sheep and a pig turn a single gold coin into a city of property bought on debt, until the boom empties out. The three-minute cartoon was made with Vidu Q4 Preview.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1aR2FBBEgJ/"><img src="https://i2.hdslb.com/bfs/archive/1b7214f9351286c59e601407934a7b5458cb87c8.jpg@640w.webp" alt="Office romance anime adapted from the creator&#x27;s novel" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1ar2fbbegj">Office romance anime adapted from the creator&#x27;s novel</a></b><br><sub>Seedance · @梦核小白 · 🔖 3.4k</sub><br>The creator&#x27;s own novel as an anime drama, built over 30 days with keyframes from CSP and Jimeng, animation from Jimeng 3.0, Sora 2 and Vidu Q2, sets in UE5 and MiniMax voices.</td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ryo05m/status/2018293345072849188"><img src="https://pbs.twimg.com/amplify_video_thumb/2018293275103580161/img/dt3MrnPMDb1dObwQ?format=webp&amp;name=small" alt="White-haired girl free-runs across a pastel clock city" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ryo05m-849188">White-haired girl free-runs across a pastel clock city</a></b><br><sub>Vidu Q3 · @ryo05m · 🔖 496</sub><br>A hoodie-wearing anime girl sprints over rooftops, sails along a rainbow past a clock tower and darts down a patchwork alley. The creator&#x27;s Vidu Q3 parkour test kept the art style intact, with dialogue and sound effects.</td><td width="50%" valign="top"><a href="https://x.com/moriguvi08/status/2056125097141027213"><img src="https://pbs.twimg.com/amplify_video_thumb/2056125004820238336/img/0hP97qJTkbkqCz1K?format=webp&amp;name=small" alt="Anime swordswoman cuts loose in a monster cavern" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=moriguvi08-027213">Anime swordswoman cuts loose in a monster cavern</a></b><br><sub>Vidu Q3 · @moriguvi08 · 🔖 111</sub><br>A pale-haired girl with a katana crouches among many-eyed creatures in a blue crystal cave before unleashing her attack. An original-song visual made with Vidu Q3.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/madpencil_/status/2017673375586652395"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2017673317856251904/pu/img/GRg4fvvcTVpW1bTn?format=webp&amp;name=small" alt="Painterly Elf Battles Through Fire Rings and Pink Sky" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=madpencil_-652395">Painterly Elf Battles Through Fire Rings and Pink Sky</a></b><br><sub>Vidu Q3 · @madpencil_ · 🔖 94</sub><br>A painterly anime action reel: an elf girl wreathed in rings of fire, then blade clashes against a pink sky. Made image-to-video with Vidu Q3; the creator credits image-editing models for keeping characters consistent.</td><td width="50%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1ifsR6mE7i/"><img src="https://i2.hdslb.com/bfs/archive/13b600dc6cb4dd1593ee976e27a54e1c0df346d3.jpg@640w.webp" alt="A woolly sheep explains the seven deadly sins" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1ifsr6me7i">A woolly sheep explains the seven deadly sins</a></b><br><sub>Vidu Q4 · @叫我聪明羊羊 · 🔖 1.5k</sub><br>A woolly sheep mascot unpacks the seven deadly sins through infographic cards, cosy room skits and big fantasy title reveals. Made with Vidu Q4.</td><td width="50%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV13pbfzCEix/"><img src="https://i2.hdslb.com/bfs/archive/bae0c672daba749f6831b35de6cf4d7bd9546b43.jpg@640w.webp" alt="Monochrome god war ends in eternal night" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv13pbfzceix">Monochrome god war ends in eternal night</a></b><br><sub>Vidu · @柔树特效 · 🔖 13.4k</sub><br>Episode three of the twelve-gods saga: the endless war between a good and a dark god ends with darkness winning and a universe renamed Eternal Night. Midjourney storyboards, retouched in Photoshop and After Effects, then animated in Vidu.</td><td width="50%" valign="top"><a href="https://x.com/musicTube135/status/2061100349155635351"><img src="https://pbs.twimg.com/amplify_video_thumb/2061079893010702336/img/ZkQFuol0E1ul2yBL?format=webp&amp;name=small" alt="White-and-Crimson Anime MV of Eyes and Shards" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=musictube135-635351">White-and-Crimson Anime MV of Eyes and Shards</a></b><br><sub>Vidu · @musicTube135 · 🔖 96</sub><br>A 50-second music video in white, black and red, jumping between a white bloom with a crimson core, a slit-pupil eye and a girl scattering into shards. The creator made it using only Vidu&#x27;s storyboard grid.</td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/seiiiiiiiiiiru/status/2018796066490233174"><img src="https://pbs.twimg.com/amplify_video_thumb/2018794633523073024/img/LPD2uPiBa5S1XoOM?format=webp&amp;name=small" alt="Psychedelic Illustrations Morphing in an Endless Loop" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=seiiiiiiiiiiru-233174">Psychedelic Illustrations Morphing in an Endless Loop</a></b><br><sub>Vidu Q3 · @seiiiiiiiiiiru · 🔖 34</sub><br>Dense illustrated dreamscapes, from a checkered tunnel to a white serpent-like dragon roaring in a swirling sky, melt into one another and loop back around. The creator chained Vidu Q3 clips by choosing each end frame.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1Dit36sETc/"><img src="https://i0.hdslb.com/bfs/archive/a5de272b5a60d498dcb695f4042111acb1bb218b.jpg@640w.webp" alt="Traditional Chinese color pairings shot as cinematic scenes" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1dit36setc">Traditional Chinese color pairings shot as cinematic scenes</a></b><br><sub>Vidu · @Vidu-AI · 🔖 1.7k · <a href="https://www.bilibili.com/video/BV1Dit36sETc/">prompt ↗</a></sub><br>Nine classic Chinese color combinations, such as snow white with cinnabar, each become a Vidu scene: palace walls in falling snow, lotus leaves seen from below, desert caravans and a blue night city, with prompts on screen.</td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/nbykos/status/2015904328234770440"><img src="https://pbs.twimg.com/media/G_mZ7saaoAAJv9E?format=webp&amp;name=small" alt="Twin-tailed anime girl in a 2.5D night office" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nbykos-770440">Twin-tailed anime girl in a 2.5D night office</a></b><br><sub>Vidu · @nbykos · 🔖 8.4k</sub><br>A white-haired, twin-tailed anime girl lounges, sits and types in a dim office full of old computers, a flat-drawn character against a deeper room. The creator designed her with niji 7 and Nano Banana Pro, made the shots with Vidu&#x27;s reference generation and took the music from Suno.</td><td width="50%" valign="top"><a href="https://x.com/Korgamiai/status/2130327419005411729"><img src="https://pbs.twimg.com/amplify_video_thumb/2130326120276938752/img/LGhi2mW-Yruyavo9?format=webp&amp;name=small" alt="Silver-Haired Anime Gunslinger Takes Aim" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=korgamiai-411729">Silver-Haired Anime Gunslinger Takes Aim</a></b><br><sub>Vidu Q4 · @Korgamiai · 🔖 9 · <a href="https://x.com/Korgamiai/status/2130327519735795845">prompt ↗</a></sub><br>A tight shot of a silver-haired character with a skull mask levelling a pistol and firing at the end, used to compare Vidu Q4 Preview at 2K and 720p. The prompt is in a pinned comment; the creator&#x27;s complaint that the gun failed to fire applies to the post&#x27;s other take.</td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/aiehon_aya/status/2018208718467613117"><img src="https://pbs.twimg.com/amplify_video_thumb/2018207031115792384/img/fmqN6TztBlZ5c_V1?format=webp&amp;name=small" alt="Schoolgirls duel with chopsticks over one drumstick" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=aiehon_aya-613117">Schoolgirls duel with chopsticks over one drumstick</a></b><br><sub>Vidu Q3 · @aiehon_aya · 🔖 1.2k</sub><br>Two anime schoolgirls cross chopsticks in a shower of sparks, then stare down the single drumstick left on the plate. The creator made the 16-second multi-cut gag with Vidu Q3, sound effects included, for about 289 yen in under five minutes.</td><td width="50%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV12Qnm6vEHi/"><img src="https://i2.hdslb.com/bfs/archive/c7b4779a98fc561ec03bfc3b22570e9e752a08fb.jpg@640w.webp" alt="Editing light, shadow, fog, wind and rain into shots" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv12qnm6vehi">Editing light, shadow, fog, wind and rain into shots</a></b><br><sub>Vidu Q4 · @Vidu-AI · 🔖 1.6k · <a href="https://www.bilibili.com/video/BV12Qnm6vEHi/">prompt ↗</a></sub><br>Five before-and-after edits in Vidu Q4, each adding one atmosphere element to an existing shot: evening sun on a balcony, long shadows on a palace wall, fog around a ship, wind across a meadow and rain on a window. The edit instructions appear on screen.</td><td width="50%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
