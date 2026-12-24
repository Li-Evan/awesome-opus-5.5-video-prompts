# Contribution Guidelines

**English** · [简体中文](contributing.zh-CN.md)

Thanks for helping build the most useful library of real AI video work and how it was prompted. By contributing you agree to follow the [Code of Conduct](code-of-conduct.md).

## What belongs here

A case qualifies when all of these are true:

1. **It is the creator's own post** (X, Reddit, Bilibili, YouTube, 小红书, LINUX DO, or their own page) and the video plays there.
2. **The model is stated** in the post, its thread, or the creator's replies. Guessing from the look is not enough.
3. **It is worth studying**: a striking result, a clear technique, or a useful workflow.
4. **It is not an ad, engagement bait or spam.** Not accepted: posts that are themselves a paid partnership or sponsored, sell a membership or reseller, lead with a price or discount code, carry a sign-up or referral link, or ask you to comment or DM for the prompt. Real work is still welcome when the creator adds a promo or referral link in a reply, or posts it under a maker's creator program (tags like `#KlingAICPP`); the card says so. Demos from a model's maker, whether posted by the company or its staff, are welcome and labelled *maker demo*. No deepfakes of real people, no lookalikes of copyrighted characters, nothing NSFW.

Not accepted: other people's lists, galleries, and prompt directories (link the creator's post instead; the build fails on known aggregators), and anything that leaks API keys or private data.

## Prompts

- **Your own work:** include the full prompt verbatim (`access: full`).
- **Openly licensed prompts** (model makers' docs under CC BY, MIT, Apache…): add them to `data/open/` with the source and license, then run `uv run scripts/sync_licenses.py` to keep a copy of the license text in `data/licenses/`.
- **Someone else's post:** do not copy their prompt here. Set `access: post` (the prompt is in their post) or `access: none`, and describe the method in your own words in `craft`.
- **Creators** can add their own prompt with the [author form](https://github.com/Li-Evan/awesome-ai-video-prompts/issues/new?template=add-prompt.yml).
- **Rewrites:** `data/remix.yaml` holds prompts we wrote from a video's frames, keyed by case id. They are always shown as ours and untested, never as the creator's. No real people, brands or franchise characters.

## How to add a case

Everything under `README*.md`, `models/`, `prompts/`, `guide/`, `zh-CN/`, `m/`, `index.html`, `llms.txt`, `sitemap.xml`, `site/feed.xml`, `site/data.json`, `site/prompts.json`, `site/p/` and `site/ui/` is generated. Do not edit it by hand.

1. Add an entry to `data/cases/<model>.yaml` (model slugs are in [`data/models.yaml`](../data/models.yaml); categories, looks, techniques and input modes are in [`data/taxonomy.yaml`](../data/taxonomy.yaml)).

   ```yaml
   - id: somecreator-402193            # required: <author lowercase>-<last 6 digits of the post id>
     model: kling                      # required
     version: "3.0"                    # if the post says
     category: story                   # required
     url: https://x.com/somecreator/status/2103273003555402193   # required: the creator's post
     author: somecreator               # required: handle without @
     platform: x                       # x, reddit, linuxdo, bilibili, xhs, youtube, web
     date: '2026-12-01'                # required
     title: Ramen shop at closing time # required, 8 words or fewer, what the video is
     title_zh: 打烊时分的拉面馆          # required
     description: A night shift in one take, lit only by the noodle steam and the neon sign.   # required
     description_zh: 一镜到底的夜班拉面馆，只靠面汤热气和霓虹招牌打光。                      # required
     craft: Image-to-video from a Midjourney still; one slow push-in; ambient sound only.     # how it was done
     craft_zh: 用 Midjourney 出首帧做图生视频，只做一个缓慢推近，只留环境声。
     mode: image                       # text, image, refs, video, code
     access: post                      # full, partial, post, none
     styles: [photoreal]
     techniques: [onetake, soundtrack]
     media:                            # hotlinked from the original post, never uploaded here
       thumb: https://pbs.twimg.com/...
       video: https://video.twimg.com/...     # a small MP4 for hover previews
       video_hd: https://video.twimg.com/...  # up to 1280 px for the player
       duration: 10
       width: 1280
       height: 720
     metrics: {bookmarks: 1200, likes: 3400, views: 250000}
   ```

   With your own prompt, add `prompt` (verbatim), `prompt_lang`, and a translation: English prompts need `prompt_zh`, Chinese prompts need `prompt_en`, other languages need both.

2. Run the build and commit everything it changes:

   ```bash
   uv run scripts/build.py
   ```

   The build checks required fields, duplicate ids and links, the vocabularies, missing translations and aggregator links. CI runs the same check with `--check`.

3. Open a pull request. One case per pull request is easiest to review.

Don't want to edit YAML? [Open an issue](https://github.com/Li-Evan/awesome-ai-video-prompts/issues/new/choose) with the link to the creator's post.

## New or updated models

Models live in [`data/models.yaml`](../data/models.yaml): version, specs, where to use it, and a short prompting guide. Check every number against the maker's own pages and link the official guide. Mark discontinued models `status: retired` instead of deleting them.

A case that shows the same prompt on several models lists the others in `also`, for example `also: [kling, veo]`, so filtering by any of them finds it.

The model picker reads [`data/specs.yaml`](../data/specs.yaml): change it together with the profile, and leave a field out when the maker does not state it.

Camera moves, shot sizes and angles live in [`data/moves.yaml`](../data/moves.yaml); each `id` has a small animation in `site/template.html`. Its `q` is one word or a synonym group from [`data/taxonomy.yaml`](../data/taxonomy.yaml), which is how the site counts real examples.

## Same prompt, different video

If someone re-runs a listed prompt, add their post to that entry's `remakes`:

```yaml
remakes:
  - author: someone
    url: https://x.com/someone/status/...
    thumb: https://pbs.twimg.com/...
```

## Writing style

- Titles and descriptions say what the video is, not how amazing it is. No "insane", "mind-blowing", 「炸裂」, 「震撼」.
- Keep numbers identical to the source.
- Chinese text uses full-width punctuation and a space between Chinese and Latin words or numbers (「用 Three.js 做的 3D 场景」).

## Updating or removing

If a preview stopped playing, a post is gone, or something is wrong, open an issue or a pull request. A weekly job checks every thumbnail and preview and opens an issue for the broken ones.

Creators who want their work removed or credited differently can use the [takedown form](https://github.com/Li-Evan/awesome-ai-video-prompts/issues/new?template=creator-request.yml); these requests are handled first.
