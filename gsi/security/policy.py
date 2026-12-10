"""Small explicit permission policy for GSI's first milestone."""

from dataclasses import dataclass


@dataclass(frozen=True)
class PolicyDecision:
    allowed: bool
    reason: str


class PermissionPolicy:
    """Allow only explicitly enabled low-risk actions."""

    DEFAULT_ALLOWED = frozenset({"read_project", "run_tests"})

    def __init__(self, enabled_actions: set[str] | frozenset[str] | None = None) -> None:
        self._enabled = frozenset(enabled_actions or self.DEFAULT_ALLOWED)

    def check(self, action: str) -> PolicyDecision:
        if action in self._enabled:
            return PolicyDecision(True, f"{action} is explicitly enabled")
        return PolicyDecision(False, f"{action} is not enabled; human approval is required")
