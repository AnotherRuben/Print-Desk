"""Where Print Desk keeps things.

DATA: your settings, logins, logs and caches. The Print Desk folder, or the folder
      PrintDesk.exe is in.
RES:  the files that come with Print Desk (the web pages, the bundled SimConnect.dll).
      Inside PrintDesk.exe's _internal folder when running as the .exe.
"""
from __future__ import annotations

import sys
from pathlib import Path

FROZEN = bool(getattr(sys, "frozen", False))
DATA = Path(sys.executable).resolve().parent if FROZEN else Path(__file__).resolve().parent
RES = Path(getattr(sys, "_MEIPASS", DATA)) if FROZEN else DATA
