"""
Tests for the Runna runtime.
"""

import json
import tempfile
import os
from runna.runtime import Runtime
from runna.policy import PolicyAction


def test_runtime_register_and_execute():
    """Test registering and executing a tool."""
    runtime = Runtime()

    # Create a temporary WASM file (we won't actually execute it due to simulator)
    with tempfile.NamedTemporaryFile(suffix=".wasm", delete=False) as f:
        f.write(b"\x00\x61\x73\x6d")  # Minimal WASM header
        wasm_path = f.name

    try:
        # Register a tool
        runtime.register(
            name="test_tool",
            wasm_path=wasm_path,
            input_schema={"type": "object"},
            output_schema={"type": "object"},
        )

        # Execute the tool
        input_data = {"hello": "world"}
        result = runtime.execute("test_tool", input_data)

        # With our simulator, we expect the input to be echoed back
        assert result == input_data

    finally:
        os.unlink(wasm_path)


def test_runtime_execute_direct():
    """Test direct execution of a WASM module."""
    runtime = Runtime()

    # Create a temporary WASM file
    with tempfile.NamedTemporaryFile(suffix=".wasm", delete=False) as f:
        f.write(b"\x00\x61\x73\x6d")  # Minimal WASM header
        wasm_path = f.name

    try:
        # Execute the tool directly
        input_data = {"test": 123}
        result = runtime.execute_direct(wasm_path, input_data)

        # With our simulator, we expect the input to be echoed back
        assert result == input_data

    finally:
        os.unlink(wasm_path)


def test_runtime_policy_deny():
    """Test that a tool can be denied by policy."""
    runtime = Runtime()

    # Create a temporary WASM file
    with tempfile.NamedTemporaryFile(suffix=".wasm", delete=False) as f:
        f.write(b"\x00\x61\x73\x6d")  # Minimal WASM header
        wasm_path = f.name

    try:
        # Register a tool
        runtime.register(name="blocked_tool", wasm_path=wasm_path)

        # Deny the tool via policy
        runtime.policy_engine.set_tool_policy("blocked_tool", PolicyAction.DENY)

        # Debug: Check if policy was set correctly
        policy = runtime.policy_engine.get_tool_policy("blocked_tool")
        print(f"Policy for blocked_tool: {policy}")
        print(f"Is allowed: {runtime.policy_engine.check_tool_allowed('blocked_tool')}")

        # Attempt to execute the tool should raise PermissionError
        try:
            runtime.execute("blocked_tool", {})
            assert False, "Expected PermissionError"
        except PermissionError:
            pass  # Expected

    finally:
        os.unlink(wasm_path)


if __name__ == "__main__":
    test_runtime_register_and_execute()
    test_runtime_execute_direct()
    test_runtime_policy_deny()
    print("All tests passed!")
