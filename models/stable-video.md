# Stable Video

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/stable-video.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=stable-video)

> Stability AI's open video models work from pictures, not text: SV4D 2.0 renders new views of a moving object, and SVD animates a still image.

| | |
|---|---|
| **Latest** | SV4D 2.0 |
| **Released** | 2025-05-20 |
| **Status** | Available |
| **By** | Stability AI |
| **Where to use** | Open weights (Community License); no hosted video API |
| **Pricing** | Free under $1M yearly revenue |
| **Clip length** | SV4D: 12-frame clip in; SVD-XT: 25 frames |
| **Resolution** | 576x576 (SV4D), 1024x576 (SVD) |
| **Sound** | None |
| **Inputs** | Image to video, Video editing |

Stability's hosted API docs now list only audio models, so the video models are self-host only.

## How to prompt Stable Video

**Formula**

```text
Input: [clip of one moving object, white or removed background]
python scripts/sampling/simple_video_sample_4d2.py --input_path [clip.mp4] --remove_bg=True --elevations_deg [angle]
```

**Do**

- Use one moving object, ideally on a white background.
- For plain backgrounds, --remove_bg=True is enough; for busy ones, cut the object out first with SAM2 or Clipdrop.
- Low on memory: add --encoding_t=1 --decoding_t=1 or --img_size=512.
- In SVD, raise motion_bucket_id (default 127) for more motion.
- In SVD, more noise_aug_strength adds motion but drifts from the input.

**Avoid**

- Don't try to steer it with a text description; it takes no text.
- Don't feed SV4D clips with several objects or busy scenes.

### Syntax examples

Written for this list to show the syntax; results will vary.

**A clip of one wind-up toy, rendered from new angles with the view raised 10 degrees.**

```text
python scripts/sampling/simple_video_sample_4d2.py --input_path wind_up_toy.mp4 --remove_bg=True --elevations_deg 10.0
```

[Stable Video ↗](https://stability.ai/news/stable-video-4d-20-new-upgrades-for-high-fidelity-novel-views-and-4d-generation-from-a-single-video)

<sub>Last updated 2026-12-22.</sub>
