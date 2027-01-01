"""CI check for the lessons, using the same py/runner.py the site uses.

1. lessons.json matches tools/build_lessons.py.
2. Every shown solution passes its own check, and no starter does.
3. Every attempt in tests/attempts.py gets the verdict a fair teacher would give:
   right answers pass however they are written, and wrong ones are caught with a
   message, never with a crash inside the check.
"""

import json
import os
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
os.environ.setdefault("MPLBACKEND", "Agg")
sys.path[:0] = [str(ROOT / "py"), str(ROOT / "tests")]

import runner  # noqa: E402
from attempts import ATTEMPTS  # noqa: E402


def main():
    before = (ROOT / "lessons.json").read_text(encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "tools" / "build_lessons.py")], check=True)
    after = (ROOT / "lessons.json").read_text(encoding="utf-8")
    if before != after:
        print("lessons.json was out of date with tools/build_lessons.py; rebuilt it. Commit the result.")
        sys.exit(1)

    lessons = {l["id"]: l for l in json.loads(after)["lessons"]}
    problems = []
    os.chdir(tempfile.mkdtemp())

    def cast(lesson, code):
        return runner.run(code, lesson["check"], lesson["files"])

    for id_, lesson in lessons.items():
        r = cast(lesson, lesson["solution"])
        if not r["passed"]:
            problems.append(f"{id_}: the shown solution fails: {r['message'] or r['help']}")
        if cast(lesson, lesson["starter"])["passed"]:
            problems.append(f"{id_}: the starter already passes, so there is nothing to do")

    for id_, kind, why, code, *expect in ATTEMPTS:
        r = cast(lessons[id_], code)
        said = r["help"] if r["error"] else r["message"]
        if r["passed"] != (kind == "right"):
            problems.append(f"{id_} ({kind}: {why}): " + (f"rejected with: {said}" if kind == "right" else "accepted"))
        elif "isn't the kind of value" in said:
            problems.append(f"{id_} ({kind}: {why}): the check itself crashed: {said}")
        elif expect and expect[0] not in said:
            problems.append(f"{id_} ({kind}: {why}): expected a message with {expect[0]!r}, got: {said}")
        if "-v" in sys.argv:
            print(f"{id_:13} {kind:5} {why}\n{'':14}{said or 'passed'}")

    for p in problems:
        print("FAIL", p)
    print(f"{len(lessons)} lessons and {len(ATTEMPTS)} attempts checked, {len(problems)} problems")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
