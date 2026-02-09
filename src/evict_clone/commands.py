from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List


@dataclass(frozen=True)
class CommandSpec:
    name: str
    description: str
    example: str | None = None


COMMAND_SPECS: List[CommandSpec] = [
    CommandSpec(name="ban", description="Ban a member from the server.", example="/ban @user spamming"),
    CommandSpec(name="kick", description="Kick a member from the server.", example="/kick @user"),
    CommandSpec(name="mute", description="Mute a member for a duration.", example="/mute @user 10m"),
    CommandSpec(name="unmute", description="Remove a member's mute.", example="/unmute @user"),
    CommandSpec(name="warn", description="Warn a member.", example="/warn @user Keep it civil"),
    CommandSpec(name="warnings", description="List warnings for a member.", example="/warnings @user"),
    CommandSpec(name="clear", description="Bulk delete messages in a channel.", example="/clear 20"),
    CommandSpec(name="lock", description="Lock a channel.", example="/lock #general"),
    CommandSpec(name="unlock", description="Unlock a channel.", example="/unlock #general"),
    CommandSpec(name="slowmode", description="Set channel slowmode.", example="/slowmode #general 10s"),
    CommandSpec(name="userinfo", description="Show user information.", example="/userinfo @user"),
    CommandSpec(name="serverinfo", description="Show server information.", example="/serverinfo"),
    CommandSpec(name="help", description="Show available commands.", example="/help"),
]


def iter_commands() -> Iterable[CommandSpec]:
    return COMMAND_SPECS
