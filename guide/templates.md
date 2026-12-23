# Prompt Templates

[← Back to the list](../README.md) · **English** · [简体中文](../zh-CN/guide/templates.md)

Twenty-four fill-in templates for the jobs people actually make videos for. Replace the [brackets], keep the structure. Written for this list; each one names models whose documented limits fit the job.

| Template | For | Good fits |
|---|---|---|
| [Product hero shot](#product-hero) | One 8-second shot that makes a single product look expensive. | Veo, Seedance, Kling |
| [15-second product ad](#product-ad-15s) | A complete small ad with a hook, a use moment and a payoff. | Seedance, Kling, Wan, Hailuo (MiniMax H3) |
| [Food ASMR macro](#food-asmr) | Satisfying close-ups where the sound does half the work. | Veo, Kling, Hailuo (MiniMax H3) |
| [Editorial fashion film](#fashion-film) | A lookbook that feels like a magazine shoot in motion. | Kling, Seedance, Veo |
| [UGC talking-to-camera](#ugc-testimonial) | A casual phone-style recommendation that does not feel like an ad. | Veo, Seedance, Grok Imagine, Kling |
| [Street interview](#street-interview) | A vox pop with a question, an unexpected answer and a reaction. | Veo, Kling, Gemini Omni |
| [Two-person dramatic scene](#dialogue-scene) | A short scene with tension carried by faces and two lines. | Veo, Kling, Seedance |
| [30-second film trailer](#trailer-30s) | A trailer that builds from quiet to loud with one recurring character. | Seedance, Kling, Wan |
| [FPV one-take fly-through](#one-take-tour) | One continuous flight that travels through several spaces. | Seedance, Kling, Veo |
| [Chase sequence](#chase) | A readable chase where the geography stays clear. | Seedance, Kling, Hailuo (MiniMax H3) |
| [Transformation from first to last frame](#transformation) | Turn image A into image B with a visible in-between. | Kling, Vidu, Veo, PixVerse |
| [Anime duel](#anime-fight) | A hand-drawn style fight with original characters. | Seedance, Vidu, Kling |
| [Claymation mini story](#clay-short) | A warm, handmade little story in three beats. | Veo, Hailuo (MiniMax H3), PixVerse |
| [Nature documentary moment](#nature-doc) | A single wildlife behaviour with calm narration. | Veo, Kling |
| [Beat-synced music video](#music-video) | Cuts that land on your own track. | Seedance, Wan |
| [Bring a still image to life](#animate-still) | Subtle motion from one picture without changing it. | Midjourney Video, Grok Imagine, Kling, Luma Ray |
| [Same character across scenes](#character-refs) | Keep one face, outfit and prop consistent through a short story. | Seedance, Vidu, HappyHorse, Kling |
| [Restyle your own footage](#restyle) | Turn a phone clip into another look while keeping the performance. | Luma Ray, Runway, Wan, Gemini Omni |
| [Product launch motion graphics (code)](#saas-launch) | A 30-second launch video drawn entirely with code, easy to revise. | Claude Opus, Claude Sonnet, GPT, Gemini |
| [Explain how something works (code)](#explainer-code) | A diagram-driven explainer where every element is accurate. | Claude Opus, Claude Sonnet, GPT |
| [Kinetic lyric video (code)](#lyric-kinetic) | Words that move with your song, frame-accurate. | Claude Opus, GPT, Gemini |
| [Pixel-art game trailer](#pixel-game) | A retro trailer for a game that does not exist yet. | Claude Opus, Seedance, Kling |
| [Architecture walkthrough](#interior-walkthrough) | A calm, real-estate quality tour of a space. | Veo, Kling, Luma Ray |
| [Slow-burn horror beat](#horror-tension) | One unsettling shot that pays off in the last second. | Veo, Kling, Seedance |

<a id="product-hero"></a>

## Product hero shot

One 8-second shot that makes a single product look expensive.

Good fits: [Veo](../models/veo.md) · [Seedance](../models/seedance.md) · [Kling](../models/kling.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=product-hero)

```text
Macro close-up of [product, material and colour] standing on [surface] in a [dark / bright] studio.
Camera: slow 90-degree orbit, ending front-on with the logo facing the lens.
Light: one hard rim light from the left, soft fill from below; a single water drop slides down [part].
Look: commercial product film, shallow depth of field, no people, no on-screen text.
Sound: a low swell, then one crisp [click / pour / snap] on the final frame.
```

> Logos warp when they move; keep the label facing the camera and nearly still.

<a id="product-ad-15s"></a>

## 15-second product ad

A complete small ad with a hook, a use moment and a payoff.

Good fits: [Seedance](../models/seedance.md) · [Kling](../models/kling.md) · [Wan](../models/wan.md) · [Hailuo (MiniMax H3)](../models/hailuo.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=product-ad-15s)

```text
15-second vertical ad for [product] aimed at [audience]. Same product and colours in every shot.
0-3s: Hook. [The annoying problem], extreme close-up, fast push-in.
3-9s: [Person, age and outfit] uses the product in [place]; medium shot, handheld.
9-13s: The result, [visible change], slow-motion detail.
13-15s: Product alone on [surface], camera locked off.
Voiceover, friendly and unhurried: "[one line under 12 words]". Light music, no subtitles.
```

> Put the product in the first frame of an image reference if the model accepts one; text alone drifts.

<a id="food-asmr"></a>

## Food ASMR macro

Satisfying close-ups where the sound does half the work.

Good fits: [Veo](../models/veo.md) · [Kling](../models/kling.md) · [Hailuo (MiniMax H3)](../models/hailuo.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=food-asmr)

```text
Extreme macro of [food] on a [board / pan / plate]. A [knife / spoon / hand] slowly [cuts / pours / breaks] it.
We see [the texture: crust cracking, filling stretching, steam rising]. Slow motion, locked-off camera.
Warm side light, dark background.
Audio: crisp, close-miked [crunch / sizzle / pour] sounds only. No music, no voice.
```

> Name one action and one sound; two actions turn into mush.

<a id="fashion-film"></a>

## Editorial fashion film

A lookbook that feels like a magazine shoot in motion.

Good fits: [Kling](../models/kling.md) · [Seedance](../models/seedance.md) · [Veo](../models/veo.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=fashion-film)

```text
A model in [outfit, fabric and colour] walks through [location] at [time of day].
Shot 1: wide, low angle, the fabric catching the wind. Shot 2: medium, turning to camera. Shot 3: close-up of [detail].
Camera moves slowly and smoothly; no zooms. Film look: [35mm / medium format], [muted / saturated] palette.
Ambient sound of [place] and a slow, minimal beat.
```

> Describe fabric behaviour (flowing, stiff, glossy); it is what sells clothes on video.

<a id="ugc-testimonial"></a>

## UGC talking-to-camera

A casual phone-style recommendation that does not feel like an ad.

Good fits: [Veo](../models/veo.md) · [Seedance](../models/seedance.md) · [Grok Imagine](../models/grok-imagine.md) · [Kling](../models/kling.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=ugc-testimonial)

```text
Vertical phone selfie video. [Person: age, hair, casual clothes] sits in [everyday place], natural window light,
slightly handheld. They hold up [product] and speak to the camera, relaxed, a little amused:
"[Line 1, the problem]. [Line 2, what changed]."
Small natural gestures, one quick glance at the product. Room tone only, no music, no subtitles.
```

> Keep lines short (about two words per second); long lines come out rushed or garbled.

<a id="street-interview"></a>

## Street interview

A vox pop with a question, an unexpected answer and a reaction.

Good fits: [Veo](../models/veo.md) · [Kling](../models/kling.md) · [Gemini Omni](../models/gemini-omni.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=street-interview)

```text
Street interview on [busy place] at [time]. Handheld camera, shallow depth of field, a microphone enters frame.
Interviewer (off camera): "[short question]?"
[Interviewee: age, style] thinks for a beat, then says, deadpan: "[surprising answer]."
The interviewer laughs softly. Audio: traffic and crowd, clear voices, no music.
```

> Say who speaks each line; models otherwise give both lines to one face.

<a id="dialogue-scene"></a>

## Two-person dramatic scene

A short scene with tension carried by faces and two lines.

Good fits: [Veo](../models/veo.md) · [Kling](../models/kling.md) · [Seedance](../models/seedance.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=dialogue-scene)

```text
[Setting, time, weather]. [Character A: face, clothes] and [Character B: face, clothes] sit [facing / side by side].
Shot 1: over-the-shoulder on B. A says quietly: "[line]."
Shot 2: close-up on B's face; a long pause, eyes lowering. B answers: "[line]."
Shot 3: wide, B stands and leaves frame.
Restrained acting, soft practical lights, [ambient sound]. No music until the last shot.
```

> Write what the face does ("eyes lowering"), not the emotion's name.

<a id="trailer-30s"></a>

## 30-second film trailer

A trailer that builds from quiet to loud with one recurring character.

Good fits: [Seedance](../models/seedance.md) · [Kling](../models/kling.md) · [Wan](../models/wan.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=trailer-30s)

```text
30-second trailer for an original [genre] film. Protagonist in every shot: [face, hair, clothing, one odd detail].
0-6s: quiet establishing shot of [world]. 6-12s: the first sign of [threat or mystery].
12-20s: three fast shots of [conflict], cutting on the beat. 20-26s: the protagonist faces [it], slow push-in.
26-30s: black screen, then one striking image and silence.
Score: low drone rising into percussion. Consistent [colour palette] throughout.
```

> Repeat the same identity line word for word; paraphrasing it changes the face.

<a id="one-take-tour"></a>

## FPV one-take fly-through

One continuous flight that travels through several spaces.

Good fits: [Seedance](../models/seedance.md) · [Kling](../models/kling.md) · [Veo](../models/veo.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=one-take-tour)

```text
One continuous FPV drone shot, no cuts. Start on [opening detail], pull back and fly through [doorway / window]
into [space 1], dive past [object], rush out over [space 2], climb to reveal [final wide view].
Speed: fast in the middle, slowing for the reveal. Morning light, natural motion blur.
Sound: wind that changes as we move between spaces.
```

> List the spaces in order with one landmark each; vague routes turn into hidden cuts.

<a id="chase"></a>

## Chase sequence

A readable chase where the geography stays clear.

Good fits: [Seedance](../models/seedance.md) · [Kling](../models/kling.md) · [Hailuo (MiniMax H3)](../models/hailuo.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=chase)

```text
[Runner] is chased by [pursuer] through [location with obstacles]. Screen direction: always left to right.
Shot 1: wide, both visible. Shot 2: tracking shot beside the runner vaulting [obstacle].
Shot 3: low angle, pursuer crashes through [object]. Shot 4: runner's close-up, breathing hard, sees [exit].
Handheld energy, motion blur, footsteps and impacts in sync.
```

> Fix the screen direction; without it the two seem to run at each other.

<a id="transformation"></a>

## Transformation from first to last frame

Turn image A into image B with a visible in-between.

Good fits: [Kling](../models/kling.md) · [Vidu](../models/vidu.md) · [Veo](../models/veo.md) · [PixVerse](../models/pixverse.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=transformation)

```text
First frame: [your image A]. Last frame: [your image B].
The [subject] stays in the same position while [part by part, from where to where] turns into [new form]:
first [detail], then [detail], finally [detail]. Camera stays locked off.
A rising shimmer sound that lands exactly when the change completes.
```

> Make both frames match in framing and size, or the model cuts instead of morphing.

<a id="anime-fight"></a>

## Anime duel

A hand-drawn style fight with original characters.

Good fits: [Seedance](../models/seedance.md) · [Vidu](../models/vidu.md) · [Kling](../models/kling.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=anime-fight)

```text
Hand-drawn anime, bold line art, limited-animation timing with sharp smears. Two original characters:
[Fighter A: hair, weapon, colour] and [Fighter B: hair, weapon, colour] on [arena].
Shot 1: standoff, wind lifting cloth. Shot 2: clash in one explosive frame, impact lines.
Shot 3: slow motion as [attack] passes close to a face. Shot 4: both land back to back.
```

> Invent your own characters; names of existing anime get blocked or copied.

<a id="clay-short"></a>

## Claymation mini story

A warm, handmade little story in three beats.

Good fits: [Veo](../models/veo.md) · [Hailuo (MiniMax H3)](../models/hailuo.md) · [PixVerse](../models/pixverse.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=clay-short)

```text
Stop-motion claymation with visible fingerprints in the clay and a slightly choppy 12 fps feel.
[Clay character] in a tiny [set] wants [thing]. Beat 1: they try [first way] and fail funnily.
Beat 2: they get an idea. Beat 3: it works, but [small twist].
Soft studio light, miniature depth of field, playful plucked-string music and squishy foley.
```

> Ask for "stop-motion" and "12 fps feel"; "3D animation" gives smooth plastic instead.

<a id="nature-doc"></a>

## Nature documentary moment

A single wildlife behaviour with calm narration.

Good fits: [Veo](../models/veo.md) · [Kling](../models/kling.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=nature-doc)

```text
Nature documentary. Telephoto shot of [animal] in [habitat] at dawn, breath visible in cold air.
The [animal] [one specific behaviour]. Camera holds, then a slow push-in on the eyes.
Narrator, calm and low: "[one sentence of fact or suspense]."
Audio: wind, distant birds, the animal's movement; no music.
```

> Telephoto plus a locked camera sells realism better than sweeping moves.

<a id="music-video"></a>

## Beat-synced music video

Cuts that land on your own track.

Good fits: [Seedance](../models/seedance.md) · [Wan](../models/wan.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=music-video)

```text
Music video for [Audio 1], [genre] at [tempo] BPM. Performer: [look] (from [Image 1]).
Cut on every downbeat. Verse: [calm visual idea], slow camera. Chorus: [big visual idea], fast orbit and light bursts.
Palette: [two colours]. Keep the performer's face and outfit identical in every shot.
```

> Upload the track itself, trimmed to the section you want (reference audio is capped, 45 s on HappyWan); describing the beat in words does not sync.

<a id="animate-still"></a>

## Bring a still image to life

Subtle motion from one picture without changing it.

Good fits: [Midjourney Video](../models/midjourney-video.md) · [Grok Imagine](../models/grok-imagine.md) · [Kling](../models/kling.md) · [Luma Ray](../models/luma-ray.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=animate-still)

```text
Animate the image. Only these things move: [hair and clothes in a light breeze], [steam / clouds / water],
and [one small human action, such as a slow blink or a half smile]. Everything else stays exactly as it is.
Camera: very slow push-in. Loop-friendly: end close to where it began.
```

> Describe only motion; re-describing the picture invites the model to redraw it.

<a id="character-refs"></a>

## Same character across scenes

Keep one face, outfit and prop consistent through a short story.

Good fits: [Seedance](../models/seedance.md) · [Vidu](../models/vidu.md) · [HappyHorse](../models/happyhorse.md) · [Kling](../models/kling.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=character-refs)

```text
[Image 1] is [name], keep face, hair and outfit identical. [Image 2] is the [prop]. [Image 3] is the [location].
Scene 1: [name] finds the [prop] in [location], medium shot. Scene 2: close-up of hands turning it over.
Scene 3: wide shot, [name] walks away holding it. Same colour grade and lens throughout.
```

> Give every file one job and use the same tag every time you mention it.

<a id="restyle"></a>

## Restyle your own footage

Turn a phone clip into another look while keeping the performance.

Good fits: [Luma Ray](../models/luma-ray.md) · [Runway](../models/runway.md) · [Wan](../models/wan.md) · [Gemini Omni](../models/gemini-omni.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=restyle)

```text
Restyle the input video as [target look: watercolor animation / claymation / 1970s film / snowy night].
Keep the same people, actions, timing and camera movement. Change [surfaces, light, background] to match:
[two or three concrete changes]. Do not add or remove characters.
```

> State what must stay as clearly as what changes.

<a id="saas-launch"></a>

## Product launch motion graphics (code)

A 30-second launch video drawn entirely with code, easy to revise.

Good fits: [Claude Opus](../models/claude-opus.md) · [Claude Sonnet](../models/claude-sonnet.md) · [GPT](../models/gpt.md) · [Gemini](../models/gemini.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=saas-launch)

```text
Make a 30-second 1920x1080 launch video for [product] with HyperFrames (or Remotion). Use my real assets in
./assets (logo, screenshots, font). Story: problem (0-6s), product reveal (6-12s), three features (12-24s),
call to action (24-30s). Show me one still per scene before animating. Make visuals look better.
```

> Real screenshots and fonts matter more than any adjective.

<a id="explainer-code"></a>

## Explain how something works (code)

A diagram-driven explainer where every element is accurate.

Good fits: [Claude Opus](../models/claude-opus.md) · [Claude Sonnet](../models/claude-sonnet.md) · [GPT](../models/gpt.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=explainer-code)

```text
Explain [topic] to [audience] in a 60-second animation (Manim or HTML canvas). First write the script and
check every claim; then storyboard five scenes. Show one idea per scene, animate the cause before the effect,
keep labels on screen long enough to read. Add a calm voiceover with TTS and burn in captions.
```

> Ask it to check facts before drawing; a pretty wrong diagram is worse than none.

<a id="lyric-kinetic"></a>

## Kinetic lyric video (code)

Words that move with your song, frame-accurate.

Good fits: [Claude Opus](../models/claude-opus.md) · [GPT](../models/gpt.md) · [Gemini](../models/gemini.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=lyric-kinetic)

```text
Build a lyric video for ./song.mp3 with Remotion, 1080x1920. Transcribe with word-level timestamps, show one line
at a time, emphasise [key words] with scale and colour, and drive background motion from the audio waveform.
Palette [two colours], font [name]. Render stills at three beats for me to approve first.
```

> Word-level timestamps are what make it feel synced; line-level drifts.

<a id="pixel-game"></a>

## Pixel-art game trailer

A retro trailer for a game that does not exist yet.

Good fits: [Claude Opus](../models/claude-opus.md) · [Seedance](../models/seedance.md) · [Kling](../models/kling.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=pixel-game)

```text
16-bit pixel art trailer for an original game called [name]. Hero: [sprite description].
Shots: title screen with blinking "PRESS START"; side-scrolling run through [level]; a boss [description] appears;
a level-up burst; end card with the logo. Crisp pixels, limited palette, chiptune music and 8-bit hits.
```

> With code models, ask for a fixed pixel grid and integer scaling, or edges blur.

<a id="interior-walkthrough"></a>

## Architecture walkthrough

A calm, real-estate quality tour of a space.

Good fits: [Veo](../models/veo.md) · [Kling](../models/kling.md) · [Luma Ray](../models/luma-ray.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=interior-walkthrough)

```text
Slow gimbal walk through [building type] designed in [style], [materials]. Enter from [entry], pass [room],
stop at [focal point] with [view]. Golden-hour sun through [windows] casting long shadows; dust in the light.
No people. Soft room tone and distant [outdoor sound].
```

> Name materials (oak, travertine, brushed steel); "modern house" looks generic.

<a id="horror-tension"></a>

## Slow-burn horror beat

One unsettling shot that pays off in the last second.

Good fits: [Veo](../models/veo.md) · [Kling](../models/kling.md) · [Seedance](../models/seedance.md) · [Real examples](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?tp=horror-tension)

```text
Locked-off shot of [ordinary place] at night, one practical light. [Person] does [mundane action].
Very slowly, [one object in the background] [moves / changes] while they do not notice.
In the last second the light flickers and [small reveal]. Near silence, a faint hum, one sudden creak.
```

> Restraint beats gore; keep the change small enough that viewers rewind.

<sub>Last updated 2026-12-22.</sub>
