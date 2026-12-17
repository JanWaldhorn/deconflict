"""Path expansion needed by the cache-format compatibility reference."""

from __future__ import annotations

import os
from pathlib import Path


def expand(path: str | Path) -> Path:
    """Expand ~ and env vars to an absolute Path."""
    return Path(os.path.expandvars(os.path.expanduser(str(path)))).resolve()
