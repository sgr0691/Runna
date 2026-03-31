"""WASM executor for Runna runtime."""

from __future__ import annotations

import os
import time
from typing import Any, Optional


class WasmExecutor:
    """Executor for WASM modules (simulated execution for now)."""

    def execute(
        self,
        wasm_path: str,
        input_data: Any,
        timeout_ms: Optional[int] = None,
        max_memory_mb: Optional[int] = None,
    ) -> Any:
        """Execute a WASM module with the given input (simulated)."""
        del max_memory_mb  # placeholder until real engine supports memory limits

        if not os.path.exists(wasm_path):
            raise FileNotFoundError(f"WASM module not found: {wasm_path}")

        if timeout_ms is not None and timeout_ms <= 0:
            raise ValueError("timeout_ms must be greater than 0")

        simulated_execution_ms = 10
        if timeout_ms is not None and timeout_ms < simulated_execution_ms:
            raise TimeoutError(
                f"Execution exceeded timeout of {timeout_ms}ms for module {wasm_path}"
            )

        time.sleep(simulated_execution_ms / 1000)
        return input_data
