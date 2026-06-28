# Tool-Use Protocols

The tool protocol is the boundary between model intent and real-world effects.
A robust harness separates four concerns:

1. Tool schema exposure: what the model is allowed to request.
2. Policy evaluation: whether a requested action is allowed now.
3. Execution: how the action runs and how output is captured.
4. Result compaction: how raw output returns to the model context.

## Product Notes

### Claude Code

Claude Code is documented as reading codebases, editing files, running commands,
and integrating with developer tools. Subagents can have specific tool access
and independent permissions.

### OpenAI Codex

Codex exposes a broad harness surface: filesystem and command execution,
permission profiles, network controls, MCP integrations, app connectors,
browser/computer-use surfaces, and GitHub workflows.

### Cursor

Cursor exposes Agent, MCP, Skills, CLI, and editor-native rules in public docs.
Its strongest public differentiator is the tight coupling between rules,
workspace files, and the editor chat loop.

## Recommended Protocol Shape

```json
{
  "tool_call": {
    "name": "shell.exec",
    "arguments": {"cmd": "npm test"},
    "risk": "workspace-write",
    "requires_approval": false,
    "context_budget": "summarize-on-return"
  }
}
```

The harness should preserve structured metadata even when the user sees a
friendly natural-language explanation.
