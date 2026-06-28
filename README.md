# Agent Harness Anatomy

Systematic reverse-engineering notes on the harness layer around modern coding
agents: how product shells assemble context, expose tools, persist instructions,
manage memory, and coordinate parallel work.

This repository compares three agentic coding products:

- Anthropic Claude Code
- OpenAI Codex
- Cursor

The work is intentionally source-segmented. Publicly documented behavior is kept
separate from inferred architecture and from the reproducible capture plan. No
private request payloads, account tokens, or proprietary system prompts are
included.

## Research Outputs

- [Comparative matrix](docs/generated/matrix.md) generated from
  [data/harness_features.json](data/harness_features.json)
- [Architecture diagrams](docs/architecture.md) for the common harness pipeline
  and product-specific context flows
- [Context assembly analysis](docs/context-assembly.md)
- [Memory and personalization analysis](docs/memory-personalization.md)
- [Tool-use protocol analysis](docs/tool-use-protocols.md)
- [Subagent scheduling analysis](docs/subagent-scheduling.md)
- [Methodology and capture plan](docs/methodology.md)
- [Design recommendations](docs/recommendations.md)

## Key Findings

1. Agent harnesses are converging on the same high-level pipeline: durable
   instructions, repository context, conversation state, tool schemas, and
   safety policy are assembled before each model step.
2. The major design difference is not whether products support rules or memory,
   but how much control they give users over scoping, precedence, persistence,
   and auditability.
3. Claude Code exposes the richest first-class subagent model in the public
   docs, including independent context windows, tool access, and permissions.
4. Codex emphasizes repository guidance, skills, permission profiles, MCP, and
   explicit subagent workflows for context isolation.
5. Cursor emphasizes editor-native project rules, user rules, AGENTS.md support,
   and a compact integration surface around Agent, MCP, Skills, and CLI.

## Reproduce

The repository has no third-party runtime dependency.

```bash
python3 scripts/render_matrix.py
python3 scripts/validate_sources.py
```

`render_matrix.py` rewrites `docs/generated/matrix.md` from structured data.
`validate_sources.py` checks that every citation URL used by the feature data is
registered in `data/sources.json`.

## Source Boundary

The project relies on official product documentation where possible:

- Claude Code documentation: `https://docs.anthropic.com/en/docs/claude-code/`
- OpenAI Codex manual: `https://developers.openai.com/codex/codex-manual.md`
- Cursor documentation: `https://cursor.com/docs`

Sections labelled as inference are architectural interpretations derived from
public behavior and documentation, not claims about undisclosed vendor internals.
