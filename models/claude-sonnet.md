# Claude Sonnet

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/claude-sonnet.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-sonnet)

> Half the price of Opus 5.6 and the default model on Claude's free plan. A good fit for explainers, simple animations and quick changes to existing video code.

| | |
|---|---|
| **Latest** | 5.6 |
| **Released** | 2026-12-21 |
| **Status** | Available |
| **By** | Anthropic |
| **Where to use** | All claude.ai plans including Free, Claude Code, API claude-sonnet-5-6, AWS, Google Cloud, Microsoft Foundry |
| **Pricing** | API $2 in / $10 out per 1M tokens |

## How to prompt Claude Sonnet

**Formula**

```text
<task>[Make / Change] a [length] s, [size], [fps] fps animation in [Remotion / HTML + SVG / Three.js].</task>
<scene>[subject, layout, colours, fonts]</scene>
<timeline>
0-[a] s: [...]
[a]-[end] s: [...]
</timeline>
<text>"[exact on-screen text]"</text>
<scope>Change only what is listed. If something is left open, pick the sensible option and say what you chose. Finish the whole task.</scope>
<check>Render stills at the start, middle and end; fix anything cut off.</check>
```

**Do**

- Start at medium; try low for simple animations. Anthropic says low often still beats Sonnet 5.5 and costs less than medium.
- Try max last: thinking counts toward max_tokens, so a long scene script can come back empty.
- Write size, length, fps, fonts and file names exactly; it follows format rules very closely.
- For web-page animations, ask it to publish first and then check briefly; edits arrived about 40-50% sooner in Anthropic's tests, though 1 in 10 needed a second publish.
- Change one thing per turn, give absolute values and say what stays the same (general practice).

**Avoid**

- Running every render job at max effort.
- Editing without saying what must stay; extra changes creep in.
- Trying to switch thinking off; Sonnet 5.6 cannot.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Short and concrete: one look, one drawn object, three lines of text copied exactly.**

```text
<task>8 s vertical video (1080x1920, 30 fps) in Remotion: a cafe's new opening hours.</task>
<scene>Deep green background, cream type, one line-art coffee cup.</scene>
<timeline>
0-2 s: the cup draws itself in one stroke.
2-6 s: three lines of text slide up, one at a time.
6-8 s: the steam curls into a small smile; hold.
</timeline>
<text>"Now open 7 a.m." / "Monday to Saturday" / "Corner of Pine and 3rd"</text>
```

**An edit request with exact numbers, a clear boundary and one frame to verify.**

```text
Change only scene 2: the bars grow from 0 to their values over 0.8 s, starting 0.1 s apart, and the tallest bar turns #E4572E. Keep all other timing and text. Then render the frame at 6.0 s so I can check it.
```

[Official guide ↗](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6) · [Claude Sonnet ↗](https://www.anthropic.com/claude/sonnet)

## Community cases (20)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/Jimosax/status/2129306111300063736"><img src="https://pbs.twimg.com/amplify_video_thumb/2129304007848210433/img/uWuzfagMdqW-W0R2?format=webp&amp;name=small" alt="Girl with a lantern meets a giant fox" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jimosax-063736">Girl with a lantern meets a giant fox</a></b><br><sub>Claude Sonnet 5.6 · @Jimosax · 🔖 97</sub><br>In vertical storybook scenes, a red-hooded child with a lantern wades past a mossy animal-shaped mound and meets a huge fox that lowers its head to her under the moon. Sonnet 5.6 made it purely in code in 46 minutes, without Blender or game engines.</td><td width="33%" valign="top"><a href="https://x.com/Jimosax/status/2126166494736429420"><img src="https://pbs.twimg.com/amplify_video_thumb/2126163086621163520/img/9Bw6ut0WSc1BUR1l?format=webp&amp;name=small" alt="Koi Climbs the Waterfall and Becomes a Dragon" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jimosax-429420">Koi Climbs the Waterfall and Becomes a Dragon</a></b><br><sub>Claude Sonnet · @Jimosax · 🔖 912</sub><br>The carp-to-dragon legend in painterly layers: a koi drifts through deep blue water, climbs a waterfall toward a red sun and turns into a dragon. Claude Sonnet produced it in one shot from code, with the creator&#x27;s upcoming skill.</td><td width="33%" valign="top"><a href="https://x.com/RezAIT00/status/2127825391544930518"><img src="https://pbs.twimg.com/amplify_video_thumb/2127823813031477248/img/oF8fY-oTcFHKofZb?format=webp&amp;name=small" alt="Lonely tall ship through calm, fog and night" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rezait00-930518">Lonely tall ship through calm, fog and night</a></b><br><sub>Claude Sonnet 5.6 · @RezAIT00 · 🔖 23</sub><br>A tall ship sails open blue water, slips into thick fog and glows with lamps after dark. Claude Sonnet 5.6 (next) built every image and sound from code, with no photos, ready-made models or recordings.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-335466">Silhouette cowboy gallops into a crimson sunset</a></b><br><sub>Claude Sonnet 5.6 · @imjustnewatai · 🔖 6</sub><br>A cowboy silhouette gallops past telegraph poles and across mirror-like shallows as the sky deepens from gold to crimson. The creator says Claude Sonnet 5.6 animated the 90-second ride from a simple request.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/RezAIT00/status/2126412815162364102"><img src="https://pbs.twimg.com/amplify_video_thumb/2126412740843417600/img/76icaesgCMv90mJ3?format=webp&amp;name=small" alt="Rainbow fighter paints color into a grayscale brawl" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rezait00-364102">Rainbow fighter paints color into a grayscale brawl</a></b><br><sub>Claude Sonnet 5.6 · @RezAIT00 · 🔖 140</sub><br>A 50-second 3D fight where a rainbow-trailing character clashes with a monochrome opponent, splashing color over a grey city. Claude Sonnet 5.6 (next) produced every frame and sound in code, without imported assets, media generators or subagents.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=exitcode0dev-130335">Phoenix battles a many-headed hydra, all in code</a></b><br><sub>Claude Sonnet 5.6 · @exitcode0dev · 🔖 19</sub><br>A 90-second duel pits a firebird against a hydra that neither can finish off, with a cycling pelican hidden as an easter egg. Claude Sonnet 5.6 wrote about 12,000 lines from one prompt in under two hours; after it hit a usage limit, a different model polished a few shots.</td><td width="33%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Jimosax/status/2127763502379200749"><img src="https://pbs.twimg.com/amplify_video_thumb/2127763413787119616/img/4cHwARM7Bxdqylbt?format=webp&amp;name=small" alt="Code-Only Motion Reel of Tiles, Particles and Characters" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jimosax-200749">Code-Only Motion Reel of Tiles, Particles and Characters</a></b><br><sub>Claude Sonnet 5.5 · @Jimosax · 🔖 793</sub><br>A 15-second reel that jumps from geometric tile patterns to a glowing particle sphere and a round red character. Claude Sonnet 5.5 produced it all in code with the Make The Film skill.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ai_masaou-697600">Four Models Build Identical Demos Side by Side</a></b><br><sub>Claude Opus 5.6 · @AI_masaou · 🔖 11</sub><br>A two-minute split screen running the same prompts through Sonnet 5.6, Opus 5.6, Opus 5.5 and GPT-6.3 Astra: a pre-dawn highway animation, a 3D fighting game, an MMORPG website, a sushi counter and more. The poster rates Opus 5.6 the clear winner.</td><td width="33%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/exitcode0dev/status/2129798514855260301"><img src="https://pbs.twimg.com/amplify_video_thumb/2129751715817893888/img/-alz90gcxrsi-qlt?format=webp&amp;name=small" alt="One unbroken zoom from silicon atom to orbit" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=exitcode0dev-260301">One unbroken zoom from silicon atom to orbit</a></b><br><sub>Claude Sonnet 5.6 · @exitcode0dev · 🔖 19</sub><br>A single 58-second shot pulls back from chip circuitry to a laptop on a desk, a city and finally Earth, with a scale readout throughout. Claude Sonnet 5.6 wrote all visuals and sound as code, rendered on the creator&#x27;s laptop GPU.</td><td width="33%" valign="top"><a href="https://x.com/claudeai/status/2135145206483726410"><img src="https://pbs.twimg.com/amplify_video_thumb/2135139925351698433/img/Xya_P7YTapccgc2V?format=webp&amp;name=small" alt="A 3D course that flies inside an animal cell" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=claudeai-726410">A 3D course that flies inside an animal cell</a></b><br><sub>Claude Sonnet 5.6 · @claudeai · 🔖 60</sub><br>The camera moves from a whole cell into its membrane and nuclear envelope, with a chapter title on each stop, then pulls back to show many cells together. Anthropic says @kevin_t_ngo built this 3D course with Sonnet 5.6.</td><td width="33%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/babaohuang/status/2132660321609449526"><img src="https://pbs.twimg.com/amplify_video_thumb/2132642648079192065/img/24v6EYCjK7xOCsuj?format=webp&amp;name=small" alt="Old Summer Palace rebuilt, then burned, in code" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=babaohuang-449526">Old Summer Palace rebuilt, then burned, in code</a></b><br><sub>Claude Sonnet 5.6 · @babaohuang · 🔖 157</sub><br>A nine-and-a-half-minute captioned documentary flies over a 3D reconstruction of the Yuanmingyuan, from its maze and lakes to the fire that destroyed it. The creator says an early-access Sonnet 5.6 made it over two nights.</td><td width="33%" valign="top"><a href="https://x.com/RezAIT00/status/2128470679649489017"><img src="https://pbs.twimg.com/amplify_video_thumb/2128470620945960960/img/ghTHcYImcSmRhywz?format=webp&amp;name=small" alt="Army ants form a living bridge and nest" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rezait00-489017">Army ants form a living bridge and nest</a></b><br><sub>Claude Sonnet 5.6 · @RezAIT00 · 🔖 47</sub><br>A macro-style nature film follows swarming ants across the forest floor, builds toward their living bridge and shows a cut-away nest full of white brood. Claude Sonnet 5.6 (next) made the whole square video in code.</td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/ClaudeCode/comments/1ypcl2q/no_threejs_no_game_engine_no_blender_no_reference/"><img src="https://external-preview.redd.it/YXZlamRqbHo3cDhpMbaxAxHiB4vZKQvHc8BvAGLSpX37T6lQLBt72k9orfsg.png?format=pjpg&amp;auto=webp&amp;s=2eeb44d41b8945c2f3a1c370944d9aec4539b6a7" alt="Night train dining car in raw C++ and OpenGL" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=noname847-1ypcl2q">Night train dining car in raw C++ and OpenGL</a></b><br><sub>Claude Sonnet 5.5 · u/NoName847 · ♥ 505</sub><br>The camera drifts through a lamp-lit dining car with green velvet booths, a stained-glass door and snow beyond the windows. Sonnet 5.5 built it in about 40 minutes with C++ and OpenGL, with no game engine, Blender or reference images, though the creator suspects a newer unreleased version handled it; the prompt is linked.</td><td width="33%" valign="top"><a href="https://x.com/camperaigg/status/2130668035719508099"><img src="https://pbs.twimg.com/amplify_video_thumb/2130658502775545856/img/Wt-TAUewKuVIV39W?format=webp&amp;name=small" alt="Giant Turtle Carries Whole Biomes Toward a Black Hole" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=camperaigg-508099">Giant Turtle Carries Whole Biomes Toward a Black Hole</a></b><br><sub>Claude Sonnet 5.6 · @camperaigg · 🔖 2k</sub><br>One looping shot crosses the biomes on a colossal turtle&#x27;s back and dives into a black hole. The creator says their Sonnet 5.5 session was actually served by the then-unreleased Sonnet 5.6; prompt and three.js code are in the replies.</td><td width="33%" valign="top"><a href="https://x.com/camperaigg/status/2130214798994370811"><img src="https://pbs.twimg.com/amplify_video_thumb/2130189501918334976/img/tWvd2yRQhnRjFJmu?format=webp&amp;name=small" alt="Tornado Sweeps a Golden Farm Road and Leaves Wreckage" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=camperaigg-370811">Tornado Sweeps a Golden Farm Road and Leaves Wreckage</a></b><br><sub>Claude Sonnet 5.6 · @camperaigg · 🔖 979</sub><br>A twister bears down on a farmhouse among golden fields, the sky turns rust-dark, then snapped poles and puddles line the road. The creator says their 5.5 session was served by the then-unreleased Claude Sonnet 5.6, and posted the prompt and three.js code in replies.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/SnooptyX/status/2134376317298810890"><img src="https://pbs.twimg.com/amplify_video_thumb/2134376198243504128/img/0dtyJ31dUmgmdiZB?format=webp&amp;name=small" alt="Floating-island sakura city built entirely in Blender" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=snooptyx-810890">Floating-island sakura city built entirely in Blender</a></b><br><sub>Claude Sonnet 5.6 · @SnooptyX · 🔖 94</sub><br>A flight over a Japanese-style city of red bridges, cherry blossoms, floating islands and a snowy peak dips to a tea setting by the water. The creator says an early-access Sonnet 5.6 built it in Blender, with the sound also written as code.</td><td width="33%" valign="top"><a href="https://x.com/EnvolDev/status/2135148353919050235"><img src="https://pbs.twimg.com/amplify_video_thumb/2135148242258341888/img/WL9SmGqKIJfR_18H?format=webp&amp;name=small" alt="Four Models Render a Surfer in Emerald Waves" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=envoldev-050235">Four Models Render a Surfer in Emerald Waves</a></b><br><sub>Claude Opus 5.6 · @EnvolDev · 🔖 55</sub><br>A four-panel, code-only test of one surfing-wave prompt, one attempt per model at extra-high effort: Opus 5.6 cost $14.99 over about 3h06m, Sonnet 5.6 $13.37 (2h55m), GPT-6.3 Astra $6.73 (54m) and Fable 5.2 $74.26 (2h08m). The poster still ranks Astra first.</td><td width="33%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/vib3coded/status/2117367865632227543"><img src="https://pbs.twimg.com/amplify_video_thumb/2117367762284683264/img/D3tTlienMDDpFaiC?format=webp&amp;name=small" alt="Pixel-art volleyball arena running full 6v6 matches" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=vib3coded-227543">Pixel-art volleyball arena running full 6v6 matches</a></b><br><sub>Claude Sonnet 5.5 · @vib3coded · 🔖 408</sub><br>Claude Sonnet 5.5 built a single-file Three.js arena on a little island, with AI players, rotations, liberos and a trophy ceremony; the creator reports 2 hours 40 minutes and $68 of API use.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🪞 AI on Itself

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=blueemi99-619623">A model reflects on being a language model</a></b><br><sub>Claude Sonnet 5.6 · @blueemi99 · 🔖 188</sub><br>A six-minute film on what being a language model feels like: galaxies of words, handwritten letters and recipes, emotion names circling a glowing sphere, with captions and sound. The creator says Sonnet 5.6 built it purely from code before public release.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=filicroval-968096">Kintsugi cracks turn into a planet-scale teaser</a></b><br><sub>Claude Sonnet 5.6 · @filicroval · 🔖 24</sub><br>A 15-second concept teaser moves from a gold-mended blue plate to a molten sphere and a dawn-lit planet before showing the name Sonnet 5.6. Prompted to announce itself, the model added a note that the piece is fan-made, not official.</td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
