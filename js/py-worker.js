// Runs Python (Pyodide) off the main thread so the page never freezes,
// and so a runaway loop can be stopped by restarting this worker.
const PYODIDE_VERSION = "0.29.5";
const INDEX_URL = `https://cdn.jsdelivr.net/pyodide/v${PYODIDE_VERSION}/full/`;

let pyodide = null;
let ready = null;

function boot() {
  if (!ready) {
    ready = (async () => {
      // the runner is shared with the lesson checks in CI, so it lives in its own file
      const source = fetch("../py/runner.py", { cache: "no-cache" });
      importScripts(INDEX_URL + "pyodide.js");
      pyodide = await loadPyodide({ indexURL: INDEX_URL });
      pyodide.FS.writeFile("/home/pyodide/runner.py", await source.then((r) => r.text()));
      await pyodide.runPythonAsync("import os, runner; os.environ['MPLBACKEND'] = 'Agg'");
    })();
  }
  return ready;
}

self.onmessage = async (e) => {
  const { id, type, code, check, packages, files } = e.data;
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
    const run = pyodide.pyimport("runner").run;
    const given = pyodide.toPy(files || {});
    const res = run(code, check ?? undefined, given);
    const result = res.toJs({ dict_converter: Object.fromEntries });
    for (const proxy of [res, given, run]) proxy.destroy();
    self.postMessage({ id, ok: true, result });
  } catch (err) {
    self.postMessage({ id, ok: false, error: String(err && err.message ? err.message : err) });
  }
};
