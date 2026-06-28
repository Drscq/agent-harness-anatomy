# Memory and Personalization

Memory systems split into three categories:

- User-authored instructions: stable rules the user or team writes.
- Generated memories: learned preferences or recurring project facts.
- Session summaries: compacted conversation state used to continue work.

## Comparison

| Product | User-authored memory | Generated memory | Auditability |
| --- | --- | --- | --- |
| Claude Code | `CLAUDE.md`, `.claude/rules/`, AGENTS.md | Auto memory | Public docs describe viewing and editing memory with `/memory` |
| OpenAI Codex | `AGENTS.md`, rules, skills, config | Opt-in memories under Codex home | Local memory files can be inspected; docs warn not to treat them as enforced policy |
| Cursor | Project, Team, and User Rules, AGENTS.md | Less explicit in cited public docs | Rules are visible configuration; team rules add central management |

## Design Lessons

1. Memory should not be the only control plane for hard requirements. Checked-in
   rules and hooks are better for enforced behavior.
2. Generated memory needs provenance. Users should be able to answer: what was
   learned, from which session, and when will it be used?
3. Retrieval triggers should be debuggable. If a memory was relevant but not
   loaded, the user needs a reason.
4. Cross-session persistence should be scoped. Personal preference, team policy,
   and project convention have different blast radii.
