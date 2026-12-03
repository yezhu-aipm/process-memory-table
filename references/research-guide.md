# Research guide

## Source priority

1. Official documentation of the vendor / standard body (e.g. `platform.claude.com/docs`, `developers.openai.com`).
2. Official engineering or research blogs (e.g. `anthropic.com/engineering`, `openai.com/index`).
3. Official cookbooks and example repos (`github.com/anthropics`, `github.com/openai`).
4. Third-party articles only to find the official page; never cite them as the basis of a module.

## Starter sources for AI-product topics

| Topic | Anthropic | OpenAI |
|---|---|---|
| Evals | Demystifying evals for AI agents; Define success criteria | Evaluation best practices |
| Prompting | Prompt engineering overview | Prompt engineering / prompting guides |
| Agents | Building effective agents | Agents SDK docs; A practical guide to building agents |
| RAG / context | Contextual retrieval; Effective context engineering | Retrieval / file search guides |
| Skills | Agent Skills overview; Skill authoring best practices | Codex / ChatGPT "Build skills" |

These are starting points: search for the current version, since URLs and products change (e.g. OpenAI's Evals platform product shut down at the end of 2026 while its best-practice guide stayed online).

## Search procedure

1. One short query per source: `<topic> site:anthropic.com`, `<topic> best practices OpenAI`.
2. Open the official page and read it, not only the snippet.
3. Extract: the steps or stages the source names, its definitions, its warnings and anti-patterns.
4. Merge sources into one skeleton. Where they disagree, keep both views in the 官方要点 column.

## Notes to keep per source

```
- Title / URL / date
- Steps it proposes (in its own order)
- Key definitions
- Warnings & anti-patterns
```
