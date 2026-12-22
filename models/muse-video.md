# Muse Video

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/muse-video.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=muse-video)

> Meta's video model in the Muse app, Instagram and Meta's API. It makes 4-30 s 720p clips with sound from text and references, and can extend or edit them.

| | |
|---|---|
| **Latest** | 2 |
| **Released** | 2026-12-16 |
| **Status** | Available |
| **By** | Meta |
| **Where to use** | Muse app, Meta AI, Instagram, Edits; Meta Model API |
| **Pricing** | API $0.08/s (input video billed too); app free with limits |
| **Clip length** | 4-30 s |
| **Resolution** | 720p |
| **Sound** | Dialogue, music, SFX |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

Celebrities, politicians and major studio characters are blocked. API outputs are kept 30 days and the API is not zero-data-retention.

## How to prompt Muse Video

**Formula**

```text
[One idea: who does what, where], [style].
[Name] from @Image1, in the [place] from @Image2.
[What we see, in order]. [Camera move].
[Name] says: "[exact line]".
Ambient sound: [sounds]. [Write "no music" only if you want none.]
```

**Do**

- Tag files @Image1, @Video1, @Audio1 (exact case) and say what each one is for.
- At first mention write 'Name from @Image1'; after that just use the name.
- Aim for about 10 s and one idea; past 20 s, ask for 'one continuous shot, no cuts' if you need it.
- Quote exact dialogue and on-screen text, name the speaker, write each line once.
- When extending, call the source 'the previous video' and describe only what happens next.
- Name every prop a character holds; split fights and chases into short shots.

**Avoid**

- Naming things you don't want; that can make them appear.
- Production notes such as 'add a title card later'; they get rendered into the video.
- Voice adjectives ('deep baritone') when you attach a voice reference.
- Stacking 'preserve 100%, change only X' in edits; just state the change.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Each file gets a tag and a role; one action in about 10 s.**

```text
Mina from @Image1 opens a paper-lantern stall at dusk on the street from @Image2.
She lights one lantern and the warm glow spreads across her face. Slow push-in, one continuous shot.
Mina says: "Open until the last one sells." Soft street chatter, a bicycle bell far off. No music.
```

**Extension prompt: describe only what comes next.**

```text
Continue the previous video: the stallholder hands the last lantern to a child, who holds it up and walks off into the crowd. The camera stays where it is. No speech.
```

[Official guide ↗](https://dev.meta.ai/docs/skills/muse-video-2-guide.md) · [Muse Video ↗](https://dev.meta.ai/docs/muse-video)

## Copy-ready prompts from official sources

### 30-second felt-puppet tea shop story in five shots

A numbered shot list, locked signage text, puppet heights and two character sheets hold consistency over 30 seconds.

```text
Stop-motion animation of handmade felt puppets on a miniature set, with the slightly stepped motion and the tactile felt and knit textures of real stop-motion. No speech. No music. Only soft natural sounds: wind, crunching snow, a door bell, a kettle and tea pouring.

Pip from @Image1, a felt hedgehog puppet in a mustard knitted scarf, opens a tiny tea shop on a snowy street at dawn. The sign above the door reads "PIP'S TEA", and Pip turns the door sign to "OPEN". Pip spots Wren from @Image2, a felt sparrow puppet in a red bobble hat, on the frosty window ledge, brings it inside and pours it the first cup of the day.

Shot by shot:
1. Wide shot of a snowy miniature street at dawn, pink and gold light, snow falling gently. The tiny tea shop has a green wooden door with a glass pane, a frosty front window with a snowy ledge, and a painted wooden sign above the door that reads exactly "PIP'S TEA". Pip opens the door from inside and steps onto the doorstep.
2. Close shot of the door: a small sign hanging on the door reads "CLOSED". Pip turns it around so that it reads "OPEN".
3. Pip looks along the shopfront and spots Wren, sitting on the frosty window ledge, fluffed up against the cold.
4. Pip gently scoops Wren up in both paws and carries it inside through the door.
5. Inside the warm, cozy tea shop, Wren sits on the wooden counter next to a tiny teacup. Pip lifts a small teapot and pours steaming tea into the cup, the first cup of the day. Wren looks up at Pip.

All lettering is already painted before the first shot and stays unchanged through every camera move: the sign above the door reads exactly "PIP'S TEA" on one line, and the door sign reads exactly "OPEN" after Pip turns it. The window glass and the walls are blank.

Pip is about 20 cm (8 inches) tall and Wren about 10 cm (4 inches) tall. Pip wears the mustard knitted scarf and Wren wears the red bobble hat in every shot.

References:
@Image1: character sheet of Pip, the felt hedgehog puppet.
@Image2: character sheet of Wren, the felt sparrow puppet.
```

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/01_multi_shot_story/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · © Meta Platforms, Inc. and affiliates (MIT). Video prompts copied unchanged from the cookbook READMEs; Chinese translations added.</sub>

### Redo only the ending as a continuation

To fix a weak ending, continue the take from 22 s and restate scene, style, sizes and references instead of regenerating all 30 s.

```text
Hard cut to inside the warm, cozy tea shop, after Pip has carried Wren in through the door in the previous video. Wren from @Image2, a felt sparrow puppet in a red bobble hat, sits on the wooden counter next to a tiny teacup. Pip from @Image1, a felt hedgehog puppet in a mustard knitted scarf, lifts a small teapot and pours steaming tea into the cup, the first cup of the day. Wren looks up at Pip.

Stop-motion animation of handmade felt puppets on a miniature set, with the slightly stepped motion and the tactile felt and knit textures of real stop-motion. No speech. No music. Only soft natural sounds: a kettle and tea pouring.

Pip is about 20 cm (8 inches) tall and Wren about 10 cm (4 inches) tall. Pip wears the mustard knitted scarf and Wren wears the red bobble hat in every shot.

References:
@Image1: character sheet of Pip, the felt hedgehog puppet.
@Image2: character sheet of Wren, the felt sparrow puppet.
```

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/01_multi_shot_story/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · © Meta Platforms, Inc. and affiliates (MIT). Video prompts copied unchanged from the cookbook READMEs; Chinese translations added.</sub>

### Split-screen moka pot vs siphon explainer

Four stage drawings are pinned to second marks, each side's physics is stated as levels over time, and labels are locked.

```text
A 20-second split-screen explainer animation with no speech and no music, one continuous shot with no cuts and a locked-off static camera. It animates between the four stage drawings in order: it starts exactly on the stage drawing in @Image1, passes through the stage drawing in @Image2 at about 8 seconds and the stage drawing in @Image3 at about 15 seconds, and ends on the stage drawing in @Image4. All four drawings show the same scene: a cutaway aluminum moka pot on a gas burner in the left half and a glass siphon coffee maker on a gas burner in the right half, divided by a thin vertical white line, on a plain light warm-gray background. The devices, the burners, the layout and the labels stay exactly as drawn; only the liquids, the bubbles and the right burner's flame change.

Left, moka pot: the left burner under the moka pot keeps burning with blue flames from the first frame to the last. From 0 to 3 seconds the water in the bottom water chamber heats and small bubbles form. From 3 seconds, steam pressure pushes the water up through the coffee and the central column into the top chamber: the water goes up the filter basket's tube and through the ground coffee, which stays packed in the filter basket and darkens, and dark brown coffee bubbles out of the side opening near the top of the hollow central column and runs down into the top collecting chamber. The water level in the bottom water chamber falls steadily: about one third full at 8 seconds, a shallow layer at 15 seconds, a thin layer over the bare floor at 20 seconds. At the same time the coffee level in the top collecting chamber rises steadily: about one third full at 8 seconds, about half full at 15 seconds and about 60 percent full at 20 seconds, with the top of the column always standing above the coffee. Throughout the clip the water in the bottom chamber only goes down and the coffee in the top chamber only goes up.

Right, siphon: from 0 to 3 seconds the water in the lower flask heats over the blue flame and starts to bubble. From 3 to 8 seconds the water rises up through the glass tube into the upper funnel, the level in the lower flask falling as the funnel fills, and the water soaks the ground coffee and turns dark brown. From 8 to 12 seconds the coffee brews in the upper funnel, gently bubbling under a light-brown foam, while a shallow layer of water stays in the flask below the end of the tube. At 12 seconds the right burner under the siphon switches off and its blue flame goes out; it is the only burner that goes out. From 12 to 20 seconds the coffee is pulled back down through the glass filter and the tube into the lower flask: the level in the upper funnel sinks while dark brown coffee streams out of the bottom end of the tube and the lower flask fills up, leaving a low dome of spent coffee grounds on the glass filter.

Labels: six labels in dark-gray sans-serif type with thin leader lines, already printed on the background before the shot begins and unchanged throughout. On the left, from top to bottom, they read exactly "Collecting chamber", "Filter basket" and "Water chamber"; on the right, from top to bottom, "Upper funnel", "Glass filter" and "Lower flask". The background, the devices and the burners carry no other writing.

Sound: only the soft hiss of the gas flames, the bubbling and gurgling of the liquids, and a click as the right burner switches off. No speech, no music.

References: @Image1 is stage 1 and the first frame; @Image2 is stage 2, at about 8 seconds; @Image3 is stage 3, at about 15 seconds; @Image4 is stage 4 and the last frame.
```

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/02_stage_by_stage_explainer/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · © Meta Platforms, Inc. and affiliates (MIT). Video prompts copied unchanged from the cookbook READMEs; Chinese translations added.</sub>

### Explainer continuation that lands on the final drawing

A continuation restates only what happens in the last 5 seconds and pins the end frame to a drawing.

```text
Continue the previous video as one continuous shot with no cuts, with the same locked-off static camera and the same split-screen layout, no speech and no music. These are the last 5 seconds of the explainer, and they end on the stage drawing in @Image1.

Left, moka pot: the left burner under the moka pot keeps burning with blue flames to the last frame. Steam pressure pushes the last of the water up through the coffee and the central column into the top chamber: a last gentle sputter of coffee comes out of the side opening near the top of the hollow central column and runs down into the top collecting chamber, whose coffee level rises slightly to about 60 percent full, with the top of the column standing above the coffee. The bottom water chamber ends with only a thin layer of water over its bare floor. The coffee in the top chamber stays in the top chamber.

Right, siphon: the right burner under the siphon stays off. The coffee keeps being pulled back down through the glass filter and the tube into the lower flask: the level in the upper funnel sinks until the funnel is empty, while dark brown coffee streams out of the bottom end of the tube and the lower flask fills up. A low dome of spent coffee grounds is left on the glass filter, inside the clear glass upper funnel, which stays in place on top of the flask.

Labels: the six labels in dark-gray sans-serif type with thin leader lines stay exactly as they are, unchanged to the last frame. On the left, from top to bottom, they read exactly "Collecting chamber", "Filter basket" and "Water chamber"; on the right, from top to bottom, "Upper funnel", "Glass filter" and "Lower flask". The background, the devices and the burners carry no other writing.

Sound: only the soft hiss of the left gas flame and the gurgling of the liquids. No speech, no music.

References: @Image1 is the final stage drawing and the last frame.
```

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/02_stage_by_stage_explainer/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · © Meta Platforms, Inc. and affiliates (MIT). Video prompts copied unchanged from the cookbook READMEs; Chinese translations added.</sub>

### One-take sparkling water ad from orchard to pool

A written camera path, a product-lock paragraph and exact end-card text, anchored by first-frame and end-card images.

```text
A 20-second ad for BRIGHTWATER sparkling water, in one continuous, fast-moving shot, no cuts, no speech. Start on the can from @Image1 among yuzu fruit on a sunlit branch, exactly as in the first frame @Image3. The camera pulls away and flies low and fast through the sunlit yuzu orchard, racing between the trees, and out over a turquoise pool, skimming just above the glittering water toward a second can of the same drink standing still on the stone edge of the pool, visible ahead as the camera approaches. The camera lands on that can, rushing in close to it, as a big splash of pool water erupts high behind and around it, sparkling droplets flying through the sunlight. Then the camera settles, and in the last three seconds it finishes on the end card from @Image4: the can standing at the pool's edge on the right, and on the left, over the turquoise water, large white bold condensed capitals reading exactly "BRIGHTWATER" with the line "Bright by nature." in smaller white type directly below it. The end card lettering stays still and unchanged until the end. The trees, water and sky carry no other writing.

Keep the can exactly as in @Image1 and @Image2 throughout: a tall slim pale butter-yellow matte can beaded with water droplets, a silver lid with a pull tab, a silver base, a white wave logo, "BRIGHTWATER" in white bold condensed capitals and "YUZU SPARKLING" in green capitals between two short green lines below it. The lettering on the can reads exactly "BRIGHTWATER" and "YUZU SPARKLING" and stays unchanged through the camera moves and the splash.

Sound: upbeat instrumental music, rushing air, and the big splash. No speech.

References: @Image1 is the product photo of the can; @Image2 shows the same can from three angles; @Image3 is the first frame; @Image4 is the final end card frame.
```

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/03_single_image_product_ad/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · © Meta Platforms, Inc. and affiliates (MIT). Video prompts copied unchanged from the cookbook READMEs; Chinese translations added.</sub>

### Seamless looping hero video of a snowy tea shop

For a web hero loop: locked camera, steady pour, steam and snow, and an empty dark left third for the headline.

```text
One continuous shot, no cuts, static locked-off camera. Inside the cozy miniature snowy tea shop: Pip from @Image1, a hand-stitched felt hedgehog with brown wool-loop spines, cream face and a mustard-yellow knit scarf, stands behind the wooden counter on the right of frame and gently pours steaming tea from a small copper kettle into a white teacup, a thin steady stream, steam curling upward. Wren from @Image2, a small grey felt sparrow in a red knit beanie with a cream pom-pom, sits on the counter watching the pour, head tilting softly. Snow drifts past the lace-curtained window behind them, warm lamplight glows, hanging lavender sways almost imperceptibly. Calm, slow, seamless motion that loops cleanly from end back to start: the pour, steam and snowfall hold steady throughout. Use @Image4 for the target composition and framing; the left third stays calm, dark and empty. No speech, no music, gentle teashop ambience only. References: Pip is the hedgehog from @Image1; Wren is the sparrow from @Image2; the snowy shop set is @Image3; the composition keyframe is @Image4.
```

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/05_muse_code_image_tool/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · © Meta Platforms, Inc. and affiliates (MIT). Video prompts copied unchanged from the cookbook READMEs; Chinese translations added.</sub>

## Community cases (20)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=henrydaubrez-829791">Nine-minute hand-drawn style fable of woodland creatures</a></b><br><sub>Muse Video 2 · @henrydaubrez · 🔖 67</sub><br>A narrated fable of over nine minutes about small woodland animals, styled like 1970s hand-drawn features, which the creator assembled in ten days with early access to Muse Video 2. Each clip continued into the next, and most effort went into narration and pacing.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=maxescu-514178">Rover driver&#x27;s farewell in one unbroken close-up</a></b><br><sub>Muse Video 2 · @maxescu · 🔖 315</sub><br>Starting from a Midjourney V9 still, Muse Video 2 plays a 25-second close-up of a woman parking her rover for the last time and quietly saying goodbye to it. The complete prompt, spoken lines and lens choices included, is in the post.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/maxescu/status/2134999097668968607"><img src="https://pbs.twimg.com/amplify_video_thumb/2134998924310061057/img/e99PqEazuS6MKm9D.jpg" alt="One film still becomes a sci-fi comedy trailer" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=maxescu-968607">One film still becomes a sci-fi comedy trailer</a></b><br><sub>Muse Video 2 · @maxescu · 🔖 150</sub><br>A Midjourney V9 still sits above the 25-second trailer it became, with consoles, ships and hangars in the same world and colours, cut fast with gags and spoken lines. Muse Video 2 made it from the short prompt in the post.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/marcusyul/status/2133338116295725156"><img src="https://pbs.twimg.com/amplify_video_thumb/2133338091419267072/img/Pfg7uXHC4OrPCozA.jpg" alt="One diner scene restyled across film eras" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=marcusyul-725156">One diner scene restyled across film eras</a></b><br><sub>Muse Video 2 · @marcusyul · 🔖 92</sub><br>The same customer and waitress at a diner counter move from 1950s black-and-white through saturated color and grainy 1970s stock to a modern close-up, a 30-second Muse Video 2 clip the creator says came from a single prompt.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/Saccc_c/status/2133363014489592136"><img src="https://pbs.twimg.com/amplify_video_thumb/2133362498531438592/img/1u_BqXLHMR_dBugT.jpg" alt="Tabletop puck duel animated from manga panels" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=saccc_c-592136">Tabletop puck duel animated from manga panels</a></b><br><sub>Muse Video 2 · @Saccc_c · 🔖 64</sub><br>An old man and a boy battle over a tabletop puck game in a sunny courtyard, animated by Muse Video 2 on Higgsfield from the black-and-white manga panels shown underneath. The creator says the 30-second short came out in one pass for about $1.20.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/leaf_sanren/status/2105645639703183753"><img src="https://pbs.twimg.com/amplify_video_thumb/2105645218175557632/img/vTa-8qxPEWbJR06k.jpg" alt="Flash-lit close-up portrait with realistic skin texture" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leaf_sanren-183753">Flash-lit close-up portrait with realistic skin texture</a></b><br><sub>Muse Video · @leaf_sanren · 🔖 1.5k</sub><br>The camera drifts around a young woman&#x27;s face at very close range while event flashes briefly fire. Generated with Meta&#x27;s Muse from a long, second-by-second Chinese prompt that the creator includes in the post.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Yobert88ace/status/2130943227817804012"><img src="https://pbs.twimg.com/amplify_video_thumb/2130942939270696960/img/Zs-1mxNmJqk8U4UZ.jpg" alt="Anime opening made with and without a director skill" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yobert88ace-804012">Anime opening made with and without a director skill</a></b><br><sub>Muse Video · @Yobert88ace · 🔖 193</sub><br>A 24-second original intro about a boy in a Chinese town in 2000 and a strange creature, made twice with Muse: natively on the left, with the open-source muse-video-skill on the right. The reviewer finds the skill&#x27;s camera work richer but notes a continuity glitch.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/mattshumer_/status/2133332472737787904"><img src="https://pbs.twimg.com/amplify_video_thumb/2133332384225308672/img/VVNJ3eaQQf6yYOnc.jpg" alt="Mechanical insect war machine stalks city buildings" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mattshumer_-787904">Mechanical insect war machine stalks city buildings</a></b><br><sub>Muse Video 2 · @mattshumer_ · 🔖 374</sub><br>A black mechanical insect scrambles across a building, shows off its parts in macro and confronts a smaller bee-like drone, with a cheeky CENSORED stamp over a bee climbing onto an ant robot. The creator says one text prompt on Higgsfield&#x27;s Muse Video 2 returned a 30-second, 20-cut edit for $1.20.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/gillesguerraz/status/2133648217438847404"><img src="https://pbs.twimg.com/amplify_video_thumb/2133647724419457024/img/5ChCIDvkmL44hK4M.jpg" alt="Actress replays one line on a director&#x27;s cue" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gillesguerraz-847404">Actress replays one line on a director&#x27;s cue</a></b><br><sub>Muse Video 2 · @gillesguerraz · 🔖 2.3k</sub><br>In a locked audition close-up, an off-screen voice calls pride, guilt, relief and suspicion, and the woman plays each before repeating the same three-word line in sync. Muse Video 2 made the 30-second single take from the timed prompt in the post.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/bobolv235824/status/2125565638341263658"><img src="https://pbs.twimg.com/amplify_video_thumb/2125564363046359040/img/9peWw3IL0_JIBabZ.jpg" alt="Unretouched-looking portrait close-up of a young woman" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bobolv235824-263658">Unretouched-looking portrait close-up of a young woman</a></b><br><sub>Muse Video · @bobolv235824 · 🔖 7.5k</sub><br>A tight vertical shot of a young woman&#x27;s face as she shifts her gaze, with visible skin texture and loose strands of hair. Made with Muse, and the creator put a 3,500-word prompt in the comments.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/venturetwins/status/2133637348395266115"><img src="https://pbs.twimg.com/amplify_video_thumb/2133636864808718336/img/FnRbmsx7ieOvyBwb.jpg" alt="Phone video of a man walking his curly dog" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=venturetwins-266115">Phone video of a man walking his curly dog</a></b><br><sub>Muse Video 2 · @venturetwins · 🔖 671</sub><br>Handheld vertical footage of an older man on a driveway with a curly-haired dog on a blue leash, which passes at a glance for a neighbour&#x27;s phone clip. A single text-to-video generation from Muse Video 2.</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/OriSilver/status/2133708028155199697"><img src="https://pbs.twimg.com/amplify_video_thumb/2133707257309257728/img/mZBpRbV_3NtGytcw.jpg" alt="UGC-style close-up of hands opening a packet" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=orisilver-199697">UGC-style close-up of hands opening a packet</a></b><br><sub>Muse Video 2 · @OriSilver · 🔖 980</sub><br>A 25-second vertical clip in which ringed hands unfold a long paper slip and tear open a small packet in warm window light, made with Muse Video 2 in the style of user-shot footage. The creator links their own write-up on prompting it.</td><td width="33%" valign="top"><a href="https://x.com/msjiaozhu/status/2134502568089018453"><img src="https://pbs.twimg.com/amplify_video_thumb/2134502519510573056/img/CWlsE8pmbJHXla6s.jpg" alt="Travel vlogger chats from a dusk viewpoint" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=msjiaozhu-018453">Travel vlogger chats from a dusk viewpoint</a></b><br><sub>Muse Video 2 · @msjiaozhu · 🔖 748</sub><br>A young woman talks to camera, turns to take in a river view at dusk and comes back smiling, keeping the same face and a Taiwanese accent. A 30-second Muse Video 2 generation with the prompt in the comments.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/SUOHA_AI/status/2134569983120212199"><img src="https://pbs.twimg.com/amplify_video_thumb/2134566936260313088/img/vxPf3UHG7JlVZCKM.jpg" alt="Side-street vlog shots from two Muse generations" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=suoha_ai-212199">Side-street vlog shots from two Muse generations</a></b><br><sub>Muse Video 2 · @SUOHA_AI · 🔖 408</sub><br>A stacked comparison of the earlier Muse Video (top) and Muse Video 2 (bottom) on an unchanged prompt with a different lead: a young woman wanders side streets with a drink in a 30-second cut. The creator finds face, outfit and props far steadier on the newer model.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/DDJCXX/status/2134891617249292529"><img src="https://pbs.twimg.com/amplify_video_thumb/2134886410205446145/img/SKCvdouM-47PWwX4.jpg" alt="Glossy versus imperfect takes of one car monologue" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ddjcxx-292529">Glossy versus imperfect takes of one car monologue</a></b><br><sub>Muse Video 2 · @DDJCXX · 🔖 198</sub><br>Two text-only Muse Video 2 takes of the same spoken line sit side by side: a polished beauty shot from the usual cinematic wording and a dim, tired, phone-like shot from a prompt that asks for flaws. The formula is in the creator&#x27;s linked article.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/leaf_sanren/status/2115780679669858611"><img src="https://pbs.twimg.com/amplify_video_thumb/2115779867879108609/img/T9Y4DAPoTw-ehh5Q.jpg" alt="Yak and red-robed walker on a Tibetan lane" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=leaf_sanren-858611">Yak and red-robed walker on a Tibetan lane</a></b><br><sub>Muse Video · @leaf_sanren · 🔖 50</sub><br>A handheld follow shot moves along a wet flagstone lane strung with prayer flags, a yak ambling beside a robed walker under snowy peaks, made with Muse. The creator worked the style backwards from popular Douyin clips and shares two complete prompts.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/techhalla/status/2133323010308477261"><img src="https://pbs.twimg.com/media/HZsXFTDWUAAKysv.jpg" alt="Multi-camera band video lip-synced from separate stems" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=techhalla-477261">Multi-camera band video lip-synced from separate stems</a></b><br><sub>Muse Video 2 · @techhalla · 🔖 523</sub><br>A roughly six-minute how-to built around a retro suburban band video, where each player performs to a separate audio track between home scenes and kids on bikes. Eight angle-specific start frames came from one group shot, and five-second clips were chained end to end.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/vastxie/status/2133357152974844198"><img src="https://pbs.twimg.com/amplify_video_thumb/2133356408125239296/img/3OzEI5U2VA7GyKIf.jpg" alt="Ink-wash long take with a red umbrella" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=vastxie-844198">Ink-wash long take with a red umbrella</a></b><br><sub>Muse Video 2 · @vastxie · 🔖 275</sub><br>Muse Video 2 (top, 30 seconds) and Kling 4.5 (bottom, 45 seconds) paint the same unbroken ink-painting journey without any reference image, following a figure under a red umbrella past cliffs, bridges and waterfalls. The full prompt is in the replies.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/kevin_t_ngo/status/2133594565752021034"><img src="https://pbs.twimg.com/amplify_video_thumb/2133592769004544001/img/iGPW4bUaKbnD7uKi.jpg" alt="Video model concepts rebuilt as real game effects" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kevin_t_ngo-021034">Video model concepts rebuilt as real game effects</a></b><br><sub>Muse Video 2 · @kevin_t_ngo · 🔖 2.1k</sub><br>Portal rings with lightning, a cracking lava cube and creeping vines appear side by side: Muse Video 2 drafted each effect on the left, and Astra 6.3 recreated it on the right as a game-ready version.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/genel_ai/status/2119356659877191832"><img src="https://pbs.twimg.com/amplify_video_thumb/2119351277583007744/img/ey5Cp_zQbZU08gBK.jpg" alt="Office walk staged from floor plan and previz" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=genel_ai-191832">Office walk staged from floor plan and previz</a></b><br><sub>Muse Video · @genel_ai · 🔖 354</sub><br>A woman walks into a busy office while the grey Blender previz that fixed the layout plays above. Muse built the previz from a floor plan, Muse Video animated between its first and last frames, and Kling 4.0 swapped the person.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
