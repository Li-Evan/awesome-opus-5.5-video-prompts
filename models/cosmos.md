# Cosmos

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/cosmos.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=cosmos)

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

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Aerial view of a sand mining operation

Aerial documentary shot described from the first view to the final frame, with a bulldozer entering partway.

```text
The video opens with an aerial view of a large-scale sand mining construction operation, showcasing extensive piles of brown sand meticulously arranged in parallel rows. A central water channel, fed by a water pipe, flows through the middle of these sand heaps, creating ripples and movement as it cascades down. The surrounding area features dense green vegetation on the left, contrasting with the sandy terrain, while a body of water is visible in the background on the right. As the video progresses, a piece of heavy machinery, likely a bulldozer, enters the frame from the right, moving slowly along the edge of the sand piles. This machinery's presence indicates ongoing construction work in the operation. The final frame captures the same scene, with the water continuing its flow and the bulldozer still in motion, maintaining the dynamic yet steady pace of the construction activity.
```

<sub>[Hugging Face Diffusers Cosmos examples](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/src/diffusers/pipelines/cosmos/pipeline_cosmos2_5_predict.py#L157) · [Apache-2.0](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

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

### Tugger train hauling crates and humanoid robots

Factory-floor data prompt that names the cargo, how it is arranged and the marked path, which keeps a moving scene orderly.

```text
A tugger train glides smoothly through the factory floor. Its trailers are filled with a mix of neatly arranged crates and humanoid robots, each securely positioned and ready for delivery. The robots, sleek and functional in design, sit upright alongside the crates, emphasizing their integration into the production process. The train moves along a marked path, highlighting the organized and efficient flow of materials and automation in the bustling environment. The crates appear carefully packed, and the robots’ purposeful placement suggests their importance in streamlining operations.
```

<sub>[Cosmos Predict1 batch input examples](https://github.com/nvidia-cosmos/cosmos-predict1/blob/724daa1b2df5ec96bdf111bb947479d2216b3b08/assets/diffusion/batch_inputs/text2world.jsonl#L1) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-predict1/blob/724daa1b2df5ec96bdf111bb947479d2216b3b08/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Car camera faces a sunlit Roman intersection

Driving-data style: fix the rig first (car camera facing forward), then place landmarks around the intersection.

```text
The video is captured from a camera mounted on a car. The camera is facing forward. The footage reveals a sunlit Roman 4-way intersection, where a small stone fountain occupies one corner. Opposite, a trattoria with checkered tablecloths on its outdoor tables sits in quiet elegance. The cobblestone streets gleam under the golden light, with a lone Vespa parked near the curb. The scene feels timeless and serene, framed by ancient buildings with fading pastel facades.
```

<sub>[Cosmos Predict1 batch input examples](https://github.com/nvidia-cosmos/cosmos-predict1/blob/724daa1b2df5ec96bdf111bb947479d2216b3b08/assets/diffusion/batch_inputs/text2world_multiview.jsonl#L2) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-predict1/blob/724daa1b2df5ec96bdf111bb947479d2216b3b08/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Same intersection seen through the left camera

The left-camera prompt for the same intersection, showing how multiview generation keeps one consistent place across views.

```text
The video is captured from a camera mounted on a car. The camera is facing to the left. The footage captures a narrow alleyway leading off the main road, lined with ivy-covered walls. A small gelateria sits on the corner, its colorful awning catching the sunlight. The quiet intersection feels steeped in history, with the soft sound of a distant fountain adding to the tranquil mood.
```

<sub>[Cosmos Predict1 batch input examples](https://github.com/nvidia-cosmos/cosmos-predict1/blob/724daa1b2df5ec96bdf111bb947479d2216b3b08/assets/diffusion/batch_inputs/text2world_multiview.jsonl#L2) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-predict1/blob/724daa1b2df5ec96bdf111bb947479d2216b3b08/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Night bus station: one double-decker creeps forward

Image-to-video written as a timeline (At first, As the video progresses, then stops), naming the one bus that moves by its route number.

```text
A nighttime city bus terminal gradually shifts from stillness to subtle movement. At first, multiple double-decker buses are parked under the glow of overhead lights, with a central bus labeled '87D' facing forward and stationary. As the video progresses, the bus in the middle moves ahead slowly, its headlights brightening the surrounding area and casting reflections onto adjacent vehicles. The motion creates space in the lineup, signaling activity within the otherwise quiet station. It then comes to a smooth stop, resuming its position in line. Overhead signage in Chinese characters remains illuminated, enhancing the vibrant, urban night scene.
```

<sub>[Cosmos Predict2 example prompts](https://github.com/nvidia-cosmos/cosmos-predict2/blob/661da4774b0ca41d082a0ecbeb47550bcf07e03f/assets/video2world/batch_example.json#L4) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-predict2/blob/661da4774b0ca41d082a0ecbeb47550bcf07e03f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Factory worker scoops granules into glass bottles

A continuation prompt for image-to-video: "In the later moments" tells the model what happens after the input image, down to the next bottle.

```text
In the later moments of the video, the female worker in the front, dressed in a white coat and hairnet, performs a repetitive yet precise task. She scoops golden granular material from a wide jar and steadily pours it into the next empty glass bottle on the conveyor belt. Her hand moves with practiced control as she aligns the scoop over each container, ensuring an even fill. The sequence highlights her focused attention and consistent motion, capturing the shift from preparation to active material handling as the production line advances bottle by bottle.
```

<sub>[Cosmos Predict2 example prompts](https://github.com/nvidia-cosmos/cosmos-predict2/blob/661da4774b0ca41d082a0ecbeb47550bcf07e03f/assets/video2world/batch_example.json#L14) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-predict2/blob/661da4774b0ca41d082a0ecbeb47550bcf07e03f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Broom sweeping a sunlit wooden floor

Makes a tiny everyday action vivid with dust motes in sunlight and the sounds of straw and floorboards.

```text
A well-worn broom sweeps across a dusty wooden floor, its bristles gathering crumbs and flecks of debris in swift, rhythmic strokes. Dust motes dance in the sunbeams filtering through the window, glowing momentarily before settling. The quiet swish of straw brushing wood is interrupted only by the occasional creak of old floorboards. With each pass, the floor grows cleaner, restoring a sense of quiet order to the humble room.
```

<sub>[Cosmos Predict2 example prompts](https://github.com/nvidia-cosmos/cosmos-predict2/blob/661da4774b0ca41d082a0ecbeb47550bcf07e03f/assets/text2world/batch_example.json#L3) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-predict2/blob/661da4774b0ca41d082a0ecbeb47550bcf07e03f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Four-panel robot view putting on a lid

Describes a four-way split screen panel by panel, including the unused black one, which is how multi-view robot data is prompted.

```text
A multi-view video shows that a robot pick the lid and put it on the pot The video is split into four views: The top-left view shows the robotic arm from the left side, the top-right view shows it from the right side, the bottom-left view shows a first-person perspective from the robot's end-effector (gripper), and the bottom-right view is a black screen (inactive view). The robot pick the lid and put it on the pot
```

<sub>[Cosmos Predict2 example prompts](https://github.com/nvidia-cosmos/cosmos-predict2/blob/661da4774b0ca41d082a0ecbeb47550bcf07e03f/documentations/post-training_video2world_gr00t.md?plain=1#L160) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-predict2/blob/661da4774b0ca41d082a0ecbeb47550bcf07e03f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Robot moves an apple in a sleek kitchen

One of several rewrites of the same apple-grasp clip: the action stays while kitchen, props and light change.

```text
In a sleek, high-end kitchen flooded with warm, diffused LED lighting, a bi-manual robot precisely grasps a shiny red apple from the center of a granite countertop. Around it, a cast-iron pan, a chrome toaster, and a decorative plant sit neatly arranged. As the robot lifts the fruit, it pivots gracefully and places the apple into a ceramic fruit bowl resting near the sink, where soft steam rises from a recently used kettle.
```

<sub>[Cosmos Transfer1 robot augmentation example](https://github.com/nvidia-cosmos/cosmos-transfer1/blob/5005e823dbd478ad8e51f6bc28a913a13a994b5f/assets/robot_augmentation_example/example1/example1_prompts.json#L3) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-transfer1/blob/5005e823dbd478ad8e51f6bc28a913a13a994b5f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### The same apple grasp in a cyber lab

The same grasp turned into a sci-fi lab by swapping every noun: holographic panels, neon edges, a scanning platform.

```text
In a cybernetic lab-style kitchen equipped with holographic UI panels and seamless surfaces, a bi-manual robot locks onto a synthetically grown apple using optical feedback and lifts it from a carbon-fiber counter. The space features neon edge lighting, a levitating induction pan, and a translucent data cube beside a smart herb pod. The robot repositions and places the apple onto a scanning platform embedded in the counter for nutrient analysis.
```

<sub>[Cosmos Transfer1 robot augmentation example](https://github.com/nvidia-cosmos/cosmos-transfer1/blob/5005e823dbd478ad8e51f6bc28a913a13a994b5f/assets/robot_augmentation_example/example1/example1_prompts.json#L7) · [Apache-2.0](https://github.com/nvidia-cosmos/cosmos-transfer1/blob/5005e823dbd478ad8e51f6bc28a913a13a994b5f/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (7)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artificialanlys-040838">Darkroom crane-up test, one prompt on four models</a></b><br><sub>Cosmos 3 · @ArtificialAnlys · 🔖 1 · <a href="https://x.com/ArtificialAnlys/status/2061494728278040838">prompt ↗</a></sub><br>A man checks a film negative in a red-lit darkroom as the camera is told to rise overhead. Cosmos3-Super runs beside LTX-2 Pro, Wan 2.2 and HunyuanVideo-1.5 on the same request.</td><td width="50%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/NVIDIAAI/status/2061309855563120837"><img src="https://pbs.twimg.com/amplify_video_thumb/2061309775070236672/img/UvzjGx6W0Udc2LxV?format=webp&amp;name=small" alt="F1 cockpit chase with sound from one image" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nvidiaai-120837">F1 cockpit chase with sound from one image</a></b><br><sub>Cosmos 3 · @NVIDIAAI · 🔖 78 · <a href="https://x.com/NVIDIAAI/status/2061309855563120837">prompt ↗</a></sub><br>From behind the cockpit halo, an open-wheel race car chases rivals past grandstands and through a run of tree-lined bends. NVIDIA says Cosmos 3 generated the clip and its sound from one input image and a short motion prompt.</td><td width="50%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/prithvijitch/status/2061316933367271860"><img src="https://pbs.twimg.com/amplify_video_thumb/2061316633369686016/img/ocpck_Kq3aV0sj-l?format=webp&amp;name=small" alt="Model plans a robot pick, then renders it" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=prithvijitch-271860">Model plans a robot pick, then renders it</a></b><br><sub>Cosmos 3 · @prithvijitch · ♥ 3</sub><br>On a table full of toy vehicles, the reasoning side of Cosmos 3 labels objects and plots a gripper path to take a block from a drawer, and its video generator then renders that plan.</td><td width="50%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ArtificialAnlys/status/2061494730417115402"><img src="https://pbs.twimg.com/amplify_video_thumb/2061494075141091328/img/W480mMydQ2Rv1UW5?format=webp&amp;name=small" alt="Pot boils over: four image-to-video models" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artificialanlys-115402">Pot boils over: four image-to-video models</a></b><br><sub>Cosmos 3 · @ArtificialAnlys · 🔖 1 · <a href="https://x.com/ArtificialAnlys/status/2061494730417115402">prompt ↗</a></sub><br>A four-up grid animates one kitchen still: in the Cosmos panel the pot foams over onto the lit burner, while LTX-2 Pro, Wan 2.2 and HunyuanVideo-1.5 handle it differently. Artificial Analysis made it from a shared start image and a one-line instruction for its image-to-video arena results.</td><td width="50%" valign="top"><a href="https://x.com/NVIDIAAI/status/2061871999237161354"><img src="https://pbs.twimg.com/amplify_video_thumb/2061871925773914112/img/T79irX4Ja8goEB_6?format=webp&amp;name=small" alt="Rockfall blocks a coastal road, dashcam view" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nvidiaai-161354">Rockfall blocks a coastal road, dashcam view</a></b><br><sub>Cosmos 3 · @NVIDIAAI · ♥ 8</sub><br>A dashcam drive follows a cliffside coastal road, passes a falling-rocks sign, and then boulders and dust spill across the lane ahead. NVIDIA posted it as a Cosmos 3 example of generating picture and sound together.</td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/zekun_hao/status/2061334037151781362"><img src="https://pbs.twimg.com/amplify_video_thumb/2061329899680567296/img/8szs618T5dIPXpiO?format=webp&amp;name=small" alt="Boiling pot foams over to reveal glowing lettering" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=zekun_hao-781362">Boiling pot foams over to reveal glowing lettering</a></b><br><sub>Cosmos 3 · @zekun_hao · 🔖 8</sub><br>A pot boils over on a gas stove, and as foam pours down its side a neon-green COSMOS3 sign lights up. Shared by a researcher who says they led Cosmos3-Super&#x27;s image-to-video work.</td><td width="50%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/NVIDIAAI/status/2117332458450702458"><img src="https://pbs.twimg.com/amplify_video_thumb/2117325843404120064/img/n7qVM59tISTisV_i?format=webp&amp;name=small" alt="Depth video becomes detailed robot-hand footage" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=nvidiaai-702458">Depth video becomes detailed robot-hand footage</a></b><br><sub>Cosmos 3 · @NVIDIAAI · 🔖 7</sub><br>Grayscale depth views of a robot arm and hand sit beside the colour video generated from them: two toy-handling runs, each with its own kitchen-style room, materials and toy. NVIDIA posted it to show that Cosmos can restyle a simulated scene while the movement still follows the depth input.</td><td width="50%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
