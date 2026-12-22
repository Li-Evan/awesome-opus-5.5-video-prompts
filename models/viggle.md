# Viggle Remake

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/viggle.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=viggle)

> An open add-on for MiniMax H3 that reworks existing video: recast people, swap outfits, add or remove objects, change weather or style, keeping motion, camera and sound.

| | |
|---|---|
| **Latest** | Remake |
| **Released** | 2026-10 |
| **Status** | Available |
| **By** | Viggle |
| **Where to use** | Open LoRA on Hugging Face; Viggle app |
| **Pricing** | Free weights; needs the H3 base and a GPU |
| **Clip length** | About 12 s per render; longer videos split |
| **Resolution** | 480p short edge; up to 1280×736 |
| **Sound** | Keeps the source soundtrack |
| **Inputs** | Video editing, Multiple references |

Uses the MiniMax H3 community license, which excludes the US, EU, UK and South Korea without MiniMax's approval. Base files are about 144 GB; GPUs from 12 GB (ComfyUI int8/GGUF) to 80 GB.

## How to prompt Viggle Remake

**Formula**

```text
subject_definitions: <Subject 1> is [detailed look].
summary: [what the new video shows].
retention_analysis: [what changes; what stays].
detailed_description: [Shot 1] [action, timed to the source].
overall_soundscape: [sound].
non_diegetic_music: [music].
```

**Do**

- Describe the finished video, not the edit: "a pineapple mascot tosses the dough".
- State what changes in retention_analysis; it is followed literally.
- Describe each subject well enough to rule out similar ones in frame.
- One painted frame per shot is usually enough; pin frames when the clip has cuts.

**Avoid**

- Free-form prompts; only the six-section format has been tested.
- Using it on people who have not agreed to it.
- A non-humanoid character in one long take; it is a known failure.

[Official guide ↗](https://huggingface.co/Viggle/Viggle-Remake/blob/main/PROMPTING.md) · [Viggle Remake ↗](https://huggingface.co/Viggle/Viggle-Remake)

<sub>Last updated 2026-12-22.</sub>
