# Architecture

## Shared Harness Pipeline

```mermaid
flowchart TD
    U[User prompt] --> A[Conversation manager]
    A --> I[Instruction loader]
    A --> R[Repository/context retriever]
    A --> M[Memory loader]
    A --> T[Tool registry]
    I --> P[Prompt assembler]
    R --> P
    M --> P
    T --> P
    P --> L[Language model]
    L --> D{Decision}
    D -->|respond| O[User-visible answer]
    D -->|tool call| G[Policy gate]
    G --> X[Tool executor]
    X --> A
```

Inference: all three products expose enough public behavior to fit this shape.
The differentiator is the policy around each box, not the existence of the box.

## Context Precedence Model

```mermaid
flowchart LR
    Global[User/global preferences] --> Merge
    Org[Team or organization policy] --> Merge
    Repo[Repository instructions] --> Merge
    Dir[Nested directory rules] --> Merge
    Mention[Explicit @ mention or prompt attachment] --> Merge
    Memory[Generated memory] --> Merge
    Merge[Context merge and ranking] --> Prompt[Model context]
```

The strongest systems make this precedence inspectable. Hidden precedence rules
make failures difficult to debug because users cannot tell whether an
instruction was omitted, outranked, or included but ignored.

## Tool Execution Loop

```mermaid
sequenceDiagram
    participant User
    participant Harness
    participant Model
    participant Policy
    participant Tool

    User->>Harness: task request
    Harness->>Model: assembled prompt + tool schemas
    Model-->>Harness: proposed tool call
    Harness->>Policy: check permissions and risk
    Policy-->>Harness: allow, deny, or request approval
    Harness->>Tool: execute allowed action
    Tool-->>Harness: structured result
    Harness->>Model: result summary
    Model-->>User: answer or next action
```

## Subagent Pattern

```mermaid
flowchart TD
    Main[Main agent] --> Planner[Task decomposition]
    Planner --> A1[Research worker]
    Planner --> A2[Test/log worker]
    Planner --> A3[Code-review worker]
    A1 --> S[Distilled summaries]
    A2 --> S
    A3 --> S
    S --> Main
    Main --> Final[Decision and final response]
```

Subagents are primarily a context-management primitive: large, noisy evidence
stays out of the main thread and returns as compressed findings.
