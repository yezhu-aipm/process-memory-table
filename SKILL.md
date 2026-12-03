---
name: process-memory-table
description: Researches official documentation (Anthropic, OpenAI and other primary sources) for a process, methodology or writing framework, then turns it into one structured "stage × module" master table with a single-scenario memory hook column, key outputs, and companion tables for confusable concepts, methods, principles and terms. Use when the user asks to learn, summarize, memorize or present a "搭建流程 / 从零到一流程 / 工作流程 / 方法论 / 撰写架构 / 框架 / 体系", wants it 结构化、可复用、做成大表格, or asks for 记忆钩子 / 生活化比喻 / 口诀.
---

# Process Memory Table

Turn "how do I build X from zero and keep it running" into one table the user can read top to bottom and remember through a single everyday scenario.

The finished example in [references/example-ai-eval.md](references/example-ai-eval.md) is the quality bar. Read it before writing a new table.

## Workflow

Copy this checklist and tick it off:

```
Progress:
- [ ] 1. Research official sources
- [ ] 2. Build the stage → module skeleton
- [ ] 3. Write chained core-work cells
- [ ] 4. Pick ONE scenario and write hooks
- [ ] 5. Assemble the master table
- [ ] 6. Add companion tables, mnemonic, sources
- [ ] 7. Run the quality check, fix, re-check
- [ ] 8. Render (Markdown, or HTML from the template)
```

### 1. Research official sources

Search and read the primary sources; do not write the table from memory. For AI topics, start with Anthropic and OpenAI (docs, engineering blog, cookbook). Cover at least two independent official sources. Note each source's title, URL, date and its key claims about the process.

Source priority and search tips: [references/research-guide.md](references/research-guide.md).

If no search tool is available, say so in one line and mark the output as unverified.

### 2. Build the skeleton

- 4–7 stages in time order; 2–4 modules per stage; 12–20 modules in total.
- Each module does one thing. No two modules own the same decision (e.g. thresholds in one module, veto rules in another).
- The last stage closes the loop: iteration, monitoring, continuous operation.
- Each stage gets a short name plus a one-line "what this stage answers", e.g. `拆解评测维度（明确考哪些能力）`.

### 3. Write core work, chained

Each cell: 1–2 sentences, "what to do" then "how". From module 2 on, open with the previous module's output where it fits: `把上一步的「成功标准」拆成……`, `按「用户任务清单」收集……`. Mark the 1–2 key action phrases with `【】` (rendered yellow).

### 4. One scenario, isomorphic hooks

Pick ONE everyday scenario that has its own full process and map every module onto a concrete action inside it. Never switch metaphors mid-table; this is the user's top complaint. Format: `〔场景动作〕：一句解释` (`〔〕` rendered cyan).

If the user names a scenario, use it. Otherwise choose using [references/memory-hook-guide.md](references/memory-hook-guide.md).

### 5. Master table

Columns, fixed order:

| 阶段 | 工作模块 | 核心工作 | 记忆钩子：<场景名> | 关键产出 |

- Stage cell merged across its modules: `【阶段X】名称（一句话说明）`.
- Modules numbered 1…N across the whole table.
- 关键产出 = noun phrases (documents, lists, reports), never sentences.
- Optional 6th column `官方要点`: one cited reminder per row, naming the source.

Full spec and styling: [references/table-spec.md](references/table-spec.md).

### 6. Companion tables

Anything that does not fit a cell goes into small tables after the master table:

- **Confusable concepts (always)** — the 2–4 concepts a learner mixes up, columns: 概念 ｜ 回答的问题 ｜ 具体例子 ｜ 场景比喻.
- Method comparison — when one step has several approaches.
- Core principles — 5–8 rows.
- Term glossary — columns 术语 ｜ 定义 ｜ 记忆钩子. 术语 = `中文（English）`; 定义 = one sentence on what it is and what it is for; 记忆钩子 = `〔场景动作〕：解释` in the same scenario as the master table.
- Mnemonic — 3–4 lines covering every stage.
- Reusable template — when the topic produces an artefact (a prompt, a doc, a config), give a copyable skeleton as a `code` extra.
- Sources — only pages actually read.

### 7. Quality check (feedback loop)

Check the draft against every item; fix and re-check until all pass:

- [ ] Every module traces to an official source; nothing invented
- [ ] Exactly one scenario; each hook mirrors its row's real work
- [ ] Most core-work cells from row 2 on reference the previous output
- [ ] No overlapping modules; the last stage loops back
- [ ] Confusable-concepts table present
- [ ] Every link is a page that was actually opened

### 8. Render

- Default: Markdown (master table first, then companion tables).
- When the user wants it visual, shareable or printable: copy [assets/table-template.html](assets/table-template.html), replace only the JSON inside `<script type="application/json" id="data">`, keep everything else. Schema is documented at the top of that file; [assets/example-ai-eval.json](assets/example-ai-eval.json) is a filled example.
- With the JSON in hand, run `python scripts/to_markdown.py data.json` to get the identical Markdown version instead of retyping it.

## Follow-up requests

| User says | Do |
|---|---|
| 精简一点 | Keep stages, modules and columns; shorten cell text |
| 分不清 A 和 B | Add A vs B to the confusable table and rewrite both rows so the boundary is explicit |
| 钩子乱 / 换个场景 | Re-pick one scenario and rewrite every hook in it |
| 加官方依据 | Add the 官方要点 column |

## Standalone prompt

[system-prompt.md](system-prompt.md) carries the same workflow as a paste-in system prompt for chat models without skill support.
