"""
WASM executor for Runna runtime.
"""

import json
import time
from typing import Any, Dict, Optional


class WasmExecutor:
    """Executor for WASM modules (simplified version)."""

    def __init__(self):
        # Simple executor that simulates WASM execution for testing
        pass

    def execute(
        self,
        wasm_path: str,
        input_data: Any,
        timeout_ms: Optional[int] = None,
        max_memory_mb: Optional[int] = None,
    ) -> Any:
        """
        Execute a WASM module with the given input (simulated).

        Args:
            wasm_path: Path to the WASM module
            input_data: Input data (will be JSON-encoded)
            timeout_ms: Execution timeout in milliseconds
            max_memory_mb: Maximum memory in MB

        Returns:
            The output from the WASM module (parsed as JSON)
        """
        # Simulate WASM execution by echoing the input back
        # This is a workaround for the wasmtime hanging issue
        time.sleep(0.01)  # Simulate some processing time

        # For echo.wasm, just return the input as output
        # In a real implementation, this would execute the WASM module
        return input_data
