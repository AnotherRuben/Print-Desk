"""Builds PrintDesk.exe (a folder with PrintDesk.exe and everything it needs, Python
included) with PyInstaller, and zips it. GitHub does this by itself for every release
(.github/workflows/build-exe.yml); to do it on your own PC:

    py -m pip install -r requirements.txt pyinstaller
    py tools\\build_exe.py

The result is dist\\PrintDesk-windows.zip.
"""
from __future__ import annotations

import importlib.util
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ["panel.html", "settings.html", "log.html"]
EXTRAS = ["README.md", "LICENSE"]


def simconnect_dll() -> str | None:
    spec = importlib.util.find_spec("SimConnect")
    for folder in (spec.submodule_search_locations or []) if spec else []:
        p = os.path.join(folder, "SimConnect.dll")
        if os.path.exists(p):
            return p
    return None


def main():
    os.chdir(ROOT)
    args = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--onedir", "--console",
            "--name", "PrintDesk", "--distpath", "dist", "--workpath", "build", "--specpath", "build"]
    for page in PAGES:
        args += ["--add-data", f"{ROOT / page}{os.pathsep}."]
    dll = simconnect_dll()
    if dll:
        args += ["--add-binary", f"{dll}{os.pathsep}."]
    elif sys.platform == "win32":
        sys.exit("SimConnect isn't installed: py -m pip install -r requirements.txt")
    args.append(str(ROOT / "printdesk.py"))
    subprocess.run(args, check=True)
    out = ROOT / "dist" / "PrintDesk"
    for extra in EXTRAS:
        shutil.copy2(ROOT / extra, out / extra)
    name = "PrintDesk-windows" if sys.platform == "win32" else f"PrintDesk-{sys.platform}"
    zipped = shutil.make_archive(str(ROOT / "dist" / name), "zip", ROOT / "dist", "PrintDesk")
    print("Built", zipped)


if __name__ == "__main__":
    main()
