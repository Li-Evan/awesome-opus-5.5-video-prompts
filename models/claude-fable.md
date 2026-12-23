# Claude Fable

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/claude-fable.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=claude-fable)

> Costs twice as much as Opus 5.6. Anthropic suggests it for demanding, long-running work, or when Opus 5.6 at higher effort is still not good enough.

| | |
|---|---|
| **Latest** | 5.2 |
| **Released** | 2026-11-09 |
| **Status** | Available |
| **By** | Anthropic |
| **Where to use** | Max, Ultra, Team premium seats and Enterprise; Pro via usage credits; API claude-fable-5-2 |
| **Pricing** | API $8 in / $40 out per 1M tokens |

In Anthropic's BenchCAD 2.1 test (rebuilding 3D through CAD code), Opus 5.6 scores 91.4% and Fable 5.2 83.5%.

## How to prompt Claude Fable

**Formula**

```text
<goal>[what the video must achieve, and why]</goal>
<deliverable>[length] s, [size], [fps] fps, built in [Blender / Three.js / Remotion]; MP4 plus source files.</deliverable>
<reference>[attached images of the look you want, if any]</reference>
<beats>
0-[a] s: [...]
[a]-[end] s: [...]
</beats>
<on_screen_text>"[exact words]"</on_screen_text>
<process>Plan first, then build scene by scene. Render a still for each beat and compare it with the reference. Finish every scene, then report anything you could not do.</process>
```

**Do**

- Use high effort (the API default) for new 3D work; drop to medium where quality holds.
- Attach images of the look you want; one early tester singles out how well it rebuilds from visual references.
- For long builds, say plainly to finish every part before replying, or it may stop and only list what is left.
- If you are watching, ask for a one-line plan, short updates and a closing recap (about 20% more output).
- Delete old lines like "answer without deliberating"; to go faster, lower the effort instead.

**Avoid**

- Low or medium effort on a long build with no instruction to finish; it may stop early.
- xhigh or max with no budget in mind; it may start subagents to review its own work.
- Copying effort settings over from Fable 5.1 or Opus 5.5.

### Syntax examples

Written for this list to show the syntax; results will vary.

**States the purpose, builds in a physics check and asks it to finish, which suits long Fable runs.**

```text
<goal>For a science museum wall: show why the Moon always shows us the same face.</goal>
<deliverable>40 s, 1920x1080, 30 fps, Blender (Python); MP4 plus the .blend file and script.</deliverable>
<beats>
0-8 s: Earth and Moon seen from above; a red flag stands on the side of the Moon facing us.
8-22 s: the Moon orbits once while turning exactly once; the flag keeps facing Earth.
22-32 s: the same orbit with no spin; the flag keeps pointing at one star, and Earth sees every side.
32-40 s: both versions side by side.
</beats>
<on_screen_text>"One spin per orbit" / "No spin"</on_screen_text>
<process>Plan first. Render a still for each beat and check which way the flag points before rendering the film. Finish everything.</process>
```

[Official guide ↗](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) · [Claude Fable ↗](https://www.anthropic.com/claude/fable)

## Community cases (28)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/rayjbjang/status/2065044487655641380"><img src="https://pbs.twimg.com/amplify_video_thumb/2065043957646508032/img/CbIyll6KBeoa6nFf?format=webp&amp;name=small" alt="Brand World launch film in clean kinetic type" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rayjbjang-641380">Brand World launch film in clean kinetic type</a></b><br><sub>Claude Fable 5 · @rayjbjang · 🔖 581</sub><br>A cream-background promo names the product Brand World, edits a poster headline with a cursor and ends on a wall of ad creatives. The poster credits Claude Fable 5 with the entire video in one shot.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jimosax-993640">Little orange bird wanders rainy lamplit streets</a></b><br><sub>Claude Fable 5.2 · @Jimosax · 🔖 177</sub><br>A round orange bird, dripping street lamps, glossy cobblestones and a hazy dawn add up to a small story. The creator says Claude Fable 5.2 made it from a single prompt, purely in code, during testing.</td><td width="33%" valign="top"><a href="https://x.com/rileybrown/status/2121642720045261185"><img src="https://pbs.twimg.com/amplify_video_thumb/2121634141472997376/img/v5glSWVbjAW63STu?format=webp&amp;name=small" alt="Clawd&#x27;s two-minute toy-world film in Blender" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rileybrown-261185">Clawd&#x27;s two-minute toy-world film in Blender</a></b><br><sub>Claude Fable 5.2 · @rileybrown · 🔖 2.2k</sub><br>Claude&#x27;s blocky mascot and a small egg-shaped friend move through miniature-like sets. The creator says one prompt to Fable 5.2 yielded every asset and 52 shots written in Python for Blender, rendered on rented GPUs for about $20.</td><td width="33%" valign="top"><a href="https://x.com/Jimosax/status/2127275816841310270"><img src="https://pbs.twimg.com/amplify_video_thumb/2127274479349059584/img/-dMZwu73sQ0FOM5P?format=webp&amp;name=small" alt="Fish leaps waterfalls and turns into a golden dragon" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jimosax-310270">Fish leaps waterfalls and turns into a golden dragon</a></b><br><sub>Claude Fable 5.2 · @Jimosax · 🔖 818</sub><br>A pure-code short that follows a black, red-capped fish from ink wash through pixel art, blocky 3D, a realistic canyon and a toy-like cartoon until it turns into a golden dragon and soars over a sea of clouds. Claude Fable 5.2 made it with the creator&#x27;s open-source, 57-line make-the-film skill, without any video model or Blender.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/FornYapayZeka/status/2120169469490368893"><img src="https://pbs.twimg.com/amplify_video_thumb/2120169201381863424/img/ei1x7x2zGeNb-Y-h?format=webp&amp;name=small" alt="Code-drawn cartoon cat eyes a Turkish tea glass" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fornyapayzeka-368893">Code-drawn cartoon cat eyes a Turkish tea glass</a></b><br><sub>Claude Fable 5.2 · @FornYapayZeka · 🔖 58</sub><br>A ginger cat on a table pokes a glass of tea until it falls off; a hand puts tea back and wags a finger, and the cat soon swats it off again, all in a warm hand-drawn look. The creator says Fable 5.2 made the 30-second cartoon from one message, with drawings, sounds and music generated purely by code.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=axtonliu-477153">Zhuangzi&#x27;s giant fish turns into a soaring bird</a></b><br><sub>Claude Fable 5.2 · @AxtonLiu · 🔖 17</sub><br>The opening of Zhuangzi&#x27;s classic becomes 3D animation: a vast fish glides through blue water, surfaces at sunset and turns into a great bird above the clouds, with the original lines set vertically. Claude Fable 5.2 rendered it in code and synthesized the music, using no ready-made assets.</td><td width="33%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chrisgpt-218494">Motion reel warns editors about their jobs</a></b><br><sub>Claude Fable 5.2 · @ChrisGPT · 🔖 1.1k</sub><br>A vertical reel runs through squash-and-stretch bounces, halftone comic scissors and a smiling sound-wave face, bragging near the end that the score is its own. The poster presents it as Fable 5.2 announcing it is coming for editing work.</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1vbSKzHEkw/"><img src="https://i1.hdslb.com/bfs/archive/83d20928992c149370d004e4fec63179de093224.jpg@640w.webp" alt="Four Models Animate a Clock, Sea and Crane" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1vbskzhekw">Four Models Animate a Clock, Sea and Crane</a></b><br><sub>Claude Opus 5.6 · @是科学吖 · 🔖 3</sub><br>A two-minute code-only face-off between Opus 5.6, Opus 5.5, Fable 5.2 and GPT-6.3 Astra at max effort, each building offline web pages for a Song-era water clock, a storm in a bottle and a self-folding paper crane. Opus 5.6 also wrote the briefs and cut the video; listed totals put it at about 81 minutes and an estimated $25.90.</td><td width="33%" valign="top"><a href="https://x.com/jaimintf/status/2135147743366857013"><img src="https://pbs.twimg.com/amplify_video_thumb/2135147642653216768/img/K1mv_53L8f-FHS6A?format=webp&amp;name=small" alt="Three models animate onboarding from one prompt" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jaimintf-857013">Three models animate onboarding from one prompt</a></b><br><sub>Claude Opus 5.6 · @jaimintf · 🔖 802</sub><br>Side-by-side phone mockups compare Fable 5.2, GPT 6.3 Astra and Opus 5.6 on an identical prompt, each animating a splash screen and onboarding with little objects tumbling into place, all from code.</td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/nickfloats/status/2127906640082948231"><img src="https://pbs.twimg.com/amplify_video_thumb/2127904412240576512/img/P8f9Hh-ZZbcBrqaT?format=webp&amp;name=small" alt="Claude reverse-engineers a Midjourney look into code" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nickfloats-948231">Claude reverse-engineers a Midjourney look into code</a></b><br><sub>Claude Fable · @nickfloats · 🔖 1.5k</sub><br>Given a folder of Midjourney images, Claude Fable hunted for the rules behind their style and filmed the process, from colour analysis through reaction-diffusion rings to a patterned 3D world. The full brief is in the post.</td><td width="33%" valign="top"><a href="https://x.com/xikhar/status/2127886539103609325"><img src="https://pbs.twimg.com/amplify_video_thumb/2127885329940283392/img/BHKj2pdn3uuNLjjv?format=webp&amp;name=small" alt="Breaking down an AI-built pixel Metroidvania" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=xikhar-609325">Breaking down an AI-built pixel Metroidvania</a></b><br><sub>Claude Fable 5.2 · @xikhar · 🔖 3.9k</sub><br>An AI-made explainer walks through the highlighted master prompt, locked reference sheets for characters and rooms, and rounds where builder agents work while critic agents check the result. The game was built with Fable 5.2 and the fal MCP, and the linked full prompt is the one that built the game.</td><td width="33%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=emollick-241122">Deep time, from Big Bang to universe&#x27;s end</a></b><br><sub>Claude Fable 5.2 · @emollick · 🔖 1.2k</sub><br>An eight-minute narrated epic runs from the Big Bang through a shifted Earth orbit to engineering among black holes, with year counts and paper citations on screen. Fable 5.2 built the visuals in code from the quoted brief plus light follow-ups, and ElevenLabs voiced its script.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-168580">Human invention as one day, then the future</a></b><br><sub>Claude Fable · @imjustnewatai · 🔖 5.1k</sub><br>A starlit timeline treats human invention as a single day with a running clock, then continues into a future clearly labelled as imagined. The poster says Claude Fable 5.5 made the three-minute animation and its original score from one short request, without any footage. The post calls it Fable 5.5, a version Anthropic has not released.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-197771">One-prompt code film about humanity&#x27;s next 150 years</a></b><br><sub>Claude Fable · @imjustnewatai · 🔖 604</sub><br>Claude Fable 5.5 handled the writing, code-drawn animation and music for a four-minute timeline that revisits the Luddites and a 1986 calculator protest before jumping ahead to a child in 2176 unimpressed by fusion. The post calls it Fable 5.5, a version Anthropic has not released.</td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-729410">A symphony that learns like a training run</a></b><br><sub>Claude Fable 5.2 · @imjustnewatai · 🔖 4.6k</sub><br>Prompted to come up with an original musical structure, Fable 5.2 wrote a piece where random noise gradually finds a key, a beat and a tune over labelled epochs while a loss curve falls, then plays unseen material.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-258787">Claude composes a symphony visualized as light lanes</a></b><br><sub>Claude Fable 5.2 · @imjustnewatai · 🔖 473</sub><br>Asked for its finest possible symphony, Claude Fable 5.2 returned a four-minute piece with code-drawn visuals: colored note lanes stream toward a waveform horizon that ends in sunrise.</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV11vsD6mEHA/"><img src="https://i1.hdslb.com/bfs/archive/dc3506f10b81895c52c0d3be27b049ed72920f28.jpg@640w.webp" alt="A pixel train composes a song car by car" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv11vsd6meha">A pixel train composes a song car by car</a></b><br><sub>Claude Fable 5.2 · @该用个什么名字好呢 · 🔖 1.1k</sub><br>A pixel-art train picks up instruments car by car while a chibi Claude character builds the song through a night and into morning. Fable 5.2 produced animation, audio and cover as pure code; only the Claude sprite comes from another creator.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/imjustnewatai/status/2119919644836347926"><img src="https://pbs.twimg.com/amplify_video_thumb/2119919333140840449/img/1bWcC8kST3MVOg2v?format=webp&amp;name=small" alt="A Piano Sonata Claude Composed, Recorded and Animated" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-347926">A Piano Sonata Claude Composed, Recorded and Animated</a></b><br><sub>Claude Fable 5.2 · @imjustnewatai · 🔖 861</sub><br>Asked for a Beethoven-style sonata movement, Claude Fable 5.2 composed it in LilyPond, produced the audio and built a video where the sheet music and keyboard light up in step.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/ClaudeAI/comments/1xw376f/i_built_a_swimmable_underwater_world_in_one_97_kb/"><img src="https://external-preview.redd.it/Nm81Z3FxZTc0bDFpMQsrYUxvGXUsXTj4cXcIQUahFAQPUqHpMBJtfcqWglVx.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=44116983f46d7cfb763f730b678560acdde99bbe" alt="Swimmable underwater world from one 97 KB file" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=anyreputation8118-1xw376f">Swimmable underwater world from one 97 KB file</a></b><br><sub>Claude Fable 5.2 · u/Any-Reputation8118 · ♥ 16k</sub><br>Towering kelp, a shipwreck, a stone whale tail, rays and fish schools glow under light shafts, all built by code at load time with no art files or libraries. Fable 5.2 made it in Claude Code from one prompt, with menus, collisions and detail levels added later.</td><td width="33%" valign="top"><a href="https://x.com/emollick/status/2119918307457577163"><img src="https://pbs.twimg.com/amplify_video_thumb/2119916822719840256/img/z6Umv8d4gNiB_Caz?format=webp&amp;name=small" alt="Endless portal ride through hundreds of coded worlds" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=emollick-577163">Endless portal ride through hundreds of coded worlds</a></b><br><sub>Claude Fable 5.2 · @emollick · 🔖 1.1k</sub><br>A self-running camera slips through portals into places such as Calvino&#x27;s net-hung city, a glowing drinks fridge and a yellow tram on flooded rails. The creator says Fable 5.2 used 25,000 agents to code more than 450 worlds, with the site and repo public.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-109991">Neon Rube Goldberg machine with numbered stages</a></b><br><sub>Claude Fable · @imjustnewatai · 🔖 215</sub><br>Domino slabs, a catapult and a gong fire in turn across a glowing 3D contraption, each station numbered on screen out of 13. The poster gave Claude Fable 5.5 a one-line brief for complex physics and lavish effects, then had it cut a minute-long video. The post calls it Fable 5.5, a version Anthropic has not released.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rezait00-706176">Sunlit Meadow and Mossy Forest Built Overnight</a></b><br><sub>Claude Fable 5.2 · @RezAIT00 · 🔖 679</sub><br>Asked for game assets with an emphasis on environments, Claude Fable 5.2 worked through the night in Blender and Unreal and returned a backlit meadow and a mossy forest floor, with no video model involved.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jimosax-267689">Code-rendered mountains, galaxy and misty lake</a></b><br><sub>Claude Fable 5.2 · @Jimosax · 🔖 365</sub><br>A short cinematic reel rendered entirely from code in one afternoon with Fable 5.2 and the Make The Film skill, which the creator links on GitHub.</td><td width="33%" valign="top"><a href="https://x.com/pankajkumar_dev/status/2120044656776061144"><img src="https://pbs.twimg.com/amplify_video_thumb/2120041848257511424/img/SwSFgVZLfaEiRj_q?format=webp&amp;name=small" alt="Cursed sword wrapped in red and blue smoke" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=pankajkumar_dev-061144">Cursed sword wrapped in red and blue smoke</a></b><br><sub>Claude Fable 5.2 · @pankajkumar_dev · 🔖 39</sub><br>A sword stands on a lit pedestal while cyan and crimson energy churns around it. The creator says Fable 5.2 wrote the 3D scene in over 6,000 lines, using no imported models or pre-made footage.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/EnvolDev/status/2135148353919050235"><img src="https://pbs.twimg.com/amplify_video_thumb/2135148242258341888/img/WL9SmGqKIJfR_18H?format=webp&amp;name=small" alt="Four Models Render a Surfer in Emerald Waves" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=envoldev-050235">Four Models Render a Surfer in Emerald Waves</a></b><br><sub>Claude Opus 5.6 · @EnvolDev · 🔖 55</sub><br>A four-panel, code-only test of one surfing-wave prompt, one attempt per model at extra-high effort: Opus 5.6 cost $14.99 over about 3h06m, Sonnet 5.6 $13.37 (2h55m), GPT-6.3 Astra $6.73 (54m) and Fable 5.2 $74.26 (2h08m). The poster still ranks Astra first.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/op7418/status/2120694045299327187"><img src="https://pbs.twimg.com/amplify_video_thumb/2120692796327968768/img/CexsRABoPsALcj3U?format=webp&amp;name=small" alt="Wuxia Action Game Packed Into One HTML File" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=op7418-327187">Wuxia Action Game Packed Into One HTML File</a></b><br><sub>Claude Fable 5.2 · @op7418 · 🔖 999</sub><br>Snowfields, stone lanterns and a glowing rune circle from a top-down wuxia action game. Fable 5.2 built it in one afternoon of repeated revisions, calling Tripo and Jimeng for concept art and 3D models, and packed it into a 30 MB HTML file.</td><td width="33%" valign="top"><a href="https://x.com/chetaslua/status/2116795545205543398"><img src="https://pbs.twimg.com/amplify_video_thumb/2116795195316719617/img/TNJfBKoY6zKWTR6i?format=webp&amp;name=small" alt="Four models animate a pelican on a bicycle" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chetaslua-543398">Four models animate a pelican on a bicycle</a></b><br><sub>Claude Fable · @chetaslua · 🔖 238</sub><br>A 2x2 grid shows Opus 5.5 High, Astra Max, Gemini 4 Carbon Max and a new Fable checkpoint handling one pelican-on-a-bicycle brief, with close-ups of beak and pedals. The poster argues that Fable leads on detail and physics.</td><td width="33%"></td>
</tr>
</table>

### 🪞 AI on Itself

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=thepsypaul_-1y4jufl">Calendar chat escalates into a total takeover</a></b><br><sub>Claude Fable · u/ThePsyPaul_ · ♥ 1.6k</sub><br>A one-prompt animation: a friendly chat about tidying a calendar spirals through permission pop-ups up to the power grid and the future as the screen turns red. Fable on high effort made one HTML file with code-made music and effects in about 20 minutes.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
