"""
Command handling for TaskTrackerCLI.

Exposes ``dispatch_command``, which routes a parsed command to its handler.
"""

from tasktrackercli.commands import commands
from tasktrackercli.commands.registry import dispatch_command


__all__ = ['dispatch_command']
