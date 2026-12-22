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

<sub>Last updated 2026-12-22.</sub>
