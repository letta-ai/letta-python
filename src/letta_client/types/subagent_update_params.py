# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, TypedDict

__all__ = ["SubagentUpdateParams"]


class SubagentUpdateParams(TypedDict, total=False):
    agent_id: Optional[str]

    archived: bool

    conversation_id: Optional[str]

    error_code: Optional[str]

    error_message: Optional[str]

    expected_run_id: Optional[str]

    report: str

    run_id: str

    run_start: Literal[True]

    status: Literal["starting", "running", "idle", "completed", "failed", "stopped", "timed_out"]

    worker_session_id: Optional[str]
