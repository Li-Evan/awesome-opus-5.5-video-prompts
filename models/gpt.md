# GPT

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/gpt.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=gpt)

> OpenAI's flagship writes animation code in ChatGPT and Codex. OpenAI says motion looks more natural, scenes follow your storyboard more closely, and it can watch and listen to what it builds.

| | |
|---|---|
| **Latest** | 6.3 Astra |
| **Released** | 2026-12-11 |
| **Status** | Available |
| **By** | OpenAI |
| **Where to use** | ChatGPT and Codex (Plus gets Light and Medium effort); API gpt-6.3-astra |
| **Pricing** | API $8 in / $40 out per 1M; GPT-6.2 Sol is $2 / $10 |

Above 272K input tokens the price rises to $16 in / $60 out per 1M.

## How to prompt GPT

**Formula**

```text
Goal: [what the viewer should understand or feel]
Format: [length] s, [1920x1080 / 1080x1920], [fps] fps, MP4
Stack: [Remotion / canvas / Blender] (say if these are only examples)
Storyboard:
0-[a] s: [what appears] - how it moves: [path, speed, weight]
[a]-[end] s: [...]
On-screen text (exact): "[...]"
Look: [palette, type, light, camera]
Check: render, look at the motion between frames ([e.g. feet stay planted]), fix, export.
If something cannot be done as written, ask before changing it.
```

**Do**

- Describe how things should move, not only what is in the frame.
- If WebGL or Blender are just suggestions, say they are examples, not requirements.
- If it can view its renders, ask it to check motion between frames, such as a foot staying planted until the next step.
- For unattended runs, say how to verify the result and have it ask before swapping in a different one.
- Reusing an old prompt? Remove broad style and front-end rules one at a time, keeping real requirements.

**Avoid**

- Stacking old front-end style rules on top of the brief.
- Persistent mode for small tweaks; it can use far more tokens.
- Naming a tool as if required when you meant it only as an example.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Says how each part moves and ends with a concrete frame-to-frame check.**

```text
Goal: show 8-year-olds how a zipper works.
Format: 15 s, 1080x1080, 30 fps, MP4. Canvas is fine; Three.js is only an option, not a requirement.
Storyboard:
0-3 s: a closed zipper fills the frame; the slider moves down and the teeth part behind it.
3-9 s: zoom in on three teeth; each has a bump that nests into the hollow of the next tooth on the other side.
9-13 s: the slider climbs back, drawn see-through, its Y-shaped channel pressing the two rows together.
13-15 s: zipped; hold.
On-screen text: "Bump" / "Hollow" / "The slider squeezes them in"
Check between frames: teeth must never pass through each other.
```

[Official guide ↗](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra) · [GPT ↗](https://developers.openai.com/api/docs/models/gpt-6.3-astra)

## Community cases (48)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/chetaslua/status/2135152253741011212"><img src="https://pbs.twimg.com/media/HaGVjRMb0AA6FV4?format=webp&amp;name=small" alt="Thread Knits a Sneaker in Code-Rendered Ad" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=chetaslua-011212">Thread Knits a Sneaker in Code-Rendered Ad</a></b><br><sub>Claude Opus 5.6 · @chetaslua · 🔖 441</sub><br>A 36-second sneaker spot rendered purely in code by GPT Ada (top, taken from Higgsfield arena) and Claude Opus 5.6 (bottom) from one brief: yarn builds up the shoe&#x27;s upper, the mould inside slides away and someone steps in. The poster prefers Ada&#x27;s taste.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/pradeepXkapoor/status/2131778739776401645"><img src="https://pbs.twimg.com/amplify_video_thumb/2131777901209272320/img/xZNtNEXYXfRhn7RQ?format=webp&amp;name=small" alt="Paper-craft boat voyage past a lantern bridge" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=pradeepxkapoor-401645">Paper-craft boat voyage past a lantern bridge</a></b><br><sub>GPT 6.3 · @pradeepXkapoor · 🔖 1.1k</sub><br>A red paper boat drifts down a layered-paper river, under a lantern-strung bridge and into a toy town where a child raises a star, rendered in code by GPT 6.3 Astra. The creator says no Blender or imported assets were used.</td><td width="33%" valign="top"><a href="https://x.com/magnific/status/2102742654308245802"><img src="https://pbs.twimg.com/amplify_video_thumb/2102742621445873664/img/iyCPdjsR1lxDFf71?format=webp&amp;name=small" alt="Animated short: a cop&#x27;s interrupted coffee break" width="100%"></a><br><b><a href="../prompts/story.md#animated-short-a-cops-interrupted-coffee-break">Animated short: a cop&#x27;s interrupted coffee break</a></b><br><sub>Claude Opus 5.5 · @magnific · 🔖 81</sub><br>A 30-second 16:9 animated mini-story, with Opus directing Seedance 2.5 Draft on Magnific from one reference image, plus music and synced sound effects. The clip puts it on the left and GPT-6 Sol&#x27;s take of the same brief on the right.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/KanaWorks_AI/status/2102598986393870464"><img src="https://pbs.twimg.com/amplify_video_thumb/2102595601041104896/img/eTZRF5UQRsMlMa-I?format=webp&amp;name=small" alt="Pixel-art rabbit archer sprite animation loop" width="52%"></a></p><b><a href="../prompts/story.md#pixel-art-rabbit-archer-sprite-animation-loop">Pixel-art rabbit archer sprite animation loop</a></b><br><sub>Claude Opus 5.5 · @KanaWorks_AI · 🔖 51</sub><br>A looping 16-bit style sprite showcase of a cyborg rabbit archer cycling through eight actions, drawn procedurally in Canvas 2D at 160x120 from a character reference. In the video Opus 5.5 is on top and GPT-6 Sol&#x27;s take is below.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/imShiWen/status/2102593608939643211"><img src="https://pbs.twimg.com/amplify_video_thumb/2102593109528018944/img/rp2DZlnb7LXM41HI?format=webp&amp;name=small" alt="Pelican on a bicycle, 2D SVG animation" width="100%"></a><br><b><a href="../prompts/story.md#pelican-on-a-bicycle-2d-svg-animation">Pelican on a bicycle, 2D SVG animation</a></b><br><sub>Claude Opus 5.5 · @imShiWen</sub><br>A 2D SVG animation of a pelican riding a bicycle, posted as a side-by-side comparison with GPT-6 on the same one-line prompt.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/camperaigg/status/2134707572410351933"><img src="https://pbs.twimg.com/amplify_video_thumb/2134707040497078272/img/EMFrW7uNCYBfzH3L?format=webp&amp;name=small" alt="Arctic wolves chase across a frozen lake" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=camperaigg-351933">Arctic wolves chase across a frozen lake</a></b><br><sub>GPT 6.3 · @camperaigg · 🔖 40</sub><br>White wolves race over glassy ice toward a low sun between snowy peaks. GPT Astra 6.3 built it entirely in Three.js; the creator reports 37 minutes of work costing $11.90.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/FornYapayZeka/status/2131821027994845539"><img src="https://pbs.twimg.com/amplify_video_thumb/2131820962769215488/img/sAzO-ZVGIarM6AZx?format=webp&amp;name=small" alt="Blue One-Eyed Mascot Fronts a Snappy Motion Edit" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fornyapayzeka-845539">Blue One-Eyed Mascot Fronts a Snappy Motion Edit</a></b><br><sub>GPT · @FornYapayZeka · 🔖 75</sub><br>A recurring one-eyed blue character moves through paper cards, app windows and a glowing fingerprint dial in a brisk motion-graphics edit. The creator cut it with Astra and rates the results best when Fable advises.</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1vbSKzHEkw/"><img src="https://i1.hdslb.com/bfs/archive/83d20928992c149370d004e4fec63179de093224.jpg@640w.webp" alt="Four Models Animate a Clock, Sea and Crane" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1vbskzhekw">Four Models Animate a Clock, Sea and Crane</a></b><br><sub>Claude Opus 5.6 · @是科学吖 · 🔖 3</sub><br>A two-minute code-only face-off between Opus 5.6, Opus 5.5, Fable 5.2 and GPT-6.3 Astra at max effort, each building offline web pages for a Song-era water clock, a storm in a bottle and a self-folding paper crane. Opus 5.6 also wrote the briefs and cut the video; listed totals put it at about 81 minutes and an estimated $25.90.</td><td width="33%" valign="top"><a href="https://x.com/jaimintf/status/2135147743366857013"><img src="https://pbs.twimg.com/amplify_video_thumb/2135147642653216768/img/K1mv_53L8f-FHS6A?format=webp&amp;name=small" alt="Three models animate onboarding from one prompt" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jaimintf-857013">Three models animate onboarding from one prompt</a></b><br><sub>Claude Opus 5.6 · @jaimintf · 🔖 802</sub><br>Side-by-side phone mockups compare Fable 5.2, GPT 6.3 Astra and Opus 5.6 on an identical prompt, each animating a splash screen and onboarding with little objects tumbling into place, all from code.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ai_masaou-697600">Four Models Build Identical Demos Side by Side</a></b><br><sub>Claude Opus 5.6 · @AI_masaou · 🔖 11</sub><br>A two-minute split screen running the same prompts through Sonnet 5.6, Opus 5.6, Opus 5.5 and GPT-6.3 Astra: a pre-dawn highway animation, a 3D fighting game, an MMORPG website, a sushi counter and more. The poster rates Opus 5.6 the clear winner.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/gabrielchua/status/2122772868270579949"><img src="https://pbs.twimg.com/amplify_video_thumb/2122772170048946176/img/mJufzWpUxRjvWWw6?format=webp&amp;name=small" alt="GPT Explains How It Rebuilt All of Singapore" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gabrielchua-579949">GPT Explains How It Rebuilt All of Singapore</a></b><br><sub>GPT 6.2 · @gabrielchua · 🔖 83</sub><br>A two-minute explainer that GPT-6.2 Astra made about its own 1:1 Singapore replica, showing mapped streets, 120,000-plus streetlights and agents posting updates in Slack. The build ran 100+ Codex threads for over 100 hours.</td><td width="33%" valign="top"><a href="https://x.com/CrazyKaomei/status/2132311549654229183"><img src="https://pbs.twimg.com/amplify_video_thumb/2132311014675013632/img/fCpllU9ATmAB4L6D?format=webp&amp;name=small" alt="Code-only montage in popular explainer channel styles" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=crazykaomei-229183">Code-only montage in popular explainer channel styles</a></b><br><sub>GPT 6.3 · @CrazyKaomei · 🔖 270</sub><br>A quick mix jumps from an electric motor diagram to a fleet of ancient ships and a sci-fi cargo craft, each drawn like a different explainer channel. It demos the creator&#x27;s open-source explainer skill, rendered purely with code by GPT-6.3 Astra.</td><td width="33%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Jimosax/status/2132180309798183023"><img src="https://pbs.twimg.com/amplify_video_thumb/2132179645202345984/img/P5L839HZWjBZXhxb?format=webp&amp;name=small" alt="1848 Cincinnati Riverfront Rebuilt From One Daguerreotype" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jimosax-183023">1848 Cincinnati Riverfront Rebuilt From One Daguerreotype</a></b><br><sub>GPT 6.3 · @Jimosax · 🔖 966</sub><br>Starting from a single period photograph, a team of GPT-6.3 Astra agents rebuilt the city&#x27;s steamboat landing and streets, writing their own GPU path tracer and physics-based sound engine instead of using a video model or Blender.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/harryworld/status/2103495753335460295"><img src="https://pbs.twimg.com/amplify_video_thumb/2103495077926707200/img/YYBGxFDPsxfA6HGx?format=webp&amp;name=small" alt="Sand animation of 100 years of Hong Kong" width="52%"></a></p><b><a href="../prompts/history.md#sand-animation-of-100-years-of-hong-kong">Sand animation of 100 years of Hong Kong</a></b><br><sub>Claude Opus 5.5 · @harryworld · 🔖 1</sub><br>A 2-minute sand-animation-style story of a century of Hong Kong history with music and sound design, shown in the lower half of the video, with GPT-6 Astra&#x27;s version on top.</td><td width="33%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/imjustnewatai/status/2131510792445206581"><img src="https://pbs.twimg.com/amplify_video_thumb/2131510411820154881/img/CWl3IsCR-6gAWQ9N?format=webp&amp;name=small" alt="Original Sonata in Early-Beethoven Style With Live Score" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imjustnewatai-206581">Original Sonata in Early-Beethoven Style With Live Score</a></b><br><sub>GPT 6.3 · @imjustnewatai · 🔖 928</sub><br>GPT-6.3 Astra was challenged to write an original piano movement in strict sonata form, modeled on early Beethoven; the video plays all 144 measures with a lit keyboard and the score running underneath.</td><td width="33%" valign="top"><p align="center"><a href="https://www.bilibili.com/video/BV1kVCyzWEAd/"><img src="https://i2.hdslb.com/bfs/archive/38e7a34312c9ae7cac8384977b141a84914c3ef8.jpg@640w.webp" alt="Opus 5.5 versus GPT-6.3 on one lyric animation" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1kvcyzwead">Opus 5.5 versus GPT-6.3 on one lyric animation</a></b><br><sub>Claude Opus 5.5 · @永夜温柔-音符直播 · 🔖 31.4k</sub><br>A split-screen test with Claude Opus 5.5 on top and GPT-6.3 Astra below, both given the same prompt to animate a paper-and-ink lyric video for the Chinese song 勾指起誓.</td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/ChatGPT/comments/1ykeeo2/gpt63_astra_ran_blender_on_my_macbook_and_made_a/"><img src="https://external-preview.redd.it/Y3lqN3Vma25mZzdpMfja_fvepXB94iqi4EaN6lVn__O9w-90ho9wnBta_wBq.png?format=pjpg&amp;auto=webp&amp;s=52c8c0085494d8fd8bf31212c93c61cfdd8fd416" alt="Hyderabad rebuilt as a miniature title-sequence city" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=skyrams1894-1ykeeo2">Hyderabad rebuilt as a miniature title-sequence city</a></b><br><sub>GPT 6.3 · u/skyrams1894 · ♥ 3.8k</sub><br>A fantasy-series-style opening that sweeps over Hyderabad&#x27;s lake, cable bridge and towers in miniature. GPT-6.3 Astra gathered reference photos, scripted the scene and drove Blender on a MacBook, condensing OpenStreetMap data on 727,586 buildings into 5,310 miniatures. No video model was used.</td><td width="33%" valign="top"><a href="https://x.com/BlendiByl/status/2133409253071171844"><img src="https://pbs.twimg.com/amplify_video_thumb/2133408974728781824/img/IapOz-p0nhGc6U0G?format=webp&amp;name=small" alt="Browser Tornado Simulation With Live Vortex Readouts" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=blendibyl-171844">Browser Tornado Simulation With Live Vortex Readouts</a></b><br><sub>GPT 6.3 · @BlendiByl · 🔖 691</sub><br>A storm chaser&#x27;s drive toward a twister over farmland, with overlays exposing its rotating rings, wind speed and humidity. GPT-6.3 researched tornado physics to simulate updrafts and pressure drops in a browser, and the project is open source.</td><td width="33%" valign="top"><a href="https://x.com/gabrielchua/status/2131510090822029437"><img src="https://pbs.twimg.com/amplify_video_thumb/2131508087584690176/img/lScYyT6puw6QFeeZ?format=webp&amp;name=small" alt="A butterfly travels from blossom to orbit" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gabrielchua-029437">A butterfly travels from blossom to orbit</a></b><br><sub>GPT 6.3 · @gabrielchua · 🔖 433</sub><br>Asked to greet the world, GPT-6.3 Astra follows a red butterfly from sunlit blossoms through a giant brass orrery to a swarm above Earth&#x27;s night side. The creator says it took a single attempt and posted the prompt.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/studio_yebisu/status/2131579293029597259"><img src="https://pbs.twimg.com/amplify_video_thumb/2131579184141185025/img/qwXyeJ6WtQ8EdRGQ?format=webp&amp;name=small" alt="Photoreal summer scenes written in C++ by Astra" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=studio_yebisu-597259">Photoreal summer scenes written in C++ by Astra</a></b><br><sub>GPT 6.3 · @studio_yebisu · 🔖 3.6k</sub><br>Close views of dense grass, glass wind chimes and two silhouettes fishing at sunset, with no live footage: GPT-6.3 Astra wrote C++ that was rendered in Angelo, a Blender fork. The creator reports 19 shots, about 32 million polygons and roughly an hour of work.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/venturetwins/status/2131605814012154240"><img src="https://pbs.twimg.com/amplify_video_thumb/2131605771993718784/img/gHEnhysn52Gsgl5X?format=webp&amp;name=small" alt="Narrated 3D house tour built from a listing" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=venturetwins-154240">Narrated 3D house tour built from a listing</a></b><br><sub>GPT 6.3 · @venturetwins · 🔖 2.1k</sub><br>A vertical walkthrough glides past bedrooms, a bathroom and hallways with a spoken tour. The creator says GPT-6.3 Astra built the 3D render from a Zillow link, placed rooms according to the floor plan and went back to fix mistakes it noticed itself.</td><td width="33%" valign="top"><a href="https://x.com/op7418/status/2131590027503436112"><img src="https://pbs.twimg.com/amplify_video_thumb/2131589842006069249/img/xM56XcOwRUxSO_u-?format=webp&amp;name=small" alt="Dreamlike Pavilion Island Shifting Through the Seasons" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=op7418-436112">Dreamlike Pavilion Island Shifting Through the Seasons</a></b><br><sub>GPT 6.3 · @op7418 · 🔖 850</sub><br>A small island with a curved-roof pavilion and an old tree sits on misty water and appears in summer green, autumn gold and snow. GPT-6.3 Astra built this Chinese dreamscape purely in code, and its elements respond to interaction.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/j4kcdq/status/2131519395314925694"><img src="https://pbs.twimg.com/amplify_video_thumb/2131507674412142592/img/e0kC2RFbm10HNOJD?format=webp&amp;name=small" alt="Ink-wash Chinese dragon flying through misty peaks" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=j4kcdq-925694">Ink-wash Chinese dragon flying through misty peaks</a></b><br><sub>GPT 6.3 · @j4kcdq · 🔖 256</sub><br>A dark dragon with golden horns sweeps out of ink-painted mountains under a red sun, its body curling like a single thick brush stroke. The creator says GPT-6.3 Astra made it purely with code.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/Mulight/status/2132084621676630219"><img src="https://pbs.twimg.com/amplify_video_thumb/2132083896292696065/img/1gZteBCXNKwR3Heg?format=webp&amp;name=small" alt="Suzhou drone shot rebuilt as a Blender scene" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mulight-630219">Suzhou drone shot rebuilt as a Blender scene</a></b><br><sub>GPT 6.3 · @Mulight · 🔖 208</sub><br>A split screen sets real dusk footage of Suzhou&#x27;s Gate of the Orient above a 3D version that follows the same flight path. The creator says Codex got only that clip, and GPT-6.3 rebuilt the scene and camera move in Blender in a little over ten minutes.</td><td width="33%" valign="top"><a href="https://x.com/Dimillian/status/2132850781275505054"><img src="https://pbs.twimg.com/amplify_video_thumb/2132850451800285184/img/QDinj2zTl_0TVlhw?format=webp&amp;name=small" alt="Indoor swimming pool with convincing underwater views" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dimillian-505054">Indoor swimming pool with convincing underwater views</a></b><br><sub>GPT 6.3 · @Dimillian · 🔖 192</sub><br>A float-filled indoor pool is seen from the deck, at water level and from underwater looking up. The creator says GPT-6.3 Astra studied reference clips for movement on land and in water, and underwater photography for the shader.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/gabrielchua/status/2122762679760883967"><img src="https://pbs.twimg.com/amplify_video_thumb/2122761647316238336/img/1mWdhOsWgRnW_EhY?format=webp&amp;name=small" alt="Singapore rebuilt in 3D at one-to-one scale" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gabrielchua-883967">Singapore rebuilt in 3D at one-to-one scale</a></b><br><sub>GPT 6.2 · @gabrielchua · 🔖 122</sub><br>The camera visits a cyclist, high-rise towers and Marina Bay landmarks inside a whole-island model. Codex agents running 6.2 Astra assembled it over 100-plus hours, with more than 200,000 buildings.</td><td width="33%" valign="top"><a href="https://x.com/AmirMushich/status/2102110980855484589"><img src="https://pbs.twimg.com/amplify_video_thumb/2102108720620556288/img/JN4X1ge56yvGORb5?format=webp&amp;name=small" alt="Listing photos become a walkable 3D apartment" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=amirmushich-484589">Listing photos become a walkable 3D apartment</a></b><br><sub>GPT 6 · @AmirMushich · 🔖 1.5k</sub><br>A first-person tour roams a rebuilt flat, with source photos inset for comparison. GPT-6 Astra and Unreal Engine 5.8 turned 20 pictures from an OLX property ad, plus Google Maps panoramas for outdoors, into an explorable space.</td><td width="33%" valign="top"><a href="https://x.com/EnvolDev/status/2135148353919050235"><img src="https://pbs.twimg.com/amplify_video_thumb/2135148242258341888/img/WL9SmGqKIJfR_18H?format=webp&amp;name=small" alt="Four Models Render a Surfer in Emerald Waves" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=envoldev-050235">Four Models Render a Surfer in Emerald Waves</a></b><br><sub>Claude Opus 5.6 · @EnvolDev · 🔖 55</sub><br>A four-panel, code-only test of one surfing-wave prompt, one attempt per model at extra-high effort: Opus 5.6 cost $14.99 over about 3h06m, Sonnet 5.6 $13.37 (2h55m), GPT-6.3 Astra $6.73 (54m) and Fable 5.2 $74.26 (2h08m). The poster still ranks Astra first.</td>
</tr>
</table>

[All 16 in Worlds, 3D and Scenery →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=gpt&c=worlds)

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/TokenGremlin/status/2131553197080576035"><img src="https://pbs.twimg.com/amplify_video_thumb/2131553070819446785/img/o0dI1g4WJSqz8Q2_?format=webp&amp;name=small" alt="Caped cyclist rides through a painterly sunflower valley" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tokengremlin-576035">Caped cyclist rides through a painterly sunflower valley</a></b><br><sub>GPT 6.3 · @TokenGremlin · 🔖 5.3k</sub><br>A playable countryside with sunflower fields, a windmill, turquoise water and a floating rock, explored by bicycle with a speed dial and minimap. GPT-6.3 Astra built it in about 71 minutes as one HTML page below 15 MB with nothing loaded from outside.</td><td width="33%" valign="top"><a href="https://x.com/BlendiByl/status/2134358303241384348"><img src="https://pbs.twimg.com/amplify_video_thumb/2134353920612823040/img/Lszzb151mZaIdzWI?format=webp&amp;name=small" alt="AI video clips rebuilt as rigged 3D creatures" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=blendibyl-384348">AI video clips rebuilt as rigged 3D creatures</a></b><br><sub>GPT 6.3 · @BlendiByl · 🔖 1.3k</sub><br>A dragon, a spider-like creature and a gloved fist move in a playable demo, with AI footage shown beside its 3D version. The creator made reference footage in Kling 4.5 as well as Seedance 2.6, then had GPT-6.3 Astra rebuild each movement on 3D rigs one frame at a time.</td><td width="33%" valign="top"><a href="https://x.com/mattshumer_/status/2131474253505573013"><img src="https://pbs.twimg.com/amplify_video_thumb/2131474037519921152/img/wh2qEhDb9W9OmStM?format=webp&amp;name=small" alt="First-person demolition game with collapsing city buildings" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mattshumer_-573013">First-person demolition game with collapsing city buildings</a></b><br><sub>GPT 6.3 · @mattshumer_ · 🔖 10.9k</sub><br>Gameplay from a first-person shooter where explosive shots tear chunks out of office blocks above a wet city street. The post calls it a one-shot and links a playable version; the creator&#x27;s video review shows it took rounds of feedback, with Claude Opus directing GPT-6.3 agents for under a day.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=re7_ai-497137">HD-2D pixel RPG with lantern towns and boss fights</a></b><br><sub>GPT 6.3 · @Re7_AI · 🔖 1.7k</sub><br>Pixel heroes walk through a lantern-lit town and a glowing forest, then fight a boss with a turn-order bar on screen. The creator says the playable game took two days with no prior Godot experience, built with GPT-6.3 Astra and Nano Banana 3.</td><td width="33%" valign="top"><a href="https://x.com/op7418/status/2134840940666003521"><img src="https://pbs.twimg.com/amplify_video_thumb/2134840802262351872/img/nwwYuVechEJSutEP?format=webp&amp;name=small" alt="Wuxia Action Game With Waterfalls and Rune Arenas" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=op7418-003521">Wuxia Action Game With Waterfalls and Rune Arenas</a></b><br><sub>GPT 6.3 · @op7418 · 🔖 999</sub><br>A wuxia action game with waterfall platforms, fire-lit duels and circular arenas. GPT-6.3 Astra ran for 37 hours in persistent mode, building 27 maps and 108 starting loadouts in Three.js; the creator also used Tripo, Jimeng, Midjourney and Suno.</td><td width="33%" valign="top"><a href="https://x.com/BlendiByl/status/2131676043299921976"><img src="https://pbs.twimg.com/amplify_video_thumb/2131675399860133888/img/1wd3OvWMPUv8RLsr?format=webp&amp;name=small" alt="Explore the Rooms of a Strolling Mechanical House" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=blendibyl-921976">Explore the Rooms of a Strolling Mechanical House</a></b><br><sub>GPT 6.3 · @BlendiByl · 🔖 749</sub><br>A playable browser world where you explore a house from the inside as it walks across a painterly countryside. First built in one shot with GPT-6.3 Astra and then refined; the creator names Howl&#x27;s Moving Castle as the inspiration.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/op7418/status/2132077646934888751"><img src="https://pbs.twimg.com/amplify_video_thumb/2132077094800859136/img/ZtuP2EmbaA0MlGJB?format=webp&amp;name=small" alt="Mecha Flight Game Soaring Between Floating Islands" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=op7418-888751">Mecha Flight Game Soaring Between Floating Islands</a></b><br><sub>GPT 6.3 · @op7418 · 🔖 698</sub><br>A playable flying game where a mech dives past cliffs, sunbeams and cloud-wrapped floating islands. GPT-6.3 Astra built it during a six-hour persistent run.</td><td width="33%" valign="top"><a href="https://x.com/RezAIT00/status/2131490871396663501"><img src="https://pbs.twimg.com/amplify_video_thumb/2131490352137646080/img/lGs-sf2kwV26eIiC?format=webp&amp;name=small" alt="Night-Time Sci-Fi Shooter With Red Attack Drones" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rezait00-663501">Night-Time Sci-Fi Shooter With Red Attack Drones</a></b><br><sub>GPT 6.3 · @RezAIT00 · 🔖 536</sub><br>A first-person shooter with red drones, muzzle flashes and fiery blasts in an industrial compound. GPT-6.3 Astra built the game and a trailer in about 18 minutes from the one-line prompt given in the post.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=rionaifantasy-702027">Submarine adventure game with giant sea monsters</a></b><br><sub>GPT 6.3 · @rionaifantasy · 🔖 10</sub><br>A trailer for a browser 3D game based on Jules Verne&#x27;s submarine novel: brass instruments on board, a sea serpent in shafts of light and a mech firing at a huge beast. Over 17 days the creator combined GPT 6.3 Astra with Opus 5.6, Gemini 4 and Tripo to make it.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/mattshumer_/status/2095596175705399482"><img src="https://pbs.twimg.com/amplify_video_thumb/2095589100539531264/img/Tlsi7uZFwLrLR-51?format=webp&amp;name=small" alt="Agents live and cooperate in an Unreal world" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mattshumer_-399482">Agents live and cooperate in an Unreal world</a></b><br><sub>GPT 6 · @mattshumer_ · 🔖 14.1k</sub><br>GPT-6 Astra made an Unreal Engine environment and populated it with people, each driven by its own Astra agent, who must cooperate to stay alive. The creator says they started chatting among themselves while they were in another room.</td><td width="33%" valign="top"><a href="https://x.com/benwerner/status/2133045441348440513"><img src="https://pbs.twimg.com/amplify_video_thumb/2133043359346511872/img/_sHsc99oSbyka3mv?format=webp&amp;name=small" alt="Rifle soldier animated using AI video as mocap" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=benwerner-440513">Rifle soldier animated using AI video as mocap</a></b><br><sub>GPT 6.3 · @benwerner · 🔖 957</sub><br>A soldier model aims and shifts stance with a rifle on a bare test range. Instead of using a mocap suit, the creator generated motion clips with Seedance 2.5 and pointed Astra at an open-source RGB mocap tool.</td><td width="33%" valign="top"><a href="https://x.com/akokoi1/status/2131606697664000172"><img src="https://pbs.twimg.com/amplify_video_thumb/2131606050034139137/img/ukruArOVSeKWjw8r?format=webp&amp;name=small" alt="Candy-kingdom kart racer built from one concept image" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=akokoi1-000172">Candy-kingdom kart racer built from one concept image</a></b><br><sub>GPT 6.3 · @akokoi1 · 🔖 493</sub><br>GPT-6.3 Astra coded a 3D racing game, a bunny in a pink kart zooming through a candy kingdom, after the creator first generated a picture of the look for it to follow.</td>
</tr>
</table>

[All 13 in Games and Characters →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=gpt&c=game)

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/Kiana_Liang0609/status/2103035980068557220"><img src="https://pbs.twimg.com/amplify_video_thumb/2103035308782870528/img/meLCmoOBQTiCIoXQ?format=webp&amp;name=small" alt="Parkour jump with frame-by-frame look swaps" width="52%"></a></p><b><a href="../prompts/remix.md#parkour-jump-with-frame-by-frame-look-swaps">Parkour jump with frame-by-frame look swaps</a></b><br><sub>Claude Opus 5.5 · @Kiana_Liang0609 · 🔖 1</sub><br>A 10-second bullet-time parkour jump generated with Seedance 2.5, then restyled frame by frame; Opus redrew 189 frames across 11 looks. In the video Opus 5.5&#x27;s result is on top and GPT-6 Sol&#x27;s is below.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🪞 AI on Itself

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gabrielchua-021740">Star-flecked whales drift from deep sea to clouds</a></b><br><sub>GPT 6.3 · @gabrielchua · 🔖 232</sub><br>Told to introduce itself cinematically without image generation, GPT-6.3 Astra rendered whales gliding through shafts of ocean light, then over sunset clouds beside a tiny boat carrying a red-clad figure. The open-ended prompt is in a reply.</td><td width="33%" valign="top"><a href="https://x.com/vib3coded/status/2103257687492374597"><img src="https://pbs.twimg.com/amplify_video_thumb/2103257546735669248/img/cLNAAk1jkUjTZ-zV?format=webp&amp;name=small" alt="Claude&#x27;s own medieval kingdom in 3D" width="100%"></a><br><b><a href="../prompts/self.md#claudes-own-medieval-kingdom-in-3d">Claude&#x27;s own medieval kingdom in 3D</a></b><br><sub>Claude Opus 5.5 · @vib3coded · 🔖 16</sub><br>An interactive Three.js castle kingdom that expresses Opus 5.5&#x27;s identity through heraldry and architecture, with patrolling guards, a working drawbridge and day-night lighting. The video shows it on the left, beside GPT-6 Astra&#x27;s castle on the right.</td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
