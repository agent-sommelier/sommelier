#!/usr/bin/env python3
"""Ontology CLI launcher. The engine lives in onto_lib.py (run `python scripts/onto.py --help` for the commands).

Hooks call this file on every prompt and tool use. Python never caches the bytecode of the script it runs, but it does
cache imported modules, so this launcher stays tiny and imports onto_lib.py by its explicit path (bytecode cached in
scripts/__pycache__/, also when the environment sets PYTHONDONTWRITEBYTECODE, as Claude Code does for hooks). The
import does not touch sys.path, so with `python -P` no other module from this folder or the current directory is ever
imported. Measured on Windows: about 20 ms less per hook call (no recompile of the 3,000-line engine).
"""
import importlib.util as _util
import os as _os
import sys as _sys

_spec = _util.spec_from_file_location(
    "onto_lib", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "onto_lib.py"))
_lib = _util.module_from_spec(_spec)
_sys.modules["onto_lib"] = _lib
_dwb, _sys.dont_write_bytecode = _sys.dont_write_bytecode, False   # Claude Code sets PYTHONDONTWRITEBYTECODE for
try:                                                               # hooks; the engine's own cache is still wanted
    _spec.loader.exec_module(_lib)
finally:
    _sys.dont_write_bytecode = _dwb

if __name__ == "__main__":
    _sys.exit(_lib.run(_sys.argv))
else:                                   # `import onto` (tests, eval harnesses) gets the engine module itself
    _sys.modules[__name__] = _lib
