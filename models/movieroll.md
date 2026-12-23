# MovieRoll

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/movieroll.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=movieroll)

> Tencent Hunyuan's open model for long video. It makes clips up to a minute at 480p from text or an image, and a list of prompts can walk a scene through several events.

| | |
|---|---|
| **Latest** | Base / Distilled |
| **Released** | 2026-11-16 |
| **Status** | Available |
| **By** | Tencent Hunyuan |
| **Where to use** | Code on GitHub, weights on Hugging Face |
| **Pricing** | Free weights; self-host |
| **Clip length** | Up to 1 min |
| **Resolution** | 480p (864×480), 24 fps |
| **Sound** | — |
| **Inputs** | Text only, Image to video |

The license does not apply in the EU, UK or South Korea. MovieRoll-Distilled can make one-minute videos on consumer GPUs with 8 GB or more.

## How to prompt MovieRoll

**Formula**

```text
[Who and where]. [Subject's look]. Initially [action]; then [action]; meanwhile [ongoing motion]. [Background]. The camera tracks [subject], continuously keeping [subject] centered. [Shot size, angle, lighting]. Cinematic photography realistic style.
```

**Do**

- Write one long paragraph: 150–300 English words or 150–350 Chinese characters.
- Use a static or tracking camera that keeps the subject centered.
- Describe motion that can keep going, at a natural pace.
- Across events, keep one setting and describe people and objects again in full.

**Avoid**

- Ending words like "finally" or "in the end".
- Pans, zooms, orbits and other camera moves besides tracking.
- Stacked speed words like "rapidly, frantically".

[Official guide ↗](https://github.com/Tencent-Hunyuan/MovieRoll/tree/main/agent/streaming-video-prompt-rewrite) · [MovieRoll ↗](https://tencent-hunyuan.github.io/MovieRoll/)

## Community cases (1)

### 🚀 Product Launches and Ads

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=linbin46984-589142">MovieRoll Shows Minute-Long Continuous Video</a></b><br><sub>MovieRoll Base / Distilled · @LinBin46984 · 🔖 12</sub><br>A woman on a studio set performs six actions across one continuous minute and ends by raising a MovieRoll sign, followed by method diagrams, grids of Base and Distilled clips and side-by-side tests against other long-video methods. Co-author Bin Lin posted the reel with the Peking University and Tencent Hunyuan release, and most footage is sped up 2.5x to 4x.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
