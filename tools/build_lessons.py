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
"""

import json
import pathlib

CHAPTERS = [
    {"n": 1, "name": "The Apprentice's Grimoire", "blurb": "The words every spell is made of."},
    {"n": 2, "name": "The Adept's Laboratory", "blurb": "Spells that decide, repeat and remember."},
    {"n": 3, "name": "The Mage's Clinic", "blurb": "Reading, fixing and judging real research code."},
    {"n": 4, "name": "The Researcher's Archive", "blurb": "Loading, sorting and grouping a real dataset, start to finish."},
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
