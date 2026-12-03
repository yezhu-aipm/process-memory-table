#!/usr/bin/env python3
"""Convert a process-memory-table data JSON (same schema as assets/table-template.html) to Markdown.

Usage: python scripts/to_markdown.py data.json > table.md
"""
import json
import re
import sys

CN = "一二三四五六七八九十"


def md(s):
    s = str(s or "")
    s = re.sub(r"【(.+?)】", r"**\1**", s)
    s = re.sub(r"〔(.+?)〕", r"**\1**", s)
    return s.replace("|", "\\|").replace("\n", " ")


def main(path):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    out = [f"# {d['title']}", "", md(d.get("subtitle", "")), ""]
    has_official = any(m.get("official") for g in d["stages"] for m in g["modules"])
    head = ["阶段", "工作模块", "核心工作", f"记忆钩子：{d.get('scenario', '')}", "关键产出"]
    if has_official:
        head.append("官方要点")
    out += ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    n = 0
    for gi, g in enumerate(d["stages"]):
        label = CN[gi] if gi < len(CN) else str(gi + 1)
        for ri, m in enumerate(g["modules"]):
            n += 1
            stage = f"**阶段{label}：{md(g['name'])}**（{md(g['note'])}）" if ri == 0 else ""
            row = [stage, f"{n}. {md(m['module'])}", md(m["work"]), md(m["hook"]), md(m["output"])]
            if has_official:
                row.append(md(m.get("official")))
            out.append("| " + " | ".join(row) + " |")
    for x in d.get("extras", []):
        out += ["", f"## {x['title']}", ""]
        if x.get("lead"):
            out += [md(x["lead"]), ""]
        if x.get("code"):
            out += ["```xml", x["code"], "```"]
        else:
            out += ["| " + " | ".join(x["headers"]) + " |", "|" + "---|" * len(x["headers"])]
            out += ["| " + " | ".join(md(c) for c in r) + " |" for r in x["rows"]]
        if x.get("foot"):
            out += ["", md(x["foot"])]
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
