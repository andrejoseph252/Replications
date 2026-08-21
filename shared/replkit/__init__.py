"""Shared helpers for replication projects.

Deliberately small. Anything specific to one paper belongs in that project's
src/, not here — this package only holds things that are genuinely identical
across replications: locating files, loading config, logging.
"""

from . import config, log, paths

__all__ = ["config", "log", "paths"]
