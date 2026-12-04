---
name: process-memory-table
description: Researches official documentation (Anthropic, OpenAI and other primary sources) and turns a topic into one master table with a single-scenario memory hook column plus companion tables. Two modes - process (stage × step, e.g. how to build an eval system) and structure (layer × component, e.g. what a System Prompt, PRD or Agent is made of). Use when the user asks to learn, summarize, memorize or present a 搭建流程 / 从零到一 / 工作流程 / 方法论, or the 结构 / 构成模块 / 组成要素 / 架构 / 框架 / 体系 of something, wants it 结构化、可复用、做成大表格, or asks for 记忆钩子 / 生活化比喻 / 口诀.
---

# Process Memory Table

Turn a topic into one table the user can read top to bottom and remember through a single everyday scenario, backed by official sources.

Quality bars — read the one matching the chosen mode before writing:
- Process mode: [references/example-ai-eval.md](references/example-ai-eval.md)
- Structure mode: [references/example-system-prompt.md](references/example-system-prompt.md)

## Workflow

Copy this checklist and tick it off:

```
Progress:
- [ ] 0. Choose the mode (process / structure)
- [ ] 1. Research official sources
- [ ] 2. Build the skeleton
- [ ] 3. Write the main cells
- [ ] 4. Pick ONE scenario and write hooks
- [ ] 5. Assemble the master table
- [ ] 6. Add the cross-view table + other companion tables
- [ ] 7. Run the quality check, fix, re-check
- [ ] 8. Render (Markdown, or HTML from the template)
```

### 0. Choose the mode

| Mode | The user wants to know | Signals | Master table | Cross-view companion |
|---|---|---|---|---|
| **process** | how to do it, in what order | 流程、步骤、怎么搭、从零到一、落地、迭代 | 阶段 × 工作模块 | 构成要素表（零件清单）, when the process builds a system; 执行流程表, when the built system is then run repeatedly |
| **structure** | what it is made of | 结构、构成、组成、模块、要素、架构、骨架、模板 | 分层 × 模块 | 撰写 / 组装流程表（组装说明）, when order matters |

- An artefact you write or assemble (System Prompt, PRD, Skill, Agent architecture) → structure.
- An activity that runs over time (evaluation, RAG rollout, launch) → process.
- Signals from both → structure is the master table, process is the companion.
- Truly unclear and the user is present → ask one short question. Otherwise pick and state the choice in one line.

### 1. Research official sources

Search and read the primary sources; never write from memory. For AI topics, start with Anthropic and OpenAI (docs, engineering blog, cookbook); cover at least two independent official sources. Note title, URL, date and key claims. Details: [references/research-guide.md](references/research-guide.md). No search tool → say so in one line and mark the output unverified.

### 2. Build the skeleton

- **Process:** 4–7 stages in time order, 2–4 modules each, 12–20 in total; the last stage loops back (iteration, monitoring).
- **Structure:** 3–5 layers grouped by function (e.g. 身份层 / 行为层 / 输出层 / 防护层), 8–14 components in total.
- Either way: each module owns one thing; no two modules own the same decision.
- **Grouping rule (applies to every table, master or companion):** when the first column has many items, add a parent grouping column on the left. Number of groups: **2–3 is the comfortable range, 4 is the normal maximum; 5 or more only in special cases** where merging would distort the content. Each group should also stay small (about 4 items or fewer). Pick groups that fall naturally out of the content (e.g. 生命周期：从零搭建 / 首次评测 / 持续运行; 变更影响：局部改动 / 全局改动 / 日常维护). Write only the group name in the cell. In the JSON set `phase` on each stage and `phaseLabel` for the column name; for companion tables use `groups`. Reason: working memory holds about 4 chunks; beyond that readers lose the overview.

### 3. Write the main cells

- **Process — 核心工作:** 1–2 sentences, what → how. From module 2 on, open with the previous module's output where it fits (`把上一步的「成功标准」拆成……`).
- **Process — 完成标准:** one precise, checkable sentence (about 20–35 字) saying when the module is done, e.g. `每条数据都有标准答案或判断条件；两位专家独立判卷结论一致`. Precision first, in natural spoken Chinese: keep the specific condition, use professional terms only where they carry meaning, and do not swap plain verbs for formal ones (排好 not 排定, 保存 not 留存) or add bracketed glosses — formality adds no information. Not a restatement of 关键产出.
- **Structure — 功能 / 要点 / 反例:** 功能 = what problem the component solves (short phrase); 要点 = how to write it well; 反例 = 1–2 concrete bad ways to write it, quoting the bad line where possible.
- Mark 1–2 key phrases per cell with `【】` (rendered yellow).

### 4. One scenario, isomorphic hooks

Pick ONE everyday scenario and map every module onto it. Never switch metaphors mid-table.
- Process: each hook is an **action** in the scenario (`〔把考卷拆成多种题型〕`).
- Structure: each hook is an **item** in the scenario's kit (`〔工牌和岗位职责书〕`).

Format: `〔场景动作或物件〕：一句解释` (`〔〕` rendered cyan). Before committing, trial-write the first, a middle and the last hook; if any feels forced, change scenario. Guide: [references/memory-hook-guide.md](references/memory-hook-guide.md).

### 5. Master table

| Mode | Columns (fixed order) |
|---|---|
| process | 阶段 ｜ 工作模块 ｜ 核心工作 ｜ 记忆钩子：<场景> ｜ 关键产出 ｜ 完成标准 |
| structure | 分层 ｜ 模块 ｜ 功能 ｜ 要点 ｜ 反例 ｜ 记忆钩子：<场景> |

Optional last column for both: 官方依据 (one cited reminder per row). Full spec: [references/table-spec.md](references/table-spec.md).

### 6. Companion tables

1. **Cross-view tables** (see step 0). In process mode, separate the one-time **搭建流程** (master table) from the repeated **执行流程** (what happens on every run): give the latter its own table, placed right after the master table. Keep it light enough to start from: **at most 5 steps and 3 columns** (步骤 ｜ 做什么 ｜ 记忆钩子), ideally summarised as a few one-character verbs (e.g. 跑、判、比、定). Fold fine-grained steps into these instead of listing them. Keep it short and reference the master table's module numbers so the two never repeat each other. Skip it if the other view adds nothing (e.g. a structure with no meaningful build order).
2. **Merged tables** — when two companion tables continue each other left to right (e.g. 评谁 → 从哪些方面评), merge them into one table with merged group cells (`groups` in the JSON) and number list items inside a cell (①②③), one per line, so the explanation column lines up.
3. **Module expansion** — when one master-table row needs a long list (e.g. every evaluation dimension with its metrics and thresholds), expand it in its own companion table and point to it from that row (`先按下方「评测的四个层面」分层`). Keep every companion table scannable: **at most about 5 rows and 5 columns, one short phrase per cell**; detail beyond that belongs in the master table's later modules, not in the companion.
4. **Reusable template** — when the topic yields an artefact (a prompt, a doc), give a copyable skeleton as a `code` extra, commented with module numbers.
5. **Confusable concepts (always)** — 2–4 pairs the learner mixes up: 概念 ｜ 区别 / 回答的问题 ｜ 具体例子 ｜ 记忆钩子.
6. Optional: method comparison, vendor comparison, core principles (5–8 rows).
7. **Term glossary** — 术语 ｜ 定义 ｜ 记忆钩子. 术语 = `中文（English）`; 定义 = what it is + what it is for, one sentence; hooks in the same scenario. Skip terms already explained in another companion table.
8. Mnemonic — 3–4 lines covering every stage or layer.
9. Sources — only pages actually read.

### 7. Quality check (feedback loop)

- [ ] Mode matches what the user wants to know (order vs composition)
- [ ] Every module traces to an official source; nothing invented
- [ ] Exactly one scenario; each hook mirrors its row
- [ ] Process: most core-work cells chain to the previous output. Structure: no component overlaps another
- [ ] Cross-view tables reference module numbers instead of repeating content
- [ ] Process: every row has a checkable 完成标准; one-time build and repeated execution are not mixed in the master table
- [ ] Confusable-concepts table present; glossary has no duplicates of other tables
- [ ] Every link is a page that was actually opened

Fix and re-check until all pass.

### 8. Render

- Default: Markdown.
- Visual / shareable / printable: copy [assets/table-template.html](assets/table-template.html) and replace only the JSON in `<script type="application/json" id="data">` (set `"mode"`). Schema at the top of the file; filled examples: [assets/example-ai-eval.json](assets/example-ai-eval.json) (process), [assets/example-system-prompt.json](assets/example-system-prompt.json) (structure).
- `python scripts/to_markdown.py data.json` turns the same JSON into Markdown.

## Follow-up requests

| User says | Do |
|---|---|
| 精简一点 | Keep rows and columns; shorten cell text |
| 分不清 A 和 B | Add A vs B to the confusable table and rewrite both rows |
| 钩子乱 / 换个场景 | Re-pick one scenario; rewrite every hook |
| 我要的是结构 / 流程 | Switch mode; the old main table becomes the cross-view companion |
| 加官方依据 | Add the 官方依据 column |

## Standalone prompt

[system-prompt.md](system-prompt.md) carries the same workflow as a paste-in system prompt for chat models without skill support.
