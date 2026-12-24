# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml"]
# ///
"""Render every page of the collection (README, model and category pages, guides, gallery site) from data/.

Usage:
  uv run scripts/build.py          # write files
  uv run scripts/build.py --check  # fail if data is invalid or generated files are stale
"""

import html
import json
import posixpath
import re
import sys
from collections import Counter
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import quote, urlparse

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
REPO = "Li-Evan/awesome-ai-video-prompts"
REPO_URL = f"https://github.com/{REPO}"
SITE_URL = "https://li-evan.github.io/awesome-ai-video-prompts/"
NAME = "Awesome AI Video Prompts"
COLUMNS = 2  # three columns get cut off on a phone
PICKS = 12
TOP = 12
MODELS_SHOWN = 8  # rows per group in the README's model tables; the rest are links under the table
FORMULAS = 10  # README rows in the prompting table; the guide holds every model
PER_SECTION = 12
PER_CATEGORY = 60  # cards per section on a category page; the site holds the rest
SHARDS = 16  # site/p/NN.json: the gallery fetches only the shard a case is in

KINDS = {
    "one-shot": ("One-shot", "一句话"),
    "brief": ("Brief", "短描述"),
    "template": ("Template", "模板"),
    "spec": ("Spec", "详细规格"),
    "pipeline": ("Pipeline", "多工具流程"),
}
TOOLS = {
    "canvas": "Canvas", "svg": "SVG", "threejs": "Three.js", "webgl": "WebGL", "p5js": "p5.js", "remotion": "Remotion",
    "hyperframes": "HyperFrames", "manim": "Manim", "blender": "Blender", "gsap": "GSAP", "webaudio": "Web Audio",
    "tts": "TTS", "elevenlabs": "ElevenLabs", "seedance": "Seedance", "veo": "Veo", "kling": "Kling", "ffmpeg": "ffmpeg",
    "playwright": "Playwright", "python": "Python", "claude-code": "Claude Code", "claude-app": "Claude app",
    "suno": "Suno", "lyria": "Lyria", "whisper": "Whisper", "gpt-image": "GPT Image", "nano-banana": "Nano Banana",
    "runway": "Runway", "higgsfield": "Higgsfield", "magnific": "Magnific", "fal": "fal", "figma": "Figma",
    "midjourney": "Midjourney", "flux": "Flux", "seedream": "Seedream", "comfyui": "ComfyUI", "capcut": "CapCut",
    "after-effects": "After Effects", "davinci": "DaVinci Resolve", "codex": "Codex", "cursor": "Cursor",
    "gemini-app": "Gemini app", "flow": "Google Flow", "motion-canvas": "Motion Canvas", "lottie": "Lottie",
}
INPUTS = {
    "none": ("No inputs", "无需素材"), "images": ("Images", "图片"), "screenshots": ("Screenshots", "截图"),
    "logo": ("Logo", "Logo"), "music": ("Music", "音乐"), "footage": ("Footage", "视频素材"),
    "reference-video": ("Reference video", "参考视频"), "script": ("Script", "脚本"), "data": ("Data", "数据"),
    "brand": ("Brand kit", "品牌素材"),
}
PLATFORMS = {"x": "X", "reddit": "Reddit", "linuxdo": "LINUX DO", "bilibili": "Bilibili", "xhs": "小红书",
             "youtube": "YouTube", "web": "Web"}
LANGS = {"en": ("English", "英文"), "zh": ("Chinese", "中文"), "ja": ("Japanese", "日文"), "es": ("Spanish", "西班牙文"),
         "pt": ("Portuguese", "葡萄牙文"), "fr": ("French", "法文"), "de": ("German", "德文"), "ko": ("Korean", "韩文"),
         "it": ("Italian", "意大利文"), "ru": ("Russian", "俄文"), "tr": ("Turkish", "土耳其文"), "id": ("Indonesian", "印尼文"),
         "ar": ("Arabic", "阿拉伯文"), "vi": ("Vietnamese", "越南文"), "nl": ("Dutch", "荷兰文"), "pl": ("Polish", "波兰文"),
         "th": ("Thai", "泰文"), "hi": ("Hindi", "印地文"), "cs": ("Czech", "捷克文")}
ENGINES = {"generate": ("Video models", "视频生成模型"), "code": ("Code-rendered", "代码成片")}
MODEL_GROUPS = {
    "flagship": ("Video generation models", "视频生成模型"),
    "code": ("Code-rendered: the model writes the video", "代码成片：模型写代码画出每一帧"),
    "open": ("Open-weight video models", "开源权重视频模型"),
    "avatar": ("Avatar and talking-head models", "数字人与口播模型"),
    "world": ("World models and real-time video", "世界模型与实时视频"),
    "retired": ("Retired", "已下线"),
}
STATUS = {"available": ("Available", "可用"), "preview": ("Preview", "预览"), "retired": ("Retired", "已下线"),
          "announced": ("Announced", "已发布未开放")}
# What a copied prompt may make a coding agent do, shown next to it.
CHECKS = {
    "shell": (r"rm -rf|\bsudo |git clone|\bcurl |\bwget ", ("runs shell commands", "会执行终端命令")),
    "install": (r"\b(npm|pnpm|yarn) (install|add|i)\b|pip install|brew install|uv add|\bnpx ", ("installs packages", "会安装依赖")),
    "keys": (r"api[ _-]?keys?\b|access token|secret key|API_KEY|密钥", ("asks for API keys", "会用到密钥")),
    "urls": (r"https?://", ("opens web links", "会访问网址")),
}
REQUIRED = ("id", "model", "category", "url", "author", "date", "title", "title_zh", "description", "description_zh")
# Other people's lists: discovery only, never linked.
AGGREGATORS = ("github.com/athemeroy/awesome-opus-5-5-videos", "github.com/yihui-dev/awesome-opus5-5-videos",
               "github.com/joeseesun/opus-video-prompts", "github.com/chuspeeism/awesome-opus-5-5-videos",
               "github.com/krillinai/awesome-opus-animation", "github.com/tripogrowthlab/awesome-opus-5-5-prompts",
               "github.com/opusvideo/awesome-claude-video", "github.com/ismoshushi/awesome-opus-video-skills",
               "skillry.dev", "youmind.com", "img.dsxzai.com")

T = {
    "en": {
        "back": "← Back to the list", "all_models": "← All models", "open_site": "▶ Open the Screening Room",
        "gallery": "Open in the gallery", "cases_n": "{n} cases", "sorted": "{n} cases, most saved first.",
        "original": "Original post ↗", "watch": "Watch the video ↗", "src_code": "Source code ↗", "live_demo": "Live demo ↗", "partial": "The author shared only part of this prompt.",
        "prompt_from": "Prompt posted in [this reply]({u}).", "prompt_repo": "Prompts are in the creator's [GitHub repository]({u}).", "remakes": "Also rendered from this prompt by",
        "tools": "Tools", "inputs": "Inputs", "effort": "Effort", "updated": "Last updated {d}.",
        "prompt_there": "prompt ↗", "from_models": "From video models", "from_code": "Full prompts", "from_posts": "Code-rendered",
        "jump": "Jump to", "written_here": "Written for this list to show the syntax; results will vary.",
        "check": "Read before pasting into an agent: this prompt {x}.",
        "how_to": "How to prompt {m}", "formula": "Formula", "do": "Do", "avoid": "Avoid", "official": "Official guide",
        "syntax_examples": "Syntax examples", "open_prompts": "Copy-ready prompts from official sources",
        "community": "Community cases ({n})", "see_more": "All {n} in {c} →", "latest": "Latest",
        "released": "Released", "status": "Status", "access": "Where to use", "pricing": "Pricing",
        "length": "Clip length", "resolution": "Resolution", "audio": "Sound", "modes": "Inputs", "best": "Best at",
        "model": "Model", "cases": "Cases", "vendor": "By",
        "maker": "maker demo", "see_more_mix": "All in {c}: {n} cases + {o} official samples →",
        "see_cases_mix": "See all in the gallery: {n} cases + {o} official samples",
    },
    "zh": {
        "back": "← 返回首页", "all_models": "← 全部模型", "open_site": "▶ 打开放映厅（在线画廊）", "gallery": "在画廊里打开",
        "cases_n": "{n} 个案例", "sorted": "共 {n} 个，按收藏数排序。", "original": "原帖 ↗", "watch": "观看视频 ↗", "src_code": "源码 ↗", "live_demo": "在线体验 ↗",
        "partial": "作者只公开了这条提示词的一部分。", "prompt_from": "提示词发在[这条回复]({u})里。",
        "prompt_repo": "提示词在作者的 [GitHub 仓库]({u})里。",
        "remakes": "用同一条提示词做过的还有", "tools": "工具", "inputs": "素材", "effort": "推理强度", "updated": "最后更新于 {d}。",
        "prompt_there": "提示词 ↗", "from_models": "视频生成模型做的", "from_code": "完整提示词", "from_posts": "代码成片", "jump": "跳到",
        "written_here": "本站按官方写法写的语法示例，效果因次而异。",
        "check": "交给 Agent 运行前先看一眼：这条提示词{x}。", "how_to": "{m} 提示词怎么写", "formula": "公式",
        "do": "要这样写", "avoid": "别这样写", "official": "官方提示指南", "syntax_examples": "写法示例",
        "open_prompts": "官方公开、可直接复制的提示词", "community": "社区案例（{n}）", "see_more": "{c} 全部 {n} 条 →",
        "latest": "最新版本", "released": "发布时间", "status": "状态", "access": "哪里能用", "pricing": "价格", "length": "单条时长",
        "resolution": "分辨率", "audio": "声音", "modes": "输入方式", "best": "最擅长", "model": "模型", "cases": "案例",
        "vendor": "厂商",
        "maker": "厂商演示", "see_more_mix": "{c}全部：{n} 个案例 + {o} 条官方示例 →",
        "see_cases_mix": "在画廊里看全部：{n} 个案例 + {o} 条官方示例",
    },
}


def fail(msg):
    sys.exit(f"build error: {msg}")


def read_yaml(path):
    return yaml.safe_load(path.read_text()) or {}


def rank_within_platform(entries):
    """Where each case stands among cases from the same platform, 0 to 1.

    Raw saves are not comparable: a Bilibili video collects many times more than a post on X.
    """
    groups = {}
    for e in entries:
        groups.setdefault(e.get("platform"), []).append(e)
    for group in groups.values():
        def raw(e):
            m = e.get("metrics") or {}
            return (m.get("bookmarks") or 0, m.get("likes") or 0, m.get("views") or 0, e["id"])
        for i, e in enumerate(sorted(group, key=raw)):
            e["_pop"] = round((i + 0.5) / len(group), 4)


def tidy_zh(node, chinese=False):
    """Folded YAML joins Chinese lines with a space; drop it in our own Chinese text (never in prompts)."""
    if isinstance(node, dict):
        return {k: v if str(k).startswith("prompt") and k != "prompt_guide" else tidy_zh(v, chinese or k == "zh" or str(k).endswith("_zh"))
                for k, v in node.items()}
    if isinstance(node, list):
        return [tidy_zh(x, chinese) for x in node]
    return tight(node) if chinese and isinstance(node, str) else node


def load():
    entries, open_sets = [], []
    for path in sorted((DATA / "cases").glob("*.yaml")):
        for e in tidy_zh(read_yaml(path).get("entries") or []):
            e["_file"] = path.name
            entries.append(e)
    for path in sorted((DATA / "open").glob("*.yaml")):
        s = tidy_zh(read_yaml(path))
        s["_file"] = path.name
        open_sets.append(s)
    rank_within_platform(entries)
    for e in entries:
        m = e.get("media") or {}
        if m.get("width") and m.get("height") and m["height"] >= m["width"] * 1.6 and "vertical" not in (e.get("techniques") or []):
            e["techniques"] = [*(e.get("techniques") or []), "vertical"]
    models = tidy_zh(read_yaml(DATA / "models.yaml")["models"])
    specs = read_yaml(DATA / "specs.yaml").get("specs") or {} if (DATA / "specs.yaml").exists() else {}
    for m in models:
        m["engine"] = "code" if m.get("group") == "code" else "generate"
        m["num"] = {k: v for k, v in (specs.get(m["slug"]) or {}).items() if v is not None}
    return {
        "tax": tidy_zh(read_yaml(DATA / "taxonomy.yaml")),
        "models": models,
        "entries": entries,
        "open": open_sets,
        "craft": tidy_zh(read_yaml(DATA / "craft.yaml")),
        "toolkit": tidy_zh(read_yaml(DATA / "toolkit.yaml")),
        "featured": tidy_zh(read_yaml(DATA / "featured.yaml")),
        "templates": tidy_zh(read_yaml(DATA / "templates.yaml")),
        "moves": tidy_zh(read_yaml(DATA / "moves.yaml")),
        "remix": read_yaml(DATA / "remix.yaml").get("prompts") or [],
        "specs": specs,
        "resources": tidy_zh(read_yaml(DATA / "resources.yaml")),
    }


NUM_SPECS = {"max_seconds": float, "max_height": int, "audio": bool, "open_weights": bool,
             "price_per_second_usd": float, "max_ref_images": int, "lip_sync": bool, "video_to_video": bool}


def mostly_chinese(text):
    return sum("\u3400" <= c <= "\u9fff" for c in text) > 0.3 * len(text)


def validate(d):
    models = {m["slug"]: m for m in d["models"]}
    if len(models) != len(d["models"]):
        fail("duplicate model slug")
    for slug, spec in d["specs"].items():
        if slug not in models:
            fail(f"specs: unknown model {slug}")
        for k, v in (spec or {}).items():
            if k not in NUM_SPECS:
                fail(f"specs {slug}: unknown field {k}")
            if v is not None and not (isinstance(v, bool) if NUM_SPECS[k] is bool else isinstance(v, (int, float)) and not isinstance(v, bool)):
                fail(f"specs {slug}: {k} must be {NUM_SPECS[k].__name__}")
    cats = {c["slug"] for c in d["tax"]["categories"]}
    for c in d["tax"]["categories"]:
        if "️" in c["emoji"]:
            fail(f"category {c['slug']}: emoji contains U+FE0F")
    for m in d["models"]:
        for k in ("slug", "name", "vendor", "group", "version", "status", "best", "best_zh", "summary", "summary_zh"):
            if not str(m.get(k) or "").strip():
                fail(f"model {m.get('slug')} missing {k}")
        if m["group"] not in MODEL_GROUPS:
            fail(f"model {m['slug']}: unknown group {m['group']}")
        if m["status"] not in STATUS:
            fail(f"model {m['slug']}: unknown status {m['status']}")
        if not all(isinstance(a, str) and a for a in m.get("maker_accounts") or []):
            fail(f"model {m['slug']}: maker_accounts must be a list of account names")
        for x in (m.get("specs") or {}).get("modes") or []:
            if x not in d["tax"]["modes"]:
                fail(f"model {m['slug']}: unknown mode {x}")
    ids, urls = {}, {}
    for e in d["entries"]:
        where = f"{e['_file']}:{e.get('id')}"
        for k in REQUIRED:
            if not str(e.get(k) or "").strip():
                fail(f"{where} missing {k}")
        if e["model"] not in models:
            fail(f"{where} unknown model {e['model']}")
        if any(m not in models or m == e["model"] for m in e.get("also") or []):
            fail(f"{where} has a bad also list")
        if e["category"] not in cats:
            fail(f"{where} unknown category {e['category']}")
        if e["id"] in ids:
            fail(f"duplicate id {e['id']} ({ids[e['id']]} and {e['_file']})")
        ids[e["id"]] = e["_file"]
        key = canonical_url(e["url"])
        if key in urls:
            fail(f"duplicate url {e['url']} ({urls[key]} and {e['id']})")
        urls[key] = e["id"]
        if e.get("kind") and e["kind"] not in KINDS:
            fail(f"{where} unknown kind {e['kind']}")
        for k, table_ in (("tools", TOOLS), ("inputs", INPUTS)):
            for v in e.get(k) or []:
                if v not in table_:
                    fail(f"{where} unknown {k} value {v}")
        for k in ("styles", "techniques"):
            for v in e.get(k) or []:
                if v not in d["tax"][k]:
                    fail(f"{where} unknown {k} value {v}")
        if e.get("mode") and e["mode"] not in d["tax"]["modes"]:
            fail(f"{where} unknown mode {e['mode']}")
        if e.get("access", "none") not in d["tax"]["access"]:
            fail(f"{where} unknown access {e.get('access')}")
        if e.get("prompt"):
            lang = e.get("prompt_lang")
            if not lang:
                fail(f"{where} has a prompt but no prompt_lang")
            if lang != "zh" and not (e.get("prompt_zh") or "").strip():
                fail(f"{where} needs prompt_zh")
            if lang != "en" and not (e.get("prompt_en") or "").strip():
                fail(f"{where} needs prompt_en")
            if e.get("access") not in ("full", "partial"):
                fail(f"{where} has a prompt but access is {e.get('access')}")
        elif e.get("access") == "full":
            fail(f"{where} says the full prompt is here but has none")
        for k in ("posted_chars", "posted_lang"):
            if k in e and (e.get("prompt") or e.get("access") != "post"):
                fail(f"{where} {k} describes a prompt left in the creator's post, so it needs access: post and no stored prompt")
        if e.get("posted_lang") and e["posted_lang"] not in LANGS:
            fail(f"{where} unknown posted_lang {e['posted_lang']}")
        if is_aggregator(e["url"]):
            fail(f"{where} links an aggregator")
        for k in ("code_url", "demo_url"):
            if e.get(k) and (not str(e[k]).startswith("https://") or is_aggregator(e[k])):
                fail(f"{where} has a bad {k}")
    for s in d["open"]:
        for k in ("model", "source_name", "source_url", "license", "license_url"):
            if not str(s.get(k) or "").strip():
                fail(f"open/{s['_file']} missing {k}")
        if s["model"] not in models:
            fail(f"open/{s['_file']} unknown model {s['model']}")
        if s.get("license") != "CC-BY-4.0" and not (ROOT / "data" / "licenses" / (s["_file"][:-5] + ".txt")).exists():
            fail(f"open/{s['_file']} has no licence copy; run uv run scripts/sync_licenses.py")
        for p in s.get("prompts") or []:
            for k in ("id", "title", "title_zh", "prompt", "category"):
                if not str(p.get(k) or "").strip():
                    fail(f"open/{s['_file']} prompt missing {k}")
            if p.get("mode") and p["mode"] not in d["tax"]["modes"]:
                fail(f"open/{s['_file']}:{p['id']} unknown mode {p['mode']}")
            if mostly_chinese(p["prompt"]) and not str(p.get("prompt_en") or "").strip():
                fail(f"open/{s['_file']}:{p['id']} is in Chinese and needs prompt_en")
            if p["id"] in ids:
                fail(f"duplicate id {p['id']}")
            ids[p["id"]] = s["_file"]
            if p["category"] not in cats:
                fail(f"open/{s['_file']}:{p['id']} unknown category {p['category']}")
            for k in ("styles", "techniques"):
                for v in p.get(k) or []:
                    if v not in d["tax"][k]:
                        fail(f"open/{s['_file']}:{p['id']} unknown {k} value {v}")
            clip = p.get("clip")
            if clip:
                for k in ("video", "from", "license"):
                    if not str(clip.get(k) or "").strip():
                        fail(f"open/{s['_file']}:{p['id']} clip missing {k}")
                for k in ("video", "poster", "from"):
                    if clip.get(k) and not str(clip[k]).startswith("https://"):
                        fail(f"open/{s['_file']}:{p['id']} clip {k} must be https")
    for g in d["resources"]["groups"]:
        for r in g["entries"]:
            if is_aggregator(r["url"]):
                fail(f"resource {r['name']} links an aggregator")
    for x in d["templates"]["templates"]:
        for k in ("id", "title", "title_zh", "category", "use", "use_zh", "template", "template_zh", "tip", "tip_zh", "models"):
            if not x.get(k):
                fail(f"template {x.get('id')} missing {k}")
        if x["category"] not in cats or any(m not in models for m in x["models"]) or any(v not in d["tax"]["techniques"] for v in x.get("techniques") or []):
            fail(f"template {x['id']} has an unknown category, model or technique")
        unknown = [i for i in x.get("examples") or [] if i not in ids]
        if unknown:
            fail(f"template {x['id']}: unknown example ids {unknown}")
    seen = set()
    for x in d["moves"]["moves"]:
        for k in ("id", "family", "name", "name_zh", "what", "what_zh", "say", "say_zh", "q"):
            if not x.get(k):
                fail(f"move {x.get('id')} missing {k}")
        if not all(isinstance(w, str) and w for w in x.get("skip") or []):
            fail(f"move {x['id']}: skip must be a list of phrases")
        if x["family"] not in d["moves"]["families"] or x["id"] in seen:
            fail(f"move {x['id']} has an unknown family or a repeated id")
        seen.add(x["id"])
    by_id = {e["id"]: e for e in d["entries"]}
    for x in d["remix"]:
        e = by_id.get(x.get("id"))
        if not e or not x.get("en") or not x.get("zh"):
            fail(f"remix {x.get('id')} has no matching case or is missing en/zh")
        if e.get("access") == "full":
            fail(f"remix {x['id']}: the case already has the creator's own prompt")
    if len({x["id"] for x in d["remix"]}) != len(d["remix"]):
        fail("remix.yaml repeats an id")
    missing = [h for h in d["featured"]["hero"] + list((d["featured"].get("covers") or {}).values()) + (d["featured"].get("banner") or []) + (d["featured"].get("plain_covers") or []) if h not in ids]
    if missing:
        fail(f"featured.yaml: unknown case ids {missing}")


def canonical_url(url):
    p = urlparse(url.strip())
    host = p.netloc.lower().removeprefix("www.").removeprefix("mobile.")
    host = "x.com" if host == "twitter.com" else host
    path = p.path.rstrip("/")
    if host == "x.com":
        m = re.search(r"/status/(\d+)", path)
        if m:
            return f"x:{m.group(1)}"
    # A text-fragment link points at one item on a page, so two items on one page are two URLs.
    part = f"#{p.fragment}" if p.fragment.startswith(":~:text=") else ""
    return f"{host}{path}{'?' + p.query if p.query else ''}{part}"


def is_aggregator(url):
    p = urlparse(url.lower())
    path = p.netloc.removeprefix("www.") + p.path.rstrip("/")
    return any(path == a or path.startswith(a + "/") or p.netloc.endswith(a) for a in AGGREGATORS)


# ---------- helpers ----------

def pick(obj, key, lang):
    return (obj.get(f"{key}_zh") if lang == "zh" else None) or obj.get(key) or ""


def fmt_n(n):
    n = int(n or 0)
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M".replace(".0M", "M")
    if n >= 1000:
        return f"{n / 1000:.1f}k".replace(".0k", "k")
    return str(n)


def score(e):
    m = e.get("metrics") or {}
    return (m.get("bookmarks") or 0, m.get("likes") or 0, m.get("views") or 0, str(e.get("date")), e["id"])


def taste(e):
    return (1 if e.get("pick") else 0, e.get("quality") or 0, e.get("_pop") or 0) + score(e)


def esc(s):
    return html.escape(str(s or ""), quote=True)


def listing(lang, items):
    return ("、" if lang == "zh" else ", ").join(items)


def tight(text):
    """No space after full-width punctuation when Chinese carries on."""
    return re.sub(r"([。，；：！？]) +(?=[\u3400-\u9fff“‘（【《])", r"\1", text)


def md_safe(text):
    """Data text such as <S> or <d> must stay text on GitHub, which would read it as a tag. Code stays as written."""
    def escape(plain):
        parts = re.split(r"(`[^`\n]*`)", plain)
        return "".join(x if i % 2 else TAGLIKE.sub(tag, x) for i, x in enumerate(parts))

    def tag(m):
        name = m.group(1).lower()
        return m.group(0) if name in HTML_TAGS or name.startswith("http") else "&lt;" + m.group(0)[1:]

    out, last = [], 0
    for block in FENCE.finditer(text):
        out += [escape(text[last:block.start()]), block.group(0)]
        last = block.end()
    return "".join(out) + escape(text[last:])


FENCE = re.compile(r"^[ \t]*(?P<ticks>`{3,})[^\n]*\n.*?^[ \t]*(?P=ticks)[ \t]*$", re.M | re.S)
TAGLIKE = re.compile(r"</?([A-Za-z][\w:-]*)(?=[\s/>])")
HTML_TAGS = {"a", "br", "b", "i", "em", "strong", "sub", "sup", "img", "table", "tr", "td", "th", "tbody", "thead",
             "div", "p", "details", "summary", "video", "source", "picture", "kbd", "code", "pre", "span", "h1", "h2", "h3"}


def fence(text):
    ticks = "```"
    while ticks in text:
        ticks += "`"
    return f"{ticks}text\n{text.rstrip()}\n{ticks}"


def cell(text):
    return str(text or "").replace("|", "\\|").replace("\n", " ")


def anchor(text):
    a = text.strip().lower()
    a = re.sub(r"[^\w\- 一-鿿]", "", a)
    return a.replace(" ", "-")


class Anchors:
    """GitHub suffixes repeated headings with -1, -2, ... per page."""

    def __init__(self):
        self.seen = Counter()

    def take(self, heading):
        base = anchor(heading)
        n = self.seen[base]
        self.seen[base] += 1
        return f"{base}-{n}" if n else base


def rel(src, dst):
    return posixpath.relpath(dst, posixpath.dirname(src) or ".")


def page(kind, slug="", lang="en"):
    prefix = "" if lang == "en" else "zh-CN/"
    if kind == "readme":
        return "README.md" if lang == "en" else "README.zh-CN.md"
    return {"model": f"{prefix}models/{slug}.md", "category": f"{prefix}prompts/{slug}.md",
            "guide": f"{prefix}guide/{slug}.md"}[kind]


def lang_switch(src, other, lang):
    return (f"**English** · [简体中文]({rel(src, other)})" if lang == "en"
            else f"[English]({rel(src, other)}) · **简体中文**")


def gallery(lang, **params):
    q = dict(params)
    if lang == "zh":
        q["lang"] = "zh"
    return SITE_URL + ("?" + "&".join(f"{k}={quote(str(v))}" for k, v in q.items()) if q else "")


def byline(e):
    """'@handle' only where there is a handle: YouTube, Bilibili and web entries otherwise carry display names."""
    plat = e.get("platform", "x")
    if plat == "reddit":
        return f"u/{e['author']}"
    if e.get("handle"):
        return f"@{e['handle']}"
    return f"@{e['author']}" if plat in ("x", "linuxdo") else e["author"]


def author_link(e):
    plat = e.get("platform", "x")
    if plat == "x":
        return f"[@{e['author']}](https://x.com/{e['author']})"
    if plat == "youtube" and e.get("handle"):
        return f"[@{e['handle']}](https://www.youtube.com/@{quote(e['handle'])}) (YouTube)"
    return f"{byline(e)} ({PLATFORMS.get(plat, plat)})"


def one(label):
    """"1 cases" and "1 official samples" read as singular."""
    return re.sub(r"\b1 (official sample|case)s\b", r"1 \1", label)


def is_maker(d, e):
    """A demo posted by the company that makes the model."""
    accounts = d["model_by_slug"][e["model"]].get("maker_accounts") or []
    return (e.get("author") or "").lower() in {a.lower() for a in accounts}


ICON = '<link rel="icon" href="data:image/svg+xml,<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 64 64\'><rect width=\'64\' height=\'64\' rx=\'14\' fill=\'%230b0a09\'/><circle cx=\'32\' cy=\'32\' r=\'11\' fill=\'%23ff5b35\'/></svg>">'


def page_title(m, lang):
    zh = m.get("name_zh") if lang == "zh" else None
    if not zh:
        return m["name"]
    return zh if m["name"] in zh or "（" in zh else f"{zh}（{m['name']}）"


def model_name(m, lang):
    return m["name_zh"] if lang == "zh" and m.get("name_zh") else m["name"]


def with_version(name, version):
    """'Utopai X' + 'X' stays 'Utopai X'; 'HyperFlow H3' + 'H3 Flash' gives 'HyperFlow H3 Flash';
    'Hailuo (MiniMax H3)' + 'H3' stays as it is; 'Luma Ray' + 'Ray3.2' gives 'Luma Ray3.2'."""
    words = str(version or "").split()
    flat = lambda text: " " + " ".join(re.sub(r"[()（）\[\]-]+", " ", text).split()) + " "
    if not words or flat(" ".join(words)) in flat(name):
        return name
    parts = name.split()
    if parts[-1] == words[0]:
        words = words[1:]
    elif words[0].startswith(parts[-1]) and re.match(r"[-\d]", words[0][len(parts[-1]):]):
        parts = parts[:-1]
    return " ".join([*parts, *words])


def model_label(d, e, lang="en"):
    m = d["model_by_slug"][e["model"]]
    name = m.get("short_zh") if lang == "zh" and m.get("short_zh") else m.get("short") or m["name"]
    return with_version(name, e.get("version"))


def meta_line(d, e, lang):
    m = e.get("metrics") or {}
    bits = [author_link(e), str(e["date"])[:10], f"**{model_label(d, e, lang)}**"]
    if is_maker(d, e):
        bits.append(T[lang]["maker"])
    if m.get("bookmarks"):
        bits.append(f"🔖 {fmt_n(m['bookmarks'])}")
    elif m.get("likes"):
        bits.append(f"♥ {fmt_n(m['likes'])}")
    if m.get("views"):
        bits.append(f"▶ {fmt_n(m['views'])}")
    if e.get("kind"):
        bits.append(f"`{KINDS[e['kind']][1 if lang == 'zh' else 0]}`")
    tools = [TOOLS[t] for t in e.get("tools") or [] if t not in ("claude-code", "claude-app")]
    if tools:
        bits.append(" · ".join(tools[:4]))
    return " · ".join(bits)


def card(d, e, lang, title_link, with_desc=True):
    title = pick(e, "title", lang)
    m = e.get("metrics") or {}
    media = e.get("media") or {}
    parts = []
    if media.get("thumb") and not media.get("dark"):
        portrait = (media.get("height") or 0) > (media.get("width") or 0) * 1.05
        img = f'<a href="{esc(e["url"])}"><img src="{esc(sized(media["thumb"]))}" alt="{esc(title)}" width="{"52%" if portrait else "100%"}"></a>'
        parts.append(f'<p align="center">{img}</p>' if portrait else f"{img}<br>")
    sub = [model_label(d, e, lang), ("u/" if e.get("platform") == "reddit" else "@") + e["author"]]
    if m.get("bookmarks"):
        sub.append(f"🔖 {fmt_n(m['bookmarks'])}")
    elif m.get("likes"):
        sub.append(f"♥ {fmt_n(m['likes'])}")
    there = f' · <a href="{esc(e.get("prompt_url") or e["url"])}">{T[lang]["prompt_there"]}</a>' if e.get("access") == "post" else ""
    parts.append(f'<b><a href="{esc(title_link)}">{esc(title)}</a></b><br><sub>{esc(" · ".join(sub))}{there}</sub>')
    if with_desc:
        parts.append(f"<br>{esc(pick(e, 'description', lang))}")
    return f'<td width="{100 // COLUMNS}%" valign="top">{"".join(parts)}</td>'


def table(cells, columns=COLUMNS):
    rows = []
    for i in range(0, len(cells), columns):
        row = cells[i:i + columns]
        row += [f'<td width="{100 // columns}%"></td>'] * (columns - len(row))
        rows.append("<tr>\n" + "".join(row) + "\n</tr>")
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def diverse(entries, n, per_model=3, per_category=3, landscape_only=False, skip=()):
    out, mc, cc = [], Counter(), Counter()
    for e in entries:
        media = e.get("media") or {}
        if not media.get("thumb") or media.get("dark"):
            continue
        if landscape_only and not (media.get("width") and media.get("height") and 1.6 <= media["width"] / media["height"] <= 1.95):
            continue  # even rows on GitHub
        if e["id"] in skip:
            continue
        if mc[e["model"]] >= per_model or cc[e["category"]] >= per_category:
            continue
        out.append(e)
        mc[e["model"]] += 1
        cc[e["category"]] += 1
        if len(out) == n:
            break
    return out


def translation(e, lang):
    """The one translation worth showing next to the original on a page in `lang`."""
    src = e.get("prompt_lang")
    if src == "zh":
        return e.get("prompt_en"), "English translation"
    if lang == "zh" or src == "en":
        return e.get("prompt_zh"), "中文译文"
    return e.get("prompt_en"), "English translation"


# ---------- cases ----------

def category_entries(d, slug):
    return sorted((e for e in d["entries"] if e["category"] == slug), key=score, reverse=True)


def category_groups(d, slug):
    """Cards from video models, then code-rendered cards without a prompt here, then full prompt blocks."""
    es = category_entries(d, slug)
    engine = {m["slug"]: m["engine"] for m in d["models"]}
    shots = [e for e in es if engine[e["model"]] == "generate" and not e.get("prompt")]
    posts = [e for e in es if engine[e["model"]] == "code" and not e.get("prompt")]
    full = [e for e in es if e.get("prompt")]
    return shots, posts, full


def category_headings(d, slug, lang):
    t = T[lang]
    shots, posts, full = category_groups(d, slug)
    return [h for h, group in ((t["from_models"], shots), (t["from_posts"], posts), (t["from_code"], full)) if group]


def compute_anchors(d):
    anchors = {}
    for lang in ("en", "zh"):
        for c in d["tax"]["categories"]:
            taker = Anchors()
            taker.take(f"{c['emoji']} {pick(c, 'title', lang)}")
            for heading in category_headings(d, c["slug"], lang):
                taker.take(heading)
            for e in category_groups(d, c["slug"])[2]:
                anchors[(lang, e["id"])] = taker.take(pick(e, "title", lang))
    d["anchors"] = anchors


def detail_link(d, e, lang, src):
    """Where a card title goes: the full prompt on its category page when we have it, else the gallery."""
    if e.get("prompt"):
        return f"{rel(src, page('category', e['category'], lang))}#{d['anchors'][(lang, e['id'])]}"
    return gallery(lang, p=e["id"])


def render_category(d, c, lang, today):
    t = T[lang]
    src = page("category", c["slug"], lang)
    other = page("category", c["slug"], "zh" if lang == "en" else "en")
    shots, posts, full = category_groups(d, c["slug"])
    n = len(shots) + len(posts) + len(full)
    L = [f"# {c['emoji']} {pick(c, 'title', lang)}\n",
         f"[{t['back']}]({rel(src, page('readme', lang=lang))}) · {lang_switch(src, other, lang)} · "
         f"[{t['gallery']}]({gallery(lang, c=c['slug'])})\n",
         pick(c, "description", lang) + ("" if lang == "zh" else " ") + t["sorted"].format(n=n) + "\n"]
    heads = category_headings(d, c["slug"], lang)
    if len(heads) > 1:
        L.append(f"{t['jump']}: " + " · ".join(f"[{h}](#{anchor(h)})" for h in heads) + "\n")
    engine_of = {m["slug"]: m["engine"] for m in d["models"]}
    for head, group, engine in ((t["from_models"], shots, "generate"), (t["from_posts"], posts, "code")):
        if group:
            L.append(f"## {head}\n")
            L.append(table([card(d, e, lang, detail_link(d, e, lang, src)) for e in group[:PER_CATEGORY]]) + "\n")
            if len(group) > PER_CATEGORY:
                total = sum(1 for e in category_entries(d, c["slug"]) if engine_of[e["model"]] == engine)
                label = one(t["see_more"].format(n=total, c=pick(c, "title", lang)))
                L.append(f"[{label}]({gallery(lang, c=c['slug'], e=engine)})\n")
    if full:
        L.append(f"## {t['from_code']}\n")
        for e in full:
            L.extend(prompt_block(d, e, lang))
    L.append(f"<sub>{t['updated'].format(d=today)}</sub>\n")
    return "\n".join(L)


def checks(e):
    text = "\n".join(e.get(k) or "" for k in ("prompt", "prompt_en"))
    return [k for k, (rx, _) in CHECKS.items() if re.search(rx, text, re.I)]


def prompt_block(d, e, lang):
    t = T[lang]
    title = pick(e, "title", lang)
    media = e.get("media") or {}
    L = [f"### {title}\n"]
    if media.get("thumb") and not media.get("dark"):
        L.append(f'<a href="{esc(e["url"])}"><img src="{esc(sized(media["thumb"]))}" alt="{esc(title)}" width="480"></a>\n')
    L.append(meta_line(d, e, lang) + "\n")
    L.append(pick(e, "description", lang) + "\n")
    if e.get("partial"):
        L.append(f"> {t['partial']}\n")
    if checks(e):
        names = [CHECKS[k][1][1 if lang == "zh" else 0] for k in checks(e)]
        L.append(f"> ⚠ {t['check'].format(x=('、' if lang == 'zh' else ', ').join(names))}\n")
    L.append(fence(e["prompt"]) + "\n")
    tr, label = translation(e, lang)
    if tr:
        L.append(f"<details><summary>{label}</summary>\n\n{fence(tr)}\n\n</details>\n")
    extras = []
    if e.get("inputs") and e["inputs"] != ["none"]:
        extras.append(f"{t['inputs']}: " + ", ".join(INPUTS[i][1 if lang == "zh" else 0] for i in e["inputs"]))
    if e.get("effort"):
        extras.append(f"{t['effort']}: {e['effort']}")
    if pick(e, "note", lang):
        extras.append(pick(e, "note", lang))
    if extras:
        L.append("<sub>" + esc(" · ".join(extras)) + "</sub>\n")
    if e.get("remakes"):
        who = ", ".join(f"[@{r['author']}]({r['url']})" for r in e["remakes"][:12])
        more = f" +{len(e['remakes']) - 12}" if len(e["remakes"]) > 12 else ""
        L.append(f"<sub>{t['remakes']}: {who}{more}</sub>\n")
    links = [f"[{t['original']}]({e['url']})"]
    if e.get("watch_url"):
        links.append(f"[{t['watch']}]({e['watch_url']})")
    for k, label in (("code_url", "src_code"), ("demo_url", "live_demo")):
        if e.get(k):
            links.append(f"[{t[label]}]({e[k]})")
    if e.get("prompt_url") and e["prompt_url"] != e["url"]:
        repo = e["prompt_url"].startswith("https://github.com/")
        links.append(t["prompt_repo" if repo else "prompt_from"].format(u=e["prompt_url"]))
    L.append(" · ".join(links) + "\n")
    L.append("---\n")
    return L


# ---------- models ----------

def model_cases(d, slug):
    """Cases made with the model, side-by-sides that include it after its own."""
    return sorted((e for e in d["entries"] if slug == e["model"] or slug in (e.get("also") or [])),
                  key=lambda e: (e["model"] == slug, taste(e)), reverse=True)


def official_count(d, slug, category=None):
    """Official samples the gallery shows next to the cases."""
    return sum(1 for _, p in open_prompts(d, slug) if category in (None, p["category"]))


def open_prompts(d, slug=None):
    for s in d["open"]:
        if slug is None or s["model"] == slug:
            for p in s.get("prompts") or []:
                yield s, p


def official_translation(p, lang):
    """An official prompt stays in its original words; readers of the other language get a folded translation."""
    if lang == "zh":
        return p.get("prompt_zh"), "中文译文"
    return p.get("prompt_en"), "English translation"


def render_open_block(s, p, lang):
    L = [f"### {pick(p, 'title', lang)}\n"]
    if pick(p, "note", lang):
        L.append(pick(p, "note", lang) + "\n")
    L.append(fence(p["prompt"]) + "\n")
    extra, label = official_translation(p, lang)
    if extra:
        L.append(f"<details><summary>{label}</summary>\n\n{fence(extra)}\n\n</details>\n")
    change = f" · {pick(s, 'change_note', lang)}" if pick(s, "change_note", lang) else ""
    clip = p.get("clip")
    sample = f" · [▶ {'官方样片' if lang == 'zh' else 'Sample clip'}]({clip['video']})" if clip else ""
    L.append(f"<sub>[{s['source_name']}]({p.get('url') or s['source_url']}) · [{s['license']}]({s['license_url']}){change}{sample}</sub>\n")
    return L


def spec_rows(d, m, lang):
    t = T[lang]
    s = m.get("specs") or {}
    modes = listing(lang, (d["tax"]["modes"][x][lang] for x in s.get("modes") or []))
    rows = [(t["latest"], m["version"]), (t["released"], m.get("released")),
            (t["status"], STATUS[m["status"]][1 if lang == "zh" else 0]), (t["vendor"], pick(m, "vendor", lang)),
            (t["access"], pick(m, "access", lang)), (t["pricing"], pick(m, "pricing", lang))]
    if m["engine"] == "generate":
        rows += [(t["length"], pick(s, "duration", lang)), (t["resolution"], pick(s, "resolution", lang)),
                 (t["audio"], pick(s, "audio", lang)), (t["modes"], modes)]
    return "\n".join(["| | |", "|---|---|"] + [f"| **{k}** | {cell(v) or '—'} |" for k, v in rows])


def render_model(d, m, lang, today):
    t = T[lang]
    src = page("model", m["slug"], lang)
    other = page("model", m["slug"], "zh" if lang == "en" else "en")
    cases = model_cases(d, m["slug"])
    name = model_name(m, lang)
    title = page_title(m, lang) if lang == "zh" and m.get("name_zh") else name
    L = [f"# {title}\n",
         f"[{t['all_models']}]({rel(src, page('readme', lang=lang))}) · {lang_switch(src, other, lang)} · "
         f"[{t['gallery']}]({gallery(lang, m=m['slug'])})\n",
         f"> {pick(m, 'summary', lang)}\n",
         spec_rows(d, m, lang) + "\n"]
    if pick(m, "notes", lang):
        L.append(pick(m, "notes", lang) + "\n")
    g = m.get("prompt_guide") or {}
    if g:
        L.append(f"## {t['how_to'].format(m=name)}\n")
        if pick(g, "formula", lang):
            L.append(f"**{t['formula']}**\n\n{fence(pick(g, 'formula', lang))}\n")
        for key, label in (("tips", t["do"]), ("avoid", t["avoid"])):
            if g.get(key):
                L.append(f"**{label}**\n")
                L.extend(f"- {pick(x, 'text', lang)}" for x in g[key])
                L.append("")
        if pick(g, "short", lang) and not any(g.get(k) for k in ("formula", "tips", "avoid", "examples")):
            L.append(pick(g, "short", lang) + "\n")
        if g.get("examples"):
            L.append(f"### {t['syntax_examples']}\n")
            L.append(t["written_here"] + "\n")
            for x in g["examples"]:
                if pick(x, "note", lang):
                    L.append(f"**{pick(x, 'note', lang)}**\n")
                L.append(fence(x["prompt"]) + "\n")
    links = m.get("links") or {}
    ref = []
    if links.get("guide"):
        ref.append(f"[{t['official']} ↗]({links['guide']})")
    if links.get("official"):
        ref.append(f"[{m['name']} ↗]({links['official']})")
    if ref:
        L.append(" · ".join(ref) + "\n")
    opens = list(open_prompts(d, m["slug"]))
    if opens:
        L.append('<a id="official-prompts"></a>\n')
        L.append(f"## {t['open_prompts']}\n")
        for s, p in opens:
            L.extend(render_open_block(s, p, lang))
    if cases:
        L.append(f"## {t['community'].format(n=len(cases))}\n")
        for c in d["tax"]["categories"]:
            group = [e for e in cases if e["category"] == c["slug"]]
            if not group:
                continue
            L.append(f"### {c['emoji']} {pick(c, 'title', lang)}\n")
            shown = group[:PER_SECTION]
            L.append(table([card(d, e, lang, detail_link(d, e, lang, src)) for e in shown]) + "\n")
            if len(group) > len(shown):
                more = official_count(d, m["slug"], c["slug"])
                label = one(t["see_more_mix" if more else "see_more"].format(n=len(group), o=more, c=pick(c, "title", lang)))
                L.append(f"[{label}]({gallery(lang, m=m['slug'], c=c['slug'])})\n")
    L.append(f"<sub>{t['updated'].format(d=today)}</sub>\n")
    return "\n".join(L)


# ---------- README ----------

README_T = {
    "en": {
        "tagline": "The screening room for AI video prompts: real work from every major model, each traced to the creator's own post.",
        "lead": ("**{n} cases · {c} creators · {all} models · {p} prompts to copy.** Video models (Seedance, Kling, Veo) generate "
                 "pixels; code-writing models (Claude, GPT, Gemini) draw every frame in code."),
        "models_h": "Pick a model", "models_intro": "Two ways to make AI video: models that generate pixels, and code-writing models that draw every frame. Numbers are cases in this collection.",
        "browse_h": "Browse by what you're making", "picks_h": "Editor's picks", "fresh_h": "Just in",
        "see_all": "▶ Search all {n} cases, watch previews and copy prompts on the site →",
        "by_category": "Full prompts from creators, by what you're making: ", "group_empty": "Profiles only, no case yet.",
        "tile_templates": "{n} fill-in templates", "tile_templates_sub": "Swap the [brackets] for your own words",
        "tile_moves": "{n} camera moves and shots", "tile_moves_sub": "Each with a line to paste into a prompt",
        "tile_compare": "Same prompt, many models", "tile_compare_sub": "See how the models differ",
        "fresh_intro": "The newest work, posted in the last few days.",
        "compare_h": "Same prompt, many models", "compare_intro": "One idea, several models side by side. The quickest way to feel how they differ.",
        "compare_all": "All side-by-side tests →",
        "picks_intro": "The most striking work in the collection, at most three per model.",
        "saved_h": "Most saved", "saved_intro": "Ranked by bookmarks on the original post, the best signal of \"I want to reuse this\". Work already shown above is left out.",
        "copy_h": "Copy-ready prompts", "templates_more": "{k} fill-in prompt templates →", "moves_more": "{k} camera moves and shot sizes, animated →",
        "copy_intro": "Full prompts, word for word from creators' own posts and from model makers' openly licensed guides.",
        "copy_there": " In [{k} more cases]({g}) the full prompt stays in the creator's own post; each card links straight to it.",
        "copy_remix": " Another {r} are [our own rewrites]({g}) from watching the video, marked as ours and untested.",
        "nano": ("**[More prompts, by model and scene, on Nano AI →](https://nanoai.run/ai-video-prompts)** Written by us, ready to "
                 "open with the settings filled in. Nano AI is our own video generator, and it charges credits."),
        "try": "Three to start with", "all_open": "All openly licensed official prompts →",
        "all_code": "Creator prompts by category →",
        "craft_h": "Prompting craft", "craft_intro": "Each model listens differently. The short version:",
        "craft_more": "All {k} models, plus shot sizes, light and sound →", "more_models": "Also here: ",
        "matrix_more": "Compare every model: length, resolution, sound, price →",
        "toolkit_more": "Directing code-rendered video: the director's toolkit →",
        "agent_h": "Use it from your agent",
        "agent_text": ("The whole collection is machine-readable: [`llms.txt`](llms.txt), "
                       "[`site/data.json`](site/data.json) (cases and models) and [`site/prompts.json`](site/prompts.json) "
                       "(full prompts). Or install the skill with `npx skills add {repo}` and ask your coding agent for "
                       "\"a video prompt like …\"."),
        "resources": "Tools, skills and guides", "guides_h": "Official prompting guides", "method_h": "How entries are collected", "rights_h": "Rights and takedown",
        "contrib_h": "Contributing",
        "method": [
            "Candidates come from X, YouTube, Reddit, Bilibili, LINUX DO and model makers' own pages. Other people's lists are used only to find original posts, never copied.",
            "Every case links the creator's own post. Author, date, metrics and preview are read from that post when the case is added; a weekly job reports previews that stop loading.",
            "Descriptions, tags and craft notes are written for this list. A full prompt appears only when the creator published it in their own post or an open license covers it; otherwise the card points you to the source.",
            "No deepfakes of real people, no lookalikes of copyrighted characters, nothing NSFW.",
            "Metrics are snapshots from the date in the footer. Previews stream from the original posts and are not re-hosted.",
        ],
        "rights": ("Prompts, videos and thumbnails belong to their creators and are cited with a link to the source. Official prompts keep "
                   "their own open licenses, named beside each one. The curation, descriptions, translations, model notes and toolkit are "
                   "released under [CC BY 4.0](LICENSE). If you are a creator and want your work removed or credited differently, "
                   "[open an issue]({repo}/issues/new?template=creator-request.yml) and it will be handled quickly."),
        "contrib": ("Made something worth adding? [Submit a case]({repo}/issues/new?template=suggest-prompt.yml) with the link to your post, "
                    "or read [the contributing guide](.github/contributing.md) and open a pull request."),
    },
    "zh": {
        "tagline": "AI 视频提示词放映厅：覆盖各大模型的真实作品，每一条都能追到作者本人的原帖。",
        "lead": ("**{n} 个案例 · {c} 位创作者 · {all} 个模型 · {p} 条可复制提示词。**视频模型（Seedance、可灵、Veo 等）直接生成画面；"
                 "代码模型（Claude、GPT、Gemini）写代码画出每一帧。"),
        "models_h": "按模型挑", "models_intro": "做 AI 视频有两条路：视频模型直接出画面；会写代码的模型写出程序，一帧帧画出来。数字是本站收录的案例数。",
        "see_all": "▶ 打开网站：搜全部 {n} 个案例、看预览、复制提示词 →",
        "by_category": "按题材看作者公开的完整提示词：", "group_empty": "只有档案，还没有案例。",
        "tile_templates": "{n} 个填空模板", "tile_templates_sub": "把【】换成你的内容就能用",
        "tile_moves": "{n} 种运镜与景别", "tile_moves_sub": "每种配一句能直接放进提示词的写法",
        "tile_compare": "同题多模型对比", "tile_compare_sub": "同一个创意，看各家差在哪",
        "browse_h": "按用途挑", "picks_h": "编辑精选", "fresh_h": "刚上新", "fresh_intro": "最近几天刚发出来的新作。", "picks_intro": "本站最好看的作品，每个模型最多三条。",
        "compare_h": "同题多模型对比", "compare_intro": "同一个创意，几个模型摆在一起出片，差别一眼就能看出来。", "compare_all": "全部对比案例 →",
        "saved_h": "收藏最多", "saved_intro": "按原帖收藏数排序。收藏数最能说明「我想拿来用」。上面出现过的作品不再重复。",
        "copy_h": "可直接复制的提示词", "templates_more": "{k} 个填空提示词模板 →", "moves_more": "{k} 种运镜与景别动画图鉴 →",
        "copy_intro": "完整提示词，逐字摘自作者本人的帖子，以及模型厂商开放授权的官方指南。",
        "copy_there": "还有 [{k} 个案例]({g})的完整提示词留在作者自己的帖子里，卡片直接链到那一条。",
        "copy_remix": "另外 {r} 条是[本站看片仿写]({g})，已标明、没实测过。",
        "nano": ("**[Nano AI 上还有一批按模型和场景分好的提示词 →](https://nanoai.run/zh/ai-video-prompts)** 都是我们自己写的，"
                 "点开就填好参数。Nano AI 是我们自己的视频生成器，生成要花积分。"),
        "try": "先试这三条", "all_open": "全部开放授权的官方提示词 →", "all_code": "按题材看创作者提示词 →",
        "craft_h": "提示词手法", "craft_intro": "每个模型吃提示词的方式不一样，最短版本：",
        "craft_more": "全部 {k} 个模型的写法，加上景别、光线和声音 →", "more_models": "另外还有：", "matrix_more": "全部模型对照：时长、分辨率、声音、价格 →",
        "toolkit_more": "用代码做视频的导演手册 →",
        "agent_h": "让你的 Agent 直接用",
        "agent_text": ("整个合集都能被程序读取：[`llms.txt`](llms.txt)、[`site/data.json`](site/data.json)（案例和模型）、"
                       "[`site/prompts.json`](site/prompts.json)（完整提示词）。也可以用 `npx skills add {repo}` 装 skill，"
                       "然后让编程 Agent「帮我找一个像……的视频提示词」。"),
        "resources": "工具、Skill 与教程", "guides_h": "官方提示词指南", "method_h": "收录方法", "rights_h": "版权与下架", "contrib_h": "参与贡献",
        "method": [
            "候选来自 X、YouTube、Reddit、B 站、LINUX DO 和模型厂商官方页面。别人的合集只用来找原帖，不抄内容。",
            "每个案例都链到作者本人的帖子；作者、日期、数据和预览图在收录时从原帖读取，每周有定时任务报告打不开的预览。",
            "说明、标签和手法笔记由本站撰写。只有作者在自己帖子里公开或开放协议覆盖时才放完整提示词，否则带你去原帖看。",
            "不收真人换脸、模仿版权角色和不适宜内容。",
            "收藏、浏览等数据是页脚日期那天的快照；预览视频直接从原帖加载，不转存。",
        ],
        "rights": ("提示词、视频和封面归原作者所有，这里引用并附原帖链接。官方提示词沿用各自的开放协议，逐条注明。整理、说明、译文、模型笔记和工具箱以 "
                   "[CC BY 4.0](LICENSE) 发布。如果你是作者，希望撤下作品或调整署名，请[提一个 issue]({repo}/issues/new?template=creator-request.yml)，会尽快处理。"),
        "contrib": ("做出了值得收录的东西？带上你的原帖链接[投稿一个案例]({repo}/issues/new?template=suggest-prompt.yml)，"
                    "或者看 [贡献指南](.github/contributing.zh-CN.md) 提 PR。"),
    },
}


def stats(d):
    creators = {(e.get("platform", "x"), e["author"].lower()) for e in d["entries"]}
    models = {e["model"] for e in d["entries"]} | {s["model"] for s in d["open"]}
    own, official = sum(1 for e in d["entries"] if e.get("prompt")), sum(1 for _ in open_prompts(d))
    return {"n": len(d["entries"]), "c": len(creators), "m": len(models), "all": len(d["models"]),
            "p": own + official, "pc": own, "po": official, "r": len(d["remix"]),
            "there": sum(1 for e in d["entries"] if e.get("access") == "post")}


def case_counts(entries):
    counts = Counter()
    for e in entries:
        counts.update({e["model"], *(e.get("also") or [])})
    return counts


def model_table(d, lang, group):
    t = T[lang]
    counts = case_counts(d["entries"])
    src = page("readme", lang=lang)
    everyone = sorted((m for m in d["models"] if m["group"] == group), key=lambda m: (-counts[m["slug"]], m["name"]))
    models = [m for m in everyone if counts[m["slug"]]]
    others = [m for m in everyone if not counts[m["slug"]]]
    if not models:
        return ""
    engine = "code" if group in ("code", "retired") else "generate"
    models, more = models[:MODELS_SHOWN], models[MODELS_SHOWN:]
    # a word joiner keeps GitHub from breaking the two-character heading over two lines
    cases = "案\u2060例" if lang == "zh" else t["cases"]
    head = [t["model"], t["best"], cases]  # three columns still fit a phone
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * (len(head) - 1) + "---:|"]
    for m in models:
        # non-breaking hyphens keep a date on one line in a narrow cell
        released = f"({m['released']})".replace("-", "\u2011") if m.get("released") else ""
        version = " ".join(x for x in (cell(m["version"]), released) if x)
        if m["status"] == "retired":
            version += f" · {STATUS['retired'][1 if lang == 'zh' else 0]}"
        link = (f"**[{model_name(m, lang)}]({rel(src, page('model', m['slug'], lang))})**"
                f"<br><sub>{cell(pick(m, 'vendor', lang))}" + (f"<br>{version}" if version else "") + "</sub>")
        best = cell(pick(m, "best", lang))
        if engine == "generate":
            spec = [cell(pick(m.get("specs") or {}, k, lang)) for k in ("duration", "resolution", "audio")]
            if spec[2] in ("None", "None documented", "无", "没有", "无声"):
                spec[2] = "无声" if lang == "zh" else "silent"
            if any(spec):
                best += "<br><sub>" + " · ".join(x for x in spec if x) + "</sub>"
        out.append(f"| {link} | {best} | {counts[m['slug']] or '—'} |")
    if more:
        out.append("\n" + README_T[lang]["more_models"] + " · ".join(
            f"[{model_name(m, lang)}]({rel(src, page('model', m['slug'], lang))}) {counts[m['slug']]}" for m in more))
    return "\n".join(out)


def caseless(d, lang):
    """Models with a profile but no case yet, folded into one block under the tables."""
    counts = case_counts(d["entries"])
    src = page("readme", lang=lang)
    ms = sorted((m for m in d["models"] if not counts[m["slug"]]), key=lambda m: m["name"])
    if not ms:
        return ""
    head = f"还没有案例、只有档案的 {len(ms)} 个模型" if lang == "zh" else f"{len(ms)} more models with a profile and no case yet"
    links = " · ".join(f"[{model_name(m, lang)}]({rel(src, page('model', m['slug'], lang))})" for m in ms)
    return f"<details><summary>{head}</summary>\n\n{links}\n\n</details>"


def category_tiles(d, lang, avoid=()):
    cells, used = [], set(avoid)
    src = page("readme", lang=lang)
    chosen = (d.get("featured") or {}).get("covers") or {}
    by_id = {e["id"]: e for e in d["entries"]}
    wide = lambda media: media.get("width") and media.get("height") and 1.6 <= media["width"] / media["height"] <= 1.95
    for c in d["tax"]["categories"]:
        es = category_entries(d, c["slug"])
        if not es:
            continue
        cover = by_id.get(chosen.get(c["slug"])) or next((e for e in sorted(es, key=taste, reverse=True)
                      if (e.get("media") or {}).get("thumb") and not e["media"].get("dark") and e["id"] not in used
                      and wide(e["media"])), None)
        link = rel(src, page("category", c["slug"], lang))
        img = ""
        if cover:
            used.add(cover["id"])
            img = f'<a href="{link}"><img src="{esc(sized(cover["media"]["thumb"]))}" alt="{esc(pick(c, "title", lang))}" width="100%"></a><br>'
        cells.append(f'<td width="{100 // COLUMNS}%" valign="top">{img}<b><a href="{link}">{c["emoji"]} {esc(pick(c, "title", lang))}</a></b>'
                     f"<br><sub>{esc(T[lang]['cases_n'].format(n=len(es)))}</sub></td>")
    t = README_T[lang]
    extra = [(t["tile_templates"].format(n=len(d["templates"]["templates"])), t["tile_templates_sub"], rel(src, page("guide", "templates", lang))),
             (t["tile_moves"].format(n=len(d["moves"]["moves"])), t["tile_moves_sub"], rel(src, page("guide", "camera-moves", lang))),
             (t["tile_compare"], t["tile_compare_sub"], gallery(lang, t="compare"))]
    for title, sub, link in extra[: (-len(cells)) % COLUMNS]:
        cells.append(f'<td width="{100 // COLUMNS}%" valign="top"><br><b><a href="{esc(link)}">{esc(title)} →</a></b><br><sub>{esc(sub)}</sub></td>')
    return table(cells)


def starters(d):
    wide = lambda line: sum(2 if ord(ch) > 0x2E7F else 1 for ch in line)
    entries = [e for e in d["entries"] if e.get("prompt") and max(map(wide, e["prompt"].splitlines())) <= 110]
    pools = (
        [e for e in entries if e.get("kind") == "one-shot" and e.get("prompt_lang") == "en"],
        [e for e in entries if e.get("prompt_lang") == "zh" and len(e["prompt"]) < 400],
        [e for e in entries if e.get("kind") in ("template", "spec") and len(e["prompt"]) < 2500],
    )
    chosen = []
    for pool in pools:
        for e in sorted(pool, key=score, reverse=True):
            if e not in chosen:
                chosen.append(e)
                break
    return chosen


def copy_section(d, lang, s):
    r, src = README_T[lang], page("readme", lang=lang)
    L = [f"## {r['copy_h']}\n",
         r["copy_intro"] + (r["copy_there"].format(k=s["there"], g=gallery(lang, a="post")) if s["there"] else "") + (r["copy_remix"].format(r=s["r"], g=gallery(lang, a="remix")) if s["r"] else "") + "\n",
         f"**{r['try']}**\n"]
    for e in starters(d):
        L.append(f"- **{pick(e, 'title', lang)}** ({meta_line(d, e, lang)})\n")
        L.append("\n".join("  " + x if x else x for x in fence(e["prompt"]).splitlines()) + "\n")
    links = []
    for c in d["tax"]["categories"]:
        n = len(category_groups(d, c["slug"])[2])
        if n:
            links.append(f"[{pick(c, 'title', lang)}]({rel(src, page('category', c['slug'], lang))}) {n}")
    L.append(f"{r['by_category']}{' · '.join(links)}\n")
    L.append(f"**[{r['all_open']}]({page('guide', 'open-prompts', lang)})** · "
             f"[{r['templates_more'].format(k=len(d['templates']['templates']))}]({page('guide', 'templates', lang)})\n")
    L.append(r["nano"] + "\n")
    return L


def render_readme(d, lang, today):
    t, r = T[lang], README_T[lang]
    src = page("readme", lang=lang)
    s = stats(d)
    other = page("readme", lang="zh" if lang == "en" else "en")
    ranked = sorted(d["entries"], key=taste, reverse=True)
    since = (date.fromisoformat(today) - timedelta(days=3)).isoformat()
    plain = set((d.get("featured") or {}).get("plain_covers") or [])
    fresh = diverse([e for e in ranked if str(e["date"])[:10] >= since], 6, per_model=2, landscape_only=True, skip=plain)
    compare = diverse([e for e in ranked if "compare" in (e.get("techniques") or [])], 6, per_model=2, landscape_only=True, skip=plain)
    nav = [r["picks_h"], r["copy_h"], r["browse_h"], r["models_h"], r["craft_h"]]
    L = ['<div align="center">\n',
         f'<a href="{gallery(lang)}"><img src="site/banner.png" alt="{NAME}" width="100%"></a>\n',
         f"# {NAME} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)\n",
         f"{r['tagline']}\n",
         f"{lang_switch(src, other, lang)}\n",
         f"### [{r['see_all'].format(**s)}]({gallery(lang)})\n",
         " · ".join(f"[{name}](#{anchor(name)})" for name in nav) + "\n",
         "</div>\n",
         r["lead"].format(**s) + "\n"]

    if len(fresh) >= 3:
        L.append(f"## {r['fresh_h']}\n")
        L.append(r["fresh_intro"] + "\n")
        L.append(table([card(d, e, lang, detail_link(d, e, lang, src), with_desc=False) for e in fresh]) + "\n")

    L.append(f"## {r['picks_h']}\n")
    L.append(r["picks_intro"] + "\n")
    shown_fresh = {e["id"] for e in fresh} if len(fresh) >= 3 else set()
    picks = diverse([e for e in ranked if e["id"] not in shown_fresh], PICKS, landscape_only=True, skip=plain)
    L.append(table([card(d, e, lang, detail_link(d, e, lang, src), with_desc=False) for e in picks]) + "\n")

    L.extend(copy_section(d, lang, s))

    L.append(f"## {r['browse_h']}\n")
    L.append(category_tiles(d, lang, {e["id"] for e in picks} | {e["id"] for e in fresh}) + "\n")

    L.append(f"## {r['models_h']}\n")
    L.append(r["models_intro"] + "\n")
    for group, names in MODEL_GROUPS.items():
        if any(m["group"] == group for m in d["models"]):
            L.append(f"### {names[1 if lang == 'zh' else 0]}\n")
            table_md = model_table(d, lang, group)
            L.extend([table_md + "\n"] if table_md else [f"_{r['group_empty']}_\n"])
    L.append(caseless(d, lang) + "\n")
    L.append(f"**[{r['matrix_more']}]({page('guide', 'model-matrix', lang)})**\n")

    L.append(f"## {r['saved_h']}\n")
    L.append(r["saved_intro"] + "\n")
    used = {e["id"] for e in picks} | {e["id"] for e in fresh}
    top = diverse([e for e in sorted(d["entries"], key=score, reverse=True) if e["id"] not in used], TOP,
                  per_model=6, per_category=4, landscape_only=True, skip=plain)
    L.append(table([card(d, e, lang, detail_link(d, e, lang, src), with_desc=False) for e in top]) + "\n")

    L.append(f"## {r['compare_h']}\n")
    L.append(r["compare_intro"] + "\n")
    L.append(table([card(d, e, lang, detail_link(d, e, lang, src), with_desc=False) for e in compare]) + "\n")
    L.append(f"**[{r['compare_all']}]({gallery(lang, t='compare')})**\n")

    L.append(f"## {r['craft_h']}\n")
    L.append(r["craft_intro"] + "\n")
    L.append("| " + ("Model | Formula" if lang == "en" else "模型 | 公式") + " |")
    L.append("|---|---|")
    counts = Counter(e["model"] for e in d["entries"])
    with_formula = [m for m in sorted(d["models"], key=lambda m: -counts[m["slug"]])
                    if pick(m.get("prompt_guide") or {}, "short", lang) and m["status"] != "retired" and counts[m["slug"]]]
    for m in with_formula[:FORMULAS]:
        L.append(f"| [{model_name(m, lang)}]({rel(src, page('model', m['slug'], lang))}) | {cell(pick(m['prompt_guide'], 'short', lang))} |")
    L.append("")
    L.append(f"**[{r['moves_more'].format(k=len(d['moves']['moves']))}]({page('guide', 'camera-moves', lang)})** · "
             f"**[{r['craft_more'].format(k=len(with_formula))}]({page('guide', 'prompting', lang)})** · "
             f"[{r['toolkit_more']}]({page('guide', 'director-toolkit', lang)})\n")

    L.append(f"## {r['agent_h']}\n")
    L.append(r["agent_text"].format(repo=REPO) + "\n")

    L.append(f"## {r['resources']}\n")
    for g in d["resources"]["groups"]:
        L.append(f"### {pick(g, 'title', lang)}\n")
        for x in g["entries"]:
            stars = f" ⭐ {fmt_n(x['stars'])}" if x.get("stars") else ""
            L.append(f"- [{pick(x, 'name', lang)}]({x['url']}){stars} - {pick(x, 'description', lang)}")
        L.append("")
    guides = sorted((m for m in d["models"] if (m.get("links") or {}).get("guide")),
                    key=lambda m: -case_counts(d["entries"])[m["slug"]])
    L.append(f"### {r['guides_h']}\n")
    L.append(" · ".join(f"[{model_name(m, lang)}]({m['links']['guide']})" for m in guides) + "\n")
    L.append(f"## {r['method_h']}\n")
    L.extend(f"- {x}" for x in r["method"])
    L.append("")
    L.append(f"## {r['rights_h']}\n")
    L.append(r["rights"].format(repo=REPO_URL) + "\n")
    L.append(f"## {r['contrib_h']}\n")
    L.append(r["contrib"].format(repo=REPO_URL) + "\n")
    L.append(f"<sub>{t['updated'].format(d=today)}</sub>\n")
    return "\n".join(L)


# ---------- guides ----------

def guide_head(d, slug, title, intro, lang):
    src = page("guide", slug, lang)
    other = page("guide", slug, "zh" if lang == "en" else "en")
    return [f"# {title}\n", f"[{T[lang]['back']}]({rel(src, page('readme', lang=lang))}) · {lang_switch(src, other, lang)}\n",
            intro + "\n"]


def render_matrix(d, lang, today):
    t = T[lang]
    src = page("guide", "model-matrix", lang)
    title = "Model comparison" if lang == "en" else "模型对照表"
    intro = ("Specs checked against model makers' pages. Prices and limits change often, so confirm before a big run."
             if lang == "en" else "规格对照厂商页面核过。价格和限额变得很快，大批量生成前请再确认一次。")
    L = guide_head(d, "model-matrix", title, intro, lang)
    for group, names in MODEL_GROUPS.items():
        if not any(m["group"] == group for m in d["models"]):
            continue
        engine = "code" if group == "code" else "generate"
        L.append(f"## {names[1 if lang == 'zh' else 0]}\n")
        keys = [t["model"], t["latest"], t["released"], t["status"], t["access"], t["pricing"]]
        if engine == "generate":
            keys += [t["length"], t["resolution"], t["audio"], t["modes"]]
        L.append("| " + " | ".join(keys) + " |")
        L.append("|" + "---|" * len(keys))
        for m in d["models"]:
            if m["group"] != group:
                continue
            s = m.get("specs") or {}
            modes = listing(lang, (d["tax"]["modes"][x][lang] for x in s.get("modes") or []))
            row = [f"[{model_name(m, lang)}]({rel(src, page('model', m['slug'], lang))})", m["version"], m.get("released"),
                   STATUS[m["status"]][1 if lang == "zh" else 0], pick(m, "access", lang), pick(m, "pricing", lang)]
            if engine == "generate":
                row += [pick(s, "duration", lang), pick(s, "resolution", lang), pick(s, "audio", lang), modes]
            L.append("| " + " | ".join(cell(x) or "—" for x in row) + " |")
        L.append("")
    L.append(f"<sub>{t['updated'].format(d=today)}</sub>\n")
    return "\n".join(L)


def render_prompting(d, lang, today):
    t = T[lang]
    c = d["craft"]
    src = page("guide", "prompting", lang)
    L = guide_head(d, "prompting", pick(c, "title", lang), pick(c, "intro", lang), lang)
    for sec in c["sections"]:
        L.append(f"## {pick(sec, 'title', lang)}\n")
        if pick(sec, "text", lang):
            L.append(pick(sec, "text", lang) + "\n")
        if sec.get("example"):
            L.append(fence(pick(sec, "example", lang)) + "\n")
        if sec.get("rows"):
            cols = sec["columns_zh" if lang == "zh" else "columns"]
            L.append("| " + " | ".join(cols) + " |")
            L.append("|" + "---|" * len(cols))
            for row in sec["rows"]:
                L.append("| " + " | ".join(cell(v) for v in row[lang]) + " |")
            L.append("")
    L.append(f"## {'Per-model notes' if lang == 'en' else '各模型要点'}\n")
    for m in d["models"]:
        g = m.get("prompt_guide") or {}
        if pick(g, "short", lang):
            L.append(f"- **[{model_name(m, lang)}]({rel(src, page('model', m['slug'], lang))})**: {pick(g, 'short', lang)}")
    L.append("")
    L.append(f"<sub>{t['updated'].format(d=today)}</sub>\n")
    return "\n".join(L)


def render_open(d, lang, today):
    """An index by model: the prompts themselves sit on each model's page, so no single page outgrows GitHub."""
    t = T[lang]
    src = page("guide", "open-prompts", lang)
    title = "Openly licensed official prompts" if lang == "en" else "开放授权的官方提示词"
    intro = ("Example prompts published by model makers under open licenses. Pick a model to read them; each keeps its source and license."
             if lang == "en" else "模型厂商以开放协议发布的示例提示词。点开模型即可阅读，逐条注明来源和协议。")
    where = rel(src, "data/licenses/README.md")
    intro += f" [Licence texts]({where})." if lang == "en" else f"[各来源的协议原文]({where})。"
    L = guide_head(d, "open-prompts", title, intro, lang)
    for group, names in MODEL_GROUPS.items():
        rows = []
        for m in d["models"]:
            if m["group"] != group:
                continue
            opens = list(open_prompts(d, m["slug"]))
            if not opens:
                continue
            sources = dict.fromkeys(f"[{s['source_name']}]({s['source_url']}) ({s['license']})" for s, _ in opens)
            link = f"[{model_name(m, lang)}]({rel(src, page('model', m['slug'], lang))}#official-prompts)"
            rows.append(f"| {cell(link)} | {len(opens)} | {cell(' · '.join(sources))} |")
        if rows:
            L.append(f"## {names[1 if lang == 'zh' else 0]}\n")
            L.append("| " + ("Model | Prompts | Sources" if lang == "en" else "模型 | 条数 | 来源") + " |")
            L.append("|---|---:|---|")
            L.extend(rows)
            L.append("")
    L.append(f"<sub>{t['updated'].format(d=today)}</sub>\n")
    return "\n".join(L)


def render_templates(d, lang, today):
    t = T[lang]
    tp = d["templates"]
    src = page("guide", "templates", lang)
    models = {m["slug"]: m for m in d["models"]}
    L = guide_head(d, "templates", pick(tp, "title", lang), pick(tp, "intro", lang), lang)
    L.append("| " + ("Template | For | Good fits" if lang == "en" else "模板 | 用途 | 适合的模型") + " |")
    L.append("|---|---|---|")
    for x in tp["templates"]:
        fits = listing(lang, (model_name(models[m], lang) for m in x["models"]))
        L.append(f"| [{cell(pick(x, 'title', lang))}](#{x['id']}) | {cell(pick(x, 'use', lang))} | {cell(fits)} |")
    L.append("")
    for x in tp["templates"]:
        L.append(f'<a id="{x["id"]}"></a>\n')
        L.append(f"## {pick(x, 'title', lang)}\n")
        fits = " · ".join(f"[{model_name(models[m], lang)}]({rel(src, page('model', m, lang))})" for m in x["models"])
        L.append(f"{pick(x, 'use', lang)}\n")
        L.append(f"{'Good fits' if lang == 'en' else '适合'}: {fits} · "
                 f"[{'Real examples' if lang == 'en' else '看真实案例'}]({gallery(lang, tp=x['id'])})\n")
        L.append(fence(pick(x, "template", lang)) + "\n")
        L.append(f"> {pick(x, 'tip', lang)}\n")
    L.append(f"<sub>{t['updated'].format(d=today)}</sub>\n")
    return "\n".join(L)


def sized(url):
    """Card-sized copy of a post image: X and Bilibili resize on request."""
    if url.startswith("https://pbs.twimg.com/"):
        return re.sub(r"\.(jpg|png)(\?.*)?$", "?format=webp&name=small", url)
    if re.match(r"https://i\d\.hdslb\.com/[^@]+$", url):
        return url + "@672w.webp"
    return url


def render_moves(d, lang):
    mv = d["moves"]
    title = "Camera moves, shot sizes and angles" if lang == "en" else "镜头语言图鉴"
    intro = (f"{len(mv['moves'])} camera moves, shot sizes and angles, each with a phrase you can paste into a prompt. "
             f"[See them drawn live on the site]({gallery(lang)}#moves).") if lang == "en" else (
             f"{len(mv['moves'])} 种运镜、景别和机位，每种配一句可以直接放进提示词的写法。[在网站上看动画演示]({gallery(lang)}#moves)。")
    L = guide_head(d, "camera-moves", title, intro, lang)
    for fam, names in mv["families"].items():
        L.append(f"## {names[lang]}\n")
        L.append("| " + ("Move | What it does | Say it like this | Examples" if lang == "en" else "运镜 | 效果 | 这样写 | 案例") + " |")
        L.append("|---|---|---|---|")
        for x in mv["moves"]:
            if x["family"] == fam:
                L.append(f"| **{cell(pick(x, 'name', lang))}** | {cell(pick(x, 'what', lang))} | `{cell(pick(x, 'say', lang))}` | [▶]({gallery(lang, mv=x['id'])}) |")
        L.append("")
    return "\n".join(L)


def render_toolkit_page(d, lang):
    tk = d["toolkit"]
    title = "Director's Toolkit" if lang == "en" else "导演工具箱"
    scope = ("For code-rendered video (Claude and other code-writing models). Video models are covered in the "
             "[prompting craft guide](prompting.md)." if lang == "en"
             else "适用于代码成片（Claude 等写代码的模型）。视频生成模型看[提示词手法](prompting.md)。")
    L = guide_head(d, "director-toolkit", title, scope, lang)
    q = tk["quickstart"]
    L.append(f"## {pick(q, 'title', lang)}\n")
    L.append(pick(q, "intro", lang).strip() + "\n")
    for i, s in enumerate(q["steps"], 1):
        L.append(f"{i}. {s[lang]}")
    L.append("")
    w = tk["workflow"]
    L.append(f"## {pick(w, 'title', lang)}\n")
    L.append(f"{pick(w, 'credit', lang)} [↗]({w['credit_url']})\n")
    for i, s in enumerate(w["steps"], 1):
        L.append(f"### {i}. {pick(s, 'title', lang)}\n")
        L.append(s[lang] + "\n")
    a = tk["anatomy"]
    L.append(f"## {pick(a, 'title', lang)}\n")
    L.append(f"{pick(a, 'credit', lang)} [↗]({a['credit_url']})\n")
    L.append("| " + ("Section | What goes in it" if lang == "en" else "段落 | 写什么") + " |")
    L.append("|---|---|")
    for p in a["parts"]:
        L.append(f"| `{p['tag']}` | {p[lang]} |")
    L.append("")
    v = tk["vocabulary"]
    L.append(f"## {pick(v, 'title', lang)}\n")
    L.append(pick(v, "intro", lang) + "\n")
    L.append("| Term | When you want | Say |" if lang == "en" else "| 术语 | 你想要 | 这样说 |")
    L.append("|---|---|---|")
    for term in v["terms"]:
        L.append(f"| `{term['term']}` | {pick(term, 'want', lang)} | {pick(term, 'say', lang)} |")
    L.append("")
    c = tk["checklist"]
    L.append(f"## {pick(c, 'title', lang)}\n")
    L.append(f"{pick(c, 'intro', lang)}{'' if lang == 'zh' else ' '}{pick(c, 'credit', lang)} [↗]({c['credit_url']})\n")
    L.append("| " + ("Symptom | Fix" if lang == "en" else "症状 | 改法") + " |")
    L.append("|---|---|")
    for item in c["items"]:
        L.append(f"| {item[lang]} | {pick(item, 'fix', lang)} |")
    L.append("")
    return "\n".join(L)


# ---------- site and machine-readable outputs ----------

def excerpt(text, n=200):
    """First lines of a prompt, for the script-page cards on the site."""
    out = "\n".join(x for x in (" ".join(line.split()) for line in text.strip().splitlines()) if x)
    return out if len(out) <= n else out[:n].rstrip() + "…"

def site_data(d, today):
    keys = ("id", "model", "version", "category", "mode", "access", "styles", "techniques", "title", "title_zh", "url",
            "watch_url", "author", "handle", "author_name", "platform", "date", "description", "description_zh", "craft", "craft_zh",
            "prompt_lang", "prompt_url", "partial", "posted_chars", "posted_lang", "kind", "tools", "inputs", "effort", "note", "note_zh", "media",
            "metrics", "remakes", "quality", "pick", "also", "code_url", "demo_url")
    entries, prompts = [], {}
    for e in d["entries"]:
        row = {k: e.get(k) for k in keys}
        row["checks"] = checks(e)
        row["maker"] = is_maker(d, e)
        row["pop"] = e["_pop"]
        entries.append({k: v for k, v in row.items() if v not in (None, "", [], False, {})})
        if e.get("prompt"):
            prompts[e["id"]] = {k: e[k] for k in ("prompt", "prompt_en", "prompt_zh") if e.get(k)}
    rewrites = {x["id"]: x for x in d["remix"]}
    for row in entries:
        x = rewrites.get(row["id"])
        if x:
            row["remix"] = True
            prompts.setdefault(row["id"], {}).update(remix_en=x["en"], remix_zh=x["zh"])
    opens = []
    for s, p in open_prompts(d):
        en = p.get("prompt_en") or p["prompt"]
        zh = p.get("prompt_zh") or (p["prompt"] if p.get("prompt_en") else None)
        opens.append({"id": p["id"], "model": s["model"], "category": p["category"], "title": p["title"],
                      **({"mode": p["mode"]} if p.get("mode") else {}),
                      "excerpt": excerpt(en), **({"excerpt_zh": excerpt(zh, 130)} if zh else {}),
                      "title_zh": p["title_zh"], "styles": p.get("styles") or [], "techniques": p.get("techniques") or [],
                      "note": p.get("note"), "note_zh": p.get("note_zh"), "url": p.get("url") or s["source_url"],
                      "source": s["source_name"], "license": s["license"], "license_url": s["license_url"],
                      **({"media": {k: v for k, v in (("video", p["clip"]["video"]), ("thumb", p["clip"].get("poster"))) if v},
                          "clip_url": p["clip"]["from"], "clip_license": p["clip"]["license"]} if p.get("clip") else {})})
        prompts[p["id"]] = {k: p[k] for k in ("prompt", "prompt_zh", "prompt_en") if p.get(k)}
    data = {
        "updated": today, "stats": stats(d), "models": d["models"], "categories": d["tax"]["categories"],
        "groups": {k: {"en": v[0], "zh": v[1]} for k, v in MODEL_GROUPS.items()},
        "styles": d["tax"]["styles"], "techniques": d["tax"]["techniques"], "modes": d["tax"]["modes"],
        "synonyms": d["tax"].get("synonyms") or [],
        "access": d["tax"]["access"], "kinds": {k: {"en": v[0], "zh": v[1]} for k, v in KINDS.items()},
        "tools": TOOLS, "inputs": {k: {"en": v[0], "zh": v[1]} for k, v in INPUTS.items()},
        "checks": {k: {"en": v[1][0], "zh": v[1][1]} for k, v in CHECKS.items()},
        "langs": {k: {"en": v[0], "zh": v[1]} for k, v in LANGS.items()}, "platforms": PLATFORMS,
        "entries": entries, "open": opens, "toolkit": d["toolkit"], "craft": d["craft"], "resources": d["resources"], "templates": d["templates"]["templates"], "moves": d["moves"],
        "hero": d["featured"]["hero"],
    }
    return data, prompts


# The page draws its grid from ui/core.json and reads ui/text.json right after: a search or an open case needs that, a card does not.
# Outside readers get everything in one piece from site/data.json.
LATER = ("description", "description_zh", "craft", "craft_zh", "note", "note_zh", "url", "watch_url", "author_name", "prompt_url",
         "posted_chars", "posted_lang", "inputs", "checks", "effort", "remakes", "partial")
FIRST_PER_MODEL = 3  # the default order opens with every model's best cases, so those cards carry their text from the start


def split_page_data(data):
    ranked, seen, first = sorted(data["entries"], key=lambda e: (bool(e.get("pick")), e.get("quality") or 0, e.get("access") == "full", e.get("pop") or 0), reverse=True), Counter(), set(data["hero"])
    for e in ranked:
        seen[e["model"]] += 1
        if seen[e["model"]] <= FIRST_PER_MODEL:
            first.add(e["id"])
    entries, text = [], {}
    for e in data["entries"]:
        row, later = dict(e), {}
        if e["id"] not in first:
            later = {k: row.pop(k) for k in LATER if k in row}
            media = dict(row.get("media") or {})
            if "video_hd" in media:
                later["hd"] = media.pop("video_hd")
                row["media"] = media
        entries.append(row)
        if later:
            text[e["id"]] = later
    return {**data, "entries": entries}, text


def render_llms(d):
    s = stats(d)
    counts = case_counts(d["entries"])
    covered = sum(1 for m in d["models"] if counts[m["slug"]])
    lines = [f"# {NAME}", "",
             f"> {s['n']} AI video cases from {s['c']} creators across {covered} models, {s['pc']} creator prompts and "
             f"{s['po']} official examples ready to copy. "
             "Each case links the creator's own post.", "",
             "## Data", f"- [Cases, models and taxonomy (JSON)]({SITE_URL}site/data.json)",
             f"- [Full prompts keyed by case id (JSON)]({SITE_URL}site/prompts.json)", "", "## Models"]
    for m in d["models"]:
        lines.append(f"- [{with_version(m['name'], m['version'])}]({REPO_URL}/blob/main/models/{m['slug']}.md): "
                     f"{m['summary']} ({counts[m['slug']]} case{'' if counts[m['slug']] == 1 else 's'})")
    lines += ["", "## Guides", f"- [Fill-in prompt templates]({REPO_URL}/blob/main/guide/templates.md)",
              f"- [Camera moves with prompt phrases]({REPO_URL}/blob/main/guide/camera-moves.md)",
              f"- [Prompting craft]({REPO_URL}/blob/main/guide/prompting.md)",
              f"- [Model comparison]({REPO_URL}/blob/main/guide/model-matrix.md)",
              f"- [Openly licensed official prompts]({REPO_URL}/blob/main/guide/open-prompts.md)",
              f"- [Director's toolkit for code-rendered video]({REPO_URL}/blob/main/guide/director-toolkit.md)", ""]
    return "\n".join(lines)


# ---------- shareable model pages and feed ----------

PAGE_CSS = """:root{--ink:#0b0a09;--panel:#171512;--line:#2b2723;--text:#efe9df;--muted:#8f877b;--tally:#ff5b35;--cream:#f4d9a8;color-scheme:dark}
*{box-sizing:border-box}body{margin:0;background:var(--ink);color:var(--text);font:15.5px/1.6 "Manrope","PingFang SC","Noto Sans SC",sans-serif}
.w{max-width:1080px;margin:0 auto;padding:0 18px}a{color:inherit}header{border-bottom:1px solid var(--line);padding:14px 0;font-size:13px;color:var(--muted)}
header a{text-decoration:none}header b{color:var(--tally)}h1{font:700 clamp(34px,6vw,58px)/1.1 "Bodoni Moda","Noto Serif SC",Georgia,serif;margin:44px 0 6px}
h2{font:600 26px/1.25 "Bodoni Moda","Noto Serif SC",Georgia,serif;margin:46px 0 14px}.sum{max-width:720px;color:#c9c1b4}
.cta{display:flex;flex-wrap:wrap;gap:10px;margin:22px 0}.cta a{border:1px solid var(--line);border-radius:999px;padding:9px 18px;text-decoration:none;font-weight:700;font-size:14px}
.cta a.p{background:var(--tally);border-color:var(--tally);color:#170904}table{border-collapse:collapse;width:100%;max-width:760px}
td{border-top:1px solid var(--line);padding:9px 10px 9px 0;vertical-align:top}td:first-child{color:var(--muted);width:130px}
.pre{position:relative;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:44px 16px 14px;white-space:pre-wrap;overflow-wrap:anywhere;font:13px/1.65 "JetBrains Mono",Menlo,monospace}
.pre button{position:absolute;right:8px;top:8px;background:var(--ink);color:var(--text);border:1px solid var(--line);border-radius:8px;font:600 12px sans-serif;padding:4px 10px;cursor:pointer}
ul{padding-left:18px;max-width:760px}.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:22px 18px}.g a{text-decoration:none;min-width:0}
.g img,.g video{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:10px;background:var(--panel);display:block}.g .ph{width:100%;aspect-ratio:16/9;border-radius:10px;background:var(--panel);display:grid;place-items:center;color:var(--muted);font-size:13px}
.g b{display:block;margin-top:8px;font-size:14px;line-height:1.4}.g small{color:var(--muted);font:12px "JetBrains Mono",monospace}
details{border-top:1px solid var(--line);padding:10px 0}summary{cursor:pointer;font-weight:700}details details{border:0;padding:0 0 4px}details details summary{font-weight:400;font-size:13.5px;color:var(--muted)}footer{margin:60px 0 40px;border-top:1px solid var(--line);padding-top:18px;color:var(--muted);font-size:13px}"""
COPY_JS = "document.addEventListener('click',e=>{const b=e.target.closest('.pre button');if(!b)return;navigator.clipboard.writeText(b.nextElementSibling.textContent).then(()=>{const t=b.textContent;b.textContent='✓';setTimeout(()=>b.textContent=t,1200)})})"


def pages_for(d):
    """Every model has a page: the site links to it from the model sheet, even before it has a case."""
    return d["models"]


def page_url(slug, lang):
    return f"{SITE_URL}{'zh-CN/' if lang == 'zh' else ''}m/{slug}.html"


def render_model_page(d, m, lang, today):
    t = T[lang]
    cases = model_cases(d, m["slug"])
    name = page_title(m, lang)
    head = f"{name} 视频提示词、案例与参数" if lang == "zh" else f"{m['name']} video prompts, examples and specs"
    desc = pick(m, "summary", lang)
    poster = next(((e.get("media") or {}).get("thumb") for e in cases
                   if (e.get("media") or {}).get("thumb") and not (e.get("media") or {}).get("dark")), None)
    home = SITE_URL + ("?lang=zh" if lang == "zh" else "")
    q = lambda **kw: esc(gallery(lang, **kw))
    pre = lambda text: f'<div class="pre"><button type="button">{"复制" if lang == "zh" else "Copy"}</button><span>{esc(text.rstrip())}</span></div>'
    s = m.get("specs") or {}
    rows = [(t["latest"], m.get("version")), (t["released"], m.get("released")), (t["access"], pick(m, "access", lang)),
            (t["pricing"], pick(m, "pricing", lang)), (t["length"], pick(s, "duration", lang)),
            (t["resolution"], pick(s, "resolution", lang)), (t["audio"], pick(s, "audio", lang)),
            (t["modes"], listing(lang, (d["tax"]["modes"][k][lang] for k in s.get("modes") or [])))]
    out = [f"<!doctype html>\n<html lang=\"{'zh-CN' if lang == 'zh' else 'en'}\">\n<head>\n<meta charset=\"utf-8\">",
           '<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="referrer" content="no-referrer">',
           ICON,
           f"<title>{esc(head)} · {NAME}</title>", f'<meta name="description" content="{esc(desc)}">',
           f'<link rel="canonical" href="{page_url(m["slug"], lang)}">',
           f'<link rel="alternate" hreflang="en" href="{page_url(m["slug"], "en")}">\n<link rel="alternate" hreflang="zh-CN" href="{page_url(m["slug"], "zh")}">',
           f'<meta property="og:title" content="{esc(head)}">\n<meta property="og:description" content="{esc(desc)}">',
           f'<meta property="og:image" content="{esc(poster or SITE_URL + "site/og.png")}">\n<meta name="twitter:card" content="summary_large_image">',
           f"<style>{PAGE_CSS}</style>\n</head>\n<body>",
           f'<header><div class="w"><a href="{esc(home)}"><b>●</b> {NAME}</a> · <a href="{page_url(m["slug"], "zh" if lang == "en" else "en")}">{"中文" if lang == "en" else "English"}</a></div></header>',
           f'<main class="w">\n<h1>{esc(name)}</h1>\n<p class="sum">{esc(desc)}</p>']
    links = m.get("links") or {}
    n, o = case_counts(d["entries"])[m["slug"]], official_count(d, m["slug"])
    if n and o:
        label = one(t["see_cases_mix"].format(n=n, o=o))
    elif n:
        if n == 1:
            label = "在画廊里看这个案例" if lang == "zh" else "See the case in the gallery"
        else:
            label = f"在画廊里看全部 {n} 个案例" if lang == "zh" else f"See all {n} cases in the gallery"
    else:
        label = t["gallery"]
    cta = [f'<a class="p" href="{q(m=m["slug"])}">{esc(label)}</a>']
    if links.get("guide"):
        cta.append(f'<a href="{esc(links["guide"])}" target="_blank" rel="noopener">{esc(t["official"])} ↗</a>')
    if links.get("official"):
        cta.append(f'<a href="{esc(links["official"])}" target="_blank" rel="noopener">{esc(m["name"])} ↗</a>')
    out.append(f'<div class="cta">{"".join(cta)}</div>')
    out.append("<table>" + "".join(f"<tr><td>{esc(k)}</td><td>{esc(v)}</td></tr>" for k, v in rows if v) + "</table>")
    if pick(m, "notes", lang):
        out.append(f'<p class="sum">{esc(pick(m, "notes", lang))}</p>')
    g = m.get("prompt_guide") or {}
    if g:
        out.append(f'<h2>{esc(t["how_to"].format(m=model_name(m, lang)))}</h2>')
        if pick(g, "short", lang) and not any(g.get(k) for k in ("formula", "tips", "avoid", "examples")):
            out.append(f'<p class="sum">{esc(pick(g, "short", lang))}</p>')
        if pick(g, "formula", lang):
            out.append(pre(pick(g, "formula", lang)))
        for key, label in (("tips", t["do"]), ("avoid", t["avoid"])):
            if g.get(key):
                out.append(f"<h3>{esc(label)}</h3><ul>" + "".join(f"<li>{esc(pick(x, 'text', lang))}</li>" for x in g[key]) + "</ul>")
    opens = list(open_prompts(d, m["slug"]))
    if opens:
        out.append(f'<h2>{esc(t["open_prompts"])}</h2>')
        for source, p in opens[:8]:
            extra, label = official_translation(p, lang)
            folded = f"<details><summary>{label}</summary>{pre(extra)}</details>" if extra else ""
            clip = p.get("clip")
            poster_attr = f'preload="none" poster="{esc(clip["poster"])}"' if clip and clip.get("poster") else 'preload="metadata"'
            player = (f'<video controls playsinline {poster_attr} src="{esc(clip["video"])}" '
                      f'style="width:100%;max-width:640px;border-radius:10px;background:#000"></video>') if clip else ""
            tag = (" · 有样片" if lang == "zh" else " · with a clip") if clip else ""
            out.append(f'<details><summary>{esc(pick(p, "title", lang))}{tag}</summary>{player}{pre(p["prompt"])}{folded}'
                       f'<p><small>{esc(source["source_name"])} · {esc(source["license"])} · <a href="{esc(p.get("url") or source["source_url"])}" target="_blank" rel="noopener">↗</a></small></p></details>')
        if len(opens) > 8:
            out.append(f'<p><a href="{q(m=m["slug"], pf="official")}">{"全部 " + str(len(opens)) + " 条" if lang == "zh" else "All " + str(len(opens))} →</a></p>')
    if cases:
        out.append(f'<h2>{esc(t["community"].format(n=len(cases)))}</h2>\n<div class="g">')
        for e in cases[:24]:
            media = e.get("media") or {}
            if media.get("thumb") and not media.get("dark"):
                img = f'<img src="{esc(sized(media["thumb"]))}" alt="" loading="lazy">'
            elif media.get("video"):
                still = max(1, round((media.get("duration") or 6) * .45))
                img = f'<video src="{esc(media["video"])}#t={still}" preload="metadata" muted playsinline></video>'
            else:
                img = f'<div class="ph">{esc(model_label(d, e, lang))}</div>'

            maker = f' · {t["maker"]}' if is_maker(d, e) else ""
            out.append(f'<a href="{q(p=e["id"])}">{img}<b>{esc(pick(e, "title", lang))}</b><small>{esc(byline(e))} · <span style="white-space:nowrap">{esc(str(e["date"])[:10])}</span>{maker}</small></a>')
        out.append("</div>")
        if len(cases) > 24:
            out.append(f'<p><a href="{q(m=m["slug"])}">{f"全部 {len(cases)} 个" if lang == "zh" else f"All {len(cases)}"} →</a></p>')
    foot = ("提示词、视频和封面归原作者所有，这里引用并附原帖链接。" if lang == "zh"
            else "Prompts, videos and thumbnails belong to their creators and are cited with a link to the source.")
    gap = "" if lang == "zh" else " "
    out.append(f'<footer>{foot}{gap}{esc(t["updated"].format(d=today))}</footer>\n</main>\n<script>{COPY_JS}</script>\n</body>\n</html>\n')
    return "\n".join(out)


def render_feed(d, today):
    latest = sorted(d["entries"], key=lambda e: (str(e["date"]), e["id"]), reverse=True)[:60]
    items = []
    for e in latest:
        link = esc(gallery("en", p=e["id"]))
        items.append(f"<entry><title>{esc(e['title'])} · {esc(model_label(d, e))}</title><link href=\"{link}\"/>"
                     f"<id>{link}</id><updated>{str(e['date'])[:10]}T00:00:00Z</updated><author><name>{esc(e['author'])}</name></author>"
                     f"<summary>{esc(e['description'])}</summary></entry>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom">\n'
            f"<title>{NAME}</title><id>{SITE_URL}</id><link href=\"{SITE_URL}\"/><link rel=\"self\" href=\"{SITE_URL}site/feed.xml\"/>"
            f"<updated>{today}T00:00:00Z</updated>\n" + "\n".join(items) + "\n</feed>\n")


GENERATED_DIRS = ("models", "prompts", "zh-CN/models", "zh-CN/prompts", "guide", "zh-CN/guide", "m", "zh-CN/m")


def outputs(d, today):
    out = {}
    for lang in ("en", "zh"):
        out[page("readme", lang=lang)] = render_readme(d, lang, today)
        for m in d["models"]:
            out[page("model", m["slug"], lang)] = render_model(d, m, lang, today)
        for c in d["tax"]["categories"]:
            out[page("category", c["slug"], lang)] = render_category(d, c, lang, today)
        out[page("guide", "model-matrix", lang)] = render_matrix(d, lang, today)
        out[page("guide", "prompting", lang)] = render_prompting(d, lang, today)
        out[page("guide", "open-prompts", lang)] = render_open(d, lang, today)
        out[page("guide", "director-toolkit", lang)] = render_toolkit_page(d, lang)
        out[page("guide", "templates", lang)] = render_templates(d, lang, today)
        out[page("guide", "camera-moves", lang)] = render_moves(d, lang)
        for m in pages_for(d):
            out[f"{'zh-CN/' if lang == 'zh' else ''}m/{m['slug']}.html"] = render_model_page(d, m, lang, today)
    out = {path: md_safe(text) if path.endswith(".md") else text for path, text in out.items()}
    data, prompts = site_data(d, today)
    out["site/data.json"] = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    out["site/prompts.json"] = json.dumps(prompts, ensure_ascii=False, separators=(",", ":"))
    for name, part in zip(("core", "text"), split_page_data(data)):
        out[f"site/ui/{name}.json"] = json.dumps(part, ensure_ascii=False, separators=(",", ":"))
    for k in range(SHARDS):
        part = {i: v for i, v in prompts.items() if sum(i.encode()) % SHARDS == k}
        out[f"site/p/{k:02d}.json"] = json.dumps(part, ensure_ascii=False, separators=(",", ":"))
    s = stats(d)
    tpl = (ROOT / "site" / "template.html").read_text()
    out["index.html"] = (tpl.replace("{{CREATOR_PROMPTS}}", str(s["pc"])).replace("{{OFFICIAL_PROMPTS}}", str(s["po"]))
                         .replace("{{COUNT}}", str(s["n"])).replace("{{CREATORS}}", str(s["c"]))
                         .replace("{{MODELS}}", str(s["all"])).replace("{{PROMPTS}}", str(s["p"])).replace("{{REWRITES}}", str(s["r"]))
                         .replace("{{UPDATED}}", today).replace("{{SITE_URL}}", SITE_URL).replace("{{REPO_URL}}", REPO_URL))
    urls = [SITE_URL, SITE_URL + "?lang=zh"] + [page_url(m["slug"], lang) for m in pages_for(d) for lang in ("en", "zh")]
    out["site/feed.xml"] = render_feed(d, today)
    out["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                          + "".join(f"  <url><loc>{html.escape(u)}</loc><lastmod>{today}</lastmod></url>\n" for u in urls)
                          + "</urlset>\n")
    out["llms.txt"] = render_llms(d)
    return out


def main():
    check = "--check" in sys.argv
    d = load()
    validate(d)
    d["model_by_slug"] = {m["slug"]: m for m in d["models"]}
    compute_anchors(d)
    stamp = DATA / "updated.txt"
    today = stamp.read_text().strip() if stamp.exists() else date.today().isoformat()
    out = outputs(d, today)
    existing = {p.relative_to(ROOT).as_posix() for folder in GENERATED_DIRS for p in (ROOT / folder).glob("*") if p.suffix in (".md", ".html")}
    orphans = sorted(existing - set(out))
    # GitHub stops rendering a README past 500 KiB; keep every page under that so nothing gets cut off
    huge = [f"{n} ({len(t.encode()) // 1024} KiB)" for n, t in out.items() if n.endswith(".md") and len(t.encode()) > 500 * 1024]
    if huge:
        fail("pages too large for GitHub to render, split them: " + ", ".join(huge))
    stale = []
    for name, text in out.items():
        path = ROOT / name
        if check:
            if not path.exists() or path.read_text() != text:
                stale.append(name)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    for name in orphans:
        if check:
            stale.append(name)
        else:
            (ROOT / name).unlink()
    if check and stale:
        fail("generated files are stale, run `uv run scripts/build.py`: " + ", ".join(stale[:20]))
    s = stats(d)
    print(f"{'checked' if check else 'built'} {s['n']} cases, {s['p']} copy-ready prompts, {s['c']} creators, "
          f"{s['m']} models, {len(d['tax']['categories'])} categories")


if __name__ == "__main__":
    main()
