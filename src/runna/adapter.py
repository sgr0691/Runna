"""Adapter layer for integrating Runna with agent frameworks."""

from typing import Any

from .runtime import Runtime


class RunnaToolAdapter:
    """Simple framework-agnostic adapter that routes tool execution to Runna."""

    def __init__(self, runtime: Runtime, tool_name: str):
        self.runtime = runtime
        self.tool_name = tool_name

    def execute(self, input_data: Any) -> Any:
        """Execute the configured tool through the Runna runtime."""
        return self.runtime.execute(self.tool_name, input_data)
