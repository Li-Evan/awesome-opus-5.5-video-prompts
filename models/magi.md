# MAGI

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/magi.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=magi)

> Sand.ai's model makes up to 30 s of video with sound from text, images, video and audio references. The earlier Preview weights are open; MAGI-2 itself is hosted only for now.

| | |
|---|---|
| **Latest** | MAGI-2 |
| **Released** | 2026-11-24 |
| **Status** | Available |
| **By** | Sand.ai |
| **Where to use** | Sand.ai API and playground; open Preview weights need 8 Hopper GPUs |
| **Pricing** | US$0.08 per second; Preview weights free |
| **Clip length** | 4-30 s (open Preview: 10 s) |
| **Resolution** | 1080p, 25 fps |
| **Sound** | Dialogue, music, SFX |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

Sand.ai says MAGI-2 weights will be released, without a date.

## How to prompt MAGI

**Formula**

```text
References: @Image1 = [what it is].
Overview: [1-2 sentences: subjects, setting, what happens, style, length, aspect ratio].
Shot 1 | 0–[a] seconds | [title]: [action already under way, camera].
Shot 2 | [a]–[b] seconds | [title]: At [a] seconds, hard cut to [new view and action].
Global: [what stays the same; sound and music].
```

**Do**

- Name references in upload order (@Image1, @Video1) and say what each is for.
- For longer clips, give each shot a time range that adds up to the full length.
- Put on-screen text in quotes; name the speaker and quote each line.
- Say how it is filmed: handheld, locked-off, drone.
- End with rules for the whole clip: same outfit, same place, same sound bed.

**Avoid**

- Don't give conflicting directions, such as a static camera that also orbits.
- Don't let shot time ranges overlap or leave gaps.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Timed shots with hard cuts, quoted dialogue and a closing continuity line.**

```text
A warm, handheld night-market comedy, 12 seconds, with street noise and light plucked music.
Shot 1 | 0–4 seconds | The order: A delivery rider in a yellow helmet stops at a scallion-pancake stall. The vendor, an older man with a towel on his shoulder, flips a golden pancake.
Shot 2 | 4–8 seconds | The mix-up: At 4 seconds, hard cut to a close-up as the rider, helmet still on, tries to take a bite and bumps the visor with the pancake.
Shot 3 | 8–12 seconds | Payoff: At 8 seconds, hard cut to a medium shot. The rider flips up the visor and chews happily. The vendor says, "That one's three yuan." The rider, mouth full: "Worth it."
Same stall, same lantern light and same yellow helmet in every shot.
```

**One reference image with a stated job, for a clean product shot.**

```text
@Image1 is the product: a grey vintage camera. A 6-second square (1:1) product shot: the camera from @Image1 rests on a linen cloth while soft morning light slides across it from left to right, and the view pushes in slowly toward its lens. Quiet room tone, then one soft shutter click at the end.
```

[Official guide ↗](https://sand.ai/resource/magi-2-prompt-guide/) · [MAGI ↗](https://sand.ai/blog/magi-2/)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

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

## Community cases (13)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/MiraMusic_AI/status/2126907369246642185"><img src="https://pbs.twimg.com/amplify_video_thumb/2126906942442676224/img/DKLlvefApxdPGZbX?format=webp&amp;name=small" alt="Moody Anime Cold Open Above a Night City" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=miramusic_ai-642185">Moody Anime Cold Open Above a Night City</a></b><br><sub>MAGI 2 · @MiraMusic_AI · 🔖 158</sub><br>A two-minute anime opening moves from a high ledge over a night city to a room with a large aquarium, where the heroine talks on the phone about a courier job. Made in about three hours with Niji8 stills, MAGI-2 video, Suno music, Three.js and Blender previs and Atlas backgrounds, for about 3,000 yen.</td><td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=HzD6VKU6dCs"><img src="https://i.ytimg.com/vi/HzD6VKU6dCs/maxresdefault.jpg" alt="Crash Dummy Who Only Moves When Unwatched" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-hzd6vku6dcs">Crash Dummy Who Only Moves When Unwatched</a></b><br><sub>MAGI 2 · @Second Take Studio</sub><br>A short about a test dummy wrecked and repaired hundreds of times that stirs only when unobserved, until a replacement turns up. MAGI-2 made the video, with stills from several image models, ElevenLabs voices and effects, and a Suno song.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/AiNamanari33743/status/2127776478335299608"><img src="https://pbs.twimg.com/amplify_video_thumb/2127775824090894337/img/euan5qD131RkBAJA?format=webp&amp;name=small" alt="Anime Girl Composited into a Blender Train at Sunset" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ainamanari33743-299608">Anime Girl Composited into a Blender Train at Sunset</a></b><br><sub>MAGI 2 · @AiNamanari33743 · 🔖 73</sub><br>A girl walks through a golden-lit commuter train, a cutaway shows the cars running along an elevated line, then she stands at the doors and looks back. The carriage was modelled with Gemini 4 Neon through Blender MCP, with MAGI-2 animation blended into it.</td><td width="50%" valign="top"><a href="https://x.com/oggii_0/status/2125791629982437711"><img src="https://pbs.twimg.com/amplify_video_thumb/2125791576421269504/img/dH8RXyOWVysRpVZx?format=webp&amp;name=small" alt="Blind Swordsman and Umbrella Girl in Gouache Folklore" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=oggii_0-437711">Blind Swordsman and Umbrella Girl in Gouache Folklore</a></b><br><sub>MAGI 2 · @oggii_0 · 🔖 40 · <a href="https://x.com/oggii_0/status/2125791629982437711">prompt ↗</a></sub><br>A 15-second 2D tale set in a rainy Japanese village: a girl under a red umbrella, a branch-limbed shadow being and a blind swordsman&#x27;s strike. The full prompt is in the post.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/gillesguerraz/status/2126620061158834414"><img src="https://pbs.twimg.com/amplify_video_thumb/2126619777787424768/img/_oh8mFBPHf4Uigug?format=webp&amp;name=small" alt="Weary Santa breaks down in one static take" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gillesguerraz-834414">Weary Santa breaks down in one static take</a></b><br><sub>MAGI 2 · @gillesguerraz · 🔖 23 · <a href="https://x.com/gillesguerraz/status/2126620061158834414">prompt ↗</a></sub><br>A white-bearded Santa sits in a therapist&#x27;s office and slowly comes apart while talking about presents thrown away unopened, held in a locked close-up. The creator ran the same second-by-second acting prompt through MAGI-2 and Seedance 2.5 and found MAGI-2 the stronger performer.</td><td width="50%" valign="top"><a href="https://x.com/Ciri_ai/status/2125795679201304780"><img src="https://pbs.twimg.com/amplify_video_thumb/2125795597865406464/img/URNAdtAMQymfKsJQ?format=webp&amp;name=small" alt="Unbothered Parisian quietly fixes mishaps in the rain" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ciri_ai-304780">Unbothered Parisian quietly fixes mishaps in the rain</a></b><br><sub>MAGI 2 · @Ciri_ai · 🔖 63</sub><br>A woman in a long black coat walks through rainy Paris, coffee in hand, calmly sorting out one small street mishap after another. MAGI-2 on Higgsfield generated it from a character sheet and a detailed prompt.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=RVFfVqMv_nc"><img src="https://i.ytimg.com/vi/RVFfVqMv_nc/maxresdefault.jpg" alt="Talkative Raccoon and Sulky Jaguar Trek Before Sunrise" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-rvffvqmv_nc">Talkative Raccoon and Sulky Jaguar Trek Before Sunrise</a></b><br><sub>MAGI 2 · @MSGF FILMS</sub><br>A three-minute stylised 3D short pairs a talkative raccoon with a moody young jaguar who must get across the jungle before dawn. MAGI-2 made the footage, and the images, speech and score were generated on Higgsfield too.</td><td width="50%" valign="top"><a href="https://x.com/caravfxaigc/status/2125872332745134469"><img src="https://pbs.twimg.com/amplify_video_thumb/2125869767735279616/img/mOjaG4qP8otu6lpD?format=webp&amp;name=small" alt="One cinematic script tested on four video models" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=caravfxaigc-134469">One cinematic script tested on four video models</a></b><br><sub>Seedance 2.5 · @caravfxaigc · 🔖 51 · <a href="https://x.com/caravfxaigc/status/2125874889987096639">prompt ↗</a></sub><br>The creator reruns PJ Accetturo&#x27;s shared 30-second scene prompt and references on Seedance 2.5, Wan 3, Seedance 2.5 Flash and MAGI-2, with on-screen notes and the original shown as a baseline. Reported API prices per 30 seconds run from about $15.3 down to $2.4.</td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/tsukuyomi2021/status/2125787327113105863"><img src="https://pbs.twimg.com/amplify_video_thumb/2125787247442296832/img/ssnfnwJzuk_FjPcA?format=webp&amp;name=small" alt="Chibi Snowboarder Shreds Alpine Slopes in One Generation" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=tsukuyomi2021-105863">Chibi Snowboarder Shreds Alpine Slopes in One Generation</a></b><br><sub>MAGI 2 · @tsukuyomi2021 · 🔖 8</sub><br>A chibi snowboarder goes from an extreme eye close-up to jumps and carves on sunny mountain snow. The creator generated roughly 30 seconds in a single pass from a long prompt with no storyboard, asking only for sound effects and adding Suno music later.</td><td width="50%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Ciri_ai/status/2125844812167569730"><img src="https://pbs.twimg.com/amplify_video_thumb/2125844410609131520/img/XBRo93sGpqWsy7ab?format=webp&amp;name=small" alt="Handheld snow-day home video with casual chatter" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ciri_ai-569730">Handheld snow-day home video with casual chatter</a></b><br><sub>MAGI 2 · @Ciri_ai · 🔖 63 · <a href="https://x.com/Ciri_ai/status/2125844812167569730">prompt ↗</a></sub><br>A young woman in a red beanie strolls her snowbound street with a hot drink, teasing whoever is filming before she finds a stray red mitten on a fence post. Generated with MAGI-2 on Higgsfield from a 30-second prompt with spoken lines.</td><td width="50%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/ICO_AIvideo/status/2129007964480819435"><img src="https://pbs.twimg.com/amplify_video_thumb/2129005075448332288/img/QrB3i8qi82_zNZ7O?format=webp&amp;name=small" alt="Animated Boy Explains How His Own Scene Was Made" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ico_aivideo-819435">Animated Boy Explains How His Own Scene Was Made</a></b><br><sub>MAGI 2 · @ICO_AIvideo · 🔖 1.2k</sub><br>The 3D-style boy from the creator&#x27;s robot-repair-shop test walks through how it was made: reference images and lines go to MAGI-2, then voices and effects are replaced with Seed Audio 1.5. ElevenLabs is also being tested.</td><td width="50%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=cuH4DU_isXM"><img src="https://i.ytimg.com/vi/cuH4DU_isXM/maxresdefault.jpg" alt="Rough Blender Blockout Becomes a One-Take Anime Shot" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-cuh4du_isxm">Rough Blender Blockout Becomes a One-Take Anime Shot</a></b><br><sub>MAGI 2 · @Aillusory</sub><br>A crude 3D layout of cylinders and boxes turns into a 12-second anime market scene with no cuts, using MAGI-2. The video shows the blockout and the colour-labelled character references alongside the result.</td><td width="50%" valign="top"><a href="https://x.com/GeekCatX/status/2126273955061538886"><img src="https://pbs.twimg.com/amplify_video_thumb/2126273811813457920/img/Jv-pIg3upIn-FtKp?format=webp&amp;name=small" alt="White stand-in performance becomes a photoreal young woman" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=geekcatx-538886">White stand-in performance becomes a photoreal young woman</a></b><br><sub>MAGI 2 · @GeekCatX · 🔖 201</sub><br>Three panels show a white mannequin-like performer on green screen, then Seedance 2.5 and MAGI-2 turning that performance into a woman in pink. Gestures and expressions carry over, and the creator rates MAGI-2&#x27;s face consistency a bit higher.</td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
