# ✦ Spellbook: Python for the lab

Learn Python by casting spells. Each lesson is a short story, a real task and a code editor, and real Python runs right in your browser through [Pyodide](https://pyodide.org). Nothing to install, and it works on any computer with a modern browser.

The lessons are built around the kind of work biomedical engineers actually do: cleaning messy readings, summarising a cohort, reviewing someone else's analysis code, and using NumPy on force traces.

## Chapters

1. **The Apprentice's Grimoire:** `print`, variables, f-strings, lists
2. **The Adept's Laboratory:** `if`/`else`, loops, functions, dictionaries
3. **The Mage's Clinic:** errors and `try`/`except`, code review, NumPy
4. **The Researcher's Archive:** `while` loops, CSV files, sorting, list comprehensions, grouping, classes
5. **The Loremaster's Ledger:** pandas tables, filtering, new columns, missing values, `groupby`, repeated trials, `merge`, and a project from raw files to a results table

Finish a spell to unlock the next, earn XP, climb the ranks and collect spell cards. A free-form Sandbox runs any Python you like. Progress is saved in your own browser.

## How it works

- A plain static site: `index.html`, `css/`, `js/` and `lessons.json`. No build step, no server.
- Python runs in a Web Worker (`js/py-worker.js`), loading Pyodide from the jsDelivr CDN, so a runaway loop can be stopped without freezing the page.
- Each lesson has a hidden Python check that runs after your code. `py/runner.py` runs both, in the browser and in CI, and turns crashes into plain words.

## Adding or changing lessons

Lessons live in `tools/build_lessons.py`. Edit them there, then:

```bash
python3 tools/build_lessons.py   # regenerates lessons.json
python3 tests/check_lessons.py   # solutions and the right answers in tests/attempts.py must pass, wrong ones must not
```

The same check runs on every push (see `.github/workflows/check-lessons.yml`).

## Run it locally

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000. (Opening `index.html` directly from disk won't work, because browsers block loading `lessons.json` and the worker from `file://`.)

## Hosting

Served by GitHub Pages from the `main` branch. Every push to `main` updates the live site.
