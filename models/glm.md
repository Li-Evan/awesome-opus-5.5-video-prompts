# GLM

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/glm.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=glm)

> Z.ai says it writes code to make and edit videos, build games and model in 3D. It reads images and video, but can think for a very long time before answering.

| | |
|---|---|
| **Latest** | 5.4 |
| **Released** | 2026-11-23 |
| **Status** | Available |
| **By** | Z.ai (Zhipu) |
| **Where to use** | Z.ai API glm-5.4 and GLM Coding Plan; no 5.4 weights yet |
| **Pricing** | $1.40 in / $4.40 out per 1M; Coding Plan from $18 a month |

## How to prompt GLM

**Formula**

```text
Goal: [the video and its job]
Context: [audience, where it plays, assets or existing code]
Constraints: [length] s, [size], [fps] fps, [SVG / Three.js / Remotion], exact text "[...]", [colours]
Plan first, then build.
Beats:
0-[a] s: [...]
[a]-[end] s: [...]
Done when: one command renders the MP4, all text is fully on screen, and [your own check].
```

**Do**

- Give goal, context, constraints and a "done when" line (Z.ai's coding-agent guide).
- For multi-scene work, have it write a shot plan before any code.
- Z.ai recommends temperature 1, top_p 0.95 and reasoning_effort max.
- Attach reference images or video; it reads both.
- Keep lasting rules such as size, fps and style in a project file instead of repeating them.

**Avoid**

- Expecting a quick reply on a hard scene; it can loop in very long thinking.
- Trying to turn thinking off; GLM-5.4 only runs with it on.
- A one-line ask for a multi-scene animation (general practice).

### Syntax examples

Written for this list to show the syntax; results will vary.

**Follows Z.ai's goal, context, constraints and done-when shape, with a planning step.**

```text
Goal: a 30 s explainer on why bridges have expansion joints.
Context: loops on a screen at a city open day, no sound.
Constraints: 1920x1080, 30 fps, SVG animation in one HTML file, labels readable from 3 m.
Plan first, then build.
Beats:
0-8 s: a steel bridge on a cold morning; a gap shows at the joint.
8-20 s: the sun climbs; the deck grows longer and the gap almost closes.
20-26 s: a second bridge with no joint; its deck buckles.
26-30 s: the two side by side.
Text: "Heat makes steel longer" / "The gap gives it room"
Done when: every label stays up at least 3 s and the loop restarts without a jump.
```

[Official guide ↗](https://docs.z.ai/devpack/resources/best-practice) · [GLM ↗](https://docs.z.ai/guides/llm/glm-5.4)

## Community cases (21)

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1AoUpzVEG6/"><img src="https://i1.hdslb.com/bfs/archive/9341f526994bed7f3064b6db1cf4718d4b9c6858.jpg@640w.webp" alt="Bold kinetic-type reel as a designer&#x27;s résumé" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1aoupzveg6">Bold kinetic-type reel as a designer&#x27;s résumé</a></b><br><sub>GLM 5.4 · @喵呜你个喵喵丶 · ♥ 2 · <a href="https://www.bilibili.com/video/BV1AoUpzVEG6/">prompt ↗</a></sub><br>A 15-second motion graphics piece with a ring of text circling a giant word on saturated color fields. GLM-5.4 made it from an open showreel brief that the post shares in full.</td><td width="50%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1uHUHzEEb4/"><img src="https://i2.hdslb.com/bfs/archive/2ba382768f2a80bcbb61eb7b1090963ab63a86f4.jpg@640w.webp" alt="Qingming scroll painting rebuilt as 3D Blender scenes" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1uhuhzeeb4">Qingming scroll painting rebuilt as 3D Blender scenes</a></b><br><sub>GLM 5.4 · @Doubt-Fact · 🔖 2</sub><br>The Song-dynasty scroll starts as a faded painting and turns into a 3D town with an arched bridge, boats, a city gate and busy streets. GLM-5.4 in ZCode modeled, rendered and edited it with Blender, taking about two hours and some 48 million tokens.</td><td width="50%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1wQ1azoENf/"><img src="https://i1.hdslb.com/bfs/archive/dc4d578487faad488166e5ef1fd6da1b0b11af65.jpg@640w.webp" alt="Tile logo morphs through lyrics in fan MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1wq1azoenf">Tile logo morphs through lyrics in fan MV</a></b><br><sub>GLM 5.4 · @v拉斐尔v · 🔖 31</sub><br>An unofficial video for Mili&#x27;s world.execute(me) where the Z.ai logo, cut into 572 tiles, rearranges line by line into dots, waves, hearts and animals inside the agent&#x27;s own workspace. GLM-5.4 drew every frame with skia-python and mixed it with ffmpeg in nearly six hours.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1UUyRzPEaT/"><img src="https://i2.hdslb.com/bfs/archive/e7730d95bd14b648078d5bc5a70651b24a6d0919.jpg@640w.webp" alt="P(doom) concept music video in kinetic type" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1uuyrzpeat">P(doom) concept music video in kinetic type</a></b><br><sub>GLM 5.4 · @酷睿-i5 · 🔖 38</sub><br>A code-rendered music video about AGI, moving from a smiling face to big type about neural network passes and a huge red P(doom) readout. GLM-5.4 made it in a single conversation from a reference video, running for about eight hours.</td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/superalesha/status/2124930242972156027"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2124930130640318464/pu/img/tGfZLOCkmcBQ9uRd?format=webp&amp;name=small" alt="Crystal caustics and a mirror-decoded candlelit drawing" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=superalesha-156027">Crystal caustics and a mirror-decoded candlelit drawing</a></b><br><sub>GLM 5.4 · @superalesha · 🔖 35</sub><br>One scene splits lamplight through a calcite crystal beside cracked ice; in the other, a mirrored cylinder turns a smeared candlelit drawing into a clear picture. GLM-5.4 wrote both as library-free WebGL2 pages in OpenCode.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ivanfioravanti-691814">Voxel Reaper rides a pumpkin beast through a graveyard</a></b><br><sub>GLM 5.4 · @ivanfioravanti · 🔖 17 · <a href="https://x.com/ivanfioravanti/status/2124793951546691814">prompt ↗</a></sub><br>A moonlit voxel cemetery where Death circles on a giant living pumpkin. GLM 5.4 rigged the animation and fixed bugs from its own screenshots, then built the soundscape with Web Audio when asked.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Smartpigai/status/2127050182949011562"><img src="https://pbs.twimg.com/amplify_video_thumb/2127049813757952000/img/y-VdS2IhiFr-t5oV?format=webp&amp;name=small" alt="A steam train circles a papercraft valley" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=smartpigai-011562">A steam train circles a papercraft valley</a></b><br><sub>GLM 5.4 · @Smartpigai · 🔖 3</sub><br>A red steam train loops a layered cardboard valley of pines, river and village, filmed like a tilt-shift miniature. GLM-5.4 made it with the open-source Papercraft skill, which is linked in the replies.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ivanfioravanti-916153">A 3D pop-up book tours Japan</a></b><br><sub>GLM 5.4 · @ivanfioravanti · 🔖 11</sub><br>Each spread of an interactive book on a wooden table unfolds a new paper landmark, from a Tokyo skyline to Mount Fuji and snowy hills, with fact cards along the way. GLM 5.4 built it at max reasoning effort.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=itsmeajaykv-477050">Three.js lighthouse and cottage with switchable lighting</a></b><br><sub>GLM 5.4 · @ItsmeAjayKV · 🔖 3</sub><br>A lighthouse with a small house beside it can be viewed under several lighting setups and as a wireframe. The creator says GLM 5.4 built it in one shot, all in code, using no tool calls or outside assets.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=niklaslenz_ai-071003">Neon cyberpunk harbor built from digits and ASCII</a></b><br><sub>GLM 5.4 · @niklaslenz_ai · ♥ 18</sub><br>A digit-built moon hangs over neon cranes and a sweeping lighthouse, all mirrored in dark water. GLM-5.4 made it from one prompt in 2 hours 40 minutes with no manual fixes.</td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/louszbd/status/2124763783805694457"><img src="https://pbs.twimg.com/amplify_video_thumb/2124763337292746752/img/tqEBYrrlPZhyaXdd?format=webp&amp;name=small" alt="Toy-brick island quest with a launch pad finale" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=louszbd-694457">Toy-brick island quest with a launch pad finale</a></b><br><sub>GLM 5.4 · @louszbd · 🔖 115</sub><br>In Brickwild, a small figure gathers golden bricks across a toy island with houses and a lighthouse before heading to a launch pad, coded with GLM-5.4 on its first day.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV15Vykz6EHC/"><img src="https://i2.hdslb.com/bfs/archive/01d815afdc59efd6b3ae11e3b692fa5560b2d1a1.jpg@640w.webp" alt="Code-built 3D pelican cycling along a sunset coast" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv15vykz6ehc">Code-built 3D pelican cycling along a sunset coast</a></b><br><sub>GLM 5.4 · @星柳阴光 · 🔖 46</sub><br>A 3D take on the pelican-on-a-bicycle test, with close-ups of the loaded basket and the bike before a sunset ride beside the sea. GLM-5.4 worked on it in pure code for ten and a half hours.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1G31dzGEew/"><img src="https://i2.hdslb.com/bfs/archive/443ee02506e3d70802a386ad8ad8e588b895c007.jpg@640w.webp" alt="Realistic 3D pelican cycling on a seaside boardwalk" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1g31dzgeew">Realistic 3D pelican cycling on a seaside boardwalk</a></b><br><sub>GLM 5.4 · @幕彦 · 🔖 9 · <a href="https://www.bilibili.com/video/BV1G31dzGEew/">prompt ↗</a></sub><br>A pelican pedals a dark green bike with a basket along a seaside boardwalk, shown from several angles in soft light. GLM-5.4 wrote it as an HTML5 page in 28 minutes, following what the creator took to be a quiet model update.</td><td width="50%" valign="top"><a href="https://x.com/atomtanstudio/status/2124846366862327960"><img src="https://pbs.twimg.com/amplify_video_thumb/2124845921376800768/img/vrHbLy6zecSytLIv?format=webp&amp;name=small" alt="A top-hatted T-Rex pedals a penny-farthing through London" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=atomtanstudio-327960">A top-hatted T-Rex pedals a penny-farthing through London</a></b><br><sub>GLM 5.4 · @atomtanstudio · ♥ 4</sub><br>A green dinosaur in a top hat pedals past lamplit shopfronts under a full moon. GLM-5.4 wrote the SVG animation and fixed its misplaced handlebars after studying a video of the creator&#x27;s earlier output frame by frame.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1ea1vzzezi">Stick-figure 2D action game drawn entirely in code</a></b><br><sub>GLM 5.4 · @Oo觞寒oO · 🔖 4</sub><br>Stick figures fight with assorted weapons across night-time side-scrolling stages, complete with menus and health bars. GLM-5.4 in ZCode handled planning, code and art with no image files, working for a full day in Godot.</td><td width="50%"></td>
</tr>
</table>

### 🪞 AI on Itself

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV15TySzoE47/"><img src="https://i0.hdslb.com/bfs/archive/5851d6e98488ef53a6ce30e4176cae9140e0d02b.jpg@640w.webp" alt="A model imagines the sun it never saw" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv15tyszoe47">A model imagines the sun it never saw</a></b><br><sub>GLM 5.4 · @随大飞 · 🔖 9</sub><br>In a first-person monologue, a model that knows sunlight only from text builds a sun out of darkness through particle words, lens flares and a sunrise. GLM-5.4 wrote about 3,000 lines for the shaders, a sample-free synth score, typography and system text-to-speech narration.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mikeluan123-980521">A Z mascot sings its story in collage</a></b><br><sub>GLM 5.4 · @mikeluan123 · 🔖 74</sub><br>A small Z-shaped mascot reads through papers, stands atop the globe and sings in first person as lyrics type along the bottom, all in textured collage. GLM-5.4 painted it with HTML Canvas and wrote the song, which was produced with Suno.</td>
</tr>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1pk1nzfegk">River lanterns for debts a model never had</a></b><br><sub>GLM 5.4 · @随大飞</sub><br>A model that has read countless writings about owing someone, yet never owed anyone itself, asks the viewer whom they owe through falling characters, a message to Mom typed then erased and over 7,000 river lanterns. GLM-5.4 handled visuals, synth score and narration in 3,073 lines of code.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1B4yXz6EUE/"><img src="https://i1.hdslb.com/bfs/archive/efa107383894b65b2da9183df2f95d31b3851674.jpg@640w.webp" alt="GLM introduces itself and reveals its own code" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1b4yxz6eue">GLM introduces itself and reveals its own code</a></b><br><sub>GLM 5.4 · @幕彦 · 🔖 11 · <a href="https://www.bilibili.com/video/BV1B4yXz6EUE/">prompt ↗</a></sub><br>GLM-5.4 presents itself with large type, agent diagrams and a code editor with a timeline that shows how the video was put together. The run took about two hours at high thinking effort.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/fenderespn4/status/2124916359822000444"><img src="https://pbs.twimg.com/amplify_video_thumb/2124915770484461568/img/tQdKlVfWLj_rWgZ1?format=webp&amp;name=small" alt="GLM Codes Its Own Mascot Music Video" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=fenderespn4-000444">GLM Codes Its Own Mascot Music Video</a></b><br><sub>GLM 5.4 · @fenderespn4 · 🔖 6</sub><br>A vertical flat-graphics music video of a little over two minutes follows a Z-shaped mascot from a campfire to temple columns and a night sky. Asked in a single sentence, GLM 5.4 spent more than four hours coding it in HTML canvas, set to a Suno song.</td><td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1bhCPzSEFF/"><img src="https://i1.hdslb.com/bfs/archive/c4263f3ae9c0023bfc2c1cdec459e23801f3242a.jpg@640w.webp" alt="One particle swarm morphs through a thinking journey" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bili-bv1bhcpzseff">One particle swarm morphs through a thinking journey</a></b><br><sub>GLM 5.4 · @我是个BUG · 🔖 1</sub><br>A 68-second unbroken film in which one particle swarm moves from a late-night question through chapters on understanding, reasoning, creating and acting. GLM-5.4 coded the canvas visuals and Web Audio score in about four hours for roughly $14.5, and the creator calls it an unofficial study.</td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
