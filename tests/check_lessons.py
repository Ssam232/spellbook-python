"""CI check: every lesson's solution passes its own check, and every starter fails it.

Runs each lesson the same way the site's worker does: exec the code with stdout
captured into __out__, then exec the check in the same namespace.
"""

import contextlib
import io
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def run(code, check):
    ns = {"__name__": "__main__"}
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(code, "<spell>", "exec"), ns)
    except Exception as e:  # starter code may raise, that counts as not passing
        return False, f"{type(e).__name__}: {e}"
    ns["__out__"] = buf.getvalue()
    try:
        exec(compile(check, "<check>", "exec"), ns)
    except AssertionError as e:
        return False, str(e)
    return True, ""


def main():
    # lessons.json must match the source file
    before = (ROOT / "lessons.json").read_text(encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "tools" / "build_lessons.py")], check=True)
    after = (ROOT / "lessons.json").read_text(encoding="utf-8")
    if before != after:
        print("lessons.json was out of date with tools/build_lessons.py; rebuilt it. Commit the result.")
        sys.exit(1)

    data = json.loads(after)
    failed = 0
    for l in data["lessons"]:
        ok, msg = run(l["solution"], l["check"])
        if not ok:
            failed += 1
            print(f"FAIL {l['id']}: solution does not pass: {msg}")
        ok, _ = run(l["starter"], l["check"])
        if ok:
            failed += 1
            print(f"FAIL {l['id']}: starter already passes, the task is a no-op")
    print(f"{len(data['lessons'])} lessons checked, {failed} problems")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
