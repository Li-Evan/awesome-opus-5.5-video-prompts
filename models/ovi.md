# Ovi

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/ovi.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=ovi)

> Character.AI's open model that generates video and sound in one go from text or a first frame: lip-synced dialogue, sound effects and music, up to 10 seconds.

| | |
|---|---|
| **Latest** | 1.1 |
| **Released** | 2025-11-10 |
| **Status** | Available |
| **By** | Character.AI |
| **Where to use** | GitHub code and Hugging Face weights; ComfyUI via WanVideoWrapper; the team also links runs on WaveSpeed and a Hugging Face Space |
| **Pricing** | Free weights (Apache 2.0) |
| **Clip length** | 10 s; 5 s models also available |
| **Resolution** | 960×960-level, 24 fps; 9:16, 16:9, 1:1 and more |
| **Sound** | Lip-synced speech, sound effects, music |
| **Inputs** | Text only, Image to video |

Not released yet: copying a voice from a sample, a faster distilled model and training scripts. Needs at least 32 GB of GPU memory with CPU offload on (about 80 GB without), or 24 GB with 8-bit weights at slightly lower quality. The model card lists English only. The download script also takes two audio decoder files from MMAudio's Hugging Face repo, labelled CC BY-NC 4.0 (non-commercial), so check before commercial use.

## How to prompt Ovi

**Formula**

```text
[Who we see: looks, clothes, place, light, framing]. [What happens, in order].
The [person] says, <S>[line]<E>. [Reaction or next action], then says <S>[next line]<E>.
Audio: [voice: gender, age, accent, pitch, emotion, pace]; [effects, ambience, music].
```

**Do**

- Put only the words to be spoken between &lt;S> and &lt;E>, at the point in the action where they are said.
- End with 'Audio:' and describe the voice (gender, age, accent, pitch, emotion, speed), or the effects and music if nobody speaks.
- Write one paragraph in time order; the official 10-second examples run about 100–180 words.
- Write the description in English. The model card lists only English, though the maker's demos also include some Spanish, German and Korean lines, so test other languages before relying on them.
- For a conversation, tell people apart by their looks and say who speaks each line.
- It does best with people; try a few seeds, since results vary.

**Avoid**

- Relying on tiny objects or intricate textures.
- Asking for cuts or a story across several scenes.
- Crowding the clip with talk; official 10-second examples use about 50 spoken words at most.
- Counting on hi-fi music; the audio is 16 kHz.

[Official guide ↗](https://github.com/character-ai/Ovi) · [Ovi ↗](https://aaxwaz.github.io/Ovi/)

## Community cases (1)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=alexgnewmedia-864927">Tense two-shot at a foggy military camp</a></b><br><sub>Ovi 1.0 · @alexgnewmedia · 🔖 2</sub><br>A woman in a white sleeveless top and a man in a dark coat hold a tense exchange under floodlights in thick fog while soldiers move among vehicles behind them. It is one of the creator&#x27;s early Ovi tests, with dialogue and sound generated together with the picture.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
