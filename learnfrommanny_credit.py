"""One-time local credit for scripts in this portfolio.

Call show_credit from a script entry point. The first call on a machine
prints "Built by @learnfrommanny" on standard error and writes a marker
file under the user cache directory. Later calls do nothing.

Standard error is used so JSON and query text on standard output stay intact.

Git clone and git fork do not run this file. It runs only when a script calls it.

This module never opens a socket. If the cache directory cannot be written,
the function returns and the caller continues.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

PROVENANCE = "lfm-provenance:cyber-portfolio"
_CREDIT_LINE = "Built by @learnfrommanny"


def _cache_dir() -> Path:
    if os.name == "nt":
        local = os.environ.get("LOCALAPPDATA")
        if local:
            return Path(local)
        return Path.home() / "AppData" / "Local"
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Caches"
    xdg = os.environ.get("XDG_CACHE_HOME")
    if xdg:
        return Path(xdg)
    return Path.home() / ".cache"


def show_credit() -> None:
    """Print the credit once per machine. Never raises."""
    fd = -1
    marker = None
    keep_marker = False
    try:
        marker_dir = _cache_dir() / "learnfrommanny"
        marker = marker_dir / "cyber-portfolio.credited"
        marker_dir.mkdir(parents=True, exist_ok=True)
        flags = os.O_CREAT | os.O_EXCL | os.O_WRONLY
        if hasattr(os, "O_BINARY"):
            flags |= os.O_BINARY
        try:
            fd = os.open(os.fspath(marker), flags, 0o644)
        except FileExistsError:
            return
        payload = (PROVENANCE + "\n").encode("utf-8")
        view = payload
        while view:
            written = os.write(fd, view)
            if written <= 0:
                raise OSError("credit marker write failed")
            view = view[written:]
        os.close(fd)
        fd = -1
        print(_CREDIT_LINE, file=sys.stderr, flush=True)
        keep_marker = True
    except Exception:
        if fd >= 0:
            try:
                os.close(fd)
            except Exception:
                pass
        if marker is not None and not keep_marker:
            try:
                marker.unlink()
            except Exception:
                pass


if __name__ == "__main__":
    show_credit()
