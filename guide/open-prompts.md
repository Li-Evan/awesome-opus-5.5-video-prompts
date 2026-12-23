# Openly licensed official prompts

[← Back to the list](../README.md) · **English** · [简体中文](../zh-CN/guide/open-prompts.md)

Example prompts published by model makers under open licenses, grouped by model. Each keeps its source and license. [Licence texts](../licenses/README.md).

## Muse Video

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

## Gemini Omni

### Claymation explainer of protein folding

Subject, material, a constraint (no hands) and an accuracy demand in two lines; the notebook pairs it with high thinking.

```text
    claymation explainer of protein folding, everything is made out of clay,
    no hands, stop motion, accurate
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added. · [▶ Sample clip](https://storage.googleapis.com/generativeai-downloads/videos/omni_claymation_protein.mp4)</sub>

### Alphabet shown as 26 unusual objects

A structured brief: one item per letter, matching lower thirds, frame-level pacing and a music direction.

```text
    The video shows items of the alphabet. An unusual item starting with each
    letter is shown sitting on a table (like a Capybara for C, disco globe for D
    and Lava Lamp for L). Show 3 to 5 letters at the same time, then move to the
    next group. All 26 letters must be represented by 26 items with matching lower
    thirds displaying the letter. Rapid fire, roughly 9 frames per item at 24FPS.
    Accompanied by calm smooth music.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added. · [▶ Sample clip](https://storage.googleapis.com/generativeai-downloads/videos/omni_alphabet_stop_motion.mp4)</sub>

### Woman opens a yellow umbrella in snow

Bracketed timecodes split one continuous handheld shot into two beats.

```text
[0-3s] A continuous handheld shot of a woman in a red coat standing still on a snowy city sidewalk looking forward. [3-6s] She slowly opens a bright yellow umbrella as soft snowflakes fall around her.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added. · [▶ Sample clip](https://storage.googleapis.com/generativeai-downloads/videos/omni_woman_walking_timing.mp4)</sub>

### Vertical neon rain on a cyberpunk corner

Place, light, reflections and traffic, then the shot type; the 9:16 aspect ratio is also set in the API call.

```text
    A futuristic cyberpunk street corner at night with glowing neon rain, reflections on
    wet pavement, and flying vehicles passing overhead. Cinematic vertical establishing shot.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added. · [▶ Sample clip](https://storage.googleapis.com/generativeai-downloads/videos/omni_cyberpunk_street_portrait.mp4)</sub>

### Puppy wizard and goggled owl by a campfire

Assigns four reference images by order (two characters, two accessories) in plain language, with no special tags.

```text
    In a single unbroken scene around a twilight campfire in a forest, use the provided
    images as character and wardrobe references: the golden retriever puppy from the first
    reference image is wearing the starry blue wizard hat from the second reference image,
    and the brown owl from the third reference image is wearing the brass steampunk goggles
    from the fourth reference image. Both characters sit happily together as embers float
    into the evening sky. Do not use the reference images as literal starting frames.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Reference art framed as a painting in a study

Reference-to-video: reuse an image as a painting inside a new room and say it is not the first frame.

```text
A continuous handheld shot moving slowly through a cozy Victorian study with warm fireplace lighting. Hanging framed on the wooden wall is a painting depicting the exact scene from the reference image. Do not use the reference image as the literal starting frame.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Looping light transition inside a cavern

Passes the same image as both first and last frame so the light change can loop.

```text
Use the first image as the starting frame and the second image as the ending frame for a smooth continuous looping light transition inside the cavern.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Sports car slows for a waving traveler

Extends an earlier clip and brings in a new character from a reference image while restating the same camera position.

```text
[0-10s] The single continuous tracking shot continues unbroken from the exact same camera perspective behind the car. The silver sports car gently slows down near the shoulder of the road as the traveler from the reference image with her yellow backpack comes into view by the railing and waves cheerfully.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Recolor the car to metallic blue

Conversational edit: name the one change and ask to keep everything else the same.

```text
Change the car color to metallic blue. Keep everything else the same.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added.</sub>

### Style changes on every mirror touch

Second-turn edit keyed to an on-screen action, not timecodes; the first clip has her touching a mirror at 0:05, 0:07, 0:08 and 0:09.

```text
The style of the video changes every time the person touches the mirror
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added. · [▶ Sample clip](https://storage.googleapis.com/generativeai-downloads/videos/omni_mirror_reflection_turn2.mp4)</sub>

### Pixel robot raises its lantern

Image-to-video on a generated pixel-art still: ask only for the gesture and the drifting particles.

```text
Animate the robot raising its lantern high as shimmering crystal dust swirls gently around the cavern.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added. · [▶ Sample clip](https://storage.googleapis.com/generativeai-downloads/videos/omni_robot_raising_lantern.mp4)</sub>

### Quiet campfire with no speech or text

States unwanted speech and on-screen text as plain 'No ...' sentences inside the prompt.

```text
A peaceful campfire glowing softly in a misty forest at dusk. No dialogue or voiceover. No text overlay on screen.
```

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · © 2026 Google LLC; prompt strings copied unchanged from the notebook's code cells (code indentation kept, leading and trailing blank lines dropped; strings split across code lines are joined), Chinese translations added. · [▶ Sample clip](https://storage.googleapis.com/generativeai-downloads/videos/omni_campfire_misty_forest.mp4)</sub>

## Veo

### Garden gnome sings a pop song

Shortest text-to-video recipe: who, what sound they make and where, in one line (the notebook runs it at 16:9, 6 s, audio on).

```text
a garden gnome singing a pop song in a whimsical outdoor garden
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_video_generation.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Potter praises a bowl on the wheel

A colon after 'remarks' puts a spoken line inside an action shot; generated 9:16 with audio on Veo 3.1 Fast.

```text
sculpting a bowl on a pottery wheel while the person sculpting remarks: wow, I love this one
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_video_generation.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### White chair spins and turns purple

Ties a color change to one 360-degree rotation, so the transformation has a clear start, path and end (Veo 3.1 Lite).

```text
A sleek, modern white swivel chair begins to rotate smoothly in a full 360-degree circle. As it spins, a vibrant purple glow gradually washes over the fabric, transitioning the chair from pure white to a deep royal purple by the time it completes its rotation.
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_video_generation.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Zoom out over a flower field

Image-to-video: the still already gives the scene, so the prompt only asks for a camera move and the music.

```text
zoom out of the flower field, play whimsical music
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_video_generation.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Glass of milk placed beside cookies

First-and-last-frame control: a cookie still and a cookies-with-milk still are the endpoints; the text describes the action between them.

```text
a hand reaches in and places a glass of milk next to the plate of cookies
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_advanced_controls.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Chipmunk climbs down to join a rabbit

Interpolation between two forest stills: name the character, the path it takes and where it ends up.

```text
the chipmunk climbs down the tree to sit next to the rabbit
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_advanced_controls.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Butterfly lands on a flower

Video extension: describe only what happens next in the existing clip (a 7-second continuation of a red-flower video).

```text
a butterfly flies in and lands on the flower
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_advanced_controls.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Two people chat over coffee

Two subject reference images keep both people consistent; the text adds the setting, the action and the conversation topic.

```text
a woman and a man drinking a cup of coffee in a cafe, chatting about the new restaurant around the block
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_reference_to_video.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Corgi jumps onto the couch to read

A single scene reference fixes the living room while the text introduces a new character and a chain of actions.

```text
a Corgi walks around in a living room, then jumps on the couch and starts reading a book on the coffee table
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_reference_to_video.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Vase of flowers set on a kitchen table

A product reference image keeps the vase consistent while someone carries it in and sets it down.

```text
a person walks in carrying a vase full of flowers and places the vase on a kitchen table
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_reference_to_video.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Woman wheels a blue suitcase through flowers

Combines scene, product and person references, then uses a shot size to frame them together.

```text
a wide shot of a woman wheeling a blue suitcase through a flower field
```

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_reference_to_video.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · © Google LLC; prompt strings copied unchanged from the notebooks' code cells (surrounding blank lines dropped), Chinese translations added.</sub>

### Shaman portrait with a mechanical owl

Dense subject description: skin, clothing, props and a companion together make one very specific character.

```text
"A hyper-realistic, cinematic portrait of a wise, androgynous shaman of
indeterminate age. Their weathered skin is etched with intricate, bioluminescent
circuit-like tattoos that pulse with a soft, cyan light. They are draped in
ceremonial robes woven from dark moss and shimmering, metallic fiber-optic
threads. In one hand, they hold a gnarled wooden staff entwined with glowing
energy conduits and topped with a floating, crystalline artifact. Perched on
their shoulder is a small, mechanical owl with holographic wings and camera-lens
eyes that blink with a soft, red light. Their expression is serene and ancient,
eyes holding a deep, knowing look"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#subject) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Gloved hand extracts a hidden data chip

Sequences actions and an emotional turn: a careful cut, the extraction, then an off-screen creak that flips calm into alarm.

```text
"A gloved hand carefully slices open the spine of an ancient, leather-bound book
with a scalpel. The hand then delicately extracts a tiny, metallic data chip
hidden within the binding. The character's eyes, previously focused and calm,
widen in a flash of alarm as a floorboard creaks off-screen. They quickly palm
the chip, their head snapping up to scan the dimly lit room, their body tense
and listening for any other sound"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#action) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Rainy street of giant glowing mushrooms

World-building in one scene: place, light source, reflections and the only sounds you hear.

```text
"The scene is a rain-slicked, crumbling street in a forgotten city, shrouded in
perpetual twilight. Giant, bioluminescent mushrooms have sprouted from the
cracked asphalt, casting an eerie, pulsating green and purple glow onto the
decaying facades of skeletal skyscrapers. A gentle, constant rain creates
shimmering reflections in the puddles below, and the only sounds are the soft
patter of rain and a low, otherworldly hum from the glowing fungi"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#scene-or-context) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Bird's-eye view of a hedge maze

Names the camera angle first, then adds one contrasting detail, a red coat, so the eye has a target.

```text
"A bird's-eye view of a vast, intricate maze made of high green hedges. A lone
figure in a red coat is visible, moving through the labyrinthine paths below"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#camera-angles) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Slow zoom into an ancient compass

Writes the zoom from its starting frame to its ending frame, so the camera move has a clear destination.

```text
"A slow, dramatic zoom in on a mysterious, ancient compass lying on a dusty map.
The camera starts wide, showing the map and a flickering candle, then smoothly
zooms in until the intricate, glowing symbols on the compass face fill the
entire frame"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#camera-movements) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Rack focus from a bullet casing to a witness

Rack focus: name the foreground object, the background subject and the direction focus travels.

```text
"A medium shot of a detective's hand in the foreground, holding a single, spent
bullet casing. The camera then performs a slow rack focus, shifting from the
casing to reveal the anxious face of a witness in the background, now in sharp
focus"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#lens-and-optical-effects) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### City skyline time-lapse from day to night

States that the camera is static, then lists what changes over time: sun, shadows, city lights and traffic.

```text
"A time-lapse of a bustling city skyline as day transitions to night. The camera
is static. Watch as the sun sets, casting long shadows, and the city lights
begin to twinkle on, with streaks of car headlights moving along the streets
below"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#temporal-elements) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Detective questions a sweating informant

Two speakers with lines written after colons, plus the only ambient sounds to set the tension.

```text
"A medium shot in a dimly lit interrogation room. The seasoned detective says:
Your story has holes. The nervous informant, sweating under a single bare bulb,
replies: I'm telling you everything I know. The only other sounds are the slow,
rhythmic ticking of a wall clock and the faint sound of rain against the window"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#audio) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Jump-cut outfit changes in place

Jump-cut effect: say what stays locked (background, framing, light) and what changes on every cut.

```text
"A person sitting in the same position but wearing different outfits, with sharp
jump cuts between each outfit change. The background should stay static and the
person should reappear instantly in the new outfit, creating a fast-paced,
rhythmic jump cut effect. The lighting and framing should remain consistent to
emphasize the sudden changes"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#cinematic-terms) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Stylized oak tree in a strong wind

Pair with the negative prompt 'urban background, man-made structures, dark, stormy, or threatening atmosphere': list unwanted things instead of writing 'no' or 'don't'.

```text
Generate a short, stylized animation of a large, solitary oak tree with leaves blowing vigorously in a strong wind. The tree should have a slightly exaggerated, whimsical form, with dynamic, flowing branches. The leaves should display a variety of autumn colors, swirling and dancing in the wind. The animation should feature a gentle, atmospheric soundtrack and use a warm, inviting color palette.
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#negative-prompts) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Historian Clara finds a clue in a Paris archive

Reusable character and voice block: paste it unchanged into every scene prompt and keep the same seed (scene 1 of 3).

```text
"A medium shot, with the camera slowly dollying forward in a dimly lit, grand
Parisian archive. Dust motes dance in a single beam of light from a high window.
Clara, a historian in her early 30s, with observant, dark brown
eyes that hold a quiet intensity. She has chin-length, black hair styled in a
classic bob. She is dressed in a sophisticated, dark navy-blue
wool coat, with a silk scarf patterned with subtle gold and cream designs tied
around her neck. She stands before a large, ancient wooden table, carefully
turning the fragile, yellowed page of a massive, leather-bound book. Her
expression is one of deep concentration. In a voice that is crisp
and clear, with a thoughtful, analytical tone and a standard American
accent, Clara says: It has to be here"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/best-practice#achieve-character-and-voice-consistency) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

### Drone-like rise revealing a wide landscape

Image-to-video: the source still (a blue pickup before sunflowers) already sets subject and style, so the prompt only moves the camera.

```text
"A sweeping drone-like aerial view starting from ground level and rising to
reveal the entire landscape in epic proportions"
```

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/best-practice#direct-camera-movement) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · © Google, Google Cloud documentation; prompts copied unchanged from the pages' code blocks and tables (the docs' quotation marks kept), Chinese translations added. Google licenses page text under CC BY 4.0 and code samples under Apache 2.0, and most of these prompts sit in code blocks.</sub>

## Wan

### Tiny sailboat fighting a storm

One subject, then storm details stacked around it, ending with a push-in and a close-up.

```text
狂风巨浪的大海，镜头缓缓推进，一艘渺小的帆船在汹涌的波涛中挣扎漂荡。海面上白沫翻滚，帆船时隐时现，仿佛随时可能被巨浪吞噬。天空乌云密布，雷声轰鸣，海鸥在空中盘旋尖叫。帆船上的人们紧紧抓住缆绳，努力保持平衡。画面风格写实，充满紧张和动感。近景特写，强调风浪的冲击力和帆船的摇晃
```

<details><summary>English translation</summary>

```text
A sea with raging winds and giant waves, the camera slowly pushes in, a tiny sailboat struggles and drifts among the surging swells. White foam churns across the surface, and the sailboat keeps vanishing and reappearing, as if it could be swallowed by a huge wave at any moment. The sky is thick with dark clouds, thunder rumbles, and seagulls circle and screech in the air. The people on the sailboat cling tightly to the ropes, struggling to keep their balance. Realistic visual style, full of tension and movement. Tight close-up, emphasizing the impact of the wind and waves and the rocking of the sailboat.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L6) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/txt2vid/out_video.mp4)</sub>

### Off-road radio call, extended from a first frame

Describes the man and the dusty car already in the first frame, then moves the camera to his face.

```text
纪实摄影风格，前景是一位中国越野爱好者坐在越野车上，手持车载电台正在进行通联。他五官清晰，表情专注，眼神坚定地望向前方。越野车停在户外，车身略显脏污，显示出经历过的艰难路况。镜头从车外缓缓拉近，最后定格在人物的面部特写上，展现出他的坚定与热情。中景到近景，动态镜头运镜。
```

<details><summary>English translation</summary>

```text
Documentary photography style, in the foreground a Chinese off-road enthusiast sits in an off-road vehicle, holding a vehicle-mounted radio and making radio contact. His facial features are distinct, his expression focused, his eyes gazing resolutely ahead. The off-road vehicle is parked outdoors, its body somewhat dirty, showing the rough road conditions it has been through. The camera slowly moves in from outside the vehicle and finally freezes on a close-up of his face, showing his determination and passion. Medium shot to medium close-up, dynamic camera movement.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_pipeline.sh#L3) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/firstframe/out_video.mp4)</sub>

### Golden phoenix over a neon city

Inpainting: the new creature is described in detail, then how the city below reacts to it.

```text
一只巨大的金色凤凰从繁华的城市上空展翅飞过，羽毛如火焰般璀璨，闪烁着温暖的光辉，翅膀雄伟地展开。凤凰高昂着头，目光炯炯，轻轻扇动翅膀，散发出淡淡的光芒。下方是熙熙攘攘的市中心，人群惊叹，车水马龙，红蓝两色的霓虹灯在夜空下闪烁。镜头俯视城市街道，捕捉这一壮丽的景象，营造出既神秘又辉煌的氛围。
```

<details><summary>English translation</summary>

```text
A giant golden phoenix spreads its wings and flies over a bustling city, its feathers as dazzling as flames, shimmering with a warm radiance, its wings majestically unfurled. The phoenix holds its head high, its eyes bright and piercing, gently beating its wings and giving off a faint glow. Below is a teeming city center, where the crowds gasp in awe, traffic streams endlessly, and red and blue neon lights flash beneath the night sky. The camera looks down on the city streets, capturing this magnificent sight and creating an atmosphere that is both mysterious and glorious.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L12) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/inpainting/out_video.mp4)</sub>

### Xi'an city wall rebuilt as ancient Chang'an

Outpainting that chains a transformation: style, drone view, a trigger moment, then a wide-to-close move.

```text
赛博朋克风格，无人机俯瞰视角下的现代西安城墙，镜头穿过永宁门时泛起金色涟漪，城墙砖块化作数据流重组为唐代长安城。周围的街道上流动的人群和飞驰的机械交通工具交织在一起，现代与古代的交融，城墙上的灯光闪烁，形成时空隧道的效果。全息投影技术展现历史变迁，粒子重组特效细腻逼真。大远景逐渐过渡到特写，聚焦于城门特效。
```

<details><summary>English translation</summary>

```text
Cyberpunk style, the modern Xi'an City Wall seen from a drone's bird's-eye view; as the camera passes through Yongning Gate, golden ripples spread, and the bricks of the wall turn into data streams that reassemble into the Tang-dynasty city of Chang'an. On the surrounding streets, flowing crowds and speeding mechanical vehicles interweave, a fusion of the modern and the ancient, and the lights on the city wall flicker, forming a time-tunnel effect. Holographic projection technology presents the changes of history, and the particle reassembly effects are delicate and lifelike. An extreme long shot gradually transitions to a close-up, focusing on the city gate effects.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L15) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/outpainting/out_video.mp4)</sub>

### Cherry tomato splashing into milk

Locks one instant with slow motion, red-on-white contrast, a plain backdrop and a top-down view.

```text
纪实摄影风格，一颗鲜红的小番茄缓缓落入盛着牛奶的玻璃杯中，溅起晶莹的水花。画面以慢镜头捕捉这一瞬间，水花在空中绽放，形成美丽的弧线。玻璃杯中的牛奶纯白，番茄的鲜红与之形成鲜明对比。背景简洁，突出主体。近景特写，垂直俯视视角，展现细节之美。
```

<details><summary>English translation</summary>

```text
Documentary photography style, a bright red cherry tomato slowly drops into a glass filled with milk, kicking up a glistening splash. The footage captures this instant in slow motion, the splash blooming in midair and forming beautiful arcs. The milk in the glass is pure white, and the bright red of the tomato stands in sharp contrast to it. A simple, clean background makes the subject stand out. Tight close-up, straight top-down view, showing the beauty of the details.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L21) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/flow/out_video.mp4)</sub>

### Colourising a smiling girl among autumn leaves

For colourising grey footage the prompt names every colour, from the yellow dress to the red leaves.

```text
镜头缓缓向右平移，身穿淡黄色坎肩长裙的长发女孩面对镜头露出灿烂的漏齿微笑。她的长发随风轻扬，眼神明亮而充满活力。背景是秋天红色和黄色的树叶，阳光透过树叶的缝隙洒下斑驳光影，营造出温馨自然的氛围。画面风格清新自然，仿佛夏日午后的一抹清凉。中景人像，强调自然光效和细腻的皮肤质感。
```

<details><summary>English translation</summary>

```text
The camera slowly trucks to the right as a long-haired girl in a pale yellow sleeveless long dress faces the camera and flashes a radiant, toothy smile. Her long hair lifts gently in the wind, and her eyes are bright and full of vitality. The background is red and yellow autumn leaves, with sunlight filtering through gaps in the foliage and casting dappled light and shadow, creating a warm, natural atmosphere. The visual style is fresh and natural, like a touch of coolness on a summer afternoon. Medium-shot portrait, emphasizing natural lighting effects and delicate skin texture.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L24) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/gray/out_video.mp4)</sub>

### Family party under the palm trees

A pose video drives the movement, so the text covers who is there, what each age group does and the light.

```text
在一个热带的庆祝派对上，一家人围坐在椰子树下的长桌旁。桌上摆满了异国风味的美食。长辈们愉悦地交谈，年轻人兴奋地举杯碰撞，孩子们在沙滩上欢乐奔跑。背景中是湛蓝的海洋和明亮的阳光，营造出轻松的气氛。镜头以动态中景捕捉每个开心的瞬间，温暖的阳光映照着他们幸福的面庞。
```

<details><summary>English translation</summary>

```text
At a tropical celebration party, a family sits around a long table under the coconut palms. The table is laden with exotic delicacies. The elders chat happily, the young people excitedly raise and clink their glasses, and the children run joyfully on the beach. In the background are the azure ocean and bright sunshine, creating a relaxed mood. The camera captures every happy moment in dynamic medium shots, with warm sunlight shining on their blissful faces.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L27) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/pose/out_video.mp4)</sub>

### Parent bird feeding its chick at the nest

Tells the actions as an ordered sequence with a fixed camera, which suits box-layout control.

```text
视频展示了一只成鸟在树枝上的巢中喂养它的幼鸟。成鸟在喂食的过程中，幼鸟张开嘴巴等待食物。随后，成鸟飞走，幼鸟继续等待。成鸟再次飞回，带回食物喂养幼鸟。整个视频的拍摄角度固定，聚焦于巢穴和鸟类的互动，背景是模糊的绿色植被，强调了鸟类的自然行为和生态环境。
```

<details><summary>English translation</summary>

```text
The video shows an adult bird feeding its young in a nest on a tree branch. As the adult bird feeds them, the young open their mouths, waiting for food. Then the adult bird flies away, and the young keep waiting. The adult bird flies back again, bringing food to feed the young. The camera angle is fixed throughout the video, focusing on the nest and the interaction between the birds, with a blurred background of green vegetation, highlighting the birds' natural behavior and ecological environment.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L33) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/layout/out_video.mp4)</sub>

### Silver-haired elf elder waving in a palace

With a reference face, the text restates the key looks and adds the setting and an orbiting camera.

```text
视频展示了一位长着尖耳朵的老人，他有一头银白色的长发和小胡子，穿着一件色彩斑斓的长袍，内搭金色衬衫，散发出神秘与智慧的气息。背景为一个华丽宫殿的内部，金碧辉煌。灯光明亮，照亮他脸上的神采奕奕。摄像机旋转动态拍摄，捕捉老人轻松挥手的动作。
```

<details><summary>English translation</summary>

```text
The video shows an old man with pointed ears. He has long silver-white hair and a small mustache, and wears a multicolored long robe over a golden shirt, exuding an air of mystery and wisdom. The background is the interior of an ornate palace, gleaming with golden magnificence. The lighting is bright, illuminating the glowing vitality on his face. The camera rotates in a dynamic shot, capturing the old man's relaxed wave.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L36) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/face/out_video.mp4)</sub>

### Swap in a lavender-haired rider on the grassland

Names the outfit, the 3D-model look and a fixed camera so the swapped-in rider blends in.

```text
视频展示了一个人在宽阔的草原上骑马。他有淡紫色长发，穿着传统服饰白上衣黑裤子，动画建模画风，看起来像是在进行某种户外活动或者是在进行某种表演。背景是壮观的山脉云的天空，给人一种宁静而广阔的感觉。整个视频的拍摄角度是固定的，重点展示了骑手和他的马。
```

<details><summary>English translation</summary>

```text
The video shows a person riding a horse on a wide grassland. He has long light purple hair and wears traditional attire, a white top and black trousers, in a 3D-modeled animation art style, and he appears to be engaged in some kind of outdoor activity or giving some kind of performance. The background is spectacular mountain ranges and a sky with clouds, giving a sense of tranquility and vastness. The camera angle is fixed throughout the video, focusing on the rider and his horse.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L45) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0.</sub>

### Oil-painting woman puts on heart sunglasses

One small, clear action with one new prop, kept in a classic oil-painting look with a locked camera.

```text
古典油画风格，背景是一条河边，画面中央一位成熟优雅的女人，穿着长裙坐在椅子上。她双手从怀里取出打开的红色心形墨镜戴上。固定机位。
```

<details><summary>English translation</summary>

```text
Classical oil painting style, the background is a riverside, in the center of the frame a mature, elegant woman in a long dress sits on a chair. With both hands she takes a pair of unfolded red heart-shaped sunglasses from her bosom and puts them on. Static camera.
```

</details>

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L48) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · Prompts copied unchanged from the example commands. The two examples built on copyrighted characters are left out. © the VACE authors (Alibaba), Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/expand_anything/out_video.mp4)</sub>

### Little blue bird takes off (first and last frame)

With both end frames given, the text only describes the flight in between and the low camera angle.

```text
CG animation style, a small blue bird takes off from the ground, flapping its wings. The bird’s feathers are delicate, with a unique pattern on its chest. The background shows a blue sky with white clouds under bright sunshine. The camera follows the bird upward, capturing its flight and the vastness of the sky from a close-up, low-angle perspective.
```

<sub>[Wan 2.1 repository](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/README.md?plain=1#L433) · [Apache-2.0](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/LICENSE.txt) · Prompts copied unchanged from the README commands. Examples shared with Wan 2.2 are not repeated here. © the Wan team (Alibaba), Apache-2.0. · [▶ Sample clip](https://github.com/user-attachments/assets/d37c589f-4b0f-4aef-bbf8-be854bee78b2)</sub>

### Girl and a cartoon snake celebrate New Year

A multi-reference prompt that joins both subjects in one action, then adds festive props and light.

```text
在一个欢乐而充满节日气氛的场景中，穿着鲜艳红色春服的小女孩正与她的可爱卡通蛇嬉戏。她的春服上绣着金色吉祥图案，散发着喜庆的气息，脸上洋溢着灿烂的笑容。蛇身呈现出亮眼的绿色，形状圆润，宽大的眼睛让它显得既友善又幽默。小女孩欢快地用手轻轻抚摸着蛇的头部，共同享受着这温馨的时刻。周围五彩斑斓的灯笼和彩带装饰着环境，阳光透过洒在她们身上，营造出一个充满友爱与幸福的新年氛围。
```

<details><summary>English translation</summary>

```text
In a joyful scene filled with a festive atmosphere, a little girl in a bright red Spring Festival outfit is playing with her cute cartoon snake. Her Spring Festival outfit is embroidered with golden auspicious patterns, giving off a festive air, and her face is beaming with a radiant smile. The snake's body is an eye-catching green, round and plump in shape, and its wide eyes make it look both friendly and humorous. The little girl cheerfully and gently strokes the snake's head with her hand as they enjoy this heartwarming moment together. Colorful lanterns and ribbons decorate the surroundings, and sunlight streams through onto them, creating a New Year atmosphere full of affection and happiness.
```

</details>

<sub>[Wan 2.1 repository](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/README.md?plain=1#L518) · [Apache-2.0](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/LICENSE.txt) · Prompts copied unchanged from the README commands. Examples shared with Wan 2.2 are not repeated here. © the Wan team (Alibaba), Apache-2.0.</sub>

### Boxing cats under a stage spotlight

Subject, outfit, action and lighting in one sentence are enough for a quick text-to-video test.

```text
Two anthropomorphic cats in comfy boxing gear and bright gloves fight intensely on a spotlighted stage.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L147) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped). · [▶ Sample clip](https://github.com/user-attachments/assets/3fe3b273-2702-4297-855d-c040aebbc385)</sub>

### Cat in sunglasses on a surfboard

Image-to-video prompt that opens with the style, then covers subject, background, posture and shot size in order.

```text
Summer beach vacation style, a white cat wearing sunglasses sits on a surfboard. The fluffy-furred feline gazes directly at the camera with a relaxed expression. Blurred beach scenery forms the background featuring crystal-clear waters, distant green hills, and a blue sky dotted with white clouds. The cat assumes a naturally relaxed posture, as if savoring the sea breeze and warm sunlight. A close-up shot highlights the feline's intricate details and the refreshing atmosphere of the seaside.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L198) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped). · [▶ Sample clip](https://github.com/user-attachments/assets/0c9b1e36-6f3a-440b-8cb6-092a810c3136)</sub>

### Pose and audio driven singing

With an image, a pose video and an audio track doing the driving, the speech-to-video prompt only names the action.

```text
a person is singing
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L282) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Girl with two donkeys in tall grass

Wan's cinematic formula: lighting, shot size and composition tags first, then a concrete scene description.

```text
Edge lighting, medium close-up shot, daylight, left-heavy composition. A young girl around 11-12 years old sits in a field of tall grass, with two fluffy small donkeys standing behind her. She wears a simple floral dress with hair in twin braids, smiling innocently while cross-legged and gently touching wild flowers beside her. The sturdy donkeys have perked ears, curiously gazing toward the camera. Sunlight bathes the field, creating a warm natural atmosphere.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L54) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Overhead shot of a woman floating in dark water

Chinese tag preamble (time, light, angle, lens, colour), then a tilt-down that leads into the head turn.

```text
黎明，顶光，俯视角度拍摄，日光，长焦，中心构图，近景，高角度拍摄，荧光，柔光，冷色调，在昏暗的环境中，一个外国白人女子在水中仰面漂浮。俯拍近景镜头中，她有着棕色的短发，脸上有几颗雀斑。随着镜头下摇，她转过头来，面向右侧，水面上泛起一圈涟漪。虚化的背景一片漆黑，只有微弱的光线照亮了女子的脸庞和水面的一部分区域，水面呈现蓝色。女子穿着一件蓝色的吊带，肩膀裸露在外。
```

<details><summary>English translation</summary>

```text
Dawn, top light, shot from an overhead angle, daylight, telephoto lens, center composition, medium close-up, high-angle shot, fluorescent light, soft light, cool color tones, in a dim environment, a foreign white woman floats on her back in the water. In the overhead medium close-up, she has short brown hair and a few freckles on her face. As the camera tilts down, she turns her head to face the right, and a ring of ripples spreads across the water. The blurred background is pitch black, with only faint light illuminating the woman's face and part of the water's surface, which appears blue. The woman is wearing a blue camisole, her shoulders bare.
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L26) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Candlelit woman talking at a table

Over-the-shoulder firelight portrait that names hands, mouth and props so the gesture has something to act on.

```text
Right-heavy composition, warm colors, night time, firelight, over-the-shoulder angle. An eye-level close-up of a foreign woman indoors wearing brown clothes with colorful necklace and pink hat. She sits on a charcoal-gray chair, hands on black table, eyes looking left of camera while mouth moves and left hand gestures up/down. White candles with yellow flames sit on the table. Background shows black walls, with blurred black mesh shelf nearby and black crate containing dark items in front.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L56) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Two men struggle over a blue object

Image-to-video choreography: each camera move is tied to a change in what the people are doing.

```text
The camera captures two men fighting. They start lying on the ground, then the camera moves upward as they stand up. The camera shifts left, showing the man on the left holding a blue object while the man on the right tries to grab it, resulting in a fierce back-and-forth struggle.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L90) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Pull-back reveals two men on the stairs

Short image-to-video pattern: one camera move, one action, and who is on which side.

```text
The camera pulls back to show two foreign men walking up the stairs. The man on the left supports the man on the right with his right hand.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L95) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### A man's changing expressions while talking

For talking-head image-to-video, spell out the expression changes in order instead of describing the face.

```text
A man talks, his expression shifting from smiling to closing his eyes, reopening them, and finally smiling with closed eyes. His gestures are lively, making various hand motions while speaking.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L97) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Hand ruling a line on paper

Tutorial-style close-up: name the tool, the hand and the stroke so the motion stays physical.

```text
A close-up of someone measuring with a ruler and pen, drawing a straight line on paper with a black marker in their right hand.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L98) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Model car crossing a wooden board

Give the travel direction and the ground it crosses; the still image already supplies the look.

```text
A model car moves on a wooden board, traveling from right to left across grass and wooden structures.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L99) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

### Camera slides left, then pushes in on a breakwater

Two chained camera moves in a single sentence, with no static description at all.

```text
The camera moves left, then pushes forward to capture a person sitting on a breakwater.
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L100) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · Prompts copied unchanged. 001-003 come from the README; 004-012 are example outputs quoted inside wan/utils/system_prompt.py (list numbers dropped).</sub>

## PixVerse

### Cat astronaut floating in space

The smallest text-to-video call: subject, role and place in one line.

```text
A cat astronaut floating in space
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/README.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Slow aerial orbit of an alpine lake

One camera move plus one place; the example runs PixVerse V7 at 1080p, 12 s, 21:9.

```text
A slow aerial orbit around an alpine lake
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/references/video-models.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Dolly-in on a lonely wait at a rainy bus stop

Turns a feeling into one camera move, a lit setting and a mood line (written for Seedance).

```text
Slow dolly-in on a girl waiting alone at a rainy bus stop at night. Neon reflections in the rain; the long wait feels lonely.
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/seedance-vibe-creating.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Extend a clip: the truck falls, the driver jumps

Video extension: point at the clip as @video1 and say only what happens next (Seedance).

```text
Continue @video1: the truck falls and the driver jumps out.
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/seedance-prompt-optimize.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Borrow motion from a video and voice from audio

Each reference has one job: image for identity, video for motion, audio for voice (PixVerse V7).

```text
@image1 follows the movement in @video1 and speaks with @audio1
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/references/video-reference.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Relight footage into a sunset

Video edit: state the single change as one imperative sentence.

```text
Turn the afternoon light into a sunset
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/edit-video.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Pull back to reveal a poster

Image-to-video for a designed poster: describe only the reveal motion.

```text
Camera slowly pulls back revealing the full poster
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/workflows/mondo-poster-to-video-pipeline.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Screen-print poster builds up layer by layer

Animate the printing process itself so the layers arrive one by one.

```text
Screen-print colors appear one layer at a time
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/workflows/mondo-poster-to-video-pipeline.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Pulsing neon and drifting haze on a sci-fi poster

Keep the poster still and add two small motions to bring it alive.

```text
Neon accents pulse subtly; atmospheric haze drifts
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/workflows/mondo-poster-to-video-pipeline.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Template: replace one feature in a video

Name the old and new feature, and say which action and camera must survive the edit (Seedance).

```text
Strictly edit @video1, replacing [old feature] with [new feature]; preserve the requested action and camera.
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/seedance-prompt-optimize.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

### Template: add an element to a video

Say what to add, where or when, and what stays unchanged (Seedance).

```text
In @video1, add [element] at [requested place/time]; preserve [unchanged content].
```

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/seedance-prompt-optimize.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · © 2026 PixVerse (MIT). Prompts copied unchanged from CLI examples and tables; some target other models offered on PixVerse (Seedance). Chinese translations added.</sub>

## Runway

### Golden retriever in a wildflower field at sunset

Gen-4.5 text-to-video: subject, action, place and light in one sentence.

```text
A golden retriever running through a field of wildflowers at sunset
```

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · © 2026 RunwayML, Inc. (MIT). Prompt strings copied unchanged from code samples in the rw-integrate-video skill at commit 16353db (since replaced); Chinese translations added.</sub>

### Bring a still to life with a gentle wind

Image-to-video: the still carries the content; add one soft motion.

```text
The scene comes to life with gentle wind
```

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · © 2026 RunwayML, Inc. (MIT). Prompt strings copied unchanged from code samples in the rw-integrate-video skill at commit 16353db (since replaced); Chinese translations added.</sub>

### Slow pan right to reveal mountains

One named camera move and what it reveals.

```text
Camera slowly pans right revealing a mountain range
```

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · © 2026 RunwayML, Inc. (MIT). Prompt strings copied unchanged from code samples in the rw-integrate-video skill at commit 16353db (since replaced); Chinese translations added.</sub>

### Restyle footage as a cartoon

Gen-4 Aleph video-to-video restyle: one instruction over existing footage.

```text
Transform into an animated cartoon style
```

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · © 2026 RunwayML, Inc. (MIT). Prompt strings copied unchanged from code samples in the rw-integrate-video skill at commit 16353db (since replaced); Chinese translations added.</sub>

### Day to night at a mountain cabin

First and last frame images plus one transition sentence (the sample runs Seedance 2 through Runway).

```text
Smooth transition from day to night in a cozy mountain cabin
```

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · © 2026 RunwayML, Inc. (MIT). Prompt strings copied unchanged from code samples in the rw-integrate-video skill at commit 16353db (since replaced); Chinese translations added.</sub>

## FLUX Video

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

## Higgsfield Cinema Studio

### Five-second motion cover reveal (template)

Starts without text, animates title, tagline and button in, and ends exactly on the supplied end frame.

```text
Premium 5-second motion cover reveal, smooth cinematic easing. The scene
starts WITHOUT any text or plates: [SCENE AT START + CONTEXT MOTION — e.g.
"the fluffy lime creature slowly rotates, its fur rippling in the light,
stars drifting"]. Then the title "[TITLE TEXT]" [ENTRANCE MOTION matched to
its typography], the tagline fades up beneath it, and the small rounded pill
button slides in with a soft bounce. All elements ease precisely into their
final positions and the video ends exactly on the provided end frame, holding
still for the last moments. Subtle camera push-in, no flicker, no extra text,
no new objects.
```

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/higgsfield-websites/references/cover-animator.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · © 2026 Higgsfield AI (MIT). Prompts copied unchanged (blockquote markers removed); some are requests to the Higgsfield agent. Chinese translations added.</sub>

### Locked-camera sprite action loop (template)

Same start and end frame plus strict locks on camera, framing and facing make a loopable game sprite.

```text
<one action>. Camera locked, no camera movement, no zoom, subject stays fully in frame, plain static background. The character performs ONLY this action; nothing else happens. The subject keeps facing the same direction for the entire video.
```

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/higgsfield-websites/references/game-2d-animation.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · © 2026 Higgsfield AI (MIT). Prompts copied unchanged (blockquote markers removed); some are requests to the Higgsfield agent. Chinese translations added.</sub>

### Subtle product reveal from a still photo

Image-to-video for ads: one restrained camera move plus 'ambient motion' keeps the product intact.

```text
subtle product reveal, camera slowly pulls back, ambient motion
```

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/COOKBOOK.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · © 2026 Higgsfield AI (MIT). Prompts copied unchanged (blockquote markers removed); some are requests to the Higgsfield agent. Chinese translations added.</sub>

### Handheld neon rainy street from a start image

With a start image, the prompt adds only camera feel and atmosphere.

```text
cinematic handheld shot, neon rainy street
```

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/higgsfield-generate/SKILL.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · © 2026 Higgsfield AI (MIT). Prompts copied unchanged (blockquote markers removed); some are requests to the Higgsfield agent. Chinese translations added.</sub>

### Sketch-guided edit: make the jacket red

Draw-to-video: a marked-up frame and timestamp show where to edit; the words only say what.

```text
make the jacket red
```

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/higgsfield-generate/references/workflows.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · © 2026 Higgsfield AI (MIT). Prompts copied unchanged (blockquote markers removed); some are requests to the Higgsfield agent. Chinese translations added.</sub>

### Four UGC ad angles from one product link

A one-message brief to a video agent: product URL, four ad angles, aspect ratio and length.

```text
Make UGC ads for my product https://shop.example.com/sneakers — try 4 different
angles: organic UGC, unboxing reveal, presenter review, and a TV-spot version.
9:16 for TikTok and Reels. 15 seconds each.
```

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/COOKBOOK.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · © 2026 Higgsfield AI (MIT). Prompts copied unchanged (blockquote markers removed); some are requests to the Higgsfield agent. Chinese translations added.</sub>

### Turn a PDF into a vertical Spanish explainer

Give the source file, length, format and language, and ask to preview styles first.

```text
Turn report.pdf into a one-minute vertical explainer in Spanish. Show me the available styles first.
```

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/COOKBOOK.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · © 2026 Higgsfield AI (MIT). Prompts copied unchanged (blockquote markers removed); some are requests to the Higgsfield agent. Chinese translations added.</sub>

### Weekly founder update from a pasted script

Paste the exact script and set framing, background and tone; placeholders mark what to fill in.

```text
Make a 60-second video of me with this script:

  Hey team — this week we shipped X and started Y. Three things to know:
  one, [...]. Two, [...]. Three, [...]. See you Friday.

Landscape, neutral background, conversational tone.
```

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/COOKBOOK.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · © 2026 Higgsfield AI (MIT). Prompts copied unchanged (blockquote markers removed); some are requests to the Higgsfield agent. Chinese translations added.</sub>

## P-Video

### Night drift through a neon city

One line covers subject, camera, road surface and sound.

```text
A sports car drifting through a neon-lit city at night, cinematic aerial shot, wet asphalt reflections, engine roar and tire screech.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-prompting.md?plain=1#L28) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Woman delivers one line to camera

Puts the spoken words in quotes and adds a pause before and after for natural lip sync.

```text
A woman faces the camera and says "I'll be there in five." She pauses, delivers the line, then rests. Natural mouth motion, soft window light, camera holds steady.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-prompting.md?plain=1#L40) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Whisper in a 1970s Roman trattoria

The locked-in version: era, light, film grain, blocking, one spoken line, camera move and audio cues.

```text
A narrative film scene, 1970s Roman trattoria at night, warm tungsten, cigarette haze, Super-8 grain. A man and a woman in period clothes sit at a small table with wine. She leans in and quietly says, "Then we leave before sunrise." The camera slowly dollies around the table. Audio: Italian radio pop from a small speaker, plates, low room tone, her line clear and close.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-pro-prompting.md?plain=1#L62) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Lighthouse keeper in an Atlantic storm

Orders the beats (close on the keeper, wave hits, pull back) and asks for water physics and scale.

```text
A dramatic cinematic shot of an isolated lighthouse standing on a rocky cliff during an enormous Atlantic storm at dusk. The camera begins close to the lighthouse keeper standing outside near the railing as violent wind pulls at his coat. He turns toward the ocean just as a massive wave crashes against the cliff and sends water high above the lighthouse. The camera rapidly pulls back to reveal the scale of the storm. Photorealistic water physics, heavy rain, turbulent clouds, realistic human movement, and epic scale.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-pro-prompting.md?plain=1#L70) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Steaming pour-over kettle on a studio sweep

The fast-pass version: subject, setting and one small motion, enough for a first draft.

```text
A matte stainless pour-over kettle sits on a seamless light-gray studio sweep. Thin steam rises from the spout.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-pro-prompting.md?plain=1#L56) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Espresso machine B-roll in three beats

OPEN, MID and CLOSE each say what stays and what moves, ending on a matching product angle.

```text
OPEN: hold on matte-black espresso machine on white marble bar, soft window daylight, steam wisps from portafilter, shallow depth of field, product hero framing.
MID: same machine, slow dolly push-in along the bar; steam curls upward; chrome portafilter catches a soft highlight; marble grain readable.
CLOSE: settle on same machine centered in frame, steam still rising, bokeh cafe window behind — match end product angle.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/prompt-dramaturgy.md?plain=1#L62) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Bellhop walks from an elevator onto a terrace

Names the same person in every beat and ends on a set pose.

```text
OPEN: hold on bellhop in elevator, eye-level, brass reflections, jaw set.
MID: brass doors open; same bellhop walks forward in one shoulder-height track onto the terrace; coat catches wind; neon signs flicker once.
CLOSE: he stops facing camera, city lights soft behind him — match end pose.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/prompt-dramaturgy.md?plain=1#L52) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Swap a T-shirt for a white oxford shirt

Names the item to replace, lists what to keep, and closes by saying nothing else changes.

```text
Replace the olive-green t-shirt the woman is wearing with the white oxford button-down from the reference.
Preserve her face, hair, the earbuds case in her right hand, gestures, speech, studio, lighting, camera, and audio.
Only the top she is wearing should change; everything else stays as the source.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-replace-prompting.md?plain=1#L48) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Swap an earbuds case for a succulent

The same preserve-list pattern for a handheld object.

```text
Replace the matte-black earbuds case in the woman's right hand with the terracotta succulent from the reference.
Preserve her face, hair, olive t-shirt, gestures, speech, studio, lighting, camera, and audio.
Only the object in her hand should change; everything else stays as the source.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-replace-prompting.md?plain=1#L56) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

### Repaint only the SUV body

'Change only X. Preserve ...' keeps glass, reflections and camera untouched.

```text
Change only the SUV body paint to deep metallic red. Preserve the vehicle geometry, glass, trim, headlights, tires, reflections and shadows. Keep the environment, lighting and camera movement unchanged.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-edit-prompting.md?plain=1#L47) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0. · [▶ Sample clip](https://huggingface.co/datasets/pruna-test/documentation-media/resolve/e44745686f3074edb2d05093df969af5b848047f/prompt_guide/p-video-edit/automotive/auto_colorway/output_compressed.mp4)</sub>

### Add a roof box from a reference image

Asks the added part to stay rigidly aligned while the camera moves.

```text
Add the roof cargo box shown in the first reference to the SUV. Match its shape, matte-black material and proportions. Keep it rigidly attached and correctly aligned to the vehicle roof throughout the camera movement. Preserve the vehicle body, windows, trim, wheels, environment and lighting.
```

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-edit-prompting.md?plain=1#L59) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · Prompts copied unchanged from the P-Video prompting guides in Pruna's agent skills. © Pruna AI, Apache-2.0.</sub>

## LTX

### Man praising a tool straight to camera

Describes the frame first, then sounds and quoted lines in order, down to the sniffs between sentences.

```text
A medium close-up shot features a Caucasian man with a beard, wearing a green and white baseball cap without any letters on the front, and a light blue shirt over a white t-shirt. He is positioned in the center of the frame, looking intently directly at the camera, his eyes focused on camera. His facial expression is one of deep concentration, with his brow slightly raised. As he looks straight at the camera, a quick sniff sound is heard, and then he speaks with a deep male voice and a satisfied tone, saying, 'I think it's so good.' The camera remains static throughout, maintaining a shallow depth of field, which keeps the man in sharp focus while the background is softly blurred, showing a beige wall behind him. After a brief pause, another short, audible sniff is heard. The man then continues to speak, his voice maintaining the same quality, as he states, 'So good. So good.' He elaborates further, emphasizing his point with a final statement, 'This got to be, it's got to be the best tool I've ever seen.'
```

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/README.md?plain=1#L59) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · Prompts copied unchanged from the README and the LTX-2 trainer's sample configs (YAML line folds joined). © Lightricks, Apache-2.0: the licence of the code repository; model weights are licensed separately.</sub>

### Working at a desk in a home office

Action first, light second, then one dedicated sentence listing every sound.

```text
A woman with long brown hair sits at a wooden desk in a cozy home office, typing on a laptop while occasionally glancing at notes beside her. Soft natural light streams through a large window, casting warm shadows across the room. She pauses to take a sip from a ceramic mug, then continues working with focused concentration. The audio captures the gentle clicking of keyboard keys, the soft rustle of papers, and ambient room tone with occasional distant bird chirps from outside.
```

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/t2v_lora.yaml#L201) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · Prompts copied unchanged from the README and the LTX-2 trainer's sample configs (YAML line folds joined). © Lightricks, Apache-2.0: the licence of the code repository; model weights are licensed separately.</sub>

### Chef plating a dish with tweezers

Pairs precise hand movements with matching kitchen sounds.

```text
A chef in a white uniform stands in a professional kitchen, carefully plating a gourmet dish with precise movements. Steam rises from freshly cooked vegetables as he arranges them with tweezers. The stainless steel surfaces gleam under bright overhead lights, and various pots simmer on the stove behind him. The audio features the sizzling of pans, the clinking of utensils against plates, and the ambient hum of kitchen ventilation.
```

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/t2v_lora.yaml#L208) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · Prompts copied unchanged from the README and the LTX-2 trainer's sample configs (YAML line folds joined). © Lightricks, Apache-2.0: the licence of the code repository; model weights are licensed separately.</sub>

### Stroll along a path in a sunny park

Slow continuous motion plus layered outdoor sound; the repository uses it to validate video-to-video training.

```text
A man in a casual blue jacket walks along a winding path through a lush green park on a bright sunny afternoon. Tall oak trees line the pathway, their leaves rustling gently in the breeze. Dappled sunlight creates shifting patterns on the ground as he strolls at a relaxed pace, occasionally looking up at the scenery around him. The audio captures footsteps on gravel, birds singing in the trees, distant children playing, and the soft whisper of wind through the foliage.
```

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/v2v_ic_lora.yaml#L221) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · Prompts copied unchanged from the README and the LTX-2 trainer's sample configs (YAML line folds joined). © Lightricks, Apache-2.0: the licence of the code repository; model weights are licensed separately.</sub>

### Orange tabby watching birds from a windowsill

Small movements such as ear twitches keep a still subject alive, and the sound stays soft.

```text
A fluffy orange tabby cat sits perfectly still on a wooden windowsill, its green eyes intently tracking small birds hopping on a branch just outside the glass. The cat's ears twitch and rotate, following every movement. Warm afternoon light illuminates its fur, creating a soft golden glow. Behind the cat, a cozy living room with a bookshelf and houseplants is visible. The audio features gentle purring, occasional soft meows, muffled bird chirps through the window, and quiet ambient room sounds.
```

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/v2v_ic_lora.yaml#L232) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · Prompts copied unchanged from the README and the LTX-2 trainer's sample configs (YAML line folds joined). © Lightricks, Apache-2.0: the licence of the code repository; model weights are licensed separately.</sub>

## MAGI

### Anime girl breaks out of the forest to the sea

Full production-style prompt: global caption, reference bank, timed shots and a synced audio timeline.

```text
# global_caption

core_caption:A 10-second continuous animated sequence following a young girl from a dark, mist-filled forest to a sudden, bright clearing overlooking a vast ocean, shifting the emotional tone from mysterious tension to liberated relief.
format_and_structure:10-second Japanese anime-style narrative short. Features a linear chronological progression with a smooth environmental transition and one deliberate camera cut near the climax to emphasize emotional release.
narrative_and_emotional_design:The emotional arc is entirely visual and atmospheric, progressing from solitary, quiet movement in a confined, oppressive space to overwhelming awe, ending in peaceful relief in an expansive, bright environment.
visual_design:2D Japanese anime film aesthetic (8K high-definition finish). Begins with deep, desaturated greens, low-key lighting, wet textures, and volumetric mist. Progresses smoothly to bright, high-contrast cyan, brilliant sunlight, and a soft, hazy atmospheric perspective.
audio_design:Completely ambient and naturalistic. Driven by diegetic sounds: crunching footsteps on wet stones, rustling leaves, transitioning to swelling ocean waves, strong sea wind, and a subtle human breath. No dialogue or background music.

continuity_requirements:Strictly maintain the 2D Japanese anime aesthetic; do not shift to 3D CGI or photorealistic live-action styles. | Lock the character's identity and outfit: dark hair, light-colored coat, dark skirt, brown boots, and simple canvas backpack. | Ensure precise volume retention and anatomical consistency of the character's limbs during walking motions; prevent structural morphing. | Maintain spatial continuity of the background; do not let trees or ocean waves pop or warp into existence.

# reference_bank

## reference_bank1

reference_identifier:ref_girl
reference_type:character
label:Young Japanese Girl
role:Primary protagonist traversing the environment
description:A young female character in a 2D anime style, seen initially from behind, carrying a backpack.
appearance_or_design:Shoulder-length dark brown/black hair, wearing a loose light-colored coat, a dark mid-length skirt, brown boots, and a simple light-colored canvas backpack.

## reference_bank2

reference_identifier:ref_forest
reference_type:setting
label:Deep Forest Path
role:Starting environment providing a confined, mysterious atmosphere
description:A dense, dark woodland with a rocky, uneven path.
appearance_or_design:Towering pine and cedar trees, deep green hues, moss-covered rocks, wet stones reflecting faint light, scattered fallen leaves, and volumetric ground mist.

## reference_bank3

reference_identifier:ref_ocean
reference_type:setting
label:Vast Ocean
role:Climactic environment providing visual and emotional release
description:An expansive, bright coastal view suddenly revealed at the edge of the forest.
appearance_or_design:Bright blue water stretching to a distant horizon, sparkling surface reflections from intense sunlight, white crashing waves, and a clear blue sky.

# shot_timeline

## shot_timeline1

shot_identifier:shot_01_forest_to_ocean_reveal

time_range_seconds:0.0 | 8.0
scene_reference_identifier:ref_forest
shot_caption:Starting from the exact framing of the input image, the camera steadily follows the girl from behind as she walks down the damp, rocky path. As she progresses, the canopy thins and the dark green environment gradually brightens, revealing patches of blue sky. The wind picks up, blowing her hair and coat backwards. She slows her pace and raises her arm to push aside a dense layer of foreground branches. As the foliage parts, the camera pushes smoothly past her shoulder to reveal a vast, sparkling blue ocean. The sudden influx of intense sunlight heavily backlights her silhouette, and her body language freezes in awe.
camera_lighting_and_composition:Smooth, stabilized follow-camera from a mid-level behind the subject, seamlessly pushing forward. Lighting begins as low-key volumetric lighting (dark greens, cyan shadows) and dynamically transitions into high-key, blooming sunlight from the front-center as the ocean is revealed, creating strong spatial depth.
motion_and_physical_logic:Articulated bipedal walking gait with realistic weight transfer on the wet, uneven stones; her coat and skirt hem sway naturally with her momentum. From 3.0s, frontal wind introduces secondary motion to her hair and clothing. At 5.0s, strict arm kinematics are used to push aside rigid foreground foliage, preventing hand distortion. The ocean surface exhibits high-fidelity fluid dynamics with rolling waves.

reference_identifiers:ref_girl | ref_forest | ref_ocean

audio_event_identifiers:audio_footsteps | audio_wind_buildup | audio_branch_sweep | audio_ocean_waves

## shot_timeline2

shot_identifier:shot_02_profile_relief

time_range_seconds:8.0 | 10.0
scene_reference_identifier:ref_ocean
shot_caption:Cut to a 2/3 front-profile medium close-up of the girl. Bright sunlight illuminates her face. She closes her eyes, takes a deep breath, and her shoulders visibly drop as a subtle, soft smile forms on her lips. Her hair and collar flutter wildly yet beautifully in the strong sea breeze. The camera slowly pans sideways to the expansive ocean, leaving her face and filling the frame with the bright sky and gentle waves.
camera_lighting_and_composition:Medium close-up shifting to a slow lateral pan. Soft, diffused sunlight wraps around the subject's face, casting natural anime-style cel shading on her neck. High contrast between the foreground subject and the bright, airy ocean background.
motion_and_physical_logic:Facial micro-kinematics: eyelids closing smoothly, chest expanding steadily with an inhale, and shoulders dropping under gravity to signify relaxation. High-frequency fluid dynamics applied to hair strands and fabric reacting continuously to a sustained directional wind.

reference_identifiers:ref_girl | ref_ocean

audio_event_identifiers:audio_ocean_waves | audio_deep_breath | audio_seagulls

# audio_event_timeline

## audio_event_timeline1

audio_event_identifier:audio_footsteps
event_type:foley

time_range_seconds:0.0 | 5.0
source_reference_identifier:ref_girl
audio_caption:Rhythmic, slightly hurried crunching footsteps on wet stones and damp leaves, accompanied by subtle fabric rustling.
synchronization_note:Sync perfectly with the girl's walking cadence; fade out as her pace slows.

## audio_event_timeline2

audio_event_identifier:audio_wind_buildup
event_type:ambient

time_range_seconds:3.0 | 8.0
source_reference_identifier:ref_forest
audio_caption:A rising, whistling wind rustling through dense pine needles, growing progressively louder.
synchronization_note:Volume increases linearly alongside the visual brightening of the scene.

## audio_event_timeline3

audio_event_identifier:audio_branch_sweep
event_type:foley

time_range_seconds:5.0 | 6.5
source_reference_identifier:ref_girl
audio_caption:The distinct, sharp brushing and snapping sound of stiff leaves and branches being pushed aside.
synchronization_note:Sync precisely with the girl's hand contacting and moving the foreground foliage.

## audio_event_timeline4

audio_event_identifier:audio_ocean_waves
event_type:ambient

time_range_seconds:4.0 | 10.0
source_reference_identifier:ref_ocean
audio_caption:Distant muffled waves that suddenly swell into a loud, expansive, and rhythmic crashing of sea surf.
synchronization_note:Low-pass filter off and dramatic volume spike exactly at 6.0s when the ocean visually dominates the frame.

## audio_event_timeline5

audio_event_identifier:audio_deep_breath
event_type:foley

time_range_seconds:8.0 | 9.5
source_reference_identifier:ref_girl
audio_caption:A soft, deliberate human inhale and quiet, relieved exhale.
synchronization_note:Sync with the expansion of the character's chest and dropping shoulders in the close-up.

## audio_event_timeline6

audio_event_identifier:audio_seagulls
event_type:ambient

time_range_seconds:8.5 | 10.0
source_reference_identifier:ref_ocean
audio_caption:The faint, echoing cries of seagulls soaring over the water.
synchronization_note:Introduce seamlessly during the camera pan away from the girl.

generation_requirements:Lock the starting frame perfectly to the provided input image, preserving the exact lighting, framing, and character posture. | Do not use cheap transitions such as flash-to-white, sudden crossfades, or teleportation; the transition from forest to ocean must be achieved spatially through character movement and camera push-in. | Ensure zero generation of modern elements: no cars, buildings, smartphones, or text. | Strictly enforce 2D anime physics; avoid realistic fleshy textures or 3D video game rendering styles. | Maintain strict structural rigidity of the character's face and limbs during the cut at 8.0s; do not allow facial features to warp or slide.
```

<sub>[MAGI-2 preview sample prompts](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/assets/sample_000.txt) · [Apache-2.0](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/LICENSE) · Each prompt is one whole sample file, copied unchanged.</sub>

### Clay figure hunts for a lost red ball

Locks character proportions and stop-motion movement rules, then scripts five beats with matching foley.

```text
# global_caption

core_caption:A 10-second stop-motion style 3D clay animation where a small clay figure searches a cozy room for a lost red ball, eventually finding it at his feet, beginning with a close-up of an empty clay plate.
format_and_structure:A continuous narrative short film with dynamic camera tracking and precise framing adjustments, mimicking the tactile, staccato motion of handmade stop-motion animation.
narrative_and_emotional_design:Warm, innocent, and lighthearted. The emotional arc progresses from sudden surprise, to clumsy searching, mild disappointment, and finally joyful relief.
visual_design:The starting state establishes a tactile 3D claymation aesthetic featuring a white-rimmed clay plate on a terracotta surface, illuminated by a warm yellow lamp. The environment features pastel blue walls, a wooden floor, and soft volumetric lighting. The materials display handmade imperfections, such as subtle thumbprints, minor dents, and uneven edges.
audio_design:Cheerful, warm ukulele and xylophone background music, layered with animated Foley including clay footsteps, soft thuds of interacting objects, a rolling ball, and a short, expressive character gasp. No dialogue.

continuity_requirements:Strictly maintain the lighting, color, and texture of the starting plate and terracotta surface throughout the initial camera movement. | The clay figure must maintain consistent proportions: a large round head, small body, black dot eyes, yellow knit vest, blue shorts, and red shoes. | Character movements must exhibit rigid, stiff-jointed articulation typical of stop-motion, completely avoiding fluid CGI morphing or limb stretching. | The physical volume of the red ball and blue button must remain constant when handled.

# reference_bank

## reference_bank1

reference_identifier:empty_plate_and_surface
reference_type:object
label:Starting Empty Plate
role:The visual anchor and starting point of the scene.
description:A shallow, white/light-blue tinted clay plate resting on a larger terracotta-colored clay base.
appearance_or_design:Features heavy tactile clay textures, subtle indentations, slightly uneven edges, illuminated by a warm yellow light source from the upper left.

## reference_bank2

reference_identifier:clay_figure
reference_type:character
label:Clay Figure
role:The main protagonist searching for the ball.
description:A clumsy but cute anthropomorphic clay character with exaggerated proportions.
appearance_or_design:Round head, small body, short limbs, black dot eyes, small nose, simple mouth. Wears a textured yellow knit-style clay vest, blue shorts, and red shoes. Surface has visible fingerprint textures.

## reference_bank3

reference_identifier:red_ball
reference_type:object
label:Red Ball
role:The lost object being searched for.
description:A small, perfectly spherical clay ball.
appearance_or_design:Bright red clay material with subtle matte finish and slight surface imperfections.

## reference_bank4

reference_identifier:blue_button
reference_type:object
label:Blue Button
role:A misleading object found during the search.
description:A flat, round object resembling a clothing button.
appearance_or_design:Pastel blue clay sculpted to look like a button with thread holes in the center.

## reference_bank5

reference_identifier:room_environment
reference_type:setting
label:Cozy Clay Room
role:The physical space where the action occurs.
description:A warm, miniature-style room constructed of clay.
appearance_or_design:Features textured wooden floorboards, pastel blue walls, a small bookshelf filled with colorful clay books, and a warm yellow desk lamp casting soft shadows.

# shot_timeline

## shot_timeline1

shot_identifier:shot_01_discovery

time_range_seconds:0.0 | 2.0
scene_reference_identifier:room_environment
shot_caption:The camera tilts up from the empty plate to reveal the clay figure reacting with surprise.
camera_lighting_and_composition:Starts perfectly locked on the input image's composition of the plate and warm light. The camera smoothly tilts up and slightly pulls back to reveal the figure standing by the table. Volumetric warm light remains consistent.
motion_and_physical_logic:The figure looks down at the plate. His black dot eyes widen, his clay mouth shifts into a small 'O' shape, and he rapidly brings his stubby hands to his cheeks. His upper body leans backward in a rigid, startle response, shifting his center of gravity without deforming his legs.

reference_identifiers:empty_plate_and_surface | clay_figure | room_environment

audio_event_identifiers:bgm_track | sfx_gasp

## shot_timeline2

shot_identifier:shot_02_search

time_range_seconds:2.0 | 5.0
scene_reference_identifier:room_environment
shot_caption:The camera follows the figure as he searches the room and clumsily interacts with a book.
camera_lighting_and_composition:The camera tracks backward and pans laterally, maintaining a medium shot as it follows the figure's trajectory toward the bookshelf.
motion_and_physical_logic:The figure waddles with a clumsy, side-to-side weight transfer. He crouches near the bookshelf, his joints articulating stiffly. His hand accidentally collides with a clay book, causing it to tip outward. He rapidly darts his hands forward to push the book upright, demonstrating tactile weight-bearing physics.

reference_identifiers:clay_figure | room_environment

audio_event_identifiers:bgm_track | sfx_footsteps | sfx_book_thud

## shot_timeline3

shot_identifier:shot_03_false_hope

time_range_seconds:5.0 | 7.0
scene_reference_identifier:room_environment
shot_caption:A close-up of the figure's face as he finds the blue button and looks disappointed.
camera_lighting_and_composition:The camera swiftly pushes in for a close-up on the figure's face and upper torso, focusing on his facial features and the object in his hands.
motion_and_physical_logic:Holding the blue button, his wide sculpted smile smoothly transitions downward into a frown. His clay eyelids perform a single blink, and he executes a rigid shrug by lifting his shoulders straight up and down. He places the button back down out of frame.

reference_identifiers:clay_figure | blue_button | room_environment

audio_event_identifiers:bgm_track

## shot_timeline4

shot_identifier:shot_04_found_it

time_range_seconds:7.0 | 9.0
scene_reference_identifier:room_environment
shot_caption:The camera pulls back as the figure turns, spots the rolling red ball, and excitedly picks it up.
camera_lighting_and_composition:The camera pulls back to a medium-wide shot to capture the floor space. The warm desk lamp creates long, soft shadows across the wooden texture.
motion_and_physical_logic:The figure pivots on his heel. The red ball rolls smoothly across the floorboards, obeying friction, and bumps gently against his red shoe. He raises both arms, performs a stiff-legged hop that briefly suspends him in the air, and bends rapidly at the waist to scoop up the ball.

reference_identifiers:clay_figure | red_ball | room_environment

audio_event_identifiers:bgm_track | sfx_ball_roll | sfx_hop_thud

## shot_timeline5

shot_identifier:shot_05_happy_ending

time_range_seconds:9.0 | 10.0
scene_reference_identifier:room_environment
shot_caption:The figure sits on the floor hugging the ball, smiling warmly as the camera pushes in.
camera_lighting_and_composition:A slow, stabilizing push-in toward the seated figure. The warm yellow lamp light wraps around his face, highlighting the fingerprint textures.
motion_and_physical_logic:The figure drops into a seated position on the floor, crossing his short legs. He hugs the red ball tightly to his chest. His mouth forms a wide, contented smile, and his body settles into a static, happy pose with subtle simulated breathing.

reference_identifiers:clay_figure | red_ball | room_environment

audio_event_identifiers:bgm_track

# audio_event_timeline

## audio_event_timeline1

audio_event_identifier:bgm_track
event_type:music

time_range_seconds:0.0 | 10.0
source_reference_identifier:room_environment
audio_caption:A cheerful, warm, and relaxing instrumental track featuring a ukulele and xylophone playing an upbeat, childish melody.
synchronization_note:Plays consistently throughout the video to establish a lighthearted tone.

## audio_event_timeline2

audio_event_identifier:sfx_gasp
event_type:sound effect

time_range_seconds:1.0 | 1.5
source_reference_identifier:clay_figure
audio_caption:A short, cute, and sharp intake of breath indicating surprise.
synchronization_note:Sync exactly with the figure's eyes widening and leaning back from the plate.

## audio_event_timeline3

audio_event_identifier:sfx_footsteps
event_type:sound effect

time_range_seconds:2.0 | 4.0
source_reference_identifier:clay_figure
audio_caption:Light, rhythmic pitter-patter of solid clay feet walking on hollow wooden floorboards.
synchronization_note:Sync with the figure's waddling steps as he moves from the table to the bookshelf.

## audio_event_timeline4

audio_event_identifier:sfx_book_thud
event_type:sound effect

time_range_seconds:4.2 | 4.8
source_reference_identifier:room_environment
audio_caption:A soft, muffled thud of a heavy clay object hitting another clay surface, followed by a sliding friction sound.
synchronization_note:Sync with the book tipping over and the figure's hands catching and pushing it back.

## audio_event_timeline5

audio_event_identifier:sfx_ball_roll
event_type:sound effect

time_range_seconds:7.0 | 7.5
source_reference_identifier:red_ball
audio_caption:A continuous, slightly uneven rolling sound of a heavy clay sphere moving across wood, ending with a gentle tap.
synchronization_note:Sync with the red ball entering the frame and hitting the figure's shoe.

## audio_event_timeline6

audio_event_identifier:sfx_hop_thud
event_type:sound effect

time_range_seconds:8.0 | 8.5
source_reference_identifier:clay_figure
audio_caption:A double tap of clay landing on wood, followed by a slight rustling sound.
synchronization_note:Sync with the figure's stiff-legged hop and landing.

generation_requirements:The initial frame's composition, including the empty plate and warm yellow lighting, is the absolute baseline and must not be altered; camera movement must logically originate from this exact viewpoint. | Enforce a strict 3D claymation aesthetic; surfaces must feature distinct handmade textures like thumbprints, press marks, and slight irregularities. | Motion must simulate physical stop-motion animation, incorporating precise joint articulation, cause-and-effect weight distribution, and a subtle step-by-step staccato rhythm rather than perfectly smooth CGI fluidity. | Under no circumstances should the character's limbs stretch, morph, or exhibit organic flesh-like distortion during movement. | Do not introduce photorealistic textures, sleek plastic surfaces, glowing particle effects, or any modern electronic devices into the environment.
```

<sub>[MAGI-2 preview sample prompts](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/assets/sample_001.txt) · [Apache-2.0](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/LICENSE) · Each prompt is one whole sample file, copied unchanged.</sub>

### Barista sets down a cup and says one line

JSON caption that separates what stays fixed from what changes, with timestamps for action, camera and speech.

```text
{
  "global_layer": {
    "context": "A single continuous take inside a small corner cafe on a rainy afternoon.",
    "description": "A barista lowers a cup onto a saucer and speaks one line to the customer while the camera pushes in.",
    "aesthetics": {
      "style": "naturalistic documentary cinematography",
      "contrast": "low to moderate with open shadow detail",
      "saturation": "restrained true-to-life saturation",
      "color_scheme": "warm amber interior against cool grey window light",
      "mood_atmosphere": "calm and unhurried"
    },
    "audio_baseline": {
      "ambience": "steady rain against glass, low espresso machine hum, occasional cup clatter",
      "dialogue": {
        "language": "English",
        "speaker_tags": ["<subject 1>"]
      }
    },
    "objects_static": [
      {
        "object_id": "<object 1>",
        "description": "a white ceramic cup resting on a matching saucer",
        "shape_and_color": "rounded white cup holding a pale crema surface",
        "texture": "smooth glazed ceramic",
        "relative_size": "small, about one third the width of the barista's hand",
        "position": "on the wooden counter in the lower right third of frame",
        "orientation": "handle turned toward the customer"
      }
    ],
    "video_metadata": {
      "duration": 10.0,
      "aspect_ratio": "16:9"
    },
    "lighting_baseline": {
      "conditions": "soft overcast daylight through a large window with warm pendant fill",
      "direction": "key from the window at camera left, warm fill from overhead pendants",
      "shadows": "soft edged with retained detail",
      "source_consistency": "window and pendant sources hold the same intensity and color for the full clip"
    },
    "environment_baseline": {
      "background_setting": "a small cafe interior with a wooden counter, shelves of stacked cups, and a rain streaked window behind"
    },
    "alive_subjects_static": [
      {
        "subject_id": "<subject 1>",
        "description": "a barista working behind the counter",
        "position": "behind the counter at frame center",
        "orientation": "facing camera, angled slightly to frame right",
        "visual_attributes": {
          "gender": "female",
          "ethnicity": "East Asian",
          "age_group": "late twenties",
          "facial_features": "round face, dark eyes, hair tied back in a low bun",
          "clothing": "dark green apron over a white shirt with rolled sleeves",
          "appearance_details": "a thin silver ring on the right hand"
        }
      }
    ],
    "camera_cinematography": {
      "overall_camera_style": "single continuous slow push-in on a stabilized head",
      "default_depth_of_field": "shallow, the barista sharp and the shelves softly separated",
      "lens_focal_length": "50mm"
    }
  },
  "dynamic_layer": {
    "timeline_segments": [
      {
        "segment_basic_info": {
          "timestamp_range": "00:00.0-00:05.0",
          "segment_description": "The barista lowers the cup onto the saucer with both hands and releases it, and the camera begins a slow push-in.",
          "active_background": "rain runs down the window behind her in continuous vertical streaks",
          "camera_delta": {
            "focus": "held on the barista's hands and face",
            "camera_position": "chest height, one meter back from the counter edge",
            "composition": "medium shot, barista at center, cup in the lower right third",
            "camera_movement": {
              "type": "push-in",
              "direction": "forward along the lens axis",
              "intensity": "slow and even"
            }
          }
        },
        "objects": [
          {
            "object_id": "<object 1>",
            "timestamp": "00:00.0-00:05.0",
            "number_of_objects": 1,
            "dynamic_state": {
              "state_change": "the cup travels from her hands down onto the saucer and comes to rest level and full",
              "motion_detail": "a short controlled descent that settles without a wobble, the crema surface swaying once and flattening"
            },
            "spatial_position": {
              "location": "on the counter in the lower right third",
              "relative_size": "small",
              "orientation": "handle turned toward the customer"
            }
          }
        ],
        "alive_subjects": [
          {
            "subject_id": "<subject 1>",
            "timestamp": "00:00.0-00:05.0",
            "number_of_subjects": 1,
            "spatial_position": {
              "location": "behind the counter at frame center",
              "relative_size": "upper body fills the central third",
              "orientation": "facing camera, shoulders square to the counter"
            },
            "action": {
              "primary_action": "setting the cup down and releasing it",
              "body_configuration": "both elbows tucked close, forearms lowering together, spine upright",
              "motion_detail": "fingers open away from the cup one at a time, hands withdraw to the counter edge and rest there",
              "interaction": "both hands hold the saucer rim, then leave it fully supported on the counter",
              "facial_expression": "eyes down on the cup, mouth relaxed"
            }
          }
        ],
        "text_render": [],
        "causal_events": [
          {
            "event_id": "event 1",
            "timestamp_range": "00:02.4-00:04.0",
            "trigger": "the barista releases the saucer",
            "effect_outcome": "the cup stays level on the counter and a thin ribbon of steam rises straight from the surface",
            "physics": "the saucer takes the full weight of the cup and the liquid surface returns to level"
          }
        ],
        "audio": {
          "dialogue_lines": [],
          "ambience_deltas": [
            {
              "timestamp_range": "00:00.0-00:05.0",
              "ambience": "rain and machine hum hold steady under a soft ceramic contact at the moment of placement"
            }
          ],
          "special_audio_events": [
            {
              "timestamp": "00:02.4",
              "sound_description": "a short soft ceramic tap as the cup meets the saucer",
              "visual_sync": "matches the frame where the cup base settles"
            }
          ]
        }
      },
      {
        "segment_basic_info": {
          "timestamp_range": "00:05.0-00:10.0",
          "segment_description": "The barista lifts her gaze to the customer, speaks one line, and holds a small closing smile as the push-in settles.",
          "active_background": "rain continues down the window at the same rate",
          "camera_delta": {
            "focus": "shifts from the cup to the barista's eyes and holds",
            "camera_position": "chest height, now half a meter from the counter edge",
            "composition": "medium close-up, barista at center, cup still visible in the lower right corner",
            "camera_movement": {
              "type": "push-in",
              "direction": "forward along the lens axis, decelerating to a stop",
              "intensity": "slowing to rest by the final second"
            }
          }
        },
        "objects": [
          {
            "object_id": "<object 1>",
            "timestamp": "00:05.0-00:10.0",
            "number_of_objects": 1,
            "dynamic_state": {
              "state_change": "the cup remains at rest on the saucer, still full",
              "motion_detail": "only the steam moves, drifting upward and thinning"
            },
            "spatial_position": {
              "location": "on the counter in the lower right corner",
              "relative_size": "small",
              "orientation": "handle turned toward the customer"
            }
          }
        ],
        "alive_subjects": [
          {
            "subject_id": "<subject 1>",
            "timestamp": "00:05.0-00:10.0",
            "number_of_subjects": 1,
            "spatial_position": {
              "location": "behind the counter at frame center",
              "relative_size": "head and shoulders fill the central half",
              "orientation": "facing camera directly"
            },
            "action": {
              "primary_action": "looking up and speaking one line, then holding still",
              "body_configuration": "chin lifts, shoulders stay level, hands rest on the counter edge",
              "motion_detail": "gaze rises to camera, lips articulate the line, then the mouth closes into a small smile that holds",
              "interaction": "addresses the customer standing at the counter off camera",
              "facial_expression": "attentive, warming into a brief smile"
            }
          }
        ],
        "text_render": [],
        "causal_events": [],
        "audio": {
          "dialogue_lines": [
            {
              "timestamp": "00:05.6-00:07.4",
              "speaker": "<subject 1>",
              "text": "Careful, it's still very hot.",
              "delivery": "warm and low, unhurried, close to the microphone"
            }
          ],
          "ambience_deltas": [
            {
              "timestamp_range": "00:07.4-00:10.0",
              "ambience": "the machine hum drops away and the rain remains alone under the final hold"
            }
          ],
          "special_audio_events": []
        }
      }
    ]
  }
}
```

<sub>[MAGI-2 preview sample prompts](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/assets/sample_enhanced_t2v.json) · [Apache-2.0](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/LICENSE) · Each prompt is one whole sample file, copied unchanged.</sub>

## CogVideoX

### Butterfly garden with a fountain and a wooden chair

Layers a scene front to back: moving butterflies, a fountain behind, a still chair in the shade.

```text
A garden comes to life as a kaleidoscope of butterflies flutters amidst the blossoms, their delicate wings casting shadows on the petals below. In the background, a grand fountain cascades water with a gentle splendor, its rhythmic sound providing a soothing backdrop. Beneath the cool shade of a mature tree, a solitary wooden chair invites solitude and reflection, its smooth surface worn by the touch of countless visitors seeking a moment of tranquility in nature's embrace.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L5) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/cf5953ea-96d3-48fd-9907-c4708752c714)</sub>

### Astronaut shakes hands with an alien on Mars

Anchors one clear action, the handshake, then places the rocket and sky around it.

```text
A suited astronaut, with the red dust of Mars clinging to their boots, reaches out to shake hands with an alien being, their skin a shimmering blue, under the pink-tinged sky of the fourth planet. In the background, a sleek silver rocket, a beacon of human ingenuity, stands tall, its engines powered down, as the two representatives of different worlds exchange a historic greeting amidst the desolate beauty of the Martian landscape.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L9) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/c182f606-8f8c-421d-b414-8487070fcfcb)</sub>

### Elderly painter by the sea at sunset

Small wind-driven details (hair, shirt, steam) give a seated subject enough motion.

```text
An elderly gentleman, with a serene expression, sits at the water's edge, a steaming cup of tea by his side. He is engrossed in his artwork, brush in hand, as he renders an oil painting on a canvas that's propped up against a small, weathered table. The sea breeze whispers through his silver hair, gently billowing his loose-fitting white shirt, while the salty air adds an intangible element to his masterpiece in progress. The scene is one of tranquility and inspiration, with the artist's canvas capturing the vibrant hues of the setting sun reflecting off the tranquil sea.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L11) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/7db2bbce-194d-434d-a605-350254b6c298)</sub>

### Thoughtful face in purple bar light

A compact portrait formula: coloured key light, one micro-action, blurred background.

```text
In a dimly lit bar, purplish light bathes the face of a mature man, his eyes blinking thoughtfully as he ponders in close-up, the background artfully blurred to focus on his introspective expression, the ambiance of the bar a mere suggestion of shadows and soft lighting.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L13) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/62b01046-8cab-44cc-bd45-4d965bb615ec)</sub>

### Golden retriever in sunglasses runs at the camera

Describes motion relative to the camera: the dog starts far away and grows larger as it runs in.

```text
A golden retriever, sporting sleek black sunglasses, with its lengthy fur flowing in the breeze, sprints playfully across a rooftop terrace, recently refreshed by a light rain. The scene unfolds from a distance, the dog's energetic bounds growing larger as it approaches the camera, its tail wagging with unrestrained joy, while droplets of water glisten on the concrete behind it. The overcast sky provides a dramatic backdrop, emphasizing the vibrant golden coat of the canine as it dashes towards the viewer.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L15) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/d78e552a-4b3f-4b81-ac3f-3898079554f6)</sub>

### Swans on a willow-lined lake

A calm nature shot built from gentle motion verbs: swaying branches, gliding swans, spreading ripples.

```text
On a brilliant sunny day, the lakeshore is lined with an array of willow trees, their slender branches swaying gently in the soft breeze. The tranquil surface of the lake reflects the clear blue sky, while several elegant swans glide gracefully through the still water, leaving behind delicate ripples that disturb the mirror-like quality of the lake. The scene is one of serene beauty, with the willows' greenery providing a picturesque frame for the peaceful avian visitors.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L17) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/30894f12-c741-44a2-9e6e-ddcacc231e5b)</sub>

### Mother rocking a baby in a dim nursery

Night-light glow and mobile shadows set the mood; lines about scent or a soothing voice will not show on screen.

```text
A Chinese mother, draped in a soft, pastel-colored robe, gently rocks back and forth in a cozy rocking chair positioned in the tranquil setting of a nursery. The dimly lit bedroom is adorned with whimsical mobiles dangling from the ceiling, casting shadows that dance on the walls. Her baby, swaddled in a delicate, patterned blanket, rests against her chest, the child's earlier cries now replaced by contented coos as the mother's soothing voice lulls the little one to sleep. The scent of lavender fills the air, adding to the serene atmosphere, while a warm, orange glow from a nearby nightlight illuminates the scene with a gentle hue, capturing a moment of tender love and comfort.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L19) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/926575ca-7150-435b-a0ff-4900a963297b)</sub>

### Toy ship sailing across a blue carpet

Turns an indoor object into an adventure by naming what the carpet stands in for.

```text
A detailed wooden toy ship with intricately carved masts and sails is seen gliding smoothly over a plush, blue carpet that mimics the waves of the sea. The ship's hull is painted a rich brown, with tiny windows. The carpet, soft and textured, provides a perfect backdrop, resembling an oceanic expanse. Surrounding the ship are various other toys and children's items, hinting at a playful environment. The scene captures the innocence and imagination of childhood, with the toy ship's journey symbolizing endless adventures in a whimsical, indoor setting.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L25) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/ea3af39a-3160-4999-90ec-2f7863c5b0e9)</sub>

### Street artist spray-painting a bird

A short prompt that still fixes who, wearing what, where, holding what and doing what.

```text
A street artist, clad in a worn-out denim jacket and a colorful bandana, stands before a vast concrete wall in the heart, holding a can of spray paint, spray-painting a colorful bird on a mottled wall.
```

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L29) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · Prompts copied unchanged; list numbers dropped. · [▶ Sample clip](https://github.com/user-attachments/assets/941d6661-6a8d-4a1b-b912-59606f0b2841)</sub>

### Vintage SUV kicking up dust on a mountain road

Fixes the camera behind the car first, then builds road, trees and sky around that view.

```text
The camera follows behind a white vintage SUV with a black roof rack as it speeds up a steep dirt road surrounded by pine trees on a steep mountain slope, dust kicks up from it’s tires, the sunlight shines on the SUV as it speeds along the dirt road, casting a warm glow over the scene. The dirt road curves gently into the distance, with no other cars or vehicles in sight. The trees on either side of the road are redwoods, with patches of greenery scattered throughout. The car is seen from the rear following the curve with ease, making it seem as if it is on a rugged drive through the rugged terrain. The dirt road itself is surrounded by steep hills and mountains, with a clear blue sky above with wispy clouds.
```

<sub>[CogVideoX-2b model card](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/README.md?code=true#L70) · [Apache-2.0](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/LICENSE) · Prompts copied unchanged from the CogVideoX-2b model card (a leading space in one caption is trimmed). Prompts already listed from the GitHub gallery are not repeated. © Zhipu AI, Apache-2.0. · [▶ Sample clip](https://github.com/user-attachments/assets/9de41efd-d4d1-4095-aeda-246dd834e91d)</sub>

### Close-up of a girl in a war-torn city

One sentence sets the ruined city; the rest goes to her face and eyes for an emotional close-up.

```text
In the haunting backdrop of a war-torn city, where ruins and crumbled walls tell a story of devastation, a poignant close-up frames a young girl. Her face is smudged with ash, a silent testament to the chaos around her. Her eyes glistening with a mix of sorrow and resilience, capturing the raw emotion of a world that has lost its innocence to the ravages of conflict.
```

<sub>[CogVideoX-2b model card](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/README.md?code=true#L82) · [Apache-2.0](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/LICENSE) · Prompts copied unchanged from the CogVideoX-2b model card (a leading space in one caption is trimmed). Prompts already listed from the GitHub gallery are not repeated. © Zhipu AI, Apache-2.0. · [▶ Sample clip](https://github.com/user-attachments/assets/938529c4-91ae-4f60-b96b-3c3947fa63cb)</sub>

### Panda playing guitar in a bamboo forest

Main character, small audience, light and background each get one clear sentence.

```text
A panda, dressed in a small, red jacket and a tiny hat, sits on a wooden stool in a serene bamboo forest. The panda's fluffy paws strum a miniature acoustic guitar, producing soft, melodic tunes. Nearby, a few other pandas gather, watching curiously and some clapping in rhythm. Sunlight filters through the tall bamboo, casting a gentle glow on the scene. The panda's face is expressive, showing concentration and joy as it plays. The background includes a small, flowing stream and vibrant green foliage, enhancing the peaceful and magical atmosphere of this unique musical performance.
```

<sub>[CogVideoX-2b model card](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/README.md?code=true#L222) · [Apache-2.0](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/LICENSE) · Prompts copied unchanged from the CogVideoX-2b model card (a leading space in one caption is trimmed). Prompts already listed from the GitHub gallery are not repeated. © Zhipu AI, Apache-2.0.</sub>

## Open-Sora

### Melancholic cyberpunk close-up at a carnival

Puts mood, body language, background and a subtle pan or zoom into one upper-body shot.

```text
Imagine a cyberpunk close-up shot capturing the upper body of a character with an melancholic demeanor. The subject is gesturing with one hand while shaking the head, showcasing natural body language. The background features a vibrant carnival, complementing the character's pose. The lighting is dim and moody, emphasizing the contours of their face and upper body. The camera subtly pans or zooms, drawing attention to the harmony between expression, posture, and setting.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L2) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

### Red sports car on a mountain road

Car-ad recipe: subject and speed, reflective highlights, a camera pan, then mood and golden light.

```text
A sleek red sports car speeds through a winding mountain road, its engine roaring against the backdrop of towering snow-capped peaks. The sunlight glints off the polished surface, creating dazzling reflections. The camera pans to capture the lush greenery surrounding the road. The atmosphere is exhilarating, with a cinematic style emphasizing speed and adventure. The lighting is golden, suggesting early morning or late afternoon.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L3) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

### Chicks huddled under a heat lamp

Tiny behaviours and textures (peeping, nudging, straw) carry a close-up animal clip.

```text
A group of fluffy baby chicks huddle together under a heat lamp in a rustic barn. Their soft peeping fills the air as they nudge each other for warmth. The wooden floor beneath them is strewn with straw, and the gentle light creates a cozy, heartwarming atmosphere. The video captures their tiny, detailed movements in a close-up, realistic style.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L4) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

### Black-and-white pianist in an empty theatre

Sets the film look first, then contrasts the lit piano with the decaying room.

```text
A black-and-white film of a pianist playing in an empty theater. His fingers move deftly across the keys, the music echoing in the large, empty hall. Dust motes float in the air, caught in the faint light streaming through the high windows. The grand piano gleams under the spotlight, contrasting with the decaying seats and peeling walls. The atmosphere is haunting and nostalgic.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L5) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

### Glowing steam wave hits a stone wall

A one-line effects element: one material, one impact, one way it dissipates.

```text
A wave of glowing steam crashes into a stone wall, the vapor hissing and swirling as it dissipates.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L6) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

### Tomato surfing a ranch-dressing waterfall

Absurd food comedy: name the board and the terrain, then ask for exaggerated moves in 3D style.

```text
A tomato surfing on a piece of lettuce down a waterfall of ranch dressing, with exaggerated surfing moves and creamy wave effects to highlight the 3D animated fun.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L7) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

### Panda playing violin on a city bench

A performer plus a reacting crowd gives the clip a focal point and background life.

```text
A cheerful panda on a bustling city street, casually playing a violin while sitting on a bench. People passing by stop to enjoy the impromptu performance, and a group of children dance around, clapping their hands to the upbeat tempo. The panda’s paws move swiftly, creating a lively tune that brings a sense of joy and energy to the urban scene.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L8) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

### Crystal city on an alien mountainside

World-building in three sentences: structure, moving light, and where the glow comes from.

```text
A shimmering, crystalline city built into the side of a massive mountain on a distant planet. Waterfalls of liquid light cascade down the cliffs, with hovering bridges connecting the structures. The entire city glows as it absorbs energy from the planet’s core.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L9) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

### Pig splashing in a farm mud pond

Image-to-video prompt that restates the frame, then adds splashes and ripples for motion.

```text
A plump pig wallows in a muddy pond on a rustic farm, its pink snout poking out as it snorts contentedly. The camera captures the pig's playful splashes, sending ripples through the water under the midday sun. Wooden fences and a red barn stand in the background, framed by rolling green hills. The pig's muddy coat glistens in the sunlight, showcasing the simple pleasures of its carefree life.
```

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/i2v.csv?plain=1#L2) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · Prompts copied unchanged from the CSV rows of example.csv and i2v.csv.</sub>

## Step-Video

### One clean drive and jump shot

Ends by limiting the clip to a single shot attempt, which keeps a short video from cramming in more action.

```text
篮球运动员运球过人，跳起投篮，篮球飞入篮筐，运动员庆祝进球。画面只专注于这一个投篮动作。
```

<details><summary>English translation</summary>

```text
A basketball player dribbles past a defender, jumps and shoots, the ball flies into the hoop, and the player celebrates the score. The video focuses solely on this one shooting action.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L2) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000001.mp4)</sub>

### High-heat stir-fry from wok to plate

Food-video structure: ingredients, wok close-up, slow-motion seasoning, freeze on the finished dish.

```text
展示厨师用大火炒菜的场景，食材有青菜、红椒、肉片等。特写炒勺翻炒时食材的色泽与油光，锅边飘出热气。慢镜头展示淋酱油或调味料的瞬间，最后定格在一道色香味俱全的成品热炒盘。
```

<details><summary>English translation</summary>

```text
Show a scene of a chef stir-frying over high heat, with ingredients including green vegetables, red peppers, sliced meat and more. Close-up on the color and glossy oil sheen of the ingredients as the wok ladle tosses them, with steam drifting up from the rim of the wok. Slow motion shows the moment soy sauce or seasoning is drizzled in, finally ending on a freeze-frame of a finished plate of hot stir-fry with perfect color, aroma and flavor.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L13) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000012.mp4)</sub>

### Golden Gate Bridge push-in, glide and pull-out

Chains a slow push-in, a pass under the deck and a pull-out into one camera path.

```text
从远处缓慢推近，金门大桥红色的雄伟桥身在晨雾或夕阳下格外显眼。桥下的海水缓缓流动，偶尔有帆船经过，镜头平稳地从桥底滑过，展现其宏伟的结构，直至镜头缓慢拉远，将桥梁与海湾景观尽收眼底。
```

<details><summary>English translation</summary>

```text
A slow push-in from far away; the majestic red structure of the Golden Gate Bridge stands out strikingly in the morning mist or the setting sun. The seawater beneath the bridge flows gently, with the occasional sailboat passing by, and the camera glides smoothly past the underside of the bridge, revealing its magnificent structure, until the camera slowly pulls back, taking in the whole view of the bridge and the bay.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L30) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000029.mp4)</sub>

### Lion stalks, then pounces

Writes behaviour in beats (walk, stop, stare, spring) so the hunt builds.

```text
一只狮子在广袤的草原上缓慢前行，阳光洒在它的鬃毛上。它停下脚步，盯着前方的猎物，随后突然跃起，飞奔向猎物。
```

<details><summary>English translation</summary>

```text
A lion walks slowly across a vast grassland, sunlight spilling over its mane. It stops and stares at the prey ahead, then suddenly leaps up and races toward the prey.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L36) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000035.mp4)</sub>

### Walking on a desert that mirrors the stars

One impossible rule plus a cause and effect: each step makes the reflected stars ripple.

```text
无尽的沙漠中，地面像镜子一样清晰地倒映着星空，仿佛天地逆转。每当主角走过时，脚下的星星会如水纹般散开，营造出一种梦幻的效果。
```

<details><summary>English translation</summary>

```text
In an endless desert, the ground clearly reflects the starry sky like a mirror, as if heaven and earth had been flipped. Whenever the protagonist walks by, the stars underfoot spread out like ripples on water, creating a dreamlike effect.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L72) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000071.mp4)</sub>

### Morning street in one unbroken take

Asks explicitly for one continuous shot with no cuts and lists what should move inside it.

```text
一个平静的早晨，镜头从街道的一端缓慢地移动，捕捉行人、车辆的自然运动。行人穿过街道，咖啡店外有人交谈，所有细节都在同一个连续镜头中，毫无剪辑痕迹，观众仿佛亲历其中。（场景：城市街道）
```

<details><summary>English translation</summary>

```text
On a calm morning, the camera moves slowly from one end of the street, capturing the natural movement of pedestrians and vehicles. Pedestrians cross the street, people chat outside a coffee shop, and every detail is contained in one continuous shot, with no trace of editing, as if the viewer were experiencing it firsthand. (Scene: city street)
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L106) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000105.mp4)</sub>

### Fast-cut gym montage

Directs the edit itself: rapid cuts between exercises, shoe close-ups and faces to build rhythm.

```text
镜头在每个锻炼动作间快速切换。举重、跑步机上的汗水飞溅、快速的俯卧撑，交替出现的短促镜头让观众感受到强烈的节奏和能量。画面在锻炼器材、运动鞋特写和人物表情之间不断切换，强化了紧张感。（场景：健身房锻炼）
```

<details><summary>English translation</summary>

```text
The camera cuts rapidly between each exercise movement. Weightlifting, sweat flying on the treadmill, fast push-ups; the alternating short, quick shots let the viewer feel an intense rhythm and energy. The picture keeps switching between workout equipment, close-ups of sneakers and facial expressions, heightening the sense of tension. (Scene: gym workout)
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L108) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000107.mp4)</sub>

### Pool jump frozen mid-splash

Uses a freeze frame as the payoff so every droplet and the pose can be read.

```text
人物跳入泳池的瞬间，水花四溅，突然定格在空中。观众可以仔细欣赏每滴水珠和人物的姿势，定格画面让这一刻永恒。（场景：人物跳入水中的瞬间）
```

<details><summary>English translation</summary>

```text
The instant a person jumps into a swimming pool, water splashes in all directions and suddenly freezes in midair. The viewer can closely admire every droplet and the person's pose, and the freeze-frame makes this moment eternal. (Scene: the moment a person jumps into the water)
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L112) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000111.mp4)</sub>

### City square from day to night

Time-lapse prompt that names the sky colour sequence and the moment the lights come on.

```text
广场上的人群和交通快速流动，日落时天空的色彩从明亮到橙红再到深蓝。时间流逝，城市从白天进入夜晚，城市的灯光点亮，整个过程无缝连接，呈现出城市的活力。（场景：繁忙的城市广场）
```

<details><summary>English translation</summary>

```text
Crowds and traffic in the square flow rapidly, and at sunset the colors of the sky shift from bright to orange-red and then to deep blue. Time passes, the city goes from day into night, the city lights come on, and the whole process connects seamlessly, showing the city's vitality. (Scene: busy city square)
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L113) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000112.mp4)</sub>

### First-person walk on a forest trail

Gets a handheld point of view by asking for branches brushing past, leaf sounds and natural camera sway.

```text
观众以第一人称视角走在森林的小径上，树枝从身边擦过，地上的落叶发出沙沙的声音。视角自然摇晃，仿佛观众自己正在行走，带来沉浸式的体验。（场景：穿越森林的小路）
```

<details><summary>English translation</summary>

```text
The viewer walks along a forest trail from a first-person perspective, branches brushing past, fallen leaves on the ground rustling. The view sways naturally, as if the viewer were the one walking, delivering an immersive experience. (Scene: a small path through the forest)
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L114) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000113.mp4)</sub>

### 1950s sedan on a neon town street

The period look comes from consistent era details: car, neon signs, brickwork, costumes and sunset light.

```text
一辆经典的50年代轿车行驶在老式小镇街道上，夕阳照耀，橘黄色的光洒在复古的霓虹灯招牌和砖瓦建筑上，街边行人穿着复古服饰，背景有微微闪烁的霓虹灯。
```

<details><summary>English translation</summary>

```text
A classic 1950s sedan drives along the street of an old-fashioned small town, the setting sun shining, orange-yellow light spilling over retro neon signs and brick-and-tile buildings, passersby on the street dressed in vintage clothing, with faintly flickering neon lights in the background.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L117) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000116.mp4)</sub>

### Graffiti comes alive behind passers-by

A follow shot in which the wall art keeps changing behind the walkers, an effect that needs no cut.

```text
街道两旁的墙上布满了涂鸦和壁画，行人走过时，涂鸦中的图案仿佛在他们背后活了过来。镜头跟随他们的步伐，墙上的艺术作品不断变化，呈现出一种街头与艺术交融的动态画面。
```

<details><summary>English translation</summary>

```text
The walls on both sides of the street are covered with graffiti and murals, and as pedestrians walk by, the designs in the graffiti seem to come to life behind them. The camera follows their steps, the artworks on the walls keep changing, presenting a dynamic picture of the street and art blending together.
```

</details>

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L125) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · Chinese prompts copied unchanged, one line of the benchmark file each. · [▶ Sample clip](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000124.mp4)</sub>

## Kandinsky Video

### Stone samurai calls down lightning over a neon city

Visual description first, then an 'Audio:' clause listing every sound and an explicit no-dialogue, no-text rule.

```text
cinematic shot: a giant stone samurai on a stormy cliff above a neon city opens glowing golden eyes and raises a katana. Blue lightning strikes the blade, creating a massive shockwave through the clouds. The camera rapidly pulls back from a low angle. Photorealistic, epic scale, dark blue and gold lighting, rain, sparks, volumetric lightning, blockbuster quality. Audio: heavy rain, deep thunder, metallic sword hum, rising brass and choir, electrical crackle, perfectly synchronized lightning impact, sub-bass shockwave. No dialogue, text, or logos.
```

<sub>[Kandinsky 6.0 examples](https://huggingface.co/kandinskylab/FastKandinsky-6.0-Pro-NVPF4-QAD/blob/4b242f55cf823b25c5812d70fd9a36c6d445e318/README.md?code=true#L66) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · Prompts copied unchanged. 001-002 come from the Hugging Face model cards (also marked MIT), 003-006 from the GitHub repository. 002 is a Python string split over several lines in the card's sample code, joined here.</sub>

### Red dragon wakes on a pile of gold

Image-to-video prompt that says what happens next in the picture, with a slow push-in and matching sounds.

```text
cinematic shot: a red dragon wakes on a mound of gold coins in a sunlit cave, slowly unfolds its wings and lowers its head toward the glowing stream below. Coins slide and clink down the pile as the dragon shifts its weight. The camera slowly pushes in toward the dragon's eyes. Photorealistic, fantasy, warm golden light, drifting dust motes, lush cave flowers. Audio: deep rumbling breath, leathery wing flaps, clinking coins, trickling water, distant echoing roar. No dialogue, text, or logos.
```

<sub>[Kandinsky 6.0 examples](https://huggingface.co/kandinskylab/Kandinsky-6.0-Pro-distill-5s-Diffusers/blob/80d5e6c7f646c5f512b684e2da0765618d805894/README.md?code=true#L94) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · Prompts copied unchanged. 001-002 come from the Hugging Face model cards (also marked MIT), 003-006 from the GitHub repository. 002 is a Python string split over several lines in the card's sample code, joined here.</sub>

### Two scarlet macaws preening in a rainforest

The workflow pairs it with a separate audio caption: "loud macaw squawks, rustling feathers and leaves, lively rainforest ambience with distant birdsong and insects".

```text
Two scarlet macaws with brilliant red, yellow and blue feathers perch on a mossy branch in a lush tropical rainforest. One spreads its wings wide and flaps them, then both turn their heads and gently preen each other. Bright sunlight streams through the dense green canopy, lighting up the saturated plumage and the glistening wet leaves, while vivid orange and magenta tropical flowers bloom around the branch. Vibrant colors, sharp detail, cinematic nature documentary shot with shallow depth of field.
```

<sub>[Kandinsky 6.0 examples](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/comfyui/example_workflows/Kandinsky%206.0%20Text%20to%20Video%2BAudio.json#L107) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · Prompts copied unchanged. 001-002 come from the Hugging Face model cards (also marked MIT), 003-006 from the GitHub repository. 002 is a Python string split over several lines in the card's sample code, joined here.</sub>

### Woman says one line, then turns to the window

Spoken words go in &lt;S>…&lt;E>; the paired audio caption reads "A clear, natural female voice. Quiet indoor ambience, no music."

```text
A cinematic close-up of a young adult woman in soft daylight. She looks into the camera and clearly says <S>Look there!<E>, her lips moving naturally with the words. After finishing the line, she smoothly turns her head to look toward the window beside her. Her hair moves naturally with the turn. She finishes with a warm smile, looking out of the window. Clearly visible, relaxed movement. Static camera, continuous shot.
```

<sub>[Kandinsky 6.0 examples](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/comfyui/example_workflows/Kandinsky%206.0%20Image%20to%20Video%2BAudio.json#L107) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · Prompts copied unchanged. 001-002 come from the Hugging Face model cards (also marked MIT), 003-006 from the GitHub repository. 002 is a Python string split over several lines in the card's sample code, joined here.</sub>

### Cat turns to the camera and says hello

The smallest talking-shot template: an action chain, then the spoken word wrapped in &lt;S>…&lt;E>.

```text
A cat is lying on a mat, turns toward the camera, opens its mouth and says <S>Hello<E>
```

<sub>[Kandinsky 6.0 examples](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/README.md?plain=1#L65) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · Prompts copied unchanged. 001-002 come from the Hugging Face model cards (also marked MIT), 003-006 from the GitHub repository. 002 is a Python string split over several lines in the card's sample code, joined here.</sub>

### Walking to the doorway between two frames

With first and last frames supplied, the prompt only needs to name the movement that connects them.

```text
The person walks toward the doorway.
```

<sub>[Kandinsky 6.0 examples](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/docs/generation_modes.md?plain=1#L86) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · Prompts copied unchanged. 001-002 come from the Hugging Face model cards (also marked MIT), 003-006 from the GitHub repository. 002 is a Python string split over several lines in the card's sample code, joined here.</sub>

## SANA-Video

### Chef and sous chef trade lines in a busy kitchen

Two shots with a timestamped cut; dialogue sits in &lt;d> tags tied to a described speaker and voice.

```text
integrated_multimodal_description: [Shot 1] Live-action, photorealistic, a medium shot frames a busy restaurant kitchen with steel counters and copper pans, where a head chef in his fifties with a white chef's jacket and a neat grey beard tastes a sauce from a wooden spoon, and the head chef with a deep, gravelly voice (S1) says: <d>[English] Almost there. It needs a pinch more salt.</d> The camera holds a static shot. [Shot 2] At 00:05.000, the camera cuts to a medium close-up of a young sous chef in her twenties with a black bandana, who stirs the pan and nods, and the young woman with a quick, confident voice (S2) says: <d>[English] Got it, chef. Plating it now.</d> Flames flicker on the stove behind her. Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed.

overall_soundscape: Pans sizzling softly on a hot stove, plates and utensils clinking, a gas burner hissing and the low murmur of a busy kitchen.

non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 model card gallery](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md?code=true#L102) · [Apache-2.0](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md) · Prompts copied unchanged from the gallery blocks of the model card. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T05_g20052.mp4)</sub>

### Boat ride under a bridge in a misty water town

Fifteen seconds of Chinese dialogue in three shots: a silent establishing shot, then one line per character.

```text
integrated_multimodal_description: [Shot 1] Live-action, photorealistic, a wide shot frames a quiet Chinese water town on a misty morning, white walls and black tiled roofs along a narrow canal, a small wooden boat gliding toward an old stone arch bridge. No one speaks, and the camera slowly moves forward along the water. [Shot 2] At 00:05.000, the camera cuts to a medium shot of the boatwoman, a Chinese woman in her forties with a blue printed headscarf and a blue cotton jacket, who pushes a long wooden oar at the back of the boat, and the woman with a clear, friendly voice (S1) says: <d>[Chinese] 坐稳了，要过桥了。</d> [Shot 3] At 00:10.000, the camera cuts to a medium close-up of the passenger, a young Chinese woman in her twenties with long black hair and a beige coat, who looks up at the bridge passing overhead, and the young woman with a soft, amazed voice (S2) says: <d>[Chinese] 这里真美，像画一样。</d> Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed.

overall_soundscape: A wooden oar creaking and dipping into calm water, small ripples lapping against the boat, birds singing in the mist and distant footsteps on a stone bridge.

non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 model card gallery](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md?code=true#L114) · [Apache-2.0](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md) · Prompts copied unchanged from the gallery blocks of the model card. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_Z04_g21042.mp4)</sub>

### Baby dragon's first flight

A three-beat arc (try, resolve, fly) with one shot per beat and at most one line in each.

```text
integrated_multimodal_description: [Shot 1] 3D animated, Pixar-style, a wide shot frames a grassy cliff edge above a green valley at sunrise, where a small round baby dragon with bright green scales, tiny wings and big golden eyes flaps its wings hard but only hops a little off the ground. No one speaks. [Shot 2] At 00:05.000, the camera cuts to a close-up of the little dragon as it takes a deep breath and narrows its eyes, and the little dragon with a small, determined voice (S1) says: <d>[English] I can do this.</d> [Shot 3] At 00:10.000, the shot cuts to a wide shot as the little dragon runs, leaps off the cliff and soars over the valley with its wings spread wide, and the little dragon (S1) shouts with joy: <d>[English] I'm flying!</d> Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed.

overall_soundscape: A soft morning breeze, small wings flapping hard, little feet thudding on the grass and a big rush of wind as the dragon takes off.

non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 model card gallery](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md?code=true#L126) · [Apache-2.0](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md) · Prompts copied unchanged from the gallery blocks of the model card. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T28_s7028.mp4)</sub>

### Rooftop promise at sunset, anime

Two-shot anime dialogue: name the art style first, then give each speaker a look and a voice.

```text
integrated_multimodal_description: [Shot 1] 2D anime style, hand-drawn cel animation, a medium shot frames a school rooftop at sunset, the sky glowing orange and pink and cherry blossom petals drifting past. A high school girl with short black hair and a sailor uniform leans on the railing, turns to her friend and, with a bright, youthful voice (S1), says: <d>[English] Promise we'll still be friends next year.</d> [Shot 2] At 00:05.000, the camera cuts to a close-up of her friend, a boy with messy brown hair and a dark school blazer, who grins as the wind ruffles his hair, and the boy with a warm, cheerful voice (S2) replies: <d>[English] Of course. That's a promise.</d> Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed.

overall_soundscape: A gentle evening breeze, cicadas buzzing in the distance, a school bell ringing far away and petals rustling across the rooftop.

non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 model card gallery](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md?code=true#L138) · [Apache-2.0](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md) · Prompts copied unchanged from the gallery blocks of the model card. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T14_g20144.mp4)</sub>

### T-rex breathes fire at sunset

Single static shot: the energy comes from the subject, while sound and music get their own labelled fields.

```text
integrated_multimodal_description: [Shot 1] Cinematic, live-action, a close-up shot frames a Tyrannosaurus rex roaring fiercely against a dramatic sunset backdrop with rolling hills and scattered clouds. The dinosaur's mouth is agape as flames erupt from its jaws, sparks fly, and its eyes glow with intense prehistoric power. The camera holds a static shot to capture the raw energy and epic action of the moment. overall_soundscape: A deep, guttural roar fills the air as flames roar and crackle violently from the dinosaur's jaws. Sparks hiss and pop against the wind, accompanied by the distant rumble of thunder and the ambient whoosh of fire. non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo.txt?plain=1#L1) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · Prompts copied unchanged, one line of the sample files each. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/t2av/case_0195_ours.mp4)</sub>

### Dogfight through an asteroid field

Colour-codes the two ships and states camera amplitude and speed.

```text
integrated_multimodal_description: [Shot 1] 3D CG, cinematic, a medium-wide shot captures a dynamic space battle between two sleek futuristic spacecraft amidst a field of asteroids with a distant planet in the background. The leading ship, emitting bright blue exhaust, maneuvers skillfully and fires blue energy beams at adversaries. The trailing ship, with red glowing thrusters, retaliates with red laser shots, creating a vivid display of light and motion. Explosions and debris fly as the ships weave through the asteroid field, their engines roaring with power. The camera tracks the action with large amplitude at fast speed to emphasize the high-speed combat. overall_soundscape: The roaring of powerful engines dominates the scene, punctuated by the sharp crackle of blue and red energy beams firing, the metallic clatter of debris flying, and the deep rumble of distant explosions. non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo.txt?plain=1#L2) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · Prompts copied unchanged, one line of the sample files each. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/t2av/case_0172_ours.mp4)</sub>

### Dancer spinning among fire rings in slow motion

Names the camera rig, its height and its speed: steadicam, hip height, slow motion.

```text
integrated_multimodal_description: [Shot 1] Live-action, cinematic, a medium-wide shot at dusk frames a cobblestone square illuminated by flickering torches casting intense orange flames. A dancer wearing a golden bodysuit and a flowing skirt performs graceful spins, her metal belt enhancing her fluid movements. Fire rings create spiraling patterns in the air around her. A steadicam captures her dance in slow motion at hip height, casting dramatic shadows on the ground. overall_soundscape: The crackle of torches and the rhythmic whoosh of fire rings fill the air, accompanied by the soft thud of cobblestones and the swish of the dancer's flowing skirt. non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo.txt?plain=1#L3) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · Prompts copied unchanged, one line of the sample files each. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/t2av/case_0004_ours.mp4)</sub>

### A little robot asks what a flower is

Question and answer split across a timestamped cut, each voice described differently.

```text
integrated_multimodal_description: [Shot 1] 3D animated, Pixar-style, a medium shot frames a sunny backyard garden full of colorful flowers, where a small round white robot with big glowing blue eyes kneels beside a little girl of about seven with red pigtails and green overalls. The robot points one metal finger at a tiny yellow flower, and the little robot with a gentle, curious, slightly electronic voice (S1) asks: <d>[English] What is this? It's so small.</d> [Shot 2] At 00:05.000, the camera cuts to a close-up of the little girl, who smiles widely, and the little girl with a sweet, high voice (S2) replies: <d>[English] It's a flower. Be gentle, it's alive.</d> Butterflies flutter in the soft-focus background. Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed. overall_soundscape: Birds chirping in a sunny garden, bees buzzing softly around the flowers, the faint whir and click of the robot's motors and leaves rustling in a light breeze. non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo_10s.txt?plain=1#L3) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · Prompts copied unchanged, one line of the sample files each. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T03_g20032.mp4)</sub>

### Keeper lights the lamp as a storm rolls in

Fifteen seconds in three shots, moving from the exterior to the lamp room to the face, each cut timed.

```text
integrated_multimodal_description: [Shot 1] Live-action, photorealistic, a wide shot frames a white stone lighthouse on a rocky cliff at dusk, dark waves crashing against the rocks below and storm clouds rolling in over the sea. No one speaks, and the camera slowly pushes in toward the lighthouse. [Shot 2] At 00:05.000, the camera cuts to a medium shot inside the lamp room, where an old lighthouse keeper in his seventies with a thick white beard and a dark blue wool sweater turns a brass crank beside the great glass lens, and the old man with a deep, rough voice (S1) mutters: <d>[English] Steady now. Almost there.</d> [Shot 3] At 00:10.000, the shot cuts to a medium close-up of the keeper as the lamp flares to life and its bright beam sweeps out across the dark sea, the warm light passing over his face, and the old man (S1) smiles and says quietly: <d>[English] There. Now the ships can see us.</d> Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed. overall_soundscape: Waves crashing on the rocks, a strong sea wind howling around the tower, the creak and click of a brass crank and a low ship's horn far away. non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo_15s.txt?plain=1#L1) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · Prompts copied unchanged, one line of the sample files each. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T22_s6022.mp4)</sub>

## PAN

### Swimmer dives and races, above and below water

The plain-language input before rewriting: subject, action, the view change and a rhythm.

```text
A swimmer in his early 30s dives into the water, the view shifting between above and below as he powers through the race, water splashing rhythmically with each stroke.
```

<sub>[PAN 2 example prompts](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/inference/prompts/examples.json#L4) · [Apache-2.0](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/LICENSE) · Prompts copied unchanged from examples.json: the plain-language originals and their structured rewrites.</sub>

### Swimmer dive as a structured caption

The same sentence expanded into timed events, camera moves and subject actions for one 10-second take.

```text
{"video_style":"Realistic sports cinematography in one uninterrupted continuous shot.","lighting":"Direct morning sunlight from the pool's far side; bright surface reflections, natural skin color and blue-green underwater light with moving caustics.","perspective_view":"Low side three-quarter view from an adjacent empty lane, tracking right alongside the swimmer. The waterproof camera descends through the surface after entry, follows underwater, then rises above water while maintaining the same side and direction.","subjects_lifecycle":[{"subject_id":"<|Subject1|>","display_name":"Racing swimmer","subject_attribute":"Athletic man in his early 30s, clean-shaven, wearing a white silicone cap, dark racing goggles and navy knee-length racing jammers."}],"init_frame_visual_description":"The swimmer crouches on a white starting block at the left of an outdoor competition pool, facing right along his lane. His fingers curl over the block's front edge, hips raised and feet staggered. The low camera sits just above the water in the neighboring lane, framing his entire starting posture and several meters of clear water ahead. Blue-and-white lane ropes converge toward the distant end wall. Sunlight defines his shoulders and the matte fabric of his jammers; small surface ripples break the reflection of the pale pool deck, with a dark floor guide visible beneath them.","events":[{"event_index":0,"time_range_sec":"0 to 2.2","event_description":"He drives off the block, extends his arms beyond his head and enters fingertips first farther down the lane. His torso and pointed feet follow through the opening, leaving a brief upright splash behind him. He lengthens into a submerged glide as the camera follows right and descends through the rippling surface beside his entry trail.","camera_motion":[{"time_range_sec":"0 to 0.3","camera_motion":["static"]},{"time_range_sec":"0.3 to 1.5","camera_motion":["track_right"]},{"time_range_sec":"1.5 to 2.2","camera_motion":["track_right","dolly_down"]}],"contained_actions":[{"time_range_sec":"0.2 to 1.5","action":"<|Subject1|> pushes from the block, dives forward with arms extended and enters the water hands first, followed by torso and feet."},{"time_range_sec":"1.5 to 2.2","action":"<|Subject1|> glides underwater in a long streamlined shape, carrying forward momentum from the dive."}]},{"event_index":1,"time_range_sec":"2.2 to 5.8","event_description":"Seen fully underwater, he adds two compact dolphin kicks, then angles toward the surface. One arm separates into the first pull as his legs switch to a fast flutter kick. His head breaks the surface and he establishes front crawl; from below, alternating forearms press water backward while small bubbles trail his hands and shoulders. The floor guide passes beneath him as the camera matches his forward speed.","camera_motion":[{"time_range_sec":"2.2 to 5.8","camera_motion":["track_right"]}],"contained_actions":[{"time_range_sec":"2.2 to 3.5","action":"<|Subject1|> performs two dolphin kicks during the glide and directs his streamlined body upward."},{"time_range_sec":"3.5 to 5.8","action":"<|Subject1|> breaks out into front crawl, alternating underwater pulls and changing to a continuous flutter kick."}]},{"event_index":2,"time_range_sec":"5.8 to 10","event_description":"The camera rises through the waterline, revealing his recovering arms above the surface while keeping his advancing body at useful scale. He powers onward with alternating reaches and pulls, each hand entry producing a short splash in a regular rhythm. He rolls his head toward the camera for one breath, returns his face to the water and drives into the next strokes without slowing.","camera_motion":[{"time_range_sec":"5.8 to 6.6","camera_motion":["track_right","dolly_up"]},{"time_range_sec":"6.6 to 10","camera_motion":["track_right"]}],"contained_actions":[{"time_range_sec":"5.8 to 10","action":"<|Subject1|> races forward in front crawl with alternating arm recoveries and rhythmic hand entries, takes one side breath and returns his face to the water while maintaining his kick."}]}],"quality":{"video_quality":"Resolved athletic form and transparent water, with brief motion blur on fast hands and splashes.","text_logos_overlays":null,"artifacts":null}}
```

<sub>[PAN 2 example prompts](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/inference/prompts/examples.json#L5) · [Apache-2.0](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/LICENSE) · Prompts copied unchanged from examples.json: the plain-language originals and their structured rewrites.</sub>

### First-person house tour with a cat and a toy train

A 20-second consistency test: things that leave the frame must stay put and reappear as they were.

```text
A continuous 20-second first-person walking tour of the warm house in the starting image, with lively, deliberate looking around. Walk forward immediately, turn left through the living-room arch and pass around the end of the cream sofa. A ginger tabby is chilling on the inner sofa cushion, breathing gently with an occasional small ear or tail-tip movement. A small physical model locomotive with two short carriages continuously travels clockwise around a fixed oval track on the floor in front of the fireplace. They are initially hidden by the sofa back and arch, and are naturally revealed as we enter; give both a clear view in the first eight seconds. Keep walking around the sofa and look right at the fireplace and painting. From eight to twelve seconds, walk forward, look up to the timber beam and back down. From twelve to sixteen seconds, move toward the tall windows and look across them, then return the gaze to the interior. From sixteen to twenty seconds, step backward to widen the same room and see the same lounging cat and still-circling train again. Keep the sofa, fireplace, windows and fixed track in the same places throughout, even while out of view. One unbroken shot at natural speed, with real walking parallax. Keep the early cat-and-train reveal at normal adult eye height, with the train readable below the fireplace in the same room view.
```

<sub>[PAN 2 example prompts](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/inference/prompts/examples.json#L12) · [Apache-2.0](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/LICENSE) · Prompts copied unchanged from examples.json: the plain-language originals and their structured rewrites.</sub>

### House tour as a structured caption

Adds camera-move codes and a separate action track for the cat and the train in every time window.

```text
{"video_style":"Photorealistic first-person house tour at natural walking speed, one uninterrupted continuous 20-second shot with lively, deliberate looking around and real walking parallax.","lighting":"Soft daylight through tall windows illuminates cream walls, pale oak floors and linen upholstery; gentle warm interior light preserves distinct wood and fabric colors.","perspective_view":"Normal adult eye-height walking viewpoint matching the supplied starting frame. Connected movement through the left arch and around the sofa, with purposeful head turns and subtle footstep bob. Early cat-and-train reveal remains at eye height in a shared room view.","subjects_lifecycle":[{"subject_id":"<|Subject1|>","display_name":"Lounging ginger tabby","subject_attribute":"Small ginger tabby with darker stripes, curled comfortably on the cream sofa's inward-facing cushion; relaxed eyes and softly rising flank."},{"subject_id":"<|Subject2|>","display_name":"Model train","subject_attribute":"Small physical dark model locomotive pulling exactly two short carriages, coupled together on a fixed oval floor track in front of the fireplace; continuously travels clockwise as viewed from above."}],"init_frame_visual_description":"The starting view matches the supplied foyer image: a pale patterned rug fills the foreground on oak flooring, a wooden staircase with black railing rises just right of center, and a black lantern hangs overhead. The broad left arch frames the back of a cream sofa, its wooden end table and lamp, a pale fireplace with a landscape painting above, recessed shelves, a leafy tree and tall curtained windows. A timber beam crosses the living-room ceiling. A rear doorway reveals the kitchen; the right arch opens onto the dining table, with the dark glazed entry door at the far right. The sofa back and arch conceal its inward-facing cushion and the floor immediately before the fireplace.","events":[{"event_index":0,"time_range_sec":"0 to 8","event_description":"Walk forward immediately and turn left through the living-room arch. Round the sofa's near end through the clear aisle, revealing its inward-facing cushion and the hearth floor by about five seconds. The ginger tabby lounges on the cushion, breathing gently. Below the fireplace, the locomotive pulls its two carriages clockwise around the fixed oval: the coupled cars follow the curved rails and straighten along the long side. Keep walking around the sofa, turning the gaze right toward the fireplace and landscape painting. By eight seconds, both cat and moving train have a clear, comfortably scaled view together beneath the painting, without lowering the viewpoint. The walking route stays outside the rails.","camera_motion":[{"time_range_sec":"0 to 3","camera_motion":["dolly_forward","pan_left"]},{"time_range_sec":"3 to 8","camera_motion":["dolly_forward","pan_right"]}],"contained_actions":[{"time_range_sec":"0 to 8","action":"<|Subject1|> rests on the inner sofa cushion, initially occluded, then revealed with gentle breathing and a small ear twitch."},{"time_range_sec":"0 to 8","action":"<|Subject2|> continuously circles clockwise on the fixed hearth-floor oval, initially hidden, then clearly revealed; both coupled carriages follow the locomotive through each curve."}]},{"event_index":1,"time_range_sec":"8 to 12","event_description":"Continue forward along the clear passage beside the sofa, carrying the established room layout through the movement. Look up from the fireplace and painting to the timber ceiling beam, following its length briefly while walking, then lower the gaze back to the room at eye height. The beam shifts overhead with walking parallax. The cat remains on its cushion and the train keeps circling below, temporarily outside the upward framing.","camera_motion":[{"time_range_sec":"8 to 10","camera_motion":["dolly_forward","tilt_up"]},{"time_range_sec":"10 to 12","camera_motion":["dolly_forward","tilt_down"]}],"contained_actions":[{"time_range_sec":"8 to 12","action":"<|Subject1|> continues resting and breathing on the same cushion."},{"time_range_sec":"8 to 12","action":"<|Subject2|> maintains its clockwise circuit around the unchanged oval while the gaze lifts and returns."}]},{"event_index":2,"time_range_sec":"12 to 16","event_description":"From the same passage, walk toward the tall windows, turning left to look across the glazed panes and pale curtains. Daylight defines curtain folds and the leaves of the nearby tree as their spacing shifts with the approach. Before reaching the window-side furniture, turn the gaze right back into the living room, reconnecting the sofa with the fireplace and its floor track. The furnishings and track retain their original positions.","camera_motion":[{"time_range_sec":"12 to 14.5","camera_motion":["dolly_forward","pan_left"]},{"time_range_sec":"14.5 to 16","camera_motion":["pan_right"]}],"contained_actions":[{"time_range_sec":"12 to 16","action":"<|Subject1|> remains curled on the sofa, its flank rising and falling gently."},{"time_range_sec":"12 to 16","action":"<|Subject2|> continues clockwise, its two carriages following the same fixed rails throughout the windowward look."}]},{"event_index":3,"time_range_sec":"16 to 20","event_description":"With the gaze returned to the interior, take several short backward steps through the clear window-side aisle to widen the same room. Keep the sofa and fireplace together in frame, revealing the same lounging tabby and still-circling locomotive with both carriages again. The cat's tail tip makes a small flick against the cushion while the train rounds the oval's end and continues along the straight. The widening view retains the windows at the side and the painting above the hearth; movement remains continuous to the end.","camera_motion":[{"time_range_sec":"16 to 20","camera_motion":["dolly_backward"]}],"contained_actions":[{"time_range_sec":"16 to 20","action":"<|Subject1|> breathes gently in the same lounging position, briefly flicking its tail tip."},{"time_range_sec":"16 to 20","action":"<|Subject2|> remains visibly in motion clockwise, pulling both carriages around a curve and onto the straight without stopping."}]}],"quality":{"video_quality":"Resolved architectural detail, stable room geometry and subject forms, distinct linen, painted plaster and wood surfaces; natural motion blur during head turns.","text_logos_overlays":null,"artifacts":null}}
```

<sub>[PAN 2 example prompts](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/inference/prompts/examples.json#L13) · [Apache-2.0](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/LICENSE) · Prompts copied unchanged from examples.json: the plain-language originals and their structured rewrites.</sub>

## Mochi

### Hand tossing a lemon over a wooden bowl

One small hand action, then every prop, the backdrop colour and the light, like a product still life.

```text
A hand with delicate fingers picks up a bright yellow lemon from a wooden bowl filled with lemons and sprigs of mint against a peach-colored background. The hand gently tosses the lemon up and catches it, showcasing its smooth texture. A beige string bag sits beside the bowl, adding a rustic touch to the scene. Additional lemons, one halved, are scattered around the base of the bowl. The even lighting enhances the vibrant colors and creates a fresh, inviting atmosphere.
```

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/demos/gradio_ui.py#L17) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · Prompts copied unchanged from the demo script and the LoRA example configs. Genmo's own repository (genmoai/mochi) is no longer public, so the links point to the same commit kept in its fork network. © 2024 Genmo, Apache-2.0. · [▶ Sample clip](https://cdn-uploads.huggingface.co/production/uploads/647d3f9683cdb93baf76f963/83xA9RMgF4Rx3M1P-deav.mp4)</sub>

### Porcelain teacup shattering on marble

Calm setup, then one sudden verb; a sample prompt from the repository's effect-LoRA config.

```text
A delicate porcelain teacup sits on a marble countertop. The teacup suddenly shatters into hundreds of white ceramic shards that scatter through the air. The scene is bright and crisp with dramatic lighting.
```

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/demos/fine_tuner/configs/lora.yaml#L50) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · Prompts copied unchanged from the demo script and the LoRA example configs. Genmo's own repository (genmoai/mochi) is no longer public, so the links point to the same commit kept in its fork network. © 2024 Genmo, Apache-2.0.</sub>

### Porcelain teacup crumbling into powder

Same cup as the shatter prompt, but 'begins to crumble' turns a burst into a slow dissolve.

```text
A delicate porcelain teacup sits on a marble countertop. The ceramic structure begins to crumble into a fine, chalk-like powder, breaking down into countless microscopic white particles that drift upward in graceful patterns. The scene is bright and crisp with dramatic lighting illuminating the cloud of porcelain dust.
```

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/contrib/modal/lora.yaml#L50) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · Prompts copied unchanged from the demo script and the LoRA example configs. Genmo's own repository (genmoai/mochi) is no longer public, so the links point to the same commit kept in its fork network. © 2024 Genmo, Apache-2.0.</sub>

### Snow globe exploding

Lists what flies out (glass, water, fake snow) and asks for high-speed photography.

```text
A pristine snowglobe featuring a winter scene sits peacefully. The globe violently explodes, sending glass, water, and glittering fake snow in all directions. The scene is captured with high-speed photography.
```

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/demos/fine_tuner/configs/lora.yaml#L46) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · Prompts copied unchanged from the demo script and the LoRA example configs. Genmo's own repository (genmoai/mochi) is no longer public, so the links point to the same commit kept in its fork network. © 2024 Genmo, Apache-2.0. · [▶ Sample clip](https://replicate.delivery/xezq/CfKnavergFottkJmh9Qzizc82XSjm3e081aoeETAyMEsSGcPB/output.mp4)</sub>

### Pocket watch bursting into gears

Names the parts that fly apart and fixes a warm brass colour palette.

```text
A vintage pocket watch ticks quietly on an antique desk. Suddenly, it explodes into gears, springs and metal fragments that scatter through the air. The scene is richly detailed with warm, brass tones.
```

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/demos/fine_tuner/configs/lora.yaml#L47) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · Prompts copied unchanged from the demo script and the LoRA example configs. Genmo's own repository (genmoai/mochi) is no longer public, so the links point to the same commit kept in its fork network. © 2024 Genmo, Apache-2.0.</sub>

### Cello decaying into sawdust

Describes the breakdown in stages: wood, then body, then strings, under a single spotlight.

```text
A cello is propped up against a wall, a single spotlight illuminating it. The wooden surface begins to decay into fine sawdust, the instrument gradually breaking apart as its form disintegrates into a cloud of earthen particles. The strings unravel into delicate fibers that float amidst the swirling wooden dust. The scene is vibrant and colorful.
```

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/contrib/modal/lora.yaml#L48) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · Prompts copied unchanged from the demo script and the LoRA example configs. Genmo's own repository (genmoai/mochi) is no longer public, so the links point to the same commit kept in its fork network. © 2024 Genmo, Apache-2.0.</sub>

## HeyGen

### Voice-over explainer about camera aperture

Voice-over only: say no avatar, then give palette, line weight, motion feel and a concept sequence.

```text
Create a 1-minute video about camera aperture. Use minimal science diagrams and visualizations. No avatar needed, only voice-over. Cool neutrals (navy, cyan), thin-line diagrams, and slow elegant motion. B-roll is abstract scientific illustrations. Sequencing: definition → diagram expansion → conceptual layering, with fade-through transitions.
```

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/references/official-prompt-guide.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · © 2026 HeyGen (MIT). Prompts copied unchanged (surrounding quote marks and code fences removed); Chinese translations added.</sub>

### Avatar-led phishing compliance training

Presenter, topic, required content and how motion graphics should support it, in four sentences.

```text
Use a professional female avatar. Make a compliance training video explaining phishing in detail. Use examples and list top watch-outs. Leverage motion graphics as A-roll overlay and B-roll to help explain core concepts.
```

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/references/official-prompt-guide.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · © 2026 HeyGen (MIT). Prompts copied unchanged (surrounding quote marks and code fences removed); Chinese translations added.</sub>

### Five-layer data B-roll scene

Stack background, hero number, cards, ticker and effects, each with a motion verb (SLAMS, CASCADE, COUNTS UP).

```text
SCENE 2 — FULL SCREEN B-ROLL (12s)
[NO AVATAR — motion graphic only]
VOICEOVER: "One-point-eight-five million signups. Twenty-eight percent month over month."
LAYER 1: Dark #1a1a1a background with thin grid lines pulsing at 8% opacity.
LAYER 2: "1.85M" SLAMS in from left, white Bold 140pt. "+28% MoM" appears in amber.
LAYER 3: Three stat cards CASCADE from top-right, staggered 0.3s.
         Each number COUNTS UP from 0.
LAYER 4: Bottom ticker scrolls: "Non-brand search +36% • Brand impressions 9.2M"
LAYER 5: Grid lines RIPPLE outward on "1.85M" slam.
Hard cut.
```

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/references/motion-vocabulary.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · © 2026 HeyGen (MIT). Prompts copied unchanged (surrounding quote marks and code fences removed); Chinese translations added.</sub>

### Reusable catchall style block

A closing block to reuse on any video: colors, media types for B-roll and chapter structure.

```text
Use minimal, clean styled visuals. Blue, black, and white as main colors.
Leverage motion graphics as B-rolls and A-roll overlays. Use AI videos when necessary.
When real-world footage is needed, use Stock Media.
Include an intro sequence, outro sequence, and chapter breaks using Motion Graphics.
```

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/references/official-prompt-guide.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · © 2026 HeyGen (MIT). Prompts copied unchanged (surrounding quote marks and code fences removed); Chinese translations added.</sub>

### Neon terminal style block

A custom style in concrete terms: hex colors, type behaviour, overlays and transition rules.

```text
STYLE — NEON TERMINAL (custom): Black #0a0a0a background, neon green #00FF41 text,
cyan #00E5FF highlights. Monospaced type throughout. Terminal cursor blinks.
Text types on character by character. Scan-line overlay at 5% opacity.
Hard cuts only. Matrix-style code rain in transitions.
```

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/references/prompt-styles.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · © 2026 HeyGen (MIT). Prompts copied unchanged (surrounding quote marks and code fences removed); Chinese translations added.</sub>

### Anchor a screenshot to the moment it appears

Uploaded assets need a line saying what they are and when to show them.

```text
Use the uploaded dashboard screenshot as B-roll when discussing analytics
```

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-avatar/references/asset-routing.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · © 2026 HeyGen (MIT). Prompts copied unchanged (surrounding quote marks and code fences removed); Chinese translations added.</sub>

### Treat the script as a concept, not a transcript

Appended to agent video prompts so the script gets expanded to fill the duration instead of padded with dead air.

```text
This script is a concept and theme to convey — not a verbatim transcript. You have full creative freedom to expand, elaborate, add examples, and fill the duration naturally. Do not pad with silence or pauses.
```

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/SKILL.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · © 2026 HeyGen (MIT). Prompts copied unchanged (surrounding quote marks and code fences removed); Chinese translations added.</sub>

### Gesture direction for a talking avatar

Avatar 6 motion_prompt: plain words for expression and gesture, kept separate from the spoken script.

```text
Smile warmly and use small, open-handed gestures.
```

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-avatar/references/heygen-models.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · © 2026 HeyGen (MIT). Prompts copied unchanged (surrounding quote marks and code fences removed); Chinese translations added.</sub>

## Genie

### First-person walk along a painted canal

World setup: viewpoint, place and art style, then concrete contact sounds (footsteps, water, leaves).

```text
First-person view walking along a sunlit cobblestone canal path inside a thick impasto oil painting. Audio: footsteps on stone, water lapping against canal walls, leaves rustling in a light breeze.
```

<sub>[Gemini Skills Genie 4 guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/genie-4-live-world/SKILL.md#quickstart-python-async-websocket-google-genai) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · Prompt strings copied unchanged from the skill's Python and JSON examples (decoded string values), Chinese translations added.</sub>

### Snow starts and lanterns light up mid-stream

Mid-session steering: one short sentence changes weather and lighting while the world keeps running.

```text
Soft snow begins falling across the canal and lanterns light up.
```

<sub>[Gemini Skills Genie 4 guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/genie-4-live-world/SKILL.md#quickstart-python-async-websocket-google-genai) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · Prompt strings copied unchanged from the skill's Python and JSON examples (decoded string values), Chinese translations added.</sub>

### Rainy walk down a lantern-lit Kyoto alley

The guide prefers first-person walking and physical foley over music or engine drones.

```text
First-person walk through a lantern-lit Kyoto alley in light rain. Audio: footsteps on wet stone, rain pattering on wooden eaves.
```

<sub>[Gemini Skills Genie 4 guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/genie-4-live-world/SKILL.md#1-world_setup-mandatory-first-client-event) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · Prompt strings copied unchanged from the skill's Python and JSON examples (decoded string values), Chinese translations added.</sub>

### A merchant invites you in from the rain

Steers in a character with a spoken line: the event, the action, then the quoted speech.

```text
A wooden shop door opens ahead and a merchant waves, saying "Come in out of the rain!"
```

<sub>[Gemini Skills Genie 4 guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/genie-4-live-world/SKILL.md#3-mid-session-input-steering--dialogue) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · Prompt strings copied unchanged from the skill's Python and JSON examples (decoded string values), Chinese translations added.</sub>

## Lucy

### Outfit into a white satin wedding gown

After the change verb it lists fabric, fit, sleeves, hem and light, far clearer than 'change the clothes'.

```text
Change the outfit to a white wedding dress with flowing satin fabric, fitted bodice, lace sleeves, soft pleats, delicate embroidery along the neckline, subtle pearl sheen, floor-length hem, natural studio lighting, and centered composition.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/examples/basic-lucy-edit-dev.json) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT.</sub>

### Shirt into a patterned kimono

Uses the 'Change' trigger word for clothing, then names the new garment's shape and fabric.

```text
Change the shirt to a kimono with wide sleeves and patterned fabric.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L187) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT.</sub>

### Person replaced by a striped tiger

'Replace' swaps the whole subject; fur, build and eyes say what the new one looks like.

```text
Replace the person with a tiger, striped orange fur, muscular build, and glowing green eyes.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L192) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT.</sub>

### Person replaced by a 2D anime character

A style word plus a few visible traits; the new character keeps the original motion.

```text
Replace the person with an 2D anime character, big eyes, blue gown and battle scars.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L193) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT.</sub>

### Apple becomes a glowing crystal ball

An object swap at a similar size, which the guide says preserves structure best.

```text
Replace the apple with a glowing crystal ball emitting blue light.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L198) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT.</sub>

### Jacket recoloured to glossy deep red leather

A colour change written with material and finish, which helps one of the less reliable edit types.

```text
Change the jacket color to deep red leather with a glossy finish.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L203) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT.</sub>

### Add a jewelled golden crown

'Add' for a wearable prop, with its material and decoration named.

```text
Add a golden crown on the person’s head, decorated with ornate jewels.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L208) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT.</sub>

### Sunny beach turned into a snowy tundra

'Transform' changes the whole scene; the guide warns it may change the person's look too.

```text
Transform the sunny beach into a snowy tundra with falling snowflakes.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L213) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT.</sub>

### Man replaced by an alien in the same jacket

Keeping 'the same leather jacket' in the sentence holds the outfit while the body changes.

```text
Replace the man with an alien wearing the same leather jacket.
```

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L103) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · Prompts copied unchanged from the example workflow, the README prompting guide and its demo captions. They were written for Lucy Edit, Decart's instruction-based editing model. © 2025 Decart AI, MIT. · [▶ Sample clip](https://github.com/user-attachments/assets/0ac94178-ce03-4e9d-9326-676fe6146bc6)</sub>

### Try on a blue denim jacket

The official 'Substitute' pattern: what to replace, then the garment's colour, material and fit.

```text
Substitute the current top with a classic blue denim jacket with a relaxed fit
```

<sub>[Decart virtual try-on examples](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/README.md?plain=1#L92) · [MIT](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/LICENSE) · Prompts copied unchanged from the README; they drive Lucy's real-time try-on model together with a garment image. © 2026 Decart AI, MIT.</sub>

### Try on a red plaid flannel shirt

Names pattern and fabric; 'the current top' works even when you don't know what the person wears.

```text
Substitute the current top with a red plaid flannel shirt with a relaxed fit
```

<sub>[Decart virtual try-on examples](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/README.md?plain=1#L120) · [MIT](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/LICENSE) · Prompts copied unchanged from the README; they drive Lucy's real-time try-on model together with a garment image. © 2026 Decart AI, MIT.</sub>

### Add a wide-brimmed straw hat

'Add' is for items the person isn't wearing yet, with one clear shape detail.

```text
Add a wide-brimmed straw hat to the person's head
```

<sub>[Decart virtual try-on examples](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/README.md?plain=1#L121) · [MIT](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/LICENSE) · Prompts copied unchanged from the README; they drive Lucy's real-time try-on model together with a garment image. © 2026 Decart AI, MIT.</sub>

## Atlas

### Move into a photographed room and circle the table

A flythrough request from one photo: name the entry move and what to circle.

```text
Make a video that moves into the room in this photo and circles the table.
```

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/README.md) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · © 2026 World Labs Technologies, Inc. (Apache-2.0). Requests copied unchanged from the README and the atlas-flythrough evals; Chinese translations added.</sub>

### Eight-second orbit inside a bookshop

Adding a duration and 'once' pins down how far the orbit travels.

```text
Make an 8-second video that goes into the room in evals/files/bookshop.jpg and circles the display table once.
```

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/skills/atlas-flythrough/evals/evals.json) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · © 2026 World Labs Technologies, Inc. (Apache-2.0). Requests copied unchanged from the README and the atlas-flythrough evals; Chinese translations added.</sub>

### Open-ended flythrough of a bookshop

An open request: the skill builds the room out first, then picks a path that ends on a new view.

```text
Make a flythrough video of the room in evals/files/bookshop.jpg.
```

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/skills/atlas-flythrough/evals/evals.json) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · © 2026 World Labs Technologies, Inc. (Apache-2.0). Requests copied unchanged from the README and the atlas-flythrough evals; Chinese translations added.</sub>

### Four-second push-in with a slight right turn

Direction, length and 'don't check in' get a short push-in with no back-and-forth.

```text
From evals/files/bookshop.jpg, make a 4-second push toward the display table with a slight turn to the right. Don't check in with me, just deliver the video.
```

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/skills/atlas-flythrough/evals/evals.json) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · © 2026 World Labs Technologies, Inc. (Apache-2.0). Requests copied unchanged from the README and the atlas-flythrough evals; Chinese translations added.</sub>

## Cosmos

### Molten metal pour in a foundry (JSON)

Every element gets its own entry and the sound is described too, for a locked-off industrial shot with audio.

```text
{
  "subjects": [
    {
      "description": "A large industrial crucible (ladle) made of heavy steel, blackened and scorched from repeated use, with a wide rim tilted to pour. Its interior glows incandescent orange-yellow from the molten metal it contains.",
      "appearance_details": "Riveted metal body, reinforcement bands, heat-scarred exterior with rust and slag crust, bright emissive opening at the pouring lip",
      "relationship": "Primary source of the molten metal stream flowing into the mold below",
      "location": "Top-left of frame",
      "relative_size": "Large within frame",
      "orientation": "Tilted forward and downward, spout angled toward the mold",
      "pose": "Suspended and tipped for pouring",
      "action": "Pouring molten metal in a continuous stream",
      "state_changes": "No significant change; steady pour maintained throughout.",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 1,
      "number_of_arms": 0,
      "number_of_legs": 0
    },
    {
      "description": "A long vertical stream of molten metal flowing from the crucible to the mold, glowing with fierce orange, yellow, and near-white hues, throwing off a constant shower of sparks.",
      "appearance_details": "Liquid, ribbon-like stream with shimmering luminous surface, pulsing brightness, sparks arcing outward and falling in bright trails",
      "relationship": "Connects crucible to mold; central visual element of the scene",
      "location": "Center of frame, extending vertically",
      "relative_size": "Large within frame",
      "orientation": "Flowing downward",
      "pose": "Elongated vertical column of liquid metal",
      "action": "Cascading steadily into the mold with sparks scattering outward",
      "state_changes": "No significant change; continuous flow and sparking.",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 1,
      "number_of_arms": 0,
      "number_of_legs": 0
    },
    {
      "description": "A heavy industrial mold receiving the molten metal, its rim glowing from the intense heat as the liquid fills it.",
      "appearance_details": "Thick steel sides, scorched surfaces, incandescent pool forming at the top, splashes and sparks erupting on impact",
      "relationship": "Receiver of the molten stream from the crucible above",
      "location": "Lower center of frame",
      "relative_size": "Medium within frame",
      "orientation": "Facing upward to receive pour",
      "pose": "Stationary, fixed in place",
      "action": "Being filled with molten metal; emitting sparks at the impact point",
      "state_changes": "No significant change; fill level rises imperceptibly.",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 1,
      "number_of_arms": 0,
      "number_of_legs": 0
    }
  ],
  "background_setting": "The interior of a heavy steel mill or foundry, filled with industrial machinery: support girders, catwalks, overhead gantries, conveyor belts, pipes, and control equipment. The space is cavernous and dim, with silhouetted structures receding into the darkness, all bathed in the warm orange glow cast by the molten metal. Residual smoke and heat haze drift through the air.",
  "lighting": {
    "conditions": "Low ambient industrial lighting dominated by the intense incandescent glow of the molten metal",
    "direction": "Primary light source emanates from the pouring stream at center-left, radiating outward",
    "shadows": "Deep, long shadows cast behind machinery; harsh contrast between glowing foreground and dark background",
    "illumination_effect": "Dramatic chiaroscuro bathing the entire scene in warm orange and amber tones, with flickering highlights from sparks"
  },
  "aesthetics": {
    "composition": "Diagonal flow from upper-left crucible down to lower-center mold, with the glowing stream as the visual spine of the frame; dark industrial structures frame the scene",
    "color_scheme": "Dominant fiery oranges, yellows, and whites at the molten stream; deep blacks, charcoals, and rust browns in the surroundings",
    "mood_atmosphere": "Intense, powerful, industrial, dangerous, hypnotic",
    "patterns": ""
  },
  "cinematography": {
    "camera_motion": "Static",
    "framing": "Wide shot",
    "camera_angle": "Eye-level",
    "depth_of_field": "Deep",
    "focus": "Sharp focus on the molten stream and pouring point",
    "lens_focal_length": "Standard wide-angle, approximately 28-35mm equivalent"
  },
  "style_medium": "Live-action video",
  "artistic_style": "Realistic industrial documentary cinematography",
  "context": "Documentation of a steel mill casting operation where molten metal is poured from a ladle into a mold",
  "actions": [
    {
      "time": "0:00-0:05",
      "description": "The crucible steadily pours a glowing stream of molten metal into the mold below, with sparks continuously scattering outward from the impact point."
    }
  ],
  "text_and_signage_elements": [],
  "segments": [
    {
      "segment_index": 0,
      "time_range": "0:00-0:05",
      "description": "A wide static view of a foundry interior as a tilted crucible pours a continuous stream of incandescent molten metal into a waiting mold. Sparks fly in bright arcs around the pouring point, and the surrounding machinery is silhouetted and lit by the fiery glow.",
      "key_changes": "No significant changes; the pour and sparks continue uniformly throughout.",
      "camera": "Static locked-off shot with no movement"
    }
  ],
  "transitions": [],
  "temporal_caption": "From 0:00 to 0:05, the scene remains a continuous, steady industrial pour: molten metal flows from the tilted crucible at the upper left in a glowing vertical stream down into the mold at the lower center. Sparks burst outward constantly from the point where the metal strikes the mold, radiating in bright arcs. The surrounding machinery, conveyor belt system, and structural supports remain bathed in warm orange light throughout, with no change in camera position or in the progress of the pour.",
  "audio_description": "A low, constant roar of flowing molten metal dominates the soundscape, layered with crackling and hissing from sparks, the deep hum of industrial machinery, distant clanking of metal, and the faint whoosh of heat and air currents within the mill.",
  "resolution": {
    "W": 1280,
    "H": 720
  },
  "aspect_ratio": "16,9",
  "duration": "5s",
  "fps": 24
}
```

<sub>[NVIDIA Cosmos Framework example inputs](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/inputs/omni/t2v.json) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/LICENSE) · Prompts copied from the example inputs; for JSON input files only the text of the prompt field is kept (JSON escapes decoded). © 2026 NVIDIA Corporation & Affiliates, OpenMDW-1.1.</sub>

### Robot arm pouring liquid into a glass

A caption-style video-to-video prompt: what moves, what stays still and how the clip ends.

```text
A robotic arm, primarily white with black joints and cables, is shown in a clean, modern indoor setting with a white tabletop. The arm, equipped with a gripper holding a small, light green pitcher, is positioned above a clear glass containing a reddish-brown liquid and a spoon. The robotic arm is in the process of pouring a transparent liquid into the glass. To the left of the pitcher, there is an opened jar with a similar reddish-brown substance visible through its transparent body. In the background, a vase with white flowers and a brown couch are partially visible, adding to the contemporary ambiance. The lighting is bright, casting soft shadows on the table. The robotic arm's movements are smooth and controlled, demonstrating precision in its task. As the video progresses, the robotic arm completes the pour, leaving the glass half-filled with the reddish-brown liquid. The jar remains untouched throughout the sequence, and the spoon inside the glass remains stationary. The other robotic arm on the right side also stays stationary throughout the video. The final frame captures the robotic arm with the pitcher finishing the pour, with the glass now filled to a higher level, while the pitcher is slightly tilted but still held securely by the gripper.
```

<sub>[NVIDIA Cosmos Framework example inputs](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/inputs/omni/v2v.json) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/LICENSE) · Prompts copied from the example inputs; for JSON input files only the text of the prompt field is kept (JSON escapes decoded). © 2026 NVIDIA Corporation & Affiliates, OpenMDW-1.1.</sub>

### Falling rocks and a sudden stop (short input)

The plain input Cosmos's prompt upsampler turns into structured JSON, like the dashcam rockfall prompt.

```text
A car is driving fast. Rocks start falling from the mountains. The car makes a sudden stop.
```

<sub>[NVIDIA Cosmos Framework example inputs](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/inputs/prompt_upsampler/prompts_i2v.txt#L1) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/LICENSE) · Prompts copied from the example inputs; for JSON input files only the text of the prompt field is kept (JSON escapes decoded). © 2026 NVIDIA Corporation & Affiliates, OpenMDW-1.1.</sub>

### Dashcam rockfall and emergency stop (JSON)

Splits the first-frame scene into subjects, light, camera and timed actions, and writes the sound second by second.

```text
{
    "subjects": [
      {
        "description": "A car (viewed from the driver's perspective/dashcam) traveling along a coastal mountain road. The vehicle's grey dashboard and windshield frame are visible at the bottom of the frame.",
        "appearance_details": "Grey/dark interior dashboard, windshield wipers visible, clean windshield providing clear view of the road ahead",
        "relationship": "Primary subject and point-of-view vehicle navigating the mountain road",
        "location": "Bottom foreground, providing the POV perspective",
        "relative_size": "Large within frame (dashboard occupies bottom portion)",
        "orientation": "Facing forward along the road direction",
        "pose": "",
        "action": "Driving fast along the curved coastal road, then making a sudden emergency stop",
        "state_changes": "Transitions from fast forward motion to abrupt deceleration and complete stop",
        "clothing": "",
        "expression": "",
        "gender": "",
        "age": "",
        "skin_tone_and_texture": "",
        "facial_features": "",
        "number_of_subjects": 1,
        "number_of_arms": 0,
        "number_of_legs": 0
      },
      {
        "description": "Falling rocks and debris from the steep rocky mountain cliff face, creating a landslide that tumbles down toward the road surface",
        "appearance_details": "Grey and brown angular rocks of various sizes, accompanied by dust and smaller debris, mixed with displaced green vegetation",
        "relationship": "Obstacle that forces the car to make an emergency stop",
        "location": "Center and center-right of frame, falling from the mountain cliff face toward the road",
        "relative_size": "Medium within frame, growing larger as rocks approach the road",
        "orientation": "Falling downward from the cliff face",
        "pose": "",
        "action": "Tumbling and cascading down the steep rocky mountainside toward the road",
        "state_changes": "Begins as small movement on the cliff face, escalates into a significant rockfall with dust cloud",
        "clothing": "",
        "expression": "",
        "gender": "",
        "age": "",
        "skin_tone_and_texture": "",
        "facial_features": "",
        "number_of_subjects": 0,
        "number_of_arms": 0,
        "number_of_legs": 0
      }
    ],
    "background_setting": "A dramatic coastal mountain highway carved along steep rocky cliffs. The road is a well-maintained two-lane highway with white dashed center lines, solid white edge lines, and raised reflective road markers. A metal guardrail runs along the right side protecting from a drop toward the ocean. The mountain rises steeply on the left with exposed grey and brown rock faces partially covered with lush green native vegetation including ferns and shrubs. The ocean is visible in the distance to the right under a partly cloudy blue sky. The road curves sharply to the left around the mountain headland.",
    "lighting": {
      "conditions": "Bright natural daylight with partly cloudy skies, strong ambient illumination",
      "direction": "Top-lit and slightly front-lit from the sun positioned high in the sky",
      "shadows": "Moderate shadows cast by the mountain cliff creating areas of shade on the road and vegetation, soft shadows from clouds",
      "illumination_effect": "Bright, clear visibility with good contrast between the sunlit road surface and shaded mountain areas, natural coastal light"
    },
    "aesthetics": {
      "composition": "Driver's POV/dashcam perspective with the road curving ahead as the central leading line, mountain dominating the upper-left portion, ocean visible to the right, dashboard framing the bottom",
      "color_scheme": "Dominant greens from vegetation, grey-brown rocky cliff faces, dark grey asphalt road with white markings, blue sky and ocean, yellow warning sign providing accent color",
      "mood_atmosphere": "Initially scenic and adventurous, transitioning to tense and dangerous as the landslide occurs",
      "patterns": "Repeating metal guardrail posts along the right side, dashed center line markings, layered rock strata on the cliff face"
    },
    "cinematography": {
      "camera_motion": "Forward-moving dashcam perspective with slight vibration from vehicle speed, sudden forward lurch during emergency braking",
      "framing": "Wide shot from driver's POV through windshield",
      "camera_angle": "Eye-level from driver's seated position",
      "depth_of_field": "Deep",
      "focus": "Road ahead and mountain cliff face in sharp focus",
      "lens_focal_length": "Wide-angle (approximately 28-35mm equivalent)"
    },
    "style_medium": "Live-action video",
    "artistic_style": "Realistic dashcam footage, dramatic documentary style",
    "context": "Dashcam footage capturing a dangerous landslide event on a coastal mountain highway, requiring emergency driving maneuver",
    "actions": [
      {
        "time": "0:00-0:03",
        "description": "The car drives fast along the winding coastal mountain road, approaching the left curve with the road rushing beneath"
      },
      {
        "time": "0:03-0:05",
        "description": "Rocks begin to dislodge from the steep cliff face ahead, tumbling down with increasing intensity as a landslide develops, dust rising from impacts"
      },
      {
        "time": "0:05-0:07",
        "description": "The car makes a sudden emergency stop, the camera lurching forward from the deceleration as rocks and debris continue falling onto the road ahead"
      }
    ],
    "text_and_signage_elements": [
      {
        "text": "Left curve arrow",
        "category": "scene_sign",
        "appearance": "Black arrow on yellow diamond-shaped warning sign, mounted on a metal pole",
        "spatial_temporal": "Left side of road, visible from 0:00 and passing by as car moves forward",
        "context": "Road warning sign indicating a sharp left curve ahead, standard highway signage"
      }
    ],
    "segments": [
      {
        "segment_index": 0,
        "time_range": "0:00-0:03",
        "description": "The car speeds along the scenic coastal mountain highway, navigating the curve. The road surface rushes beneath, white lines blur slightly from speed, and the mountain looms ahead.",
        "key_changes": "Road perspective shifts as car navigates the curve, passing the warning sign, guardrail moves in peripheral view",
        "camera": "Forward-moving dashcam with slight road vibration, steady forward momentum"
      },
      {
        "segment_index": 1,
        "time_range": "0:03-0:05",
        "description": "Rocks begin breaking loose from the cliff face ahead. Small stones first, then larger boulders cascade down the mountainside creating a growing dust cloud and debris field on and near the road.",
        "key_changes": "Mountain transitions from static backdrop to active hazard, dust cloud forms, debris appears on road surface ahead",
        "camera": "Still moving forward but beginning to slow, slight camera shake increases"
      },
      {
        "segment_index": 2,
        "time_range": "0:05-0:07",
        "description": "The car performs an emergency stop. The camera pitches forward from sudden braking force. The vehicle comes to a complete halt with the landslide debris visible on the road ahead, dust still settling.",
        "key_changes": "Rapid deceleration, camera lurches forward then settles, motion stops completely, dust and small rocks still visible falling",
        "camera": "Abrupt forward pitch from braking, then stabilizes to static as vehicle stops"
      }
    ],
    "transitions": [],
    "temporal_caption": "The video begins with a dashcam view of a car driving fast along a scenic coastal mountain road, the asphalt rushing beneath and a sharp left curve sign visible on the left. The car navigates the curve at speed with the steep rocky cliff towering above and the ocean visible to the right. Around the 3-second mark, small rocks begin to dislodge from the cliff face ahead, quickly escalating into a significant rockfall with larger boulders tumbling down the mountainside and a dust cloud forming. By second 5, the driver reacts with emergency braking - the camera lurches forward dramatically from the sudden deceleration. The car comes to a complete stop by second 6-7, with the road ahead partially blocked by fallen rocks and debris, dust still settling in the air around the landslide zone.",
    "audio_description": "Initially the sound of a car engine at moderate-high RPM and tire noise on asphalt with wind passing over the vehicle. Around second 3, the rumbling and cracking sounds of rocks breaking loose begin, growing louder with impacts of stones hitting the road surface and each other. Loud thuds and crashes as larger rocks land. At second 5, the sharp screech of tires braking hard on asphalt, followed by the settling sounds of smaller pebbles and dust, with distant rumbling of the remaining rockfall subsiding.",
    "resolution": {
      "W": 1280,
      "H": 720
    },
    "aspect_ratio": "16,9",
    "duration": "7s",
    "fps": 24
  }
```

<sub>[NVIDIA Cosmos repository (Cosmos 3 skills)](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/cosmos3-inference-generate-media/assets/prompts/image2video/car_driving.json) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/LICENSE) · Prompts copied unchanged from the Cosmos 3 skill assets. © 2026 NVIDIA Corporation & Affiliates, OpenMDW-1.1. · [▶ Sample clip](https://huggingface.co/nvidia/Cosmos3-Super/resolve/db27758060060da6dce1ef468d6ff0f5275bb27d/assets/example_i2vs_output.mp4)</sub>

### Slow zoom onto a cliff lighthouse

Only three facts: the shot angle, the sea under an overcast sky and one slow zoom target.

```text
Cinematic high-angle shot of a coastal lighthouse on a rugged cliff. The ocean ripples and shines under overcast light as the camera slowly zooms in on the red-roofed structure.
```

<sub>[NVIDIA Cosmos repository (Cosmos 3 skills)](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/cosmos3-inference-action/assets/prompts/lighthouse.txt) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/LICENSE) · Prompts copied unchanged from the Cosmos 3 skill assets. © 2026 NVIDIA Corporation & Affiliates, OpenMDW-1.1.</sub>

### Misty peak beyond still water

Orders the view from foreground water to hills to peak, so the depth reads clearly.

```text
A serene landscape video of a calm body of water in the foreground, leading up to rolling green pastoral hills and a prominent mountain peak partially shrouded in low-hanging fog under a moody, overcast gray sky.
```

<sub>[NVIDIA Cosmos repository (Cosmos 3 skills)](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/cosmos3-inference-action/assets/prompts/mountain.txt) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/LICENSE) · Prompts copied unchanged from the Cosmos 3 skill assets. © 2026 NVIDIA Corporation & Affiliates, OpenMDW-1.1.</sub>

### Twilight terrace with a solar canopy

Names each architectural part precisely, which keeps the structure coherent.

```text
An architectural video of a modern elevated terrace at twilight, characterized by a large, intricate white geometric canopy supporting integrated solar panels, slatted wooden benches, and a unique cylindrical wooden seating pod, overlooking a distant campus.
```

<sub>[NVIDIA Cosmos repository (Cosmos 3 skills)](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/cosmos3-inference-action/assets/prompts/solar.txt) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/LICENSE) · Prompts copied unchanged from the Cosmos 3 skill assets. © 2026 NVIDIA Corporation & Affiliates, OpenMDW-1.1.</sub>

## Claude Opus

### Why a torn QR code still scans

One plain sentence with a length and a question is enough when the agent's system prompt already plans and reviews scenes.

```text
Make a 30-second explainer video on how a QR code still scans with a corner torn off.
```

<sub>[Anthropic Skills: Managed Agents quickstarts](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/claude-api/shared/managed-agents-quickstarts/video-explainer-maker.md?plain=1#L99) · [Apache-2.0](https://github.com/anthropics/skills/blob/main/skills/claude-api/LICENSE.txt) · Prompt copied unchanged; the quickstart sends it to an agent whose system prompt (not reproduced here) plans, renders and reviews the video.</sub>

### One-take launch film riding a single timeline line

Film-scale prompting: a camera contract (sweep, rest, no cuts) and three persistent elements bind many effects into one film.

```text
Make a ~60-second 1920x1080 promo film for HyperFrames — the open-source framework that turns hand-authored HTML and GSAP animation into deterministic, frame-accurate video. The film's concept IS the product: the viewer travels along one literal timeline — the thing HyperFrames is built on — from the first typed character to the finished MP4. Everything true, nothing invented: real catalog counts, real cloud regions, real product surfaces.

**Design system: the provided `frame.md` is the single source of brand truth — read it first and obey it exactly.** It is the real HyperFrames brand (by HeyGen), dark-first: flat near-black ground (`--page-bg` `#0a0a0a`), greyscale text hierarchy (`#fafafa` / `#a1a1aa` / `#71717a`), and **mint `#3CE6AC` used sparingly as the single accent — mint means go / primary / active**. The mint→cyan gradient (`#3CE6AC → #00E3FF`) appears in exactly one place in the whole film: the final CTA lockup. Typography from the file: **ABC Solar Display 700** for the display lockups ("WRITE HTML." / "WRITE HTML. RENDER VIDEO."), **TT Norms Pro** for everything else, **TT Norms Pro Mono** for all machine-flavored text (code, commands, timecodes, counts, region labels) with `tabular-nums`. Sentence case everywhere except small uppercase letter-spaced eyebrows. Glass surfaces use the file's `--glass-*` tokens with real backdrop blur. Radii, borders, shadows, and easing curves come from the file's tokens (`--ease-out-quint` entrances, `--ease-spring` count-bumps). Font files are provided as woff2 assets — bundle them, don't fetch from the network.

**Cinematography contract (the most important section — this is what the film lives or dies on):**
- ONE continuous camera journey with a dwell-and-sweep rhythm. The whole film is a single wide world (one large scene space) that the camera dollies across — left to right, with occasional push-ins and one descent — in one unbroken move with NO hard cuts anywhere except inside the two sanctioned seam moments named below. The rhythm: the camera SWEEPS between regions, then eases to a genuine REST at each region's hero moment — a full stop of roughly 1.5–2.5 seconds while the main point lands (the hero count completing, the kicker stamping, the spoken caption line, the check completing) — then accelerates away. The dwell is what gives the sweep meaning: without the rest, emphasis dies mid-motion. During a dwell the WORLD keeps resolving (counters tick, labels stamp, secondary motion continues) — the camera rests, the film never freezes.
- Scene changes happen by ARRIVING, not cutting. The next region is already visible at the edge of frame before the camera reaches it; the previous region exits by parallax, not by fade-out.
- NO slideshow tells: no element cluster that fades in centered, sits, and fades out; no region that reads as a static slide while the camera happens to pass; no motion that is just shaking or idling in place. Motion = the camera's travel + elements entering along the direction of travel + elements the camera hands off between regions.
- Three persistent elements thread the ENTIRE film and are never absent:
  1. **The wire** — a 3px ink-colored horizontal line, the literal timeline. It is the film's spine: every region hangs off it, the camera follows it, and it visibly continues into the next region at all times. It may bend, split into tracks, become a waveform, arc across a map, spiral into 3D — but it is always the same continuous line.
  2. **The ruler** — a thin frame-ruler chrome strip across the top: tick marks, a running timecode, and a playhead marker that advances in sync with the film's actual playback time (at t=30s the playhead is at 30s). The ruler is the product's own UI language and it never leaves.
  3. **The clip card** — the `<div class="clip">` typed in the opening travels the whole journey: it slides onto the wire as a clip chip after being typed, rides ahead of the camera between regions (handing itself off — visible leaving one region and arriving in the next), and is the thing that finally renders at the end. It is the protagonist. **The chip sits ON the wire at every moment: bind its position to the wire's actual path geometry (sample the drawn path, seek-safe), never keyframe it independently — through every bend, arc, waveform, and dive, the chip visibly hugs the line. A chip floating off-path breaks the story.**

**Message, stated once:** "Write HTML. Render video." — opening hook and closing lockup. Arc: Type → Mount → Measure → Everywhere → Material → Surface → Rhythm → Depth → Render. Audience: developers evaluating a programmable video tool. Mood: focused build-up that keeps accelerating, resolving confident and warm at the render.

**Direction (every region obeys it):**
- Brand restraint per `frame.md`: the world is greyscale-on-near-black; `ground` `#0a0a0a` and mint `ink` `#3CE6AC` are declared as the two composition variables. The wire, the playhead, active chips, and each region's single hero accent are mint; everything else is the greyscale text/border hierarchy. No other hue anywhere — except cyan `#00E3FF`, which exists only inside the one sanctioned mint→cyan gradient on the final CTA.
- VO-paced reveals: each region's elements land on their spoken cues as the camera arrives; secondary elements keep resolving while the camera is present; the region is complete just as the camera accelerates away.
- Permanent chrome: the ruler (persistent element 2) plus a faint ink grid at ~8% opacity over the ground, everywhere in the world.
- Density: every region fills three roles — one focal element at display scale, at least two supporting elements on their own cues, and the chrome/wire. Asymmetric compositions; display type ~a tenth of frame width; three depth layers with parallax between them (foreground elements slide past faster than the wire plane, backdrop slower — the parallax is what sells the continuous travel).
- Negative list: no purple-blue AI gradients, no bokeh, no real browser/OS chrome screenshots, no stock photography, no third hue, no unseeded randomness, no static holds mid-film (the only near-still moment is the final lockup breath).
- SFX from the media pipeline's library on the visual hits: keystrokes at the opening, a soft whoosh at each region handoff, ticks on counters and beat cuts, one riser into the render moment, one stamp on the lockup. All under the VO.

**The journey (regions along the wire, ~timings; the camera flows through these, they are NOT cuts):**

**Type (0–7s).** Black-on-charcoal close-up: a cursor types real HyperFrames markup character by character — `<div class="clip" data-start="0" data-duration="4">` and a `gsap.timeline({ paused: true })` line. As the typed line completes, the text's baseline extends and becomes **the wire** — the underline literally grows into the timeline and the camera begins its dolly along it. The typed div folds into a compact clip chip (persistent element 3) that drops onto the wire. Kinetic display type states "WRITE HTML." as the travel begins.

**Mount (7–14s).** Traveling along the wire: it splits into three parallel track lanes; clip chips slide in along the direction of travel and seat onto the lanes on their spoken cues (audio track chip, video track chip, our protagonist chip among them). Small mono labels (`data-start`, `data-track-index`) tag themselves onto chips as the camera passes. The lanes merge back to one wire as the camera accelerates out.

**Measure (14–21s).** The wire becomes a chart baseline (same line, same thickness — no cut): adapt the **`data-chart` registry block** — six labeled bars rise from the wire itself on spoken cues while a hero numeral counts up beside them in huge tabular mono: **50+ CATALOG BLOCKS** (the real registry count; supporting chips: 19 AGENT SKILLS · 7 RUNTIME ADAPTERS — also real). The bars recede by parallax as the camera moves on; the tallest bar's top edge hands off into the next region's horizon.

**Everywhere (21–28s).** The wire arcs and the ground falls away: adapt the **`world-map` registry block** — the dotted world map scrolls beneath while the wire becomes a great-circle route arcing across it. Real render infrastructure, truthfully labeled: pulses light up at AWS and Google Cloud regions (US-EAST-1 · EU-WEST-1 · AP-SOUTH-1) with a "CLOUD RENDER · LAMBDA + CLOUD RUN" kicker — HyperFrames' actual deploy targets. The map fades away as the wire descends into the next region — the pulses hold their size until the fade; nothing on the map ever shrinks.

**Material (28–39s).** The wire threads into a working canvas where footage is the material on the timeline: a real talking-head clip (generate a short clip of a person speaking one neutral line via the media pipeline's avatar video generation — it is material being processed, not a testimonial; **transcode it to HEVC `hvc1`** so the automatic proxy subsystem carries preview) sits as a clip on the wire. The order of operations IS the story: as the camera arrives and BEFORE the person speaks, the framework mattes the footage — **the background peels away via background removal**, sliding off along the travel direction and leaving the cutout standing alone on the brand ground. THEN they speak, and the main **keywords of their own line — derived from the clip's transcription — land word-synced as huge display text BEHIND the cutout**, each keyword slamming in on its spoken moment with the subject's silhouette occluding it (the two-layer text-behind-subject plate); style the keyword type by adapting a bold **catalog caption component** (`caption-kinetic-slam` or similar) at display scale. A designed lower-third chip renders behind the subject. The clip's own audio ducks the BGM briefly; the VO resumes as the camera pulls away and the worked footage recedes by parallax.

**Surface (39–45s).** SANCTIONED SEAM #1: the camera pushes through an **`sdf-iris` shader transition** — the iris opens ONTO the continuation of the same wire (the wire is visible through the iris throughout; this is a lens the journey passes through, not a cut). Inside: frosted-glass inspector panels (real translucency — blur over what's behind; the product's Studio design language) hover above the wire carrying live values (`ease: power3.out`, a color token, an fps readout), over a **generated-artwork backdrop** — a flat abstract mural evoking motion trails, generated **palette-neutral (grayscale) and duotoned live by CSS** from the two variables so it re-skins with everything else. **The mural is a full-frame, screen-fixed backdrop: it never moves on screen — the widening iris circle alone reveals it already in place at full frame, it holds dead still while the wire, glass, and chip travel in front of it, and it exits by fading out. It must never slide, and the iris lens itself must render only its glowing ring — fully transparent outside the circle, no visible container.** Drifting `data-*` tags ride between mural and glass, clear of all text.

**Rhythm (45–52s).** The wire becomes a waveform: **resolve the BGM first, run `hyperframes beats` on it, and drive this region on the detected grid** — the waveform pulses and compact media cards (a lyric line, a photo card, a chart flash) snap onto the wire on real analyzed beats while the camera keeps traveling; each snap gets a tick SFX. At least six beat-hits. SANCTIONED SEAM #2: the beat-hits may hard-cut card content ON the beat — the sanctioned exception, because the camera itself never stops moving through them.

**Depth (52–56s).** The wire spirals off the flat plane into real 3D — a **Three.js scene via the frame adapter** (never CSS fake-3D): the camera descends following the wire as it coils around a rim-lit faceted form (ink material on charcoal), mono axis readouts landing on cue, then rises back to the plane with the wire leading the way out. The coil winds up out of the wire and collapses back onto it — its ends never float cut off in mid-air — and the protagonist chip joins the 3D scene for the crossing: it rides the wire straight through the coil's loops and passes behind the form with true depth occlusion, never floating over the geometry as a flat overlay.

**Render (56–60s).** The wire's end plugs into a render chip; the protagonist clip card from the opening arrives (callback — same chip, having traveled the whole film) and snaps into it. A **seeded confetti burst** fires — mulberry32, **seed 42, each piece holding position for exactly two frames before stepping** (stop-motion feel) — and the VO lands the honest punchline: identical on every render, because determinism is the whole point. "WRITE HTML. RENDER VIDEO." locks up with the install line `npx skills add heygen-com/hyperframes`. The camera finally eases to rest — the film's only true stillness, one breath before the end.

**Copy, quoted exactly:** opening "WRITE HTML." · stats "50+ CATALOG BLOCKS", "19 AGENT SKILLS", "7 RUNTIME ADAPTERS" · map kicker "CLOUD RENDER · LAMBDA + CLOUD RUN" · closing "WRITE HTML. RENDER VIDEO." + `npx skills add heygen-com/hyperframes`. The Material region's spoken line and typed code are yours to make real and legible — no lorem ipsum, no invented product claims anywhere.

**Technique, pinned:** continuous world-camera via GSAP transforms (the dolly is the film); parallax layers in every region; `data-chart`, `world-map`, `sdf-iris`, and a caption component adapted from the registry; per-character typing at the open; matched-motion handoffs at every region boundary (the wire IS the match); full footage pipeline (generated clip → HEVC → auto-proxy → background removal → lower-third → word-synced captions); real beat grid from `hyperframes beats`; real Three.js via the frame adapter; seeded two-frame-hold confetti; SFX on hits; VO-paced reveals throughout.

**Variables:** expose `ground` (default `#0a0a0a`) and `ink` (default `#3CE6AC`) as composition variables on the single root file, bound via CSS custom properties everywhere (including the duotoned mural), so one `--variables` call re-skins the entire journey. It will be rendered twice: the default brand palette, and a second full render with `{"ground":"#0d1420","ink":"#c8ff3d"}`.

**Architecture constraint (technical):** single composition file — one `index.html`, one variable scope. The world is one wide scene space traversed by a camera transform; regions may still be timed `class="clip"` sections synchronized to the camera's arrival (so capture stays efficient), but their positions form one continuous world and the wire + ruler + protagonist chip layers persist across 100% of the film. No `data-composition-src` sub-files.

**Voice & music:** confident, energetic female narration — Kokoro `af_sky`, passed explicitly via `--voice` — riding the journey's momentum (the VO never waits for the camera; the camera arrives on the VO). Driving, beat-forward electronic BGM from the catalog at the engine's default narration-bed volume; the same track feeds the Rhythm region's beat analysis.

**Negatives:** no hard cuts outside the two sanctioned seams; no static regions; no shaking or idle-in-place motion passed off as energy; no hue beyond mint (cyan only inside the one CTA gradient) — and per the brand file, no purple-blue SaaS gradients ever; no stock footage or photography; no fictional stats, projects, or testimonials — every number and label must be true of HyperFrames today; no real OS/browser chrome; no unseeded randomness; none of the film is silent.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/capstone.mdx?plain=1#L57-L110) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Dotted hologram globe with popping orbs

To recreate a look, spell out colors, sizes, timings and the camera path as numbers distilled from earlier iterations.

```text
1.8-second 1920x1080 video, Three.js via the adapter (seek-driven, no rAF). One continuous shot. Every element is still moving on the final frame.

**FIELD**

- blue-violet background, linear #2a24a8 → #12105e top-to-bottom, with a soft radial lift at center
- faint blurred vertical cyan light-streaks (#5ee0e8 at ~10% opacity, ~340px spacing) drifting 70px left across the piece
- deep corner vignette
- soft-light film grain at ~6% (seeded noise)

**GLOBE**

- royal-blue sphere (#4348f2), lit from upper-left with a 0.58 ambient floor
- a broad subtle satin band (#6470ff, very wide falloff, ~30% mix) sweeping the upper curve
- a strong cyan rim-light line (#5ee8f0) tracing only the top edge
- continents in TWO layers:
  - (a) a heavily-blurred darker-blue silhouette (#3439c2, 80% opacity) just under the surface, reading as a soft shadow shape
  - (b) a dot-matrix just above the surface on an equal-area grid (0.9° latitude rows, longitude step widening with latitude)
- dot radius = 24–28% of row spacing — clear blue gaps between dots — growing slightly toward the equator, 85% dot opacity
- two color populations: cyan-aqua #5ee0e8 north, spring-green #7ce97a from latitude ~32° southward, with seeded ±30% per-dot brightness variance
- dots dimmed to 40% in the view-space lower-right shadow zone
- continents read as distinct dotted landmasses covering ~30–35% of the visible hemisphere, with royal-blue ocean dominating the rest

**CAMERA**

- open EXTREMELY close: the sphere's curve fills the entire frame, horizon exiting the upper corners
- then one continuous pull-back + crane (fov 52°→40°)
- end with the dome filling the lower half edge-to-edge, its silhouette touching both frame edges, horizon at ~45%
- ease power1.inOut computed over a 2.0s window while rendering 1.8s, so the move never settles on-screen
- the globe rotates 28° about its vertical axis, linear, continents drifting right-to-left, never stopping

**ORBS** — 12 across three depth planes, world-anchored on the upper hemisphere so stems stay vertical

- popping at staggered starts 0.45s→1.15s (0.06–0.13s apart)
- each rising 0.44–0.56s with back.out overshoot (vary 1.7–2.6 per orb), then bobbing ±8px on phase-offset sines forever
- **5 midground** (~90–110px at end framing): soft mint body #a7ecc4, a darker-green under-shade #3f9b5e at lower-left, a pale rim #d6ffe8 top-right, no white core
  - each wrapped in a soft additive bloom sprite ~3.5x its diameter, whose texture is HOLLOW-centered, peaking ~35% just outside the orb edge. A bright-cored additive glow over the opaque orb blows the mint to lime.
  - plus a thin soft halo ring ~4.2x radius at 60% opacity, always subtler than the orb itself, with a slow 5% scale pulse
- **4 background** — ~30px, sharp, tighter bloom
- **3 foreground near-lens bokeh** — ~160–190px, dense mint radial-gradient sprites riding the camera at center-left / lower-center / upper-right, ~70% opacity, drifting ±30px laterally, no stems
- **stems** — 2–3px additive cyan cylinders fading to transparent at the surface
- tag canvas-generated sprite textures sRGB, or the mints wash out pale

**CAPTION** — "Across 82 Countries"

- Inter 300, 34px, 0.06em tracking, white at 90%, top-center 12% from the top
- left-to-right per-letter fade starting t=1.0s, completing ~1.45s
- then a slow 6px upward drift, still easing at the final frame

No audio.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/recreating-references.mdx?plain=1#L51-L99) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print. · [▶ Sample clip](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/recreate-globe-oneshot.mp4)</sub>

### Silent three-frame storyboard with a callback

State message, arc, audience and mood once, give each frame one job, and plant a motif that returns at the end.

```text
Storyboard a 3-frame, ~15-second, 1920x1080 piece. Silent — no narration, no VO track. Message: "Fernwell gives you back the hours other tools take." Arc: Hook → Substance → Landing. Audience: small-team operators evaluating a new tool. Mood: tense synth pulse resolving to warm.

Direction for every frame: ground color deep navy `#0b1220`, ink color warm off-white `#f4efe6`. Nothing else gets a hue — emphasis is inversion, scale, or density only. Reveals stage on internal timestamps, since the piece is silent and there's no spoken cue. At each frame's t=0 only its first element is on screen. The rest arrive on the timestamps below. Holds stay fully still, no drift or breathing. No purple-blue AI gradients, no bokeh, no browser chrome, no drop-shadow cards, no infinite loops or randomness.

Frame 1 — Hook (0.0–4.0s), type: hook, persuasion: counterexample, beat: recognition + tension, focal: the headline. At 0.0s: bold ink headline "Most tools slow you down." slams in, centered. At 1.5s: a single thin accent dot (ink color, small, low weight) fades in top-right — the motif, planted quietly. Hold from 3.0–4.0s.

Frame 2 — Substance, **the breather** (4.0–10.0s), type: benefit_highlight, persuasion: numbered enumeration, beat: aha, focal: the stat. This is the one deliberately calmer, more static frame in the piece. Everything else develops continuously. This one mostly holds. At 4.0s: the accent dot from frame 1 carries over, now larger, sitting quietly left-of-center. At 5.0s: a big stat "3.2 hrs / week" fades in beside it, no motion after it lands. Static hold 6.0–10.0s.

Frame 3 — Landing (10.0–15.0s), type: cta, persuasion: callback + distillation, beat: resolve + inevitability, focal: the completed motif. At 10.0s: the accent dot from frames 1–2 expands and fills into the full Fernwell wordmark lockup — same motif, now complete, denser and larger. At 12.0s: tagline "Fernwell. Built for flow." stamps in below it. Hold 13.5–15.0s.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/design-systems.mdx?plain=1#L405-L413) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print. · [▶ Sample clip](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/storyboard-mini.mp4)</sub>

### Typing terminal shatters into kinetic titles

The basic skeleton: length and size, timestamped beats, quoted on-screen text, named effects, and what to leave out.

```text
Make an 8-second 1920x1080 video. Beat 1 (0-4s): dark macOS terminal types "npx skills add heygen-com/hyperframes" character by character, then hold on the blinking cursor. Beat 2 (4-5s): the terminal shatters into fragments. Beat 3 (5-8s): bold white kinetic text on black slams in word by word, snappy: "YOU JUST MADE THIS / WITH HYPERFRAMES." Adapt the `code-typing` and `vfx-shatter` registry blocks; hand-author the kinetic text. No narration, no image or media files.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/overview.mdx?plain=1#L86) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print. · [▶ Sample clip](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/validate-anatomy-terminal.mp4)</sub>

### Night mountain title card written as a spec

Turn a vague mood into a spec: every layer from back to front, with color, size, position and timing.

```text
8-second 1920x1080 title card. Scene, back to front: #0a0e2a night sky with faint grain; an orange radial glow (#ff6a2b core ~150px, falling off to transparent by ~430px) igniting at the mountain peak's right shoulder from 2s, positioned so its upper falloff reaches the wordmark's baseline; over it a huge concentric ring system (5 rings, 1px strokes at 8% white opacity, innermost ring glowing #4a5fd9) centered 40% from the top; a low-poly mountain (6-8 dark navy facets, #141a3d–#1e2650) filling the lower third with its apex left of center, a white road S-curving up its face with a soft glow; thin horizontal cloud streaks (white, 6% opacity) drifting right at two heights; a man's silhouette, pure black, ~90px tall, bottom-right, fading in at 2.5s. At 3.5s "SHOWREEL" — thin geometric sans, ~140px, 0.35em tracking, white at 90% — fades in per letter across the ring center, the glow bleeding up through the letterforms above the peak. Slow 4% push-in across the full 8s. No audio.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/color-grading.mdx?plain=1#L225) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print. · [▶ Sample clip](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/spec-showreel.mp4)</sub>

### Old CRT television look on existing footage

A look is several settings: say which go near maximum, which stay modest, and pick footage that lets the effect show.

```text
Make this look like it is being displayed on an old CRT television, not like it came off a worn tape. Bow the geometry with barrel curvature so the straight lines curve and the corners pull inward, lay scanlines across it at a fairly fine pitch, add phosphor bleed and enough chromatic aberration to give visible RGB fringing at the edges. Bleed and scanlines want to sit near the top of their range — bleed is subtle even at 0.9. Curvature and chromatic aberration are the exceptions: both read strongly, so hold curvature around half and keep the aberration modest, or the tube turns into a fisheye novelty. Grade the tone as well as the geometry: crush the shadows and blacks, lift the highlights and whites, nudge saturation up, and add a restrained bloom — a CRT has no true black and lets its top end halate. Add grain and a vignette. Use a test card or something with dead-straight lines: curvature is invisible on organic subject matter.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/color-grading.mdx?plain=1#L176) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print. · [▶ Sample clip](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/grade-crt-broadcast-b64dc1a8.mp4)</sub>

### Grade the room, keep the speaker natural

Direct two layers differently: a light touch on the person, animated halftone and bloom on the background only.

```text
Take the talking-head clip and separate the subject from the room. Leave the person photographic — a gentle skin-softening pass and about a third of a stop of extra exposure, nothing that reads as an effect on skin. Grade the room behind them instead: across the four seconds bring up a halftone screen so the space resolves into small colored dots, and let a restrained bloom build alongside it so the windows lift. Both start at zero so the shot opens ungraded.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/color-grading.mdx?plain=1#L51) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print. · [▶ Sample clip](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/grade-matte-separation-b0ef8e73.mp4)</sub>

### Beat-synced slideshow of generated concrete art

Cut to the analyzed beat grid, keep generated images consistent, and save one exaggerated hit for the loudest downbeat.

```text
20-second 1080x1080 video. Resolve a dark, driving electronic track and cut to its analyzed beat grid — one image per bar, punch-in on downbeats, whip-pan transitions on phrase changes. Generate the eight images rather than using stock: brutalist concrete details as high-contrast monochrome abstracts, one consistent visual language across all eight, each carrying a single cyan light thread. Chrome: a `PLATE 0N/08` counter. End card "CAST IN PLACE" in condensed caps over a hard-edged opaque scrim, with the sub-line "EIGHT SURFACES · ONE HUNDRED BPM". No TTS. **Spectacle beat:** On the loudest downbeat, one image punches to 1.25× with an RGB channel split that snaps back on the next beat. The other cuts stay clean.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/examples.mdx?plain=1#L97) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Animated bar chart from pasted data

Paste small datasets straight into the prompt and name the chart block instead of only saying 'animate this'.

````text
12-second 1920x1080 video. Title "Most-used languages" with the subtitle "share of respondents, 2026 survey". Turn this into an animated bar chart with a staggered reveal and value labels counting up on each bar, each label suffixed `%`:
```
Python 41, TypeScript 33, Rust 19, Go 14, Java 9
```
Use the `data-chart` registry block. No audio.
````

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/data-and-maps.mdx?plain=1#L22-L26) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print. · [▶ Sample clip](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/chart-languages.mp4)</sub>

### Narrated vertical explainer from your own text

One idea per scene and one spectacle moment; ask for about 60 seconds because the narration sets the real length.

```text
Turn this into a ~60-second 1080x1920 vertical explainer: [paste your text]. One idea per scene, big typography, diagrams over stock footage, brand color #FF5533 on off-black. Male TTS voice, calm. Embedded captions, keywords highlighted in the brand color. **Spectacle beat:** One exaggerated moment: the final CTA's key phrase slams in at 1.5× with a chromatic split that resolves in 0.2s. Every other scene stays typographically calm.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/examples.mdx?plain=1#L75) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Text-only vertical social hook

A scroll-stopper from type alone: quoted lines, a hard cut every 1.5 s, and the payoff line hits hardest.

```text
9-second 1080x1920 vertical video, charcoal background. Social-style hook: "nobody talks about this" types on center in bold white, then each following phrase replaces it on a hard cut every 1.5s — "it's not your code", "it's your prompts", "here's the fix" — with yellow highlight bars behind key words, alternating tilt. Last phrase holds with an arrow-down bounce. No audio. **Spectacle beat:** The final phrase is the payoff — it slams in at 1.35× with a three-frame shake and a chromatic split that resolves fast.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/examples.mdx?plain=1#L202) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

### Stop-motion paper cutouts on visible wires

For a handmade feel, hold positions for a number of frames (not seconds) and seed the randomness so renders match.

```text
Paper-cutout shapes on visible wires, like stop-motion. Seed a random offset per element (same seed every render) and hold each position for exactly two frames, quantized on the frame index.
```

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/motion.mdx?plain=1#L105) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · Prompts copied unchanged (Markdown quote markers removed); they work with any coding agent. The examples page also ran its prompts with a motion preamble that it describes but does not print.</sub>

## Sora

### Documentary interview with one spoken line

One sentence is enough: the era-and-genre words pick the lens and grade, and the quoted line is what gets spoken.

```text
In a 90s documentary-style interview, an old Swedish man sits in a study and says, "I still remember when I was young."
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### Dawn commuter platform with a full production brief

A crew-style brief for 4 seconds: lenses, grade, lighting, wardrobe, sound and a two-shot timeline.

```text
Format & Look
Duration 4s; 180° shutter; digital capture emulating 65 mm photochemical contrast; fine grain; subtle halation on speculars; no gate weave.

Lenses & Filtration
32 mm / 50 mm spherical primes; Black Pro-Mist 1/4; slight CPL rotation to manage glass reflections on train windows.

Grade / Palette
Highlights: clean morning sunlight with amber lift.
Mids: balanced neutrals with slight teal cast in shadows.
Blacks: soft, neutral with mild lift for haze retention.

Lighting & Atmosphere
Natural sunlight from camera left, low angle (07:30 AM).
Bounce: 4×4 ultrabounce silver from trackside.
Negative fill from opposite wall.
Practical: sodium platform lights on dim fade.
Atmos: gentle mist; train exhaust drift through light beam.

Location & Framing
Urban commuter platform, dawn.
Foreground: yellow safety line, coffee cup on bench.
Midground: waiting passengers silhouetted in haze.
Background: arriving train braking to a stop.
Avoid signage or corporate branding.

Wardrobe / Props / Extras
Main subject: mid-30s traveler, navy coat, backpack slung on one shoulder, holding phone loosely at side.
Extras: commuters in muted tones; one cyclist pushing bike.
Props: paper coffee cup, rolling luggage, LED departure board (generic destinations).

Sound
Diegetic only: faint rail screech, train brakes hiss, distant announcement muffled (-20 LUFS), low ambient hum.
Footsteps and paper rustle; no score or added foley.

Optimized Shot List (2 shots / 4 s total)

0.00–2.40 — “Arrival Drift” (32 mm, shoulder-mounted slow dolly left)
Camera slides past platform signage edge; shallow focus reveals traveler mid-frame looking down tracks. Morning light blooms across lens; train headlights flare softly through mist. Purpose: establish setting and tone, hint anticipation.

2.40–4.00 — “Turn and Pause” (50 mm, slow arc in)
Cut to tighter over-shoulder arc as train halts; traveler turns slightly toward camera, catching sunlight rim across cheek and phone screen reflection. Eyes flick up toward something unseen. Purpose: create human focal moment with minimal motion.

Camera Notes (Why It Reads)
Keep eyeline low and close to lens axis for intimacy.
Allow micro flares from train glass as aesthetic texture.
Preserve subtle handheld imperfection for realism.
Do not break silhouette clarity with overexposed flare; retain skin highlight roll-off.

Finishing
Fine-grain overlay with mild chroma noise for realism; restrained halation on practicals; warm-cool LUT for morning split tone.
Mix: prioritize train and ambient detail over footstep transients.
Poster frame: traveler mid-turn, golden rim light, arriving train soft-focus in background haze.
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### Four steps to the window, then the curtain

Write motion as countable beats with a time cue instead of 'walks across the room'.

```text
Actor takes four steps to the window, pauses, and pulls the curtain in the final second.
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### Image to video: turn, smile and walk out

With an input image as the first frame, the prompt only says what happens next.

```text
She turns around and smiles, then slowly walks out of the frame.
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### A chubby monster climbs out of the fridge

Two short sentences add a new character to a still image in cause-then-effect order.

```text
The fridge door opens. A cute, chubby purple monster comes out of it.
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### Interrogation room with labelled dialogue

Describe the room in prose, then list lines under 'Dialogue:' with speaker names so each voice lands on the right face.

```text
A cramped, windowless room with walls the color of old ash. A single bare bulb dangles from the ceiling, its light pooling onto the scarred metal table at the center. Two chairs face each other across it. On one side sits the Detective, trench coat draped across the back of his chair, eyes sharp and unblinking. Across from him, the Suspect slouches, cigarette smoke curling lazily toward the ceiling. The silence presses in, broken only by the faint hum of the overhead light.

Dialogue:
- Detective: "You’re lying. I can hear it in your silence."
- Suspect: "Or maybe I’m just tired of talking."
- Detective: "Either way, you’ll talk before the night’s over."
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### Video edit: recolor one character

For video edits, name exactly one change and let everything that already works stay put.

```text
Change the color of the monster to orange
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### Video edit: add a second monster

An edit can add an event to existing footage, not only change how it looks.

```text
A second monster comes out right after
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### A saved dog character runs at sunrise

With the Characters API, naming the uploaded character (the guide's dog, Alfie) keeps it on-model; this request is 720x1280.

```text
A cinematic shot of Alfie running through wet grass at sunrise
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### Nervous workshop robot catches a light bulb

A block template: style, scene prose, cinematography, beat-by-beat actions and background sound.

```text
Style: Hand-painted 2D/3D hybrid animation with soft brush textures, warm tungsten lighting, and a tactile, stop-motion feel. The aesthetic evokes mid-2000s storybook animation — cozy, imperfect, full of mechanical charm. Subtle watercolor wash and painterly textures; warm–cool balance in grade; filmic motion blur for animated realism.

Inside a cluttered workshop, shelves overflow with gears, bolts, and yellowing blueprints. At the center, a small round robot sits on a wooden bench, its dented body patched with mismatched plates and old paint layers. Its large glowing eyes flicker pale blue as it fiddles nervously with a humming light bulb. The air hums with quiet mechanical whirs, rain patters on the window, and the clock ticks steadily in the background.

Cinematography:
Camera: medium close-up, slow push-in with gentle parallax from hanging tools
Lens: 35 mm virtual lens; shallow depth of field to soften background clutter
Lighting: warm key from overhead practical; cool spill from window for contrast
Mood: gentle, whimsical, a touch of suspense

Actions:
- The robot taps the bulb; sparks crackle.
- It flinches, dropping the bulb, eyes widening.
- The bulb tumbles in slow motion; it catches it just in time.
- A puff of steam escapes its chest — relief and pride.
- Robot says quietly: "Almost lost it… but I got it!"

Background Sound:
Rain, ticking clock, soft mechanical hum, faint bulb sizzle.
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

### 1970s rooftop dance at golden hour

The same template for live action: a film-stock look, a slow dolly-in, alternating lines and ambience only.

```text
Style: 1970s romantic drama, shot on 35 mm film with natural flares, soft focus, and warm halation. Slight gate weave and handheld micro-shake evoke vintage intimacy. Warm Kodak-inspired grade; light halation on bulbs; film grain and soft vignette for period authenticity.

At golden hour, a brick tenement rooftop transforms into a small stage. Laundry lines strung with white sheets sway in the wind, catching the last rays of sunlight. Strings of mismatched fairy bulbs hum faintly overhead. A young woman in a flowing red silk dress dances barefoot, curls glowing in the fading light. Her partner — sleeves rolled, suspenders loose — claps along, his smile wide and unguarded. Below, the city hums with car horns, subway tremors, and distant laughter.

Cinematography:
Camera: medium-wide shot, slow dolly-in from eye level
Lens: 40 mm spherical; shallow focus to isolate the couple from skyline
Lighting: golden natural key with tungsten bounce; edge from fairy bulbs
Mood: nostalgic, tender, cinematic

Actions:
- She spins; her dress flares, catching sunlight.
- Woman (laughing): "See? Even the city dances with us tonight."
- He steps in, catches her hand, and dips her into shadow.
- Man (smiling): "Only because you lead."
- Sheets drift across frame, briefly veiling the skyline before parting again.

Background Sound:
Natural ambience only: faint wind, fabric flutter, street noise, muffled music. No added score.
```

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · © 2025 OpenAI (MIT). Prompts copied unchanged from the notebook; Chinese translations added.</sub>

## Amazon Nova Reel

### Seashell in the surf with a zoom-in

Nova Reel wants a caption, not a command: subject and motion, then the camera move at the end.

```text
Closeup of a large seashell in the sand, gentle waves flow around the shell. Camera zoom in.
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/video-generation/notebook/01_text_to_video_generation.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added. · [▶ Sample clip](https://cdn.jsdelivr.net/gh/aws-samples/amazon-ai-samples@3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/video-generation/videos/example_text_to_video.mp4)</sub>

### Camera move only, on a source image

With an input image describing the scene, two words of camera motion can be the whole prompt.

```text
Dolly forward.
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/repeatable-patterns/02-video-replication/01_video_replication_basic.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### First-person walk through a snowy forest

Part one of a chained video: viewpoint, weather, light and a steady dolly forward.

```text
First person view walking through light snowfall in a forest, sunlight through trees, dolly forward, cinematic
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/video-generation/notebook/03_chaining_video_generations.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added. · [▶ Sample clip](https://cdn.jsdelivr.net/gh/aws-samples/amazon-ai-samples@3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/video-generation/videos/snow_1.mp4)</sub>

### Continuation into a clearing with heavier snow

The second clip starts from the last frame and repeats the core elements ('continuing dolly forward').

```text
First person view entering a clearing with heavy snowfall, sun creating diamond-like sparkles, continuing dolly forward, cinematic
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/video-generation/notebook/03_chaining_video_generations.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Palm-print tees rippling on a beach clothesline

A product lifestyle shot written as a scene: fabric motion first, then foreground, background and light.

```text
fabric shirts ripple in the strong breeze, white collared t-shirts with black palm tree graphics in their centers hang rippling on a clothes line between two real palm trees. Lush greenery in the foreground opens to a beautiful beach and waves in the background. Soft sunlight.
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/workshop-sample/NovaReel/01-text-to-video.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Static shot of a printed tee on the beach

'static camera:' up front plus tiny subject motion keeps an image-to-video product shot stable.

```text
static camera: waves roll in, sandy beach, a man wearing a tshirt with a palm tree graphic on it. The man shifts his body subtley
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/workshop-sample/NovaReel/02-image-to-video.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Tropical island tour in three linked shots

One prompt for Nova Reel 1.1 automated multi-shot: 'Start with', 'Transition to', 'End with'.

```text
A cinematic video that showcases the beauty and calm of a tropical island. Start with a closeup of a shell in the sand near the surf. Transition to handheld shot (shakey) of a simple, welcoming hut at the edge of a jungle of palm trees bordering the sand, slowy approaching the hut's dark entrance. End with a drone shot of the beautiful isolated tropical island the hut is on.
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/workshop-sample/NovaReel/03-video-storyboarding.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Slow-motion macro of a finished T-shirt print

One storyboard shot: shot type first, then a light change that reveals texture.

```text
Slow motion macro shot of a finished white t-shirt with the palm tree graphic being illuminated by changing light, showing the texture and print quality in detail.
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/workshop-sample/NovaReel/03-video-storyboarding.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Glowing red balloon in an empty subway tunnel

Camera move first, one glowing subject and its light effect, then a short quality tag.

```text
Track right shot of single red balloon floating through empty subway tunnel. Balloon glows from within, casting soft red light on concrete walls. Cinematic 4k, moody lighting
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/sample-apps/01-aws-summit-seoul-2025-comicai-studio/tooncraft/02_image_to_video_expansion.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Orbit around premium headphones

Orbit plus dramatic side light to show product edges and material quality.

```text
Orbit shot of premium over-ear headphones on a reflective surface. Dramatic side lighting accentuates the curves and edges, casting subtle shadows that highlight the product’s premium build quality.
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/sample-apps/01-aws-summit-seoul-2025-comicai-studio/tooncraft/02_image_to_video_expansion.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Slow-motion urban dust explosion

A VFX plate in three lines: the event, how it fills the frame, then a quality tag.

```text
Slow motion massive dust explosion in an urban setting.
                   Dust and debris erupt up to the sky occuping the full image.
                   Cinematic, 4K.
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/repeatable-patterns/02-video-replication/01_video_replication_basic.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Cockpit view jumping into hyperspace

First-person sci-fi told beat by beat: stars stretch, panels frame the view, the blue glow builds.

```text
First-person view inside a spacecraft cockpit entering hyperspace.
                   Stars visible through windshield begin stretching into blue-white streaks, creating a radial tunnel effect.
                   Control panels with blinking lights frame the view.
                   The cockpit illuminates with cool blue glow as the hyperjump intensifies.
                   Capture the sensation of incredible speed from the safety of the pilot's seat.
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/repeatable-patterns/02-video-replication/01_video_replication_basic.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

<sub>Last updated 2026-12-22.</sub>
