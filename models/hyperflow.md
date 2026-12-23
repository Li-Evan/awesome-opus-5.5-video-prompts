# HyperFlow H3

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/hyperflow.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=hyperflow)

> Video Rebirth's 4–8 step speed-up of MiniMax H3 with INT8 and GGUF weights. It makes 5–15 s clips with stereo sound from text, frames or up to 12 references.

| | |
|---|---|
| **Latest** | Flash |
| **Released** | 2026-11 |
| **Status** | Available |
| **By** | Video Rebirth |
| **Where to use** | Open weights on Hugging Face; ComfyUI |
| **Pricing** | Free weights; self-host |
| **Clip length** | 5.2–15 s |
| **Resolution** | 1344×768 by default, 24 fps |
| **Sound** | 32 kHz stereo |
| **Inputs** | Text only, Image to video, Multiple references |

Uses the MiniMax H3 license: the EU, UK, South Korea and US need MiniMax's approval, and products must show "MiniMax H3". Runs on 24 GB GPUs; not an official MiniMax product.

## How to prompt HyperFlow H3

**Formula**

```text
[Subject] [action] in [setting]. Camera: [movement]. Sound: [dialogue, effects, ambience].
```

**Do**

- Put subject, action, setting, camera and sound in one prompt.
- Name references in order: <Picture 1>, <Video 1>, &lt;Audio 1>.
- Use 4 steps for speed, 6 (default) for balance, 8 for quality.

**Avoid**

- Negative prompts; the model runs without CFG.
- Audio references without at least one image or video reference.

[Official guide ↗](https://huggingface.co/VideoRebirthAI/hyperflow-h3-flash#prompts) · [HyperFlow H3 ↗](https://huggingface.co/VideoRebirthAI/hyperflow-h3-flash)

## Community cases (1)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/comfyui/comments/1y0antl/hyperflow_h3_flash_faster_generation_with_6gb_of/"><img src="https://external-preview.redd.it/YWpzbXdpMnl2azJpMYhC5_PCcLYcls9kZMfjXATEdoxu-FNOPuPNytlnmOqG.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=17b2781d20b6e902fcbe226c8ac64f10ba2ec9f7" alt="Viking beach and harbour ride on 6GB VRAM" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=cgpixel23-1y0antl">Viking beach and harbour ride on 6GB VRAM</a></b><br><sub>HyperFlow H3 Flash · u/cgpixel23 · ♥ 215</sub><br>A test reel for the distilled HyperFlow H3 Flash, including one shot where pictures of a woman, a mint scooter and a seaside courtyard combine into a single ride, plus a Viking, a cyclist and a forest chase. The creator reports about 0.7 megapixels in roughly 20 minutes on a 6GB card at six steps.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
