"""Tests for the adapter layer."""

import os
import tempfile

from runna.adapter import RunnaToolAdapter
from runna.runtime import Runtime


def test_adapter_executes_registered_tool():
    runtime = Runtime()

    with tempfile.NamedTemporaryFile(suffix=".wasm", delete=False) as f:
        f.write(b"\x00\x61\x73\x6d")
        wasm_path = f.name

    try:
        runtime.register(name="echo", wasm_path=wasm_path)
        adapter = RunnaToolAdapter(runtime=runtime, tool_name="echo")

        payload = {"msg": "hello"}
        assert adapter.execute(payload) == payload
    finally:
        os.unlink(wasm_path)
