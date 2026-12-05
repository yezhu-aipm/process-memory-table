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
- [ ] 0. Choose the mode (process / structure) and the tier (精简 / 标准 / 详细, default 详细)
- [ ] 1. Research official sources
- [ ] 2. Build the skeleton
- [ ] 3. Write the main cells
- [ ] 4. Pick ONE scenario and write hooks
- [ ] 5. Assemble the master table
- [ ] 6. Add the cross-view table + other companion tables (full doc → 6b skeleton)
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

### 0b. Choose the depth tier

| Tier | Trigger words | Output | Use for |
|---|---|---|---|
| **精简档** | 精简、速记、快速了解、一张表 | Master table + mnemonic + sources | Quick overview, memorising before an interview |
| **标准档** | 标准、常规 | Master table + 「一、本质 / 选型」 table + the 2–3 most important companions + glossary | Understanding a topic well enough to discuss it |
| **详细档（default）** | 详细、完整、细致、像评测体系那样 | Full 6b document: 本质表 + every companion rated 值得补 + 原则 + 术语 + 口诀 + 来源; add a **案例走查** of the user's own project when one is known | Topics the user will actually build or lead |

- **详细档 is the standard for every output** (the user fixed this on 2026-12-05): master table + every 值得补 companion. Drop to 标准档 / 精简档 only when the user explicitly asks for it in that request; never choose a lighter tier on your own to save effort.
- **Tiers change only the companion tables. The master table is identical in every tier**: its size is set by the content, not by the tier (evaluation needed 6×18 because it has many distinct work products; Multi-Agent needed 4×12 because it is mostly judgement calls). Never split modules to look thorough.
- State the tier in one line at the top of the reply (`按详细档输出`).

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

**Triage every candidate companion before building it:**

| Rating | Test | Tier that includes it |
|---|---|---|
| 值得补 | Answers a question the master table leaves open AND the user will need it when doing the work (e.g. 怎么选、怎么拆、评测维度、提示词原则) | 详细档 (top 2–3 also in 标准档) |
| 可选 | Useful but mostly overlaps another table or another doc (e.g. a role table that repeats the evaluation one) | Not built; offered in one line at the end |
| 不建议 | Changes fast or belongs to engineering, not product (framework comparisons, state-management internals) | Never |

Each companion opens with `⭐说明：对应总表第 X 步` and is placed in master-table step order; when you insert one, renumber the others and update every `（见二-N）` pointer in the master table.

**案例走查 (when the user has a matching project):** walk the master table's key decisions through the user's own project — 分类（按阶段）｜关键判断｜项目里的做法｜状态. Mark each row **已定** (the user decided it) or **建议** (your proposal, needs confirmation); never present a suggestion as the user's decision.

**Pick companions by what the topic needs, not by a fixed list.** A finished doc on evaluation needed 7 sub-tables (数据构成、Rubric、Grader、报告、Badcase 定位…); a RAG doc needed 4 (选型、链路构成、切分与检索对比、评测指标); a Multi-Agent doc needed 9 (编排模式、怎么选、拆分边界、委派任务书、提示词原则、护栏、评测维度、常见问题、案例走查). Each companion must answer a question the master table leaves open; if a sibling doc already has the table (e.g. Badcase 细分排查), point to it instead of copying.

### 6b. Document skeleton (finished-doc layout)

When the output is a full document rather than a single table, lay it out like the user's finalized docs:

```
【主题】标题 Vx.x——作者
作者：<署名> · 参考 <官方来源> 整理。<N 个阶段、M 个模块，记忆钩子统一用〔场景〕>
一、<前置表格>（可选，见下）   ← 放在总表之前，先给看懂总表需要的底子
二、总表                        ← 主表（左侧上级分组 + 阶段 + 模块…）
   二-1.【名称】<子表>          ← 每张子表首行写「⭐说明：对应总表第 X 步。」+ 一句用途
   二-2.【名称】<子表>             构成要素类子表最后加「总表」列，写对应模块编号
三、原则 / 角色分工             ← 拿不准时回看的 5–8 条
四、核心术语对照                ← 中文（English）｜定义｜记忆钩子，按分组
口诀 + 官方来源
```

- **Pre-tables (前置表格) — the master table does not have to come first.** When the reader needs one piece of background to understand the master table, put that table *before* it (JSON `pre`, same format as `extras`; the page then titles the master table 「二、总表」, override with `mainTitle`). Examples: in AI 方案选型, the 「大语言模型 vs 代码程序」 comparison reads better first; in the evaluation doc, the overview table before the 搭建流程 helps. **At most 2 pre-tables; prefer 1 or none.** Use one only when the master table is clearly harder to read without it; everything else stays a sub-table after the master table. Number them 一、 (two → 一-1、一-2) so the master table stays 二 and sub-tables stay 二-N. A 本质 / 选型 table that is not needed to read the master table goes after it as an ordinary companion.
- Sub-table titles use `【】` around the object name (`二-3.【RAG 评测】指标`); quotes inside text use `「」`.
- Every sub-table still obeys the grouping rule and the ~5×5 size limit.

### 7. Quality check (feedback loop)

- [ ] Mode matches what the user wants to know (order vs composition)
- [ ] Every module traces to an official source; nothing invented
- [ ] Exactly one scenario; each hook mirrors its row
- [ ] Process: most core-work cells chain to the previous output. Structure: no component overlaps another
- [ ] Cross-view tables reference module numbers instead of repeating content
- [ ] Process: every row has a checkable 完成标准; one-time build and repeated execution are not mixed in the master table
- [ ] Confusable-concepts table present; glossary has no duplicates of other tables
- [ ] Every link is a page that was actually opened
- [ ] Full doc: each sub-table opens with ⭐说明 naming the master-table steps it serves; the set of sub-tables fits this topic

Fix and re-check until all pass.

### 8. Render

- **Deliver both, every time:** the visual HTML table (for the user to read) **and** a `.md` file of the same content (for pasting into other AI chats — AI reads Markdown tables more accurately and with fewer tokens). Build the HTML from the JSON, then run `python scripts/to_markdown.py data.json > <title>.md`; name both files after the document title.
- No HTML possible in the environment → Markdown only, and say so in one line.
- HTML: copy [assets/table-template.html](assets/table-template.html) and replace only the JSON in `<script type="application/json" id="data">` (set `"mode"`). Schema at the top of the file; filled examples: [assets/example-ai-eval.json](assets/example-ai-eval.json) (process), [assets/example-system-prompt.json](assets/example-system-prompt.json) (structure).
- `python scripts/to_markdown.py data.json` turns the same JSON into Markdown.
- Line breaks inside a cell: write `\n` in the JSON (cells use `white-space: pre-line`); `<br>` is escaped and shows as text.
- The header comment of the template also mentions the data tag, so when injecting by script, match the real tag on its own line (`\n<script type="application/json" id="data">`), not the first occurrence.
- Pre-tables: put them in `pre` (rendered above the master table, also in the Markdown); `mainTitle` sets the master table's heading (default 「二、总表」).
- Process example with a full finished-doc layout: [assets/example-rag.json](assets/example-rag.json).
- 详细档 example (the reference for depth): [assets/example-multi-agent.json](assets/example-multi-agent.json).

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
