# Cosmos

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/cosmos.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=cosmos)

> NVIDIA's open model family generates and reasons about video, sound and robot actions, mainly for robotics and self-driving. It comes in 4B, 16B and 64B sizes.

| | |
|---|---|
| **Latest** | 3 |
| **Released** | 2026-05 |
| **Status** | Available |
| **By** | NVIDIA |
| **Where to use** | Open weights (Hugging Face) and NIM containers; try it on build.nvidia.com |
| **Pricing** | Free (OpenMDW-1.1) |
| **Clip length** | 5-400 frames (default 189, about 8 s at 24 fps) |
| **Resolution** | 256p to 720p |
| **Sound** | 48 kHz stereo |
| **Inputs** | Text only, Image to video, Video editing |

Sizes: Super 64B, Nano 16B, Edge 4B (added July 2026).

## How to prompt Cosmos

**Formula**

```text
[Subject, with looks] [actions, in order] in [place].
[Shot size], [camera angle], [camera movement].
[Light] and [style].
Sound: [effects, ambience, speech].
Output: [720p], [16:9], [5s], [24 fps].
```

**Do**

- Upsample prompts into the structured JSON for the best quality.
- State resolution, aspect ratio, duration and fps literally.
- In JSON, time each action (e.g. 0:00-0:05) and narrate the clip second by second.
- Pass the negative prompt shipped with the model examples.

**Avoid**

- Don't treat outputs as physically accurate simulation.
- Don't push long, high-resolution clips if motion must stay stable.
- Don't rely on objects coming back unchanged after being hidden.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Plain input for the official upsampler, which returns the JSON the model reads.**

```text
A yellow warehouse robot with a single gripper arm lifts a blue plastic crate from a low pallet, turns, and sets it on a conveyor. Wide shot at eye level, static camera. Cool overhead warehouse lighting, realistic live action. Sound: motor whine, a soft thud as the crate lands, distant forklift beeps. Output: 720p, 16:9, 5s, 24 fps.
```

[Official guide ↗](https://github.com/NVIDIA/cosmos-framework/blob/main/docs/prompt_upsampling.md) · [Cosmos ↗](https://research.nvidia.com/labs/cosmos-lab/cosmos3/)

## Copy-ready prompts from official sources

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

## Community cases (4)

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/NVIDIAAI/status/2061309855563120837"><img src="https://pbs.twimg.com/amplify_video_thumb/2061309775070236672/img/UvzjGx6W0Udc2LxV?format=webp&amp;name=small" alt="F1 cockpit chase with sound from one image" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nvidiaai-120837">F1 cockpit chase with sound from one image</a></b><br><sub>Cosmos 3 · @NVIDIAAI · 🔖 78</sub><br>From behind the cockpit halo, an open-wheel race car chases rivals past grandstands and through a run of tree-lined bends. NVIDIA says Cosmos 3 generated the clip and its sound from one input image and a short motion prompt.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2061494730417115402"><img src="https://pbs.twimg.com/amplify_video_thumb/2061494075141091328/img/W480mMydQ2Rv1UW5?format=webp&amp;name=small" alt="Pot boils over: four image-to-video models" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=artificialanlys-115402">Pot boils over: four image-to-video models</a></b><br><sub>Cosmos 3 · @ArtificialAnlys · 🔖 1</sub><br>A four-up grid animates one kitchen still: in the Cosmos panel the pot foams over onto the lit burner, while LTX-2 Pro, Wan 2.2 and HunyuanVideo-1.5 handle it differently. Artificial Analysis made it from a shared start image and a one-line instruction for its image-to-video arena results.</td><td width="33%" valign="top"><a href="https://x.com/NVIDIAAI/status/2061871999237161354"><img src="https://pbs.twimg.com/amplify_video_thumb/2061871925773914112/img/T79irX4Ja8goEB_6?format=webp&amp;name=small" alt="Rockfall blocks a coastal road, dashcam view" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nvidiaai-161354">Rockfall blocks a coastal road, dashcam view</a></b><br><sub>Cosmos 3 · @NVIDIAAI · ♥ 8</sub><br>A dashcam drive follows a cliffside coastal road, passes a falling-rocks sign, and then boulders and dust spill across the lane ahead. NVIDIA posted it as a Cosmos 3 example of generating picture and sound together.</td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/NVIDIAAI/status/2117332458450702458"><img src="https://pbs.twimg.com/amplify_video_thumb/2117325843404120064/img/n7qVM59tISTisV_i?format=webp&amp;name=small" alt="Depth video becomes detailed robot-hand footage" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nvidiaai-702458">Depth video becomes detailed robot-hand footage</a></b><br><sub>Cosmos 3 · @NVIDIAAI · 🔖 7</sub><br>Grayscale depth views of a robot arm and hand sit beside the colour video generated from them: two toy-handling runs, each with its own kitchen-style room, materials and toy. NVIDIA posted it to show that Cosmos can restyle a simulated scene while the movement still follows the depth input.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
