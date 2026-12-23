# 模型对照表

[← 返回首页](../../README.zh-CN.md) · [English](../../guide/model-matrix.md) · **简体中文**

规格对照厂商页面核过。价格和限额变得很快，大批量生成前请再确认一次。

## 视频生成模型

| 模型 | 最新版本 | 发布时间 | 状态 | 哪里能用 | 价格 | 单条时长 | 分辨率 | 声音 | 输入方式 |
|---|---|---|---|---|---|---|---|---|---|
| [可灵](../models/kling.md) | 4.5 Preview | 2026-12-14 | 预览 | 可灵网页端、桌面端、CLI、API；4.5 手机端待上线 | 按积分计费；API $0.066/秒（480p 草稿）、$0.246/秒（1080p） | 3–45 秒（4.0 为 3–30 秒） | 480p 草稿转 1080p；4.0 可到 4K | 立体声对白、配乐、音效 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [Seedance](../models/seedance.md) | 2.6 | 2026-12-16 | 可用 | 即梦、豆包、Dreamina；火山方舟和 BytePlus API | 火山方舟 API 约 ¥1.5/秒（720p）、¥3.7（1080p）、¥6（4K）；2.6 Flash 在 BytePlus 为 720p $0.102/秒 | 4–30 秒 | 720p、1080p、4K | 11 种语言对白、配乐、音效 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [Muse Video](../models/muse-video.md) | 2 | 2026-12-16 | 可用 | Muse App、Meta AI、Instagram、Edits；Meta Model API | API $0.08/秒（输入视频同价计费）；App 内限量免费 | 4–30 秒 | 720p | 对白、配乐、音效 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [Gemini Omni](../models/gemini-omni.md) | 1.2 Flash | 2026-11-05 | 可用 | Gemini App、Flow、Google Vids；Gemini API（仅付费层） | API $0.023/秒（360p）到 $0.209/秒（4K），720p 约 $0.07 | 3–15 秒，可续到 30 秒 | 360p、720p；1080p、4K 为放大输出 | 对白、配乐、音效 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [Veo](../models/veo.md) | 3.1 | 2025-10-15 | 可用 | Google Cloud API；Flow 里有 Veo 3.1 Lite | 带声音 720p：Lite $0.05/秒，Fast $0.10，Standard $0.40 | 4、6 或 8 秒 | 720p、1080p、4K（Lite 无 4K） | 对白、音效、环境声 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [万相](../models/wan.md) | HappyWan | 2026-12-07 | 可用 | HappyWan 官网、阿里云百炼；Wan 2.2 开源 | 百炼北京 ¥0.3 / 0.6 / 1.2 每秒（480p/720p/1080p）；Wan 2.2 免费自部署 | 2–45 秒；Wan 2.2 约 5 秒 | 480p–1080p，Prime 版到 4K；2.2 为 480p/720p | HappyWan 有对白、配乐、音效；2.2 文生/图生视频无声 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [海螺（MiniMax H3）](../models/hailuo.md) | H3 | 2026-07-31 | 可用 | 海螺 AI、MiniMax API；开放权重（许可不含美、欧盟、英、韩） | API $0.08/秒（768p）、$0.13/秒（2K）；Lite 版低至 $0.025/秒 | 4–15 秒 | 768p、2K | 原生立体声，稳定支持 11 种对白语言 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [PixVerse](../models/pixverse.md) | V7 | 2026-12-15 | 可用 | PixVerse 网页和手机 App；PixVerse API | API $0.036/秒（480p）到 $0.267/秒（2K），720p 为 $0.071 | 3–60 秒（60 秒为测试版） | 480p、720p、1080p、2K | 对白、配乐、音效，支持多种语言 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [Vidu](../models/vidu.md) | Q4 Preview | 2026-10-07 | 预览 | vidu.com / vidu.cn 和开放平台 API | Q4 API $0.045/秒（540p）、$0.08（720p/1080p）、$0.32（4K） | 3–16 秒 | 540p 到 4K | 对白、音效，最多 3 段参考音色 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [HappyHorse](../models/happyhorse.md) | 1.1 | 2026-06-16 | 可用 | 阿里云百炼 API，或 happyhorse.com 网页版 | 百炼北京地域按秒计费：480p 0.45 元，720p 0.9 元，1080p 1.2 元 | 3–15 秒 | 480p / 720p / 1080p，24 帧 | 和画面一起生成 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [Runway](../models/runway.md) | Gen-4.5, Aleph 2.0 | 2026-05-21 | 可用 | runway.com 付费套餐，或 API（gen4.5、aleph2） | 按年付每月 12 美元起；API 每秒 Gen-4.5 0.12 美元，Aleph 2.0 0.28 美元 | 2–10 秒；Aleph 可改 30 秒内的视频 | 720p；Aleph 最高 1080p | — | 纯文字、图生视频、视频输入与编辑 |
| [Grok Imagine](../models/grok-imagine.md) | 1.5 / 1.5 Lite | 2026-06-16 | 可用 | grok.com/imagine、Grok App、xAI API | API 按秒计费：1.5 版 0.08–0.25 美元，Lite 版 0.02–0.14 美元 | 1–15 秒 | 480p–1080p；参考图模式最高 720p | 对口型台词、音效和环境声，可关闭 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [FLUX Video](../models/flux-video.md) | 3.1 | 2026-12-09 | 可用 | Black Forest Labs API；权重不公开 | 原价每秒 0.10–0.44 美元；12 月 23 日前五折，之后到 1 月 6 日七五折 | 5–20 秒，或自动 | HD（1280×704）到 4K，24 帧 | 一定带声音，和画面同步 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [Luma Ray](../models/luma-ray.md) | Ray3.2 | 2026-06-09 | 可用 | lumalabs.ai 网页版、Luma API | 按积分扣费，月费 30–300 美元；720p 5 秒扣 100 积分 | 5 或 10 秒；改视频最长 20 秒 | 360p–1080p，支持 HDR 和 EXR | 文生、图生没有声音；改视频保留原声 | 纯文字、图生视频、视频输入与编辑 |
| [Pika](../models/pika.md) | H3 Flex | 2026-10-29 | 可用 | Pika App 和 API；权重开放，但许可证不含美、欧盟、英、韩 | 套餐每月 10 美元起；768p 5 秒扣 10 积分 | 3–15 秒（自己跑开源权重为 5–15 秒） | 原生 480p/768p，可放大到 4K | 同步立体声，API 可分轨导出 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [Midjourney 视频](../models/midjourney-video.md) | V1 | 2025-06-18 | 可用 | midjourney.com 和 Discord，需付费订阅 | 每月 10–120 美元；一次出 4 条 SD 视频约耗 8 分钟 GPU | 5 秒，可续到 21 秒 | 480p；Standard 及以上套餐可选 720p | 官方文档未提到声音 | 图生视频 |
| [Higgsfield Cinema Studio](../models/higgsfield.md) | 4.0 | 2026-08-12 | 可用 | higgsfield.ai 网页版和 API | 按积分扣费，1080p 5 秒扣 80 积分 | 4–30 秒（DoP 为 3 或 5 秒） | 480p–1080p；API 只有 480p 和 720p | 默认和画面一起生成，可关闭 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [Adobe Firefly 视频](../models/firefly.md) | Video Model | 2025-04-24 | 可用 | Firefly 网页版和 Adobe 软件 | 套餐每月 9.99 美元起；1080p 每秒扣 100 积分 | 约 5 秒 | 540p / 720p / 1080p，24 帧 | — | 纯文字、图生视频、多参考素材 |
| [BACH](../models/bach.md) | 1.0 Pro | 2026-10 | 可用 | bach.art 网站和 API | API 每秒 $0.03 / $0.12 / $0.24（480p/1080p/4K） | 5–16 秒；参考生成 4–30 秒 | 480p、1080p、4K | 原生声音，默认开启 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [Utopai X](../models/utopai.md) | X | 2026-09-30 | 可用 | 在 Utopai 的 PAI 应用里用 | PAI 订阅 $20/月；约 $0.40/秒 | 最长 15 秒 | 1080p | 有，随视频一起生成 | 纯文字、多参考素材 |
| [Agnes Video](../models/agnes.md) | 3.0 Preview | 2026-12 | 预览 | Agnes 开放平台 API | API：3.0 为 $0.08/秒；2.5 为 $0.025/秒起 | 3.0 最长 15 秒；2.5 为 4–12 秒 | 3.0 为 1080p；2.5 为 720p–2K | 带声音 | 纯文字、图生视频、多参考素材 |
| [HiDream-O1-Video](../models/hidream-video.md) | 1.1 | 2026-11 | 可用 | HiHarness 平台 API | — | 5–16 秒 | 480p 到 4K，默认 1080p | 带同步声音 | 纯文字、图生视频、多参考素材 |
| [P-Video](../models/p-video.md) | 2 / 2 Pro | 2026-09 | 可用 | Pruna API | 2 版 720p $0.025/秒（草稿 $0.015）；2 Pro $0.01/秒起 | 2 版 1–20 秒；2 Pro 5–15 秒 | 2 版 720p/1080p；2 Pro 原生 480p/768p，可超分到 4K | 自带声音；2 版还能用音频驱动 | 纯文字、图生视频、多参考素材 |
| [Boreal](../models/boreal.md) | H3 | 2026-09-28 | 可用 | Creatify 平台和 API | 每秒 $0.04 / $0.12 / $0.26（768p/1088p/2K） | 1–15 秒（默认 10 秒） | 768p、1088p、2K | 有对白和音效 | 纯文字、图生视频、多参考素材 |
| [Vivix W](../models/vivix.md) | 1.2 | 2026-11-24 | 可用 | vivix.ai 网站和 API | API 720p 低至 $0.005/秒（限时折扣） | 5–15 秒 | 720p、1080p、1440p | 随视频生成声音 | 纯文字、图生视频、多参考素材 |
| [SkyReels](../models/skyreels.md) | V4 | 2026-03-27 | 可用 | skyreels.ai 网页和 API；V3 权重在 Hugging Face | 每秒 0.08–0.35 美元；带视频输入为 0.15–0.63 美元 | 3–15 秒 | 480p / 720p / 1080p | 默认关闭，需手动打开；带参考视频时没有声音 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [百度蒸汽机](../models/musesteamer.md) | 2.1 | — | 可用 | 百度千帆 API、绘想平台 | 按积分计费；价目页只列了旧版 Air（5 秒 1 元） | 5 秒；有声版 5 或 10 秒 | 720p；2.0 Pro 为 1080p | 有声版支持台词和环境声 | 图生视频 |

## 代码成片：模型写代码画出每一帧

| 模型 | 最新版本 | 发布时间 | 状态 | 哪里能用 | 价格 |
|---|---|---|---|---|---|
| [Claude Opus](../models/claude-opus.md) | 5.6 | 2026-12-21 | 可用 | claude.ai 付费套餐、Claude Code、API claude-opus-5-6、AWS、Google Cloud、Microsoft Foundry | API 每百万 token：输入 $4，输出 $20 |
| [Claude Sonnet](../models/claude-sonnet.md) | 5.6 | 2026-12-21 | 可用 | claude.ai 全部套餐（含免费版）、Claude Code、API claude-sonnet-5-6、AWS、Google Cloud、Microsoft Foundry | API 每百万 token：输入 $2，输出 $10 |
| [Claude Fable](../models/claude-fable.md) | 5.2 | 2026-11-09 | 可用 | Max、Ultra、Team 高级席位和 Enterprise；Pro 需另购用量额度；API claude-fable-5-2 | API 每百万 token：输入 $8，输出 $40 |
| [GPT](../models/gpt.md) | 6.3 Astra | 2026-12-11 | 可用 | ChatGPT 和 Codex（Plus 只能用 Light、Medium 两档强度）；API gpt-6.3-astra | API 每百万 token 输入 $8、输出 $40；更便宜的 GPT-6.2 Sol 是 $2 / $10 |
| [Gemini](../models/gemini.md) | 4 Carbon | 2026-11-10 | 可用 | Gemini 应用（需 Google AI Ultra）；搜索 AI 模式和 Antigravity（AI Pro 与 Ultra）；API 和 AI Studio（付费层） | 每百万 token：Carbon 输入 $4、输出 $20；Helium $1.50 / $7.50 |
| [Grok](../models/grok.md) | 4.7 | 2026-09-21 | 可用 | Cursor、Grok Build（默认模型，所有套餐可用）、API grok-4.7 | 每百万 token 输入 $2、输出 $6；输入超过 200K 时为 $4 / $12 |
| [DeepSeek](../models/deepseek.md) | V4.1 Flash | 2026-09-10 | 可用 | DeepSeek 网页版和 App、API deepseek-flash（兼容 OpenAI、Anthropic 格式）、开放权重 | 平时每百万 token 输入 $0.15、输出 $0.60；高峰时段翻倍 |
| [Kimi](../models/kimi.md) | K3.1 Pro | 2026-10 | 可用 | kimi.ai、Kimi App、Kimi Work、Kimi Code、API kimi-k3.1-pro、开放权重 | 每百万 token 输入 $2、输出 $10；K3.2 Flash 开放 API 后为 $0.30 / $1.20 |
| [智谱 GLM](../models/glm.md) | 5.4 | 2026-11-23 | 可用 | Z.ai API（glm-5.4）和 GLM Coding Plan；5.4 权重尚未开放 | 每百万 token 输入 $1.4、输出 $4.4；Coding Plan 每月 $18 起 |
| [通义千问](../models/qwen.md) | 4 | 2026-11-16 | 可用 | 阿里云百炼和 Qwen Cloud API（兼容 OpenAI、Anthropic）；35B 权重可在 Hugging Face 下载 | Qwen4-Max 新加坡区每百万 token：输入 $1.5，输出 $4.5 |

## 开源权重视频模型

| 模型 | 最新版本 | 发布时间 | 状态 | 哪里能用 | 价格 | 单条时长 | 分辨率 | 声音 | 输入方式 |
|---|---|---|---|---|---|---|---|---|---|
| [LTX](../models/ltx.md) | 2.5 | 2026-08-11 | 可用 | Hugging Face 申请下载权重（显存 32GB 起）、LTX API、ComfyUI | 年营收 1000 万美元以下可免费用权重；API 每秒 0.09-0.39 美元 | 6-20 秒（API） | 720p 到 4K | 对白、音乐、环境声 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [混元视频](../models/hunyuan.md) | 1.5 | 2025-11-20 | 可用 | 开源权重（GitHub、Hugging Face、ComfyUI）；许可证不含欧盟、英国、韩国 | 权重免费；腾讯云 720p 每秒 0.3 元 | 默认约 5 秒 | 480p 或 720p，可超分到 1080p | 无声 | 纯文字、图生视频 |
| [MAGI](../models/magi.md) | MAGI-2 | 2026-11-24 | 可用 | Sand.ai API 和在线体验页；开源预览版需要 8 张 Hopper 架构显卡 | 每秒 0.08 美元；预览版权重免费 | 4-30 秒（开源预览版固定 10 秒） | 1080p，25 帧 | 对白、音乐、音效 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [CogVideoX](../models/cogvideox.md) | 1.5 | 2024-11-08 | 可用 | 开源权重（GitHub、Hugging Face）；CogVideoX-3 走智谱 API | 权重免费；CogVideoX-3 API 每条 1 元 | 5 或 10 秒 | 1360x768，16 帧 | 开源版无声 | 纯文字、图生视频、视频输入与编辑 |
| [Open-Sora](../models/open-sora.md) | 2.0 | 2025-03-12 | 可用 | 代码和权重开源（Apache 2.0），自己部署 | 免费 | 约 5 秒 | 256px 或 768px | 无声 | 纯文字、图生视频、视频输入与编辑 |
| [Step-Video](../models/step-video.md) | T2V / TI2V | 2025-03-17 | 可用 | MIT 开源权重（Hugging Face、GitHub） | 免费 | 文生约 8 秒，图生约 4 秒 | 544x992 或 768x768 | 无声 | 纯文字、图生视频 |
| [Kandinsky Video](../models/kandinsky.md) | 6.0 | 2026-10-06 | 可用 | 代码和权重 MIT 开源；支持 Diffusers、ComfyUI，有 Hugging Face 在线体验 | 免费 | 5 秒 | 480x864，可超分到 1080p | 对口型台词、音效、音乐 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [SANA-Video](../models/sana-video.md) | 2.5 | 2026-12-07 | 可用 | 开源权重（Hugging Face、GitHub），有在线 Demo；生成 5 秒约需 46GB 显存 | 免费，但不同组件许可证不同 | 5、10 或 15 秒 | 1344x768，24 帧 | 对白、音效、音乐（32kHz 立体声） | 纯文字 |
| [PAN](../models/pan.md) | 2 | 2026-11-10 | 可用 | 开源权重，用 Diffusers、vLLM 或 FastVideo 自己部署 | 免费（Apache 2.0） | 最长 20 秒（默认约 10 秒） | 1248x704，24 帧 | 无声 | 纯文字、图生视频 |
| [MovieRoll](../models/movieroll.md) | Base / Distilled | 2026-11-16 | 可用 | 代码在 GitHub，权重在 Hugging Face | 权重免费，自行部署 | 最长 1 分钟 | 480p（864×480），24 fps | — | 纯文字、图生视频 |
| [HyperFlow H3](../models/hyperflow.md) | Flash | 2026-11 | 可用 | Hugging Face 开放权重；支持 ComfyUI | 权重免费，自行部署 | 5.2–15 秒 | 默认 1344×768，24 fps | 32 kHz 立体声 | 纯文字、图生视频、多参考素材 |
| [Mochi](../models/mochi.md) | 1 preview | 2024-10-22 | 已下线 | 官方仓库已下架；Hugging Face 上有 ComfyUI 打包的权重 | 免费（Apache 2.0） | 最长 5.4 秒 | 480p，30 帧 | 无声 | 纯文字 |
| [Stable Video](../models/stable-video.md) | SV4D 2.0 | 2025-05-20 | 可用 | 开放权重（社区许可证）；官方不提供视频 API | 年营收 100 万美元以下免费 | SV4D 输入 12 帧；SVD-XT 生成 25 帧 | 576x576（SV4D）、1024x576（SVD） | 无声 | 图生视频、视频输入与编辑 |
| [LongCat-Video](../models/longcat-video.md) | Base + Avatar 1.6 | 2026-11-15 | 可用 | 权重在 Hugging Face 和 ModelScope 公开下载，用 GitHub 代码自己部署 | 免费（MIT 许可） | 每段约 6 秒，可连着接到约 5 分钟；美团称 Avatar 1.6 能超过 10 分钟 | 先出 480p、15 帧，再精修到 720p、30 帧；Avatar 版为 480p 或 720p | 基础模型无声；Avatar 版用你给的说话或唱歌音频 | 纯文字、图生视频、视频输入与编辑 |
| [Ovi](../models/ovi.md) | 1.1 | 2025-11-10 | 可用 | 代码在 GitHub、权重在 Hugging Face；ComfyUI 通过 WanVideoWrapper 使用；官方还给了 WaveSpeed 和 Hugging Face Space 的在线试用链接 | 权重免费（Apache 2.0） | 10 秒；另有 5 秒的模型 | 约 960×960 的像素量，24 帧；支持 9:16、16:9、1:1 等画幅 | 对口型的说话声、音效、音乐 | 纯文字、图生视频 |

## 数字人与口播模型

| 模型 | 最新版本 | 发布时间 | 状态 | 哪里能用 | 价格 | 单条时长 | 分辨率 | 声音 | 输入方式 |
|---|---|---|---|---|---|---|---|---|---|
| [HeyGen](../models/heygen.md) | Avatar 6 | 2026-11-17 | 可用 | HeyGen 网页和手机 App、API、MCP | 免费版每月 3 条；Creator 每月 29 美元，Pro 49 美元；API：Avatar 6 每分钟 3 美元起，HeyGen Video 1 每秒 0.02 美元起 | 数字人随音频长度；Video 1 为 5-30 秒 | Avatar 6 为 1080p 或 2K；Video 1 为 480p 到 2K | 人声、对白、音效、环境声 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [Synthesia](../models/synthesia.md) | Express-3 | 2026-07-15 | 可用 | synthesia.io 网页版、API、ChatGPT 和 Claude 连接器 | 免费版每月 500 积分；Starter 每月 19 美元，Pro 89 美元 | 单场景最长 5 分钟，整片最长 4 小时 | 1080p | AI 配音、背景音乐 | 纯文字、多参考素材 |
| [OmniHuman](../models/omnihuman.md) | 2.0 | 2026-10-15 | 可用 | BytePlus API | 每秒 0.07 美元 | 4-300 秒（跟音频一样长） | 720p | 用你提供的音频驱动 | 图生视频、多参考素材 |
| [Tavus](../models/tavus.md) | Phoenix-4.5 | 2026-09-10 | 可用 | 开发者 API 和 PAL Maker | 免费 25 分钟；每月 59 美元含 100 分钟，397 美元含 1250 分钟 | 实时通话，或随脚本长度 | — | 语音（合成或你提供的音频） | 纯文字、图生视频、多参考素材 |
| [Viggle Remake](../models/viggle.md) | Remake | 2026-10 | 可用 | Hugging Face 开放 LoRA；Viggle App | 权重免费；需 H3 底模和显卡 | 单次约 12 秒；长视频分段处理 | 短边 480p；可到 1280×736 | 沿用原片声音 | 视频输入与编辑、多参考素材 |
| [SenseNova-Realita](../models/sensenova-realita.md) | 1.0 | 2026-12 | 可用 | 代码和权重开放（GitHub、Hugging Face） | 权重免费，自行部署 | 连续生成，最长 24 小时 | 768p 或 544p，24 fps | 生成说话声，口型对得上 | 图生视频、多参考素材 |
| [Hedra](../models/hedra.md) | Avatar | 2026-02-13 | 可用 | Hedra 开发者 API（模型 ID：hedra-avatar） | 按秒收费：540p 0.025 美元，720p 0.05 美元，1080p 0.0625 美元 | 跟音频一样长，最长 10 分钟 | 540p、720p 或 1080p；画幅可选 1:1、4:3、3:4、16:9、9:16、9:21、21:9 | 音频必须自己给；最多 4 段，一个说话人一段 | 图生视频、多参考素材 |

## 世界模型与实时视频

| 模型 | 最新版本 | 发布时间 | 状态 | 哪里能用 | 价格 | 单条时长 | 分辨率 | 声音 | 输入方式 |
|---|---|---|---|---|---|---|---|---|---|
| [Genie](../models/genie.md) | 4 | 2026-11-18 | 可用 | Project Genie（Google AI Ultra 订阅）；Gemini API 和 AI Studio（付费层） | API 约每秒 0.10 美元（每分钟约 6 美元） | 实时生成，单次最长 120 秒 | 720p（16:9），24 帧 | 48kHz 立体声：环境声、音效、人声 | 纯文字、图生视频 |
| [Runway GWM Worlds](../models/runway-gwm.md) | Worlds 2 | 2026-09-03 | 预览 | 研究预览版，需向 Runway 申请 | 未公布 | 实时生成，没有预设时长 | 720p，24 帧 | 48kHz 音频，含对白 | 纯文字、图生视频、视频输入与编辑 |
| [快乐生蚝](../models/happyoyster.md) | 1.5 | 2026-12-15 | 可用 | happyoyster.cn（海外版 happyoyster.com） | 按积分计费；活动会送积分 | 实时生成，可连续 3 分钟以上 | 480p/720p，24 fps | 音画同步，实时输出 | 纯文字、图生视频 |
| [Odyssey-3](../models/odyssey.md) | 3 | 2026-10-08 | 预览 | 网页研究预览版；另有 API | 网页预览版免费 | 实时生成；API 单次最长 150 秒 | 832×480；Pro 版 1280×720 | — | 纯文字、图生视频 |
| [Lucy](../models/lucy.md) | 2.6 | 2026-11-05 | 可用 | Decart API；新账号有免费额度 | 实时 $0.02/秒（fast 模式 $0.04）；离线任务 $0.04/秒 | 实时流式处理 | 720p | — | 视频输入与编辑、多参考素材 |
| [Atlas](../models/atlas.md) | Atlas | 2026-11-12 | 可用 | Atlas 网页版和开发者 API | 按积分计费（1 美元 = 1000 积分）；Frameboy 实时漫游一次最长 1 分钟，0.5 美元 | 单条视频最长 1 分钟 | API 出 720p 级尺寸；官方称最高 1440p | 无声 | 纯文字、图生视频、多参考素材、视频输入与编辑 |
| [Cosmos](../models/cosmos.md) | 3 | 2026-05 | 可用 | 开源权重（Hugging Face）和 NIM 容器；可在 build.nvidia.com 试用 | 免费（OpenMDW-1.1 许可证） | 5-400 帧（默认 189 帧，24 帧率下约 8 秒） | 256p 到 720p | 48kHz 立体声 | 纯文字、图生视频、视频输入与编辑 |
| [Krea Realtime](../models/krea-realtime.md) | 14B | 2025-10-20 | 可用 | 权重在 Hugging Face 公开下载；用 Krea 的服务端代码或 diffusers 自己跑 | 权重免费；显卡自备（建议 40GB 以上显存） | 官方没写时长上限；一段接一段连续生成长视频 | 832×480（Krea 代码里用的尺寸） | — | 纯文字、图生视频、视频输入与编辑 |

## 已下线

| 模型 | 最新版本 | 发布时间 | 状态 | 哪里能用 | 价格 | 单条时长 | 分辨率 | 声音 | 输入方式 |
|---|---|---|---|---|---|---|---|---|---|
| [Sora](../models/sora.md) | 2 | 2025-09-30 | 已下线 | 已关停 | 已停售 | — | — | — | 纯文字、图生视频、视频输入与编辑 |
| [Marey](../models/marey.md) | Realism v1.5 | 2025-07-08 | 已下线 | 已停止公开访问 | 已停售 | — | — | — | 纯文字、图生视频、视频输入与编辑 |
| [Amazon Nova Reel](../models/nova-reel.md) | 1.1 | 2025-04-07 | 已下线 | 已下线 | 已停售 | — | — | — | 纯文字、图生视频 |

<sub>最后更新于 2026-12-22。</sub>
