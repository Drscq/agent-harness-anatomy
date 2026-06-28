# Feature Comparison Matrix

Generated from `data/harness_features.json`.

| Dimension | Claude Code | OpenAI Codex | Cursor |
| --- | --- | --- | --- |
| Durable instructions | **strong**<br>Supports CLAUDE.md, .claude/rules, AGENTS.md, user-level rules, and organization-wide instructions. | **strong**<br>AGENTS.md is the repository guidance surface; Codex also supports rules, custom prompts, and skills. | **strong**<br>Project Rules, Team Rules, User Rules, and AGENTS.md are documented instruction surfaces. |
| Context assembly | **strong**<br>Public docs describe fresh context windows, project memory loading, context-window exploration, and prompt caching. | **strong**<br>Skills use progressive disclosure and AGENTS.md files are discovered through an instruction chain. | **medium**<br>Rules can be manually mentioned, always applied, intelligently applied by description, or scoped to file patterns. |
| Tool protocol | **strong**<br>The product reads codebases, edits files, runs commands, and integrates with development tools. | **strong**<br>Codex exposes filesystem, shell, MCP, app connector, browser, and GitHub workflows across multiple surfaces. | **medium**<br>The documentation hub exposes Agent, MCP, Skills, and CLI as product capabilities. |
| Memory and personalization | **strong**<br>Two persistent knowledge paths are documented: user-authored CLAUDE.md files and auto memory. | **medium**<br>Memories are opt-in, stored locally under Codex home, and treated as generated state rather than enforced policy. | **medium**<br>User Rules provide global preferences; persistent learned memory is less explicit in the public rules page than rule files. |
| Subagent coordination | **strong**<br>Custom subagents run with independent context windows, system prompts, tool access, and permissions. | **medium**<br>Subagent workflows are supported for explicit parallel exploration and summarization, with documented tradeoffs. | **limited**<br>The public docs emphasize Agent mode and rules; no first-class custom subagent surface comparable to Claude Code is established in the cited pages. |
| Permissions and safety | **strong**<br>Subagent docs describe independent permissions; broader Claude Code docs expose permission modes and hooks. | **strong**<br>Permission profiles cover filesystem and network access, with explicit read/write/deny semantics. | **limited**<br>Rules and team policy are visible surfaces, but the cited public docs do not expose a detailed per-tool permission model. |

## Source Map

### Claude Code
- **Durable instructions**: `claude-code-memory`
- **Context assembly**: `claude-code-overview`, `claude-code-memory`
- **Tool protocol**: `claude-code-overview`
- **Memory and personalization**: `claude-code-memory`
- **Subagent coordination**: `claude-code-subagents`
- **Permissions and safety**: `claude-code-subagents`, `claude-code-memory`

### OpenAI Codex
- **Durable instructions**: `openai-codex-manual`
- **Context assembly**: `openai-codex-manual`
- **Tool protocol**: `openai-codex-manual`
- **Memory and personalization**: `openai-codex-manual`
- **Subagent coordination**: `openai-codex-manual`
- **Permissions and safety**: `openai-codex-manual`

### Cursor
- **Durable instructions**: `cursor-rules`
- **Context assembly**: `cursor-rules`
- **Tool protocol**: `cursor-docs`
- **Memory and personalization**: `cursor-rules`
- **Subagent coordination**: `cursor-docs`
- **Permissions and safety**: `cursor-rules`
