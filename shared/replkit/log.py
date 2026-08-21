"""Logging that goes to the console and to output/logs/ at once.

Scripts get a run log for free, which matters when an estimation takes an hour
and you need to know what the sample size was three days later.
"""

import logging
import sys
from pathlib import Path

from .paths import output

_FORMAT = "%(asctime)s %(name)-14s %(levelname)-7s %(message)s"


def setup(script: str | Path, level: int = logging.INFO) -> logging.Logger:
    """Return a logger named after `script`, tee'd to output/logs/<name>.log."""
    name = Path(script).stem
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(level)
    formatter = logging.Formatter(_FORMAT, datefmt="%H:%M:%S")

    console = logging.StreamHandler(sys.stdout)
    console.setFormatter(formatter)
    logger.addHandler(console)

    file_handler = logging.FileHandler(output("logs") / f"{name}.log")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger
