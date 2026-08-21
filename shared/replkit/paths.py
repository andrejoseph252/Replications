"""Path resolution relative to the project root.

Absolute paths are the single most common reason a replication fails to run on
someone else's machine. Every script should get its paths from here.
"""

from pathlib import Path

_MARKERS = ("pyproject.toml", "renv.lock", "Makefile")


def project_root(start: Path | str | None = None) -> Path:
    """Walk upward from `start` until a project marker file is found."""
    here = Path(start or Path.cwd()).resolve()
    if here.is_file():
        here = here.parent
    for candidate in (here, *here.parents):
        if any((candidate / m).exists() for m in _MARKERS):
            return candidate
    raise RuntimeError(f"No project root above {here} (looked for {_MARKERS})")


def data(stage: str = "raw") -> Path:
    """Path to data/<stage>/, created if absent. stage: raw|interim|processed."""
    if stage not in ("raw", "interim", "processed"):
        raise ValueError(f"Unknown data stage: {stage!r}")
    p = project_root() / "data" / stage
    p.mkdir(parents=True, exist_ok=True)
    return p


def output(kind: str = "figures") -> Path:
    """Path to output/<kind>/, created if absent. kind: figures|tables|logs."""
    if kind not in ("figures", "tables", "logs"):
        raise ValueError(f"Unknown output kind: {kind!r}")
    p = project_root() / "output" / kind
    p.mkdir(parents=True, exist_ok=True)
    return p
