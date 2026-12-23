# Prompting Craft

[← Back to the list](../README.md) · **English** · [简体中文](../zh-CN/guide/prompting.md)

What works across video models, written for this list. Model-specific syntax lives on each model page.

## One shot, one sentence of intent

A clip of a few seconds can hold one action and one camera move. Write the shot you would hand a camera operator: who, doing what, where, how the camera sees it, what it sounds like. Stack two actions and the model usually drops one.

```text
[Shot size + angle] of [subject, with 2-3 concrete details] [one action] in [place, time of day].
Camera: [one move]. Light: [source, quality]. Look: [film stock / style]. Sound: [ambience, effects, line].
```

## Shot sizes

| Term | Frames | Use it for |
|---|---|---|
| Extreme wide shot | The place; people are specks | Scale, loneliness, openings |
| Wide shot | Full body plus surroundings | Action and blocking |
| Medium shot | Waist up | Dialogue, UGC talking to camera |
| Close-up | Face or object fills frame | Emotion, product detail |
| Macro | Texture up close | Food, materials, ASMR |
| Over-the-shoulder | Past one person to another | Conversations |

## Camera moves

Name one move and give it a speed. "Slow dolly in" is an instruction; "cinematic camera" is a wish.

| Say | What happens | When |
|---|---|---|
| slow dolly in | Camera walks toward the subject | Tension, realization |
| pull back reveal | Starts close, ends on the whole scene | Reveals, endings |
| orbit | Circles the subject | Products, hero moments |
| tracking shot | Moves with the subject | Walking, running, cars |
| crane up | Rises from eye level to overhead | Scale, farewells |
| handheld | Small natural shake | Documentary, UGC realism |
| FPV drone | Fast flight through gaps | Travel, action, one-take tours |
| whip pan | Blurred fast turn | Transitions between beats |
| dolly zoom | Background stretches while subject stays | Vertigo, shock |
| locked-off | Camera does not move | Let the action carry it; safest for text and faces |

## Light and color

| Say | Feel |
|---|---|
| golden hour, long shadows | Warm, nostalgic |
| overcast soft light | Calm, honest, documentary |
| hard side light, deep shadows | Noir, drama |
| neon practicals, wet street reflections | Night city, cyber |
| candlelight, flicker | Intimate, historical |
| teal and orange grade | Blockbuster |
| 16mm film, soft grain, halation | Vintage cinema |

## Sound and dialogue

Models with native audio read sound notes literally. Quote the exact line, name who says it and how, and keep it short enough to fit the clip (roughly two to three words per second). List ambience and effects separately, and say "no music" or "no subtitles" when you mean it.

```text
The barista looks up and says, quietly amused: "You're early again."
Audio: espresso machine hiss, soft rain on the window. No music, no subtitles.
```

## Keeping people and products consistent

Give a reference image when the model accepts one. In text, repeat the same short identity line (age, hair, clothing, one odd detail) in every shot, and reuse the same words for the same object.

## When it goes wrong

| Symptom | Try |
|---|---|
| Everything happens at once | Cut to one action; move the rest into a second shot |
| Camera ignores you | One move, named, with speed; put it early in the prompt |
| Hands, text or logos break | Keep them large and still; add text in an editor instead |
| Looks like stock footage | Add a specific place, hour, lens and one imperfect detail |
| Character changes face | Use reference images or first-frame input |
| Wrong or garbled speech | Shorter line, quoted, with the speaker named |

## Per-model notes

- **[Kling](../models/kling.md)**: Start with one plain sentence, then add only details that change the shot.
- **[Seedance](../models/seedance.md)**: Give each file a job, then script shots with whole-second ranges.
- **[Muse Video](../models/muse-video.md)**: One idea per clip of about 10 s; tag every file and say what it is for.
- **[Gemini Omni](../models/gemini-omni.md)**: For one take, write 'single continuous shot, no scene cuts'.
- **[Veo](../models/veo.md)**: Lead with the camera, quote dialogue, label SFX and ambient noise.
- **[Wan](../models/wan.md)**: Say what each file is for, then list timed shots with sound.
- **[Hailuo (MiniMax H3)](../models/hailuo.md)**: Say who does what, how the camera moves, and what we hear.
- **[PixVerse](../models/pixverse.md)**: List what must not change, then what happens in each time range.
- **[Vidu](../models/vidu.md)**: Subject, setting, style, then a motion word such as 大动态 or 小动态.
- **[HappyHorse](../models/happyhorse.md)**: With references, call them [Image 1], [Image 2] and say what each one shows.
- **[Runway](../models/runway.md)**: Start with the shot and camera move, then subject, action and place.
- **[Grok Imagine](../models/grok-imagine.md)**: From text, name camera, light and sound; from an image, say what happens next.
- **[FLUX Video](../models/flux-video.md)**: Give each reference a job: “image 1 is the woman, image 2 is the shore.”
- **[Luma Ray](../models/luma-ray.md)**: To restyle footage, describe the finished shot, not the edit you want.
- **[Pika](../models/pika.md)**: Write shot by shot, then give ambient sound and music their own lines.
- **[Midjourney Video](../models/midjourney-video.md)**: Describe only the movement, then choose --motion low or --motion high.
- **[Higgsfield Cinema Studio](../models/higgsfield.md)**: Pick the look in the panel and use the prompt for the scene itself.
- **[Adobe Firefly Video](../models/firefly.md)**: Write shot type, character, action, place and look, in that order.
- **[BACH](../models/bach.md)**: Say what happens and how the camera moves; give every @ file a role.
- **[Utopai X](../models/utopai.md)**: One focused action per clip: say what changes and how the camera moves.
- **[Agnes Video](../models/agnes.md)**: Write subject, action, camera, style, sound, then what must stay the same.
- **[HiDream-O1-Video](../models/hidream-video.md)**: Pick the mode by your assets: text, first frame, first plus last, or references.
- **[P-Video](../models/p-video.md)**: Subject, action, place, camera, style, then "Audio:" and the sound.
- **[Boreal](../models/boreal.md)**: Write subject, action, camera and sound; call files Image 1, Video 1.
- **[Vivix W](../models/vivix.md)**: Say who, what happens and how it ends, then camera and sound.
- **[SkyReels](../models/skyreels.md)**: Tag each reference (@image1, @video1) and use that tag in the prompt.
- **[MuseSteamer](../models/musesteamer.md)**: Name the subject by looks, give one action and its size, then the camera.
- **[LTX](../models/ltx.md)**: Describe the shot as one paragraph, in the order things happen, sound included.
- **[HunyuanVideo](../models/hunyuan.md)**: Start with subject, motion and scene, then add shot, camera, light and style.
- **[MAGI](../models/magi.md)**: Say who, where and what changes, then camera, pace and sound; time the shots for longer clips.
- **[CogVideoX](../models/cogvideox.md)**: Write one long, detailed English description; for image-to-video, say how the picture moves.
- **[Open-Sora](../models/open-sora.md)**: Describe one scene in a detailed paragraph, or start from an image for more control.
- **[Step-Video](../models/step-video.md)**: Follow the vendor order: quality words, subject, action, setting, camera, video type, style.
- **[Kandinsky Video](../models/kandinsky.md)**: Write one 5-second scene as a paragraph; wrap speech in &lt;S>…&lt;E> and sounds in &lt;AUDCAP>…&lt;ENDAUDCAP>.
- **[SANA-Video](../models/sana-video.md)**: Describe each shot with its start time, put speech in &lt;d>…&lt;/d>, then give soundscape and music.
- **[PAN](../models/pan.md)**: Describe the starting state, then each action and its visible result in one unbroken shot.
- **[MovieRoll](../models/movieroll.md)**: One paragraph, static or tracking camera, actions that can keep going.
- **[HyperFlow H3](../models/hyperflow.md)**: Write subject, action, camera and sound in one prompt; no negative prompt.
- **[Mochi](../models/mochi.md)**: If you still run it, ask for realistic footage with gentle motion.
- **[Stable Video](../models/stable-video.md)**: Give it one moving object on a clean background; set the view angle with parameters, not words.
- **[HeyGen](../models/heygen.md)**: Write the script the way you'd say it, in first person, and state length, orientation and look.
- **[Synthesia](../models/synthesia.md)**: Use Import script to keep your exact words; a blank line starts a new scene.
- **[OmniHuman](../models/omnihuman.md)**: Give camera, mood, talking or singing, actions in order, and where the shot ends.
- **[Tavus](../models/tavus.md)**: Write the system prompt as role, personality with emotional cues, short spoken replies and clear limits.
- **[Viggle Remake](../models/viggle.md)**: Repaint one frame, then describe the finished video in six sections.
- **[SenseNova-Realita](../models/sensenova-realita.md)**: Keep the look in the global prompt; change only the action in each segment.
- **[Genie](../models/genie.md)**: Set viewpoint and scene in short sentences, show why things move, and write triggers as 'Rule:' lines.
- **[Runway GWM Worlds](../models/runway-gwm.md)**: Set up the world once, then send timed actions and lines to a character or the scene.
- **[HappyOyster](../models/happyoyster.md)**: Open with an image, then ask for one clear change at a time.
- **[Odyssey-3](../models/odyssey.md)**: Describe the scene in detail; mid-stream, write the new state, not the action.
- **[Lucy](../models/lucy.md)**: Command word first, then the target and the visible change.
- **[Atlas](../models/atlas.md)**: Describe what the scene looks like, not camera moves or edits; set the path separately.
- **[Cosmos](../models/cosmos.md)**: Write a plain description, then let the official upsampler turn it into detailed JSON.
- **[Claude Opus](../models/claude-opus.md)**: End your brief with "Make visuals look better." (Anthropic's tip) for richer graphics.
- **[Claude Sonnet](../models/claude-sonnet.md)**: Start at medium effort; for edits, ask for the smallest change that does the job.
- **[Claude Fable](../models/claude-fable.md)**: Say what the video is for, then ask it to finish every scene before replying.
- **[GPT](../models/gpt.md)**: Describe how each thing moves, and ask it to check the motion between frames.
- **[Gemini](../models/gemini.md)**: Put size, length and rules first, and ask for detail; it is brief by default.
- **[Grok](../models/grok.md)**: Number the beats, quote on-screen text exactly and ask for stills to check.
- **[DeepSeek](../models/deepseek.md)**: Attach reference stills and require that every frame depends only on time.
- **[Kimi](../models/kimi.md)**: Attach a sketch or clip and name the tool: Blender, Three.js or Godot.
- **[GLM](../models/glm.md)**: State the goal, context, limits and what counts as done, and ask for a plan first.
- **[Qwen](../models/qwen.md)**: Fill in background, objective, style, audience and the exact files you want back.
- **[Hedra](../models/hedra.md)**: The audio carries the words; use the prompt for who speaks, the mood, the gestures and the framing.
- **[Krea Realtime](../models/krea-realtime.md)**: Write long captions that spell out the motion, then keep adjusting the prompt while it runs.
- **[LongCat-Video](../models/longcat-video.md)**: Describe the scene in detail, in Chinese or English; in long videos give each segment its next action.
- **[Ovi](../models/ovi.md)**: One detailed paragraph, spoken lines inside &lt;S> &lt;E>, and the sound described after 'Audio:' at the end.

<sub>Last updated 2026-12-22.</sub>
