"""Compara la estructura de bloques que produce python-markdown (el que usa el
generador del PDF) contra markdown-it-py (CommonMark estricto, el criterio de
GitHub). Cualquier discrepancia es una incompatibilidad que puede estar
degradando el PDF sin que se note en GitHub."""
import re, pathlib, collections

import markdown
from markdown_it import MarkdownIt

SRC = pathlib.Path("/home/user/materias-luis/electronica-digital")

BOX, BOXCHK, NBSP = "☐", "☑", " "


def prep(raw):
    """Mismo preprocesado que usa el generador."""
    lines = raw.split("\n")
    for i, l in enumerate(lines):
        if l.startswith("# "):
            lines[i] = ""
            break
    raw = "\n".join(lines)
    raw = re.sub(r"^(\s*)- \[ \] ", lambda m: f"{m.group(1)}- {BOX}{NBSP}", raw, flags=re.M)
    raw = re.sub(r"^(\s*)- \[[xX]\] ", lambda m: f"{m.group(1)}- {BOXCHK}{NBSP}", raw, flags=re.M)
    return raw


def pymd_counts(raw):
    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "toc", "attr_list"])
    h = md.convert(raw)
    return {
        "h2": len(re.findall(r"<h2", h)),
        "h3": len(re.findall(r"<h3", h)),
        "ol": len(re.findall(r"<ol", h)),
        "ul": len(re.findall(r"<ul", h)),
        "li": len(re.findall(r"<li", h)),
        "pre": len(re.findall(r"<pre", h)),
        "table": len(re.findall(r"<table", h)),
        "tr": len(re.findall(r"<tr", h)),
    }


def mdit_counts(raw):
    mi = MarkdownIt("commonmark").enable("table")
    toks = mi.parse(raw)
    c = collections.Counter(t.type for t in toks)
    return {
        "h2": sum(1 for t in toks if t.type == "heading_open" and t.tag == "h2"),
        "h3": sum(1 for t in toks if t.type == "heading_open" and t.tag == "h3"),
        "ol": c.get("ordered_list_open", 0),
        "ul": c.get("bullet_list_open", 0),
        "li": c.get("list_item_open", 0),
        "pre": c.get("fence", 0) + c.get("code_block", 0),
        "table": c.get("table_open", 0),
        "tr": c.get("tr_open", 0),
    }


KEYS = ["h2", "h3", "ol", "ul", "li", "pre", "table", "tr"]
tot = collections.Counter()
print(f"{'archivo':38s} " + " ".join(f"{k:>7s}" for k in KEYS))
print("-" * 105)
for f in sorted(SRC.glob("*.md")):
    raw = prep(f.read_text(encoding="utf-8"))
    a, b = pymd_counts(raw), mdit_counts(raw)
    diffs = {k: a[k] - b[k] for k in KEYS}
    if any(diffs.values()):
        print(f"{f.name:38s} " + " ".join(
            (f"{diffs[k]:+7d}" if diffs[k] else f"{'.':>7s}") for k in KEYS))
        for k, v in diffs.items():
            tot[k] += abs(v)
    else:
        print(f"{f.name:38s} " + " ".join(f"{'ok':>7s}" for k in KEYS))
print("-" * 105)
print("desviación total (python-markdown vs CommonMark):", dict(tot) or "NINGUNA")
