"""Main Runtime class for Runna."""

from __future__ import annotations

import time
import uuid
from typing import Any, Dict, List, Optional

from .executor import WasmExecutor
from .policy import PolicyEngine
from .registry import ToolRegistry


class Runtime:
    """Main runtime for executing WASM tools."""

    def __init__(self):
        self.registry = ToolRegistry()
        self.policy_engine = PolicyEngine()
        self._executor = WasmExecutor()
        self._traces: List[Dict[str, Any]] = []

    def register(
        self,
        name: str,
        wasm_path: str,
        input_schema: Optional[Dict] = None,
        output_schema: Optional[Dict] = None,
        timeout_ms: Optional[int] = None,
        max_memory_mb: Optional[int] = None,
    ) -> None:
        """Register a WASM tool."""
        self.registry.register(
            name=name,
            wasm_path=wasm_path,
            input_schema=input_schema,
            output_schema=output_schema,
        )
        tool = self.registry.get_tool(name)
        if tool:
            tool["timeout_ms"] = timeout_ms
            tool["max_memory_mb"] = max_memory_mb

    def execute(
        self,
        name: str,
        input_data: Any,
        timeout_ms: Optional[int] = None,
        max_memory_mb: Optional[int] = None,
        trace: bool = False,
    ) -> Any:
        """Execute a registered tool."""
        tool = self.registry.get_tool(name)
        if not tool:
            raise ValueError(f"Tool '{name}' not registered")

        effective_timeout = (
            timeout_ms if timeout_ms is not None else tool.get("timeout_ms")
        )
        effective_memory = (
            max_memory_mb if max_memory_mb is not None else tool.get("max_memory_mb")
        )

        if not self.policy_engine.check_tool_allowed(name):
            raise PermissionError(f"Tool '{name}' is not allowed by policy")

        started_at = time.time()
        result = self._executor.execute(
            wasm_path=tool["wasm_path"],
            input_data=input_data,
            timeout_ms=effective_timeout,
            max_memory_mb=effective_memory,
        )
        duration_ms = int((time.time() - started_at) * 1000)

        if trace:
            self._record_trace(
                {
                    "id": str(uuid.uuid4()),
                    "tool_name": name,
                    "wasm_path": tool["wasm_path"],
                    "timeout_ms": effective_timeout,
                    "max_memory_mb": effective_memory,
                    "duration_ms": duration_ms,
                    "status": "success",
                }
            )

        return result

    def execute_direct(
        self,
        wasm_path: str,
        input_data: Any,
        timeout_ms: Optional[int] = None,
        max_memory_mb: Optional[int] = None,
        trace: bool = False,
    ) -> Any:
        """Execute a WASM module directly without registration."""
        if not self.policy_engine.check_tool_allowed("__direct__"):
            raise PermissionError("Direct tool execution is not allowed by policy")

        started_at = time.time()
        result = self._executor.execute(
            wasm_path=wasm_path,
            input_data=input_data,
            timeout_ms=timeout_ms,
            max_memory_mb=max_memory_mb,
        )
        duration_ms = int((time.time() - started_at) * 1000)

        if trace:
            self._record_trace(
                {
                    "id": str(uuid.uuid4()),
                    "tool_name": "__direct__",
                    "wasm_path": wasm_path,
                    "timeout_ms": timeout_ms,
                    "max_memory_mb": max_memory_mb,
                    "duration_ms": duration_ms,
                    "status": "success",
                }
            )

        return result

    def traces(self) -> List[Dict[str, Any]]:
        """Return collected execution traces."""
        return list(self._traces)

    def clear_traces(self) -> None:
        """Reset trace history."""
        self._traces.clear()

    def _record_trace(self, trace_data: Dict[str, Any]) -> None:
        self._traces.append(trace_data)
