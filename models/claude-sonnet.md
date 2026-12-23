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

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Beginner cycling explainer returned as scene JSON

Caps the word count, bans filler and dashes, and fixes a JSON scene shape, so plans from different models render the same way.

```text
Create a 35 to 45 second landscape explainer for someone who has just started cycling. Explain how a lower gear makes climbing a hill easier. Start with a moment a beginner will recognize. Explain that in a lower gear, one pedal turn moves the bike less distance, so it takes less force at the pedals, and that the rider trades speed for an effort they can sustain. End with one specific tip about shifting before the hill while pedaling lightly.

Write four distinct scenes with 82 to 94 narrated words in total. Narration should sound natural when read aloud. Use a short, legible headline and an optional very short subline per scene. Avoid generic filler, em dashes, promises, and quotes that require attribution. The video uses the toolkit's text scenes, shared local backgrounds, and shared voice and caption settings supplied by the operator.

Return a single valid JSON object, with no Markdown or surrounding commentary. Write the narration and screen copy yourself. Use this shape with four scenes:
{"title":"Short title","scenes":[{"slug":"short-lowercase-slug","text":"Spoken narration for this scene.","visual":{"kind":"text","headline":"Short headline","subline":"Short supporting text"}}]}
```

<sub>[Digital Samba video toolkit examples](https://github.com/digitalsamba/agent-video-toolkit/blob/b8e01af0c2bfd58ee8a6000d306573b12f11bc52/examples/agent-video-comparison/brief.txt#L1-L6) · [MIT](https://github.com/digitalsamba/agent-video-toolkit/blob/main/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (49)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=robj3d3-239253">Dark SuperX promo with fanned posts and counters</a></b><br><sub>Claude Sonnet 5.5 · @robj3d3 · 🔖 469</sub><br>A flame logo, a fan of social posts and a big creator tally punch in on a near-black red backdrop. Sonnet 5.5 at maximum effort made it from a brief asking it to treat the product video as its own job-application reel.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/Jimosax/status/2129306111300063736"><img src="https://pbs.twimg.com/amplify_video_thumb/2129304007848210433/img/uWuzfagMdqW-W0R2?format=webp&amp;name=small" alt="Girl with a lantern meets a giant fox" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jimosax-063736">Girl with a lantern meets a giant fox</a></b><br><sub>Claude Sonnet 5.6 · @Jimosax · 🔖 97</sub><br>In vertical storybook scenes, a red-hooded child with a lantern stands in a moonlit lake as a mossy mound turns out to be a giant fox, which sits up and then lowers its head to her. Sonnet 5.6 made it purely in code in 46 minutes, without Blender or game engines.</td><td width="33%" valign="top"><a href="https://x.com/Jimosax/status/2126166494736429420"><img src="https://pbs.twimg.com/amplify_video_thumb/2126163086621163520/img/9Bw6ut0WSc1BUR1l?format=webp&amp;name=small" alt="Koi Climbs the Waterfall and Becomes a Dragon" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jimosax-429420">Koi Climbs the Waterfall and Becomes a Dragon</a></b><br><sub>Claude Sonnet · @Jimosax · 🔖 912</sub><br>The carp-to-dragon legend in painterly layers: a koi drifts through deep blue water, climbs a waterfall toward a red sun and turns into a dragon. Claude Sonnet produced it in one shot from code, with the creator&#x27;s upcoming skill.</td><td width="33%" valign="top"><a href="https://x.com/RezAIT00/status/2127825391544930518"><img src="https://pbs.twimg.com/amplify_video_thumb/2127823813031477248/img/oF8fY-oTcFHKofZb?format=webp&amp;name=small" alt="Lonely tall ship through calm, fog and night" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rezait00-930518">Lonely tall ship through calm, fog and night</a></b><br><sub>Claude Sonnet 5.6 · @RezAIT00 · 🔖 23</sub><br>A tall ship sails open blue water, slips into thick fog and glows with lamps after dark. Claude Sonnet 5.6 (next) built every image and sound from code, with no photos, ready-made models or recordings.</td>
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
<td width="33%" valign="top"><p align="center"><a href="https://x.com/exitcode0dev/status/2129798514855260301"><img src="https://pbs.twimg.com/amplify_video_thumb/2129751715817893888/img/-alz90gcxrsi-qlt?format=webp&amp;name=small" alt="One unbroken zoom from silicon atom to orbit" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=exitcode0dev-260301">One unbroken zoom from silicon atom to orbit</a></b><br><sub>Claude Sonnet 5.6 · @exitcode0dev · 🔖 19</sub><br>A single 58-second shot pulls back from chip circuitry to a laptop on a desk, a city and finally Earth, with a scale readout throughout. Claude Sonnet 5.6 wrote all visuals and sound as code, rendered on the creator&#x27;s laptop GPU.</td><td width="33%" valign="top"><a href="https://x.com/claudeai/status/2135145206483726410"><img src="https://pbs.twimg.com/amplify_video_thumb/2135139925351698433/img/Xya_P7YTapccgc2V?format=webp&amp;name=small" alt="A 3D course that flies inside an animal cell" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=claudeai-726410">A 3D course that flies inside an animal cell</a></b><br><sub>Claude Sonnet 5.6 · @claudeai · 🔖 60</sub><br>The camera moves from a whole cell into its membrane and nuclear envelope, with a chapter title on each stop, then pulls back to show many cells together. Anthropic says @kevin_t_ngo built this 3D course with Sonnet 5.6.</td><td width="33%" valign="top"><a href="https://x.com/noa_gpt/status/2104938147016765836"><img src="https://pbs.twimg.com/amplify_video_thumb/2104938043123900416/img/uKgVNC2bpFjjPMjg?format=webp&amp;name=small" alt="Japanese kinetic-type explainer distilled from one article" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=noa_gpt-765836">Japanese kinetic-type explainer distilled from one article</a></b><br><sub>Claude Sonnet 5.5 · @noa_gpt · 🔖 731</sub><br>Large Japanese lines appear on black before the screen fills with a grid of mini scenes, timers and comic bursts. Claude Sonnet 5.5 built the explainer straight from a linked article.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bourabdelhadi-586434">Animated request flows explain an IDOR security bug</a></b><br><sub>Claude Sonnet 5.5 · @BourAbdelhadi · 🔖 161</sub><br>Requests pass a login check while an intruder named Eve reaches records that are not hers, then highlighted code shows the ownership test that fixes it. Sonnet 5.5 made the video in under 3 minutes, according to the poster.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=thespacerr-479341">Wordless visual essay on AI misconceptions</a></b><br><sub>Claude Sonnet 5.5 · @TheSpacerr · 🔖 141</sub><br>Glowing dots, a soaring exponential curve and a looming red-eyed robot head make an argument about how people misread AI, without any text. The creator says Sonnet 5.5 produced it in a single pass.</td><td width="33%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/babaohuang/status/2132660321609449526"><img src="https://pbs.twimg.com/amplify_video_thumb/2132642648079192065/img/24v6EYCjK7xOCsuj?format=webp&amp;name=small" alt="Old Summer Palace rebuilt, then burned, in code" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=babaohuang-449526">Old Summer Palace rebuilt, then burned, in code</a></b><br><sub>Claude Sonnet 5.6 · @babaohuang · 🔖 157</sub><br>A nine-and-a-half-minute captioned documentary flies over a 3D reconstruction of the Yuanmingyuan, from its maze and lakes to the fire that destroyed it. The creator says an early-access Sonnet 5.6 made it over two nights.</td><td width="33%" valign="top"><a href="https://x.com/Avenoxai/status/2104825754114810104"><img src="https://pbs.twimg.com/amplify_video_thumb/2104735096460673024/img/RsjndL7sk3vToe2T?format=webp&amp;name=small" alt="Crayon Timeline Tells the Story of Turkish Coffee" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=avenoxai-810104">Crayon Timeline Tells the Story of Turkish Coffee</a></b><br><sub>Claude Sonnet 5.5 · @Avenoxai · 🔖 539</sub><br>Child-like crayon scenes step through dated stops such as an Istanbul coffeehouse in 1554, the 1683 siege of Vienna and a Venice café in 1720. Sonnet 5.5 told the story entirely in code from a one-line request in Turkish.</td><td width="33%" valign="top"><a href="https://x.com/RezAIT00/status/2128470679649489017"><img src="https://pbs.twimg.com/amplify_video_thumb/2128470620945960960/img/ghTHcYImcSmRhywz?format=webp&amp;name=small" alt="Army ants form a living bridge and nest" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rezait00-489017">Army ants form a living bridge and nest</a></b><br><sub>Claude Sonnet 5.6 · @RezAIT00 · 🔖 47</sub><br>A macro-style nature film follows swarming ants across the forest floor, builds toward their living bridge and shows a cut-away nest full of white brood. Claude Sonnet 5.6 (next) made the whole square video in code.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/kevin_t_ngo/status/2104638743634391408"><img src="https://pbs.twimg.com/amplify_video_thumb/2104637775714861056/img/Jm7yaG3G9rf12q0d?format=webp&amp;name=small" alt="Crayon doodle history of dinosaurs in one minute" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kevin_t_ngo-391408">Crayon doodle history of dinosaurs in one minute</a></b><br><sub>Claude Sonnet 5.5 · @kevin_t_ngo · 🔖 756</sub><br>Scribbly dinosaurs on cream paper pass through dated eras, the sky is scrawled black and the story ends on a little bird in the present day. Claude Sonnet 5.5 drew it all in JavaScript.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/marcthecreatorr/status/2130290361557798939"><img src="https://pbs.twimg.com/amplify_video_thumb/2130289812414271488/img/CMJN4ED7wDjWXY__?format=webp&amp;name=small" alt="Golden dragon-prow galleon on a sunset sea" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=marcthecreatorr-798939">Golden dragon-prow galleon on a sunset sea</a></b><br><sub>Claude Sonnet 5.5 · @marcthecreatorr · 🔖 36</sub><br>An ornate golden ship with a dragon prow rides mirror-like water under pink clouds, with close passes over its warmly lit deck. It took about an hour in Three.js from a Claude Code session set to Sonnet 5.5 at xhigh effort, though the creator believes a newer, then-unreleased checkpoint actually served it.</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/ClaudeCode/comments/1ypcl2q/no_threejs_no_game_engine_no_blender_no_reference/"><img src="https://external-preview.redd.it/YXZlamRqbHo3cDhpMbaxAxHiB4vZKQvHc8BvAGLSpX37T6lQLBt72k9orfsg.png?format=pjpg&amp;auto=webp&amp;s=2eeb44d41b8945c2f3a1c370944d9aec4539b6a7" alt="Night train dining car in raw C++ and OpenGL" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=noname847-1ypcl2q">Night train dining car in raw C++ and OpenGL</a></b><br><sub>Claude Sonnet 5.5 · u/NoName847 · ♥ 505</sub><br>The camera drifts through a lamp-lit dining car with green velvet booths, a stained-glass door and snow beyond the windows. Sonnet 5.5 built it in about 40 minutes with C++ and OpenGL, with no game engine, Blender or reference images, though the creator suspects a newer unreleased version handled it; the prompt is linked.</td><td width="33%" valign="top"><a href="https://x.com/camperaigg/status/2130668035719508099"><img src="https://pbs.twimg.com/amplify_video_thumb/2130658502775545856/img/Wt-TAUewKuVIV39W?format=webp&amp;name=small" alt="Giant Turtle Carries Whole Biomes Toward a Black Hole" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=camperaigg-508099">Giant Turtle Carries Whole Biomes Toward a Black Hole</a></b><br><sub>Claude Sonnet 5.6 · @camperaigg · 🔖 2k</sub><br>One looping shot crosses the biomes on a colossal turtle&#x27;s back and dives into a black hole. The creator says their Sonnet 5.5 session was actually served by the then-unreleased Sonnet 5.6; prompt and three.js code are in the replies.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/camperaigg/status/2130214798994370811"><img src="https://pbs.twimg.com/amplify_video_thumb/2130189501918334976/img/tWvd2yRQhnRjFJmu?format=webp&amp;name=small" alt="Tornado Sweeps a Golden Farm Road and Leaves Wreckage" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=camperaigg-370811">Tornado Sweeps a Golden Farm Road and Leaves Wreckage</a></b><br><sub>Claude Sonnet 5.6 · @camperaigg · 🔖 979</sub><br>A twister bears down on a farmhouse among golden fields, the sky turns rust-dark, then snapped poles and puddles line the road. The creator says their 5.5 session was served by the then-unreleased Claude Sonnet 5.6, and posted the prompt and three.js code in replies.</td><td width="33%" valign="top"><a href="https://x.com/sonia_code/status/2105131016918577190"><img src="https://pbs.twimg.com/amplify_video_thumb/2105089051426799616/img/eqPwKtleh_KWR00B?format=webp&amp;name=small" alt="Lifelike koi pond with lily pads in browser" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=sonia_code-577190">Lifelike koi pond with lily pads in browser</a></b><br><sub>Claude Sonnet 5.5 · @sonia_code · 🔖 357</sub><br>Spotted koi glide under rippling light between lily pads, with a red bridge and blossoms beyond. The poster built it in a browser with Sonnet 5.5, which also handled the real-time filming by itself.</td><td width="33%" valign="top"><a href="https://x.com/SnooptyX/status/2134376317298810890"><img src="https://pbs.twimg.com/amplify_video_thumb/2134376198243504128/img/0dtyJ31dUmgmdiZB?format=webp&amp;name=small" alt="Floating-island sakura city built entirely in Blender" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=snooptyx-810890">Floating-island sakura city built entirely in Blender</a></b><br><sub>Claude Sonnet 5.6 · @SnooptyX · 🔖 94</sub><br>A flight over a Japanese-style city of red bridges, cherry blossoms, floating islands and a snowy peak dips to a tea setting by the water. The creator says an early-access Sonnet 5.6 built it in Blender, with the sound also written as code.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/measure_plan/status/2104634071628337167"><img src="https://pbs.twimg.com/amplify_video_thumb/2104633796637134848/img/6zgZKepr435_-Hmx?format=webp&amp;name=small" alt="Sunlit procedural forest rendered live with leaf shadows" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=measure_plan-337167">Sunlit procedural forest rendered live with leaf shadows</a></b><br><sub>Claude Sonnet 5.5 · @measure_plan · 🔖 56</sub><br>Soft light falls between tall trunks onto a flower-dotted floor as leaves drift and an on-screen panel adjusts the scene. Claude Sonnet 5.5 built it as about 3,000 lines of JavaScript and WebGL shaders, sound effects included, with no external models or assets.</td><td width="33%" valign="top"><a href="https://x.com/jshguo/status/2110699640664600906"><img src="https://pbs.twimg.com/amplify_video_thumb/2110699620804546560/img/X2TwyaHIdqJpJrxC?format=webp&amp;name=small" alt="Pencil-drawn generative tower on drafting paper" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jshguo-600906">Pencil-drawn generative tower on drafting paper</a></b><br><sub>Claude Sonnet 5.5 · @jshguo · 🔖 363</sub><br>An isometric tower on a paper sheet keeps reshaping and gets sliced open beside a panel of drafting notes. Sonnet 5.5 rebuilt another artist&#x27;s generative architecture idea as a small Vite and three.js demo, with shader pencil lines and grain.</td><td width="33%" valign="top"><a href="https://x.com/Solvaix/status/2107548992640880755"><img src="https://pbs.twimg.com/amplify_video_thumb/2107548579329925120/img/NPAvNFb7ebIZe0P-?format=webp&amp;name=small" alt="40-floor tower assembling itself in a browser" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=solvaix-880755">40-floor tower assembling itself in a browser</a></b><br><sub>Claude Sonnet 5.5 · @Solvaix · 🔖 233</sub><br>Cranes climb alongside a tower that rises from excavation through frame and facade to roof amid a night-lit city, then get dismantled. Sonnet 5.5 produced it as a single 50 KB HTML file in 15 minutes, with an invented build schedule.</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/RezAIT00/status/2130642492303298649"><img src="https://pbs.twimg.com/amplify_video_thumb/2130641387267727361/img/fraV1qyDfW_ZpUK5?format=webp&amp;name=small" alt="Towering Neon Mech and Pilot in Three.js" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rezait00-298649">Towering Neon Mech and Pilot in Three.js</a></b><br><sub>Claude Sonnet 5.5 · @RezAIT00 · 🔖 111</sub><br>A colossal machine crammed with pipes, lights and dials fills the frame, with its surroundings rendered just as densely. One prompt ran unattended for 3h 39m on Sonnet 5.5, which the creator believes was routed to the then-unreleased 5.6.</td><td width="33%" valign="top"><a href="https://x.com/akiba_tokyo_jp/status/2104731596494659706"><img src="https://pbs.twimg.com/amplify_video_thumb/2104730352879321088/img/tVhdONpycJ6jVt6E?format=webp&amp;name=small" alt="Turquoise surf on a code-rendered beach" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=akiba_tokyo_jp-659706">Turquoise surf on a code-rendered beach</a></b><br><sub>Claude Sonnet 5.5 · @akiba_tokyo_jp · 🔖 46</sub><br>Clear turquoise water rolls in and breaks into foam on pale sand under a blue sky, looking close to real footage. Claude Sonnet 5.5 on max effort spent two hours and thirteen minutes generating it.</td><td width="33%" valign="top"><a href="https://x.com/siyabuilt/status/2105197258970906976"><img src="https://pbs.twimg.com/amplify_video_thumb/2105196130094993408/img/m-5iUEM_41zc-IER?format=webp&amp;name=small" alt="Two models build their worst nightmare in voxels" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=siyabuilt-906976">Two models build their worst nightmare in voxels</a></b><br><sub>Claude Sonnet 5.5 · @siyabuilt · 🔖 36</sub><br>Split screen shows GPT-6.1 Sol and Claude Sonnet 5.5 answering the same dare in a block world, their builds growing from flat slabs into fanged skulls and horned heads.</td>
</tr>
</table>

[All 13 in Worlds, 3D and Scenery →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-sonnet&c=worlds)

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/vib3coded/status/2117018336605172040"><img src="https://pbs.twimg.com/amplify_video_thumb/2117017587091443712/img/TDmyZwSCYoX65KPW?format=webp&amp;name=small" alt="Pixel-Art Tennis Complex With Live AI Matches" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=vib3coded-172040">Pixel-Art Tennis Complex With Live AI Matches</a></b><br><sub>Claude Sonnet 5.5 · @vib3coded · 🔖 1k</sub><br>An isometric voxel tennis club with clay and hard courts, stands and gardens plays out matches between computer players. Sonnet 5.5 packed it into a single web page using Three.js, its own pixel renderer and generated audio, for $58.07 in API fees.</td><td width="33%" valign="top"><a href="https://x.com/vib3coded/status/2117367865632227543"><img src="https://pbs.twimg.com/amplify_video_thumb/2117367762284683264/img/D3tTlienMDDpFaiC?format=webp&amp;name=small" alt="Pixel-art volleyball arena running full 6v6 matches" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=vib3coded-227543">Pixel-art volleyball arena running full 6v6 matches</a></b><br><sub>Claude Sonnet 5.5 · @vib3coded · 🔖 408</sub><br>Claude Sonnet 5.5 built a single-file Three.js arena on a little island, with AI players, rotations, liberos and a trophy ceremony; the creator reports 2 hours 40 minutes and $68 of API use.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=wholyv-210510">Painterly 2.5D platformer through ruins, caves and towns</a></b><br><sub>Claude Sonnet 5.5 · @wholyv · 🔖 292</sub><br>A small hero runs past blossoming cliff ruins under a pink sky, through a teal cavern of hanging roots and along a red-stone town at dusk. Built with Sonnet 5.5.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gamemangaanime-927645">Pixel RPG Battle with Special-Move Cut-Ins</a></b><br><sub>Claude Sonnet 5.5 · @gamemangaanime · 🔖 142</sub><br>A sage and a nun battle the undead in a moonlit graveyard, with status bars and a portrait cut-in for a finishing move. The creator says a Sonnet 5.5 session routed to the then-unreleased 5.6 built it largely unattended, adding animations through GPT Image 2.6.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=omedvibecodes-208588">Code-only action game with katana boss fights</a></b><br><sub>Claude Sonnet 5.5 · @OmedVibeCodes · 🔖 89</sub><br>A katana wielder battles through lava, desert and meadow areas with damage numbers, spell effects and boss health bars. The creator says Sonnet 5.5 Next wrote the whole browser demo, with no model or texture files.</td><td width="33%" valign="top"><a href="https://x.com/superalesha/status/2104920915112829231"><img src="https://pbs.twimg.com/amplify_video_thumb/2104920350702088192/img/tyZLoTKdF1V3hOCW?format=webp&amp;name=small" alt="Foggy trench shooter with a bodycam look" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=superalesha-829231">Foggy trench shooter with a bodycam look</a></b><br><sub>Claude Sonnet 5.5 · @superalesha · 🔖 17</sub><br>A first-person firefight moves through rainy, misty trenches with rifles, a scoped weapon, a sector-clear banner and red damage flashes. Sonnet 5.5 on max effort built the game from a single prompt over nearly twelve hours and several usage-limit pauses.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gamemangaanime-715930">Anime Nun Modelled From a Reference Picture</a></b><br><sub>Claude Sonnet 5.5 · @gamemangaanime · 🔖 1.1k</sub><br>A turntable shows a long-haired blonde nun in a dark purple habit from front and side. Sonnet 5.5 on high effort built the 3D model while referring to an image.</td><td width="33%" valign="top"><a href="https://x.com/gamemangaanime/status/2126811990962434185"><img src="https://pbs.twimg.com/amplify_video_thumb/2126811044047949825/img/gtYiQZYAL0rjpPb-?format=webp&amp;name=small" alt="Low-poly chibi heroine rebuilt in code from art" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gamemangaanime-434185">Low-poly chibi heroine rebuilt in code from art</a></b><br><sub>Claude Sonnet 5.5 · @gamemangaanime · 🔖 464</sub><br>A faceted chibi girl in a red cape is checked against her concept art from several angles. The creator had GPT-Image 2.6 draw the reference in a low-poly look first, then asked Claude Code running Sonnet 5.5 to compute the model.</td><td width="33%" valign="top"><a href="https://x.com/bridgemindai/status/2104662073561264283"><img src="https://pbs.twimg.com/amplify_video_thumb/2104661508869222400/img/YwEGwdlVIWPkMDyt?format=webp&amp;name=small" alt="One-shot zombie shooter on a night city street" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bridgemindai-264283">One-shot zombie shooter on a night city street</a></b><br><sub>Claude Sonnet 5.5 · @bridgemindai · 🔖 211</sub><br>A rifle, objective list and minimap frame a night street littered with cones, cars and fallen zombies. Sonnet 5.5 on max effort produced the game from one request, taking 49 minutes and $177.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=omedvibecodes-046527">Dark fantasy action RPG boss fight with violet spells</a></b><br><sub>Claude Sonnet 5.5 · @OmedVibeCodes · 🔖 106</sub><br>A newly added class battles a boss named the Tithe Reaper among violet beams and ruined spires. The creator says the whole game was made with Sonnet 5.5 Next.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/zenbuaini/status/2105261845963817140"><img src="https://pbs.twimg.com/amplify_video_thumb/2105261441628643328/img/SRqN0MVwVJAdLodq?format=webp&amp;name=small" alt="Cheeky horse race where you smack for speed" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=zenbuaini-817140">Cheeky horse race where you smack for speed</a></b><br><sub>Claude Sonnet 5.5 · @zenbuaini · 🔖 82</sub><br>In a vertical 3D race, the player swats a stubborn horse&#x27;s rear for speed while its anger gauge climbs and giant comic sound words pop up. Made with Sonnet 5.5 and playable online.</td><td width="33%" valign="top"><a href="https://x.com/muratomo_app/status/2104879078956507640"><img src="https://pbs.twimg.com/amplify_video_thumb/2104878843035324416/img/K_W5x4ZvBocTRXgP?format=webp&amp;name=small" alt="AI-designed joint-and-motor creatures race on a track" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=muratomo_app-507640">AI-designed joint-and-motor creatures race on a track</a></b><br><sub>Claude Sonnet 5.5 · @muratomo_app · 🔖 36</sub><br>Legged critters scramble down a colored Three.js track with a live distance leaderboard. Opus 5.5, Sonnet 5.5, GPT-6 Astra and Fable 5.1 each designed one that moves only by joints and motors, and two of them independently chose ladybugs.</td>
</tr>
</table>

[All 13 in Games and Characters →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-sonnet&c=game)

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/RLanceMartin/status/2104637229465538850"><img src="https://pbs.twimg.com/amplify_video_thumb/2104630879092158464/img/MTTkmjHa9mJGQdNu?format=webp&amp;name=small" alt="Cityscape Photo Repainted by a Self-Written Brush Engine" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rlancemartin-538850">Cityscape Photo Repainted by a Self-Written Brush Engine</a></b><br><sub>Claude Sonnet 5.5 · @RLanceMartin · 🔖 33</sub><br>Claude Sonnet 5.5 studies a sunset skyline photo, writes Python brush code, renders, checks the result and revises. The paintings build up on screen beside Sonnet 5 and Opus 5.5 attempts.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🪞 AI on Itself

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/kevin_t_ngo/status/2105004703906218366"><img src="https://pbs.twimg.com/amplify_video_thumb/2105003354455957504/img/ELGK9hwas0z3koWI?format=webp&amp;name=small" alt="Doodle day of an engineer, narrated by AI" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kevin_t_ngo-218366">Doodle day of an engineer, narrated by AI</a></b><br><sub>Claude Sonnet 5.5 · @kevin_t_ngo · 🔖 623</sub><br>Vertical hand-drawn doodles follow an engineer from morning coffee through screen work to a lit city, narrated by the AI she is training. Claude Sonnet 5.5 drew each frame in JavaScript and Gemini 3.8 Flash TTS supplied the voice.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=blueemi99-619623">A model reflects on being a language model</a></b><br><sub>Claude Sonnet 5.6 · @blueemi99 · 🔖 188</sub><br>A six-minute film on what being a language model feels like: galaxies of words, handwritten letters and recipes, emotion names circling a glowing sphere, with captions and sound. The creator says Sonnet 5.6 built it purely from code before public release.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=abhinavxj-068964">Sonnet 5.5 makes its own black-backdrop launch film</a></b><br><sub>Claude Sonnet 5.5 · @AbhinavXJ · 🔖 262</sub><br>Large serif percentages, charts and document cards glide over a near-black backdrop to present the model. Claude Sonnet 5.5 was prompted to promote itself, and the prompt sits in the replies.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=thespacerr-354723">Silhouettes bent over phones as day turns to night</a></b><br><sub>Claude Sonnet 5.5 · @TheSpacerr · 🔖 202</sub><br>With no words at all, rows of figures hunch over bright screens while daylight behind them turns into a starry night. Claude Sonnet 5.5 was asked to picture what it dislikes most about people.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
