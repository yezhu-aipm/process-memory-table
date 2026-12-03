# Changelog

## v1.2.1 — 2026-12-02

- 结构型主表「常见错误」列更名为「反例」

## v1.2.0 — 2026-12-02

- 新增结构型模式：问「由什么组成」时，主表改为「分层 ｜ 模块 ｜ 作用 ｜ 要点 ｜ 常见错误 ｜ 记忆钩子」，附撰写流程小表
- 流程型主表附「构成要素」小表；两张表通过模块编号互相引用，内容不重复
- 第 0 步：先判断主题类型；两种都沾边时结构表做主表
- HTML 模板与 Markdown 脚本支持 `mode` 字段；修复手机端单元格标签缺失与合并单元格后的错位
- System Prompt 示例改为结构型（4 层 11 模块，含异常处理、安全与防注入、输入资料区、自检）
- 评测体系示例补充构成要素表，术语表去重

## v1.1.0 — 2026-12-02

- 补充表支持 `code` 类型：输出可一键复制的模板（如 System Prompt 骨架）
- 触发描述加入「撰写架构 / 框架 / 体系 / 可复用」
- 新增第二个完整示例：System Prompt 撰写架构（assets/example-system-prompt.json）

## v1.0.1 — 2026-12-02

- 术语对照表改为「术语 ｜ 定义 ｜ 记忆钩子」：术语写成「中文（English）」，定义讲清是什么、干什么用，记忆钩子沿用大表场景
- HTML 模板：阶段列字号与工作模块一致（16px）

## v1.0.0 — 2026-12-02

- 首版：8 步工作流（检索官方资料 → 骨架 → 上下关联的核心工作 → 单一场景钩子 → 大表格 → 补充小表 → 自检 → 渲染）
- 独立 System Prompt（system-prompt.md）
- HTML 渲染模板 + JSON 数据结构 + Markdown 转换脚本
- 完整示例：AI 产品评测体系（6 阶段 / 18 模块），依据 Anthropic《Demystifying evals for AI agents》《Define success criteria》与 OpenAI《Evaluation best practices》
- 5 个 evals 场景
