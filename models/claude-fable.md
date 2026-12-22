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

## Community cases (8)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/rayjbjang/status/2065044487655641380"><img src="https://pbs.twimg.com/amplify_video_thumb/2065043957646508032/img/CbIyll6KBeoa6nFf.jpg" alt="Brand World launch film in clean kinetic type" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rayjbjang-641380">Brand World launch film in clean kinetic type</a></b><br><sub>Claude Fable 5 · @rayjbjang · 🔖 581</sub><br>A cream-background promo names the product Brand World, edits a poster headline with a cursor and ends on a wall of ad creatives. The poster credits Claude Fable 5 with the entire video in one shot.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/nickfloats/status/2127906640082948231"><img src="https://pbs.twimg.com/amplify_video_thumb/2127904412240576512/img/P8f9Hh-ZZbcBrqaT.jpg" alt="Claude reverse-engineers a Midjourney look into code" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nickfloats-948231">Claude reverse-engineers a Midjourney look into code</a></b><br><sub>Claude Fable · @nickfloats · 🔖 1.5k</sub><br>Given a folder of Midjourney images, Claude Fable hunted for the rules behind their style and filmed the process, from colour analysis through reaction-diffusion rings to a patterned 3D world. The full brief is in the post.</td><td width="33%" valign="top"><a href="https://x.com/xikhar/status/2127886539103609325"><img src="https://pbs.twimg.com/amplify_video_thumb/2127885329940283392/img/BHKj2pdn3uuNLjjv.jpg" alt="Breaking down an AI-built pixel Metroidvania" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=xikhar-609325">Breaking down an AI-built pixel Metroidvania</a></b><br><sub>Claude Fable 5.2 · @xikhar · 🔖 3.9k</sub><br>An AI-made explainer walks through the highlighted master prompt, locked reference sheets for characters and rooms, and rounds where builder agents work while critic agents check the result. The game was built with Fable 5.2 and the fal MCP, and the linked full prompt is the one that built the game.</td><td width="33%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-168580">Human invention as one day, then the future</a></b><br><sub>Claude Fable 5.5 · @imjustnewatai · 🔖 5.1k</sub><br>A starlit timeline treats human invention as a single day with a running clock, then continues into a future clearly labelled as imagined. The poster says Claude Fable 5.5 made the three-minute animation and its original score from one short request, without any footage.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/ClaudeAI/comments/1xw376f/i_built_a_swimmable_underwater_world_in_one_97_kb/"><img src="https://external-preview.redd.it/Nm81Z3FxZTc0bDFpMQsrYUxvGXUsXTj4cXcIQUahFAQPUqHpMBJtfcqWglVx.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=44116983f46d7cfb763f730b678560acdde99bbe" alt="Swimmable underwater world from one 97 KB file" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=anyreputation8118-1xw376f">Swimmable underwater world from one 97 KB file</a></b><br><sub>Claude Fable 5.2 · u/Any-Reputation8118 · ♥ 16k</sub><br>Towering kelp, a shipwreck, a stone whale tail, rays and fish schools glow under light shafts, all built by code at load time with no art files or libraries. Fable 5.2 made it in Claude Code from one prompt, with menus, collisions and detail levels added later.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-109991">Neon Rube Goldberg machine with numbered stages</a></b><br><sub>Claude Fable 5.5 · @imjustnewatai · 🔖 215</sub><br>Domino slabs, a catapult and a gong fire in turn across a glowing 3D contraption, each station numbered on screen out of 13. The poster gave Claude Fable 5.5 a one-line brief for complex physics and lavish effects, then had it cut a minute-long video.</td><td width="33%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/chetaslua/status/2116795545205543398"><img src="https://pbs.twimg.com/amplify_video_thumb/2116795195316719617/img/TNJfBKoY6zKWTR6i.jpg" alt="Four models animate a pelican on a bicycle" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chetaslua-543398">Four models animate a pelican on a bicycle</a></b><br><sub>Claude Fable · @chetaslua · 🔖 238</sub><br>A 2x2 grid shows Opus 5.5 High, Astra Max, Gemini 4 Carbon Max and a new Fable checkpoint handling one pelican-on-a-bicycle brief, with close-ups of beak and pedals. The poster argues that Fable leads on detail and physics.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🪞 AI on Itself

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=thepsypaul_-1y4jufl">Calendar chat escalates into a total takeover</a></b><br><sub>Claude Fable · u/ThePsyPaul_ · ♥ 1.6k</sub><br>A one-prompt animation: a friendly chat about tidying a calendar spirals through permission pop-ups up to the power grid and the future as the screen turns red. Fable on high effort made one HTML file with code-made music and effects in about 20 minutes.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
