# Hedra

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/hedra.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=hedra)

> Hedra's current avatar model: give it a start image, an audio track and a short prompt, and the person in the picture talks or sings to that audio. It also handles several speakers, with one audio file each.

| | |
|---|---|
| **Latest** | Avatar |
| **Released** | 2026-02-13 |
| **Status** | Available |
| **By** | Hedra |
| **Where to use** | Hedra developer API (model ID hedra-avatar) |
| **Pricing** | Per second: $0.025 at 540p, $0.05 at 720p, $0.0625 at 1080p |
| **Clip length** | Follows the audio, up to 10 minutes |
| **Resolution** | 540p, 720p or 1080p; 1:1, 4:3, 3:4, 16:9, 9:16, 9:21 or 21:9 |
| **Sound** | You supply it (required); up to 4 files, one per speaker |
| **Inputs** | Image to video, Multiple references |

Hedra announced the Avatar API on 13 February 2026, with a 5-minute limit that is now 10. Character-3 (March 2025) is marked deprecated in favour of Avatar. The company now sells inference and post-training: its avatar docs were removed in December 2026 and the model pages are retired, though the API catalog still lists Avatar.

## How to prompt Hedra

**Formula**

```text
[Who in the picture] is [talking / singing] to [the camera or another person], looking [mood].
[Expression and small gestures, or what should stay still].
[Framing]; background as in the photo.
```

**Do**

- Start from a sharp, evenly lit, front-facing picture with the mouth and eyes uncovered.
- Record clean, evenly paced speech or singing; noise and clipping hurt the lip-sync.
- The audio sets the length. Set duration_ms only if you want it trimmed or padded with silence.
- Spend the prompt on performance: who speaks, tone, gestures, and anything that must not move.
- With several people in frame, mark the speaker with bounding_box_target; for a dialogue send one audio and one point per person, in matching order.
- Test a short piece of the audio before rendering a long take.

**Avoid**

- Cuts or scene changes within one clip; it is one continuous shot from your picture.
- Faces at extreme angles, heavy shadows or strong filters in the start image.
- Complex cinematic scenes; it is built for people talking or singing on camera.

[Official guide ↗](https://github.com/hedra-labs/docs/blob/5c87e65f5ea58aca2ad70231ef0598d96a71736f/pages/app/content-creation/create-avatar-video.mdx) · [Hedra ↗](https://www.hedra.com)

## Community cases (8)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=fcHphMPnUyk"><img src="https://i.ytimg.com/vi/fcHphMPnUyk/hqdefault.jpg" alt="3D Cartoon Ad for a Can-Collector App" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-fchphmpnuyk">3D Cartoon Ad for a Can-Collector App</a></b><br><sub>Hedra Character-3 · @TADApix Ai Studio</sub><br>An old explorer perched on a can in the outback pitches CanGuru, a made-up app for can collectors, with phone screens, a can swap stall and a carnival tent. The creator says ChatGPT 4o drew the characters and backgrounds, Hedra AI Studio animated them and Kling added a few inserts; the AI work and editing took about three and a half hours, and a motion designer animated the app screens separately.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=lLO-SnShB_w"><img src="https://i.ytimg.com/vi/lLO-SnShB_w/maxresdefault.jpg" alt="Black-and-White Interrogation Thriller About a Disappearance" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-llo-snshb_w">Black-and-White Interrogation Thriller About a Disappearance</a></b><br><sub>Hedra · @Pasha Kontur</sub><br>A man questions a young woman across a lamp-lit table in a vertical black-and-white noir, broken up by memories of a forest, a burning house and episode title cards. The creator credits Midjourney for characters and locations, Sora and Runway for footage and motion, ElevenLabs for voices and sound, and Hedra Character for the talking shots.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/CoffeeVectors/status/1898184797450596523"><img src="https://pbs.twimg.com/amplify_video_thumb/1898184725807706112/img/TK5VWPiCrRlF3Y_F?format=webp&amp;name=small" alt="Bearded tavern adventurer invites viewers to his stream" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=coffeevectors-596523">Bearded tavern adventurer invites viewers to his stream</a></b><br><sub>Hedra Character-3 · @CoffeeVectors · 🔖 12</sub><br>A bald, white-bearded adventurer holds a mug of ale over a hot meal and chats to camera with lively gestures. Hedra Character-3 animated him from an image plus audio; zooms, music, captions and the joining of two clips were done in editing.</td><td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=pabloprompt-959058">Silver-haired man gestures with a cigar as he talks</a></b><br><sub>Hedra Character-3 · @pabloprompt · 🔖 1</sub><br>A man in a dark suit talks in a wood-paneled library, gesturing with a cigar. The creator shows it as an English example of Hedra Character-3 and posted a Spanish one too.</td><td width="33%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=ZAoaVShH7PE"><img src="https://i.ytimg.com/vi/ZAoaVShH7PE/maxresdefault.jpg" alt="The Tale of the Heike Goes Heavy Metal" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-zaoavshh7pe">The Tale of the Heike Goes Heavy Metal</a></b><br><sub>Hedra · @AI歌絵巻</sub><br>A long-haired singer belts the opening lines of the Tale of the Heike on a blue-lit stage, cut with drum and guitar close-ups, mounted samurai, a monk under the moon and a warrior on a ship. The creator says the images came from Midjourney and PicLumen, the video from Hedra and Hailuo AI, and the music from TopMediai.</td><td width="33%" valign="top"><a href="https://x.com/TomLikesRobots/status/1898009257598980587"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1898008013157371904/pu/img/0kLwnMCOEgc5y_ey?format=webp&amp;name=small" alt="Midjourney portrait lip-syncs a Suno song" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tomlikesrobots-980587">Midjourney portrait lip-syncs a Suno song</a></b><br><sub>Hedra Character-3 · @TomLikesRobots · 🔖 557</sub><br>A woman in a white top sings in a blue-lit hall, her face moving with the track. On a first attempt with Hedra Character-3, the creator supplied just a Midjourney image and a Suno song.</td><td width="33%" valign="top"><a href="https://x.com/CoffeeVectors/status/1898564461402673302"><img src="https://pbs.twimg.com/amplify_video_thumb/1898564344868188160/img/RofUW03XT_qKSEq9?format=webp&amp;name=small" alt="Guitar singer performs across close and wide shots" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=coffeevectors-673302">Guitar singer performs across close and wide shots</a></b><br><sub>Hedra Character-3 · @CoffeeVectors · 🔖 104</sub><br>A blonde singer strums an acoustic guitar under blue and pink light, intercut with close-ups. Hedra Character-3 performed it from Magnific stills and a Suno track; zooms, grading and grain were added afterwards.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=kudoaistudio-108340">Jazz singer performs under moving stage lights</a></b><br><sub>Hedra Character-3 · @KUDOAISTUDIO · 🔖 21</sub><br>A jazz singer in pearls sings into a vintage chrome microphone as the framing and spotlight shift. Made with Hedra Character-3 with music from Udio, it is a clip from a work still unfinished.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
