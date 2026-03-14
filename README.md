# Runna
Run agent tools safely inside WebAssembly sandboxes.

Tools compiled to `.wasm` run inside a sandbox powered by **Werd**,
allowing agents to execute capabilities without exposing the host
system.

------------------------------------------------------------------------

## Why Runna?

AI agents frequently execute tools using:

-   shell commands
-   Python scripts
-   containers

These approaches are risky and difficult to control.

Runna introduces a **safe execution layer**.

Benefits:

-   sandboxed execution
-   deterministic behavior
-   language‑agnostic tools
-   portable runtime
-   structured tracing

------------------------------------------------------------------------

## Architecture

    +--------------------------+
    | AI Agent                 |
    | LLM reasoning layer      |
    +-----------+--------------+
                |
                v
    +--------------------------+
    | Runna Runtime            |
    | - tool registry          |
    | - execution orchestration|
    | - policy enforcement     |
    | - input validation       |
    | - tracing                |
    +-----------+--------------+
                |
                v
    +--------------------------+
    | Werd Runtime             |
    | WASM sandbox engine      |
    +-----------+--------------+
                |
                v
    +--------------------------+
    | WASM Tool                |
    | Rust / Go / C            |
    +--------------------------+

------------------------------------------------------------------------

## Example Usage

``` python
from runna import Runtime

runtime = Runtime()

runtime.register(
    name="summarize",
    wasm="summarize.wasm"
)

result = runtime.execute(
    "summarize",
    {"text":"hello world"}
)

print(result)
```

------------------------------------------------------------------------

## CLI

Run tools locally.

### Execute a tool

    runna run summarize.wasm --input '{"text":"hello"}'

### Inspect a tool

    runna inspect summarize.wasm

### Test a tool

    runna test summarize.wasm

------------------------------------------------------------------------

## Example Tool Workflow

    Agent chooses tool
            ↓
    Runna validates input
            ↓
    Runna loads WASM tool
            ↓
    Werd executes sandbox
            ↓
    Result returned

------------------------------------------------------------------------

## Project Status

Runna is currently under development.

Initial milestones:

1.  core runtime
2.  CLI
3.  Werd integration
4.  tool manifests
