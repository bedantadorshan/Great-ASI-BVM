"""Initial task orchestrator. Model and tool adapters are added in later milestones."""

from dataclasses import dataclass
from typing import Protocol

from gsi.observability.audit import AuditLog
from gsi.security.policy import PermissionPolicy


class TaskHandler(Protocol):
    def handle(self, task: str) -> str: ...


@dataclass
class GSI:
    audit: AuditLog
    policy: PermissionPolicy

    def submit(self, task: str, handler: TaskHandler, *, actor: str = "owner") -> str:
        if not task.strip():
            raise ValueError("task must not be empty")

        self.audit.record("task_received", actor=actor, details={"task_length": len(task)})
        decision = self.policy.check("run_tests")
        if not decision.allowed:
            self.audit.record("task_blocked", actor=actor, details={"reason": decision.reason})
            raise PermissionError(decision.reason)

        result = handler.handle(task)
        self.audit.record("task_completed", actor="gsi", details={"result_length": len(result)})
        return result
