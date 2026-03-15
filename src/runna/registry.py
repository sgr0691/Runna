"""
Tool registry for Runna runtime.
"""

from typing import Dict, Any, Optional
from .executor import WasmExecutor


class ToolRegistry:
    """Registry for managing WASM tools."""

    def __init__(self):
        self._tools: Dict[str, Dict[str, Any]] = {}
        self._executor = WasmExecutor()

    def register(
        self,
        name: str,
        wasm_path: str,
        input_schema: Optional[Dict] = None,
        output_schema: Optional[Dict] = None,
    ) -> None:
        """
        Register a WASM tool.

        Args:
            name: Unique name for the tool
            wasm_path: Path to the WASM module
            input_schema: JSON schema for input validation
            output_schema: JSON schema for output validation
        """
        self._tools[name] = {
            "wasm_path": wasm_path,
            "input_schema": input_schema,
            "output_schema": output_schema,
            "executor": self._executor,
        }

    def get_tool(self, name: str) -> Optional[Dict[str, Any]]:
        """Get tool configuration by name."""
        return self._tools.get(name)

    def unregister(self, name: str) -> bool:
        """Unregister a tool by name."""
        if name in self._tools:
            del self._tools[name]
            return True
        return False

    def list_tools(self) -> list:
        """List all registered tool names."""
        return list(self._tools.keys())
