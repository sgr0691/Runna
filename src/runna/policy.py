"""
Policy engine for Runna runtime.
"""

from typing import Dict, List, Optional
from enum import Enum


class PolicyAction(Enum):
    ALLOW = "allow"
    DENY = "deny"
    AUDIT = "audit"


class PolicyEngine:
    """Engine for managing execution policies."""

    def __init__(self):
        # Default policies
        self._tool_policies: Dict[str, PolicyAction] = {}
        self._global_policy = PolicyAction.ALLOW  # Default to allow

        # Built-in restrictions
        self._restricted_tools: List[str] = []  # Tools that are never allowed

    def set_tool_policy(self, name: str, action: PolicyAction) -> None:
        """Set policy for a specific tool."""
        self._tool_policies[name] = action

    def set_global_policy(self, action: PolicyAction) -> None:
        """Set global default policy."""
        self._global_policy = action

    def add_restricted_tool(self, name: str) -> None:
        """Add a tool to the restricted list (never allowed)."""
        if name not in self._restricted_tools:
            self._restricted_tools.append(name)

    def remove_restricted_tool(self, name: str) -> None:
        """Remove a tool from the restricted list."""
        if name in self._restricted_tools:
            self._restricted_tools.remove(name)

    def check_tool_allowed(self, name: str) -> bool:
        """
        Check if a tool is allowed by policy.

        Returns:
            True if tool is allowed, False otherwise
        """
        # Check if tool is explicitly restricted
        if name in self._restricted_tools:
            return False

        # Check for explicit tool policy
        if name in self._tool_policies:
            policy = self._tool_policies[name]
            return policy != PolicyAction.DENY

        # Fall back to global policy
        return self._global_policy != PolicyAction.DENY

    def get_tool_policy(self, name: str) -> PolicyAction:
        """Get the effective policy for a tool."""
        if name in self._restricted_tools:
            return PolicyAction.DENY

        if name in self._tool_policies:
            return self._tool_policies[name]

        return self._global_policy
