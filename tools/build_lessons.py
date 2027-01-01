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
  check     Python run after the learner's code, with its names in reach. Say
            miss("friendly hint") when the task isn't met. py/runner.py lists the other
            helpers: have, number, gives, printed, again, uses, calls.
            Add a right and a wrong attempt to tests/attempts.py for every check.
  hints     a list of nudges, shown one at a time
  packages  optional list of Pyodide packages to load first (e.g. ["numpy"])
  files     optional files the spell can open, as {"name.csv": "text"}; shown above the editor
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
<p>Text goes inside quotes. Quotes tell Python <b>this is words, not a command</b>. Numbers don't need quotes: <code>print(42)</code>.</p>
<p>A line that starts with <code>#</code> is a note to yourself. Python skips it.</p>""",
        task="Cast the light spell: print the word Lumos.",
        starter="""# Write your spell on the line below, then press Cast
""",
        solution='print("Lumos")\n',
        check="""if "Lumos" not in __out__:
    if "lumos" in __out__.lower():
        miss("So close. Python treats Lumos and lumos as two different words, so match the capitals.")
    if __out__.strip():
        miss("Something appeared, but the word should be Lumos.")
    miss("The scroll is still dark. Use print with brackets, and put the word in quotes.")
""",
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
        check="""number("heart_rate", 72, "heart_rate should be 72.")
if not isinstance(heart_rate, int):
    miss("heart_rate should be a whole number: 72, with no decimal point.")
number("temp_c", 37.2, "temp_c should be 37.2.")
if have("subject") != "R-07":
    miss('subject should be the text "R-07", with the capital R and the dash.')
printed(72, "All three flasks are labelled. Now print heart_rate so it shows in the scroll.")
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
        check="""if "Rat R-07 weighs 0.31 kg" not in __out__:
    if "{" in __out__:
        miss("The curly brackets were printed as they are. Put an f right before the opening quote.")
    if "312.5" in __out__ or "312.50" in __out__:
        miss("That's still in grams. Divide by 1000 inside the curly brackets.")
    if "0.3125" in __out__:
        miss("Right number, too many decimals. :.2f inside the curly brackets keeps two.")
    miss("Not word for word yet. The scroll should read: Rat R-07 weighs 0.31 kg")
other = again("312.5", "456.0")
if other and "0.46" not in other["__out__"]:
    miss("Right sentence, but it's typed in by hand. Give Python a 456 g rat and it would still say 0.31. Let { } fill in the values.")
""",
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
        check="""if len(have("forces")) == 4:
    miss("The shelf still has 4 readings. Add 14.2 to the end with append.")
if len(forces) != 5 or forces[-1] != 14.2:
    miss(f"forces should be the four old readings and then 14.2. Right now it's {show(forces)}.")
number("peak", 14.2, "peak should be the largest reading on the shelf. Which command finds the largest?")
printed(14.2, "peak is right. Print it so it shows in the scroll.")
other = again("13.4", "19.4")
if other and not same(other.get("peak"), 19.4):
    miss("14.2 is the largest here, but only because it came last. Use the command that checks every reading.")
""",
        hints=["append adds one item to the end of a list.", "One of sum(), min() and max() finds the largest."],
    ),
    # ---------------- Chapter 2 ----------------
    dict(
        id="divination",
        chapter=2,
        spell="Divination",
        title="if / elif / else: making decisions",
        mentor="A seer reads the signs and chooses. Your code can too.",
        lesson="""<p><code>if</code> runs a block only when its condition is True. The block is the part pushed in by 4 spaces.</p>
<pre>if hr &lt; 60:
    label = "bradycardia"
elif hr &gt; 100:
    label = "tachycardia"
else:
    label = "normal"</pre>
<p>Python checks from the top and takes the first match. <code>elif</code> means "otherwise, if".</p>
<p>Comparisons: <code>&lt;  &gt;  &lt;=  &gt;=  ==  !=</code>. Note <code>==</code> compares; a single <code>=</code> stores.</p>
<p>The task wraps this in a <b>function</b>. <code>def classify(hr):</code> names a spell that is handed one value, hr. Inside it, <code>return "low"</code> hands the answer back. You'll write whole functions yourself in two lessons. Today you only fill in the inside.</p>""",
        task='Fill in classify(hr) so it returns "low" below 60, "high" above 100, and "normal" otherwise. The def line is written for you; replace pass with your if / elif / else.',
        starter='def classify(hr):\n    # your if / elif / else here\n    pass\n\nprint(classify(72))\n',
        solution='def classify(hr):\n    if hr < 60:\n        return "low"\n    elif hr > 100:\n        return "high"\n    else:\n        return "normal"\n\nprint(classify(72))\n',
        check="""gives("classify(45)", "low")
gives("classify(130)", "high")
gives("classify(72)", "normal")
for edge in (60, 100):
    gives(f"classify({edge})", "normal", f"Check the edges. {edge} isn't below 60 or above 100, so it's normal.")
""",
        hints=[
            'pass means "nothing here yet". Your if goes in its place, pushed in by 4 spaces.',
            "Each branch is one line: return and a word in quotes.",
            "Two comparisons are enough. else catches the rest.",
        ],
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
<p><code>f</code> is a name you pick. It holds the first item, then the second, and so on.</p>
<p>Use <code>range(n)</code> to count 0 to n-1. To keep a running total, start at 0 before the loop and add as you go:</p>
<pre>total = 0
for f in forces:
    total += f      # the same as total = total + f</pre>
<p>An <code>if</code> can live inside the loop. Push it in once for the loop, and its own block in once more.</p>""",
        task="Count how many readings in hr_trace are above 100 and store it in n_high. Then print n_high. Use a loop (no shortcuts yet).",
        starter="hr_trace = [88, 102, 97, 110, 121, 95, 101]\n\nn_high = 0\n",
        solution="hr_trace = [88, 102, 97, 110, 121, 95, 101]\n\nn_high = 0\nfor hr in hr_trace:\n    if hr > 100:\n        n_high += 1\nprint(n_high)\n",
        check="""number("n_high", 4, f"n_high is {show(have('n_high'))}. By hand, 102, 110, 121 and 101 are above 100, so it should be 4. Does n_high change inside the if?")
if not uses("For", "While"):
    miss("Right number. This once, get there with a for loop: it's the spell everything later is built on.")
other = again("[88, 102, 97, 110, 121, 95, 101]", "[100, 101, 99, 250]")
if other and same(other.get("n_high"), 3):
    miss("It works on this trace, but a reading of exactly 100 would count too. Above 100 means > and not >=.")
if other and not same(other.get("n_high"), 2):
    miss("4 is right for this trace, but it doesn't follow the readings when they change. Let the loop do the counting.")
printed(4, "n_high is right. Print it at the end.")
""",
        hints=[
            "Go through hr_trace one reading at a time with for.",
            "Inside the loop, ask if the reading is above 100. Only then add 1 to n_high.",
        ],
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
        task="Write mean(values) that returns the average of a list of numbers: replace the ... with your own line. Then print mean([10, 20, 30, 40]).",
        starter="def mean(values):\n    ...\n\n",
        solution="def mean(values):\n    return sum(values) / len(values)\n\nprint(mean([10, 20, 30, 40]))\n",
        check="""gives("mean([10, 20, 30, 40])", 25)
gives("mean([1.5, 2.5])", 2.0)
gives("mean([1, 2])", 1.5, "mean([1, 2]) should give 1.5. A double slash // throws the decimals away; a single / keeps them.")
gives("mean([6])", 6)
printed(25, "mean works. Now print mean([10, 20, 30, 40]) below the function.")
""",
        hints=[
            "Two commands from Potion Shelf do most of it: one adds a list up, the other counts it.",
            "The average is the sum divided by the count. Start the line with return.",
        ],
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
<p>A list of dicts is how most real data looks before it becomes a table: one dict per subject. Loop over it and each turn hands you one whole rat:</p>
<pre>heavy = []
for r in cohort:
    if r["mass_g"] &gt; 300:
        heavy.append(r["id"])</pre>
<p>Starting with an empty list and adding the ones you want is a pattern you'll use all the time.</p>""",
        task="From cohort, compute the mean mass of the female (\"F\") rats and store it in mean_f. Print it.",
        starter='cohort = [\n    {"id": "R-01", "sex": "F", "mass_g": 270},\n    {"id": "R-02", "sex": "M", "mass_g": 410},\n    {"id": "R-03", "sex": "F", "mass_g": 290},\n    {"id": "R-04", "sex": "M", "mass_g": 395},\n    {"id": "R-05", "sex": "F", "mass_g": 310},\n]\n\n',
        solution="""cohort = [
    {"id": "R-01", "sex": "F", "mass_g": 270},
    {"id": "R-02", "sex": "M", "mass_g": 410},
    {"id": "R-03", "sex": "F", "mass_g": 290},
    {"id": "R-04", "sex": "M", "mass_g": 395},
    {"id": "R-05", "sex": "F", "mass_g": 310},
]

female = []
for r in cohort:
    if r["sex"] == "F":
        female.append(r["mass_g"])
mean_f = sum(female) / len(female)
print(mean_f)
""",
        check="""if "mean_f" in dir() and same(mean_f, 335):
    miss("335 is the average of all five rats. Only the ones whose sex is F should count.")
number("mean_f", 290, f"mean_f is {show(have('mean_f'))}. By hand, 270, 290 and 310 average to 290.", tol=1e-6)
other = again('"mass_g": 270', '"mass_g": 300')
if other and not same(other.get("mean_f"), 300, 1e-6):
    miss("290 is right for these rats, but it stays 290 when a rat's mass changes. Work it out from cohort.")
printed(290, "mean_f is right. Print it.")
""",
        hints=[
            "Start with an empty list for the female masses, then loop over cohort.",
            'Inside the loop, compare r["sex"] with "F" and append r["mass_g"].',
            "After the loop, average the list the way you did in Spellcrafting.",
        ],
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
<p><code>None</code> is Python's word for "nothing here". Ask about it with <code>is</code>:</p>
<pre>if x is not None:
    print("a real reading")</pre>
<p>Don't shorten that to <code>if x:</code>, because a reading of 0 would count as nothing too.</p>
<p>Catch the specific error you expect (<code>ValueError</code>, <code>KeyError</code>…), never a bare <code>except:</code>, or you'll hide real bugs.</p>""",
        task="Write to_float(text) that returns the number for text like \"12.5\" and returns None when it can't be read. Then loop over raw and build clean, a list of the good numbers only. Print clean.",
        starter='raw = ["12.5", "13.1", "N/A", "", "12.9", "err"]\n\ndef to_float(text):\n    ...\n\n',
        solution="""raw = ["12.5", "13.1", "N/A", "", "12.9", "err"]

def to_float(text):
    try:
        return float(text)
    except ValueError:
        return None

clean = []
for text in raw:
    value = to_float(text)
    if value is not None:
        clean.append(value)
print(clean)
""",
        check="""gives('to_float("3.5")', 3.5)
gives('to_float("7")', 7.0)
for bad in ("N/A", "", "slipped"):
    gives(f'to_float("{bad}")', None, f'to_float("{bad}") should give None, which is written without quotes.')
import ast as _ast
if any(isinstance(n, _ast.ExceptHandler) and n.type is None for n in _ast.walk(_ast.parse(__src__))):
    miss("It works, but a bare except: also hides your own typos. Name the error you expect after except.")
if "clean" not in dir():
    miss("to_float works. Now build clean: an empty list, a loop over raw, and only the numbers that aren't None.")
if None in clean:
    miss("The unreadable ones are still in there as None. Only append a value when it is not None.")
if clean != [12.5, 13.1, 12.9]:
    miss(f"clean is {show(clean)}. It should be [12.5, 13.1, 12.9], as numbers.")
other = again('"12.9"', '"0"')
if other and other.get("clean") == [12.5, 13.1]:
    miss("A rat that scored 0 would vanish from clean. 0 is a real reading, so test with is not None.")
if other and other.get("clean") != [12.5, 13.1, 0.0]:
    miss("Right list, but it doesn't follow raw when the readings change. Build it with the loop and to_float.")
printed(13.1, "clean is right. Print it.")
""",
        hints=[
            "Inside to_float, try to return float(text).",
            "If that raises a ValueError, return None instead.",
            "For clean, start with [] and append each value that is not None.",
        ],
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
        check="""gives("moving_average([1, 2, 3, 4, 5])", [2.0, 3.0, 4.0], "Still cursed: 5 readings should give [2.0, 3.0, 4.0].")
gives("moving_average([2, 4, 6], 3)", [4.0], "A list exactly one window long should give one value.")
gives("moving_average([1, 2, 3, 4], 2)", [1.5, 2.5, 3.5], "It works for a window of 3, but not for a window of 2. Use w instead of a fixed number.")
gives("moving_average([1, 2], 3)", [], "Two readings can't fill a window of 3, so that should give an empty list. The fix belongs in range().")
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
f.mean(), f.max(), f.std()
f &gt; 12            # [True, True, False]
f[f &gt; 12]         # only the values above 12</pre>
<p>True counts as 1 and False as 0, so adding up a row of them counts the Trues.</p>
<p>When do you want an array and not a list? When you have many numbers of one kind and you're about to do maths on them. Lists are for mixed things, and for growing one item at a time.</p>
<p>This is the foundation under pandas, SciPy and scikit-learn, the libraries most scientific Python is built on.</p>""",
        task="force is a muscle force trace in newtons. Store its mean in f_mean, its peak in f_peak, and the number of samples above 50 N in n_active. Use NumPy, no loops.",
        starter="import numpy as np\n\nforce = np.array([2.1, 3.0, 18.4, 47.9, 63.2, 71.5, 68.0, 52.3, 30.1, 4.2])\n\n",
        solution="import numpy as np\n\nforce = np.array([2.1, 3.0, 18.4, 47.9, 63.2, 71.5, 68.0, 52.3, 30.1, 4.2])\n\nf_mean = force.mean()\nf_peak = force.max()\nn_active = int((force > 50).sum())\nprint(f_mean, f_peak, n_active)\n",
        check="""number("f_mean", 36.07, f"f_mean is {show(have('f_mean'))}. The mean of the whole trace is about 36.07.", tol=0.01)
number("f_peak", 71.5, "f_peak should be the largest value in the trace.")
if hasattr(have("n_active"), "dtype") and getattr(n_active, "ndim", 0) == 1:
    if n_active.dtype == bool:
        miss("n_active is a row of True and False. True counts as 1, so which command adds them up?")
    miss("n_active holds the values above 50. You want how many there are, not the values.")
number("n_active", 4, f"n_active is {show(n_active)}. By eye, 63.2, 71.5, 68.0 and 52.3 are above 50, so it should be 4.")
if uses("For", "While"):
    miss("Right answers, but try it without the loop. An array can be compared with 50 all at once.")
other = again("63.2", "50.0")
if other and same(other.get("n_active"), 4):
    miss("These are right for this trace only. Either 50 itself is counted (above means >), or the 4 is typed in.")
if other and not same(other.get("f_mean"), 34.75, 0.01):
    miss("f_mean is right for this trace, but it doesn't follow the data when a sample changes. Let NumPy work it out.")
""",
        hints=[
            "Every array has .mean() and .max(). The brackets make them run.",
            "force > 50 gives True or False for each sample. Add those up with .sum().",
        ],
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
while t &lt; 10:
    t += 2</pre>
<p>Something inside the loop has to change, or it never ends. (If that happens here, the page stops it for you after 10 seconds.)</p>
<p><code>break</code> leaves a loop early, the moment you've found what you were watching for:</p>
<pre>i = 0
while i &lt; len(temps):
    if temps[i] &gt; 38:
        break
    i += 1
# i is now the position of the first fever</pre>
<p>This is how you find the first sample where a muscle switches on.</p>""",
        task="force is a recording in newtons, one sample per ms. Use a loop to find the index of the FIRST sample above 20 N (the onset) and store it in onset. Print it.",
        starter="force = [1.2, 1.5, 1.1, 4.8, 12.6, 25.3, 40.1, 38.7, 22.0, 3.1]\n\n",
        solution="force = [1.2, 1.5, 1.1, 4.8, 12.6, 25.3, 40.1, 38.7, 22.0, 3.1]\n\ni = 0\nwhile i < len(force):\n    if force[i] > 20:\n        break\n    i += 1\nonset = i\nprint(onset)\n",
        check="""number("onset", 5, f"onset is {show(have('onset'))}. Count from 0 to the first value above 20: that's 25.3, at position 5.")
if not uses("For", "While", "ListComp", "GeneratorExp"):
    miss("Right, by eye. On a real trace with 50,000 samples you'd need a loop, so build one here.")
flat = "[1.2, 1.5, 1.1, 4.8, 12.6, 25.3, 40.1, 38.7, 22.0, 3.1]"
other = again(flat, "[4.8, 20.0, 31.0, 40.1, 22.0, 3.1]")
if other and same(other.get("onset"), 1):
    miss("It works here, but a sample of exactly 20 would count as switched on. Above 20 means >.")
if other and not same(other.get("onset"), 2):
    miss("5 is right for this trace, but onset doesn't follow the data when it changes. Let the loop find it.")
printed(5, "onset is right. Print it.")
""",
        hints=[
            "Start a counter at 0 and move it on by 1 each turn.",
            "Look at force[i] before you move on. Above 20? Then break, and the counter is your answer.",
        ],
    ),
    dict(
        id="scrollreader",
        chapter=4,
        spell="Scroll Reader",
        title="Reading a CSV file",
        mentor="Every experiment ends up as a spreadsheet. The Scroll Reader turns rows of text into data you can cast on.",
        lesson="""<p>Python's built-in <code>csv</code> module reads comma-separated files. <code>csv.DictReader</code> gives you each row as a dictionary, with the header line as the keys:</p>
<pre>import csv

with open("doses.csv") as f:
    for row in csv.DictReader(f):
        print(row["drug"], float(row["mg"]))</pre>
<p><code>with open(...) as f:</code> opens the file, calls it f, and closes it again when the block ends, even if something fails halfway.</p>
<p>Every value arrives as <b>text</b>, so convert numbers with <code>float()</code> or <code>int()</code>.</p>
<p>The file for this lesson is shown above the editor. Your spell can open it by name.</p>""",
        task="Read rats.csv into a list called rats, one dictionary per row, with mass_g converted to a float. Then print how many rats there are.",
        starter="""import csv

rats = []
""",
        solution="""import csv

rats = []
with open("rats.csv") as f:
    for row in csv.DictReader(f):
        row["mass_g"] = float(row["mass_g"])
        rats.append(row)
print(len(rats))
""",
        check="""if not isinstance(have("rats"), list):
    miss("rats should be a list. Start with [] and append one row at a time.")
if not rats:
    miss("rats is still empty. Append each row inside the loop.")
if not isinstance(rats[0], dict):
    miss("Each item in rats should be a whole row with its id, sex and mass_g. DictReader gives you exactly that, so append the row.")
if len(rats) != 4:
    miss(f"rats has {len(rats)} rows and the file has 4. Is the append inside the loop?")
if not all("mass_g" in r and "id" in r and "sex" in r for r in rats):
    miss("Keep the columns as they're named in the file: id, sex and mass_g.")
if len({r["id"] for r in rats}) != 4:
    miss("The same rat is in there more than once. Append the row you've just read.")
if any(isinstance(r["mass_g"], str) for r in rats):
    miss("mass_g is still text. Convert it with float() and store it back in the row.")
if not same([r["mass_g"] for r in rats], [270.0, 410.0, 292.5, 398.0]):
    miss("The masses don't match the file. Convert them, but leave the values and the grams alone.")
other = again("R-04,M,398", "R-04,M,398\\nR-05,F,300")
if other and len(other.get("rats", [])) != 5:
    miss("Right rats, but they're typed in. Add a fifth rat to the file and yours still has four. Read them from rats.csv.")
printed(4, "The rats are loaded. Now print how many there are.")
""",
        hints=[
            "Copy the shape of the example: with open, then for row in csv.DictReader(f).",
            'Inside the loop, replace row["mass_g"] with its float, then append the row to rats.',
        ],
        files={
            "rats.csv": """id,sex,mass_g
R-01,F,270
R-02,M,410
R-03,F,292.5
R-04,M,398
""",
        },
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
        check="""if have("heaviest") is None:
    miss("heaviest is None. .sort() rearranges the list it's called on and gives nothing back; sorted() hands you a new one.")
if isinstance(heaviest, dict) or not isinstance(heaviest, (list, tuple)):
    miss("heaviest should be the whole list in order, not one rat.")
if not all(isinstance(r, dict) and "id" in r for r in heaviest):
    miss("Keep the whole rats in heaviest, with their id and mass_g. Sort rats itself.")
ids = [r["id"] for r in heaviest]
if ids == ["R-01", "R-03", "R-04", "R-02"]:
    miss("That's lightest first. One more input to sorted() turns it around.")
if ids != ["R-02", "R-04", "R-03", "R-01"]:
    miss(f"The order is {ids}. By mass it should run R-02, R-04, R-03, R-01.")
other = again('"mass_g": 270.0', '"mass_g": 500.0')
if other and [r["id"] for r in other.get("heaviest", [])][:1] != ["R-01"]:
    miss("Right order, but it doesn't follow the masses when they change. Let sorted() do it with key=.")
if not any("R-02" in line and "{" not in line and "R-01" not in line for line in __out__.splitlines()):
    miss("The order is right. Now print only the id of the first rat in heaviest.")
""",
        hints=[
            "sorted() needs the list, and key= tells it what to compare.",
            "reverse=True puts the largest first.",
            'The heaviest rat is the first item of your sorted list, and its id is under "id".',
        ],
    ),
    dict(
        id="condensing",
        chapter=4,
        spell="Condensing Charm",
        title="List comprehensions: a loop in one line",
        mentor="You've written the same little loop three times now. Mages get tired too, so there's a short way to say it.",
        lesson="""<p>This pattern keeps coming back: start an empty list, loop, maybe check something, append.</p>
<pre>kg = []
for m in masses:
    if m &gt; 300:
        kg.append(m / 1000)</pre>
<p>A <b>list comprehension</b> says it in one line:</p>
<pre>kg = [m / 1000 for m in masses if m &gt; 300]</pre>
<p>Read it from the middle: <i>for each m in masses, if it's above 300, give me m / 1000</i>. The <code>if</code> part is optional.</p>
<p>Use it when the loop only builds a list. If you need more than one step or a <code>try</code>, write the full loop. Code that's easy to read beats code that's short.</p>""",
        task="Each rat has a force and a body mass. Make ids, the ids of the rats heavier than 300 g, and rel, every rat's force divided by its mass. One line each, with comprehensions. Print both.",
        starter="""rats = [
    {"id": "R-01", "mass_g": 270.0, "force_n": 1.35},
    {"id": "R-02", "mass_g": 410.0, "force_n": 1.64},
    {"id": "R-03", "mass_g": 300.0, "force_n": 1.50},
    {"id": "R-04", "mass_g": 400.0, "force_n": 1.80},
]

""",
        solution="""rats = [
    {"id": "R-01", "mass_g": 270.0, "force_n": 1.35},
    {"id": "R-02", "mass_g": 410.0, "force_n": 1.64},
    {"id": "R-03", "mass_g": 300.0, "force_n": 1.50},
    {"id": "R-04", "mass_g": 400.0, "force_n": 1.80},
]

ids = [r["id"] for r in rats if r["mass_g"] > 300]
rel = [r["force_n"] / r["mass_g"] for r in rats]
print(ids)
print(rel)
""",
        check="""if list(have("ids")) == ["R-02", "R-03", "R-04"]:
    miss("R-03 weighs exactly 300 g, and the task says heavier than 300.")
if list(ids) != ["R-02", "R-04"]:
    miss(f"ids is {show(ids)}. It should hold the ids of the two rats above 300 g.")
if hasattr(have("rel"), "__next__"):
    miss("rel is a recipe that hasn't run yet. Square brackets around it, not round ones, make the list.")
if len(rel) != 4:
    miss("rel should have one number for every rat, so this one has no if in it.")
if not same(rel, [0.005, 0.004, 0.005, 0.0045], 1e-9):
    miss(f"rel is {show(rel)}. Divide each rat's force_n by its own mass_g.")
if not uses("ListComp"):
    miss("Both lists are right. Now say each one in a single line with a comprehension.")
printed("R-04", "Print ids and rel so you can see them.")
printed(0.0045, "Print rel too.")
""",
        hints=[
            "Write the full loop on paper first, then move the append part to the front.",
            'ids wants r["id"], for every r in rats, if the mass is above 300.',
        ],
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
    if r["sex"] not in groups:
        groups[r["sex"]] = []          # first time we meet this group
    groups[r["sex"]].append(r["mass_g"])
# groups == {"F": [...], "M": [...]}</pre>
<p>Older hands write the middle part as <code>groups.setdefault(r["sex"], []).append(...)</code>. It does the same thing.</p>
<p>To visit every group, loop over <code>.items()</code>, which gives the key and the value together:</p>
<pre>for sex, masses in groups.items():
    print(sex, len(masses))</pre>""",
        task="Group the rats by sex and store each group's mean mass in a dictionary called means, like {\"F\": ..., \"M\": ...}. Print means.",
        starter='rats = [\n    {"id": "R-01", "sex": "F", "mass_g": 270.0},\n    {"id": "R-02", "sex": "M", "mass_g": 410.0},\n    {"id": "R-03", "sex": "F", "mass_g": 290.0},\n    {"id": "R-04", "sex": "M", "mass_g": 390.0},\n    {"id": "R-05", "sex": "F", "mass_g": 310.0},\n]\n\n',
        solution="""rats = [
    {"id": "R-01", "sex": "F", "mass_g": 270.0},
    {"id": "R-02", "sex": "M", "mass_g": 410.0},
    {"id": "R-03", "sex": "F", "mass_g": 290.0},
    {"id": "R-04", "sex": "M", "mass_g": 390.0},
    {"id": "R-05", "sex": "F", "mass_g": 310.0},
]

groups = {}
for r in rats:
    if r["sex"] not in groups:
        groups[r["sex"]] = []
    groups[r["sex"]].append(r["mass_g"])

means = {}
for sex, masses in groups.items():
    means[sex] = sum(masses) / len(masses)
print(means)
""",
        check="""if not isinstance(have("means"), dict):
    miss("means should be a dictionary with one entry per sex. Start it with {}.")
if set(means) != {"F", "M"}:
    miss(f"means should have the keys F and M. It has {show(sorted(map(str, means)))}.")
if isinstance(means["F"], list):
    miss("means still holds the lists of masses. Turn each list into one number: its average.")
if not same(means["F"], 290.0, 1e-6) or not same(means["M"], 400.0, 1e-6):
    miss(f"means is {show(means)}. By hand, the females average 290 and the males 400, as numbers.")
other = again('"mass_g": 270.0', '"mass_g": 390.0')
if other and not same((other.get("means") or {}).get("F"), 330.0, 1e-6):
    miss("Right for these rats, but change one mass and it's off. Divide each group's sum by its own len().")
printed(290, "means is right. Print it.")
printed(400, "Print means, with both groups.")
""",
        hints=[
            "Two steps: first sort the masses into groups, then average each group.",
            "For the second step, start means as {} and loop over groups.items().",
        ],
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
<p><code>__init__</code> (two underscores on each side) runs when you create one, and <code>self</code> is the object itself. Whatever you store on self stays with it.</p>
<p>You won't write many classes for analysis, and that's fine. You meet them because everything you're about to use is one: a pandas table, a figure, a model. <code>table.columns</code> is data it carries and <code>table.head()</code> is a trick it knows.</p>""",
        task="Write a class Muscle with name and peak_force_n, and a method specific_tension(csa_cm2) that returns peak force divided by cross-sectional area. Make soleus = Muscle(\"soleus\", 2.4) and print soleus.specific_tension(0.08).",
        starter="# class Muscle:\n#     ...\n\n",
        solution='class Muscle:\n    def __init__(self, name, peak_force_n):\n        self.name = name\n        self.peak_force_n = peak_force_n\n\n    def specific_tension(self, csa_cm2):\n        return self.peak_force_n / csa_cm2\n\nsoleus = Muscle("soleus", 2.4)\nprint(soleus.specific_tension(0.08))\n',
        check="""have("Muscle", "Define a class called Muscle.")
if not isinstance(Muscle, type):
    miss("Muscle should be a class: class Muscle: and then its methods, pushed in by 4 spaces.")
try:
    m = Muscle("edl", 3.0)
except TypeError as e:
    miss("Muscle should take two things when you create one, name and peak_force_n. Check __init__: two underscores each side, and self first.")
for field, want in (("name", "edl"), ("peak_force_n", 3.0)):
    if not hasattr(m, field):
        miss(f"The muscle forgets its {field}. In __init__, store it on self: self.{field} = ...")
    if getattr(m, field) != want:
        miss(f'After Muscle("edl", 3.0), {field} should be {want!r}. Are the two inputs in the right order?')
if not hasattr(m, "specific_tension"):
    miss("Muscle has no specific_tension yet. Define it inside the class, at the same depth as __init__.")
gives('Muscle("edl", 3.0).specific_tension(0.1)', 30.0, tol=1e-6)
gives('Muscle("ta", 5.0).specific_tension(0.2)', 25.0, tol=1e-6)
if "soleus" not in dir() or not isinstance(soleus, Muscle):
    miss('The class works. Now summon one: soleus = Muscle("soleus", 2.4)')
if soleus.name != "soleus" or soleus.peak_force_n != 2.4:
    miss('Make soleus with the name "soleus" and a peak force of 2.4.')
printed(30, "Print soleus.specific_tension(0.08).", tol=1e-6)
""",
        hints=[
            "__init__ needs self, name and peak_force_n. Inside, store the last two on self.",
            "specific_tension needs self and csa_cm2. It can reach the force as self.peak_force_n.",
        ],
    ),
    # ---------------- Chapter 5 ----------------
    dict(
        id="ledger",
        chapter=5,
        spell="Living Ledger",
        title="pandas: a table that does the work",
        mentor="You've read scrolls line by line. A Living Ledger opens the whole scroll at once and already knows which columns are numbers.",
        lesson="""<p>In Scroll Reader you looped over rows and converted each number yourself. <b>pandas</b> does both in one line and hands you a <b>DataFrame</b>, a table with named columns:</p>
<pre>import pandas as pd

df = pd.read_csv("doses.csv")

len(df)               # the number of rows
df["mg"]              # one column, called a Series
df["mg"].max()        # its largest value
df.head()             # the first five rows
df.dtypes             # what type each column became</pre>
<p>Look at <code>df.head()</code> and <code>df.dtypes</code> every time you load a file. A number column that shows up as text means something odd is hiding in it.</p>
<p>When do you want pandas and not NumPy? NumPy is for a block of numbers of one kind, like a force trace. pandas is for a <b>table</b>: columns with names, text next to numbers, and gaps.</p>
<p>All the rats in this chapter are made up.</p>""",
        task="Load rats.csv into a DataFrame called df. Store the number of rats in n_rats and the mean soleus mass in mean_mg. Then print df.dtypes and see which columns pandas read as numbers.",
        starter="""import pandas as pd

""",
        solution="""import pandas as pd

df = pd.read_csv("rats.csv")
n_rats = len(df)
mean_mg = df["soleus_mg"].mean()
print(n_rats, mean_mg)
print(df.dtypes)
""",
        check="""import pandas as _pd
if not isinstance(have("df"), _pd.DataFrame):
    miss("df should be a table. pd.read_csv makes one from a file's name.")
if "soleus_mg" not in df.columns:
    miss("df should have the columns from the file's first line, like soleus_mg.")
number("n_rats", 6, "n_rats should be 6, one for each row below the header.")
number("mean_mg", 151.5167, f"mean_mg is {show(have('mean_mg'))}. The mean of the soleus_mg column is about 151.52. Did you pick that column?", tol=0.01)
other = again("R-01,F,control,268,131.0", "R-01,F,control,268,191.0")
if other and same(other.get("mean_mg"), 151.5167, 0.01):
    miss("mean_mg is right for this file, but typed in. Let pandas work it out from the column.")
printed("float64", "Both numbers are right. Now print df.dtypes so you can see each column's type.")
""",
        hints=[
            "pd.read_csv takes the file's name, in quotes, and gives back the table.",
            "The command that counts the items in a list also counts the rows of a table.",
            "Pick a column with its name in square brackets, then call a method on it, the way you did with a NumPy array.",
        ],
        packages=["pandas"],
        files={
            "rats.csv": """id,sex,group,body_g,soleus_mg
R-01,F,control,268,131.0
R-02,F,treated,274,118.5
R-03,F,control,281,137.2
R-04,M,control,402,178.4
R-05,M,treated,395,169.9
R-06,M,treated,411,174.1
""",
        },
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
        starter="""import pandas as pd

df = pd.read_csv("rats.csv")

""",
        solution="""import pandas as pd

df = pd.read_csv("rats.csv")

tf = df[(df["sex"] == "F") & (df["group"] == "treated")]
tf_mean = tf["soleus_mg"].mean()
print(tf_mean)
""",
        check="""import pandas as _pd
if not isinstance(have("tf"), _pd.DataFrame):
    miss("tf should still be a table. Filter the whole df, and pick the soleus_mg column afterwards.")
if "id" not in tf.columns:
    miss("Keep all the columns in tf, just fewer rows.")
if len(tf) == 0:
    miss("tf is empty. Check the spelling and the capitals: the values are F and treated.")
if len(tf) == 7 and not (tf["sex"] == "F").all():
    miss("That kept rats that are female or treated. You want both at once: & means and, | means or.")
if not (tf["sex"] == "F").all():
    miss("Some males slipped through the sieve.")
if not (tf["group"] == "treated").all():
    miss("Some control rats slipped through the sieve.")
if sorted(tf["id"]) != ["R-02", "R-05", "R-07"]:
    miss("tf should hold R-02, R-05 and R-07.")
number("tf_mean", 118.1333, f"tf_mean is {show(have('tf_mean'))}. The three treated females average about 118.13. Take it from tf, not from df.", tol=0.01)
printed("118.1", "tf_mean is right. Print it.")
""",
        hints=["You need two conditions, and both must be true for a row to stay.", "Write each condition alone first and print it. Do the Trues land on the right rats?", "The shape is df[(condition 1) & (condition 2)]. Text is compared with == and quotes."],
        packages=["pandas"],
        files={
            "rats.csv": """id,sex,group,body_g,soleus_mg
R-01,F,control,268,131.0
R-02,F,treated,274,118.5
R-03,M,treated,395,169.9
R-04,M,control,402,178.4
R-05,F,treated,259,114.3
R-06,F,control,281,137.2
R-07,F,treated,277,121.6
R-08,M,treated,411,174.1
""",
        },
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
        starter="""import pandas as pd

df = pd.read_csv("soleus.csv")
density = 1.056  # g per cubic cm

""",
        solution="""import pandas as pd

df = pd.read_csv("soleus.csv")
density = 1.056  # g per cubic cm

mass_g = df["soleus_mg"] / 1000
df["pcsa_cm2"] = mass_g / (density * df["fibre_cm"])
df["tension"] = df["force_n"] / df["pcsa_cm2"]
print(df.round(3))
""",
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
        files={
            "soleus.csv": """id,soleus_mg,fibre_cm,force_n
R-01,131.0,1.95,1.42
R-02,118.5,1.90,1.18
R-03,178.4,2.10,1.86
R-04,169.9,2.05,1.71
""",
        },
    ),
    dict(
        id="phantoms",
        chapter=5,
        spell="Banish Phantoms",
        title="Missing and broken values",
        mentor="Empty cells are phantoms. Ignore them and they haunt your averages. Count them first, then decide.",
        lesson="""<p>pandas marks an empty cell as <code>NaN</code> ("not a number"), and it skips NaN when it takes a mean. But one stray word in a column turns the <b>whole column into text</b>. <code>pd.to_numeric</code> fixes that, like your <code>to_float</code> from Counter-curse but for every row:</p>
<pre>s = pd.Series(["2.5", "oops", "3.5"])   # a column on its own
s = pd.to_numeric(s, errors="coerce")   # 2.5, NaN, 3.5
s.isna().sum()                          # 1 missing</pre>
<p><code>"coerce"</code> turns anything unreadable into NaN without telling you, so always count what you lost.</p>
<p>To drop rows, say which column matters:</p>
<pre>df.dropna(subset=["mass_g"])   # only drops rows missing mass_g
df.dropna()                    # drops rows missing ANYTHING</pre>
<p>Don't fill a gap with 0. A zero says the muscle made no force. A gap says you don't know.</p>""",
        task="Turn force_n into real numbers. Store how many are missing in n_missing. Make clean, which drops only the rats with no force_n. Print n_missing and the mean force in clean.",
        starter="""import pandas as pd

df = pd.read_csv("forces.csv")
print(df)

""",
        solution="""import pandas as pd

df = pd.read_csv("forces.csv")
print(df)

df["force_n"] = pd.to_numeric(df["force_n"], errors="coerce")
n_missing = df["force_n"].isna().sum()
clean = df.dropna(subset=["force_n"])
print(n_missing, clean["force_n"].mean())
""",
        check="""import pandas as _pd
assert _pd.api.types.is_numeric_dtype(df["force_n"]), "df's force_n is still text because of the word slipped. Convert it and store it back in df."
assert not (df["force_n"] == 0).any(), "A zero means the muscle made no force. Leave the gaps as NaN."
number("n_missing", 3, f"n_missing is {show(have('n_missing'))}. R-02, R-04 and R-07 have no readable force, so it should be 3. Convert the column before you count.")
if have("clean") is None:
    miss("clean is None. With inplace=True, dropna changes df itself and gives nothing back. Leave that part out.")
assert isinstance(clean, _pd.DataFrame), "clean should be a table: df without the rats that have no force."
assert not clean["force_n"].isna().any(), "clean still has rows with no force_n."
assert "R-05" in list(clean["id"]), "You lost R-05. It's missing a body mass, but its force is fine. Tell dropna which column matters."
assert sorted(clean["id"]) == ["R-01", "R-03", "R-05", "R-06", "R-08"], "clean should keep R-01, R-03, R-05, R-06 and R-08."
assert "1.58" in __out__, "Print n_missing and the mean of clean's force_n (about 1.58)."
""",
        hints=["Three steps, in order: convert, count, drop.", "Converting gives you a new column. Assign it back to df[\"force_n\"] or nothing changes.", "isna() gives True or False per row, and .sum() counts the Trues, like it did in NumPy Arcana."],
        packages=["pandas"],
        files={
            "forces.csv": """id,body_g,force_n
R-01,268,1.42
R-02,274,
R-03,281,1.51
R-04,402,slipped
R-05,,1.71
R-06,411,1.88
R-07,259,N/A
R-08,277,1.39
""",
        },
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
        starter="""import pandas as pd

df = pd.read_csv("tension.csv")

""",
        solution="""import pandas as pd

df = pd.read_csv("tension.csv")

summary = df.groupby(["sex", "group"])["tension"].agg(["count", "mean", "std"])
summary["sem"] = summary["std"] / summary["count"] ** 0.5
print(summary.round(2))
""",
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
        files={
            "tension.csv": """id,sex,group,tension
R-01,F,control,22.3
R-02,F,control,23.1
R-03,F,control,21.8
R-04,F,treated,19.9
R-05,F,treated,18.7
R-06,F,treated,20.4
R-07,F,treated,19.2
R-08,M,control,23.4
R-09,M,control,22.6
R-10,M,control,24.1
R-11,M,treated,22.0
R-12,M,treated,21.1
R-13,M,treated,22.9
""",
        },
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
        starter="""import pandas as pd

trials = pd.read_csv("trials.csv")

# The tempting way, for comparison:
print(len(trials), "rows")
print(trials.groupby("sex")["force_n"].mean())

""",
        solution="""import pandas as pd

trials = pd.read_csv("trials.csv")

# The tempting way, for comparison:
print(len(trials), "rows")
print(trials.groupby("sex")["force_n"].mean())

per_rat = trials.groupby(["id", "sex"])["force_n"].mean().reset_index()
by_sex = per_rat.groupby("sex")["force_n"].mean()
print(len(per_rat))
print(by_sex)
""",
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
        files={
            "trials.csv": """id,sex,trial,force_n
R-01,F,1,1.40
R-01,F,2,1.44
R-01,F,3,1.42
R-02,F,1,1.20
R-02,F,2,1.24
R-03,F,1,1.60
R-03,F,2,1.62
R-03,F,3,1.58
R-03,F,4,1.61
R-03,F,5,1.59
R-04,M,1,1.80
R-04,M,2,1.84
R-05,M,1,2.00
R-05,M,2,2.02
R-05,M,3,1.98
R-05,M,4,2.04
R-06,M,1,1.90
R-06,M,2,1.88
R-06,M,3,1.92
""",
        },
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
        starter="""import pandas as pd

animals = pd.read_csv("animals.csv")
forces = pd.read_csv("forces.csv")

""",
        solution="""import pandas as pd

animals = pd.read_csv("animals.csv")
forces = pd.read_csv("forces.csv")

full = pd.merge(animals, forces, on="id", how="left", validate="one_to_one")
missing = list(full[full["force_n"].isna()]["id"])
print(missing)
""",
        check="""import pandas as _pd
assert isinstance(have("full"), _pd.DataFrame), "full should be a table. pd.merge makes it from the two you have."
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
        files={
            "animals.csv": """id,sex,group
R-01,F,control
R-02,F,treated
R-03,F,control
R-04,M,treated
R-05,M,control
R-06,M,treated
""",
            "forces.csv": """id,force_n
R-05,1.86
R-01,1.42
R-03,1.51
R-06,1.71
""",
        },
    ),
    dict(
        id="ledgertrial",
        chapter=5,
        spell="The Loremaster's Trial",
        title="Project: raw files to results table",
        mentor="No new magic today. Two messy files, one question, and every spell in this chapter. I'll be over here, pretending not to watch.",
        lesson="""<p><b>The question:</b> does the treatment change specific tension, and does the answer look different in females and males?</p>
<p>You have two files. <code>animals.csv</code> has one row per rat. <code>trials.csv</code> has several force readings per rat, and somebody typed notes into the force column.</p>
<p>Build it in stages and cast after each one. The checker tells you which stage to look at next.</p>
<ul><li><b>Stage 1, per_rat:</b> load the trials, clean force_n, drop the bad trials, and average down to one row per rat (id and force_n).</li>
<li><b>Stage 2, full:</b> join per_rat to the animals, then add <code>pcsa_cm2</code> and <code>tension</code> as in Transmutation.</li>
<li><b>Stage 3, results:</b> the count, mean and std of tension for each sex and group.</li></ul>
<p>Before you start, say what you expect results to look like. How many rows? What size of number? Then you'll know if it's wrong. And once it passes, answer the question out loud in one sentence, the way you'd say it in group meeting.</p>""",
        task="Build per_rat, full and results as described in the three stages, then print results.round(2). One rat never gave a usable reading, so your counts should add up to one less than the number of animals.",
        starter="""import pandas as pd

density = 1.056  # g per cubic cm

# Stage 1: per_rat


# Stage 2: full


# Stage 3: results

""",
        solution="""import pandas as pd

density = 1.056  # g per cubic cm

# Stage 1: per_rat
trials = pd.read_csv("trials.csv")
trials["force_n"] = pd.to_numeric(trials["force_n"], errors="coerce")
good = trials.dropna(subset=["force_n"])
per_rat = good.groupby("id")["force_n"].mean().reset_index()

# Stage 2: full
animals = pd.read_csv("animals.csv")
full = pd.merge(animals, per_rat, on="id", how="left", validate="one_to_one")
print("No reading:", list(full[full["force_n"].isna()]["id"]))
full["pcsa_cm2"] = full["soleus_mg"] / 1000 / (density * full["fibre_cm"])
full["tension"] = full["force_n"] / full["pcsa_cm2"]

# Stage 3: results
results = full.groupby(["sex", "group"])["tension"].agg(["count", "mean", "std"])
print(results.round(2))
""",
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
        files={
            "animals.csv": """id,sex,group,soleus_mg,fibre_cm
R-01,F,control,131.0,1.95
R-02,F,control,137.2,1.98
R-03,F,control,128.6,1.92
R-04,F,treated,118.5,1.90
R-05,F,treated,114.3,1.88
R-06,F,treated,121.6,1.93
R-07,M,control,178.4,2.10
R-08,M,control,183.0,2.12
R-09,M,control,175.7,2.08
R-10,M,treated,169.9,2.05
R-11,M,treated,174.1,2.09
R-12,M,treated,171.2,2.06
""",
            "trials.csv": """id,trial,force_n
R-01,1,1.41
R-01,2,1.45
R-02,1,1.52
R-02,2,slipped
R-02,3,1.50
R-03,1,1.38
R-04,1,1.17
R-04,2,1.15
R-04,3,1.19
R-05,1,1.08
R-05,2,
R-06,1,1.21
R-06,2,1.23
R-07,1,1.88
R-07,2,1.84
R-08,1,1.93
R-09,1,1.82
R-09,2,1.79
R-09,3,1.85
R-10,1,1.70
R-10,2,1.72
R-11,1,slipped
R-11,2,
R-12,1,1.69
R-12,2,1.73
""",
        },
    ),
]


def main():
    ids = [l["id"] for l in LESSONS]
    assert len(ids) == len(set(ids)), "duplicate lesson id"
    for l in LESSONS:
        l.setdefault("packages", [])
        l.setdefault("files", {})
    root = pathlib.Path(__file__).resolve().parent.parent
    data = {"chapters": CHAPTERS, "lessons": LESSONS}
    (root / "lessons.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {len(LESSONS)} lessons")


if __name__ == "__main__":
    main()
