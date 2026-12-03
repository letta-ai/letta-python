# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

from .._types import SequenceNotStr

__all__ = ["ConversationForkParams"]


class ConversationForkParams(TypedDict, total=False):
    agent_id: Optional[str]
    """Agent ID for agent-direct mode with 'default' conversation"""

    hidden: bool
    """Whether the forked conversation should be hidden from listings"""

    message_id: Optional[str]
    """The ID of the message in the format 'message-<uuid4>'"""

    ephemeral: bool

    is_subagent: bool

    name: Optional[str]

    summary: Optional[str]

    tags: SequenceNotStr[str]
