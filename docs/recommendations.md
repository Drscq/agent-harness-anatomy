# Recommendations

## Long-Context Management

- Make context assembly inspectable: show which rules, memories, files, and
  tool schemas were loaded.
- Add source-level budgets: reserve context for instructions, current task
  state, tool results, and retrieved files separately.
- Prefer progressive disclosure for reusable workflows, but require trigger
  tests for every skill or rule description.

## Error-Recovery Loops

- Store failed tool calls with structured cause codes: permission denied,
  missing dependency, timeout, flaky external service, or model misuse.
- Let the harness retry only when the cause is deterministic and the retry plan
  changes something.
- Collapse repeated failures into a single diagnostic summary before sending
  them back to the model.

## Multi-Agent Coordination

- Treat subagents as context-isolation workers, not as a default execution mode.
- Require every worker to return scope, evidence, confidence, and recommended
  next action.
- Add file-lock or ownership metadata for write-capable subagents.
- Make the main agent responsible for final decisions and user communication.

## Memory Governance

- Keep enforced team policy in versioned files or admin policy, not generated
  memory.
- Store generated memory with provenance, timestamps, and delete controls.
- Expose why a memory was loaded and how it influenced the answer.
