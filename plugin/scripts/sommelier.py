#!/usr/bin/env python3
"""sommelier plugin entry point: the hooks, the skills' commands, setup, doctor, update, uninstall.

Run `<python> sommelier.py --help`. Hooks call it in exec form as `<python> -I <plugin>/scripts/sommelier.py hook
<event>` (no shell on any OS; `-I` keeps the current folder, PYTHON* variables and user site-packages out). Like
onto.py, this launcher stays tiny and loads sommelier_lib.py by its explicit path, so its bytecode is cached next to
it (Claude Code sets PYTHONDONTWRITEBYTECODE for hooks) and nothing is imported from sys.path's first entry.
"""
import importlib.util as _util
import os as _os
import sys as _sys


def _load(name):
    spec = _util.spec_from_file_location(name, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)),
                                                             name + ".py"))
    mod = _util.module_from_spec(spec)
    _sys.modules[name] = mod
    dwb, _sys.dont_write_bytecode = _sys.dont_write_bytecode, False
    try:
        spec.loader.exec_module(mod)
    finally:
        _sys.dont_write_bytecode = dwb
    return mod


if __name__ == "__main__":
    _sys.exit(_load("sommelier_lib").main(_sys.argv[1:]))
