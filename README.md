# process-memory-table

> 把「官方教程里的流程」变成「一张能背下来的大表格」。

一个 Agent Skill：给它一个主题，它会先检索 Anthropic / OpenAI 等官方一手资料，再整理成一张主表格，配上**贯穿同一个生活场景**的记忆钩子，以及易混概念辨析等补充小表格。

它有两种模式，会根据你问的是「顺序」还是「组成」自动选择：

| 模式 | 适合的问题 | 主表 | 补充的另一视角 |
|---|---|---|---|
| 流程型 | 「AI 产品评测体系怎么从零搭起来」 | 阶段 ｜ 工作模块 ｜ 核心工作 ｜ 记忆钩子 ｜ 关键产出 ｜ 完成标准 | 执行流程表（每次运行的标准动作）+ 构成要素表（零件清单） |
| 结构型 | 「System Prompt 由哪些模块组成」 | 分层 ｜ 模块 ｜ 功能 ｜ 要点 ｜ 反例 ｜ 记忆钩子 | 撰写流程表（组装说明）+ 可复制骨架 |

输出分三档，统一按详细档输出（只有明确要求时才用精简档或标准档）：

| 档次 | 输出 | 适合 |
|---|---|---|
| 精简档 | 主表 + 口诀 + 来源 | 面试前速记 |
| 标准档 | 主表 + 本质 / 选型表 + 2–3 张关键子表 + 术语 | 能讲清楚 |
| 详细档（默认） | 整篇文档：本质表 + 所有「值得补」的子表 + 原则 + 术语；有自己的项目时加案例走查 | 要亲手搭或主导 |

档次只影响子表，主表大小始终由内容决定。每次同时交付可视化网页和 `.md` 文件。

核心思路：先检索、再搭骨架、再写内容；用一个能撑满全表的生活场景做记忆钩子；交付前按清单自检，不合格就回炉。

## 效果预览

| 阶段 | 工作模块 | 核心工作 | 记忆钩子：一场考试 | 关键产出 |
|---|---|---|---|---|
| **阶段二：拆解评测维度**（明确考哪些能力） | 4. 拆解质量维度 | 把上一步的「成功标准」拆成**多个可单独考察的维度**：准确性、相关性、安全隐私、延迟、成本等，按产品取舍。 | **把考卷拆成多种题型**：选择、填空、阅读、作文，按科目选用。 | 评测维度体系 |
|  | 5. 定义具体指标 | 把每个维度转成**可量化、可观察、可判断**的指标，写清定义和计算方式。 | **为每种题型定判分方法**：选择题对答案，作文按要点给分。 | 指标定义与计算方式 |

完整示例：
- 流程型：[AI 产品评测体系搭建流程](references/example-ai-eval.md)（6 阶段 / 18 模块）
- 结构型：[System Prompt 构成模块](references/example-system-prompt.md)（4 层 / 11 模块，附撰写流程与可复制骨架）

HTML 可视化版：把 `assets/` 下的示例 JSON 替换进 [assets/table-template.html](assets/table-template.html) 的数据块，用浏览器打开即可。

## 工作流程

```mermaid
flowchart TD
    A([用户给出主题]) --> Z{0. 判断主题类型}
    Z -->|问顺序| Z1[流程型<br/>阶段 × 工作模块]
    Z -->|问组成| Z2[结构型<br/>分层 × 模块]
    Z1 --> B
    Z2 --> B[1. 检索官方资料<br/>Anthropic / OpenAI 文档与工程博客<br/>至少 2 个独立来源]
    B --> C[2. 搭骨架<br/>流程型：4–7 阶段，最后闭环<br/>结构型：3–5 层，8–14 模块]
    C --> D[3. 写主表内容<br/>流程型：核心工作承接上一步<br/>结构型：功能 / 要点 / 反例]
    D --> E{4. 选定唯一记忆场景}
    E -->|用户指定| E1[使用用户的场景]
    E -->|未指定| E2[按流程类型选场景<br/>评测→考试 · 搭建→开餐厅 ……]
    E1 --> F[写记忆钩子<br/>流程型写场景里的动作<br/>结构型写场景里的物件]
    E2 --> F
    F --> G[5. 组装主表<br/>可选：官方依据列]
    G --> H[6. 补充小表格<br/>另一视角表 · 可复制骨架 · 易混概念（必做）<br/>术语对照 · 口诀 · 来源]
    H --> I{7. 质量自检<br/>来源可追溯？单一场景？<br/>上下关联？无重叠？}
    I -->|不通过| D
    I -->|通过| J{8. 输出形式}
    J -->|默认| K[Markdown 表格]
    J -->|要可视化 / 分享| L[HTML 模板渲染<br/>只替换 JSON 数据块]
    K --> M([用户追问：精简 / 分不清 A 和 B / 换场景 / 换模式])
    L --> M
    M -->|按追问规则局部修改| G
```

## 目录结构

```
process-memory-table/
├── SKILL.md                      # Skill 主文件：触发描述 + 8 步工作流 + 自检清单
├── system-prompt.md              # 同一流程的独立 System Prompt，可直接贴进任何大模型
├── references/
│   ├── research-guide.md         # 官方资料优先级与检索方法
│   ├── memory-hook-guide.md      # 记忆场景怎么选、钩子怎么写（含正反例）
│   ├── table-spec.md             # 表格列规范与视觉规范
│   ├── example-ai-eval.md        # 流程型质量标杆：AI 产品评测体系
│   └── example-system-prompt.md  # 结构型质量标杆：System Prompt 构成模块
├── assets/
│   ├── table-template.html       # HTML 渲染模板（深浅色、手机适配、复制为 Markdown）
│   ├── example-ai-eval.json      # 流程型示例数据
│   └── example-system-prompt.json # 结构型示例数据
├── scripts/
│   └── to_markdown.py            # 数据 JSON → Markdown 表格
└── evals/
    └── evals.json                # 7 个测试场景（含结构型、混合型和 1 个不应触发的反例）
```

## 安装

**Claude Code**

```bash
git clone https://github.com/yezhu-aipm/process-memory-table ~/.claude/skills/process-memory-table
```

**Claude.ai**：把整个文件夹打成 zip，在 Skills 设置里上传。

**OpenAI Codex**

```bash
git clone https://github.com/yezhu-aipm/process-memory-table ~/.codex/skills/process-memory-table
```

**不支持 Skill 的模型（ChatGPT 免费版、通义千问等）**：复制 [system-prompt.md](system-prompt.md) 里的代码块作为系统提示词。

## 使用

```
参考 Anthropic 和 OpenAI 的官方教程，帮我把「RAG 系统的搭建流程」整理成大表格，加上记忆钩子。
参考官方教程，整理「PRD 的构成模块」，做成大表格，加记忆钩子。
```

常用追问：

| 你说 | Skill 会 |
|---|---|
| 精简一点 | 保留阶段、模块和列，只压缩每格字数 |
| A 和 B 我分不清 | 在易混概念表里补上 A vs B，并改写大表对应两行 |
| 钩子太乱 / 换个场景 | 重新选一个场景，整表钩子统一重写 |
| 我要的是结构 / 流程 | 切换模式，原主表降为补充表 |
| 加上官方依据 | 增加「官方依据」列 |

## 设计依据

| 设计决策 | 依据 |
|---|---|
| `description` 用第三人称，同时写「做什么」和「何时用」 | Anthropic · Skill authoring best practices |
| SKILL.md 保持简短，细节拆到 references/，且只引用一层 | Anthropic 渐进式披露（progressive disclosure）；OpenAI Codex skills 同样采用 |
| 工作流用可勾选清单，并设「自检 → 修改 → 再自检」循环 | Anthropic · Workflows and feedback loops |
| 用完整示例而非抽象描述来定义质量 | Anthropic · Templates and examples patterns |
| 先写 evals，含正反例 | Anthropic · Evaluation-driven development |
| 确定性的格式转换交给脚本 | Anthropic · Prefer utility scripts |
| System Prompt 用 XML 分区、编号步骤、正反示例、自检清单 | Anthropic · Prompt engineering overview |

## 版本

见 [CHANGELOG.md](CHANGELOG.md)。

## License

MIT
