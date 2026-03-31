"""Tests for the Runna runtime."""

import os
import tempfile

import pytest

from runna.policy import PolicyAction
from runna.runtime import Runtime


def _temp_wasm_path() -> str:
    with tempfile.NamedTemporaryFile(suffix=".wasm", delete=False) as f:
        f.write(b"\x00\x61\x73\x6d")
        return f.name


def test_runtime_register_and_execute():
    runtime = Runtime()
    wasm_path = _temp_wasm_path()

    try:
        runtime.register(
            name="test_tool",
            wasm_path=wasm_path,
            input_schema={"type": "object"},
            output_schema={"type": "object"},
        )

        input_data = {"hello": "world"}
        result = runtime.execute("test_tool", input_data)
        assert result == input_data
    finally:
        os.unlink(wasm_path)


def test_runtime_execute_direct():
    runtime = Runtime()
    wasm_path = _temp_wasm_path()

    try:
        input_data = {"test": 123}
        result = runtime.execute_direct(wasm_path, input_data)
        assert result == input_data
    finally:
        os.unlink(wasm_path)


def test_runtime_policy_deny():
    runtime = Runtime()
    wasm_path = _temp_wasm_path()

    try:
        runtime.register(name="blocked_tool", wasm_path=wasm_path)
        runtime.policy_engine.set_tool_policy("blocked_tool", PolicyAction.DENY)

        with pytest.raises(PermissionError):
            runtime.execute("blocked_tool", {})
    finally:
        os.unlink(wasm_path)


def test_runtime_timeout():
    runtime = Runtime()
    wasm_path = _temp_wasm_path()

    try:
        runtime.register(name="slow_tool", wasm_path=wasm_path)
        with pytest.raises(TimeoutError):
            runtime.execute("slow_tool", {}, timeout_ms=1)
    finally:
        os.unlink(wasm_path)


def test_runtime_trace_capture():
    runtime = Runtime()
    wasm_path = _temp_wasm_path()

    try:
        runtime.register(name="traced_tool", wasm_path=wasm_path)
        runtime.execute("traced_tool", {"ok": True}, trace=True)

        traces = runtime.traces()
        assert len(traces) == 1
        assert traces[0]["tool_name"] == "traced_tool"
        assert traces[0]["status"] == "success"
    finally:
        os.unlink(wasm_path)
