# Context Assembly

Context assembly is the harness decision that determines what the model sees
before it predicts the next answer or tool call.

## Claude Code

Documented behavior emphasizes fresh context windows for new sessions, persistent
project instructions through `CLAUDE.md`, scoped rules under `.claude/rules/`,
AGENTS.md compatibility, and auto memory. The public docs also expose context
window exploration and prompt caching as first-class topics.

Inference: Claude Code optimizes for explicit project memory plus product-level
support for inspecting and shaping what survives across sessions.

## OpenAI Codex

Codex uses `AGENTS.md` as durable repository guidance and supports skills with
progressive disclosure. The manual describes a context-efficient skill-loading
flow: a compact skill list is initially available, while full `SKILL.md`
instructions are read only when a skill is selected.

Inference: Codex treats context assembly as a layered customization pipeline:
repo guidance, selected skills, tool/app connector context, permissions, and
conversation state.

## Cursor

Cursor's rules page documents Project Rules, Team Rules, User Rules, AGENTS.md,
manual mentions, intelligent application by description, always-applied rules,
and file-pattern-scoped rules.

Inference: Cursor's context strategy is editor-native. Its key control surface
is not a standalone harness file format, but a set of rule types tied to
workspace and chat behavior.

## Design Tradeoffs

- Explicit file rules are auditable but require maintenance.
- Generated memories reduce repetition but need review and opt-out controls.
- Progressive disclosure preserves tokens but can fail when trigger descriptions
  are vague.
- File-pattern rules improve precision but are brittle when repositories move.
