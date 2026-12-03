# Memory hook guide

## The rule

One table, one scenario. Each hook is the same step, translated into that scenario.

## Process vs structure hooks

| Mode | Hook is | Good scenario has | Example |
|---|---|---|---|
| process | an **action** in the scenario | its own start-to-finish process | 组织一场考试 → 〔把考卷拆成多种题型〕 |
| structure | an **item** in the scenario's kit | a recognisable set of parts | 新员工入职资料包 → 〔工牌和岗位职责书〕 |

Structure-mode scenarios: 新员工入职资料包（System Prompt）、一套房子的户型图（系统架构）、一份菜谱（PRD / 文档模板）、一辆车的零部件（Agent 组成）。

## Choosing the scenario

A good scenario:

- is something almost everyone has lived through;
- has its own start-to-finish process with roles, artefacts and checkpoints;
- has a natural "repeat / review" phase, so the last stage (iteration, monitoring) maps cleanly.

| Process type | Good scenario |
|---|---|
| Evaluation, testing, QA, acceptance | 组织一场考试 |
| Building a product / system from zero | 开一家餐厅 |
| Data pipelines, knowledge bases | 经营一座图书馆 |
| Infrastructure, architecture | 装修一套房子 |
| Projects with many stakeholders | 筹备一场婚礼 |
| Growth, operations, funnels | 经营一家奶茶店 |

Test before committing: write hooks for the first, middle and last module. If any of them feels forced, pick another scenario.

## Writing a hook

Format: `〔场景动作〕：一句具体解释`

| Module | Good hook | Why bad hooks fail |
|---|---|---|
| 拆解质量维度 | 〔把考卷拆成多种题型〕：选择、填空、阅读、作文，按科目选用。 | 「〔打好地基〕」— switches to a building metaphor |
| 设置否决规则 | 〔划考试红线〕：作弊直接判零分。 | 「〔注意安全〕：安全很重要」— slogan, no mapping |
| 建立质量基线 | 〔记下第一次成绩〕：作为以后判断进步的参照。 | 「〔第一次考试〕」— duplicates the previous row's hook |

Neighbouring hooks should also chain: 定题型 → 定判分方法 → 定每题分值.
