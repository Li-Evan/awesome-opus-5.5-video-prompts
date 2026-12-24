# 贡献指南

[English](contributing.md) · **简体中文**

感谢你帮忙完善这份「真实 AI 视频作品和它的做法」合集。参与贡献即表示你同意遵守[行为准则](code-of-conduct.md)。

## 什么样的案例能收录

四条同时满足：

1. **是作者本人的帖子**（X、Reddit、B 站、YouTube、小红书、LINUX DO 或自己的页面），视频能在那里播放。
2. **写明了用的模型**：在帖子、帖子串或作者自己的回复里。只凭画面猜的不算。
3. **值得学**：画面出色、手法清楚，或者流程有用。
4. **不是广告、引流帖或刷屏。** 正文本身是付费合作或赞助、卖会员或转售站、主打价格或折扣码、挂注册或返佣链接、要评论或私信才给提示词的帖子，不收。作品是真的、只是作者在回复里附了推广或返佣链接，或者按模型厂商的创作者计划发的（带 `#KlingAICPP` 这类标签），可以收，卡片上会注明。模型厂商公司账号或员工发的演示可以收，卡片标「厂商演示」。不收真人换脸、模仿版权角色和不适宜内容。

不收：别人整理的列表、画廊和提示词目录（请直接给作者原帖链接，构建脚本会拦截已知的聚合站），以及任何泄露 API Key 或隐私的内容。

## 提示词

- **你自己的作品**：可以逐字附上完整提示词（`access: full`）。
- **开放协议的官方提示词**（模型厂商文档，CC BY、MIT、Apache 等）：放进 `data/open/`，写明来源和协议，再跑一次 `uv run scripts/sync_licenses.py`，把协议原文存进 `data/licenses/`。
- **别人的帖子**：不要把他的提示词抄进来。填 `access: post`（提示词在原帖里）或 `access: none`，做法用自己的话写进 `craft`。
- **作者本人**可以用[作者表单](https://github.com/Li-Evan/awesome-ai-video-prompts/issues/new?template=add-prompt.yml)补上自己的提示词。
- **仿写**：`data/remix.yaml` 存的是本站看画面写的提示词，按案例 id 对应。展示时永远标明是本站写的、没跑过，绝不当成作者的。里面不写真人、品牌和影视游戏角色。

## 如何添加

`README*.md`、`models/`、`prompts/`、`guide/`、`zh-CN/`、`m/`、`index.html`、`llms.txt`、`sitemap.xml`、`site/feed.xml`、`site/data.json`、`site/prompts.json`、`site/p/` 和 `site/ui/` 都是自动生成的，不要手改。

1. 在 `data/cases/<模型>.yaml` 里加一条（模型代号见 [`data/models.yaml`](../data/models.yaml)，分类、画风、手法和输入方式见 [`data/taxonomy.yaml`](../data/taxonomy.yaml)）。

   ```yaml
   - id: somecreator-402193            # 必填：<作者小写>-<帖子 ID 后 6 位>
     model: kling                      # 必填
     version: "3.0"                    # 原帖写了才填
     category: story                   # 必填
     url: https://x.com/somecreator/status/2103273003555402193   # 必填：作者原帖
     author: somecreator               # 必填：不带 @ 的账号名
     platform: x                       # x、reddit、linuxdo、bilibili、xhs、youtube、web
     date: '2026-12-01'                # 必填
     title: Ramen shop at closing time # 必填，不超过 8 个词，说清视频是什么
     title_zh: 打烊时分的拉面馆          # 必填
     description: A night shift in one take, lit only by the noodle steam and the neon sign.   # 必填
     description_zh: 一镜到底的夜班拉面馆，只靠面汤热气和霓虹招牌打光。                      # 必填
     craft: Image-to-video from a Midjourney still; one slow push-in; ambient sound only.     # 怎么做到的
     craft_zh: 用 Midjourney 出首帧做图生视频，只做一个缓慢推近，只留环境声。
     mode: image                       # text、image、refs、video、code
     access: post                      # full、partial、post、none
     styles: [photoreal]
     techniques: [onetake, soundtrack]
     media:                            # 直接引用原帖媒体，不上传到本仓库
       thumb: https://pbs.twimg.com/...
       video: https://video.twimg.com/...     # 悬停预览用的小尺寸 MP4
       video_hd: https://video.twimg.com/...  # 播放器用，不超过 1280 px
       duration: 10
       width: 1280
       height: 720
     metrics: {bookmarks: 1200, likes: 3400, views: 250000}
   ```

   附自己的提示词时加 `prompt`（逐字）、`prompt_lang` 和译文：英文配 `prompt_zh`，中文配 `prompt_en`，其他语言两个都要。

2. 运行构建并提交它改动的所有文件：

   ```bash
   uv run scripts/build.py
   ```

   构建会检查必填字段、重复的 id 和链接、各类取值、缺失的译文，以及聚合站链接。CI 用 `--check` 跑同样的检查。

3. 提 Pull Request。一个 PR 放一个案例最方便审核。

不想改 YAML？直接[提 issue](https://github.com/Li-Evan/awesome-ai-video-prompts/issues/new/choose)，贴上作者原帖链接。

## 新增或更新模型

模型信息在 [`data/models.yaml`](../data/models.yaml)：版本、规格、哪里能用，以及一份简短的提示词指南。每个数字都要对照厂商官方页面，并附官方指南链接。下线的模型标 `status: retired`，不要删。

一个视频里同一条提示词跑了多个模型的，把其余模型写进 `also`，比如 `also: [kling, veo]`，按任意一个筛都能找到。

“按需求挑模型”读 [`data/specs.yaml`](../data/specs.yaml)：改档案时一起改，厂商没写明的参数就别填。

运镜、景别和机位在 [`data/moves.yaml`](../data/moves.yaml)，每个 `id` 在 `site/template.html` 里有一段小动画。它的 `q` 写一个词，或 [`data/taxonomy.yaml`](../data/taxonomy.yaml) 里的同义词组，网站按它统计真实案例。

## 同一条提示词，不同的视频

有人用已收录的提示词重新跑了一版，不要新建条目，把他的帖子加到已有条目的 `remakes` 里：

```yaml
remakes:
  - author: someone
    url: https://x.com/someone/status/...
    thumb: https://pbs.twimg.com/...
```

## 写作风格

- 标题和简介说清楚视频是什么，不吹。不用 insane、mind-blowing、「炸裂」「震撼」。
- 数字和原文保持一致。
- 中文用全角标点，中文与英文、数字之间加空格（「用 Three.js 做的 3D 场景」）。

## 更新或移除

预览播不了、原帖删了、信息有误，都可以提 issue 或 PR。每周有一个定时任务检查所有封面和预览，坏掉的会自动开 issue。

作者如果希望撤下作品或调整署名，请用[作者申请表](https://github.com/Li-Evan/awesome-ai-video-prompts/issues/new?template=creator-request.yml)，这类请求优先处理。
