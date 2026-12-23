# SkyReels

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/skyreels.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=skyreels)

> Makes 3-15 s videos from text, images or tagged references, with optional sound, and can extend or edit footage. V4 is hosted only; the open weights stop at V3.

| | |
|---|---|
| **Latest** | V4 |
| **Released** | 2026-03-27 |
| **Status** | Available |
| **By** | Skywork AI (Kunlun Tech) |
| **Where to use** | skyreels.ai and its API; V3 weights on Hugging Face |
| **Pricing** | $0.08-0.35 per second; $0.15-0.63 with video input |
| **Clip length** | 3-15 s |
| **Resolution** | 480p, 720p or 1080p |
| **Sound** | Optional and off by default; none with a video reference |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

The open V3 release covers video from 1-4 reference images, video extension and talking avatars.

## How to prompt SkyReels

**Formula**

```text
The [person] in @image1 [action] in [place from @image2].
Camera: [shot size and movement]. Look: [light, style].
Sound (switch it on): [ambience, effects].
```

**Do**

- Refer to references by @ tag and say what each one contributes.
- Switch sound on; it is off by default.
- Turn off prompt_optimizer to stop your prompt being expanded.
- For exact timing, attach keyframe images with the second each should appear.
- To copy motion, say which video to imitate and which image gives the person and background.
- With the open V3 shot-switching extension, start with a tag such as [ZOOM_IN_CUT].

**Avoid**

- Expecting sound when you pass a reference video.
- More than one reference video, or one longer than 15 s.
- Chinese prompts over 1,000 characters on the website; they are refused.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Every tag is used and has one job; switch sound on.**

```text
The woman in @image1 walks through the night market in @image2, stops at a stall and picks up the paper fan from @image3. Handheld medium shot that follows her, warm lantern light. Sounds of chatter and sizzling food.
```

[SkyReels ↗](https://www.skyreels.ai/)

## Community cases (1)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=FaKpfEHijOY"><img src="https://i.ytimg.com/vi/FaKpfEHijOY/maxresdefault.jpg" alt="Strange creatures caught in shafts of light" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-fakpfehijoy">Strange creatures caught in shafts of light</a></b><br><sub>SkyReels · @Mauricio Tonon</sub><br>A quiet series of odd animals, among them a blue-winged dragon, a glowing-eyed lemur and a luminous jellyfish, each alone against near-black. Google Imagen stills were animated with SkyReels, and the creator says no shot was rerun.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
