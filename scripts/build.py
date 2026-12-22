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
REPO = "Li-Evan/awesome-opus-5.5-video-prompts"
REPO_URL = f"https://github.com/{REPO}"
SITE_URL = "https://li-evan.github.io/awesome-opus-5.5-video-prompts/"
NAME = "Awesome AI Video Prompts"
COLUMNS = 3
PICKS = 12
TOP = 12
PER_SECTION = 12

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
         "th": ("Thai", "泰文"), "hi": ("Hindi", "印地文")}
ENGINES = {"generate": ("Video models", "视频生成模型"), "code": ("Code-rendered", "代码成片")}
MODEL_GROUPS = {
    "flagship": ("Video generation models", "视频生成模型"),
    "open": ("Open-weight video models", "开源权重视频模型"),
    "avatar": ("Avatar and talking-head models", "数字人与口播模型"),
    "world": ("World models and real-time video", "世界模型与实时视频"),
    "retired": ("Retired", "已下线"),
    "code": ("Code-rendered: the model writes the video", "代码成片：模型写代码画出每一帧"),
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
        "original": "Original post ↗", "watch": "Watch the video ↗", "partial": "The author shared only part of this prompt.",
        "prompt_from": "Prompt posted in [this reply]({u}).", "remakes": "Also rendered from this prompt by",
        "tools": "Tools", "inputs": "Inputs", "effort": "Effort", "updated": "Last updated {d}.",
        "from_models": "From video models", "from_code": "Code-rendered, with full prompts", "from_posts": "Code-rendered",
        "jump": "Jump to", "written_here": "Written for this list to show the syntax; results will vary.",
        "check": "Read before pasting into an agent: this prompt {x}.",
        "how_to": "How to prompt {m}", "formula": "Formula", "do": "Do", "avoid": "Avoid", "official": "Official guide",
        "syntax_examples": "Syntax examples", "open_prompts": "Copy-ready prompts from official sources",
        "community": "Community cases ({n})", "see_more": "All {n} in {c} →", "latest": "Latest",
        "released": "Released", "status": "Status", "access": "Where to use", "pricing": "Pricing",
        "length": "Clip length", "resolution": "Resolution", "audio": "Sound", "modes": "Inputs", "best": "Best at",
        "model": "Model", "cases": "Cases", "vendor": "By",
    },
    "zh": {
        "back": "← 返回首页", "all_models": "← 全部模型", "open_site": "▶ 打开放映厅（在线画廊）", "gallery": "在画廊里打开",
        "cases_n": "{n} 个案例", "sorted": "共 {n} 个，按收藏数排序。", "original": "原帖 ↗", "watch": "观看视频 ↗",
        "partial": "作者只公开了这条提示词的一部分。", "prompt_from": "提示词发在[这条回复]({u})里。",
        "remakes": "用同一条提示词做过的还有", "tools": "工具", "inputs": "素材", "effort": "Effort", "updated": "最后更新于 {d}。",
        "from_models": "视频生成模型做的", "from_code": "代码成片（含完整提示词）", "from_posts": "代码成片", "jump": "跳到",
        "written_here": "本列表按官方写法写的语法示例，效果因次而异。",
        "check": "交给代理之前先看一眼：这条提示词{x}。", "how_to": "{m} 提示词怎么写", "formula": "公式",
        "do": "要这样写", "avoid": "别这样写", "official": "官方提示指南", "syntax_examples": "写法示例",
        "open_prompts": "官方公开、可直接复制的提示词", "community": "社区案例（{n}）", "see_more": "{c} 全部 {n} 条 →",
        "latest": "最新版本", "released": "发布时间", "status": "状态", "access": "哪里能用", "pricing": "价格", "length": "单条时长",
        "resolution": "分辨率", "audio": "声音", "modes": "输入方式", "best": "最擅长", "model": "模型", "cases": "案例",
        "vendor": "厂商",
    },
}


def fail(msg):
    sys.exit(f"build error: {msg}")


def read_yaml(path):
    return yaml.safe_load(path.read_text()) or {}


def load():
    entries, open_sets = [], []
    for path in sorted((DATA / "cases").glob("*.yaml")):
        for e in read_yaml(path).get("entries") or []:
            e["_file"] = path.name
            entries.append(e)
    for path in sorted((DATA / "open").glob("*.yaml")):
        s = read_yaml(path)
        s["_file"] = path.name
        open_sets.append(s)
    models = read_yaml(DATA / "models.yaml")["models"]
    for m in models:
        m["engine"] = "code" if m.get("group") == "code" else "generate"
    return {
        "tax": read_yaml(DATA / "taxonomy.yaml"),
        "models": models,
        "entries": entries,
        "open": open_sets,
        "craft": read_yaml(DATA / "craft.yaml"),
        "toolkit": read_yaml(DATA / "toolkit.yaml"),
        "featured": read_yaml(DATA / "featured.yaml"),
        "resources": read_yaml(DATA / "resources.yaml"),
    }


def validate(d):
    models = {m["slug"]: m for m in d["models"]}
    if len(models) != len(d["models"]):
        fail("duplicate model slug")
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
        if is_aggregator(e["url"]):
            fail(f"{where} links an aggregator")
    for s in d["open"]:
        for k in ("model", "source_name", "source_url", "license", "license_url"):
            if not str(s.get(k) or "").strip():
                fail(f"open/{s['_file']} missing {k}")
        if s["model"] not in models:
            fail(f"open/{s['_file']} unknown model {s['model']}")
        for p in s.get("prompts") or []:
            for k in ("id", "title", "title_zh", "prompt", "category"):
                if not str(p.get(k) or "").strip():
                    fail(f"open/{s['_file']} prompt missing {k}")
            if p["id"] in ids:
                fail(f"duplicate id {p['id']}")
            ids[p["id"]] = s["_file"]
            if p["category"] not in cats:
                fail(f"open/{s['_file']}:{p['id']} unknown category {p['category']}")
            for k in ("styles", "techniques"):
                for v in p.get(k) or []:
                    if v not in d["tax"][k]:
                        fail(f"open/{s['_file']}:{p['id']} unknown {k} value {v}")
    for g in d["resources"]["groups"]:
        for r in g["entries"]:
            if is_aggregator(r["url"]):
                fail(f"resource {r['name']} links an aggregator")
    missing = [h for h in d["featured"]["hero"] if h not in ids]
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
    return f"{host}{path}{'?' + p.query if p.query else ''}"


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
    return (1 if e.get("pick") else 0, e.get("quality") or 0) + score(e)


def esc(s):
    return html.escape(str(s or ""), quote=True)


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


def author_link(e):
    plat = e.get("platform", "x")
    if plat == "x":
        return f"[@{e['author']}](https://x.com/{e['author']})"
    prefix = "u/" if plat == "reddit" else "@"
    return f"{prefix}{e['author']} ({PLATFORMS.get(plat, plat)})"


def model_name(m, lang):
    return m["name_zh"] if lang == "zh" and m.get("name_zh") else m["name"]


def model_label(d, e, lang="en"):
    m = d["model_by_slug"][e["model"]]
    version = e.get("version") or ""
    name = m.get("short_zh") if lang == "zh" and m.get("short_zh") else m.get("short") or m["name"]
    return f"{name}{' ' + str(version) if version else ''}"


def meta_line(d, e, lang):
    m = e.get("metrics") or {}
    bits = [author_link(e), str(e["date"])[:10], f"**{model_label(d, e, lang)}**"]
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
        img = f'<a href="{esc(e["url"])}"><img src="{esc(media["thumb"])}" alt="{esc(title)}" width="{"52%" if portrait else "100%"}"></a>'
        parts.append(f'<p align="center">{img}</p>' if portrait else f"{img}<br>")
    sub = [model_label(d, e, lang), ("u/" if e.get("platform") == "reddit" else "@") + e["author"]]
    if m.get("bookmarks"):
        sub.append(f"🔖 {fmt_n(m['bookmarks'])}")
    elif m.get("likes"):
        sub.append(f"♥ {fmt_n(m['likes'])}")
    parts.append(f'<b><a href="{esc(title_link)}">{esc(title)}</a></b><br><sub>{esc(" · ".join(sub))}</sub>')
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


def diverse(entries, n, per_model=3, per_category=3, landscape_only=False):
    out, mc, cc = [], Counter(), Counter()
    for e in entries:
        media = e.get("media") or {}
        if not media.get("thumb") or media.get("dark"):
            continue
        if landscape_only and (media.get("width") or 0) < (media.get("height") or 0):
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
         pick(c, "description", lang) + " " + t["sorted"].format(n=n) + "\n"]
    heads = category_headings(d, c["slug"], lang)
    if len(heads) > 1:
        L.append(f"{t['jump']}: " + " · ".join(f"[{h}](#{anchor(h)})" for h in heads) + "\n")
    for head, group in ((t["from_models"], shots), (t["from_posts"], posts)):
        if group:
            L.append(f"## {head}\n")
            L.append(table([card(d, e, lang, detail_link(d, e, lang, src)) for e in group]) + "\n")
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
        L.append(f'<a href="{esc(e["url"])}"><img src="{esc(media["thumb"])}" alt="{esc(title)}" width="480"></a>\n')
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
    if e.get("prompt_url") and e["prompt_url"] != e["url"]:
        links.append(t["prompt_from"].format(u=e["prompt_url"]))
    L.append(" · ".join(links) + "\n")
    L.append("---\n")
    return L


# ---------- models ----------

def model_cases(d, slug):
    return sorted((e for e in d["entries"] if e["model"] == slug), key=taste, reverse=True)


def open_prompts(d, slug=None):
    for s in d["open"]:
        if slug is None or s["model"] == slug:
            for p in s.get("prompts") or []:
                yield s, p


def render_open_block(s, p, lang):
    L = [f"### {pick(p, 'title', lang)}\n"]
    if pick(p, "note", lang):
        L.append(pick(p, "note", lang) + "\n")
    L.append(fence(p["prompt"]) + "\n")
    if lang == "zh" and p.get("prompt_zh"):
        L.append(f"<details><summary>中文译文</summary>\n\n{fence(p['prompt_zh'])}\n\n</details>\n")
    change = f" · {pick(s, 'change_note', lang)}" if pick(s, "change_note", lang) else ""
    L.append(f"<sub>[{s['source_name']}]({p.get('url') or s['source_url']}) · [{s['license']}]({s['license_url']}){change}</sub>\n")
    return L


def spec_rows(d, m, lang):
    t = T[lang]
    s = m.get("specs") or {}
    modes = ", ".join(d["tax"]["modes"][x][lang] for x in s.get("modes") or [])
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
    title = f"{m['name_zh']}（{m['name']}）" if lang == "zh" and m.get("name_zh") else name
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
                L.append(f"[{t['see_more'].format(n=len(group), c=pick(c, 'title', lang))}]"
                         f"({gallery(lang, m=m['slug'], c=c['slug'])})\n")
    L.append(f"<sub>{t['updated'].format(d=today)}</sub>\n")
    return "\n".join(L)


# ---------- README ----------

README_T = {
    "en": {
        "tagline": "The screening room for AI video prompts: real work from every major model, each traced to the creator's own post.",
        "lead": ("**{n} cases from {c} creators and {all} models profiled**, plus {p} prompts you can copy right now. Video models "
                 "(Veo, Kling, Seedance and friends) generate pixels; code-writing models (Claude, GPT, Gemini) draw every "
                 "frame in code. Pick a model, pick what you're making, and see how it was actually done."),
        "models_h": "Pick a model", "models_intro": "Two ways to make AI video: models that generate pixels, and code-writing models that draw every frame. Numbers are cases in this collection.",
        "browse_h": "Browse by what you're making", "picks_h": "Editor's picks", "fresh_h": "Just in",
        "fresh_intro": "The newest work, posted in the last few days.",
        "compare_h": "Same prompt, many models", "compare_intro": "One idea, several models side by side. The quickest way to feel how they differ.",
        "compare_all": "All side-by-side tests →",
        "picks_intro": "The most striking work in the collection, at most three per model.",
        "saved_h": "Most saved", "saved_intro": "Ranked by bookmarks on the original post, the best signal of \"I want to reuse this\".",
        "copy_h": "Copy-ready prompts",
        "copy_intro": "Full prompts you can paste today: verbatim from creators for code-rendered video, and from model makers' openly licensed guides for video models.",
        "try": "Three to start with", "all_open": "All openly licensed official prompts →",
        "all_code": "Code-rendered prompts by category →",
        "craft_h": "Prompting craft", "craft_intro": "Each model listens differently. The short version:",
        "craft_more": "Camera moves, shot sizes, light, sound and per-model syntax →",
        "matrix_more": "Compare every model: length, resolution, sound, price →",
        "toolkit_more": "Directing code-rendered video: the director's toolkit →",
        "agent_h": "Use it from your agent",
        "agent_text": ("The whole collection is machine-readable: [`llms.txt`](llms.txt), "
                       "[`site/data.json`](site/data.json) (cases and models) and [`site/prompts.json`](site/prompts.json) "
                       "(full prompts). Or install the skill with `npx skills add {repo}` and ask your coding agent for "
                       "\"a video prompt like …\"."),
        "resources": "Tools, skills and guides", "method_h": "How entries are collected", "rights_h": "Rights and takedown",
        "contrib_h": "Contributing",
        "method": [
            "Candidates come from X, Reddit, Bilibili, YouTube, LINUX DO and model makers' own pages. Other people's lists are used only to find original posts, never copied.",
            "Every case links the creator's own post. Author, date, metrics and preview are checked by script against the live post.",
            "Descriptions, tags and craft notes are written for this list. A full prompt appears only when the creator published it in their own post or an open license covers it; otherwise the card points you to the source.",
            "No deepfakes of real people, no lookalikes of copyrighted characters, nothing NSFW.",
            "Metrics are snapshots from the date in the footer. Previews stream from the original posts and are not re-hosted.",
        ],
        "rights": ("Prompts, videos and thumbnails belong to their creators and are cited with a link to the source. Official prompts keep "
                   "their own open licenses, named beside each one. The curation, descriptions, translations, model notes and toolkit are "
                   "released under [CC BY 4.0](LICENSE). If you are a creator and want your work removed or credited differently, "
                   "[open an issue]({repo}/issues/new?template=creator-request.yml) and it will be handled quickly."),
        "contrib": "Made something worth adding? Read [contributing.md](contributing.md), then open an issue or pull request with the link to your post.",
    },
    "zh": {
        "tagline": "AI 视频提示词放映厅：覆盖各大模型的真实作品，每一条都能追到作者本人的原帖。",
        "lead": ("**{all} 个模型的档案，{n} 个案例，{c} 位创作者**，外加 {p} 条现在就能复制的完整提示词。视频模型（Veo、可灵、Seedance 等）直接生成画面；"
                 "代码模型（Claude、GPT、Gemini）写代码画出每一帧。先挑模型，再挑你要做什么，看别人到底是怎么做出来的。"),
        "models_h": "按模型挑", "models_intro": "做 AI 视频有两条路：视频模型直接出画面；会写代码的模型写出程序，一帧帧画出来。数字是本库收录的案例数。",
        "browse_h": "按你要做什么挑", "picks_h": "编辑精选", "fresh_h": "刚上新", "fresh_intro": "最近几天刚发出来的新作。", "picks_intro": "库里最好看的作品，每个模型最多三条。",
        "compare_h": "同题多模型对比", "compare_intro": "同一个创意，几个模型摆在一起出片，差别一眼就能看出来。", "compare_all": "全部对比案例 →",
        "saved_h": "收藏最多", "saved_intro": "按原帖收藏数排序。收藏数最能说明「我想拿来用」。",
        "copy_h": "直接复制的提示词",
        "copy_intro": "今天就能粘贴的完整提示词：代码成片部分逐字摘自创作者本人，视频模型部分来自厂商开放授权的官方指南。",
        "try": "先试这三条", "all_open": "全部开放授权的官方提示词 →", "all_code": "按题材看代码成片提示词 →",
        "craft_h": "提示词手法", "craft_intro": "每个模型吃提示词的方式不一样，最短版本：",
        "craft_more": "运镜、景别、光线、声音和各模型写法 →", "matrix_more": "全部模型对照：时长、分辨率、声音、价格 →",
        "toolkit_more": "代码成片怎么当导演：导演工具箱 →",
        "agent_h": "让你的 Agent 直接用",
        "agent_text": ("整个合集都能被程序读取：[`llms.txt`](llms.txt)、[`site/data.json`](site/data.json)（案例和模型）、"
                       "[`site/prompts.json`](site/prompts.json)（完整提示词）。也可以用 `npx skills add {repo}` 装 skill，"
                       "然后让编程 Agent「帮我找一个像……的视频提示词」。"),
        "resources": "工具、Skill 与教程", "method_h": "收录方法", "rights_h": "版权与下架", "contrib_h": "参与贡献",
        "method": [
            "候选来自 X、Reddit、B 站、YouTube、LINUX DO 和模型厂商官方页面。别人的合集只用来找原帖，不抄内容。",
            "每个案例都链到作者本人的帖子，作者、日期、数据和预览图由脚本对着原帖核对。",
            "说明、标签和手法笔记由本库撰写。只有作者在自己帖子里公开或开放协议覆盖时才放完整提示词，否则带你去原帖看。",
            "不收真人换脸、模仿版权角色和不适宜内容。",
            "收藏、浏览等数据是页脚日期那天的快照；预览视频直接从原帖加载，不转存。",
        ],
        "rights": ("提示词、视频和封面归原作者所有，这里引用并附原帖链接。官方提示词沿用各自的开放协议，逐条注明。整理、说明、译文、模型笔记和工具箱以 "
                   "[CC BY 4.0](LICENSE) 发布。如果你是作者，希望撤下作品或调整署名，请[提一个 issue]({repo}/issues/new?template=creator-request.yml)，会尽快处理。"),
        "contrib": "做出了值得收录的东西？请阅读 [contributing.zh-CN.md](contributing.zh-CN.md)，带上你的原帖链接提 issue 或 PR。",
    },
}


def stats(d):
    creators = {(e.get("platform", "x"), e["author"].lower()) for e in d["entries"]}
    models = {e["model"] for e in d["entries"]} | {s["model"] for s in d["open"]}
    copyable = sum(1 for e in d["entries"] if e.get("prompt")) + sum(1 for _ in open_prompts(d))
    return {"n": len(d["entries"]), "c": len(creators), "m": len(models), "all": len(d["models"]), "p": copyable}


def model_table(d, lang, group):
    t = T[lang]
    counts = Counter(e["model"] for e in d["entries"])
    src = page("readme", lang=lang)
    models = sorted((m for m in d["models"] if m["group"] == group), key=lambda m: (-counts[m["slug"]], m["name"]))
    engine = "code" if group == "code" else "generate"
    if engine == "generate":
        head = [t["model"], t["latest"], t["best"], f"{t['length']} · {t['resolution']}", t["audio"], t["cases"]]
    else:
        head = [t["model"], t["latest"], t["best"], t["cases"]]
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * (len(head) - 1) + "---:|"]
    for m in models:
        link = f"**[{model_name(m, lang)}]({rel(src, page('model', m['slug'], lang))})**<br><sub>{cell(pick(m, 'vendor', lang))}</sub>"
        ver = cell(m["version"]) + (f"<br><sub>{m['released']}</sub>" if m.get("released") else "")
        if m["status"] == "retired":
            ver += f"<br><sub>{STATUS['retired'][1 if lang == 'zh' else 0]}</sub>"
        row = [link, ver, cell(pick(m, "best", lang))]
        if engine == "generate":
            s = m.get("specs") or {}
            row += [f"<sub>{cell(pick(s, 'duration', lang))}<br>{cell(pick(s, 'resolution', lang))}</sub>",
                    f"<sub>{cell(pick(s, 'audio', lang))}</sub>"]
        row.append(str(counts[m["slug"]] or "—"))
        out.append("| " + " | ".join(row) + " |")
    return "\n".join(out)


def category_tiles(d, lang):
    cells, used = [], set()
    src = page("readme", lang=lang)
    for c in d["tax"]["categories"]:
        es = category_entries(d, c["slug"])
        if not es:
            continue
        cover = next((e for e in sorted(es, key=taste, reverse=True)
                      if (e.get("media") or {}).get("thumb") and not e["media"].get("dark") and e["id"] not in used
                      and (e["media"].get("width") or 0) >= (e["media"].get("height") or 0)), None)
        link = rel(src, page("category", c["slug"], lang))
        img = ""
        if cover:
            used.add(cover["id"])
            img = f'<a href="{link}"><img src="{esc(cover["media"]["thumb"])}" alt="{esc(pick(c, "title", lang))}" width="100%"></a><br>'
        cells.append(f'<td width="25%" valign="top">{img}<b><a href="{link}">{c["emoji"]} {esc(pick(c, "title", lang))}</a></b>'
                     f"<br><sub>{esc(T[lang]['cases_n'].format(n=len(es)))}</sub></td>")
    return table(cells, columns=4)


def starters(d):
    entries = [e for e in d["entries"] if e.get("prompt")]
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


def render_readme(d, lang, today):
    t, r = T[lang], README_T[lang]
    src = page("readme", lang=lang)
    s = stats(d)
    other = page("readme", lang="zh" if lang == "en" else "en")
    ranked = sorted(d["entries"], key=taste, reverse=True)
    since = (date.fromisoformat(today) - timedelta(days=3)).isoformat()
    fresh = diverse([e for e in ranked if str(e["date"])[:10] >= since], 6, per_model=2, landscape_only=True)
    compare = diverse([e for e in ranked if "compare" in (e.get("techniques") or [])], 6, per_model=2, landscape_only=True)
    nav = ([r["fresh_h"]] if len(fresh) >= 3 else []) + [r["models_h"], r["browse_h"], r["picks_h"], r["saved_h"], r["compare_h"], r["copy_h"], r["craft_h"]]
    L = ['<div align="center">\n',
         f'<a href="{gallery(lang)}"><img src="site/banner.png" alt="{NAME}" width="100%"></a>\n',
         f"# {NAME} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)\n",
         f"{r['tagline']}\n",
         f"{lang_switch(src, other, lang)}\n",
         f"**[{t['open_site']}]({gallery(lang)})**\n",
         " · ".join(f"[{name}](#{anchor(name)})" for name in nav) + "\n",
         "</div>\n",
         r["lead"].format(**s) + "\n"]

    if len(fresh) >= 3:
        L.append(f"## {r['fresh_h']}\n")
        L.append(r["fresh_intro"] + "\n")
        L.append(table([card(d, e, lang, detail_link(d, e, lang, src)) for e in fresh]) + "\n")

    L.append(f"## {r['models_h']}\n")
    L.append(r["models_intro"] + "\n")
    for group, names in MODEL_GROUPS.items():
        if any(m["group"] == group for m in d["models"]):
            L.append(f"### {names[1 if lang == 'zh' else 0]}\n")
            L.append(model_table(d, lang, group) + "\n")
    L.append(f"**[{r['matrix_more']}]({page('guide', 'model-matrix', lang)})**\n")

    L.append(f"## {r['browse_h']}\n")
    L.append(category_tiles(d, lang) + "\n")

    L.append(f"## {r['picks_h']}\n")
    L.append(r["picks_intro"] + "\n")
    picks = diverse(ranked, PICKS, landscape_only=True)
    L.append(table([card(d, e, lang, detail_link(d, e, lang, src)) for e in picks]) + "\n")

    L.append(f"## {r['saved_h']}\n")
    L.append(r["saved_intro"] + "\n")
    used = {e["id"] for e in picks} | {e["id"] for e in fresh}
    top = diverse([e for e in sorted(d["entries"], key=score, reverse=True) if e["id"] not in used], TOP,
                  per_model=6, per_category=4, landscape_only=True)
    L.append(table([card(d, e, lang, detail_link(d, e, lang, src)) for e in top]) + "\n")

    L.append(f"## {r['compare_h']}\n")
    L.append(r["compare_intro"] + "\n")
    L.append(table([card(d, e, lang, detail_link(d, e, lang, src)) for e in compare]) + "\n")
    L.append(f"**[{r['compare_all']}]({gallery(lang, t='compare')})**\n")

    L.append(f"## {r['copy_h']}\n")
    L.append(r["copy_intro"] + "\n")
    L.append(f"**{r['try']}**\n")
    for e in starters(d):
        L.append(f"- **{pick(e, 'title', lang)}** ({meta_line(d, e, lang)})\n")
        L.append("\n".join("  " + x if x else x for x in fence(e["prompt"]).splitlines()) + "\n")
    L.append(f"**[{r['all_open']}]({page('guide', 'open-prompts', lang)})** · "
             f"[{r['all_code']}]({page('category', 'showreel', lang)})\n")

    L.append(f"## {r['craft_h']}\n")
    L.append(r["craft_intro"] + "\n")
    L.append("| " + ("Model | Formula" if lang == "en" else "模型 | 公式") + " |")
    L.append("|---|---|")
    counts = Counter(e["model"] for e in d["entries"])
    for m in sorted(d["models"], key=lambda m: -counts[m["slug"]]):
        g = m.get("prompt_guide") or {}
        if pick(g, "short", lang) and m["status"] != "retired":
            L.append(f"| [{model_name(m, lang)}]({rel(src, page('model', m['slug'], lang))}) | {cell(pick(g, 'short', lang))} |")
    L.append("")
    L.append(f"**[{r['craft_more']}]({page('guide', 'prompting', lang)})** · "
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
    L.append(f"## {r['method_h']}\n")
    L.extend(f"- {x}" for x in r["method"])
    L.append("")
    L.append(f"## {r['rights_h']}\n")
    L.append(r["rights"].format(repo=REPO_URL) + "\n")
    L.append(f"## {r['contrib_h']}\n")
    L.append(r["contrib"] + "\n")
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
            modes = ", ".join(d["tax"]["modes"][x][lang] for x in s.get("modes") or [])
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
    t = T[lang]
    title = "Openly licensed official prompts" if lang == "en" else "开放授权的官方提示词"
    intro = ("Example prompts published by model makers under open licenses, grouped by model. Each keeps its source and license."
             if lang == "en" else "模型厂商以开放协议发布的示例提示词，按模型分组，逐条注明来源和协议。")
    L = guide_head(d, "open-prompts", title, intro, lang)
    for m in d["models"]:
        opens = list(open_prompts(d, m["slug"]))
        if not opens:
            continue
        L.append(f"## {model_name(m, lang)}\n")
        for s, p in opens:
            L.extend(render_open_block(s, p, lang))
    L.append(f"<sub>{t['updated'].format(d=today)}</sub>\n")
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
    L.append(f"{pick(c, 'intro', lang)} {pick(c, 'credit', lang)} [↗]({c['credit_url']})\n")
    L.append("| " + ("Symptom | Fix" if lang == "en" else "症状 | 改法") + " |")
    L.append("|---|---|")
    for item in c["items"]:
        L.append(f"| {item[lang]} | {pick(item, 'fix', lang)} |")
    L.append("")
    return "\n".join(L)


# ---------- site and machine-readable outputs ----------

def site_data(d, today):
    keys = ("id", "model", "version", "category", "mode", "access", "styles", "techniques", "title", "title_zh", "url",
            "watch_url", "author", "author_name", "platform", "date", "description", "description_zh", "craft", "craft_zh",
            "prompt_lang", "prompt_url", "partial", "kind", "tools", "inputs", "effort", "note", "note_zh", "media",
            "metrics", "remakes", "quality", "pick")
    entries, prompts = [], {}
    for e in d["entries"]:
        row = {k: e.get(k) for k in keys}
        row["checks"] = checks(e)
        entries.append({k: v for k, v in row.items() if v not in (None, "", [], False, {})})
        if e.get("prompt"):
            prompts[e["id"]] = {k: e[k] for k in ("prompt", "prompt_en", "prompt_zh") if e.get(k)}
    opens = []
    for s, p in open_prompts(d):
        opens.append({"id": p["id"], "model": s["model"], "category": p["category"], "title": p["title"],
                      "title_zh": p["title_zh"], "styles": p.get("styles") or [], "techniques": p.get("techniques") or [],
                      "note": p.get("note"), "note_zh": p.get("note_zh"), "url": p.get("url") or s["source_url"],
                      "source": s["source_name"], "license": s["license"], "license_url": s["license_url"]})
        prompts[p["id"]] = {k: p[k] for k in ("prompt", "prompt_zh") if p.get(k)}
    data = {
        "updated": today, "stats": stats(d), "models": d["models"], "categories": d["tax"]["categories"],
        "groups": {k: {"en": v[0], "zh": v[1]} for k, v in MODEL_GROUPS.items()},
        "styles": d["tax"]["styles"], "techniques": d["tax"]["techniques"], "modes": d["tax"]["modes"],
        "synonyms": d["tax"].get("synonyms") or [],
        "access": d["tax"]["access"], "kinds": {k: {"en": v[0], "zh": v[1]} for k, v in KINDS.items()},
        "tools": TOOLS, "inputs": {k: {"en": v[0], "zh": v[1]} for k, v in INPUTS.items()},
        "checks": {k: {"en": v[1][0], "zh": v[1][1]} for k, v in CHECKS.items()},
        "langs": {k: {"en": v[0], "zh": v[1]} for k, v in LANGS.items()}, "platforms": PLATFORMS,
        "entries": entries, "open": opens, "toolkit": d["toolkit"], "craft": d["craft"], "resources": d["resources"],
        "hero": d["featured"]["hero"],
    }
    return data, prompts


def render_llms(d):
    s = stats(d)
    counts = Counter(e["model"] for e in d["entries"])
    lines = [f"# {NAME}", "",
             f"> {s['n']} AI video cases from {s['c']} creators across {s['m']} models, {s['p']} copy-ready prompts. "
             "Each case links the creator's own post.", "",
             "## Data", f"- [Cases, models and taxonomy (JSON)]({SITE_URL}site/data.json)",
             f"- [Full prompts keyed by case id (JSON)]({SITE_URL}site/prompts.json)", "", "## Models"]
    for m in d["models"]:
        lines.append(f"- [{m['name']} {m['version']}]({REPO_URL}/blob/main/models/{m['slug']}.md): "
                     f"{m['summary']} ({counts[m['slug']]} cases)")
    lines += ["", "## Guides", f"- [Prompting craft]({REPO_URL}/blob/main/guide/prompting.md)",
              f"- [Model comparison]({REPO_URL}/blob/main/guide/model-matrix.md)",
              f"- [Openly licensed official prompts]({REPO_URL}/blob/main/guide/open-prompts.md)",
              f"- [Director's toolkit for code-rendered video]({REPO_URL}/blob/main/guide/director-toolkit.md)", ""]
    return "\n".join(lines)


GENERATED_DIRS = ("models", "prompts", "zh-CN/models", "zh-CN/prompts", "guide", "zh-CN/guide")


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
    data, prompts = site_data(d, today)
    out["site/data.json"] = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    out["site/prompts.json"] = json.dumps(prompts, ensure_ascii=False, separators=(",", ":"))
    s = stats(d)
    tpl = (ROOT / "site" / "template.html").read_text()
    out["index.html"] = (tpl.replace("{{COUNT}}", str(s["n"])).replace("{{CREATORS}}", str(s["c"]))
                         .replace("{{MODELS}}", str(s["all"])).replace("{{PROMPTS}}", str(s["p"]))
                         .replace("{{UPDATED}}", today).replace("{{SITE_URL}}", SITE_URL).replace("{{REPO_URL}}", REPO_URL))
    urls = [SITE_URL, SITE_URL + "?lang=zh"]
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
    existing = {p.relative_to(ROOT).as_posix() for folder in GENERATED_DIRS for p in (ROOT / folder).glob("*.md")}
    orphans = sorted(existing - set(out))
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
