# Table spec

## Columns

| # | Column | Content | Length |
|---|---|---|---|
| 1 | 阶段 | `【阶段X】名称（一句话说明）`, merged across its modules | name ≤ 10 字 |
| 2 | 工作模块 | `N. 动宾短语`, numbered across the whole table | ≤ 10 字 |
| 3 | 核心工作 | what → how; chains to the previous output; 1–2 `【】` highlights | 40–90 字 |
| 4 | 记忆钩子：<场景> | `〔场景动作〕：解释`; same scenario in every row | 15–40 字 |
| 5 | 关键产出 | noun phrases, `、` separated | ≤ 20 字 |
| 6 | 官方要点 (optional) | `来源：一句提醒` | ≤ 50 字 |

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

The template already handles light/dark, phone layout (rows stack into cards), the optional 官方要点 toggle and a "copy as Markdown" button. Only edit the JSON data block.
