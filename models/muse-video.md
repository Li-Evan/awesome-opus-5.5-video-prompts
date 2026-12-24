# Muse Video

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/muse-video.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=muse-video)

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

<a id="official-prompts"></a>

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

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/01_multi_shot_story/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · © Meta Platforms, Inc. and affiliates (MIT). Video prompts copied unchanged from the cookbook READMEs; Chinese translations added. · [▶ Sample clip](https://github.com/user-attachments/assets/f63c6ffe-e399-43ce-8b0f-e375e3893bac#t=0,22)</sub>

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

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/01_multi_shot_story/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · © Meta Platforms, Inc. and affiliates (MIT). Video prompts copied unchanged from the cookbook READMEs; Chinese translations added. · [▶ Sample clip](https://github.com/user-attachments/assets/f63c6ffe-e399-43ce-8b0f-e375e3893bac#t=22)</sub>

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

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/02_stage_by_stage_explainer/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · © Meta Platforms, Inc. and affiliates (MIT). Video prompts copied unchanged from the cookbook READMEs; Chinese translations added. · [▶ Sample clip](https://github.com/user-attachments/assets/77336465-0161-455f-ac75-be99c65eb915#t=0,15)</sub>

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

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/02_stage_by_stage_explainer/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · © Meta Platforms, Inc. and affiliates (MIT). Video prompts copied unchanged from the cookbook READMEs; Chinese translations added. · [▶ Sample clip](https://github.com/user-attachments/assets/77336465-0161-455f-ac75-be99c65eb915#t=15)</sub>

### One-take sparkling water ad from orchard to pool

A written camera path, a product-lock paragraph and exact end-card text, anchored by first-frame and end-card images.

```text
A 20-second ad for BRIGHTWATER sparkling water, in one continuous, fast-moving shot, no cuts, no speech. Start on the can from @Image1 among yuzu fruit on a sunlit branch, exactly as in the first frame @Image3. The camera pulls away and flies low and fast through the sunlit yuzu orchard, racing between the trees, and out over a turquoise pool, skimming just above the glittering water toward a second can of the same drink standing still on the stone edge of the pool, visible ahead as the camera approaches. The camera lands on that can, rushing in close to it, as a big splash of pool water erupts high behind and around it, sparkling droplets flying through the sunlight. Then the camera settles, and in the last three seconds it finishes on the end card from @Image4: the can standing at the pool's edge on the right, and on the left, over the turquoise water, large white bold condensed capitals reading exactly "BRIGHTWATER" with the line "Bright by nature." in smaller white type directly below it. The end card lettering stays still and unchanged until the end. The trees, water and sky carry no other writing.

Keep the can exactly as in @Image1 and @Image2 throughout: a tall slim pale butter-yellow matte can beaded with water droplets, a silver lid with a pull tab, a silver base, a white wave logo, "BRIGHTWATER" in white bold condensed capitals and "YUZU SPARKLING" in green capitals between two short green lines below it. The lettering on the can reads exactly "BRIGHTWATER" and "YUZU SPARKLING" and stays unchanged through the camera moves and the splash.

Sound: upbeat instrumental music, rushing air, and the big splash. No speech.

References: @Image1 is the product photo of the can; @Image2 shows the same can from three angles; @Image3 is the first frame; @Image4 is the final end card frame.
```

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/03_single_image_product_ad/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · © Meta Platforms, Inc. and affiliates (MIT). Video prompts copied unchanged from the cookbook READMEs; Chinese translations added. · [▶ Sample clip](https://github.com/user-attachments/assets/4b5406c6-d3c9-476d-9d07-74c08686cca3)</sub>

### Seamless looping hero video of a snowy tea shop

For a web hero loop: locked camera, steady pour, steam and snow, and an empty dark left third for the headline.

```text
One continuous shot, no cuts, static locked-off camera. Inside the cozy miniature snowy tea shop: Pip from @Image1, a hand-stitched felt hedgehog with brown wool-loop spines, cream face and a mustard-yellow knit scarf, stands behind the wooden counter on the right of frame and gently pours steaming tea from a small copper kettle into a white teacup, a thin steady stream, steam curling upward. Wren from @Image2, a small grey felt sparrow in a red knit beanie with a cream pom-pom, sits on the counter watching the pour, head tilting softly. Snow drifts past the lace-curtained window behind them, warm lamplight glows, hanging lavender sways almost imperceptibly. Calm, slow, seamless motion that loops cleanly from end back to start: the pour, steam and snowfall hold steady throughout. Use @Image4 for the target composition and framing; the left third stays calm, dark and empty. No speech, no music, gentle teashop ambience only. References: Pip is the hedgehog from @Image1; Wren is the sparrow from @Image2; the snowy shop set is @Image3; the composition keyframe is @Image4.
```

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/05_muse_code_image_tool/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · © Meta Platforms, Inc. and affiliates (MIT). Video prompts copied unchanged from the cookbook READMEs; Chinese translations added. · [▶ Sample clip](https://github.com/user-attachments/assets/058d874f-be33-453f-a21b-4d1a0cbd245c)</sub>

## Community cases (57)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=henrydaubrez-829791">Nine-minute hand-drawn style fable of woodland creatures</a></b><br><sub>Muse Video 2 · @henrydaubrez · 🔖 67</sub><br>A narrated fable of over nine minutes about small woodland animals, styled like 1970s hand-drawn features, which the creator assembled in ten days with early access to Muse Video 2. Each clip continued into the next, and most effort went into narration and pacing.</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=maxescu-514178">Rover driver&#x27;s farewell in one unbroken close-up</a></b><br><sub>Muse Video 2 · @maxescu · 🔖 315 · <a href="https://x.com/maxescu/status/2135099680971514178">prompt ↗</a></sub><br>Starting from a Midjourney V9 still, Muse Video 2 plays a 25-second close-up of a woman parking her rover for the last time and quietly saying goodbye to it. The complete prompt, spoken lines and lens choices included, is in the post.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/mzixioxio155612/status/2133007196929904952"><img src="https://pbs.twimg.com/amplify_video_thumb/2133007162905657344/img/UhoB1GNefHZ9_38r?format=webp&amp;name=small" alt="Earphone portrait at a windy seaside station" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mzixioxio155612-904952">Earphone portrait at a windy seaside station</a></b><br><sub>Muse Video · @mzixioxio155612 · 🔖 309 · <a href="https://x.com/mzixioxio155612/status/2133007731951120841">prompt ↗</a></sub><br>A young woman in a yellow ribbed top waits on a seaside platform, turning toward the camera as wind sweeps hair across her face. Made with Muse after many prompt revisions, with an 8,000-character prompt offered below.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/maxescu/status/2134999097668968607"><img src="https://pbs.twimg.com/amplify_video_thumb/2134998924310061057/img/e99PqEazuS6MKm9D?format=webp&amp;name=small" alt="One film still becomes a sci-fi comedy trailer" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=maxescu-968607">One film still becomes a sci-fi comedy trailer</a></b><br><sub>Muse Video 2 · @maxescu · 🔖 150 · <a href="https://x.com/maxescu/status/2134999097668968607">prompt ↗</a></sub><br>A Midjourney V9 still sits above the 25-second trailer it became, with consoles, ships and hangars in the same world and colours, cut fast with gags and spoken lines. Muse Video 2 made it from the short prompt in the post.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/yangleiocx3/status/2106341712100532723"><img src="https://pbs.twimg.com/amplify_video_thumb/2106341470475022336/img/7Mo4N6_abwgtpLq_?format=webp&amp;name=small" alt="Girl and water buffalo through misty rice fields" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yangleiocx3-532723">Girl and water buffalo through misty rice fields</a></b><br><sub>Muse Video · @yangleiocx3 · 🔖 116 · <a href="https://x.com/yangleiocx3/status/2106341712100532723">prompt ↗</a></sub><br>A girl shelters under a lotus leaf, climbs onto her buffalo and lies back as the camera rises high over the paddies, all in one Muse take; the Chinese prompt is in the post.</td><td width="50%" valign="top"><a href="https://x.com/marcusyul/status/2133338116295725156"><img src="https://pbs.twimg.com/amplify_video_thumb/2133338091419267072/img/Pfg7uXHC4OrPCozA?format=webp&amp;name=small" alt="One diner scene restyled across film eras" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=marcusyul-725156">One diner scene restyled across film eras</a></b><br><sub>Muse Video 2 · @marcusyul · 🔖 92</sub><br>The same customer and waitress at a diner counter move from 1950s black-and-white through saturated color and grainy 1970s stock to a modern close-up, a 30-second Muse Video 2 clip the creator says came from a single prompt.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/Saccc_c/status/2133363014489592136"><img src="https://pbs.twimg.com/amplify_video_thumb/2133362498531438592/img/1u_BqXLHMR_dBugT?format=webp&amp;name=small" alt="Tabletop puck duel animated from manga panels" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=saccc_c-592136">Tabletop puck duel animated from manga panels</a></b><br><sub>Muse Video 2 · @Saccc_c · 🔖 64</sub><br>An old man and a boy battle over a tabletop puck game in a sunny courtyard, animated by Muse Video 2 on Higgsfield from the black-and-white manga panels shown underneath. The creator says the 30-second short came out in one pass for about $1.20.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/Soranlan/status/2106005674169909638"><img src="https://pbs.twimg.com/amplify_video_thumb/2106005428429811713/img/xLXvwslRhdVEJC7g?format=webp&amp;name=small" alt="Ultra-close portrait with flash and textured skin" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=soranlan-909638">Ultra-close portrait with flash and textured skin</a></b><br><sub>Muse Video · @Soranlan · 🔖 36 · <a href="https://x.com/Soranlan/status/2106005674169909638">prompt ↗</a></sub><br>The camera stays inches from a young woman&#x27;s face on a show floor as brief photo flashes pop and blurred lights glow behind. A long prompt built on an uploaded photo spells out pores, small blemishes, lip lines and how the flashes behave.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/supereasyit/status/2115445144636023217"><img src="https://pbs.twimg.com/amplify_video_thumb/2115445100218298368/img/czhQQ0Ke3kr1-CTH?format=webp&amp;name=small" alt="A woman&#x27;s quiet ferry crossing, shot like film" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=supereasyit-023217">A woman&#x27;s quiet ferry crossing, shot like film</a></b><br><sub>Muse Video · @supereasyit · 🔖 9 · <a href="https://x.com/supereasyit/status/2115445302132175099">prompt ↗</a></sub><br>Slatted shadows fall across a woman&#x27;s face in a ferry cabin; later she watches another ferry from the rail and wanders along the deck. The creator says Muse produced it straight from a short prompt shared in the comments.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/leaf_sanren/status/2105645639703183753"><img src="https://pbs.twimg.com/amplify_video_thumb/2105645218175557632/img/vTa-8qxPEWbJR06k?format=webp&amp;name=small" alt="Flash-lit close-up portrait with realistic skin texture" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leaf_sanren-183753">Flash-lit close-up portrait with realistic skin texture</a></b><br><sub>Muse Video · @leaf_sanren · 🔖 1.5k · <a href="https://x.com/leaf_sanren/status/2105645639703183753">prompt ↗</a></sub><br>The camera drifts around a young woman&#x27;s face at very close range while event flashes briefly fire. Generated with Meta&#x27;s Muse from a long, second-by-second Chinese prompt that the creator includes in the post.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/bobolv235824/status/2128119887948329117"><img src="https://pbs.twimg.com/amplify_video_thumb/2128118578335608833/img/Tuszm7dosM5VUQpl?format=webp&amp;name=small" alt="Extreme beauty macro of lashes, skin and lips" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bobolv235824-329117">Extreme beauty macro of lashes, skin and lips</a></b><br><sub>Muse Video · @bobolv235824 · 🔖 391 · <a href="https://x.com/bobolv235824/status/2128119922282873273">prompt ↗</a></sub><br>A tight vertical camera glides over closed lashes, pores, the nose and glossy red lips of a blonde woman, putting skin texture up front. Generated with Muse from a roughly 4,000-character prompt posted in the replies.</td><td width="50%" valign="top"><a href="https://x.com/Yobert88ace/status/2130943227817804012"><img src="https://pbs.twimg.com/amplify_video_thumb/2130942939270696960/img/Zs-1mxNmJqk8U4UZ?format=webp&amp;name=small" alt="Anime opening made with and without a director skill" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yobert88ace-804012">Anime opening made with and without a director skill</a></b><br><sub>Muse Video · @Yobert88ace · 🔖 193</sub><br>A 24-second original intro about a boy in a Chinese town in 2000 and a strange creature, made twice with Muse: natively on the left, with the open-source muse-video-skill on the right. The reviewer finds the skill&#x27;s camera work richer but notes a continuity glitch.</td>
</tr>
</table>

[All in Stories and Short Films: 18 cases + 2 official samples →](https://li-evan.github.io/awesome-ai-video-prompts/?m=muse-video&c=story)

### ⚡ Action and VFX

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/mattshumer_/status/2133332472737787904"><img src="https://pbs.twimg.com/amplify_video_thumb/2133332384225308672/img/VVNJ3eaQQf6yYOnc?format=webp&amp;name=small" alt="Mechanical insect war machine stalks city buildings" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mattshumer_-787904">Mechanical insect war machine stalks city buildings</a></b><br><sub>Muse Video 2 · @mattshumer_ · 🔖 374</sub><br>A black mechanical insect scrambles across a building, shows off its parts in macro and confronts a smaller bee-like drone, with a cheeky CENSORED stamp over a bee climbing onto an ant robot. The creator says one text prompt on Higgsfield&#x27;s Muse Video 2 returned a 30-second, 20-cut edit for $1.20.</td><td width="50%" valign="top"><a href="https://x.com/7998l201/status/2106721239498903809"><img src="https://pbs.twimg.com/amplify_video_thumb/2106721076072116226/img/T3-4fW4nDV8ky-Fa?format=webp&amp;name=small" alt="Two robed women race into golden clouds" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-903809">Two robed women race into golden clouds</a></b><br><sub>Muse Video · @7998l201 · 🔖 6 · <a href="https://x.com/7998l201/status/2106721239498903809">prompt ↗</a></sub><br>Filmed from behind, one woman in white and one in teal overtake each other past floating islands, a cloud waterfall and a sunlit pavilion. Muse generated the unbroken 10-second chase from a detailed prompt with timed beats and camera rules.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/jarvis11x/status/2105686832063434859"><img src="https://pbs.twimg.com/amplify_video_thumb/2105684402546094081/img/IuGW_2At_IQUBJNv?format=webp&amp;name=small" alt="One-Minute Kung Fu Duel Under Neon Rain" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jarvis11x-434859">One-Minute Kung Fu Duel Under Neon Rain</a></b><br><sub>Muse Video · @jarvis11x · 🔖 86 · <a href="https://x.com/jarvis11x/status/2105686832063434859">prompt ↗</a></sub><br>A fighter in black and another in a gray-blue robe trade fast strikes and kicks on a rain-soaked rooftop ringed by neon signs. The 60-second piece was made with Muse Video, and the replies share a shot-by-shot prompt for its six segments.</td><td width="50%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/gillesguerraz/status/2133648217438847404"><img src="https://pbs.twimg.com/amplify_video_thumb/2133647724419457024/img/5ChCIDvkmL44hK4M?format=webp&amp;name=small" alt="Actress replays one line on a director&#x27;s cue" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gillesguerraz-847404">Actress replays one line on a director&#x27;s cue</a></b><br><sub>Muse Video 2 · @gillesguerraz · 🔖 2.3k · <a href="https://x.com/gillesguerraz/status/2133648217438847404">prompt ↗</a></sub><br>In a locked audition close-up, an off-screen voice calls pride, guilt, relief and suspicion, and the woman plays each before repeating the same three-word line in sync. Muse Video 2 made the 30-second single take from the timed prompt in the post.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/bobolv235824/status/2125565638341263658"><img src="https://pbs.twimg.com/amplify_video_thumb/2125564363046359040/img/9peWw3IL0_JIBabZ?format=webp&amp;name=small" alt="Unretouched-looking portrait close-up of a young woman" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bobolv235824-263658">Unretouched-looking portrait close-up of a young woman</a></b><br><sub>Muse Video · @bobolv235824 · 🔖 7.5k · <a href="https://x.com/bobolv235824/status/2125585066898403702">prompt ↗</a></sub><br>A tight vertical shot of a young woman&#x27;s face as she shifts her gaze, with visible skin texture and loose strands of hair. Made with Muse, and the creator put a 3,500-word prompt in the comments.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/venturetwins/status/2133637348395266115"><img src="https://pbs.twimg.com/amplify_video_thumb/2133636864808718336/img/FnRbmsx7ieOvyBwb?format=webp&amp;name=small" alt="Phone video of a man walking his curly dog" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=venturetwins-266115">Phone video of a man walking his curly dog</a></b><br><sub>Muse Video 2 · @venturetwins · 🔖 671 · <a href="https://x.com/venturetwins/status/2133638554358313070">prompt ↗</a></sub><br>Handheld vertical footage of an older man on a driveway with a curly-haired dog on a blue leash, which passes at a glance for a neighbour&#x27;s phone clip. A single text-to-video generation from Muse Video 2.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/OriSilver/status/2133708028155199697"><img src="https://pbs.twimg.com/amplify_video_thumb/2133707257309257728/img/mZBpRbV_3NtGytcw?format=webp&amp;name=small" alt="UGC-style close-up of hands showing off gummies" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=orisilver-199697">UGC-style close-up of hands showing off gummies</a></b><br><sub>Muse Video 2 · @OriSilver · 🔖 980</sub><br>A 25-second vertical, phone-style clip in which ringed hands open a pouch of creatine gummies in warm window light, show the back label and stack three gummies on their fingertips. Made with Muse Video 2; the creator links their own write-up on prompting it.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/msjiaozhu/status/2134502568089018453"><img src="https://pbs.twimg.com/amplify_video_thumb/2134502519510573056/img/CWlsE8pmbJHXla6s?format=webp&amp;name=small" alt="Travel vlogger chats from a dusk viewpoint" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=msjiaozhu-018453">Travel vlogger chats from a dusk viewpoint</a></b><br><sub>Muse Video 2 · @msjiaozhu · 🔖 748 · <a href="https://x.com/msjiaozhu/status/2134502570999865361">prompt ↗</a></sub><br>A young woman talks to camera, turns to take in a river view at dusk and comes back smiling, keeping the same face and a Taiwanese accent. A 30-second Muse Video 2 generation with the prompt in the comments.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/7998l201/status/2106557061454803234"><img src="https://pbs.twimg.com/amplify_video_thumb/2106556785331224576/img/ODhqrrJiEZXk56jd?format=webp&amp;name=small" alt="Doorway Shoe-Buckle Moment Ending in a Forehead Kiss" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-803234">Doorway Shoe-Buckle Moment Ending in a Forehead Kiss</a></b><br><sub>Muse Video · @7998l201 · 🔖 720 · <a href="https://x.com/7998l201/status/2106557061454803234">prompt ↗</a></sub><br>A woman hops at the front door, fighting a heel strap, until her partner kneels to fasten it and she leans down to kiss him. A 10-second vertical take from Muse, prompted as the boyfriend&#x27;s point of view, with the full Chinese prompt in the post.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/SUOHA_AI/status/2134569983120212199"><img src="https://pbs.twimg.com/amplify_video_thumb/2134566936260313088/img/vxPf3UHG7JlVZCKM?format=webp&amp;name=small" alt="Side-street vlog shots from two Muse generations" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=suoha_ai-212199">Side-street vlog shots from two Muse generations</a></b><br><sub>Muse Video 2 · @SUOHA_AI · 🔖 408</sub><br>A stacked comparison of the earlier Muse Video (top) and Muse Video 2 (bottom) on an unchanged prompt with a different lead: a young woman wanders side streets with a drink in a 30-second cut. The creator finds face, outfit and props far steadier on the newer model.</td><td width="50%" valign="top"><a href="https://x.com/DDJCXX/status/2134891617249292529"><img src="https://pbs.twimg.com/amplify_video_thumb/2134886410205446145/img/SKCvdouM-47PWwX4?format=webp&amp;name=small" alt="Glossy versus imperfect takes of one car monologue" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ddjcxx-292529">Glossy versus imperfect takes of one car monologue</a></b><br><sub>Muse Video 2 · @DDJCXX · 🔖 198</sub><br>Two text-only Muse Video 2 takes of the same spoken line sit side by side: a polished beauty shot from the usual cinematic wording and a dim, tired, phone-like shot from a prompt that asks for flaws. The formula is in the creator&#x27;s linked article.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/leaf_sanren/status/2116479544127300077"><img src="https://pbs.twimg.com/amplify_video_thumb/2116468567508217856/img/2oPUxlmkmJvSs--v?format=webp&amp;name=small" alt="Unpolished car selfie vlog made to feel real" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leaf_sanren-300077">Unpolished car selfie vlog made to feel real</a></b><br><sub>Muse Video · @leaf_sanren · 🔖 184 · <a href="https://x.com/leaf_sanren/status/2116479544127300077">prompt ↗</a></sub><br>A shaggy-haired man in a green hoodie smiles shyly at his phone in a passenger seat as the street slides by. Working from a Douyin clip, the creator had Muse make a deliberately bad selfie still and then animate it, and posted both prompts.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/7998l201/status/2105680036309483529"><img src="https://pbs.twimg.com/amplify_video_thumb/2105679642275495936/img/X3AcGfpWk4Etxlbd?format=webp&amp;name=small" alt="Cosy Late-Night Crayfish Date on the Sofa" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-483529">Cosy Late-Night Crayfish Date on the Sofa</a></b><br><sub>Muse Video · @7998l201 · 🔖 143 · <a href="https://x.com/7998l201/status/2105680036309483529">prompt ↗</a></sub><br>A woman in an oversized T-shirt pulls her partner to the sofa, peels crayfish for him, jokes around and leans in, all in warm phone-camera footage. Generated with Muse as a vertical sequel that ends on a spoken line.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/7998l201/status/2106398601324978451"><img src="https://pbs.twimg.com/amplify_video_thumb/2106398427294932993/img/Ep9DqyHcx7_8W4Ak?format=webp&amp;name=small" alt="Morning POV of fixing her misbuttoned shirt" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-978451">Morning POV of fixing her misbuttoned shirt</a></b><br><sub>Muse Video · @7998l201 · 🔖 106 · <a href="https://x.com/7998l201/status/2106398601324978451">prompt ↗</a></sub><br>A single handheld 10-second take from her partner&#x27;s point of view: a young woman in an oversized white shirt has a wrong button redone, then leans in to kiss his cheek. Made with Muse from a second-by-second Chinese prompt.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/7998l201/status/2106185393574203745"><img src="https://pbs.twimg.com/amplify_video_thumb/2106184663991820288/img/sTHDJpfetjzlHngP?format=webp&amp;name=small" alt="Flirty shared-umbrella moment on a rainy street" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-203745">Flirty shared-umbrella moment on a rainy street</a></b><br><sub>Muse Video · @7998l201 · 🔖 35 · <a href="https://x.com/7998l201/status/2106185393574203745">prompt ↗</a></sub><br>A vertical, phone-style shot of a woman crowding under a shared umbrella, wiping rain from her date&#x27;s face and then dashing off laughing. Muse made it from text alone, using a second-by-second Chinese script with camera and sound notes.</td>
</tr>
</table>

[All 16 in Talking, UGC and Vlogs →](https://li-evan.github.io/awesome-ai-video-prompts/?m=muse-video&c=ugc)

### 📜 History and Documentary

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/leaf_sanren/status/2115780679669858611"><img src="https://pbs.twimg.com/amplify_video_thumb/2115779867879108609/img/T9Y4DAPoTw-ehh5Q?format=webp&amp;name=small" alt="Yak and red-robed walker on a Tibetan lane" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leaf_sanren-858611">Yak and red-robed walker on a Tibetan lane</a></b><br><sub>Muse Video · @leaf_sanren · 🔖 50 · <a href="https://x.com/leaf_sanren/status/2115780679669858611">prompt ↗</a></sub><br>A handheld follow shot moves along a wet flagstone lane strung with prayer flags, a yak ambling beside a robed walker under snowy peaks, made with Muse. The creator worked the style backwards from popular Douyin clips and shares two complete prompts.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/7998l201/status/2105634195863457928"><img src="https://pbs.twimg.com/amplify_video_thumb/2105633414774951936/img/Rf_ezkMyRL1KXCVx?format=webp&amp;name=small" alt="Painted Tang poet gazing from a city tower" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-457928">Painted Tang poet gazing from a city tower</a></b><br><sub>Muse Video · @7998l201 · 🔖 30 · <a href="https://x.com/7998l201/status/2105634195863457928">prompt ↗</a></sub><br>A robed scholar looks from an old tower over the river, reeds and ruined palaces as a storm gathers, following a classic Tang poem. Generated with Muse from a text prompt in five ten-second parts.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/zhu185178/status/2116558883405853182"><img src="https://pbs.twimg.com/amplify_video_thumb/2116558358933327872/img/h_0Te4n3e2AHTYtP?format=webp&amp;name=small" alt="Song Dynasty Street Life From a Famous Scroll" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=zhu185178-853182">Song Dynasty Street Life From a Famous Scroll</a></b><br><sub>Muse Video · @zhu185178 · 🔖 337</sub><br>Dockside porters, a busy arched bridge and packed shop streets reimagine Northern Song daily life as photoreal footage, based on the Qingming Festival scroll. The creator made it with Muse.</td><td width="50%" valign="top"><a href="https://x.com/PixelAigc/status/2106621355865133102"><img src="https://pbs.twimg.com/amplify_video_thumb/2106621271597551616/img/Idm18Yi071jFRdvH?format=webp&amp;name=small" alt="Li Bai raises his cup at a Tang banquet" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pixelaigc-133102">Li Bai raises his cup at a Tang banquet</a></b><br><sub>Muse Video · @PixelAigc · 🔖 45 · <a href="https://x.com/PixelAigc/status/2106621355865133102">prompt ↗</a></sub><br>A 45-second live-action-style staging of Li Bai&#x27;s poem Invitation to Wine, with a crowded lantern-lit feast, changing shot sizes and a toast toward the night sky. Muse generated it from a short Chinese prompt.</td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/techhalla/status/2133323010308477261"><img src="https://pbs.twimg.com/media/HZsXFTDWUAAKysv?format=webp&amp;name=small" alt="Multi-camera band video lip-synced from separate stems" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=techhalla-477261">Multi-camera band video lip-synced from separate stems</a></b><br><sub>Muse Video 2 · @techhalla · 🔖 523</sub><br>A roughly six-minute how-to built around a retro suburban band video, where each player performs to a separate audio track between home scenes and kids on bikes. Eight angle-specific start frames came from one group shot, and five-second clips were chained end to end.</td><td width="50%" valign="top"><a href="https://x.com/li9292/status/2105727318291341602"><img src="https://pbs.twimg.com/amplify_video_thumb/2105727270090407936/img/RiQaLXxnXv3_ilPO?format=webp&amp;name=small" alt="Magazine-layout lookbook MV with rapid outfit changes" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=li9292-341602">Magazine-layout lookbook MV with rapid outfit changes</a></b><br><sub>Muse Video · @li9292 · 🔖 33 · <a href="https://x.com/li9292/status/2105727318291341602">prompt ↗</a></sub><br>One woman stays centred while outfits, poses and bold magazine typography swap on the beat, from a ONE HIT cover to a tailored-suit page. Muse made it from reference images and a second-by-second Chinese prompt.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/cgnot996/status/2108157846005350754"><img src="https://pbs.twimg.com/amplify_video_thumb/2108154098436681728/img/tXmcL2f0oA4hcPgh?format=webp&amp;name=small" alt="Ink-wash music video retelling the Xuandi legend" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cgnot996-350754">Ink-wash music video retelling the Xuandi legend</a></b><br><sub>Muse Video · @cgnot996 · 🔖 19</sub><br>A watercolor-and-ink music video for the song Xuandi Gong, moving through festive street life and a snake-riding figure above the clouds, rooted in a Jingzhou legend. An agent ran Claude Opus 5.5 to direct it, while Muse generated the pictures and animation.</td><td width="50%" valign="top"><a href="https://x.com/29meat_ai/status/2115038221801570564"><img src="https://pbs.twimg.com/amplify_video_thumb/2115037823107735552/img/vc_9BFT_XoWYxtCu?format=webp&amp;name=small" alt="Anime stage dance with code-added camerawork and lights" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=29meat_ai-570564">Anime stage dance with code-added camerawork and lights</a></b><br><sub>Muse Video · @29meat_ai · 🔖 820</sub><br>An anime girl in a white jacket dances under purple stage light, then splits into mirrored copies amid laser lines and a giant title card. GPT Image 2.5 drew her, Muse animated the dance, and Opus 5.5 was asked to max out the camera moves and sound.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/li9292/status/2105706754474639671"><img src="https://pbs.twimg.com/amplify_video_thumb/2105706675432747009/img/Xw51-_2HwOSZ1K7p?format=webp&amp;name=small" alt="Phone-camera dance take with deliberate imperfections" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=li9292-639671">Phone-camera dance take with deliberate imperfections</a></b><br><sub>Muse Video · @li9292 · 🔖 37 · <a href="https://x.com/li9292/status/2105706754474639671">prompt ↗</a></sub><br>A woman hits beat-timed poses in a plain room with a pale wall and wooden floor, as if filmed on a propped-up phone. Muse made it from a Chinese prompt that times each pose and asks for sensor noise, motion blur and exposure drift.</td><td width="50%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vastxie-844198">Ink-wash long take with a red umbrella</a></b><br><sub>Muse Video 2 · @vastxie · 🔖 275 · <a href="https://x.com/vastxie/status/2133357705024942120">prompt ↗</a></sub><br>Muse Video 2 (top, 30 seconds) and Kling 4.5 (bottom, 45 seconds) paint the same unbroken ink-painting journey without any reference image, following a figure under a red umbrella past cliffs, bridges and waterfalls. The full prompt is in the replies.</td><td width="50%" valign="top"><a href="https://x.com/henrydaubrez/status/2133698122790695369"><img src="https://pbs.twimg.com/amplify_video_thumb/2133698005182373888/img/GZAZVM7LoEhy5dtI?format=webp&amp;name=small" alt="Full 360 turn inside a cluttered radio workshop" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=henrydaubrez-695369">Full 360 turn inside a cluttered radio workshop</a></b><br><sub>Muse Video · @henrydaubrez · 🔖 126</sub><br>A Muse Video test from the creator&#x27;s project Junkyard King: given a few reference angles of the shop, the camera swings round a room stacked with old radios and TVs and returns to its opening view, with props and layout holding all the way.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/voidJan/status/2108198418728595864"><img src="https://pbs.twimg.com/amplify_video_thumb/2108196805137883138/img/EASTDVjoMDJbn0cf?format=webp&amp;name=small" alt="Starry Night Comes Alive in Flowing Impasto" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=voidjan-595864">Starry Night Comes Alive in Flowing Impasto</a></b><br><sub>Muse Video · @voidJan · 🔖 79 · <a href="https://x.com/voidJan/status/2108198418728595864">prompt ↗</a></sub><br>A Van Gogh-style village road and rooftops drift under a churning blue sky before the shot settles on the original Starry Night with a caption. The creator made it with Muse from a short style prompt.</td><td width="50%" valign="top"><a href="https://x.com/andyfeng2016/status/2133435605774389670"><img src="https://pbs.twimg.com/amplify_video_thumb/2133434116909789184/img/QXF8Z4r_aInaYfxO?format=webp&amp;name=small" alt="One ink drop unfolds into Chinese scenery" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=andyfeng2016-389670">One ink drop unfolds into Chinese scenery</a></b><br><sub>Muse Video · @andyfeng2016 · 🔖 12</sub><br>Ink spreads on paper into rivers and peaks, a koi painted on a porcelain plate reappears among silk embroidery, a lantern festival glows and a golden dragon sweeps over night mountains. The creator says a single sentence got Muse to make all 30 seconds, transitions included.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/7998l201/status/2106699139908276470"><img src="https://pbs.twimg.com/amplify_video_thumb/2106698860794138624/img/eL5IyT_V2mJtO2TZ?format=webp&amp;name=small" alt="Whip pans carry two travellers across Chinese landscapes" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-276470">Whip pans carry two travellers across Chinese landscapes</a></b><br><sub>Muse Video · @7998l201 · 🔖 1</sub><br>A costumed pair runs from icy peaks into a bamboo-lined water town and on to a Dunhuang-style desert. Three 10-second Muse clips were joined with whip-pan transitions.</td><td width="50%"></td>
</tr>
</table>

### 🎮 Games and Characters

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kevin_t_ngo/status/2133594565752021034"><img src="https://pbs.twimg.com/amplify_video_thumb/2133592769004544001/img/iGPW4bUaKbnD7uKi?format=webp&amp;name=small" alt="Video model concepts rebuilt as real game effects" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kevin_t_ngo-021034">Video model concepts rebuilt as real game effects</a></b><br><sub>Muse Video 2 · @kevin_t_ngo · 🔖 2.1k</sub><br>Portal rings with lightning, a cracking lava cube and creeping vines appear side by side: Muse Video 2 drafted each effect on the left, and Astra 6.3 recreated it on the right as a game-ready version.</td><td width="50%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/osu7u/status/2134230798459159003"><img src="https://pbs.twimg.com/amplify_video_thumb/2134230770134953984/img/8SpxrqtifrAQBa8N?format=webp&amp;name=small" alt="Woman stamps a giant smiley into fresh snow" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=osu7u-159003">Woman stamps a giant smiley into fresh snow</a></b><br><sub>Muse Video 2 · @osu7u · 🔖 1.6k</sub><br>With the jitter of phone footage, a woman traces a giant smiley into park snow with her boot, then tumbles onto her back. The poster rebuilt an Instagram reel idea in Muse Video 2, starting from a ChatGPT-generated first frame.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/7998l201/status/2106735739107258714"><img src="https://pbs.twimg.com/amplify_video_thumb/2106735647520399360/img/lqgcTgvEBj1Yun5w?format=webp&amp;name=small" alt="POV dance ends with a bump into the doorframe" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-258714">POV dance ends with a bump into the doorframe</a></b><br><sub>Muse Video · @7998l201 · 🔖 46 · <a href="https://x.com/7998l201/status/2106735739107258714">prompt ↗</a></sub><br>Seen through her partner&#x27;s eyes, a young woman dances in a cozy bedroom, spins into the door frame, clutches her forehead and leans in to pout. Muse made the ten-second single take from a beat-by-beat prompt.</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/7998l201/status/2106643634095624466"><img src="https://pbs.twimg.com/amplify_video_thumb/2106643480743456768/img/tL1O9g1joG9s0g9M?format=webp&amp;name=small" alt="Jealous girlfriend competes with a neighbour&#x27;s retriever" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-624466">Jealous girlfriend competes with a neighbour&#x27;s retriever</a></b><br><sub>Muse Video · @7998l201 · 🔖 6 · <a href="https://x.com/7998l201/status/2106643634095624466">prompt ↗</a></sub><br>From the boyfriend&#x27;s viewpoint, she frowns at a golden retriever, clings to his arm and then walks him off smiling. Muse generated the vertical 10-second skit from a prompt with timed beats, a handheld phone look and a list of things to avoid.</td><td width="50%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/genel_ai/status/2119356659877191832"><img src="https://pbs.twimg.com/amplify_video_thumb/2119351277583007744/img/ey5Cp_zQbZU08gBK?format=webp&amp;name=small" alt="Office walk staged from floor plan and previz" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=genel_ai-191832">Office walk staged from floor plan and previz</a></b><br><sub>Muse Video · @genel_ai · 🔖 354 · <a href="https://x.com/genel_ai/status/2119356662226223529">prompt ↗</a></sub><br>A woman walks into a busy office while the grey Blender previz that fixed the layout plays above. Muse built the previz from a floor plan, Muse Video animated between its first and last frames, and Kling 4.0 swapped the person.</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/7998l201/status/2106730824448217177"><img src="https://pbs.twimg.com/amplify_video_thumb/2106730564250439680/img/iiXB65PXgctJN4qb?format=webp&amp;name=small" alt="Courtyard hanfu dance recast with a new face" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-217177">Courtyard hanfu dance recast with a new face</a></b><br><sub>Muse Video · @7998l201 · 🔖 5 · <a href="https://x.com/7998l201/status/2106730824448217177">prompt ↗</a></sub><br>A woman in a flowing pale gown dances and spins among plum blossoms and marble railings. Muse took her face from a portrait and the outfit, setting, moves and camera from a reference clip.</td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
