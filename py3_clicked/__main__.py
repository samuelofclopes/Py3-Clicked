
import os, sys
from importlib.util import find_spec
from pathlib import Path

def _use_venv_if_needed():
    if find_spec("pynput"):
        return
    base = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))
    venv = base / "py3-clicked" / "venv"
    sites = list(venv.glob("lib/python*/site-packages")) if sys.platform != "win32" \
        else [venv / "Lib" / "site-packages"]
    if sites:
        sys.path.append(str(sites[-1]))


_use_venv_if_needed()

if __package__:  # normal: main.py or python -m py3_clicked
    from .ui import AutoClickerGUI
else:  # run by path: no package context, add repo root and import absolutely
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from py3_clicked.ui import AutoClickerGUI

def main():
    AutoClickerGUI().mainloop()


if __name__ == "__main__":
    main()
