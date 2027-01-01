"""Runs a learner's spell and then its hidden check.

js/py-worker.js loads this file in the browser and tests/check_lessons.py imports
it in CI, so a spell is judged the same way in both places.

run(code, check, files) puts the lesson's files in the current folder and returns a dict:
  out      everything the spell printed
  error    the red text when the spell crashed (only the learner's own lines), else None
  help     the same crash in plain words, with its line number
  passed   True, False, or None when there is no check (the Sandbox)
  message  what the check says when the task isn't met yet
  figures  PNG data URLs of any matplotlib figures the spell drew

What a check can use, besides the learner's own names:
  __out__, __src__             the printed text and the learner's source
  miss(msg)                    say what to do next and stop
  have(name)                   the value of a name, or a miss if it doesn't exist
  number(name, want)           one number close to want, with a reason for each way it can go wrong
  gives(call, want)            what an expression such as "mean([1, 2])" returns
  printed(x, msg)              x was printed (numbers are matched by value, text as is)
  again(old, new)              run the spell once more with one piece of its source (or of one of
                               the lesson's files) swapped, to see whether the answer follows the
                               data. Gives the new names, or None if old isn't there.
  uses("For"), calls("sorted") what the learner's code contains
  axes()                       every set of axes the spell drew
"""

import ast
import base64
import builtins
import contextlib
import difflib
import io
import linecache
import math
import numbers
import pathlib
import re
import sys
import traceback
import warnings

SPELL = "<your spell>"
MAX_OUT = 20000


class _Scroll(io.StringIO):
    """Printed text, cut off before a runaway print can freeze the page."""

    full = False

    def write(self, s):
        room = MAX_OUT - self.tell()
        if room <= 0:
            self.full = True
            return len(s)
        super().write(s[:room])
        self.full = self.full or len(s) > room
        return len(s)

    def text(self):
        return self.getvalue() + ("\n… the scroll is full, so the rest was left out." if self.full else "")


def _place(files):
    for name, text in (files or {}).items():
        pathlib.Path(name).parent.mkdir(parents=True, exist_ok=True)
        pathlib.Path(name).write_text(text, encoding="utf-8")


def _execute(code, namespace):
    scroll = _Scroll()
    with warnings.catch_warnings(), contextlib.redirect_stdout(scroll), contextlib.redirect_stderr(scroll):
        # the page shows figures by itself, so plt.show() has nothing to do
        warnings.filterwarnings("ignore", message=".*non-interactive.*")
        try:
            exec(compile(code, SPELL, "exec"), namespace)
        except BaseException as e:  # exit() and friends must not kill the worker
            return scroll.text(), e
    return scroll.text(), None


# ---------------------------------------------------------------- errors
def _red_text(exc):
    te = traceback.TracebackException(type(exc), exc, exc.__traceback__)
    te.__cause__ = te.__context__ = None
    if te.stack:  # only the learner's own lines: pandas alone can add thirty
        te.stack = traceback.StackSummary.from_list([f for f in te.stack if f.filename == SPELL])
    return "".join(te.format())


def _line_of(exc):
    if isinstance(exc, SyntaxError):
        return exc.lineno if exc.filename == SPELL else None
    lines = [n for f, n in traceback.walk_tb(exc.__traceback__) if f.f_code.co_filename == SPELL]
    return lines[-1] if lines else None


def _closest(word, options):
    found = difflib.get_close_matches(str(word), [str(o) for o in options], n=1, cutoff=0.6)
    return found[0] if found else None


def _labels(ns):
    """Every column name and dictionary key the learner has in hand."""
    seen = []
    for name, v in ns.items():
        if name.startswith("__"):
            continue
        if hasattr(v, "columns"):
            seen += list(v.columns)
        elif isinstance(v, dict):
            seen += list(v)
        elif isinstance(v, list) and v and isinstance(v[0], dict):
            seen += list(v[0])
    return seen


def _explain_syntax(exc):
    msg = exc.msg or ""
    if "never closed" in msg:
        return f"the bracket {msg.split()[0]} is opened here and never closed."
    if "unterminated" in msg:
        return "a quote is opened here and never closed."
    if "expected ':'" in msg:
        return "a line that starts with if, for, while, def or class has to end with a colon."
    if "expected an indented block" in msg:
        return "the line above ends with a colon, so this one has to be pushed in by 4 spaces."
    if "unindent" in msg or "unexpected indent" in msg or "inconsistent use of tabs" in msg:
        return "the spaces at the start don't line up with the lines around it."
    if "invalid character" in msg or "invalid non-printable" in msg:
        return "there's a character Python can't read, often a curly quote or a long dash. Type it again."
    if "'=='" in msg or "cannot assign to comparison" in msg:
        return "one = stores a value. To compare two things, use ==."
    if "Missing parentheses in call to 'print'" in msg:
        return "print needs brackets around what it prints."
    if "forgot a comma" in msg:
        return "something is missing between two values, maybe a comma."
    if "outside function" in msg or "outside loop" in msg:
        return f"{msg}. Check how far in this line starts."
    return f"Python can't read this line ({msg}). Look just before the little arrow."


def explain(exc, ns=None):
    """One crash in plain words, for someone who has just met Python."""
    ns = ns or {}
    msg = str(exc)
    line = _line_of(exc)
    here = (ns.get("__src__") or "").splitlines()[line - 1:line] if line else []
    if isinstance(exc, SyntaxError):
        say = _explain_syntax(exc)
    elif here and "input(" in here[0] and isinstance(exc, (EOFError, OSError, ValueError)):
        say = "input() can't ask questions on this page. Put the value straight into a variable instead."
    elif isinstance(exc, UnboundLocalError):
        say = f"{exc.name} is used inside the function before it has a value there."
    elif isinstance(exc, NameError):
        known = [n for n in ns if not n.startswith("__")] + dir(builtins)
        near = _closest(exc.name, known)
        say = f"Python doesn't know the name {exc.name}. " + (
            f"Did you mean {near}?" if near and near != exc.name else "If it's text, put quotes around it. If it's a label, make it first.")
    elif isinstance(exc, ModuleNotFoundError):
        say = f"there's no library called {exc.name} here. Check the spelling."
    elif isinstance(exc, ImportError):
        say = f"{msg}. Check the spelling."
    elif isinstance(exc, FileNotFoundError):
        say = f"there's no file called {exc.filename!r} here. In the Sandbox, add yours with Open a file."
    elif isinstance(exc, KeyError):
        key = exc.args[0] if exc.args else ""
        near = _closest(key, _labels(ns)) if isinstance(key, str) else None
        say = f"nothing is called {key!r} there. " + (
            f"Did you mean {near!r}?" if near else "Check the spelling and the capitals.")
    elif isinstance(exc, IndexError):
        say = "you asked for an item past the end. Counting starts at 0, so 4 items have the numbers 0 to 3."
    elif isinstance(exc, AttributeError):
        obj, name = getattr(exc, "obj", None), getattr(exc, "name", "")
        if obj is None and "NoneType" in msg:
            say = f"what comes before .{name} is None, so it's empty. A spell that changes a list in place, like .append() or .sort(), gives back None."
        elif hasattr(obj, "columns"):
            near = _closest(name, list(obj.columns) + [a for a in dir(obj) if not a.startswith("_")])
            say = f"this table has no column or command called {name}." + (f" Did you mean {near}?" if near else "")
        else:
            near = _closest(name, [a for a in dir(obj) if not a.startswith("_")])
            kind = "text" if isinstance(obj, str) else f"a {type(obj).__name__}"
            say = f"{kind} has no .{name}." + (f" Did you mean .{near}?" if near else " Check the spelling.")
    elif isinstance(exc, ZeroDivisionError):
        say = "you divided by zero. Is a count or a list empty?"
    elif isinstance(exc, RecursionError):
        say = "a function keeps calling itself and never stops."
    elif isinstance(exc, TypeError):
        covered = [n for n in ("sum", "max", "min", "len", "list", "round", "print", "sorted", "range", "str") if n in ns]
        if "not callable" in msg and covered:
            say = f"you used the name {covered[0]} for a value, so Python's own {covered[0]}() is hidden. Give yours another name."
        elif "not callable" in msg:
            say = "something here has () after it but isn't a function. Is a comma or an operator missing?"
        elif "NoneType" in msg:
            say = "one of these values is None, so it's empty. That happens when a function prints its answer instead of returning it."
        elif "concatenate" in msg or ("unsupported operand" in msg and "'str'" in msg):
            say = "text and numbers are mixed here. Turn the text into a number with float(...), or print both with an f-string."
        elif "not supported between" in msg and "'str'" in msg:
            say = "you're comparing text with a number. Turn the text into a number with float(...) first."
        elif "missing" in msg and "argument" in msg:
            say = f"that call is missing an input: {msg.split(': ', 1)[-1]}."
        elif "positional argument" in msg and "given" in msg:
            say = "that call got more inputs than the function takes. In a class, is self the first input of the method?"
        elif "rand_" in msg or "ror_" in msg:
            say = "& and | grab their neighbours before > or == gets a turn. Put brackets around each condition."
        elif "not subscriptable" in msg:
            say = "square brackets only work on things that hold items, like a list, a dictionary or a table."
        else:
            say = f"a value here is the wrong kind: {msg}."
    elif isinstance(exc, ValueError):
        if "truth value" in msg:
            say = "and, or and if want one True or False, and this is a whole column of them. Join conditions with & or |, each in its own brackets."
        elif "could not convert string to float" in msg:
            say = f"float() can't read {msg.split(': ', 1)[-1]} as a number."
        elif "invalid literal for int()" in msg:
            say = f"int() can't read {msg.split(': ', 1)[-1]} as a whole number. float() reads decimals."
        else:
            say = f"{msg}."
    elif isinstance(exc, SystemExit):
        return "The spell stopped itself with exit(). Take that line out."
    else:
        say = f"{type(exc).__name__}: {msg}"
    say = re.sub(r"\.\.$", ".", say)
    return f"Line {line}: {say}" if line else say[:1].upper() + say[1:]


# ---------------------------------------------------------------- what checks can use
def _show(v):
    if isinstance(v, numbers.Number) and not isinstance(v, (bool, numbers.Integral)):
        v = float(f"{float(v):.5g}")
    elif hasattr(v, "item") and getattr(v, "ndim", 1) == 0:
        v = v.item()
    s = repr(v)
    return s if len(s) <= 60 else s[:57] + "..."


def _is_number(v):
    return isinstance(v, numbers.Number) and not isinstance(v, bool) or type(v).__module__ == "numpy" and getattr(v, "ndim", 1) == 0 and getattr(v, "dtype", None) is not None and v.dtype.kind in "iuf"


def _same(got, want, tol):
    if _is_number(want):
        return _is_number(got) and not math.isnan(float(got)) and abs(float(got) - float(want)) <= tol
    if isinstance(want, (list, tuple)):
        try:
            return not isinstance(got, (str, dict)) and len(got) == len(want) and all(_same(g, w, tol) for g, w in zip(got, want))
        except TypeError:
            return False
    if want is None or isinstance(want, bool):
        return got is want
    try:
        return bool(got == want)
    except ValueError:
        return False


def _kit(ns, src, out, files):
    def miss(msg):
        raise AssertionError(msg)

    def have(name, msg=None):
        if name not in ns:
            near = _closest(name, [n for n in ns if not n.startswith("__")])
            miss(msg or (f"I can't find {name}, but there is a {near}. Is that the same flask with a different label?" if near
                         else f"I can't find {name} yet. Make it with {name} = ..."))
        return ns[name]

    def number(name, want, msg=None, tol=1e-6):
        v = have(name)
        if v is None:
            miss(f"{name} is None, which means empty. Did a function print its answer instead of returning it?")
        if v is ...:
            miss(f"{name} still holds the ... placeholder. Put your answer there.")
        if callable(v):
            miss(f"{name} holds the command itself, not its answer. Commands need () at the end to run.")
        if isinstance(v, str):
            miss(f"{name} is text, {_show(v)}. Numbers go without quotes.")
        if not _is_number(v):
            try:
                n = len(v)
            except TypeError:
                n = None
            miss(f"{name} holds {n} values. It should be one number." if n is not None and n != 1
                 else f"{name} should be a plain number. Right now it's {_show(v)}.")
        if not _same(v, want, tol):
            miss(msg or f"{name} is {_show(v)}, and that's not it yet.")
        return v

    def gives(call, want, msg=None, tol=1e-9):
        name = re.match(r"\w+", call).group()
        if name in ns or "." not in call:
            have(name, f"I can't find {name} yet. Write it with def {name}(...):")
        quiet = _Scroll()
        try:
            with contextlib.redirect_stdout(quiet):
                got = eval(call, dict(ns))
        except Exception as e:
            miss(f"{call} backfired. " + explain(e, ns))
        if got is None and want is not None:
            miss(f"{call} gives back None. " + ("print shows the answer, return hands it back. Use return." if quiet.getvalue()
                                                else "Does every path through it end in a return?"))
        if got is ...:
            miss(f"{name} still holds the ... placeholder. Put your own lines there.")
        if not _same(got, want, tol):
            miss(msg or f"{call} gives {_show(got)}. It should give {_show(want)}.")
        return got

    def printed(x, msg, tol=None):
        if isinstance(x, str):
            ok = x in out
        else:
            tol = 1e-6 if tol is None else tol
            ok = any(abs(float(t) - float(x)) <= tol for t in re.findall(r"(?<![\w.-])-?\d+(?:\.\d+)?(?:e-?\d+)?(?![\w])", out))
        if not ok:
            miss(msg)

    def again(old, new):
        changed = {n: t.replace(old, new, 1) for n, t in (files or {}).items() if old in t}
        if old not in src and not changed:
            return None
        plt = sys.modules.get("matplotlib.pyplot")
        mine = plt.get_fignums() if plt else []
        if plt:
            plt.figure()  # so a bare plt.plot() doesn't draw over the learner's own figure
        _place({**(files or {}), **changed})
        space = {"__name__": "__main__"}
        printed_again, crash = _execute(src.replace(old, new, 1), space)
        _place(files)
        for num in (plt.get_fignums() if plt else []):
            if num not in mine:
                plt.close(num)
        if crash:
            return None
        space["__out__"] = printed_again
        return space

    try:
        tree = ast.parse(src)
    except SyntaxError:
        tree = ast.Module([], [])

    def uses(*kinds):
        return any(type(n).__name__ in kinds for n in ast.walk(tree))

    def calls(*names):
        return any(isinstance(n, ast.Call) and (getattr(n.func, "id", None) in names or getattr(n.func, "attr", None) in names)
                   for n in ast.walk(tree))

    def axes():
        plt = sys.modules.get("matplotlib.pyplot")
        return [a for num in plt.get_fignums() for a in plt.figure(num).axes] if plt else []

    return dict(miss=miss, have=have, number=number, gives=gives, printed=printed, again=again,
                uses=uses, calls=calls, axes=axes, same=lambda a, b, tol=1e-9: _same(a, b, tol), show=_show)


def _judge(check, ns, src, out, files):
    # Learners reuse names such as sum and max. The check gets Python's own back,
    # while the learner's functions keep the world they were written in.
    space = {k: v for k, v in ns.items() if not hasattr(builtins, k)}
    space.update(__out__=out, __src__=src, **_kit(ns, src, out, files))
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(check, "<check>", "exec"), space)
        return True, ""
    except AssertionError as e:
        return False, str(e) or "Not quite yet."
    except Exception as e:
        return False, f"Something in your answer isn't the kind of value the task asks for ({type(e).__name__}: {e})."


def _figures():
    plt = sys.modules.get("matplotlib.pyplot")
    found = []
    for num in (plt.get_fignums() if plt else [])[:6]:
        png = io.BytesIO()
        plt.figure(num).savefig(png, format="png", dpi=130, bbox_inches="tight")
        found.append("data:image/png;base64," + base64.b64encode(png.getvalue()).decode())
    return found


def run(code, check=None, files=None):
    plt = sys.modules.get("matplotlib.pyplot")
    if plt:
        plt.close("all")
    linecache.cache[SPELL] = (len(code), None, code.splitlines(keepends=True), SPELL)
    _place(files)
    ns = {"__name__": "__main__"}
    out, crash = _execute(code, ns)
    result = dict(out=out, error=None, help="", passed=None, message="", figures=[])
    if crash:
        result["error"] = _red_text(crash)
        result["help"] = explain(crash, {**ns, "__src__": code})
        result["passed"] = None if check is None else False
    elif check is not None:
        result["passed"], result["message"] = _judge(check, ns, code, out, files)
    try:
        result["figures"] = _figures()
    except Exception as e:
        result["help"] = result["help"] or f"The figure couldn't be drawn: {e}"
    return result
