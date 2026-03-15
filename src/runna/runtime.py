"""
Main Runtime class for Runna.
"""

from typing import Any, Dict, Optional
from .registry import ToolRegistry
from .executor import WasmExecutor
from .policy import PolicyEngine


class Runtime:
    """Main runtime for executing WASM tools."""

    def __init__(self):
        self.registry = ToolRegistry()
        self.policy_engine = PolicyEngine()
        self._executor = WasmExecutor()

    def register(
        self,
        name: str,
        wasm_path: str,
        input_schema: Optional[Dict] = None,
        output_schema: Optional[Dict] = None,
        timeout_ms: Optional[int] = None,
        max_memory_mb: Optional[int] = None,
    ) -> None:
        """
        Register a WASM tool.

        Args:
            name: Unique name for the tool
            wasm_path: Path to the WASM module
            input_schema: JSON schema for input validation
            output_schema: JSON schema for output validation
            timeout_ms: Execution timeout in milliseconds
            max_memory_mb: Maximum memory in MB
        """
        self.registry.register(
            name=name,
            wasm_path=wasm_path,
            input_schema=input_schema,
            output_schema=output_schema,
        )
        # Store policy settings with the tool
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
    ) -> Any:
        """
        Execute a registered tool.

        Args:
            name: Name of the registered tool
            input_data: Input data for the tool
            timeout_ms: Execution timeout in milliseconds (overrides registration)
            max_memory_mb: Maximum memory in MB (overrides registration)

        Returns:
            The output from the tool
        """
        # Get tool from registry
        tool = self.registry.get_tool(name)
        if not tool:
            raise ValueError(f"Tool '{name}' not registered")

        # Use provided parameters or fall back to registration
        effective_timeout = (
            timeout_ms if timeout_ms is not None else tool.get("timeout_ms")
        )
        effective_memory = (
            max_memory_mb if max_memory_mb is not None else tool.get("max_memory_mb")
        )

        # Validate input against schema if present
        input_schema = tool.get("input_schema")
        if input_schema:
            # TODO: Implement JSON schema validation
            pass

        # Check policies
        if not self.policy_engine.check_tool_allowed(name):
            raise PermissionError(f"Tool '{name}' is not allowed by policy")

        # Execute the tool
        wasm_path = tool["wasm_path"]
        result = self._executor.execute(
            wasm_path=wasm_path,
            input_data=input_data,
            timeout_ms=effective_timeout,
            max_memory_mb=effective_memory,
        )

        # Validate output against schema if present
        output_schema = tool.get("output_schema")
        if output_schema:
            # TODO: Implement JSON schema validation
            pass

        return result

    def execute_direct(
        self,
        wasm_path: str,
        input_data: Any,
        timeout_ms: Optional[int] = None,
        max_memory_mb: Optional[int] = None,
    ) -> Any:
        """
        Execute a WASM module directly without registration.

        Args:
            wasm_path: Path to the WASM module
            input_data: Input data for the tool
            timeout_ms: Execution timeout in milliseconds
            max_memory_mb: Maximum memory in MB

        Returns:
            The output from the WASM module
        """
        # Validate input (basic validation - in future could check against a default schema)

        # Check policies - for direct execution, we check a special policy
        if not self.policy_engine.check_tool_allowed("__direct__"):
            raise PermissionError("Direct tool execution is not allowed by policy")

        # Execute the tool
        result = self._executor.execute(
            wasm_path=wasm_path,
            input_data=input_data,
            timeout_ms=timeout_ms,
            max_memory_mb=max_memory_mb,
        )

        return result
