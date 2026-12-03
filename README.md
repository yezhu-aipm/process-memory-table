# process-memory-table

> 把「官方教程里的流程」变成「一张能背下来的大表格」。

一个 Agent Skill：给它一个主题（比如「AI 产品评测体系的搭建流程」「System Prompt 撰写架构」），它会先检索 Anthropic / OpenAI 等官方一手资料，再整理成**阶段 × 模块**的统一大表格，配上**贯穿同一个生活场景**的记忆钩子、关键产出，以及易混概念辨析等补充小表格。

核心思路：先检索、再搭骨架、再写内容；用一个能撑满全表的生活场景做记忆钩子；交付前按清单自检，不合格就回炉。一句话就能拿到可直接用于学习、面试和分享的终版表格。

## 效果预览

| 阶段 | 工作模块 | 核心工作 | 记忆钩子：一场考试 | 关键产出 |
|---|---|---|---|---|
| **阶段二：拆解评测维度**（明确考哪些能力） | 4. 拆解质量维度 | 把上一步的「成功标准」拆成**多个可单独考察的维度**：准确性、相关性、安全隐私、延迟、成本等，按产品取舍。 | **把考卷拆成多种题型**：选择、填空、阅读、作文，按科目选用。 | 评测维度体系 |
|  | 5. 定义具体指标 | 把每个维度转成**可量化、可观察、可判断**的指标，写清定义和计算方式。 | **为每种题型定判分方法**：选择题对答案，作文按要点给分。 | 指标定义与计算方式 |

完整示例（6 阶段 / 18 模块 / 4 张补充表）：[references/example-ai-eval.md](references/example-ai-eval.md)
HTML 可视化版：用浏览器打开 [assets/table-template.html](assets/table-template.html)

第二个示例（System Prompt 撰写架构，6 阶段 / 17 模块，附可复制的提示词骨架）：数据见 [assets/example-system-prompt.json](assets/example-system-prompt.json)，替换进模板即可渲染。

## 工作流程

```mermaid
flowchart TD
    A([用户给出主题<br/>例：AI 产品评测体系搭建流程]) --> B[1. 检索官方资料<br/>Anthropic / OpenAI 文档与工程博客<br/>至少 2 个独立来源]
    B --> C[2. 提炼流程骨架<br/>4–7 个阶段 × 每阶段 2–4 个模块<br/>模块不重叠，最后一阶段闭环]
    C --> D[3. 写核心工作<br/>先说做什么，再说怎么做<br/>承接上一步产出，【】标重点]
    D --> E{4. 选定唯一记忆场景}
    E -->|用户指定| E1[使用用户的场景]
    E -->|未指定| E2[按流程类型选场景<br/>评测→考试 · 搭建→开餐厅 ……]
    E1 --> F[写记忆钩子<br/>〔场景动作〕：解释<br/>与本行工作同构]
    E2 --> F
    F --> G[5. 组装大表格<br/>阶段 / 工作模块 / 核心工作 / 记忆钩子 / 关键产出<br/>可选：官方要点]
    G --> H[6. 补充小表格<br/>易混概念辨析（必做）· 方法对比 · 核心原则 · 术语对照 · 口诀 · 来源]
    H --> I{7. 质量自检<br/>来源可追溯？单一场景？<br/>上下关联？无重叠？}
    I -->|不通过| D
    I -->|通过| J{8. 输出形式}
    J -->|默认| K[Markdown 表格]
    J -->|要可视化 / 分享| L[HTML 模板渲染<br/>只替换 JSON 数据块]
    K --> M([用户追问：精简 / 分不清 A 和 B / 换场景])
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
│   └── example-ai-eval.md        # 完整示例：AI 产品评测体系（质量标杆）
├── assets/
│   ├── table-template.html       # HTML 渲染模板（深浅色、手机适配、复制为 Markdown）
│   ├── example-ai-eval.json      # 示例数据：AI 产品评测体系
│   └── example-system-prompt.json # 示例数据：System Prompt 撰写架构（含可复制骨架）
├── scripts/
│   └── to_markdown.py            # 数据 JSON → Markdown 表格
└── evals/
    └── evals.json                # 5 个测试场景（含 1 个不应触发的反例）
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
```

常用追问：

| 你说 | Skill 会 |
|---|---|
| 精简一点 | 保留阶段、模块和列，只压缩每格字数 |
| A 和 B 我分不清 | 在易混概念表里补上 A vs B，并改写大表对应两行 |
| 钩子太乱 / 换个场景 | 重新选一个场景，整表钩子统一重写 |
| 加上官方依据 | 增加「官方要点」列 |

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
