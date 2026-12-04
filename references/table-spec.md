# Table spec

Two modes share one template. Process mode below first, then structure mode.

## Columns — process mode

| # | Column | Content | Length |
|---|---|---|---|
| 1 | 阶段 | `【阶段X】名称（一句话说明）`, merged across its modules | name ≤ 10 字 |
| 2 | 工作模块 | `N. 动宾短语`, numbered across the whole table | ≤ 10 字 |
| 3 | 核心工作 | what → how; chains to the previous output; 1–2 `【】` highlights | 40–90 字 |
| 4 | 记忆钩子：<场景> | `〔场景动作〕：解释`; same scenario in every row | 15–40 字 |
| 5 | 关键产出 | noun phrases, `、` separated | ≤ 20 字 |
| 6 | 完成标准 | one precise, checkable condition; common professional terms OK, no obscure jargon | 20–35 字 |
| 7 | 官方依据 (optional) | `来源：一句提醒` | ≤ 50 字 |

## Columns — structure mode

| # | Column | Content | Length |
|---|---|---|---|
| 1 | 分层 | `名称（一句话说明）`, merged across its modules | name ≤ 8 字 |
| 2 | 模块 | `① 名词短语`, circled numbers across the whole table | ≤ 8 字 |
| 3 | 功能 | what problem it solves | ≤ 20 字 |
| 4 | 要点 | how to write it well; 1–2 `【】` highlights | 30–70 字 |
| 5 | 反例 | 1–2 concrete bad ways to write it, quoting the bad line where possible | 20–50 字 |
| 6 | 记忆钩子：<场景> | `〔场景物件〕：解释` | 15–40 字 |
| 7 | 官方依据 (optional) | `来源：一句提醒` | ≤ 60 字 |

## Parent grouping column

Add a leftmost column (default name 生命周期, or any name that fits) whenever a table's first column has many items. Group count: 2–3 comfortable, 4 normal maximum, 5+ only in special cases. Keep about 4 items or fewer per group. Applies to companion tables too (use `groups`). Keep the cell to the group name only (e.g. 从零搭建), no extra note. With this column present the colours shift one level left: parent group = purple, stage / layer = teal and brown alternating, module = plain dark cell with bold text.

## Cross-view companion

| Main mode | Companion | Columns |
|---|---|---|
| process | 执行流程表（体系搭好后反复运行时；≤ 5 步） | 步骤 ｜ 做什么 ｜ 记忆钩子 |
| process | 构成要素表 | 构成要素 ｜ 功能 ｜ 由哪些模块产出 ｜ 记忆钩子 |
| structure | 撰写 / 组装流程表 | 步骤 ｜ 做什么 ｜ 对应模块 |

Reference module numbers; never restate the master table's cells.

## Term glossary (companion table)

| Column | Content |
|---|---|
| 术语 | `中文（English）`, Chinese first |
| 定义 | one sentence: what it is ＋ what it is for |
| 记忆钩子 | `〔场景动作〕：解释`, same scenario as the master table |

## Markdown rendering

- Put the stage label only in the stage's first row; leave the cell empty in the others.
- Convert `【】` and `〔〕` to `**bold**`.
- Escape `|` inside cells.

## HTML rendering (assets/table-template.html)

Visual language (from the user's own reference table):

| Element | Style |
|---|---|
| Header row | purple `#5a2fb0`, hook column header teal-blue |
| Stage cell | purple block; all text same size as the module cells (16px); stage name yellow, one-line note cyan |
| Module cell | white bold text; background alternates teal / brown by stage |
| `【】` in core work | yellow (dark) / dark amber (light) |
| `〔〕` in hooks | cyan (dark) / deep teal (light) |
| 关键产出 | centred, bold, yellow |
| Row separators | dashed inside a stage, solid between stages |
| Font size | every table cell and header the same size (15px); emphasis comes from colour and weight, not size |

The template already handles light/dark, phone layout (rows stack into cards), the optional 官方依据 toggle and a "copy as Markdown" button. Only edit the JSON data block.

## Custom column names

When the fixed column names do not fit the topic (e.g. a solution-selection table), set `labels` in the JSON: `{"group": "分类", "module": "方案", "role": "一句话原理", "tips": "适合场景与优点", "pitfalls": "缺点 / 边界"}`. Keep the column order and the hook column.
