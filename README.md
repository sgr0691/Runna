# Runna
Run agent tools safely inside WebAssembly sandboxes.

Tools compiled to `.wasm` run inside a sandbox powered by **wasmtime**,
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

```
+--------------------------+
| AI Agent                 |
| LLM reasoning layer      |
+-----------+--------------+
            |
            v
+--------------------------+
| Runna Runtime            |
| - tool registry          |
| - execution orchestration |
| - policy enforcement     |
| - input validation       |
| - tracing                |
+-----------+--------------+
            |
            v
+--------------------------+
| WASM Runtime             |
| (wasmtime/Werd)          |
| sandbox engine           |
+-----------+--------------+
            |
            v
+--------------------------+
| WASM Tool                |
| Rust / Go / C / Zig     |
+--------------------------+
```

------------------------------------------------------------------------

## Example Usage

```python
from runna import Runtime

runtime = Runtime()

runtime.register(
    name="summarize",
    wasm_path="summarize.wasm"
)

result = runtime.execute(
    "summarize",
    {"text": "hello world"}
)

print(result)
```

------------------------------------------------------------------------

## CLI

Run tools locally.

### Execute a tool

```bash
runna run summarize.wasm --input '{"text":"hello"}'
```

### Inspect a tool

```bash
runna inspect summarize.wasm
```

### Test a tool

```bash
runna test summarize.wasm
```


## Adapter Layer

Plug Runna into any framework by wrapping tools with the adapter:

```python
from runna import Runtime, RunnaToolAdapter

runtime = Runtime()
runtime.register("summarize", "summarize.wasm")

adapter = RunnaToolAdapter(runtime=runtime, tool_name="summarize")
result = adapter.execute({"text": "hello"})
```

## Tracing

Use `trace=True` in the Python API or `--trace` in the CLI to emit execution metadata
(id, duration, timeout and memory settings).

## Policy Enforcement

Control which tools can be executed.

```python
from runna import Runtime
from runna.policy import PolicyAction

runtime = Runtime()
runtime.register(name="dangerous_tool", wasm_path="tool.wasm")

# Block the tool
runtime.policy_engine.set_tool_policy("dangerous_tool", PolicyAction.DENY)

# This will raise PermissionError
runtime.execute("dangerous_tool", {})
```

------------------------------------------------------------------------

## Example Tool Workflow

```
Agent chooses tool
        ↓
Runna validates input
        ↓
Runna loads WASM tool
        ↓
WASM runtime executes
        ↓
Result returned
```

------------------------------------------------------------------------

## Project Status

Runna is currently under development.

### Implementation Progress

| Phase | Description | Status | Notes |
|-------|-------------|--------|-------|
| **Phase 1** | Core Runtime | ✅ Complete | Tool registration, execution, Python API |
| **Phase 2** | CLI | ✅ Complete | `runna run`, `runna inspect`, `runna test` |
| **Phase 3** | Adapter Layer | ✅ Complete | Generic framework adapter + runtime routing |
| **Phase 4** | Observability | ✅ Complete | Optional execution traces from API + CLI |
| **Phase 5** | Policies | ✅ Complete | Execution limits, capability control, sandbox permissions |
| **Phase 6** | Tool Ecosystem | 🔜 Planned | Tool manifests, packaging, registry support |

### Current Features

- ✅ **Tool Registry** - Register and manage WASM tools
- ✅ **Policy Engine** - Allow/deny/audit tool execution
- ✅ **Python API** - Programmatic tool execution
- ✅ **CLI Commands** - `run`, `inspect`, `test`
- ✅ **Input/Output Validation** - JSON schema support
- ⏳ **Real WASM Execution** - Currently using simulator (see Known Issues)
- 🔜 **Tool Manifests** - Tool metadata and packaging
- 🔜 **Registry Support** - Tool discovery and sharing

### Known Issues

**WASM Execution:** The wasmtime Python bindings have a known issue where calling WASM functions causes the process to hang indefinitely. Until this is resolved upstream, Runna uses a **simulator** for tool execution that echoes inputs back as outputs. The infrastructure is fully in place for real WASM execution once the issue is fixed.
