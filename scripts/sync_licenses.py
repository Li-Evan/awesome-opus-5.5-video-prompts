# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml"]
# ///
"""Keep a copy of each openly licensed source's LICENSE (and NOTICE, if any) under data/licenses/.

Apache-2.0, MIT and OpenMDW ask that copies carry the licence text. Run after adding a file to data/open/:
    uv run scripts/sync_licenses.py
"""
import re
import sys
import time
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "licenses"
MARKS = {"Apache-2.0": "Apache License", "MIT": "Permission is hereby granted", "MIT-0": "Permission is hereby granted",
         "OpenMDW-1.1": "OpenMDW"}
# a model card declares the licence but carries no text; use the code repository's copy of the same licence
FALLBACK = {"sana-video-gallery": "https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE"}


def raw(url):
    if url.startswith("https://github.com/"):
        return url.replace("https://github.com/", "https://raw.githubusercontent.com/").replace("/blob/", "/")
    if url.startswith("https://huggingface.co/"):
        return url.replace("/blob/", "/resolve/")
    return url


def fetch(url):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(raw(url), headers={"User-Agent": "license-sync"}), timeout=60) as r:
                return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if attempt == 3:
                raise
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            if attempt == 3:
                raise
        time.sleep(2 * (attempt + 1))


def main():
    OUT.mkdir(exist_ok=True)
    rows, problems = [], []
    for path in sorted((ROOT / "data" / "open").glob("*.yaml")):
        s = yaml.safe_load(path.read_text())
        lic, url = s["license"], FALLBACK.get(path.stem, s["license_url"])
        if lic not in MARKS:  # CC BY: a link to the licence satisfies it
            rows.append((path.stem, s["source_name"], s["source_url"], lic, None, None))
            continue
        text = fetch(url)
        if not text or MARKS[lic] not in text:
            problems.append(f"{path.stem}: no {lic} text at {url}")
            continue
        (OUT / f"{path.stem}.txt").write_text(text if text.endswith("\n") else text + "\n")
        notice = None
        if lic == "Apache-2.0":
            m = re.match(r"(https://(?:github\.com|huggingface\.co)/[^/]+/[^/]+/blob/[^/]+)/", url)
            for name in ("NOTICE", "NOTICE.txt", "NOTICE.md"):
                body = m and fetch(f"{m.group(1)}/{name}")
                if body and body.strip() and not body.lstrip().startswith("<"):
                    notice = f"{path.stem}.NOTICE.txt"
                    (OUT / notice).write_text(body if body.endswith("\n") else body + "\n")
                    break
        rows.append((path.stem, s["source_name"], s["source_url"], lic, f"{path.stem}.txt", notice))
    lines = ["# Licences of the official prompts", "",
             "Each set in [`data/open/`](../open) is copied from the source below under its licence. "
             "The copies keep the licence text (and the NOTICE file when the source has one). "
             "Changes made here are listed in each set's `change_note`; Chinese translations were added.", "",
             "| Set | Source | Licence | Text | Notice |", "|---|---|---|---|---|"]
    for stem, name, src, lic, text, notice in rows:
        link = f"[{text}]({text})" if text else "[creativecommons.org](https://creativecommons.org/licenses/by/4.0/)"
        lines.append(f"| `{stem}` | [{name}]({src}) | {lic} | {link} | {f'[{notice}]({notice})' if notice else '—'} |")
    (OUT / "README.md").write_text("\n".join(lines) + "\n")
    print(f"{len(rows)} sets listed, {sum(1 for r in rows if r[4])} licence copies, {sum(1 for r in rows if r[5])} notices")
    for p in problems:
        print("MISSING", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
