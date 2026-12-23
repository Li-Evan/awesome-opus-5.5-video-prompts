# SenseNova-Realita

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/sensenova-realita.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=sensenova-realita)

> SenseTime's real-time digital human model. From one reference image it streams a talking character driven by text, audio or a reference voice, with actions you can change mid-stream.

| | |
|---|---|
| **Latest** | 1.0 |
| **Released** | 2026-12 |
| **Status** | Available |
| **By** | SenseTime |
| **Where to use** | Open code and weights (GitHub, Hugging Face) |
| **Pricing** | Free weights; self-host |
| **Clip length** | Continuous; up to 24 h |
| **Resolution** | 768p or 544p, 24 fps |
| **Sound** | Speech with lip sync |
| **Inputs** | Image to video, Multiple references |

Code is Apache 2.0; weights use the MiniMax H3 community license (US, EU, UK and South Korea need MiniMax's approval). LightX2V's tests reach real time on four (544p) or eight (768p) RTX 5090s; with FP8 presets the two audio-input modes also run on one.

## How to prompt SenseNova-Realita

**Formula**

```text
global_text: <Subject 1> is [identity, clothes, framing, lighting, background].
motion_text: [Shot 1] Static Shot. <Subject 1>, [same look]. [One action] and holds it. [Stays silent / says a line], facing the camera.
```

**Do**

- Put identity, look, framing, lighting and background in global_text, with no actions there.
- In each motion prompt, change only the action and lines; keep the rest the same.
- Big, clear two-arm upper-body poses work most reliably.
- Switch every 17 frames for quick poses; use about 3.5 s segments for talking gestures.

**Avoid**

- Object phrases like "as if holding a sword"; the model often draws the sword.
- Framing or loose sleeves that hide the hands and elbows.

[Official guide ↗](https://github.com/OpenSenseNova/SenseNova-Realita/blob/main/docs/prompt_switching.md) · [SenseNova-Realita ↗](https://www.sensenova.ai/realita)

## Community cases (4)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=sensetime_ai-065633">Late-night AI companion throws a birthday</a></b><br><sub>SenseNova-Realita 1.0 · @SenseTime_AI · 🔖 88</sub><br>A man on his couch chats with an AI livestream host on his phone, joins her on a voice call, says it is his birthday and she comes back with a candle-lit cake. SenseTime posted this story film to open-source SenseNova-Realita, a streaming audio-video model it says you can direct while it generates.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/kiAI_stable/status/2132311112205152542"><img src="https://pbs.twimg.com/amplify_video_thumb/2132310914594742272/img/vs2xhgZkkYORgQ6j?format=webp&amp;name=small" alt="One illustration becomes a talking snow fairy" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kiai_stable-152542">One illustration becomes a talking snow fairy</a></b><br><sub>SenseNova-Realita 1.0 · @kiAI_stable · 🔖 3</sub><br>An anime snow fairy made from a single illustration, shown in the corner, talks and gestures for 23 seconds. The creator says they gave SenseNova-Realita the picture and a Japanese TTS voice and directed motions in 0.7-second steps, rendering in about 2.5 minutes on one cloud RTX PRO 6000.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=sensetime_ai-644838">Virtual performer changes moves on live commands</a></b><br><sub>SenseNova-Realita · @SenseTime_AI · ♥ 1</sub><br>A digital dancer in a white top and pink shorts shifts poses as new instructions appear above her. SenseTime uses it to show SenseNova-Realita changing motion in under a second.</td><td width="33%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/SenseTime_AI/status/2131413948889174334"><img src="https://pbs.twimg.com/amplify_video_thumb/2131413543455162368/img/MFyX4gGQVV4C59-x?format=webp&amp;name=small" alt="Cartoon tutor coaches polite café English" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=sensetime_ai-174334">Cartoon tutor coaches polite café English</a></b><br><sub>SenseNova-Realita 1.0 · @SenseTime_AI · ♥ 1</sub><br>A 3D cartoon teacher called Luna walks through ordering at a café while a side panel shows multiple-choice questions and progress. SenseTime says this SenseNova-Realita tutor switches between explaining and listening, responding to clicks and speech in real time.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
