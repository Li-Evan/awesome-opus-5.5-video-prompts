# Synthesia

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/synthesia.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=synthesia)

> Turns a script or a prompt into presenter videos with 240+ stock avatars in 140+ languages. Its Syren agent also builds motion-graphics and cinematic videos from one prompt.

| | |
|---|---|
| **Latest** | Express-3 |
| **Released** | 2026-07-15 |
| **Status** | Available |
| **By** | Synthesia |
| **Where to use** | synthesia.io studio, API, ChatGPT and Claude connectors |
| **Pricing** | Free 500 credits/month; Starter $19/mo; Pro $89/mo |
| **Clip length** | Up to 5 min per scene, 4 h per video |
| **Resolution** | 1080p |
| **Sound** | AI voiceover, music |
| **Inputs** | Text only, Multiple references |

## How to prompt Synthesia

**Formula**

```text
Syren prompt:
A [length] [16:9 / 9:16 / 1:1] video for [audience] about [topic].
Afterwards viewers can [action].
Tone: [tone]. Style: [motion graphics / cinematic / cartoon / presenter].
Must include: [key facts].

Import script:
[Scene 1 narration]

[Scene 2 narration]
```

**Do**

- Import script keeps your words as written; press Shift+Enter twice between scenes.
- Write numbers and units the way they are spoken: 'milligrams', not 'mg'.
- Fix hard names with the Pronunciation tool.
- State the length in your prompt; the video comes out in the prompt's language.
- In Syren, bracketed cues like [warmly] or [short pause] steer the delivery.

**Avoid**

- Don't cram several topics into one scene (general practice).
- Don't rely on gesture tags; they only work on older, non-expressive avatars.
- Don't write more than two speakers into a Syren dialogue.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Import script: the blank lines split it into three scenes.**

```text
Welcome to the night shift. Before you clock in, check three things: your badge, your radio and your torch.

If the radio is flat, swap the battery at the desk. Do not borrow one from a colleague's locker.

Questions? Ask Dana at the front desk, or message the safety channel.
```

**Syren prompt: length, shape, content, tone, look and sound.**

```text
A 60-second square (1:1) video for café staff about allergen labels. Explain the three coloured stickers, where each one goes and what to tell a guest who asks. Calm, friendly tone. Clean motion graphics on an off-white background, a casual stock presenter, no music.
```

[Official guide ↗](https://docs.synthesia.io/docs/script) · [Synthesia ↗](https://www.synthesia.io)

<sub>Last updated 2026-12-22.</sub>
