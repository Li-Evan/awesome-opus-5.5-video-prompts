# OmniHuman

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/omnihuman.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=omnihuman)

> Turns one image and an audio track into a video of the subject talking or singing, with actions and camera moves you can describe. Sold as a BytePlus API.

| | |
|---|---|
| **Latest** | 2.0 |
| **Released** | 2026-10-15 |
| **Status** | Available |
| **By** | ByteDance (BytePlus) |
| **Where to use** | BytePlus API |
| **Pricing** | $0.07 per second |
| **Clip length** | 4-300 s (follows the audio) |
| **Resolution** | 720p |
| **Sound** | Your audio drives it |
| **Inputs** | Image to video, Multiple references |

Output is watermarked by default. Prompts can be Chinese, English, Japanese, Korean, Mexican Spanish or Indonesian.

## How to prompt OmniHuman

**Formula**

```text
[Camera movement]. The [subject] looks [emotion] and is [talking / singing].
First [action], then [action].
[Background or other characters, only if they change].
The camera ends on [framing].
```

**Do**

- Describe only what changes; the image already shows the rest.
- Order actions with 'first' and 'then'.
- Say whether the subject is talking or singing.
- Say where the camera ends up.

**Avoid**

- Don't write negatives such as 'don't move'.
- Don't give actions that contradict each other or the image.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Camera, mood, speaking state, ordered actions and end framing.**

```text
Slow push-in. The baker looks proud and is talking to the camera. First she holds up the loaf, then she taps the crust with two fingers and smiles. The camera ends on a close-up of her face and the bread.
```

**Chinese works too, including for a pet photo with a song.**

```text
镜头缓缓向右横移。小橘猫一脸得意，正在唱歌。先跟着节奏点头，然后抬起一只爪子打拍子。镜头最后停在它的特写上。
```

[Official guide ↗](https://bytedance.larkoffice.com/docx/FdZldIXpdo3a3bxLdYicneYWnOg) · [OmniHuman ↗](https://www.byteplus.com/en/product/omnihuman)

## Community cases (2)

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=wiPtPv3jK8s"><img src="https://i.ytimg.com/vi/wiPtPv3jK8s/maxresdefault.jpg" alt="Cartoon avatar auditions for five parts in 38 seconds" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-wiptpv3jk8s">Cartoon avatar auditions for five parts in 38 seconds</a></b><br><sub>OmniHuman 2.0 · @aim-to-pace.ai(EN)</sub><br>A comic self-avatar tries out as news anchor, nature narrator, trailer voice, tragic actor and opera singer while someone off-screen keeps calling the next one. OmniHuman 2.0 drove it from one still and a cloned-voice track, with no keyframes or motion capture.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/hq4ai/status/1893121455535329684"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1893121116476166144/pu/img/im7YWq3E3ZKF3MlP?format=webp&amp;name=small" alt="Singing avatars at piano and guitar, lip-synced in profile" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hq4ai-329684">Singing avatars at piano and guitar, lip-synced in profile</a></b><br><sub>OmniHuman 1 · @hq4ai · 🔖 1.1k</sub><br>A sample music video from an invite-only OmniHuman-1 beta, with several different young women singing at a piano, side-on, over guitars and as a duet. The creator says about half of pure side-view stills were not recognised, but those that passed lip-synced well and arms moved with the instruments.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
