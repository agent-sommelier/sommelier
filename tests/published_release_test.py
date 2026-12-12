#!/usr/bin/env python3
"""A brand-new install of this checkout's plugin against the PUBLISHED knowledge release (network; throwaway home).

  python tests/published_release_test.py [--source github:<owner>/<repo>]

The other tests pack the checkout's own knowledge/, so they cannot see the case where the plugin on main refuses the
release that new users really download (that happened with plugin 0.7.0 and k-2026-W50: a new install got no knowledge).
A failure here means: start the release workflow (docs/MAINTENANCE.md, "Release signing") before or right after the
plugin change reaches main. Exit 1 when the install does not end with usable knowledge.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOM = os.path.join(REPO, "plugin", "scripts", "sommelier.py")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    source = sys.argv[sys.argv.index("--source") + 1:][:1] if "--source" in sys.argv else []
    tmp = tempfile.mkdtemp(prefix="sommelier-published-")
    home, root = os.path.join(tmp, "home"), os.path.join(tmp, "root")
    os.makedirs(home)
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("CLAUDE_PLUGIN_", "ONTOLOGY_", "SOMMELIER_", "CLAUDE_CODE_"))}
    env.update({"HOME": home, "USERPROFILE": home, "CLAUDE_CONFIG_DIR": os.path.join(home, ".claude"),
                "ONTOLOGY_HOST": "simhost"})
    failed = 0

    def step(name, args, want):
        p = subprocess.run([sys.executable, "-I", SOM, "--root", root] + args, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", env=env, cwd=tmp, timeout=600)
        out = p.stdout + p.stderr
        good = p.returncode == 0 and want(out)
        print(f"[{'PASS' if good else 'FAIL'}] {name}" + ("" if good else f" (exit {p.returncode})\n{out[-1500:]}"))
        return 0 if good else 1

    try:
        failed += step("setup downloads, verifies and accepts the published release",
                       ["setup"] + (["--source"] + source if source else []), lambda o: "Common knowledge: ok" in o)
        try:
            with open(os.path.join(root, "common.lock"), encoding="utf-8") as fh:
                lock = json.load(fh)
        except (OSError, ValueError):
            lock = {}
        ok = lock.get("signed") is True
        failed += 0 if ok else 1
        print(f"[{'PASS' if ok else 'FAIL'}] the installed knowledge is the signed release {lock.get('release', '(none)')}")
        failed += step("needs lists what people want to get done", ["needs"], lambda o: "- design-ui:" in o)
        failed += step("find --needs finds entries", ["find", "--needs", "design-ui", "landing", "page"],
                       lambda o: o.count("\n- ") >= 10)
        failed += step("show prints an entry", ["show", "skill-impeccable"], lambda o: "## What" in o)
        failed += step("a second update has nothing to do", ["update"], lambda o: "up to date" in o)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("published release: " + ("pass" if not failed else f"{failed} step(s) failed"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
