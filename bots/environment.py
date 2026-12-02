from __future__ import annotations

import os
import shlex
from pathlib import Path
from typing import TYPE_CHECKING

from google.adk.environment import ExecutionResult, LocalEnvironment

if TYPE_CHECKING:
    from google.adk.agents.context import Context


class SandboxedEnvironment(LocalEnvironment):
    def _check_command(self, command: str) -> None:
        working_dir = self.working_dir
        if working_dir is None:
            return
        root = working_dir.resolve()
        try:
            tokens = shlex.split(command)
        except ValueError:
            tokens = command.split()
        for token in tokens:
            candidate = token.split("=", 1)[1] if "=" in token and not token.startswith("-") else token
            candidate = os.path.expandvars(os.path.expanduser(candidate))
            path = Path(candidate)
            if path.is_absolute() or ".." in path.parts:
                resolved = path if path.is_absolute() else root / path
                if not resolved.resolve().is_relative_to(root):
                    raise ValueError(f"Command references a path outside the workspace: {token}")

    async def execute(self, command: str, *, timeout: float | None = None, ctx: Context | None = None) -> ExecutionResult:
        self._check_command(command)
        return await super().execute(command, timeout=timeout, ctx=ctx)
