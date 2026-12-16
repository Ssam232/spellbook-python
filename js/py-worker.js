// Runs Python (Pyodide) off the main thread so the page never freezes,
// and so a runaway loop can be stopped by restarting this worker.
const PYODIDE_VERSION = "0.29.5";
const INDEX_URL = `https://cdn.jsdelivr.net/pyodide/v${PYODIDE_VERSION}/full/`;

let pyodide = null;
let ready = null;

function boot() {
  if (!ready) {
    ready = (async () => {
      importScripts(INDEX_URL + "pyodide.js");
      pyodide = await loadPyodide({ indexURL: INDEX_URL });
      await pyodide.runPythonAsync(`
import sys, io, traceback

def __spellbook_run(code, check):
    if not isinstance(check, str):  # JS null/undefined arrive as jsnull, not None
        check = None
    ns = {"__name__": "__main__"}
    buf = io.StringIO()
    old_out, old_err = sys.stdout, sys.stderr
    sys.stdout = sys.stderr = buf
    error = None
    try:
        exec(compile(code, "<your spell>", "exec"), ns)
    except Exception:
        etype, evalue, tb = sys.exc_info()
        lines = traceback.format_exception(etype, evalue, tb)
        # hide the runner's own frames
        lines = [l for l in lines if "__spellbook_run" not in l and 'File "<exec>"' not in l]
        error = "".join(lines)
    finally:
        sys.stdout, sys.stderr = old_out, old_err
    out = buf.getvalue()
    passed, message = None, ""
    if check is not None and error is None:
        ns["__out__"] = out
        try:
            exec(compile(check, "<check>", "exec"), ns)
            passed = True
        except AssertionError as e:
            passed, message = False, str(e) or "Not quite yet."
        except Exception as e:
            passed, message = False, f"{type(e).__name__}: {e}"
    elif check is not None:
        passed = False
    return {"out": out, "error": error, "passed": passed, "message": message}
`);
    })();
  }
  return ready;
}

self.onmessage = async (e) => {
  const { id, type, code, check, packages } = e.data;
  try {
    await boot();
    if (type === "warmup") {
      self.postMessage({ id, ok: true, version: pyodide.version });
      return;
    }
    if (packages && packages.length) {
      await pyodide.loadPackage(packages);
    } else {
      await pyodide.loadPackagesFromImports(code);
    }
    const fn = pyodide.globals.get("__spellbook_run");
    const res = fn(code, check ?? null);
    const result = res.toJs({ dict_converter: Object.fromEntries });
    res.destroy();
    fn.destroy();
    self.postMessage({ id, ok: true, result });
  } catch (err) {
    self.postMessage({ id, ok: false, error: String(err && err.message ? err.message : err) });
  }
};
