# Subagent Scheduling

Subagents are useful when independent work would pollute the main context:
search results, logs, long files, test failures, and broad review scans.

## Claude Code

Claude Code documents custom subagents as specialized assistants with their own
context windows, system prompts, tool access, and permissions. It also documents
automatic delegation based on matching task descriptions.

## OpenAI Codex

Codex documents explicit subagent workflows for parallel exploration,
summarization, and context isolation. The manual highlights the tradeoff:
subagents can reduce context pollution, but consume more tokens and add
coordination overhead.

## Cursor

The cited Cursor docs establish Agent mode and rules, but do not establish a
first-class custom subagent model comparable to Claude Code in the selected
sources.

## Scheduling Heuristics

- Spawn subagents for read-heavy, independent tasks.
- Keep write-heavy work in the main thread unless file ownership is cleanly
  partitioned.
- Return summaries, not raw logs.
- Preserve citations and file references in worker outputs.
- Stop parallel work early when one worker finds a decisive blocker.
