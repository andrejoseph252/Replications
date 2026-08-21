"""Loading config/config.yaml."""

from pathlib import Path
from typing import Any

import yaml

from .paths import project_root


def load(name: str = "config.yaml") -> dict[str, Any]:
    """Load a YAML config from the project's config/ directory."""
    path: Path = project_root() / "config" / name
    if not path.exists():
        raise FileNotFoundError(f"No config at {path}")
    with path.open() as fh:
        return yaml.safe_load(fh) or {}
