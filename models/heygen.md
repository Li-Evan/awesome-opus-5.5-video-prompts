# HeyGen

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/heygen.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=heygen)

> Makes talking-avatar videos from a photo or clip plus a script, and its Video Agent builds whole videos from a brief. HeyGen Video 1 generates 5-30 s scenes from text and references.

| | |
|---|---|
| **Latest** | Avatar 6 |
| **Released** | 2026-11-17 |
| **Status** | Available |
| **By** | HeyGen |
| **Where to use** | HeyGen web and mobile app, API, MCP |
| **Pricing** | Free 3 videos/month; Creator $29/mo; Pro $49/mo; API: Avatar 6 from $3/min, HeyGen Video 1 from $0.02/s |
| **Clip length** | Avatar: length of the audio; Video 1: 5-30 s |
| **Resolution** | 1080p or 2K (Avatar 6); 480p-2K (Video 1) |
| **Sound** | Voice, dialogue, SFX, ambience |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

Cloning a real person needs their consent; using their video as a reference is Enterprise-only.

## How to prompt HeyGen

**Formula**

```text
Video Agent:
A [length] [portrait/landscape] video for [audience].
Tone: [e.g. warm, a bit self-deprecating].
Look: [art direction, colours, motion].
Script: "[first-person lines, exactly as spoken]"

HeyGen Video:
[Lens and shot], [camera position]. [Person with textures] [action and what the hands touch] in [place]. [Light].
They say, "[short line]". Sounds: [sounds]. No music.
```

**Do**

- The script matters most: tell it as a first-person story.
- Set the voice with one tone line instead of timestamps.
- Paste the full script when you want control over the scenes.
- For HeyGen Video, name the lens and camera position, not just a mood.
- Count about 2.5 English words per second of dialogue.
- For natural skin in HeyGen Video, ask for texture and say 'no retouching'.

**Avoid**

- In Video Agent, don't write 'no B-roll'; say what you want instead.
- Don't build the script around a string of questions.
- Don't expect long on-screen text or close hand work to hold up in HeyGen Video.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Video Agent: length, orientation, a tone line, a look and the exact script.**

```text
A 20-second portrait video for new tenants about recycling. Tone: warm and a little self-deprecating. Look: a bright shared kitchen, one presenter, simple captions.
Script: "When I moved in, I put a pizza box in the paper bin. Turns out greasy cardboard goes with food waste. Glass goes in the blue bin by the gate, and batteries go to the front desk. Three rules, and you're set."
```

**HeyGen Video 1: lens, hands, light and sound named, with logos and music ruled out.**

```text
Locked-off 50mm medium shot in a small shoe repair shop. A man in his sixties with grey stubble and a worn denim apron holds a brown leather boot on the bench, his left hand around the heel while his right presses a new sole into place. Soft window light from the left, muted colours, visible skin texture, no retouching. He looks up and says, "Good soles can be replaced. Good leather can't." Sounds: a quiet workshop and a tram passing outside. No music, no logos, no printed words.
```

[Official guide ↗](https://developers.heygen.com/docs/writing-effective-video-prompts) · [HeyGen ↗](https://www.heygen.com)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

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

## Community cases (12)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/LudovicCreator/status/2127477867978137913"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2127477840488566784/pu/img/c1qf_qf2uIANtp_P?format=webp&amp;name=small" alt="Colleagues Clash Over a Layoff After Hours" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ludoviccreator-137913">Colleagues Clash Over a Layoff After Hours</a></b><br><sub>HeyGen 1.0 · @LudovicCreator · 🔖 3</sub><br>A 30-second handheld drama in a dark open-plan office, where a woman confronts the coworker who sat on news of her layoff for two weeks as he packs up. Made with HeyGen Video 1, with the full second-by-second script posted in the first reply.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=alfariesh-214148">A Dying Mother Records a Year of Videos</a></b><br><sub>HeyGen 1.0 · @alfariesh · 🔖 1</sub><br>An animated short about a mother with about a year to live who films daily messages for her son, while an AI withholds the final recording until he stops pushing for it. HeyGen Video 1.0 shots were generated via Claude Code, and the camera screen, recordings app and color grade were coded in HyperFrames.</td><td width="33%" valign="top"><a href="https://x.com/Just_sharon7/status/2125204755647467634"><img src="https://pbs.twimg.com/amplify_video_thumb/2125204153018327040/img/VsF-FoHDvX4EXkAN?format=webp&amp;name=small" alt="A forgotten birthday, rescued by a house cat" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=just_sharon7-467634">A forgotten birthday, rescued by a house cat</a></b><br><sub>HeyGen 1.0 · @Just_sharon7 · 🔖 206</sub><br>Sophia heads out on a birthday nobody seems to remember, while her white cat Luna stages a floury surprise at home. The creator entered the 40-second cartoon in HeyGen&#x27;s contest, generated with the HeyGen Video 1.0 model.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/JJEnglert/status/2113700991455617399"><img src="https://pbs.twimg.com/amplify_video_thumb/2113700120889880576/img/PV9amRgW2yaSAII1?format=webp&amp;name=small" alt="Family evening with an always-connected AI assistant" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jjenglert-617399">Family evening with an always-connected AI assistant</a></b><br><sub>HeyGen 1.0 · @JJEnglert · 🔖 21</sub><br>A man laughs behind the wheel, a child in red and a woman carrying a toddler arrive at the front door, and the family sits down to dinner, with voices and sound design throughout. The creator reran one script and storyboard through HeyGen Video 1 after a poor first pass with another model.</td><td width="33%" valign="top"><a href="https://x.com/umesh_ai/status/2128018914932339162"><img src="https://pbs.twimg.com/amplify_video_thumb/2128017692481523712/img/XOAYMdguZFCEWNQK?format=webp&amp;name=small" alt="A Hungry Fluffball Swallows the Forest&#x27;s Glow" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=umesh_ai-339162">A Hungry Fluffball Swallows the Forest&#x27;s Glow</a></b><br><sub>HeyGen 1.0 · @umesh_ai · 🔖 6</sub><br>A bright 3D-animated tale in which a round white creature mistakes a glowing fruit for a snack, puts out the forest&#x27;s light and needs a crew of animal friends to set things right. Codex drove HeyGen Video 1.0 through MCP to make it.</td><td width="33%" valign="top"><a href="https://x.com/FutureVibesAi/status/2128480110798049629"><img src="https://pbs.twimg.com/amplify_video_thumb/2128479989322670081/img/f0VUjeiUD7H-5jbq?format=webp&amp;name=small" alt="Overworked mother reads her daughter&#x27;s Santa letter" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=futurevibesai-049629">Overworked mother reads her daughter&#x27;s Santa letter</a></b><br><sub>HeyGen 1.0 · @FutureVibesAi · 🔖 4</sub><br>A mother takes extra shifts for a teddy bear, comes home empty-handed and then reads her little girl&#x27;s letter asking Santa for a day when Mom is free. The creator animated the story with HeyGen for its video contest.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=cinemadrien-380826">Torchlit Forest Uprising in 1829 France</a></b><br><sub>HeyGen 1.0 · @Cinemadrien · 🔖 1</sub><br>A misty period short about a woman who joins an uprising to win back her community&#x27;s woodland, told with torchlit ranks, fog and subtitled lines. It draws on the War of the Demoiselles and was generated through MCP by HeyGen Video 1.0.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/seiiiiiiiiiiru/status/1920315902983028845"><img src="https://pbs.twimg.com/amplify_video_thumb/1920315156036268032/img/RYEE4I9rr6m-Y13b?format=webp&amp;name=small" alt="Cartoon host voices a NotebookLM podcast" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=seiiiiiiiiiiru-028845">Cartoon host voices a NotebookLM podcast</a></b><br><sub>HeyGen Avatar IV · @seiiiiiiiiiiru · 🔖 41</sub><br>A green-haired cartoon man in red-and-blue glasses speaks Japanese beside a card naming the tools. The creator made the character and lip-sync with HeyGen&#x27;s own features, using the Avatar IV model and podcast audio from NotebookLM.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=jodessiah-573851">Masked Cat Hero Musical in a Neon City</a></b><br><sub>HeyGen 1.0 · @jodessiah · ♥ 8</sub><br>A teaser for an original animated musical: an antagonist&#x27;s rap number, a slow song from a caged cat high above and a masked white kitten keeping watch on the rooftops. All footage comes from HeyGen Video 1.0, driven by Claude Code over MCP alongside ElevenLabs, and the creator wrote the songs.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Imheyhomees/status/2126793203592450071"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2126793135258845184/pu/img/Mj6Jf3Ff5kGe2w_w?format=webp&amp;name=small" alt="Same line, new genre on every clap" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imheyhomees-450071">Same line, new genre on every clap</a></b><br><sub>HeyGen 1.0 · @Imheyhomees · ♥ 2</sub><br>The same older man keeps asking for a pint of milk as the film jumps from a grand opera stage to gothic horror to a bare casting room, changing costume along the way. Claude Code drove HeyGen Video 1.0 via MCP, with captions built in HyperFrames.</td><td width="33%" valign="top"><a href="https://x.com/Imheyhomees/status/2127092185535311921"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2127092092316852224/pu/img/RGY1RINoyjLiGbpE?format=webp&amp;name=small" alt="Narrator turns a milk run into an epic" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=imheyhomees-311921">Narrator turns a milk run into an epic</a></b><br><sub>HeyGen 1.0 · @Imheyhomees · 🔖 1</sub><br>An old man in a yellow cardigan just wants milk, but an insistent narrator has him face a dragon over a lake of fire before the milk finally reaches his tea. Claude Code drove HeyGen Video 1.0 over MCP, and HyperFrames did the kinetic type.</td><td width="33%" valign="top"><a href="https://x.com/CaptainHaHaa/status/2125873801116446815"><img src="https://pbs.twimg.com/amplify_video_thumb/2125872847356588032/img/Dvv6Wcz13iIoRopm?format=webp&amp;name=small" alt="Retro commercial sells tomorrow&#x27;s leftovers today" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=captainhahaa-446815">Retro commercial sells tomorrow&#x27;s leftovers today</a></b><br><sub>HeyGen 1.0 · @CaptainHaHaa · 🔖 19</sub><br>A 1960s-style hostess shows off a boxed gadget, a chrome oven opens on a roast and plates go round a green kitchen. The creator entered this mock commercial, generated by HeyGen Video 1, in a contest run with MiniMax.</td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
