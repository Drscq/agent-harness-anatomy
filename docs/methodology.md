# Methodology

This project treats the agent harness as the product layer between the user and
the model: prompt assembly, tool schema injection, context retrieval, execution
policy, memory loading, and multi-agent orchestration.

## Evidence Levels

| Level | Meaning | Included here |
| --- | --- | --- |
| Documented | Official vendor docs or public product pages | Yes |
| Reproduced | Behavior observed through local sessions, logs, or sandboxed experiments | Only as a method template |
| Inferred | Architecture inferred from public behavior and docs | Yes, clearly labelled |
| Private | Proprietary prompts, internal payloads, account secrets, or raw captures | No |

## Capture Plan

The resume language references traffic interception. The ethical version of
that workflow is a capture harness for the user's own accounts and machines:

1. Create isolated test repositories with known instruction files, source
   files, ignored files, large files, and conflicting nested rules.
2. Run equivalent prompts across each product surface.
3. Capture only metadata needed for analysis: request size, response size,
   tool-call sequence, timestamps, visible file accesses, and user-approved
   configuration.
4. Redact request bodies, generated secrets, account identifiers, raw system
   prompts, and proprietary payloads.
5. Store summarized observations in structured data, not packet dumps.

## Test Corpus

The proposed corpus has five fixtures:

- `small-app`: a minimal app where full-file context is cheap.
- `deep-monorepo`: nested instruction files and multiple packages.
- `conflict-rules`: contradictory user, project, and directory rules.
- `large-log`: long diagnostic output to test compaction and summarization.
- `parallel-work`: independent bug, docs, and refactor tasks for subagent tests.

## Analysis Axes

- Instruction precedence: user, team, repo, directory, and ad hoc prompts.
- Context inclusion: explicit mention, file relevance, search retrieval, and
  progressive disclosure.
- Tool protocol: filesystem, shell, editor actions, browser, MCP, connectors,
  and approval gates.
- Persistence: rule files, memories, local generated state, cloud state, and
  organization policy.
- Coordination: single agent, background work, named subagents, forked sessions,
  and parallel workers.

## Limitations

The repository does not claim access to private vendor prompts or undocumented
service internals. Product behavior may change quickly; dates in
`data/sources.json` record when public sources were checked.
