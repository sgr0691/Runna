# PRD: Runna --- Secure Tool Execution Runtime for AI Agents

## Overview

Runna is an open-source runtime designed to execute AI agent tools
safely using WebAssembly.

Instead of allowing agents to run arbitrary scripts, Runna executes
tools compiled to `.wasm` modules inside a secure sandbox powered by
Werd.

Runna manages:

-   tool registration
-   input/output validation
-   execution orchestration
-   policy enforcement
-   observability and tracing

Werd acts as the **sandbox runtime**, while Runna acts as the **tool
execution layer for agents**.

------------------------------------------------------------------------

# Problem

AI agents today often execute tools using:

-   shell commands
-   Python scripts
-   Docker containers
-   untrusted plugins

This causes serious issues:

1.  Security risks
2.  Unbounded execution
3.  Poor reproducibility
4.  Complex sandboxing
5.  Difficult observability

Agents need a **safe and deterministic tool execution runtime**.

------------------------------------------------------------------------

# Solution

Runna introduces a structured tool runtime where:

-   tools are compiled to WebAssembly
-   Runna orchestrates tool execution
-   Werd runs the tools inside a sandbox

Benefits:

-   deterministic execution
-   language-agnostic tools
-   secure isolation
-   portable execution
-   agent-safe runtime

------------------------------------------------------------------------

# Core Design Principle

Agents request tools.

Runna executes them safely.

Werd sandbox executes the WASM module.

------------------------------------------------------------------------

# High-Level Architecture

    +--------------------------+
    | AI Agent / Workflow      |
    | LLM reasoning layer      |
    +-----------+--------------+
                |
                v
    +--------------------------+
    | Runna Runtime            |
    | - tool registry          |
    | - schema validation      |
    | - policy enforcement     |
    | - execution orchestration|
    | - tracing                |
    +-----------+--------------+
                |
                v
    +--------------------------+
    | Werd Runtime             |
    | WASM sandbox engine      |
    | capability control       |
    | memory limits            |
    | execution limits         |
    +-----------+--------------+
                |
                v
    +--------------------------+
    | WASM Tool                |
    | Rust / Go / C / Zig      |
    +--------------------------+

------------------------------------------------------------------------

# Tool Execution Flow

    Agent selects tool
            ↓
    Runna validates request
            ↓
    Runna loads WASM module
            ↓
    Runna calls Werd sandbox
            ↓
    Werd executes tool
            ↓
    Result returned to agent

------------------------------------------------------------------------

# Tool Specification

Tools use a manifest describing their interface.

Example:

    tool:
      name: summarize
      wasm: summarize.wasm
      input_schema: json
      output_schema: json

------------------------------------------------------------------------

# Python Runtime API

Example usage:

``` python
from runna import Runtime

runtime = Runtime()

runtime.register(
    name="summarize",
    wasm="summarize.wasm"
)

result = runtime.execute(
    "summarize",
    {"text": "hello world"}
)

print(result)
```

------------------------------------------------------------------------

# Runna CLI

The Runna CLI enables developers to run and test agent tools locally.

This improves debugging and development workflows.

## runna run

Execute a WASM tool.

Example:

    runna run summarize.wasm --input '{"text":"hello"}'

Features:

-   executes wasm module
-   structured JSON input
-   schema validation
-   policy enforcement
-   execution tracing

Extended usage:

    runna run summarize.wasm \
      --input '{"text":"hello"}' \
      --timeout-ms 200 \
      --max-memory-mb 32 \
      --trace

------------------------------------------------------------------------

## runna inspect

Inspect tool metadata without running it.

Example:

    runna inspect summarize.wasm

Output:

    Module: summarize.wasm

    Exports:
      run(i32) -> i32

    Imports:
      host.log

    Memory:
      min: 1 page
      max: 16 pages

------------------------------------------------------------------------

## runna test

Test a tool locally with sample inputs.

Example:

    runna test summarize.wasm

------------------------------------------------------------------------

## Future CLI Commands

    runna validate tool.wasm
    runna trace tool.wasm
    runna manifest init
    runna pack
    runna publish

------------------------------------------------------------------------

# Repository Structure

    runna/

    src/
    runna/
    runtime.py
    executor.py
    registry.py
    policy.py
    cli.py

    tests/
    test_runtime.py
    test_execution.py
    test_cli.py

    examples/
    summarize_tool/

    docs/
    PRD.md
    ARCHITECTURE.md

    pyproject.toml
    README.md

------------------------------------------------------------------------

# Tech Stack

Language:

Python

WASM Runtime:

Werd runtime

Validation:

pydantic

Testing:

pytest

------------------------------------------------------------------------

# Red-Green TDD Development Model

Runna follows strict test-first development.

### Cycle

1.  Write failing test
2.  Implement minimal functionality
3.  Refactor

------------------------------------------------------------------------

Example CLI test

Red

    def test_run_tool():
        result = run_cli(["run","fixtures/echo.wasm","--input",'{"msg":"hi"}'])
        assert "hi" in result.stdout

Green

Implement minimal execution path.

Refactor

Separate CLI and runtime logic.

------------------------------------------------------------------------

# Implementation Phases

## Phase 1 --- Minimal Runtime

-   register tool
-   execute wasm module
-   Python API

------------------------------------------------------------------------

## Phase 2 --- CLI

-   runna run
-   runna inspect
-   runna test

------------------------------------------------------------------------

## Phase 3 --- Policies

-   execution limits
-   capability control
-   sandbox permissions

------------------------------------------------------------------------

## Phase 4 --- Tool Ecosystem

-   tool manifests
-   packaging
-   registry support

------------------------------------------------------------------------

# Success Metrics

-   GitHub adoption
-   agent framework integrations
-   developer contributions

------------------------------------------------------------------------

# Non Goals

-   building a new WASM compiler
-   replacing container runtimes
