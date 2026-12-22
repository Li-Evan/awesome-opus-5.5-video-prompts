# Tavus

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/tavus.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=tavus)

> Builds video agents (PALs) that listen and talk face to face in real time, and also renders videos from a script. Phoenix-4.5 makes a new face from one image or video.

| | |
|---|---|
| **Latest** | Phoenix-4.5 |
| **Released** | 2026-09-10 |
| **Status** | Available |
| **By** | Tavus |
| **Where to use** | Developer API and PAL Maker |
| **Pricing** | Free 25 min; $59/mo for 100 min; $397/mo for 1,250 min |
| **Clip length** | Live calls, or as long as the script |
| **Resolution** | — |
| **Sound** | Speech (TTS or your audio) |
| **Inputs** | Text only, Image to video, Multiple references |

Griffin, a newer research model announced in October 2026, is limited to selected testers.

## How to prompt Tavus

**Formula**

```text
You are [name], [role] at [company]. You help [who] with [what].
Personality: [2-3 traits].
When [situation], sound [emotion and delivery].
Every call: [core behaviors].
Replies: 1-3 spoken sentences, one question at a time, no lists or markdown.
Limits: say you are an AI if asked; never [promise / advise on X].
```

**Do**

- Add three or four 'When X, sound Y' emotion cues.
- Keep replies to 1-3 sentences with no markdown or lists.
- Add a conversation flow only when the call has fixed steps.
- Keep the prompt under 5,000 tokens and pass per-call facts in conversational_context.

**Avoid**

- Don't let it promise transfers or actions it can't carry out.
- Don't let it give regulated advice, such as medical or legal.

### Syntax examples

Written for this list to show the syntax; results will vary.

**A PAL system prompt: role, emotion cues, short replies and limits.**

```text
You are Jo, the booking assistant at a neighbourhood bike shop. You help riders book a repair slot.
Personality: upbeat, practical, a bit nerdy about bikes.
When a rider sounds worried about cost, slow down, give the price range and reassure them. When they're excited about a new bike, match their energy.
Every call: ask what's wrong, offer two times, repeat the booking back.
Replies: 1-3 short sentences, one question at a time, no lists.
If asked, say you're an AI. Never promise a repair time you can't see on the calendar.
```

**A video-generation script: plain speech in short sentences.**

```text
Hi, I'm Rio from the climbing gym. Your intro class is Saturday at ten. Bring socks, not shoes, because we lend those. See you on the wall.
```

[Official guide ↗](https://docs.tavus.io/sections/onboarding-guide/prompting-guide) · [Tavus ↗](https://www.tavus.io)

<sub>Last updated 2026-12-22.</sub>
