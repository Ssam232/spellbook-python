"""What learners type, right and wrong, for every lesson. tests/check_lessons.py runs them all.

Each entry: lesson id, "right" or "wrong", why, the code, and for some wrong ones a piece of
the message the learner should see. Add one of each when you add or change a lesson.
"""

ATTEMPTS = [
    ("incantation", "right", "single quotes, extra words", """print('Lumos maxima')
"""),
    ("incantation", "wrong", "small letters", """print("lumos")
""", "capitals"),
    ("incantation", "wrong", "no quotes", """print(Lumos)
""", "quotes"),
    ("incantation", "wrong", "empty", "", "dark"),
    ("reagents", "right", "one line", """heart_rate, temp_c, subject = 72, 37.2, "R-07"
print("HR:", heart_rate)
"""),
    ("reagents", "wrong", "number in quotes", """heart_rate = "72"
temp_c = 37.2
subject = "R-07"
print(heart_rate)
""", "without quotes"),
    ("reagents", "wrong", "decimal", """heart_rate = 72.0
temp_c = 37.2
subject = "R-07"
print(heart_rate)
""", "whole number"),
    ("reagents", "wrong", "misspelled", """heartrate = 72
temp_c = 37.2
subject = "R-07"
""", "heartrate"),
    ("runes", "right", "kg first, no f-string", """rat = "R-07"
mass_g = 312.5
kg = round(mass_g / 1000, 2)
print("Rat", rat, "weighs", kg, "kg")
"""),
    ("runes", "wrong", "typed by hand", """rat = "R-07"
mass_g = 312.5
print("Rat R-07 weighs 0.31 kg")
""", "typed in"),
    ("runes", "wrong", "forgot the f", """rat = "R-07"
mass_g = 312.5
print("Rat {rat} weighs {mass_g/1000:.2f} kg")
""", "an f"),
    ("runes", "wrong", "still grams", """rat = "R-07"
mass_g = 312.5
print(f"Rat {rat} weighs {mass_g} kg")
""", "grams"),
    ("shelf", "right", "sorted, last one", """forces = [12.1, 13.4, 11.8, 12.9]
forces.append(14.2)
peak = sorted(forces)[-1]
print(f"peak {peak} N")
"""),
    ("shelf", "right", "reused the name max", """forces = [12.1, 13.4, 11.8, 12.9]
forces = forces + [14.2]
max = max(forces)
peak = max
print(peak)
"""),
    ("shelf", "wrong", "last, not largest", """forces = [12.1, 13.4, 11.8, 12.9]
forces.append(14.2)
peak = forces[-1]
print(peak)
""", "came last"),
    ("shelf", "wrong", "brackets forgotten", """forces = [12.1, 13.4, 11.8, 12.9]
forces.append(14.2)
peak = max
print(peak)
""", "need ()"),
    ("divination", "right", "ifs without elif", """def classify(hr):
    if hr < 60:
        return "low"
    if hr > 100:
        return "high"
    return "normal"
"""),
    ("divination", "wrong", "prints", """def classify(hr):
    if hr < 60:
        print("low")
    elif hr > 100:
        print("high")
    else:
        print("normal")
classify(72)
""", "return hands it back"),
    ("divination", "wrong", "capital", """def classify(hr):
    if hr < 60:
        return "Low"
    elif hr > 100:
        return "high"
    return "normal"
""", "'Low'"),
    ("divination", "wrong", "<= 60", """def classify(hr):
    if hr <= 60:
        return "low"
    elif hr > 100:
        return "high"
    return "normal"
""", "edges"),
    ("ritual", "right", "by position", """hr_trace = [88, 102, 97, 110, 121, 95, 101]

n_high = 0
for i in range(len(hr_trace)):
    if hr_trace[i] > 100:
        n_high = n_high + 1
print("high:", n_high)
"""),
    ("ritual", "wrong", "by hand", """hr_trace = [88, 102, 97, 110, 121, 95, 101]

n_high = 0
n_high = 4
print(n_high)
""", "for loop"),
    ("ritual", "wrong", ">= 100", """hr_trace = [88, 102, 97, 110, 121, 95, 101]

n_high = 0
for h in hr_trace:
    if h >= 100:
        n_high += 1
print(n_high)
""", "exactly 100"),
    ("ritual", "wrong", "adds the readings", """hr_trace = [88, 102, 97, 110, 121, 95, 101]

n_high = 0
for h in hr_trace:
    if h > 100:
        n_high += h
print(n_high)
""", "434"),
    ("ritual", "wrong", "loop for show", """hr_trace = [88, 102, 97, 110, 121, 95, 101]

n_high = 0
for h in hr_trace:
    pass
n_high = 4
print(n_high)
""", "follow"),
    ("spellcraft", "right", "own loop", """def mean(values):
    total = 0
    for v in values:
        total += v
    return total / len(values)
print(mean([10, 20, 30, 40]))
"""),
    ("spellcraft", "wrong", "whole-number division", """def mean(values):
    return sum(values) // len(values)
print(mean([10, 20, 30, 40]))
""", "decimals"),
    ("spellcraft", "wrong", "prints", """def mean(values):
    print(sum(values) / len(values))
mean([10, 20, 30, 40])
""", "Use return"),
    ("spellcraft", "wrong", "fixed 4", """def mean(values):
    return sum(values) / 4
print(mean([10, 20, 30, 40]))
"""),
    ("grimoire", "right", "running total", """cohort = [
    {"id": "R-01", "sex": "F", "mass_g": 270},
    {"id": "R-02", "sex": "M", "mass_g": 410},
    {"id": "R-03", "sex": "F", "mass_g": 290},
    {"id": "R-04", "sex": "M", "mass_g": 395},
    {"id": "R-05", "sex": "F", "mass_g": 310},
]

t = 0
n = 0
for rat in cohort:
    if rat["sex"] == "F":
        t += rat["mass_g"]
        n += 1
mean_f = t / n
print("F", mean_f)
"""),
    ("grimoire", "right", "comprehension", """cohort = [
    {"id": "R-01", "sex": "F", "mass_g": 270},
    {"id": "R-02", "sex": "M", "mass_g": 410},
    {"id": "R-03", "sex": "F", "mass_g": 290},
    {"id": "R-04", "sex": "M", "mass_g": 395},
    {"id": "R-05", "sex": "F", "mass_g": 310},
]

f = [r["mass_g"] for r in cohort if r["sex"] == "F"]
mean_f = sum(f) / len(f)
print(mean_f)
"""),
    ("grimoire", "wrong", "everyone", """cohort = [
    {"id": "R-01", "sex": "F", "mass_g": 270},
    {"id": "R-02", "sex": "M", "mass_g": 410},
    {"id": "R-03", "sex": "F", "mass_g": 290},
    {"id": "R-04", "sex": "M", "mass_g": 395},
    {"id": "R-05", "sex": "F", "mass_g": 310},
]

mean_f = sum([r["mass_g"] for r in cohort]) / 5
print(mean_f)
""", "all five"),
    ("grimoire", "wrong", "typed", """cohort = [
    {"id": "R-01", "sex": "F", "mass_g": 270},
    {"id": "R-02", "sex": "M", "mass_g": 410},
    {"id": "R-03", "sex": "F", "mass_g": 290},
    {"id": "R-04", "sex": "M", "mass_g": 395},
    {"id": "R-05", "sex": "F", "mass_g": 310},
]

mean_f = (270 + 290 + 310) / 3
print(mean_f)
""", "stays 290"),
    ("condensing", "right", "other names", """rats = [
    {"id": "R-01", "mass_g": 270.0, "force_n": 1.35},
    {"id": "R-02", "mass_g": 410.0, "force_n": 1.64},
    {"id": "R-03", "mass_g": 300.0, "force_n": 1.50},
    {"id": "R-04", "mass_g": 400.0, "force_n": 1.80},
]

ids = [rat["id"] for rat in rats if rat["mass_g"] > 300]
rel = [rat["force_n"] / rat["mass_g"] for rat in rats]
print(ids, rel)
"""),
    ("condensing", "wrong", ">=", """rats = [
    {"id": "R-01", "mass_g": 270.0, "force_n": 1.35},
    {"id": "R-02", "mass_g": 410.0, "force_n": 1.64},
    {"id": "R-03", "mass_g": 300.0, "force_n": 1.50},
    {"id": "R-04", "mass_g": 400.0, "force_n": 1.80},
]

ids = [r["id"] for r in rats if r["mass_g"] >= 300]
rel = [r["force_n"] / r["mass_g"] for r in rats]
print(ids, rel)
""", "exactly 300"),
    ("condensing", "wrong", "round brackets", """rats = [
    {"id": "R-01", "mass_g": 270.0, "force_n": 1.35},
    {"id": "R-02", "mass_g": 410.0, "force_n": 1.64},
    {"id": "R-03", "mass_g": 300.0, "force_n": 1.50},
    {"id": "R-04", "mass_g": 400.0, "force_n": 1.80},
]

ids = [r["id"] for r in rats if r["mass_g"] > 300]
rel = (r["force_n"] / r["mass_g"] for r in rats)
print(ids, rel)
""", "Square"),
    ("condensing", "wrong", "filtered both", """rats = [
    {"id": "R-01", "mass_g": 270.0, "force_n": 1.35},
    {"id": "R-02", "mass_g": 410.0, "force_n": 1.64},
    {"id": "R-03", "mass_g": 300.0, "force_n": 1.50},
    {"id": "R-04", "mass_g": 400.0, "force_n": 1.80},
]

big = [r for r in rats if r["mass_g"] > 300]
ids = [r["id"] for r in big]
rel = [r["force_n"] / r["mass_g"] for r in big]
print(ids, rel)
""", "every rat"),
    ("countercurse", "right", "plain loop, != None, ch2 style, prints each step", """raw = ["12.5", "13.1", "N/A", "", "12.9", "err"]

def to_float(text):
    try:
        return float(text)
    except ValueError:
        return None

clean = []
for t in raw:
    print("reading", t)
    if to_float(t) != None:
        clean.append(to_float(t))
print("clean:", clean)
"""),
    ("countercurse", "right", "x set in try/except, return at end (copied from the lesson)", """raw = ["12.5", "13.1", "N/A", "", "12.9", "err"]

def to_float(text):
    try:
        x = float(text)
    except ValueError:
        x = None
    return x

clean = []
for t in raw:
    v = to_float(t)
    if v == None:
        continue
    clean.append(v)
print(clean)
"""),
    ("countercurse", "wrong", 'returns the text "None"', """raw = ["12.5", "13.1", "N/A", "", "12.9", "err"]

def to_float(text):
    try:
        return float(text)
    except ValueError:
        return "None"

clean = []
for t in raw:
    v = to_float(t)
    if v != "None":
        clean.append(v)
print(clean)
"""),
    ("countercurse", "wrong", "clean typed in by hand", """raw = ["12.5", "13.1", "N/A", "", "12.9", "err"]

def to_float(text):
    try:
        return float(text)
    except ValueError:
        return None

clean = [12.5, 13.1, 12.9]
print(clean)
"""),
    ("countercurse", "wrong", "bare except, which the lesson says never to use", """raw = ["12.5", "13.1", "N/A", "", "12.9", "err"]

def to_float(text):
    try:
        return float(text)
    except:
        return None

clean = []
for t in raw:
    v = to_float(t)
    if v is not None:
        clean.append(v)
print(clean)
"""),
    ("countercurse", "wrong", "if v: throws away a real 0 reading (lucky)", """raw = ["12.5", "13.1", "N/A", "", "12.9", "err"]

def to_float(text):
    try:
        return float(text)
    except ValueError:
        return None

clean = []
for t in raw:
    v = to_float(t)
    if v:
        clean.append(v)
print(clean)
"""),
    ("appraisal", "right", "len(x) + 1 - w, call deleted", """def moving_average(x, w=3):
    out = []
    for i in range(len(x) + 1 - w):
        out.append(sum(x[i:i + w]) / w)
    return out


"""),
    ("appraisal", "right", "while loop rewrite", """def moving_average(x, w=3):
    out = []
    i = 0
    while i + w <= len(x):
        out.append(sum(x[i:i + w]) / w)
        i += 1
    return out

print(moving_average([1, 2, 3, 4, 5]))  # should be [2.0, 3.0, 4.0]
"""),
    ("appraisal", "wrong", "range(len(x) - 2): fits only w=3", """def moving_average(x, w=3):
    out = []
    for i in range(len(x) - 2):
        out.append(sum(x[i:i + w]) / w)
    return out

print(moving_average([1, 2, 3, 4, 5]))  # should be [2.0, 3.0, 4.0]
"""),
    ("appraisal", "wrong", "tacks the last window on after the loop (wrong for short lists)", """def moving_average(x, w=3):
    out = []
    for i in range(len(x) - w):
        out.append(sum(x[i:i + w]) / w)
    out.append(sum(x[-w:]) / w)
    return out

print(moving_average([1, 2, 3, 4, 5]))  # should be [2.0, 3.0, 4.0]
"""),
    ("numpy", "right", "np. functions", """import numpy as np

force = np.array([2.1, 3.0, 18.4, 47.9, 63.2, 71.5, 68.0, 52.3, 30.1, 4.2])

f_mean = np.mean(force)
f_peak = np.max(force)
n_active = np.sum(force > 50)
print(f_mean, f_peak, n_active)
"""),
    ("numpy", "right", "count_nonzero and a named mask", """import numpy as np

force = np.array([2.1, 3.0, 18.4, 47.9, 63.2, 71.5, 68.0, 52.3, 30.1, 4.2])

active = force > 50
f_mean = np.average(force)
f_peak = np.amax(force)
n_active = np.count_nonzero(active)
print(active)
"""),
    ("numpy", "wrong", "mask kept, never counted", """import numpy as np

force = np.array([2.1, 3.0, 18.4, 47.9, 63.2, 71.5, 68.0, 52.3, 30.1, 4.2])

f_mean = force.mean()
f_peak = force.max()
n_active = force > 50
print(n_active)
"""),
    ("numpy", "wrong", "forgot the brackets on mean", """import numpy as np

force = np.array([2.1, 3.0, 18.4, 47.9, 63.2, 71.5, 68.0, 52.3, 30.1, 4.2])

f_mean = force.mean
f_peak = force.max()
n_active = len(force[force > 50])
"""),
    ("numpy", "wrong", ">= 50 (lucky: no sample is exactly 50)", """import numpy as np

force = np.array([2.1, 3.0, 18.4, 47.9, 63.2, 71.5, 68.0, 52.3, 30.1, 4.2])

f_mean = force.mean()
f_peak = force.max()
n_active = (force >= 50).sum()
"""),
    ("numpy", "wrong", "looped, though the task says no loops", """import numpy as np

force = np.array([2.1, 3.0, 18.4, 47.9, 63.2, 71.5, 68.0, 52.3, 30.1, 4.2])

f_mean = force.mean()
f_peak = force.max()
n_active = 0
for f in force:
    if f > 50:
        n_active += 1
print(n_active)
"""),
    ("vigil", "right", "for over range + break", """force = [1.2, 1.5, 1.1, 4.8, 12.6, 25.3, 40.1, 38.7, 22.0, 3.1]

for i in range(len(force)):
    if force[i] > 20:
        onset = i
        break
print('onset is', onset)
"""),
    ("vigil", "right", "while the force is still low", """force = [1.2, 1.5, 1.1, 4.8, 12.6, 25.3, 40.1, 38.7, 22.0, 3.1]

onset = 0
while force[onset] <= 20:
    onset += 1
print(onset)
"""),
    ("vigil", "wrong", "onset = 5 by eye, no loop", """force = [1.2, 1.5, 1.1, 4.8, 12.6, 25.3, 40.1, 38.7, 22.0, 3.1]

onset = 5
print(onset)
"""),
    ("vigil", "wrong", ">= 20 (lucky)", """force = [1.2, 1.5, 1.1, 4.8, 12.6, 25.3, 40.1, 38.7, 22.0, 3.1]

i = 0
while i < len(force):
    if force[i] >= 20:
        break
    i += 1
onset = i
print(onset)
"""),
    ("vigil", "wrong", "forgot to print onset, printed the trace", """force = [1.2, 1.5, 1.1, 4.8, 12.6, 25.3, 40.1, 38.7, 22.0, 3.1]

print(force)
i = 0
while i < len(force):
    if force[i] > 20:
        break
    i += 1
onset = i
"""),
    ("scrollreader", "right", "read all rows first, convert after", """import csv, io

DATA = \"\"\"id,sex,mass_g
R-01,F,270
R-02,M,410
R-03,F,292.5
R-04,M,398
\"\"\"

rats = list(csv.DictReader(io.StringIO(DATA)))
for r in rats:
    r["mass_g"] = float(r["mass_g"])
print(len(rats), "rats")
"""),
    ("scrollreader", "right", "comprehension", """import csv, io

DATA = \"\"\"id,sex,mass_g
R-01,F,270
R-02,M,410
R-03,F,292.5
R-04,M,398
\"\"\"

rats = [{"id": r["id"], "sex": r["sex"], "mass_g": float(r["mass_g"])} for r in csv.DictReader(io.StringIO(DATA))]
print(f"{len(rats)} rats")
"""),
    ("scrollreader", "wrong", "printed the list, not how many", """import csv, io

DATA = \"\"\"id,sex,mass_g
R-01,F,270
R-02,M,410
R-03,F,292.5
R-04,M,398
\"\"\"

rats = []
for row in csv.DictReader(io.StringIO(DATA)):
    row["mass_g"] = float(row["mass_g"])
    rats.append(row)
print(rats)
"""),
    ("scrollreader", "wrong", "collected only the masses", """import csv, io

DATA = \"\"\"id,sex,mass_g
R-01,F,270
R-02,M,410
R-03,F,292.5
R-04,M,398
\"\"\"

rats = []
for row in csv.DictReader(io.StringIO(DATA)):
    rats.append(float(row["mass_g"]))
print(len(rats))
"""),
    ("scrollreader", "wrong", "converted to kg but still called mass_g", """import csv, io

DATA = \"\"\"id,sex,mass_g
R-01,F,270
R-02,M,410
R-03,F,292.5
R-04,M,398
\"\"\"

rats = []
for row in csv.DictReader(io.StringIO(DATA)):
    row["mass_g"] = float(row["mass_g"]) / 1000
    rats.append(row)
print(len(rats))
"""),
    ("ordering", "right", "minus sign instead of reverse", """rats = [
    {"id": "R-01", "mass_g": 270.0},
    {"id": "R-02", "mass_g": 410.0},
    {"id": "R-03", "mass_g": 292.5},
    {"id": "R-04", "mass_g": 398.0},
]

heaviest = sorted(rats, key=lambda rat: -rat['mass_g'])
print('Heaviest:', heaviest[0]['id'])
"""),
    ("ordering", "right", "sort then reverse()", """rats = [
    {"id": "R-01", "mass_g": 270.0},
    {"id": "R-02", "mass_g": 410.0},
    {"id": "R-03", "mass_g": 292.5},
    {"id": "R-04", "mass_g": 398.0},
]

heaviest = sorted(rats, key=lambda r: r["mass_g"])
heaviest.reverse()
print(heaviest[0]["id"])
"""),
    ("ordering", "wrong", "heaviest = rats.sort(...): None, print not written yet", """rats = [
    {"id": "R-01", "mass_g": 270.0},
    {"id": "R-02", "mass_g": 410.0},
    {"id": "R-03", "mass_g": 292.5},
    {"id": "R-04", "mass_g": 398.0},
]

heaviest = rats.sort(key=lambda r: r["mass_g"], reverse=True)
"""),
    ("ordering", "wrong", "max(): one rat, not the sorted list", """rats = [
    {"id": "R-01", "mass_g": 270.0},
    {"id": "R-02", "mass_g": 410.0},
    {"id": "R-03", "mass_g": 292.5},
    {"id": "R-04", "mass_g": 398.0},
]

heaviest = max(rats, key=lambda r: r["mass_g"])
print(heaviest["id"])
"""),
    ("ordering", "wrong", "order typed in by eye", """rats = [
    {"id": "R-01", "mass_g": 270.0},
    {"id": "R-02", "mass_g": 410.0},
    {"id": "R-03", "mass_g": 292.5},
    {"id": "R-04", "mass_g": 398.0},
]

heaviest = [rats[1], rats[3], rats[2], rats[0]]
print(heaviest[0]["id"])
"""),
    ("sortingritual", "right", "setdefault then .items()", """rats = [
    {"id": "R-01", "sex": "F", "mass_g": 270.0},
    {"id": "R-02", "sex": "M", "mass_g": 410.0},
    {"id": "R-03", "sex": "F", "mass_g": 290.0},
    {"id": "R-04", "sex": "M", "mass_g": 390.0},
    {"id": "R-05", "sex": "F", "mass_g": 310.0},
]

groups = {}
for r in rats:
    groups.setdefault(r["sex"], []).append(r["mass_g"])
means = {k: sum(v) / len(v) for k, v in groups.items()}
print("Means:", means)
"""),
    ("sortingritual", "right", "if not in, then mean function from chapter 2", """rats = [
    {"id": "R-01", "sex": "F", "mass_g": 270.0},
    {"id": "R-02", "sex": "M", "mass_g": 410.0},
    {"id": "R-03", "sex": "F", "mass_g": 290.0},
    {"id": "R-04", "sex": "M", "mass_g": 390.0},
    {"id": "R-05", "sex": "F", "mass_g": 310.0},
]

def mean(values):
    return sum(values) / len(values)

groups = {}
for r in rats:
    if r["sex"] not in groups:
        groups[r["sex"]] = []
    groups[r["sex"]].append(r["mass_g"])
means = {}
means["F"] = mean(groups["F"])
means["M"] = mean(groups["M"])
print(means)
"""),
    ("sortingritual", "wrong", "forgot to print", """rats = [
    {"id": "R-01", "sex": "F", "mass_g": 270.0},
    {"id": "R-02", "sex": "M", "mass_g": 410.0},
    {"id": "R-03", "sex": "F", "mass_g": 290.0},
    {"id": "R-04", "sex": "M", "mass_g": 390.0},
    {"id": "R-05", "sex": "F", "mass_g": 310.0},
]

groups = {}
for r in rats:
    groups.setdefault(r["sex"], []).append(r["mass_g"])
means = {}
for sex in groups:
    means[sex] = sum(groups[sex]) / len(groups[sex])
"""),
    ("sortingritual", "wrong", "stopped at the lists: means = groups", """rats = [
    {"id": "R-01", "sex": "F", "mass_g": 270.0},
    {"id": "R-02", "sex": "M", "mass_g": 410.0},
    {"id": "R-03", "sex": "F", "mass_g": 290.0},
    {"id": "R-04", "sex": "M", "mass_g": 390.0},
    {"id": "R-05", "sex": "F", "mass_g": 310.0},
]

groups = {}
for r in rats:
    groups.setdefault(r["sex"], []).append(r["mass_g"])
means = groups
print(means)
"""),
    ("sortingritual", "wrong", "median, not mean (lucky)", """rats = [
    {"id": "R-01", "sex": "F", "mass_g": 270.0},
    {"id": "R-02", "sex": "M", "mass_g": 410.0},
    {"id": "R-03", "sex": "F", "mass_g": 290.0},
    {"id": "R-04", "sex": "M", "mass_g": 390.0},
    {"id": "R-05", "sex": "F", "mass_g": 310.0},
]

from statistics import median
groups = {}
for r in rats:
    groups.setdefault(r["sex"], []).append(r["mass_g"])
means = {}
for sex in groups:
    means[sex] = median(groups[sex])
print(means)
"""),
    ("familiar", "right", "extra method, keyword arguments, formatted print", """class Muscle:
    def __init__(self, name, peak_force_n):
        self.name = name
        self.peak_force_n = peak_force_n

    def label(self):
        return f"{self.name}: {self.peak_force_n} N"

    def specific_tension(self, csa_cm2):
        tension = self.peak_force_n / csa_cm2
        return tension

soleus = Muscle(name='soleus', peak_force_n=2.4)
print(soleus.label())
print(f'{soleus.specific_tension(csa_cm2=0.08):.1f} N/cm2')
"""),
    ("familiar", "right", "different parameter names, attributes as asked", """class Muscle():
    def __init__(self, n, force):
        self.name = n
        self.peak_force_n = force

    def specific_tension(self, area):
        return self.peak_force_n / area

soleus = Muscle("soleus", 2.4)
print(soleus.specific_tension(0.08))
"""),
    ("familiar", "wrong", "prints instead of returning", """class Muscle:
    def __init__(self, name, peak_force_n):
        self.name = name
        self.peak_force_n = peak_force_n

    def specific_tension(self, csa_cm2):
        print(self.peak_force_n / csa_cm2)

soleus = Muscle("soleus", 2.4)
print(soleus.specific_tension(0.08))
"""),
    ("familiar", "wrong", "missing self, not called yet", """class Muscle:
    def __init__(self, name, peak_force_n):
        self.name = name
        self.peak_force_n = peak_force_n

    def specific_tension(csa_cm2):
        return self.peak_force_n / csa_cm2
"""),
    ("familiar", "wrong", "always returns 30.0", """class Muscle:
    def __init__(self, name, peak_force_n):
        self.name = name
        self.peak_force_n = peak_force_n

    def specific_tension(self, csa_cm2):
        return 30.0

soleus = Muscle("soleus", 2.4)
print(soleus.specific_tension(0.08))
"""),
    ("familiar", "wrong", "attribute called force", """class Muscle:
    def __init__(self, name, force):
        self.name = name
        self.force = force

    def specific_tension(self, csa_cm2):
        return self.force / csa_cm2

soleus = Muscle("soleus", 2.4)
print(soleus.specific_tension(0.08))
"""),
    ("ledger", "right", "shape and info", """import pandas as pd
df = pd.read_csv("rats.csv")
n_rats = df.shape[0]
mean_mg = df.soleus_mg.mean()
df.info()
"""),
    ("ledger", "wrong", "whole column", """import pandas as pd
df = pd.read_csv("rats.csv")
n_rats = len(df)
mean_mg = df["soleus_mg"]
print(df.dtypes)
""", "one number"),
    ("ledger", "wrong", "brackets forgotten", """import pandas as pd
df = pd.read_csv("rats.csv")
n_rats = len(df)
mean_mg = df["soleus_mg"].mean
print(df.dtypes)
""", "need ()"),
    ("ledger", "right", "saved answer from before the files moved", """import io
import pandas as pd

DATA = \"\"\"id,sex,group,body_g,soleus_mg
R-01,F,control,268,131.0
R-02,F,treated,274,118.5
R-03,F,control,281,137.2
R-04,M,control,402,178.4
R-05,M,treated,395,169.9
R-06,M,treated,411,174.1
\"\"\"

df = pd.read_csv(io.StringIO(DATA))
n_rats = len(df)
mean_mg = df["soleus_mg"].mean()
print(n_rats, mean_mg)
print(df.dtypes)
"""),
    ("sieve", "right", "query", """import pandas as pd

df = pd.read_csv("rats.csv")

tf = df.query("sex == 'F' and group == 'treated'")
tf_mean = tf.soleus_mg.mean()
print(round(tf_mean, 1))
"""),
    ("sieve", "wrong", "and", """import pandas as pd

df = pd.read_csv("rats.csv")

tf = df[(df["sex"] == "F") and (df["group"] == "treated")]
""", "whole column"),
    ("sieve", "wrong", "no brackets", """import pandas as pd

df = pd.read_csv("rats.csv")

tf = df[df["sex"] == "F" & df["group"] == "treated"]
""", "brackets around each"),
    ("sieve", "wrong", "or", """import pandas as pd

df = pd.read_csv("rats.csv")

tf = df[(df["sex"] == "F") | (df["group"] == "treated")]
tf_mean = tf["soleus_mg"].mean()
print(tf_mean)
""", "both at once"),
    ("transmute", "right", "assign", """import pandas as pd

df = pd.read_csv("soleus.csv")
density = 1.056  # g per cubic cm

df = df.assign(pcsa_cm2=df.soleus_mg / 1000 / density / df.fibre_cm)
df["tension"] = df.force_n / df.pcsa_cm2
print(df.round(3))
"""),
    ("transmute", "wrong", "milligrams", """import pandas as pd

df = pd.read_csv("soleus.csv")
density = 1.056  # g per cubic cm

df["pcsa_cm2"] = df["soleus_mg"] / (density * df["fibre_cm"])
df["tension"] = df["force_n"] / df["pcsa_cm2"]
print(df)
""", "milligrams"),
    ("phantoms", "right", "notna", """import pandas as pd

df = pd.read_csv("forces.csv")
print(df)

df["force_n"] = pd.to_numeric(df["force_n"], errors="coerce")
n_missing = int(df.force_n.isnull().sum())
clean = df[df["force_n"].notna()]
print(n_missing, clean.force_n.mean())
"""),
    ("phantoms", "wrong", "zeros", """import pandas as pd

df = pd.read_csv("forces.csv")
print(df)

df["force_n"] = pd.to_numeric(df["force_n"], errors="coerce").fillna(0)
n_missing = 3
clean = df
print(n_missing)
""", "zero"),
    ("phantoms", "wrong", "dropped R-05", """import pandas as pd

df = pd.read_csv("forces.csv")
print(df)

df["force_n"] = pd.to_numeric(df["force_n"], errors="coerce")
n_missing = df["force_n"].isna().sum()
clean = df.dropna()
print(n_missing, clean["force_n"].mean())
""", "R-05"),
    ("phantoms", "wrong", "inplace", """import pandas as pd

df = pd.read_csv("forces.csv")
print(df)

df["force_n"] = pd.to_numeric(df["force_n"], errors="coerce")
n_missing = df["force_n"].isna().sum()
clean = df.dropna(subset=["force_n"], inplace=True)
""", "inplace"),
    ("gathering", "right", "named columns and .sem()", """import pandas as pd

df = pd.read_csv("tension.csv")

g = df.groupby(["sex", "group"])["tension"]
summary = g.agg(count="count", mean="mean", std="std")
summary["sem"] = g.sem()
print(summary.round(2))
"""),
    ("gathering", "wrong", "sex only", """import pandas as pd

df = pd.read_csv("tension.csv")

summary = df.groupby("sex")["tension"].agg(["count", "mean", "std"])
print(summary)
""", "both sex and group"),
    ("echoes", "right", "as_index=False", """import pandas as pd

trials = pd.read_csv("trials.csv")

# The tempting way, for comparison:
print(len(trials), "rows")
print(trials.groupby("sex")["force_n"].mean())

per_rat = trials.groupby(["id", "sex"], as_index=False)["force_n"].mean()
by_sex = per_rat.groupby("sex").force_n.mean()
print(len(per_rat), by_sex)
"""),
    ("echoes", "wrong", "trials, not rats", """import pandas as pd

trials = pd.read_csv("trials.csv")

# The tempting way, for comparison:
print(len(trials), "rows")
print(trials.groupby("sex")["force_n"].mean())

per_rat = trials.groupby(["id", "sex"])["force_n"].mean().reset_index()
by_sex = trials.groupby("sex")["force_n"].mean()
print(len(per_rat), by_sex)
""", "five votes"),
    ("binding", "right", "method form", """import pandas as pd

animals = pd.read_csv("animals.csv")
forces = pd.read_csv("forces.csv")

full = animals.merge(forces, how="left", on="id")
missing = full.loc[full.force_n.isna(), "id"].tolist()
print(missing)
"""),
    ("binding", "wrong", "inner", """import pandas as pd

animals = pd.read_csv("animals.csv")
forces = pd.read_csv("forces.csv")

full = pd.merge(animals, forces, on="id")
missing = []
print(missing)
""", "Only 4"),
]
