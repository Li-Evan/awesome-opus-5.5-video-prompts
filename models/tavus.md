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

## Community cases (4)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/tavus/status/2098478822425546784"><img src="https://pbs.twimg.com/amplify_video_thumb/2098474881407234048/img/fZj_hv6m03Y_1NvA?format=webp&amp;name=small" alt="Charlie, a Cartoon PAL From One Image" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tavus-546784">Charlie, a Cartoon PAL From One Image</a></b><br><sub>Tavus Phoenix-4.5 · @tavus · 🔖 59</sub><br>Inside a retro desktop window, a 3D cartoon boy named Charlie talks to camera, flips into anime and clay looks, and brings in cartoon, anime and animal characters. According to Tavus, Phoenix-4.5 needs only one picture to make a character that can hold a live conversation.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tavus-152627">Image-to-Replica Turns One Picture Into a Speaker</a></b><br><sub>Tavus Phoenix-4 · @tavus · 🔖 833</sub><br>A motion-graphics launch film walks through uploading a headshot and picking a voice, then fans out video-call windows with cartoon, illustrated and realistic characters. Tavus says a single picture, such as a mascot or an AI-designed face, is enough to make a conversational avatar on the same Phoenix-4 pipeline as its other ones.</td><td width="33%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/tavus/status/2115896850117226680"><img src="https://pbs.twimg.com/amplify_video_thumb/2115893348070457344/img/6gHS16LnbloumyMl?format=webp&amp;name=small" alt="Characters Born From a Sentence Introduce Themselves" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tavus-226680">Characters Born From a Sentence Introduce Themselves</a></b><br><sub>Tavus · @tavus · 🔖 14</sub><br>A cartoon host welcomes four new characters (a language tutor, an anime-style mock-interview coach, a hotel front-desk clerk and an onboarding guide), and each explains their job in a different art style. Tavus says they were all created in Face Studio from text alone, without filming anyone, and can talk in real time.</td><td width="33%" valign="top"><a href="https://x.com/tavus/status/2105704783185375402"><img src="https://pbs.twimg.com/amplify_video_thumb/2105704554277011456/img/Dc16oatgzqaFk1A4?format=webp&amp;name=small" alt="Griffin Coaches a Rubik&#x27;s Cube Live" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tavus-375402">Griffin Coaches a Rubik&#x27;s Cube Live</a></b><br><sub>Tavus Griffin · @tavus · 🔖 524</sub><br>A man works through a Rubik&#x27;s cube beside a laptop while an AI coach in a video window watches the cube and talks him through the turns, with some stretches played at double speed. Tavus presents the coach as its Griffin model, which keeps watching while it talks and stays quiet when he pauses to think.</td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
