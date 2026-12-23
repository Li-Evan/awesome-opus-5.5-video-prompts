# Model comparison

[← Back to the list](../README.md) · **English** · [简体中文](../zh-CN/guide/model-matrix.md)

Specs checked against model makers' pages. Prices and limits change often, so confirm before a big run.

## Video generation models

| Model | Latest | Released | Status | Where to use | Pricing | Clip length | Resolution | Sound | Inputs |
|---|---|---|---|---|---|---|---|---|---|
| [Kling](../models/kling.md) | 4.5 Preview | 2026-12-14 | Preview | Kling web, desktop, CLI and API; 4.5 on mobile coming soon | Credits; API $0.066/s for 480p drafts, $0.246/s at 1080p | 3-45 s (4.0: 3-30 s) | 480p draft, then 1080p; 4.0 up to 4K | Stereo dialogue, music, SFX | Text only, Image to video, Multiple references, Video editing |
| [Seedance](../models/seedance.md) | 2.6 | 2026-12-16 | Available | Jimeng, Doubao, Dreamina; Volcano Ark and BytePlus APIs | API about $0.25/s at 720p, $0.62 at 1080p, $1.01 at 4K; 2.6 Flash $0.102 at 720p | 4-30 s | 720p, 1080p, 4K | Dialogue (11 languages), music, SFX | Text only, Image to video, Multiple references, Video editing |
| [Muse Video](../models/muse-video.md) | 2 | 2026-12-16 | Available | Muse app, Meta AI, Instagram, Edits; Meta Model API | API $0.08/s (input video billed too); app free with limits | 4-30 s | 720p | Dialogue, music, SFX | Text only, Image to video, Multiple references, Video editing |
| [Gemini Omni](../models/gemini-omni.md) | 1.2 Flash | 2026-11-05 | Available | Gemini app, Flow, Google Vids; Gemini API (paid tier) | API $0.023/s (360p) to $0.209/s (4K); about $0.07/s at 720p | 3-15 s; extend to 30 s | 360p, 720p; upscaled 1080p and 4K | Dialogue, music, SFX | Text only, Image to video, Multiple references, Video editing |
| [Veo](../models/veo.md) | 3.1 | 2025-10-15 | Available | Google Cloud API; Veo 3.1 Lite in Flow | With audio at 720p: Lite $0.05/s, Fast $0.10, Standard $0.40 | 4, 6 or 8 s | 720p, 1080p, 4K (Lite: no 4K) | Dialogue, SFX, ambience | Text only, Image to video, Multiple references, Video editing |
| [Wan](../models/wan.md) | HappyWan | 2026-12-07 | Available | HappyWan site, Alibaba Cloud Model Studio; open Wan 2.2 | API $0.05 / $0.10 / $0.20 per s (480p/720p/1080p); Wan 2.2 free | 2-45 s; Wan 2.2 about 5 s | 480p-1080p, 4K on Prime; 2.2: 480p/720p | HappyWan: dialogue, music, SFX; 2.2 text/image modes silent | Text only, Image to video, Multiple references, Video editing |
| [Hailuo (MiniMax H3)](../models/hailuo.md) | H3 | 2026-07-31 | Available | Hailuo AI, MiniMax API; open weights (not licensed in US/EU/UK/KR) | API $0.08/s (768p), $0.13/s (2K); Lite from $0.025/s | 4-15 s | 768p, 2K | Native stereo; 11 dialogue languages | Text only, Image to video, Multiple references, Video editing |
| [PixVerse](../models/pixverse.md) | V7 | 2026-12-15 | Available | PixVerse web and mobile apps; PixVerse API | API $0.036/s (480p) to $0.267/s (2K); $0.071 at 720p | 3-60 s (60 s beta) | 480p, 720p, 1080p, 2K | Dialogue, music, SFX; multilingual | Text only, Image to video, Multiple references, Video editing |
| [Vidu](../models/vidu.md) | Q4 Preview | 2026-10-07 | Preview | vidu.com / vidu.cn and API | Q4 API $0.045/s (540p), $0.08 (720p/1080p), $0.32 (4K) | 3-16 s | 540p to 4K | Dialogue, SFX; up to 3 reference voices | Text only, Image to video, Multiple references, Video editing |
| [HappyHorse](../models/happyhorse.md) | 1.1 | 2026-06-16 | Available | Alibaba Cloud Model Studio API, or happyhorse.com | Beijing API: ¥0.45 / ¥0.9 / ¥1.2 per second (480p / 720p / 1080p) | 3-15 s | 480p, 720p or 1080p, 24 fps | Generated with the video | Text only, Image to video, Multiple references, Video editing |
| [Runway](../models/runway.md) | Gen-4.5, Aleph 2.0 | 2026-05-21 | Available | runway.com paid plans, or API (gen4.5, aleph2) | Plans from $12/month billed yearly; API $0.12/s (Gen-4.5), $0.28/s (Aleph 2.0) | 2-10 s; Aleph edits up to 30 s | 720p; Aleph up to 1080p | — | Text only, Image to video, Video editing |
| [Grok Imagine](../models/grok-imagine.md) | 1.5 / 1.5 Lite | 2026-06-16 | Available | grok.com/imagine, Grok apps, xAI API | API per second: 1.5 $0.08-0.25, Lite $0.02-0.14 | 1-15 s | 480p-1080p; references up to 720p | Lip-synced speech, effects, ambience; can be turned off | Text only, Image to video, Multiple references, Video editing |
| [FLUX Video](../models/flux-video.md) | 3.1 | 2026-12-09 | Available | Black Forest Labs API; weights not public | List $0.10-0.44/s; 50% off to 23 Dec, then 25% off to 6 Jan | 5-20 s, or auto | HD (1280x704) to 4K UHD, 24 fps | Always on, synced to the picture | Text only, Image to video, Multiple references, Video editing |
| [Luma Ray](../models/luma-ray.md) | Ray3.2 | 2026-06-09 | Available | lumalabs.ai and the Luma API | Plans $30-300/month in credits; 5 s at 720p costs 100 | 5 or 10 s; video editing up to 20 s | 360p-1080p, with HDR and EXR | None from text or images; editing keeps the source audio | Text only, Image to video, Video editing |
| [Pika](../models/pika.md) | H3 Flex | 2026-10-29 | Available | Pika app and API; open weights not licensed for US, EU, UK or South Korea | Plans from $10/month; 5 s at 768p costs 10 credits | 3-15 s (5-15 s with open weights) | 480p/768p native, upscaled up to 4K | Synced stereo; separate stems via API | Text only, Image to video, Multiple references, Video editing |
| [Midjourney Video](../models/midjourney-video.md) | V1 | 2025-06-18 | Available | midjourney.com and Discord, paid plans | $10-120/month; a 4-video SD job uses about 8 GPU-minutes | 5 s, extendable to 21 s | 480p; 720p on Standard plan and up | None documented | Image to video |
| [Higgsfield Cinema Studio](../models/higgsfield.md) | 4.0 | 2026-08-12 | Available | higgsfield.ai and API | Credit-based; 5 s at 1080p costs 80 credits | 4-30 s (DoP: 3 or 5 s) | 480p-1080p; API 480p or 720p | Generated with the video; can be turned off | Text only, Image to video, Multiple references, Video editing |
| [Adobe Firefly Video](../models/firefly.md) | Video Model | 2025-04-24 | Available | Firefly web app and Adobe tools | Plans from $9.99/month; 100 credits per second at 1080p | About 5 s | 540p, 720p or 1080p, 24 fps | — | Text only, Image to video, Multiple references |
| [BACH](../models/bach.md) | 1.0 Pro | 2026-10 | Available | bach.art and API | API $0.03 / $0.12 / $0.24 per s (480p/1080p/4K) | 5–16 s; 4–30 s from references | 480p, 1080p, 4K | Native, on by default | Text only, Image to video, Multiple references, Video editing |
| [Utopai X](../models/utopai.md) | X | 2026-09-30 | Available | Inside Utopai's PAI app | PAI plan $20/month; about $0.40 per s | Up to 15 s | 1080p | Yes, made with the video | Text only, Multiple references |
| [Agnes Video](../models/agnes.md) | 3.0 Preview | 2026-12 | Preview | Agnes API | API $0.08 per s (3.0); from $0.025 (2.5) | 3.0: up to 15 s; 2.5: 4–12 s | 3.0: 1080p; 2.5: 720p–2K | Generated with the video | Text only, Image to video, Multiple references |
| [HiDream-O1-Video](../models/hidream-video.md) | 1.1 | 2026-11 | Available | HiHarness API | — | 5–16 s | 480p to 4K; default 1080p | Synced sound | Text only, Image to video, Multiple references |
| [P-Video](../models/p-video.md) | 2 / 2 Pro | 2026-09 | Available | Pruna API | 2: $0.025 per s at 720p (draft $0.015); 2 Pro from $0.01 | 2: 1–20 s; 2 Pro: 5–15 s | 2: 720p/1080p; 2 Pro: 480p/768p, upscaled to 4K | Generated; 2 also accepts input audio | Text only, Image to video, Multiple references |
| [Boreal](../models/boreal.md) | H3 | 2026-09-28 | Available | Creatify and its API | $0.04 / $0.12 / $0.26 per s (768p/1088p/2K) | 1–15 s (default 10) | 768p, 1088p, 2K | Dialogue and sound | Text only, Image to video, Multiple references |
| [Vivix W](../models/vivix.md) | 1.2 | 2026-11-24 | Available | vivix.ai and API | API from $0.005 per s at 720p (limited-time discount) | 5–15 s | 720p, 1080p, 1440p | Generated with the video | Text only, Image to video, Multiple references |
| [SkyReels](../models/skyreels.md) | V4 | 2026-03-27 | Available | skyreels.ai and its API; V3 weights on Hugging Face | $0.08-0.35 per second; $0.15-0.63 with video input | 3-15 s | 480p, 720p or 1080p | Optional and off by default; none with a video reference | Text only, Image to video, Multiple references, Video editing |
| [MuseSteamer](../models/musesteamer.md) | 2.1 | — | Available | Baidu Qianfan API; Huixiang platform | Billed in points; only the older Air model is priced (¥1 per 5 s) | 5 s; audio model 5 or 10 s | 720p; 1080p on 2.0 Pro | Dialogue and ambient sound with the audio model | Image to video |

## Code-rendered: the model writes the video

| Model | Latest | Released | Status | Where to use | Pricing |
|---|---|---|---|---|---|
| [Claude Opus](../models/claude-opus.md) | 5.6 | 2026-12-21 | Available | Paid claude.ai plans, Claude Code, API claude-opus-5-6, AWS, Google Cloud, Microsoft Foundry | API $4 in / $20 out per 1M tokens |
| [Claude Sonnet](../models/claude-sonnet.md) | 5.6 | 2026-12-21 | Available | All claude.ai plans including Free, Claude Code, API claude-sonnet-5-6, AWS, Google Cloud, Microsoft Foundry | API $2 in / $10 out per 1M tokens |
| [Claude Fable](../models/claude-fable.md) | 5.2 | 2026-11-09 | Available | Max, Ultra, Team premium seats and Enterprise; Pro via usage credits; API claude-fable-5-2 | API $8 in / $40 out per 1M tokens |
| [GPT](../models/gpt.md) | 6.3 Astra | 2026-12-11 | Available | ChatGPT and Codex (Plus gets Light and Medium effort); API gpt-6.3-astra | API $8 in / $40 out per 1M; GPT-6.2 Sol is $2 / $10 |
| [Gemini](../models/gemini.md) | 4 Carbon | 2026-11-10 | Available | Gemini app (Google AI Ultra); AI Mode and Antigravity (AI Pro and Ultra); API and AI Studio (paid tier) | Carbon $4 in / $20 out per 1M; Helium $1.50 / $7.50 |
| [Grok](../models/grok.md) | 4.7 | 2026-09-21 | Available | Cursor, Grok Build (default model, all plans), API grok-4.7 | $2 in / $6 out per 1M; $4 / $12 above 200K input |
| [DeepSeek](../models/deepseek.md) | V4.1 Flash | 2026-09-10 | Available | DeepSeek web and app, API deepseek-flash (OpenAI and Anthropic formats), open weights | $0.15 in / $0.60 out per 1M off-peak; double at peak |
| [Kimi](../models/kimi.md) | K3.1 Pro | 2026-10 | Available | kimi.ai, Kimi app, Kimi Work, Kimi Code, API kimi-k3.1-pro, open weights | $2 in / $10 out per 1M; K3.2 Flash $0.30 / $1.20 once its API opens |
| [GLM](../models/glm.md) | 5.4 | 2026-11-23 | Available | Z.ai API glm-5.4 and GLM Coding Plan; no 5.4 weights yet | $1.40 in / $4.40 out per 1M; Coding Plan from $18 a month |
| [Qwen](../models/qwen.md) | 4 | 2026-11-16 | Available | Alibaba Cloud Model Studio and Qwen Cloud APIs (OpenAI and Anthropic compatible); 35B weights on Hugging Face | Qwen4-Max $1.50 in / $4.50 out per 1M (Singapore) |

## Open-weight video models

| Model | Latest | Released | Status | Where to use | Pricing | Clip length | Resolution | Sound | Inputs |
|---|---|---|---|---|---|---|---|---|---|
| [LTX](../models/ltx.md) | 2.5 | 2026-08-11 | Available | Gated weights on Hugging Face (32 GB+ VRAM), LTX API, ComfyUI | Weights free under $10M yearly revenue; API $0.09-0.39/s | 6-20 s (API) | 720p to 4K | Dialogue, music, ambience | Text only, Image to video, Multiple references, Video editing |
| [HunyuanVideo](../models/hunyuan.md) | 1.5 | 2025-11-20 | Available | Open weights (GitHub, Hugging Face, ComfyUI); license excludes EU, UK, South Korea | Weights free; Tencent Cloud CNY 0.3/s (720p) | About 5 s by default | 480p or 720p, upscalable to 1080p | None | Text only, Image to video |
| [MAGI](../models/magi.md) | MAGI-2 | 2026-11-24 | Available | Sand.ai API and playground; open Preview weights need 8 Hopper GPUs | US$0.08 per second; Preview weights free | 4-30 s (open Preview: 10 s) | 1080p, 25 fps | Dialogue, music, SFX | Text only, Image to video, Multiple references, Video editing |
| [CogVideoX](../models/cogvideox.md) | 1.5 | 2024-11-08 | Available | Open weights (GitHub, Hugging Face); CogVideoX-3 on Zhipu / Z.ai API | Weights free; CogVideoX-3 API $0.20 per video | 5 or 10 s | 1360x768, 16 fps | None (open models) | Text only, Image to video, Video editing |
| [Open-Sora](../models/open-sora.md) | 2.0 | 2025-03-12 | Available | Open code and weights (Apache 2.0); self-host | Free | About 5 s | 256px or 768px | None | Text only, Image to video, Video editing |
| [Step-Video](../models/step-video.md) | T2V / TI2V | 2025-03-17 | Available | Open weights (MIT) on Hugging Face and GitHub | Free | About 8 s (T2V), 4 s (TI2V) | 544x992 or 768x768 | None | Text only, Image to video |
| [Kandinsky Video](../models/kandinsky.md) | 6.0 | 2026-10-06 | Available | Open code and weights (MIT); Diffusers, ComfyUI, Hugging Face demo | Free | 5 s | 480x864, upscalable to 1080p | Speech with lip-sync, SFX, music | Text only, Image to video, Multiple references, Video editing |
| [SANA-Video](../models/sana-video.md) | 2.5 | 2026-12-07 | Available | Open weights (Hugging Face, GitHub) and online demo; 46 GB GPU for 5 s | Free; license differs by component | 5, 10 or 15 s | 1344x768, 24 fps | Speech, SFX, music (32 kHz stereo) | Text only |
| [PAN](../models/pan.md) | 2 | 2026-11-10 | Available | Open weights; self-host with Diffusers, vLLM or FastVideo | Free (Apache 2.0) | Up to 20 s (about 10 s by default) | 1248x704, 24 fps | None | Text only, Image to video |
| [MovieRoll](../models/movieroll.md) | Base / Distilled | 2026-11-16 | Available | Code on GitHub, weights on Hugging Face | Free weights; self-host | Up to 1 min | 480p (864×480), 24 fps | — | Text only, Image to video |
| [HyperFlow H3](../models/hyperflow.md) | Flash | 2026-11 | Available | Open weights on Hugging Face; ComfyUI | Free weights; self-host | 5.2–15 s | 1344×768 by default, 24 fps | 32 kHz stereo | Text only, Image to video, Multiple references |
| [Mochi](../models/mochi.md) | 1 preview | 2024-10-22 | Retired | Official repos gone; ComfyUI's repackaged weights on Hugging Face | Free (Apache 2.0) | Up to 5.4 s | 480p, 30 fps | None | Text only |
| [Stable Video](../models/stable-video.md) | SV4D 2.0 | 2025-05-20 | Available | Open weights (Community License); no hosted video API | Free under $1M yearly revenue | SV4D: 12-frame clip in; SVD-XT: 25 frames | 576x576 (SV4D), 1024x576 (SVD) | None | Image to video, Video editing |
| [LongCat-Video](../models/longcat-video.md) | Base + Avatar 1.6 | 2026-11-15 | Available | Open weights on Hugging Face and ModelScope; run the GitHub code yourself | Free (MIT license) | About 6 s per segment, chained up to about 5 min; Meituan says Avatar 1.6 passes 10 min | 480p at 15 fps, refined to 720p at 30 fps; Avatar 480p or 720p | Base model silent; Avatar uses the speech or singing you supply | Text only, Image to video, Video editing |
| [Ovi](../models/ovi.md) | 1.1 | 2025-11-10 | Available | GitHub code and Hugging Face weights; ComfyUI via WanVideoWrapper; the team also links runs on WaveSpeed and a Hugging Face Space | Free weights (Apache 2.0) | 10 s; 5 s models also available | 960×960-level, 24 fps; 9:16, 16:9, 1:1 and more | Lip-synced speech, sound effects, music | Text only, Image to video |

## Avatar and talking-head models

| Model | Latest | Released | Status | Where to use | Pricing | Clip length | Resolution | Sound | Inputs |
|---|---|---|---|---|---|---|---|---|---|
| [HeyGen](../models/heygen.md) | Avatar 6 | 2026-11-17 | Available | HeyGen web and mobile app, API, MCP | Free 3 videos/month; Creator $29/mo; Pro $49/mo; API: Avatar 6 from $3/min, HeyGen Video 1 from $0.02/s | Avatar: length of the audio; Video 1: 5-30 s | 1080p or 2K (Avatar 6); 480p-2K (Video 1) | Voice, dialogue, SFX, ambience | Text only, Image to video, Multiple references, Video editing |
| [Synthesia](../models/synthesia.md) | Express-3 | 2026-07-15 | Available | synthesia.io studio, API, ChatGPT and Claude connectors | Free 500 credits/month; Starter $19/mo; Pro $89/mo | Up to 5 min per scene, 4 h per video | 1080p | AI voiceover, music | Text only, Multiple references |
| [OmniHuman](../models/omnihuman.md) | 2.0 | 2026-10-15 | Available | BytePlus API | $0.07 per second | 4-300 s (follows the audio) | 720p | Your audio drives it | Image to video, Multiple references |
| [Tavus](../models/tavus.md) | Phoenix-4.5 | 2026-09-10 | Available | Developer API and PAL Maker | Free 25 min; $59/mo for 100 min; $397/mo for 1,250 min | Live calls, or as long as the script | — | Speech (TTS or your audio) | Text only, Image to video, Multiple references |
| [Viggle Remake](../models/viggle.md) | Remake | 2026-10 | Available | Open LoRA on Hugging Face; Viggle app | Free weights; needs the H3 base and a GPU | About 12 s per render; longer videos split | 480p short edge; up to 1280×736 | Keeps the source soundtrack | Video editing, Multiple references |
| [SenseNova-Realita](../models/sensenova-realita.md) | 1.0 | 2026-12 | Available | Open code and weights (GitHub, Hugging Face) | Free weights; self-host | Continuous; up to 24 h | 768p or 544p, 24 fps | Speech with lip sync | Image to video, Multiple references |
| [Hedra](../models/hedra.md) | Avatar | 2026-02-13 | Available | Hedra developer API (model ID hedra-avatar) | Per second: $0.025 at 540p, $0.05 at 720p, $0.0625 at 1080p | Follows the audio, up to 10 minutes | 540p, 720p or 1080p; 1:1, 4:3, 3:4, 16:9, 9:16, 9:21 or 21:9 | You supply it (required); up to 4 files, one per speaker | Image to video, Multiple references |

## World models and real-time video

| Model | Latest | Released | Status | Where to use | Pricing | Clip length | Resolution | Sound | Inputs |
|---|---|---|---|---|---|---|---|---|---|
| [Genie](../models/genie.md) | 4 | 2026-11-18 | Available | Project Genie (Google AI Ultra); Gemini API and AI Studio (paid tier) | API about $0.10 per second (about $6/min) | Live, up to 120 s per session | 720p 16:9, 24 fps | 48 kHz stereo: ambience, effects, speech | Text only, Image to video |
| [Runway GWM Worlds](../models/runway-gwm.md) | Worlds 2 | 2026-09-03 | Preview | Research preview; request access from Runway | Not published | Live, no preset session length | 720p, 24 fps | 48 kHz audio with speech | Text only, Image to video, Video editing |
| [HappyOyster](../models/happyoyster.md) | 1.5 | 2026-12-15 | Available | happyoyster.com and happyoyster.cn | Credit-based; free credits at events | Live, 3+ min continuous | 480p/720p, 24 fps | Synced, streamed live | Text only, Image to video |
| [Odyssey-3](../models/odyssey.md) | 3 | 2026-10-08 | Preview | Web research preview; API | Web preview is free | Live; API streams up to 150 s | 832×480; Pro 1280×720 | — | Text only, Image to video |
| [Lucy](../models/lucy.md) | 2.6 | 2026-11-05 | Available | Decart API; free credits for new accounts | Live $0.02 per s (fast $0.04); video jobs $0.04 per s | Real-time stream | 720p | — | Video editing, Multiple references |
| [Atlas](../models/atlas.md) | Atlas | 2026-11-12 | Available | Atlas web app and developer API | Credits (1,000 per US$); Frameboy live session up to 1 min $0.50 | Up to 1 min per video | 720p-class via API; up to 1440p announced | None | Text only, Image to video, Multiple references, Video editing |
| [Cosmos](../models/cosmos.md) | 3 | 2026-05 | Available | Open weights (Hugging Face) and NIM containers; try it on build.nvidia.com | Free (OpenMDW-1.1) | 5-400 frames (default 189, about 8 s at 24 fps) | 256p to 720p | 48 kHz stereo | Text only, Image to video, Video editing |
| [Krea Realtime](../models/krea-realtime.md) | 14B | 2025-10-20 | Available | Open weights on Hugging Face; run them with Krea's server code or diffusers | Free weights; you need your own GPU (40 GB+ VRAM recommended) | No stated limit; streams block by block for long clips | 832×480 in Krea's code | — | Text only, Image to video, Video editing |

## Retired

| Model | Latest | Released | Status | Where to use | Pricing | Clip length | Resolution | Sound | Inputs |
|---|---|---|---|---|---|---|---|---|---|
| [Sora](../models/sora.md) | 2 | 2025-09-30 | Retired | Shut down | Not sold | — | — | — | Text only, Image to video, Video editing |
| [Marey](../models/marey.md) | Realism v1.5 | 2025-07-08 | Retired | Closed to the public | Not sold | — | — | — | Text only, Image to video, Video editing |
| [Amazon Nova Reel](../models/nova-reel.md) | 1.1 | 2025-04-07 | Retired | Shut down | Not sold | — | — | — | Text only, Image to video |

<sub>Last updated 2026-12-22.</sub>
