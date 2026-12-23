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

## Community cases (4)

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=xirissy-517343">Ramen stall standoff recast with animals</a></b><br><sub>Viggle Remake · @xIrissy · 🔖 59</sub><br>A rainy night standoff at a ramen stall wipes between the original and a remake where a white owl cooks, a red panda courier waits and a grizzly in a flat cap comes for the briefcase. The creator says Viggle Remake took the 30-second, five-shot clip, three character sheets and one prompt, keeping the rain, cuts and voices.</td><td width="33%" valign="top"><a href="https://x.com/ViggleAI/status/2118813812082032951"><img src="https://pbs.twimg.com/amplify_video_thumb/2118813349169238016/img/rwNFf16BScZDpNtX?format=webp&amp;name=small" alt="Board rides restyled mid-motion" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=viggleai-032951">Board rides restyled mid-motion</a></b><br><sub>Viggle Remake · @ViggleAI · 🔖 18</sub><br>Skateboard, surf and snowboard shots wipe into comic-book art, knitted plush, an astronaut riding a board across the moon, pixel art, low-poly and a snowman rider. Viggle&#x27;s reel carries a Viggle Remake watermark and ends on a card about restyling anything with it.</td><td width="33%" valign="top"><a href="https://x.com/GesoraMeshack/status/2118768862611313073"><img src="https://pbs.twimg.com/amplify_video_thumb/2118768833272164352/img/47hVbNFyjkhAFmFw?format=webp&amp;name=small" alt="One desk shot, three new evenings" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=gesorameshack-313073">One desk shot, three new evenings</a></b><br><sub>Viggle Remake · @GesoraMeshack · 🔖 12</sub><br>A man writing at a desk by a night window turns into an astronaut, then gets an ocean full of fish outside, then becomes a soft handmade miniature. All three start from the same AI-generated clip, each edited in Viggle Remake with a reference image and a prompt saying what to keep.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/hasamaru_studio/status/2120107893462827435"><img src="https://pbs.twimg.com/amplify_video_thumb/2120107862424989696/img/D0VwUUHsc0ZuNVA5?format=webp&amp;name=small" alt="Wanted poster chase recast as animals" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hasamaru_studio-827435">Wanted poster chase recast as animals</a></b><br><sub>Viggle Remake · @hasamaru_studio · ♥ 14</sub><br>In a misty old town, a German shepherd constable holds a wanted poster up to a tabby cat, then gives chase past fox and badger townsfolk, though some distant bystanders stay human. The creator says this is their own earlier short, all human originally, recast with Viggle&#x27;s Remake agent, with the poster portrait redrawn as a cat too.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
