# PAN

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/pan.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=pan)

> An open world model that shows what happens after actions you describe, starting from text or an image, for up to 20 seconds.

| | |
|---|---|
| **Latest** | 2 |
| **Released** | 2026-11-10 |
| **Status** | Available |
| **By** | MBZUAI IFM |
| **Where to use** | Open weights; self-host with Diffusers, vLLM or FastVideo |
| **Pricing** | Free (Apache 2.0) |
| **Clip length** | Up to 20 s (about 10 s by default) |
| **Resolution** | 1248x704, 24 fps |
| **Sound** | None |
| **Inputs** | Text only, Image to video |

IFM offers no official hosted demo or API; you run it yourself (a community Hugging Face Space, akhaliq/PAN2, hosts a demo). FastPAN2 is a few-step version for faster runs.

## How to prompt PAN

**Formula**

```text
Start: [the scene before anything happens: objects, positions, light, viewpoint].
Actions: [actor] [action 1], then [action 2].
Results: [what visibly changes after each action].
Camera: [static / slow dolly forward / pan left], one continuous shot, [N] seconds.
```

**Do**

- Show the state before a change, then the change itself.
- Connect actions physically: pick the kettle up before pouring, put it down before grabbing something else.
- Run your text through the official rewriter, which writes the seven-key JSON the model expects.
- Keep the whole clip as one continuous shot.

**Avoid**

- Don't ask for cuts or scene changes.
- Don't chain many steps; about two in three long plans miss one.
- Don't expect finger-level precision.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Plain input for the official rewriter.**

```text
A cook drops a tea bag into an empty white mug, then pours hot water from a steel kettle until the water turns amber. One continuous shot, 8 seconds, slow push-in during the pour.
```

**The same idea hand-written as the seven-key caption the model reads.**

```text
{"video_style":"Realistic live action, one continuous shot.","lighting":"Soft morning window light from the left.","perspective_view":"Eye-level close view of a kitchen counter.","subjects_lifecycle":[{"subject_id":"<|Subject1|>","display_name":"cook","subject_attribute":"adult hand and forearm in a grey sleeve"}],"init_frame_visual_description":"An empty white mug sits on a wooden counter beside a steel kettle with its spout toward the mug. A tea bag lies next to the mug.","events":[{"event_index":0,"time_range_sec":"0 to 3","event_description":"The cook drops the tea bag into the mug, its paper tag hanging over the rim.","camera_motion":[{"time_range_sec":"0 to 3","camera_motion":["static"]}],"contained_actions":[{"time_range_sec":"0 to 3","action":"<|Subject1|> picks up the tea bag and drops it into the mug."}]},{"event_index":1,"time_range_sec":"3 to 8","event_description":"The cook lifts the kettle and pours; steam rises and the water turns amber around the bag.","camera_motion":[{"time_range_sec":"3 to 8","camera_motion":["dolly_forward"]}],"contained_actions":[{"time_range_sec":"3 to 7","action":"<|Subject1|> tilts the kettle and fills the mug."},{"time_range_sec":"7 to 8","action":"<|Subject1|> sets the kettle back on the counter."}]}],"quality":{"video_quality":"Sharp, natural detail.","text_logos_overlays":null,"artifacts":null}}
```

[Official guide ↗](https://github.com/ifm-ai/PAN2/tree/main/inference/pan-prompt-rewriter) · [PAN ↗](https://ifm.ai/pan/)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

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

## Community cases (8)

### 🧠 Explainers and Education

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/IFM_AI/status/2123091364090982831"><img src="https://pbs.twimg.com/amplify_video_thumb/2123024462404866049/img/ZtZXv1G7J0_p18eA?format=webp&amp;name=small" alt="Planning a bouldering climb from one photo" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ifm_ai-982831">Planning a bouldering climb from one photo</a></b><br><sub>PAN 2 · @IFM_AI · 🔖 5</sub><br>Starting from a photo of a climbing-gym wall, the demo plays out a jump, a crossed-hands reach and a high step, then tries other body types and a user&#x27;s own plan, which ends in a fall before a new one is tried. IFM presents it as a concept demo in which PAN 2 generated all the climbing footage.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ifm_ai-410707">Milk, ink and oil dropped into water</a></b><br><sub>PAN 2 · @IFM_AI · 🔖 1</sub><br>Droppers release three liquids into matching test tubes and each behaves differently, clouding, sinking or floating, with labels spelling out the outcomes. IFM presents it as a PAN 2 physics simulation.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dialmair1-282017">Physics-checked what-if throws built on PAN 2</a></b><br><sub>PAN 2 · @Dialmair1 · ♥ 1</sub><br>A man throws a ball beside a plain wall while overlays trace where physics says it should go, and the app then shows a Moon-gravity throw and a two-car crash test. The poster says the Arcadia project has PAN 2 generate takes from one picture, after which a physics engine redraws the ball on the computed arc.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/IFM_AI/status/2120199817909641368"><img src="https://pbs.twimg.com/amplify_video_thumb/2120193725146210306/img/gM4mi1_owYilUzm4?format=webp&amp;name=small" alt="Predicting which Jenga pull topples the tower" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ifm_ai-641368">Predicting which Jenga pull topples the tower</a></b><br><sub>PAN 2 · @IFM_AI · 🔖 1</sub><br>A hand tries different blocks in a wooden tower while PAN 2&#x27;s predicted outcome plays beside real footage, collapse included, to show how one changed action alters the result.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/IFM_AI/status/2120199816198459892"><img src="https://pbs.twimg.com/amplify_video_thumb/2120193725133627395/img/PuH8Gkw50hPv7CLd?format=webp&amp;name=small" alt="Same wave, three pop-up times, one works" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ifm_ai-459892">Same wave, three pop-up times, one works</a></b><br><sub>PAN 2 · @IFM_AI · ♥ 25</sub><br>One surfer and wave are simulated three times with a pop-up at 3, 6 or 9 seconds; only the 6-second try rides it, and the 9-second one is swallowed by the break. IFM made the runs with PAN 2 from the same first frame and added a timeline marking each action.</td><td width="33%" valign="top"><a href="https://x.com/IFM_AI/status/2120199817469333974"><img src="https://pbs.twimg.com/amplify_video_thumb/2120193725242679298/img/LJqaZfexbT01TYpD?format=webp&amp;name=small" alt="Stacked blocks survive the camera looking away" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ifm_ai-333974">Stacked blocks survive the camera looking away</a></b><br><sub>PAN 2 · @IFM_AI · 🔖 1</sub><br>A child stacks a red block on a blue one, the view swings away to a cat by the wall, then returns to the same stack. IFM uses the PAN 2 clip to show that objects keep their identity and order while out of view.</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1q4sP6qEpK/"><img src="https://i0.hdslb.com/bfs/archive/27b56084edf10b9996650169937a8d2600ea6783.jpg@640w.webp" alt="PAN 2 local clips: wading bird, knight, snowboarding robot" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1q4sp6qepk">PAN 2 local clips: wading bird, knight, snowboarding robot</a></b><br><sub>PAN 2 · @AIwood爱屋研究室 · 🔖 32</sub><br>Raw PAN 2 results from a local ComfyUI run: a white bird hunting at the water&#x27;s edge, a knight in plate armor and a robot on a snowboard. The creator likes the image quality but finds the motion still drifts toward slow-mo and generation is very slow.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/zhiyangx11/status/2120287388375400467"><img src="https://pbs.twimg.com/amplify_video_thumb/2120278886332387329/img/dBP_jTOj6U1BYQMl?format=webp&amp;name=small" alt="Robot hands neatly fold a blue shirt" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=zhiyangx11-400467">Robot hands neatly fold a blue shirt</a></b><br><sub>PAN 2 · @zhiyangx11 · 🔖 53</sub><br>Two humanoid robot hands smooth and fold a button-up shirt into a tidy bundle on a beige table, a clip shared with the open release of the PAN 2 world model.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
