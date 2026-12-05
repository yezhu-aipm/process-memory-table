#!/usr/bin/env python3
"""Convert a process-memory-table data JSON (same schema as assets/table-template.html) to Markdown.

Usage: python scripts/to_markdown.py data.json > table.md
"""
import json
import re
import sys

CN = "一二三四五六七八九十"
CIRCLED = "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳"


def sections(xs):
    out = []
    for x in xs:
        out += ["", f"## {x['title']}", ""]
        if x.get("lead"):
            out += [md(x["lead"]), ""]
        if x.get("groups"):
            out += ["| " + " | ".join(x["headers"]) + " |", "|" + "---|" * len(x["headers"])]
            for g in x["groups"]:
                for ri, r in enumerate(g["rows"]):
                    head = g["head"] if ri == 0 else [""] * len(g["head"])
                    tail = g.get("tail", []) if ri == 0 else [""] * len(g.get("tail", []))
                    out.append("| " + " | ".join(md(c) for c in head + r + tail) + " |")
        elif x.get("code"):
            out += ["```xml", x["code"], "```"]
        else:
            out += ["| " + " | ".join(x["headers"]) + " |", "|" + "---|" * len(x["headers"])]
            out += ["| " + " | ".join(md(c) for c in r) + " |" for r in x["rows"]]
        if x.get("foot"):
            out += ["", md(x["foot"])]
    return out


def md(s):
    s = str(s or "")
    s = re.sub(r"【(.+?)】", r"**\1**", s)
    s = re.sub(r"〔(.+?)〕", r"**\1**", s)
    return s.replace("|", "\\|").replace("\n", "<br>")


def main(path):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    out = [f"# {d['title']}", "", md(d.get("subtitle", "")), ""]
    structure = d.get("mode") == "structure"
    has_official = any(m.get("official") for g in d["stages"] for m in g["modules"])
    hook = f"记忆钩子：{d.get('scenario', '')}"
    if structure:
        cols = [("模块", "module"), ("功能", "role"), ("要点", "tips"), ("反例", "pitfalls"), (hook, "hook")]
    else:
        cols = [("工作模块", "module"), ("核心工作", "work"), (hook, "hook"), ("关键产出", "output"), ("完成标准", "done")]
    labels = d.get("labels", {})
    cols = [(labels.get(k, h), k) for h, k in cols]
    if has_official:
        cols.append((labels.get("official", "官方依据"), "official"))
    phased = any(g.get("phase") for g in d["stages"])
    head = ([d.get("phaseLabel", "生命周期")] if phased else []) + [labels.get("group", "分层" if structure else "阶段")] + [c[0] for c in cols]
    out += sections(d.get("pre", []))
    if d.get("pre"):
        out += ["", "## " + d.get("mainTitle", "二、总表"), ""]
    out += ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    n = 0
    last_phase = None
    for gi, g in enumerate(d["stages"]):
        label = CN[gi] if gi < len(CN) else str(gi + 1)
        for ri, m in enumerate(g["modules"]):
            n += 1
            num = CIRCLED[n - 1] if structure and n <= len(CIRCLED) else f"{n}."
            if ri == 0:
                stage = f"**{md(g['name'])}**（{md(g['note'])}）" if structure else f"**阶段{label}：{md(g['name'])}**（{md(g['note'])}）"
            else:
                stage = ""
            lead = []
            if phased:
                lead = [f"**{md(g.get('phase'))}**" if ri == 0 and g.get("phase") != last_phase else ""]
                if ri == 0:
                    last_phase = g.get("phase")
            row = lead + [stage] + [f"{num} {md(m['module'])}" if key == "module" else md(m.get(key)) for _, key in cols]
            out.append("| " + " | ".join(row) + " |")
    out += sections(d.get("extras", []))
    if d.get("mnemonic"):
        out += ["", "## 记忆口诀", ""] + [f"> {l}" for l in d["mnemonic"]["lines"]]
        if d["mnemonic"].get("note"):
            out += ["", d["mnemonic"]["note"]]
    if d.get("sources"):
        out += ["", "## 参考来源", ""]
        out += [f"- [{s['title']}]({s['url']})" + (f"（{s['note']}）" if s.get("note") else "") for s in d["sources"]]
    print("\n".join(out))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python scripts/to_markdown.py data.json")
    main(sys.argv[1])
