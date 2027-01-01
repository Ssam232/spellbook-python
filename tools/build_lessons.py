"""Source of truth for the Spellbook lessons.

Edit the LESSONS list below, then run:
    python3 tools/build_lessons.py
to regenerate lessons.json (the file the site loads).

Each lesson:
  id        short unique slug
  chapter   chapter number (see CHAPTERS)
  spell     the spell's name, shown on its card
  title     what the lesson teaches, in plain words
  mentor    what Professor Hoot says to open the lesson
  lesson    the teaching text (small HTML allowed: <p>, <code>, <b>, <ul>, <li>, <pre>)
  task      what the learner has to do
  starter   code that starts in the editor
  solution  a working answer (checked in CI, revealed after 3 misses)
  check     Python run after the learner's code, in the same namespace.
            __out__ holds everything the code printed.
            Raise AssertionError("friendly hint") when the task isn't met.
  hints     a list of nudges, shown one at a time
  packages  optional list of Pyodide packages to load first (e.g. ["numpy"])
  reveal_after  optional, for projects built in stages: misses before "Show an answer"
            appears (default 3). Finishing before then earns the bonus XP.
"""

import json
import pathlib

CHAPTERS = [
    {"n": 1, "name": "The Apprentice's Grimoire", "blurb": "The words every spell is made of."},
    {"n": 2, "name": "The Adept's Laboratory", "blurb": "Spells that decide, repeat and remember."},
    {"n": 3, "name": "The Mage's Clinic", "blurb": "Reading, fixing and judging real research code."},
    {"n": 4, "name": "The Researcher's Archive", "blurb": "Loading, sorting and grouping a real dataset, start to finish."},
    {"n": 5, "name": "The Loremaster's Ledger", "blurb": "Whole tables at once with pandas, ending in a full analysis you build yourself."},
]

LESSONS = [
    # ---------------- Chapter 1 ----------------
    dict(
        id="incantation",
        chapter=1,
        spell="Lumos",
        title="print(): your first incantation",
        mentor="Every mage starts by making light. In Python, you speak to the world with print().",
        lesson="""<p>A spell is just words a computer obeys. The most basic one is <code>print()</code>: whatever you put inside the brackets appears in the output scroll.</p>
<pre>print("Hello, lab!")</pre>
<p>Text goes inside quotes. Quotes tell Python <b>this is words, not a command</b>. Numbers don't need quotes: <code>print(42)</code>.</p>""",
        task="Cast the light spell: print the word Lumos.",
        starter='# Write your spell below, then press Cast (or Ctrl+Enter)\n',
        solution='print("Lumos")\n',
        check='assert "Lumos" in __out__, "The scroll is still dark. Try print(\\"Lumos\\") with the quotes."',
        hints=["Put the word inside quotes.", 'It looks like: print("...")'],
    ),
    dict(
        id="reagents",
        chapter=1,
        spell="Alchemist's Label",
        title="Variables and types",
        mentor="A potion is useless if you forget what's in the flask. Variables are labels on your flasks.",
        lesson="""<p>A <b>variable</b> is a name stuck to a value with <code>=</code>.</p>
<pre>rat_id = "R-07"        # str (text)
mass_g = 312.5         # float (decimal number)
n_trials = 4           # int (whole number)
is_ovx = True          # bool (True or False)</pre>
<p><code>type(x)</code> tells you what kind of value <code>x</code> holds. Names use lowercase and underscores by convention, and should say what the value <i>means</i>.</p>""",
        task="Make three variables: heart_rate set to the whole number 72, temp_c set to 37.2, and subject set to the text \"R-07\". Then print heart_rate.",
        starter="# Label your flasks\n",
        solution='heart_rate = 72\ntemp_c = 37.2\nsubject = "R-07"\nprint(heart_rate)\n',
        check="""assert "heart_rate" in dir(), "I can't find a flask labelled heart_rate."
assert heart_rate == 72 and type(heart_rate) is int, "heart_rate should be the whole number 72 (no quotes, no decimal)."
assert "temp_c" in dir() and temp_c == 37.2, "temp_c should be 37.2."
assert "subject" in dir() and subject == "R-07", 'subject should be the text "R-07", in quotes.'
assert "72" in __out__, "Now print(heart_rate) so it shows in the scroll."
""",
        hints=["Each line looks like name = value.", "Text needs quotes, numbers don't."],
    ),
    dict(
        id="runes",
        chapter=1,
        spell="Rune Weaving",
        title="f-strings: mixing words and values",
        mentor="Real reports mix words with numbers. Weave them together with an f-string.",
        lesson="""<p>Put <code>f</code> before the quotes, and anything inside <code>{ }</code> gets filled in:</p>
<pre>mass_g = 312.5
print(f"Mass: {mass_g} g")         # Mass: 312.5 g
print(f"Mass: {mass_g/1000:.2f} kg")  # Mass: 0.31 kg</pre>
<p><code>:.2f</code> means "two decimal places". You'll use this in every figure caption and log message you ever write.</p>""",
        task='Using the variables given, print exactly: Rat R-07 weighs 0.31 kg',
        starter='rat = "R-07"\nmass_g = 312.5\n\n# print the sentence with an f-string\n',
        solution='rat = "R-07"\nmass_g = 312.5\nprint(f"Rat {rat} weighs {mass_g/1000:.2f} kg")\n',
        check='assert "Rat R-07 weighs 0.31 kg" in __out__, "Close! The scroll should read exactly: Rat R-07 weighs 0.31 kg"',
        hints=["Divide grams by 1000 to get kg.", "Use {mass_g/1000:.2f} inside an f-string."],
    ),
    dict(
        id="shelf",
        chapter=1,
        spell="Potion Shelf",
        title="Lists: many values in order",
        mentor="One flask is a variable. A whole shelf of them is a list.",
        lesson="""<p>A <b>list</b> holds values in order, inside square brackets:</p>
<pre>forces = [12.1, 13.4, 11.8]
forces.append(12.9)     # add to the end
print(len(forces))      # 4
print(forces[0])        # 12.1  (counting starts at 0!)
print(forces[-1])       # 12.9  (-1 is the last one)</pre>
<p><code>sum()</code>, <code>min()</code> and <code>max()</code> work on lists too.</p>""",
        task="Add the new reading 14.2 to forces, then make peak equal to the largest value in the list and print it.",
        starter="forces = [12.1, 13.4, 11.8, 12.9]\n\n",
        solution="forces = [12.1, 13.4, 11.8, 12.9]\nforces.append(14.2)\npeak = max(forces)\nprint(peak)\n",
        check="""assert len(forces) == 5 and forces[-1] == 14.2, "forces should end with 14.2. Try forces.append(14.2)."
assert "peak" in dir() and peak == 14.2, "peak should be the biggest value. max() finds it."
assert "14.2" in __out__, "Print peak so it shows in the scroll."
""",
        hints=["forces.append(...) adds an item.", "max(forces) gives the largest."],
    ),
    # ---------------- Chapter 2 ----------------
    dict(
        id="divination",
        chapter=2,
        spell="Divination",
        title="if / elif / else: making decisions",
        mentor="A seer reads the signs and chooses. Your code can too.",
        lesson="""<p><code>if</code> runs a block only when its condition is True. Indent the block with 4 spaces.</p>
<pre>if hr < 60:
    label = "bradycardia"
elif hr > 100:
    label = "tachycardia"
else:
    label = "normal"</pre>
<p>Comparisons: <code>&lt;  &gt;  &lt;=  &gt;=  ==  !=</code>. Note <code>==</code> compares; a single <code>=</code> assigns.</p>""",
        task="Write a function classify(hr) that returns \"low\" below 60, \"high\" above 100, and \"normal\" otherwise. (The def line is written for you.)",
        starter='def classify(hr):\n    # your if / elif / else here\n    pass\n\nprint(classify(72))\n',
        solution='def classify(hr):\n    if hr < 60:\n        return "low"\n    elif hr > 100:\n        return "high"\n    else:\n        return "normal"\n\nprint(classify(72))\n',
        check="""assert classify(45) == "low", "classify(45) should be \\"low\\"."
assert classify(130) == "high", "classify(130) should be \\"high\\"."
assert classify(72) == "normal", "classify(72) should be \\"normal\\"."
assert classify(60) == "normal" and classify(100) == "normal", "Edges matter: 60 and 100 are both normal."
""",
        hints=["Replace pass with if / elif / else.", "Each branch should return a word in quotes."],
    ),
    dict(
        id="ritual",
        chapter=2,
        spell="Ritual of Repetition",
        title="for loops",
        mentor="Why cast the same spell twenty times by hand? A loop chants it for you.",
        lesson="""<p>A <code>for</code> loop runs its block once for each item:</p>
<pre>for f in forces:
    print(f * 9.81)</pre>
<p>Use <code>range(n)</code> to count 0 to n-1, and keep a running total by starting at 0 and adding as you go:</p>
<pre>total = 0
for f in forces:
    total += f</pre>""",
        task="Count how many readings in hr_trace are above 100 and store it in n_high. Then print n_high. Use a loop (no shortcuts yet).",
        starter="hr_trace = [88, 102, 97, 110, 121, 95, 101]\n\nn_high = 0\n",
        solution="hr_trace = [88, 102, 97, 110, 121, 95, 101]\n\nn_high = 0\nfor hr in hr_trace:\n    if hr > 100:\n        n_high += 1\nprint(n_high)\n",
        check="""assert "n_high" in dir() and n_high == 4, "n_high should be 4 (102, 110, 121 and 101)."
assert "4" in __out__, "Print n_high at the end."
""",
        hints=["for hr in hr_trace:", "Inside the loop: if hr > 100: n_high += 1"],
    ),
    dict(
        id="spellcraft",
        chapter=2,
        spell="Spellcrafting",
        title="Writing your own functions",
        mentor="A true mage doesn't just cast spells. They invent them.",
        lesson="""<p><code>def</code> makes a reusable spell. Inputs go in the brackets, and <code>return</code> sends the answer back:</p>
<pre>def to_kg(mass_g):
    return mass_g / 1000

to_kg(312.5)   # 0.3125</pre>
<p>Good functions do one job, have a name that says what that job is, and return a value instead of printing it, so other code can use the result.</p>""",
        task="Write mean(values) that returns the average of a list of numbers. Then print mean([10, 20, 30, 40]).",
        starter="def mean(values):\n    ...\n\n",
        solution="def mean(values):\n    return sum(values) / len(values)\n\nprint(mean([10, 20, 30, 40]))\n",
        check="""assert mean([10, 20, 30, 40]) == 25, "mean([10, 20, 30, 40]) should return 25."
assert abs(mean([1.5, 2.5]) - 2.0) < 1e-9, "Try it on decimals too: mean([1.5, 2.5]) should be 2.0."
assert "25" in __out__, "Print the result so it shows."
""",
        hints=["sum(values) adds them up.", "len(values) counts them. Divide one by the other."],
    ),
    dict(
        id="grimoire",
        chapter=2,
        spell="Grimoire of Names",
        title="Dictionaries: values by name",
        mentor="Your lab notebook doesn't number every fact. It names them. That's a dictionary.",
        lesson="""<p>A <b>dict</b> stores values under keys:</p>
<pre>rat = {"id": "R-07", "sex": "F", "mass_g": 280}
rat["mass_g"]          # 280
rat["group"] = "OVX"   # add a new key</pre>
<p>A list of dicts is how most real data looks before it becomes a table: one dict per subject.</p>""",
        task="From cohort, compute the mean mass of the female (\"F\") rats and store it in mean_f. Print it.",
        starter='cohort = [\n    {"id": "R-01", "sex": "F", "mass_g": 270},\n    {"id": "R-02", "sex": "M", "mass_g": 410},\n    {"id": "R-03", "sex": "F", "mass_g": 290},\n    {"id": "R-04", "sex": "M", "mass_g": 395},\n    {"id": "R-05", "sex": "F", "mass_g": 310},\n]\n\n',
        solution='cohort = [\n    {"id": "R-01", "sex": "F", "mass_g": 270},\n    {"id": "R-02", "sex": "M", "mass_g": 410},\n    {"id": "R-03", "sex": "F", "mass_g": 290},\n    {"id": "R-04", "sex": "M", "mass_g": 395},\n    {"id": "R-05", "sex": "F", "mass_g": 310},\n]\n\nfemale = [r["mass_g"] for r in cohort if r["sex"] == "F"]\nmean_f = sum(female) / len(female)\nprint(mean_f)\n',
        check="""assert "mean_f" in dir() and abs(mean_f - 290) < 1e-9, "mean_f should be 290: the average of 270, 290 and 310."
assert "290" in __out__, "Print mean_f."
""",
        hints=["Loop over cohort and check r[\"sex\"] == \"F\".", "Collect the masses in a list, then sum / len."],
    ),
    # ---------------- Chapter 3 ----------------
    dict(
        id="countercurse",
        chapter=3,
        spell="Counter-curse",
        title="Errors and try / except",
        mentor="Real data is cursed: blanks, typos, \"N/A\". A good mage expects curses.",
        lesson="""<p>When Python can't do something it <b>raises</b> an error and stops. <code>try</code> / <code>except</code> catches a specific error so your code can carry on:</p>
<pre>try:
    x = float("N/A")
except ValueError:
    x = None</pre>
<p>Catch the specific error you expect (<code>ValueError</code>, <code>KeyError</code>…), never a bare <code>except:</code>, or you'll hide real bugs.</p>""",
        task="Write to_float(text) that returns the number for text like \"12.5\" and returns None when it can't be read. Then clean raw into clean (a list with the bad entries left out) and print clean.",
        starter='raw = ["12.5", "13.1", "N/A", "", "12.9", "err"]\n\ndef to_float(text):\n    ...\n\n',
        solution='raw = ["12.5", "13.1", "N/A", "", "12.9", "err"]\n\ndef to_float(text):\n    try:\n        return float(text)\n    except ValueError:\n        return None\n\nclean = [v for v in (to_float(t) for t in raw) if v is not None]\nprint(clean)\n',
        check="""assert to_float("3.5") == 3.5, "to_float(\\"3.5\\") should give 3.5."
assert to_float("N/A") is None and to_float("") is None, "Unreadable text should give None."
assert "clean" in dir() and clean == [12.5, 13.1, 12.9], "clean should be [12.5, 13.1, 12.9]."
""",
        hints=["Inside to_float: try: return float(text)", "except ValueError: return None"],
    ),
    dict(
        id="appraisal",
        chapter=3,
        spell="Eye of Appraisal",
        title="Reading and fixing someone else's code",
        mentor="Half of a mage's work is reading other mages' spells and spotting the flaw. This one is cursed. Find it.",
        lesson="""<p>When you review code, ask three questions:</p>
<ul><li><b>What should it do?</b> Write one example by hand first.</li>
<li><b>What does it actually do?</b> Run it on that example and print the pieces.</li>
<li><b>Where do they differ?</b> Check the edges: first item, last item, empty list.</li></ul>
<p>Off-by-one errors in <code>range()</code> are the most common curse in all of science code.</p>""",
        task="This moving_average is meant to average every window of 3 readings. On 5 readings it should give 3 values, but it's missing the last one. Fix the bug (one small change).",
        starter="def moving_average(x, w=3):\n    out = []\n    for i in range(len(x) - w):\n        out.append(sum(x[i:i + w]) / w)\n    return out\n\nprint(moving_average([1, 2, 3, 4, 5]))  # should be [2.0, 3.0, 4.0]\n",
        solution="def moving_average(x, w=3):\n    out = []\n    for i in range(len(x) - w + 1):\n        out.append(sum(x[i:i + w]) / w)\n    return out\n\nprint(moving_average([1, 2, 3, 4, 5]))  # should be [2.0, 3.0, 4.0]\n",
        check="""assert moving_average([1, 2, 3, 4, 5]) == [2.0, 3.0, 4.0], "Still cursed: it should return [2.0, 3.0, 4.0]."
assert moving_average([2, 4, 6], 3) == [4.0], "A list exactly one window long should give one value."
assert moving_average([1, 2, 3, 4], 2) == [1.5, 2.5, 3.5], "Check it works for other window sizes too."
""",
        hints=["How many windows of 3 fit in 5 readings? Count by hand.", "Look at the range() line."],
    ),
    dict(
        id="numpy",
        chapter=3,
        spell="NumPy Arcana",
        title="NumPy: fast maths on whole arrays",
        mentor="The scholars of the lab don't loop by hand. They summon NumPy, the arcane library behind nearly all scientific Python.",
        lesson="""<p>A NumPy <b>array</b> lets you do maths on every value at once:</p>
<pre>import numpy as np
f = np.array([12.1, 13.4, 11.8])
f * 9.81          # every value times 9.81
f.mean(), f.std() # summary statistics
f[f > 12]         # only the values above 12</pre>
<p>This is the foundation under pandas, SciPy and scikit-learn, the libraries in nearly every biomedical engineering job posting.</p>""",
        task="force is a muscle force trace in newtons. Store its mean in f_mean, its peak in f_peak, and the number of samples above 50 N in n_active. Use NumPy, no loops.",
        starter="import numpy as np\n\nforce = np.array([2.1, 3.0, 18.4, 47.9, 63.2, 71.5, 68.0, 52.3, 30.1, 4.2])\n\n",
        solution="import numpy as np\n\nforce = np.array([2.1, 3.0, 18.4, 47.9, 63.2, 71.5, 68.0, 52.3, 30.1, 4.2])\n\nf_mean = force.mean()\nf_peak = force.max()\nn_active = int((force > 50).sum())\nprint(f_mean, f_peak, n_active)\n",
        check="""import numpy as _np
assert "f_mean" in dir() and abs(f_mean - 36.07) < 0.01, "f_mean should be about 36.07. Try force.mean()."
assert "f_peak" in dir() and abs(f_peak - 71.5) < 1e-9, "f_peak should be 71.5. Try force.max()."
assert "n_active" in dir() and int(n_active) == 4, "n_active should be 4. (force > 50) gives True/False; .sum() counts the Trues."
""",
        hints=["force.mean() and force.max()", "(force > 50).sum() counts how many are True."],
        packages=["numpy"],
    ),
    # ---------------- Chapter 4 ----------------
    dict(
        id="vigil",
        chapter=4,
        spell="Vigil",
        title="while loops and break",
        mentor="Some spells don't know in advance how long they'll run. A vigil keeps watch until something happens.",
        lesson="""<p>A <code>for</code> loop runs once per item. A <code>while</code> loop runs <b>as long as a condition is True</b>:</p>
<pre>t = 0
while t < 10:
    t += 2</pre>
<p><code>break</code> leaves a loop early, the moment you've found what you were watching for. This is how you find, for example, the first sample where a muscle switches on.</p>""",
        task="force is a recording in newtons, one sample per ms. Use a loop to find the index of the FIRST sample above 20 N (the onset) and store it in onset. Print it.",
        starter="force = [1.2, 1.5, 1.1, 4.8, 12.6, 25.3, 40.1, 38.7, 22.0, 3.1]\n\n",
        solution="force = [1.2, 1.5, 1.1, 4.8, 12.6, 25.3, 40.1, 38.7, 22.0, 3.1]\n\ni = 0\nwhile i < len(force):\n    if force[i] > 20:\n        break\n    i += 1\nonset = i\nprint(onset)\n",
        check="""assert "onset" in dir() and onset == 5, "onset should be 5: force[5] = 25.3 is the first value above 20."
assert "5" in __out__, "Print onset too."
""",
        hints=["Start a counter at 0 and add 1 each pass.", "Inside the loop: if force[i] > 20: break"],
    ),
    dict(
        id="scrollreader",
        chapter=4,
        spell="Scroll Reader",
        title="Reading a CSV file",
        mentor="Every experiment ends up as a spreadsheet. The Scroll Reader turns rows of text into data you can cast on.",
        lesson="""<p>Python's built-in <code>csv</code> module reads comma-separated files. <code>csv.DictReader</code> gives you each row as a dictionary keyed by the header:</p>
<pre>import csv, io
text = "id,mass_g\\nR-01,270\\nR-02,410\\n"
for row in csv.DictReader(io.StringIO(text)):
    print(row["id"], float(row["mass_g"]))</pre>
<p>Every value arrives as <b>text</b>, so convert numbers with <code>float()</code> or <code>int()</code>. (With a real file you'd use <code>open("data.csv")</code> instead of <code>io.StringIO</code>.)</p>""",
        task="Read DATA into a list called rats, one dictionary per row, with mass_g converted to a float. Then print how many rats there are.",
        starter='import csv, io\n\nDATA = """id,sex,mass_g\nR-01,F,270\nR-02,M,410\nR-03,F,292.5\nR-04,M,398\n"""\n\n',
        solution='import csv, io\n\nDATA = """id,sex,mass_g\nR-01,F,270\nR-02,M,410\nR-03,F,292.5\nR-04,M,398\n"""\n\nrats = []\nfor row in csv.DictReader(io.StringIO(DATA)):\n    row["mass_g"] = float(row["mass_g"])\n    rats.append(row)\nprint(len(rats))\n',
        check="""assert "rats" in dir() and isinstance(rats, list) and len(rats) == 4, "rats should be a list of 4 rows."
assert rats[2]["id"] == "R-03" and rats[2]["sex"] == "F", "Each row should keep its id and sex."
assert all(isinstance(r["mass_g"], float) for r in rats), "Convert mass_g with float() so you can do maths on it."
assert "4" in __out__, "Print how many rats there are."
""",
        hints=["for row in csv.DictReader(io.StringIO(DATA)):", 'Inside the loop: row["mass_g"] = float(row["mass_g"]), then rats.append(row)'],
    ),
    dict(
        id="ordering",
        chapter=4,
        spell="Ordering Charm",
        title="sorted() with a key",
        mentor="A list is only useful in the right order. The Ordering Charm sorts anything, by any measure you name.",
        lesson="""<p><code>sorted(items)</code> returns a new sorted list. To sort dictionaries, tell it <b>what to sort by</b> with <code>key=</code>, usually a tiny one-line function called a <code>lambda</code>:</p>
<pre>sorted(rats, key=lambda r: r["mass_g"])                # lightest first
sorted(rats, key=lambda r: r["mass_g"], reverse=True)  # heaviest first</pre>
<p><code>lambda r: r["mass_g"]</code> means: given a row r, use its mass.</p>""",
        task="Make heaviest, the rats sorted from heaviest to lightest, then print the id of the heaviest rat.",
        starter='rats = [\n    {"id": "R-01", "mass_g": 270.0},\n    {"id": "R-02", "mass_g": 410.0},\n    {"id": "R-03", "mass_g": 292.5},\n    {"id": "R-04", "mass_g": 398.0},\n]\n\n',
        solution='rats = [\n    {"id": "R-01", "mass_g": 270.0},\n    {"id": "R-02", "mass_g": 410.0},\n    {"id": "R-03", "mass_g": 292.5},\n    {"id": "R-04", "mass_g": 398.0},\n]\n\nheaviest = sorted(rats, key=lambda r: r["mass_g"], reverse=True)\nprint(heaviest[0]["id"])\n',
        check="""assert "heaviest" in dir() and [r["id"] for r in heaviest] == ["R-02", "R-04", "R-03", "R-01"], "heaviest should run R-02, R-04, R-03, R-01."
assert "R-02" in __out__, "Print the id of the heaviest rat."
""",
        hints=['sorted(rats, key=lambda r: r["mass_g"], ...)', "Add reverse=True for heaviest first."],
    ),
    dict(
        id="sortingritual",
        chapter=4,
        spell="Sorting Ritual",
        title="Grouping data and comparing groups",
        mentor="This is the question your whole thesis asks: do the groups differ? The ritual splits the data, then compares.",
        lesson="""<p>To compare groups, build a dictionary of lists, one list per group:</p>
<pre>groups = {}
for r in rats:
    groups.setdefault(r["sex"], []).append(r["mass_g"])
# groups == {"F": [...], "M": [...]}</pre>
<p><code>setdefault(key, [])</code> gives you the list for that key, making an empty one the first time. Then summarise each group.</p>""",
        task="Group the rats by sex and store each group's mean mass in a dictionary called means, like {\"F\": ..., \"M\": ...}. Print means.",
        starter='rats = [\n    {"id": "R-01", "sex": "F", "mass_g": 270.0},\n    {"id": "R-02", "sex": "M", "mass_g": 410.0},\n    {"id": "R-03", "sex": "F", "mass_g": 290.0},\n    {"id": "R-04", "sex": "M", "mass_g": 390.0},\n    {"id": "R-05", "sex": "F", "mass_g": 310.0},\n]\n\n',
        solution='rats = [\n    {"id": "R-01", "sex": "F", "mass_g": 270.0},\n    {"id": "R-02", "sex": "M", "mass_g": 410.0},\n    {"id": "R-03", "sex": "F", "mass_g": 290.0},\n    {"id": "R-04", "sex": "M", "mass_g": 390.0},\n    {"id": "R-05", "sex": "F", "mass_g": 310.0},\n]\n\ngroups = {}\nfor r in rats:\n    groups.setdefault(r["sex"], []).append(r["mass_g"])\nmeans = {sex: sum(v) / len(v) for sex, v in groups.items()}\nprint(means)\n',
        check="""assert "means" in dir() and isinstance(means, dict), "Store the result in a dictionary called means."
assert set(means) == {"F", "M"}, "means should have one key per sex: F and M."
assert abs(means["F"] - 290.0) < 1e-9 and abs(means["M"] - 400.0) < 1e-9, "Expected F = 290.0 and M = 400.0."
""",
        hints=['groups.setdefault(r["sex"], []).append(r["mass_g"])', "Then means[sex] = sum(values) / len(values) for each group."],
    ),
    dict(
        id="familiar",
        chapter=4,
        spell="Summon Familiar",
        title="Classes: your own kind of object",
        mentor="A familiar carries its own data and knows its own tricks. In Python, that's a class.",
        lesson="""<p>A <b>class</b> bundles data with the functions that use it (called <b>methods</b>):</p>
<pre>class Rat:
    def __init__(self, rat_id, mass_g):
        self.rat_id = rat_id
        self.mass_g = mass_g

    def mass_kg(self):
        return self.mass_g / 1000

r = Rat("R-07", 280)
r.mass_kg()   # 0.28</pre>
<p><code>__init__</code> runs when you create one, and <code>self</code> is the object itself.</p>""",
        task="Write a class Muscle with name and peak_force_n, and a method specific_tension(csa_cm2) that returns peak force divided by cross-sectional area. Make soleus = Muscle(\"soleus\", 2.4) and print soleus.specific_tension(0.08).",
        starter="# class Muscle:\n#     ...\n\n",
        solution='class Muscle:\n    def __init__(self, name, peak_force_n):\n        self.name = name\n        self.peak_force_n = peak_force_n\n\n    def specific_tension(self, csa_cm2):\n        return self.peak_force_n / csa_cm2\n\nsoleus = Muscle("soleus", 2.4)\nprint(soleus.specific_tension(0.08))\n',
        check="""assert "Muscle" in dir(), "Define a class called Muscle."
_m = Muscle("edl", 3.0)
assert _m.name == "edl" and _m.peak_force_n == 3.0, "Store name and peak_force_n on self in __init__."
assert abs(_m.specific_tension(0.1) - 30.0) < 1e-9, "specific_tension(csa) should return peak_force_n / csa."
assert "soleus" in dir() and abs(soleus.specific_tension(0.08) - 30.0) < 1e-9, "Make soleus = Muscle(\\"soleus\\", 2.4)."
assert "30" in __out__, "Print soleus.specific_tension(0.08)."
""",
        hints=["def __init__(self, name, peak_force_n): then self.name = name ...", "def specific_tension(self, csa_cm2): return self.peak_force_n / csa_cm2"],
    ),
    # ---------------- Chapter 5 ----------------
    dict(
        id="ledger",
        chapter=5,
        spell="Living Ledger",
        title="pandas: a table that does the work",
        mentor="You've read scrolls line by line. A Living Ledger opens the whole scroll at once and already knows which columns are numbers.",
        lesson="""<p>In Scroll Reader you looped over rows and converted each number yourself. <b>pandas</b> does both in one line and hands you a <b>DataFrame</b>, a table with named columns:</p>
<pre>import io
import pandas as pd

text = "id,mass_g\\nR-01,270\\nR-02,410\\n"
df = pd.read_csv(io.StringIO(text))

len(df)               # 2, the number of rows
df["mass_g"]          # one column, called a Series
df["mass_g"].max()    # 410
df.dtypes             # what type each column became</pre>
<p>Look at <code>df.head()</code> and <code>df.dtypes</code> every time you load a file. A number column that shows up as text means something odd is hiding in it. (With a real file it's <code>pd.read_csv("rats.csv")</code>.)</p>
<p>All the rats in this chapter are made up.</p>""",
        task="Load DATA into a DataFrame called df. Store the number of rats in n_rats and the mean soleus mass in mean_mg. Then print df.dtypes and see which columns pandas read as numbers.",
        starter='import io\nimport pandas as pd\n\nDATA = """id,sex,group,body_g,soleus_mg\nR-01,F,control,268,131.0\nR-02,F,treated,274,118.5\nR-03,F,control,281,137.2\nR-04,M,control,402,178.4\nR-05,M,treated,395,169.9\nR-06,M,treated,411,174.1\n"""\n\n',
        solution='import io\nimport pandas as pd\n\nDATA = """id,sex,group,body_g,soleus_mg\nR-01,F,control,268,131.0\nR-02,F,treated,274,118.5\nR-03,F,control,281,137.2\nR-04,M,control,402,178.4\nR-05,M,treated,395,169.9\nR-06,M,treated,411,174.1\n"""\n\ndf = pd.read_csv(io.StringIO(DATA))\nn_rats = len(df)\nmean_mg = df["soleus_mg"].mean()\nprint(n_rats, mean_mg)\nprint(df.dtypes)\n',
        check="""import pandas as _pd
assert "df" in dir() and isinstance(df, _pd.DataFrame), "Make a DataFrame called df with pd.read_csv."
assert "soleus_mg" in df.columns, "df should have the columns from DATA's first line, like soleus_mg."
assert "n_rats" in dir() and not isinstance(n_rats, (_pd.Series, _pd.DataFrame)) and n_rats == 6, "n_rats should be 6. How do you count the items in a list? The same function counts rows."
assert "mean_mg" in dir(), "Now store the mean of the soleus_mg column in mean_mg."
assert not isinstance(mean_mg, (_pd.Series, _pd.DataFrame)), "mean_mg should be one number. Pick the soleus_mg column first, then take its mean."
assert abs(mean_mg - 151.5167) < 0.01, "mean_mg should be about 151.52. Did you pick the soleus_mg column?"
assert "float64" in __out__, "Print df.dtypes so you can see each column's type."
""",
        hints=["DATA is text, not a file. How did Scroll Reader make text act like a file?", "pd.read_csv takes that wrapped text and gives back the table.", "Pick a column with its name in square brackets, then call a method on it, the way you did with a NumPy array."],
        packages=["pandas"],
    ),
    dict(
        id="sieve",
        chapter=5,
        spell="Sieve of Selection",
        title="Filtering rows with conditions",
        mentor="Most questions are about some of the rats, not all of them. Pour the ledger through a sieve.",
        lesson="""<p>Remember <code>f[f > 12]</code> from NumPy Arcana? A DataFrame filters the same way. A comparison gives one True or False per row, and the square brackets keep the True rows:</p>
<pre>df["body_g"] > 300        # False, False, True, ...
big = df[df["body_g"] > 300]</pre>
<p>To combine conditions, use <code>&amp;</code> for "and" and <code>|</code> for "or", with <b>brackets around each condition</b>:</p>
<pre>df[(df["sex"] == "M") &amp; (df["body_g"] > 400)]</pre>
<p>The plain words <code>and</code> and <code>or</code> raise an error here, because they want a single True or False and you're giving them a whole column of answers.</p>""",
        task='Make tf, a DataFrame holding only the treated females. Then store their mean soleus mass in tf_mean and print it.',
        starter='import io\nimport pandas as pd\n\nDATA = """id,sex,group,body_g,soleus_mg\nR-01,F,control,268,131.0\nR-02,F,treated,274,118.5\nR-03,M,treated,395,169.9\nR-04,M,control,402,178.4\nR-05,F,treated,259,114.3\nR-06,F,control,281,137.2\nR-07,F,treated,277,121.6\nR-08,M,treated,411,174.1\n"""\ndf = pd.read_csv(io.StringIO(DATA))\n\n',
        solution='import io\nimport pandas as pd\n\nDATA = """id,sex,group,body_g,soleus_mg\nR-01,F,control,268,131.0\nR-02,F,treated,274,118.5\nR-03,M,treated,395,169.9\nR-04,M,control,402,178.4\nR-05,F,treated,259,114.3\nR-06,F,control,281,137.2\nR-07,F,treated,277,121.6\nR-08,M,treated,411,174.1\n"""\ndf = pd.read_csv(io.StringIO(DATA))\n\ntf = df[(df["sex"] == "F") & (df["group"] == "treated")]\ntf_mean = tf["soleus_mg"].mean()\nprint(tf_mean)\n',
        check="""import pandas as _pd
assert "tf" in dir() and isinstance(tf, _pd.DataFrame), "Make tf by filtering df. It should still be a table."
assert "id" in tf.columns, "Keep all the columns in tf, just fewer rows."
assert len(tf) > 0, "tf is empty. Check the spelling and capitals: the values are F and treated."
assert (tf["sex"] == "F").all(), "Some males slipped through the sieve."
assert (tf["group"] == "treated").all(), "Some control rats slipped through the sieve."
assert sorted(tf["id"]) == ["R-02", "R-05", "R-07"], "tf should hold R-02, R-05 and R-07."
assert "tf_mean" in dir() and not isinstance(tf_mean, (_pd.Series, _pd.DataFrame)), "Store the mean of tf's soleus_mg column in tf_mean, as one number."
assert abs(tf_mean - 118.1333) < 0.01, "tf_mean should be about 118.13. Take it from tf, not from df."
assert "118.1" in __out__, "Print tf_mean."
""",
        hints=["You need two conditions, and both must be true for a row to stay.", "Write each condition alone first and print it. Do the Trues land on the right rats?", "The shape is df[(condition 1) & (condition 2)]. Text is compared with == and quotes."],
        packages=["pandas"],
    ),
    dict(
        id="transmute",
        chapter=5,
        spell="Transmutation",
        title="Making new columns",
        mentor="Lead into gold is a myth. Mass and fibre length into cross-sectional area is Tuesday.",
        lesson="""<p>Maths on a column happens to every row at once, and assigning to a new name adds a column:</p>
<pre>df["body_kg"] = df["body_g"] / 1000
df["ratio"] = df["soleus_mg"] / df["body_g"]</pre>
<p>Now a real one. A muscle's strength follows its <b>physiological cross-sectional area</b> (PCSA), which you can't measure with a ruler, so you calculate it:</p>
<pre>PCSA (cm²) = mass (g) / (density × fibre length (cm))</pre>
<p>Muscle density is 1.056 g/cm³. The full formula also multiplies by the cosine of the fibre angle, but soleus fibres sit at about 4 degrees, so that changes the answer by well under 1% and we'll leave it out. Peak force divided by PCSA is the <b>specific tension</b>.</p>
<p>Check your units before you trust a formula. A published value helps: rat soleus PCSA is about 0.07 cm² (Eng and colleagues, 2008).</p>""",
        task="Add two columns to df: pcsa_cm2 (from the formula, watch the units of soleus_mg) and tension (force_n divided by pcsa_cm2). Then print df.round(3).",
        starter='import io\nimport pandas as pd\n\nDATA = """id,soleus_mg,fibre_cm,force_n\nR-01,131.0,1.95,1.42\nR-02,118.5,1.90,1.18\nR-03,178.4,2.10,1.86\nR-04,169.9,2.05,1.71\n"""\ndf = pd.read_csv(io.StringIO(DATA))\ndensity = 1.056  # g per cubic cm\n\n',
        solution='import io\nimport pandas as pd\n\nDATA = """id,soleus_mg,fibre_cm,force_n\nR-01,131.0,1.95,1.42\nR-02,118.5,1.90,1.18\nR-03,178.4,2.10,1.86\nR-04,169.9,2.05,1.71\n"""\ndf = pd.read_csv(io.StringIO(DATA))\ndensity = 1.056  # g per cubic cm\n\nmass_g = df["soleus_mg"] / 1000\ndf["pcsa_cm2"] = mass_g / (density * df["fibre_cm"])\ndf["tension"] = df["force_n"] / df["pcsa_cm2"]\nprint(df.round(3))\n',
        check="""assert "pcsa_cm2" in df.columns, "Add a column to df called pcsa_cm2."
_want = [0.131 / (1.056 * 1.95), 0.1185 / (1.056 * 1.90), 0.1784 / (1.056 * 2.10), 0.1699 / (1.056 * 2.05)]
_got = [float(v) for v in df["pcsa_cm2"]]
assert not all(abs(g / w - 1000) < 1 for g, w in zip(_got, _want)), "Your PCSA is about 60 cm², bigger than the rat's leg. soleus_mg is in milligrams and the formula wants grams."
assert abs(_got[0] - 0.131 / 1.056 * 1.95) > 1e-6, "Dividing by density and then multiplying by length isn't the formula. Put brackets around density * length."
assert all(abs(g - w) < 6e-4 for g, w in zip(_got, _want)), "pcsa_cm2 should start at about 0.064 for R-01. Check it against the formula, one rat by hand."
assert "tension" in df.columns, "PCSA is right. Now add the tension column."
assert all(abs(float(t) - f / w) < 0.3 for t, f, w in zip(df["tension"], [1.42, 1.18, 1.86, 1.71], _want)), "tension should be about 22.3 for R-01: force_n divided by pcsa_cm2."
assert "tension" in __out__, "Print df.round(3) so you can see your new columns."
""",
        hints=["Turn milligrams into grams first. How many mg in a gram?", "Everything under the line in the formula needs its own brackets in Python.", "Use your new pcsa_cm2 column to make the next one, the same way ratio was made in the example."],
        packages=["pandas"],
    ),
    dict(
        id="phantoms",
        chapter=5,
        spell="Banish Phantoms",
        title="Missing and broken values",
        mentor="Empty cells are phantoms. Ignore them and they haunt your averages. Count them first, then decide.",
        lesson="""<p>pandas marks an empty cell as <code>NaN</code> ("not a number"), and it skips NaN when it takes a mean. But one stray word in a column turns the <b>whole column into text</b>. <code>pd.to_numeric</code> fixes that, like your <code>to_float</code> from Counter-curse but for every row:</p>
<pre>s = pd.Series(["2.5", "oops", "3.5"])
s = pd.to_numeric(s, errors="coerce")   # 2.5, NaN, 3.5
s.isna().sum()                          # 1 missing</pre>
<p><code>"coerce"</code> turns anything unreadable into NaN without telling you, so always count what you lost.</p>
<p>To drop rows, say which column matters:</p>
<pre>df.dropna(subset=["mass_g"])   # only drops rows missing mass_g
df.dropna()                    # drops rows missing ANYTHING</pre>
<p>Don't fill a gap with 0. A zero says the muscle made no force. A gap says you don't know.</p>""",
        task="Turn force_n into real numbers. Store how many are missing in n_missing. Make clean, which drops only the rats with no force_n. Print n_missing and the mean force in clean.",
        starter='import io\nimport pandas as pd\n\nDATA = """id,body_g,force_n\nR-01,268,1.42\nR-02,274,\nR-03,281,1.51\nR-04,402,slipped\nR-05,,1.71\nR-06,411,1.88\nR-07,259,N/A\nR-08,277,1.39\n"""\ndf = pd.read_csv(io.StringIO(DATA))\nprint(df)\n\n',
        solution='import io\nimport pandas as pd\n\nDATA = """id,body_g,force_n\nR-01,268,1.42\nR-02,274,\nR-03,281,1.51\nR-04,402,slipped\nR-05,,1.71\nR-06,411,1.88\nR-07,259,N/A\nR-08,277,1.39\n"""\ndf = pd.read_csv(io.StringIO(DATA))\nprint(df)\n\ndf["force_n"] = pd.to_numeric(df["force_n"], errors="coerce")\nn_missing = df["force_n"].isna().sum()\nclean = df.dropna(subset=["force_n"])\nprint(n_missing, clean["force_n"].mean())\n',
        check="""import pandas as _pd
assert _pd.api.types.is_numeric_dtype(df["force_n"]), "df's force_n is still text because of the word slipped. Convert it and store it back in df."
assert not (df["force_n"] == 0).any(), "A zero means the muscle made no force. Leave the gaps as NaN."
assert "n_missing" in dir(), "Count the missing forces and store the number in n_missing."
assert not isinstance(n_missing, (_pd.Series, _pd.DataFrame)), "n_missing should be one number: count the gaps in the force_n column only."
assert int(n_missing) == 3, "n_missing should be 3: R-02, R-04 and R-07. Convert the column before you count."
assert "clean" in dir() and isinstance(clean, _pd.DataFrame), "Now make clean, a table without the rats that have no force."
assert not clean["force_n"].isna().any(), "clean still has rows with no force_n."
assert "R-05" in list(clean["id"]), "You lost R-05. It's missing a body mass, but its force is fine. Tell dropna which column matters."
assert sorted(clean["id"]) == ["R-01", "R-03", "R-05", "R-06", "R-08"], "clean should keep R-01, R-03, R-05, R-06 and R-08."
assert "1.58" in __out__, "Print n_missing and the mean of clean's force_n (about 1.58)."
""",
        hints=["Three steps, in order: convert, count, drop.", "Converting gives you a new column. Assign it back to df[\"force_n\"] or nothing changes.", "isna() gives True or False per row, and .sum() counts the Trues, like it did in NumPy Arcana."],
        packages=["pandas"],
    ),
    dict(
        id="gathering",
        chapter=5,
        spell="Gathering Charm",
        title="groupby: compare groups in one line",
        mentor="You did the Sorting Ritual by hand, so you know what happens inside this charm. Now you've earned the short version.",
        lesson="""<p><code>groupby</code> splits the rows, runs a summary on each group and puts the answers in a table:</p>
<pre>df.groupby("sex")["mass_g"].mean()</pre>
<p>Pass a list to split by two things, and use <code>agg</code> to ask for several summaries:</p>
<pre>df.groupby(["sex", "diet"])["mass_g"].agg(["count", "mean", "std"])</pre>
<p>The result is a DataFrame, so you can add columns to it like any other.</p>
<p><b>A trap:</b> pandas and NumPy disagree on standard deviation. pandas divides by n&nbsp;-&nbsp;1, which is what you want for a sample of animals. <code>np.std</code> divides by n unless you add <code>ddof=1</code>. With 3 rats per group, that makes <code>np.std</code> come out 18% smaller.</p>""",
        task="Make summary: group df by sex and group (in that order), with the count, mean and std of tension. Then add a column called sem, the standard error: std divided by the square root of count. Print summary.round(2).",
        starter='import io\nimport pandas as pd\n\nDATA = """id,sex,group,tension\nR-01,F,control,22.3\nR-02,F,control,23.1\nR-03,F,control,21.8\nR-04,F,treated,19.9\nR-05,F,treated,18.7\nR-06,F,treated,20.4\nR-07,F,treated,19.2\nR-08,M,control,23.4\nR-09,M,control,22.6\nR-10,M,control,24.1\nR-11,M,treated,22.0\nR-12,M,treated,21.1\nR-13,M,treated,22.9\n"""\ndf = pd.read_csv(io.StringIO(DATA))\n\n',
        solution='import io\nimport pandas as pd\n\nDATA = """id,sex,group,tension\nR-01,F,control,22.3\nR-02,F,control,23.1\nR-03,F,control,21.8\nR-04,F,treated,19.9\nR-05,F,treated,18.7\nR-06,F,treated,20.4\nR-07,F,treated,19.2\nR-08,M,control,23.4\nR-09,M,control,22.6\nR-10,M,control,24.1\nR-11,M,treated,22.0\nR-12,M,treated,21.1\nR-13,M,treated,22.9\n"""\ndf = pd.read_csv(io.StringIO(DATA))\n\nsummary = df.groupby(["sex", "group"])["tension"].agg(["count", "mean", "std"])\nsummary["sem"] = summary["std"] / summary["count"] ** 0.5\nprint(summary.round(2))\n',
        check="""import pandas as _pd
assert "summary" in dir() and isinstance(summary, _pd.DataFrame), "summary should be a table. Ask for all three summaries at once with agg."
_s = summary.reset_index()
assert "sex" in _s.columns and "group" in _s.columns, "Split by both sex and group. groupby takes a list of column names."
assert len(_s) == 4, "summary should have 4 rows, one for each mix of sex and group."
assert all(c in _s.columns for c in ["count", "mean", "std"]), "summary needs columns named count, mean and std. Pick the tension column with single square brackets before agg."
_s = _s.set_index(["sex", "group"])
assert [int(_s.loc[k, "count"]) for k in [("F", "control"), ("F", "treated"), ("M", "control"), ("M", "treated")]] == [3, 4, 3, 3], "The counts should be 3, 4, 3 and 3."
assert abs(_s.loc[("F", "treated"), "mean"] - 19.55) < 0.01, "Treated females should average 19.55."
assert abs(_s.loc[("F", "treated"), "std"] - 0.7506) < 0.001, "Treated females should have a std of about 0.75, the n - 1 version."
assert "sem" in _s.columns, "The groups are right. Now add the sem column to summary."
assert abs(_s.loc[("F", "treated"), "sem"] - 0.3753) < 0.001 and abs(_s.loc[("F", "control"), "sem"] - 0.3786) < 0.001, "For treated females sem should be about 0.375: std divided by the square root of 4."
assert "sem" in __out__, "Print summary.round(2)."
""",
        hints=["Start with one split and one summary, print it, then build up.", "groupby gets a list of two names, then you pick the tension column, then agg gets a list of three summaries.", "A square root is ** 0.5. summary has count and std columns you can use to make sem."],
        packages=["pandas"],
    ),
    dict(
        id="echoes",
        chapter=5,
        spell="Silence the Echoes",
        title="One rat, one vote: repeated trials",
        mentor="Shout once in a cave and you hear it five times. That's one shout. Some papers would call it n = 5.",
        lesson="""<p>If you test one rat five times, you have five numbers and <b>one rat</b>. Trials from the same animal resemble each other, so counting them as separate animals makes n look bigger and your error bars look smaller than they really are. It's called <b>pseudoreplication</b>, and reviewers look for it.</p>
<p>The simplest fix is to average each rat first, then compare rats:</p>
<pre>per_day = steps.groupby(["person", "team"])["steps"].mean().reset_index()</pre>
<p>Grouping by both keeps the team label next to each person. <code>reset_index()</code> turns the group labels back into normal columns, so you can group again.</p>
<p>(There are models that use every trial and still count the animals properly, called mixed models. Averaging is where to start.)</p>""",
        task="Make per_rat, a DataFrame with one row per rat and the columns id, sex and force_n (that rat's mean). Then make by_sex, the mean force for each sex, calculated from per_rat. Print len(per_rat), your real n, and by_sex.",
        starter='import io\nimport pandas as pd\n\nDATA = """id,sex,trial,force_n\nR-01,F,1,1.40\nR-01,F,2,1.44\nR-01,F,3,1.42\nR-02,F,1,1.20\nR-02,F,2,1.24\nR-03,F,1,1.60\nR-03,F,2,1.62\nR-03,F,3,1.58\nR-03,F,4,1.61\nR-03,F,5,1.59\nR-04,M,1,1.80\nR-04,M,2,1.84\nR-05,M,1,2.00\nR-05,M,2,2.02\nR-05,M,3,1.98\nR-05,M,4,2.04\nR-06,M,1,1.90\nR-06,M,2,1.88\nR-06,M,3,1.92\n"""\ntrials = pd.read_csv(io.StringIO(DATA))\n\n# The tempting way, for comparison:\nprint(len(trials), "rows")\nprint(trials.groupby("sex")["force_n"].mean())\n\n',
        solution='import io\nimport pandas as pd\n\nDATA = """id,sex,trial,force_n\nR-01,F,1,1.40\nR-01,F,2,1.44\nR-01,F,3,1.42\nR-02,F,1,1.20\nR-02,F,2,1.24\nR-03,F,1,1.60\nR-03,F,2,1.62\nR-03,F,3,1.58\nR-03,F,4,1.61\nR-03,F,5,1.59\nR-04,M,1,1.80\nR-04,M,2,1.84\nR-05,M,1,2.00\nR-05,M,2,2.02\nR-05,M,3,1.98\nR-05,M,4,2.04\nR-06,M,1,1.90\nR-06,M,2,1.88\nR-06,M,3,1.92\n"""\ntrials = pd.read_csv(io.StringIO(DATA))\n\n# The tempting way, for comparison:\nprint(len(trials), "rows")\nprint(trials.groupby("sex")["force_n"].mean())\n\nper_rat = trials.groupby(["id", "sex"])["force_n"].mean().reset_index()\nby_sex = per_rat.groupby("sex")["force_n"].mean()\nprint(len(per_rat))\nprint(by_sex)\n',
        check="""import pandas as _pd
assert "per_rat" in dir(), "Start with per_rat: average each rat's trials."
assert isinstance(per_rat, _pd.DataFrame), "per_rat should be a normal table. reset_index() turns the group labels back into columns."
assert len(per_rat) == 6, "per_rat should have 6 rows, one per rat."
assert all(c in per_rat.columns for c in ["id", "sex", "force_n"]), "per_rat needs id, sex and force_n as normal columns. Group by both id and sex, then reset_index()."
_p = per_rat.set_index("id")["force_n"]
assert abs(_p["R-01"] - 1.42) < 1e-6 and abs(_p["R-05"] - 2.01) < 1e-6, "Each force_n should be that rat's mean: 1.42 for R-01 and 2.01 for R-05."
assert "by_sex" in dir(), "per_rat is right. Now average the rats within each sex and call it by_sex."
_b = by_sex
if isinstance(_b, _pd.DataFrame):
    _b = _b.set_index("sex") if "sex" in _b.columns else _b
    assert "force_n" in _b.columns, "by_sex should hold the mean force_n for each sex."
    _b = _b["force_n"]
assert "F" in _b and "M" in _b, "by_sex should have one value for F and one for M."
assert abs(_b["F"] - 1.47) > 1e-6, "1.47 is the trial average, where R-03 got five votes. Calculate by_sex from per_rat."
assert abs(_b["F"] - 1.413333) < 1e-4 and abs(_b["M"] - 1.91) < 1e-4, "by_sex should be about 1.413 for F and 1.910 for M."
import re as _re
assert _re.search(r"\\b6\\b", __out__) and "1.41" in __out__, "Print len(per_rat) and by_sex, and compare them with the tempting way."
""",
        hints=["You need two groupbys: the first gets you from trials to rats, the second from rats to sexes.", "For the first one, copy the shape of the example. Which column says whose trial it is, and which label do you want to keep?", "The second one is like the tempting way, but it starts from per_rat."],
        packages=["pandas"],
    ),
    dict(
        id="binding",
        chapter=5,
        spell="Binding Ritual",
        title="merge: joining two tables",
        mentor="The animal records live in one book and the force readings in another. Bind them by name, and see who goes missing.",
        lesson="""<p><code>merge</code> matches rows from two tables using a column they share:</p>
<pre>both = pd.merge(people, scores, on="name", how="left")</pre>
<p><code>how</code> decides who survives:</p>
<ul><li><code>"inner"</code> (the default) keeps only names found in both tables. Everyone else <b>vanishes without a warning</b>.</li>
<li><code>"left"</code> keeps every row of the first table and puts NaN where the second has no match.</li></ul>
<p>Two habits save you a lot of pain: check <code>len()</code> before and after, and add <code>validate="one_to_one"</code>, which raises an error if a name appears twice.</p>""",
        task="Make full by merging animals with forces on id, keeping every animal. Then make missing, a list of the ids that have no force reading, and print it.",
        starter='import io\nimport pandas as pd\n\nANIMALS = """id,sex,group\nR-01,F,control\nR-02,F,treated\nR-03,F,control\nR-04,M,treated\nR-05,M,control\nR-06,M,treated\n"""\nFORCES = """id,force_n\nR-05,1.86\nR-01,1.42\nR-03,1.51\nR-06,1.71\n"""\nanimals = pd.read_csv(io.StringIO(ANIMALS))\nforces = pd.read_csv(io.StringIO(FORCES))\n\n',
        solution='import io\nimport pandas as pd\n\nANIMALS = """id,sex,group\nR-01,F,control\nR-02,F,treated\nR-03,F,control\nR-04,M,treated\nR-05,M,control\nR-06,M,treated\n"""\nFORCES = """id,force_n\nR-05,1.86\nR-01,1.42\nR-03,1.51\nR-06,1.71\n"""\nanimals = pd.read_csv(io.StringIO(ANIMALS))\nforces = pd.read_csv(io.StringIO(FORCES))\n\nfull = pd.merge(animals, forces, on="id", how="left", validate="one_to_one")\nmissing = list(full[full["force_n"].isna()]["id"])\nprint(missing)\n',
        check="""import pandas as _pd
assert "full" in dir() and isinstance(full, _pd.DataFrame), "Make full with pd.merge."
assert all(c in full.columns for c in ["id", "sex", "group", "force_n"]), "full should have id, sex, group and force_n. Merge on the id column."
assert len(full) != 4, "Only 4 rats survived, and pandas didn't say a word about the other two. Which how keeps every animal?"
assert len(full) == 6, "full should have 6 rows, one per animal."
assert abs(float(full.set_index("id").loc["R-05", "force_n"]) - 1.86) < 1e-9, "R-05 should have a force of 1.86. Match on id, not on row order."
assert "missing" in dir(), "full is right. Now find the rats whose force_n is NaN and call the list missing."
assert not isinstance(missing, _pd.DataFrame), "missing should be only the ids. Pick the id column from your filtered rows."
assert not isinstance(missing, str) and hasattr(missing, "__iter__"), "missing should be a list of ids."
assert sorted(str(m) for m in missing) == ["R-02", "R-04"], "Two rats have no reading. Filter full with isna() on force_n, then take their ids."
assert "R-02" in __out__ and "R-04" in __out__, "Print missing."
""",
        hints=["Which table has everyone in it? That one goes first.", "isna() from Banish Phantoms gives True for the rats you're after. Use it as a sieve.", "list(...) around a column turns it into a plain list."],
        packages=["pandas"],
    ),
    dict(
        id="ledgertrial",
        chapter=5,
        spell="The Loremaster's Trial",
        title="Project: raw files to results table",
        mentor="No new magic today. Two messy files, one question, and every spell in this chapter. I'll be over here, pretending not to watch.",
        lesson="""<p><b>The question:</b> does the treatment change specific tension, and does the answer look different in females and males?</p>
<p>You have two files. <code>ANIMALS</code> has one row per rat. <code>TRIALS</code> has several force readings per rat, and somebody typed notes into the force column.</p>
<p>Build it in stages and cast after each one. The checker tells you which stage to look at next.</p>
<ul><li><b>Stage 1, per_rat:</b> load the trials, clean force_n, drop the bad trials, and average down to one row per rat (id and force_n).</li>
<li><b>Stage 2, full:</b> join per_rat to the animals, then add <code>pcsa_cm2</code> and <code>tension</code> as in Transmutation.</li>
<li><b>Stage 3, results:</b> the count, mean and std of tension for each sex and group.</li></ul>
<p>Before you start, say what you expect results to look like. How many rows? What size of number? Then you'll know if it's wrong. And once it passes, answer the question out loud in one sentence, the way you'd say it in group meeting.</p>""",
        task="Build per_rat, full and results as described in the three stages, then print results.round(2). One rat never gave a usable reading, so your counts should add up to one less than the number of animals.",
        starter='import io\nimport pandas as pd\n\nANIMALS = """id,sex,group,soleus_mg,fibre_cm\nR-01,F,control,131.0,1.95\nR-02,F,control,137.2,1.98\nR-03,F,control,128.6,1.92\nR-04,F,treated,118.5,1.90\nR-05,F,treated,114.3,1.88\nR-06,F,treated,121.6,1.93\nR-07,M,control,178.4,2.10\nR-08,M,control,183.0,2.12\nR-09,M,control,175.7,2.08\nR-10,M,treated,169.9,2.05\nR-11,M,treated,174.1,2.09\nR-12,M,treated,171.2,2.06\n"""\nTRIALS = """id,trial,force_n\nR-01,1,1.41\nR-01,2,1.45\nR-02,1,1.52\nR-02,2,slipped\nR-02,3,1.50\nR-03,1,1.38\nR-04,1,1.17\nR-04,2,1.15\nR-04,3,1.19\nR-05,1,1.08\nR-05,2,\nR-06,1,1.21\nR-06,2,1.23\nR-07,1,1.88\nR-07,2,1.84\nR-08,1,1.93\nR-09,1,1.82\nR-09,2,1.79\nR-09,3,1.85\nR-10,1,1.70\nR-10,2,1.72\nR-11,1,slipped\nR-11,2,\nR-12,1,1.69\nR-12,2,1.73\n"""\n\ndensity = 1.056  # g per cubic cm\n\n# Stage 1: per_rat\n\n\n# Stage 2: full\n\n\n# Stage 3: results\n\n',
        solution='import io\nimport pandas as pd\n\nANIMALS = """id,sex,group,soleus_mg,fibre_cm\nR-01,F,control,131.0,1.95\nR-02,F,control,137.2,1.98\nR-03,F,control,128.6,1.92\nR-04,F,treated,118.5,1.90\nR-05,F,treated,114.3,1.88\nR-06,F,treated,121.6,1.93\nR-07,M,control,178.4,2.10\nR-08,M,control,183.0,2.12\nR-09,M,control,175.7,2.08\nR-10,M,treated,169.9,2.05\nR-11,M,treated,174.1,2.09\nR-12,M,treated,171.2,2.06\n"""\nTRIALS = """id,trial,force_n\nR-01,1,1.41\nR-01,2,1.45\nR-02,1,1.52\nR-02,2,slipped\nR-02,3,1.50\nR-03,1,1.38\nR-04,1,1.17\nR-04,2,1.15\nR-04,3,1.19\nR-05,1,1.08\nR-05,2,\nR-06,1,1.21\nR-06,2,1.23\nR-07,1,1.88\nR-07,2,1.84\nR-08,1,1.93\nR-09,1,1.82\nR-09,2,1.79\nR-09,3,1.85\nR-10,1,1.70\nR-10,2,1.72\nR-11,1,slipped\nR-11,2,\nR-12,1,1.69\nR-12,2,1.73\n"""\n\ndensity = 1.056  # g per cubic cm\n\n# Stage 1: per_rat\ntrials = pd.read_csv(io.StringIO(TRIALS))\ntrials["force_n"] = pd.to_numeric(trials["force_n"], errors="coerce")\ngood = trials.dropna(subset=["force_n"])\nper_rat = good.groupby("id")["force_n"].mean().reset_index()\n\n# Stage 2: full\nanimals = pd.read_csv(io.StringIO(ANIMALS))\nfull = pd.merge(animals, per_rat, on="id", how="left", validate="one_to_one")\nprint("No reading:", list(full[full["force_n"].isna()]["id"]))\nfull["pcsa_cm2"] = full["soleus_mg"] / 1000 / (density * full["fibre_cm"])\nfull["tension"] = full["force_n"] / full["pcsa_cm2"]\n\n# Stage 3: results\nresults = full.groupby(["sex", "group"])["tension"].agg(["count", "mean", "std"])\nprint(results.round(2))\n',
        check="""import pandas as _pd
assert "per_rat" in dir(), "Stage 1: make per_rat, one row per rat with its mean force."
assert isinstance(per_rat, _pd.DataFrame), "Stage 1: per_rat should be a normal table with id and force_n columns. See Silence the Echoes."
assert "id" in per_rat.columns and "force_n" in per_rat.columns, "Stage 1: per_rat needs id and force_n as normal columns."
_p = per_rat.dropna(subset=["force_n"])
assert _p["id"].is_unique, "Stage 1: some rats appear more than once in per_rat. One rat, one row."
assert not (_p["force_n"] == 0).any(), "Stage 1: a bad trial isn't a force of zero. Drop it."
assert len(_p) == 11, "Stage 1: 11 rats should have a usable force. R-11 has none."
_p = _p.set_index("id")["force_n"]
assert abs(_p["R-02"] - 1.51) < 1e-6 and abs(_p["R-04"] - 1.17) < 1e-6, "Stage 1: R-02 should average 1.51 and R-04 should average 1.17."
assert "full" in dir() and isinstance(full, _pd.DataFrame), "Stage 1 done! Stage 2: join per_rat to the animals and call it full."
assert all(c in full.columns for c in ["id", "sex", "group", "force_n"]), "Stage 2: full should have the animals' columns plus force_n. Merge on id."
assert full["id"].is_unique and len(full) in (11, 12), "Stage 2: full should have one row per rat."
assert "pcsa_cm2" in full.columns, "Stage 2: the join worked. Now add pcsa_cm2."
_f = full.set_index("id")
assert not 50 < _f.loc["R-01", "pcsa_cm2"] < 80, "Stage 2: that PCSA is 1000 times too big. Milligrams again."
assert abs(_f.loc["R-01", "pcsa_cm2"] - 0.063617) < 6e-4, "Stage 2: R-01's pcsa_cm2 should be about 0.064."
assert "tension" in full.columns, "Stage 2: pcsa_cm2 is right. Now add tension."
assert abs(_f.loc["R-01", "tension"] - 22.4783) < 0.3, "Stage 2: R-01's tension should be about 22.48, force_n divided by pcsa_cm2."
assert "results" in dir() and isinstance(results, _pd.DataFrame), "Stage 2 done! Stage 3: summarise tension by sex and group, and call the table results."
_r = results.reset_index()
assert "sex" in _r.columns and "group" in _r.columns and len(_r) == 4, "Stage 3: results should have 4 rows, one for each mix of sex and group."
assert all(c in _r.columns for c in ["count", "mean", "std"]), "Stage 3: results needs columns named count, mean and std."
_r = _r.set_index(["sex", "group"])
_k = [("F", "control"), ("F", "treated"), ("M", "control"), ("M", "treated")]
assert [int(_r.loc[k, "count"]) for k in _k] == [3, 3, 3, 2], "Stage 3: the counts should be 3, 3, 3 and 2, because n is rats."
assert all(abs(_r.loc[k, "mean"] - m) < 0.1 for k, m in zip(_k, [22.4158, 19.6721, 23.1612, 21.7582])), "Stage 3: the counts are right but the means are off. Are you summarising tension, from full?"
assert abs(_r.loc[("F", "control"), "std"] - 0.6297) < 0.05, "Stage 3: use pandas' own std, the n - 1 version."
assert "std" in __out__, "The table is right. Print results.round(2) so you can read it."
""",
        hints=["Stage 1 is Banish Phantoms, then Silence the Echoes. Clean first, average second.", "Stage 2 is Binding Ritual, then Transmutation. Print len(full) after the join.", "Stage 3 is the Gathering Charm on full.", "Stuck on a stage? Go back to that spell, open your own answer and see what you did."],
        packages=["pandas"],
        reveal_after=10,
    ),
]


def main():
    ids = [l["id"] for l in LESSONS]
    assert len(ids) == len(set(ids)), "duplicate lesson id"
    for l in LESSONS:
        l.setdefault("packages", [])
    root = pathlib.Path(__file__).resolve().parent.parent
    data = {"chapters": CHAPTERS, "lessons": LESSONS}
    (root / "lessons.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {len(LESSONS)} lessons")


if __name__ == "__main__":
    main()
