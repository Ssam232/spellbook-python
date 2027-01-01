(() => {
  "use strict";

  const STORE_KEY = "spellbook.v1";
  const XP_PER_SPELL = 100;
  const FIRST_TRY_BONUS = 50;
  const REVEAL_AFTER = 3; // misses before "Show an answer"; staged projects set their own reveal_after
  const RANKS = [
    [0, "Apprentice"], [300, "Adept"], [700, "Mage"], [1100, "Archmage"],
  ];
  const SIGILS = ["✦", "⚗", "ᚱ", "☷", "☽", "↻", "✧", "❦", "⛨", "◉", "∑", "⚡", "☄", "♆"];
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const finePointer = window.matchMedia("(pointer: fine)").matches;

  const $ = (sel, el = document) => el.querySelector(sel);
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  // ---------------- state ----------------
  const state = Object.assign(
    { done: {}, code: {}, misses: {}, xp: 0, current: null },
    safeParse(localStorage.getItem(STORE_KEY))
  );
  function safeParse(s) { try { return JSON.parse(s) || {}; } catch { return {}; } }
  function save() { try { localStorage.setItem(STORE_KEY, JSON.stringify(state)); } catch { /* private mode */ } }

  let data = null; // { chapters, lessons }
  let hintIndex = 0;

  // ---------------- Python worker ----------------
  const py = (() => {
    let worker = null;
    let seq = 0;
    const pending = new Map();
    let readyPromise = null;

    function start() {
      worker = new Worker("js/py-worker.js?v=2");
      worker.onmessage = (e) => {
        const p = pending.get(e.data.id);
        if (!p) return;
        pending.delete(e.data.id);
        clearTimeout(p.timer);
        e.data.ok ? p.resolve(e.data) : p.reject(new Error(e.data.error));
      };
      worker.onerror = (e) => {
        for (const p of pending.values()) { clearTimeout(p.timer); p.reject(new Error(e.message || "The Python worker failed.")); }
        pending.clear();
      };
      readyPromise = call({ type: "warmup" }, 120000);
      readyPromise.then(
        (r) => setPyStatus("ready", `Python ${r.version} ready`),
        () => setPyStatus("failed", "Python couldn't load")
      );
    }
    function call(msg, timeoutMs) {
      const id = ++seq;
      return new Promise((resolve, reject) => {
        const timer = setTimeout(() => {
          pending.delete(id);
          restart();
          reject(new Error("TIMEOUT"));
        }, timeoutMs);
        pending.set(id, { resolve, reject, timer });
        worker.postMessage({ id, ...msg });
      });
    }
    function restart() {
      if (worker) worker.terminate();
      for (const p of pending.values()) { clearTimeout(p.timer); p.reject(new Error("RESTARTED")); }
      pending.clear();
      setPyStatus("loading", "Re-summoning Python…");
      start();
    }
    async function run(code, check, packages, files) {
      try { await readyPromise; } catch { throw new Error("Python couldn't load. Check your internet connection and reload the page."); }
      const heavy = (packages && packages.length) || /\bimport\b/.test(code);
      const res = await call({ type: "run", code, check, packages, files }, heavy ? 90000 : 10000);
      return res.result;
    }
    start();
    return { run };
  })();

  function setPyStatus(kind, text) {
    const el = $("#pyStatus");
    el.className = "py-status " + kind;
    el.innerHTML = kind === "loading" ? `<span class="shimmer">${esc(text)}</span>` : esc(text);
  }

  // ---------------- helpers ----------------
  function lessonIndex(id) { return data.lessons.findIndex((l) => l.id === id); }
  function isUnlocked(i) { return i === 0 || !!state.done[data.lessons[i - 1].id] || !!state.done[data.lessons[i].id]; }
  function rankFor(xp) { let r = RANKS[0][1]; for (const [min, name] of RANKS) if (xp >= min) r = name; return r; }
  function firstOpenIndex() {
    const i = data.lessons.findIndex((l) => !state.done[l.id]);
    return i === -1 ? data.lessons.length - 1 : i;
  }

  function setXP(value, animate) {
    state.xp = value;
    const el = $("#xp");
    el.textContent = value;
    if (animate && !reduceMotion) { el.classList.remove("pop"); void el.offsetWidth; el.classList.add("pop"); }
    $("#rank").textContent = rankFor(value);
  }

  function swapText(el, text) {
    el.textContent = text;
    if (reduceMotion) return;
    el.classList.remove("in"); void el.offsetWidth; el.classList.add("in");
  }

  function toast(text, ms = 2600) {
    const t = document.createElement("div");
    t.className = "toast";
    t.textContent = text;
    $("#toasts").appendChild(t);
    setTimeout(() => { t.classList.add("out"); setTimeout(() => t.remove(), 220); }, ms);
  }

  // ---------------- sidebar ----------------
  function renderSidebar() {
    const cur = state.current;
    const html = data.chapters.map((ch) => {
      const items = data.lessons
        .map((l, i) => ({ l, i }))
        .filter(({ l }) => l.chapter === ch.n)
        .map(({ l, i }) => {
          const locked = !isUnlocked(i);
          const done = !!state.done[l.id];
          return `<button class="lesson-link ${l.id === cur ? "current" : ""} ${locked ? "locked" : ""}" data-id="${l.id}" ${locked ? 'aria-disabled="true" title="Finish the spell before this one to unlock it"' : ""}>
            <span class="tick ${done ? "done" : ""}"><svg viewBox="0 0 14 14"><path d="M2.5 7.5l3 3 6-7"/></svg></span>
            <span class="t">${esc(l.spell)}<small>${esc(l.title)}</small></span>
          </button>`;
        }).join("");
      return `<div class="chapter"><h3>Chapter ${ch.n}: ${esc(ch.name)}</h3><p>${esc(ch.blurb)}</p>${items}</div>`;
    }).join("");
    $("#chapterList").innerHTML = html;
  }

  // ---------------- lesson view ----------------
  function openLesson(id, { push = true } = {}) {
    const i = lessonIndex(id);
    if (i < 0) return;
    if (!isUnlocked(i)) { toast("Finish the spell before this one to unlock it."); return; }
    state.current = id;
    save();
    hintIndex = 0;
    if (push && location.hash !== "#" + id) history.replaceState(null, "", "#" + id);
    renderSidebar();
    renderLesson(data.lessons[i], i);
    $("#sidebar").classList.remove("open");
    $("#menuBtn").setAttribute("aria-expanded", "false");
    showView("learn");
    window.scrollTo({ top: 0, behavior: reduceMotion ? "auto" : "smooth" });
  }

  function renderLesson(l, i) {
    const ch = data.chapters.find((c) => c.n === l.chapter);
    const code = state.code[l.id] ?? l.starter;
    const done = !!state.done[l.id];
    $("#lessonPane").innerHTML = `
      <div class="reveal">
        <div class="lesson-head">
          <h1>${esc(l.title)}</h1>
          <span class="spell-tag">${SIGILS[i % SIGILS.length]} ${esc(l.spell)}</span>
        </div>
        <div class="chapter-tag">Chapter ${ch.n}: ${esc(ch.name)} · Spell ${i + 1} of ${data.lessons.length}</div>
        <div class="mentor">
          <div class="face" aria-hidden="true">🦉</div>
          <div class="bubble"><div class="who">Professor Hoot</div>${esc(l.mentor)}</div>
        </div>
        <div class="lesson-body">${l.lesson}</div>
        <div class="task"><b>Your task:</b> ${esc(l.task)}</div>
      </div>
      ${Object.entries(l.files || {}).map(([name, text]) => `<details class="file"><summary>${esc(name)} <span class="muted">${text.trim().split("\n").length - 1} rows, tap to read</span></summary><pre>${esc(text)}</pre></details>`).join("")}
      <div class="editor-wrap">
        <textarea id="code" class="editor" spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="Your spell (Python code)">${esc(code)}</textarea>
      </div>
      <div class="actions">
        <button class="btn primary" id="cast"><span class="swap">Cast</span></button>
        <button class="btn" id="hint">Hint</button>
        <button class="btn" id="reset">Reset</button>
        <button class="btn hidden" id="reveal">Show an answer</button>
        <span class="kbd-hint">Ctrl + Enter to cast</span>
      </div>
      <pre class="output" id="out" aria-live="polite"></pre>
      <div id="result">${done ? passBox(l, i, false) : ""}</div>
      <div class="hint-box" id="hintBox"></div>`;

    const ta = $("#code");
    // open tall enough to show the whole starting spell, up to most of the screen
    if (ta.scrollHeight > ta.clientHeight) ta.style.height = Math.min(ta.scrollHeight + 4, innerHeight * 0.7) + "px";
    wireEditor(ta, () => cast(l, i));
    ta.addEventListener("input", () => { state.code[l.id] = ta.value; save(); });
    $("#cast").onclick = () => cast(l, i);
    $("#hint").onclick = () => {
      const hints = l.hints || [];
      if (!hints.length) return;
      $("#hintBox").textContent = "🦉 " + hints[Math.min(hintIndex, hints.length - 1)];
      hintIndex = Math.min(hintIndex + 1, hints.length - 1);
    };
    $("#reset").onclick = () => {
      ta.value = l.starter; delete state.code[l.id]; save();
      $("#out").textContent = ""; toast("Editor reset to the starting spell.");
    };
    $("#reveal").onclick = () => {
      ta.value = l.solution; state.code[l.id] = ta.value; save();
      toast("Here's one answer. Read it line by line, then cast it.");
    };
    if ((state.misses[l.id] || 0) >= (l.reveal_after || REVEAL_AFTER) && !done) $("#reveal").classList.remove("hidden");
    if (done) wireNext(i);
  }

  function passBox(l, i, fresh) {
    const next = i + 1 < data.lessons.length;
    return `<div class="result pass">
      <svg class="check-svg" viewBox="0 0 36 36"><circle cx="18" cy="18" r="16"/><path d="M11 18.5l5 5 9-11"/></svg>
      <div class="grow"><b>${esc(l.spell)}</b> ${fresh ? "learned!" : "is in your book."} ${fresh ? "" : "Cast it again any time."}</div>
      ${next ? `<button class="btn gold" id="next">Next spell →</button>` : `<span class="muted">That's every spell for now.</span>`}
    </div>`;
  }
  function wireNext(i) {
    const btn = $("#next");
    if (btn) btn.onclick = () => openLesson(data.lessons[i + 1].id);
  }

  async function cast(l, i) {
    const btn = $("#cast");
    const label = $(".swap", btn);
    const code = $("#code").value;
    btn.disabled = true;
    swapText(label, "Casting…");
    $("#out").textContent = "";
    let res;
    try {
      res = await py.run(code, l.check, l.packages, l.files);
    } catch (err) {
      btn.disabled = false;
      swapText(label, "Cast");
      const msg = err.message === "TIMEOUT"
        ? "The spell ran too long and was stopped. Is there a loop that never ends?"
        : err.message === "RESTARTED" ? "Python was restarted. Cast again." : err.message;
      showFail(msg);
      return;
    }
    btn.disabled = false;
    $("#out").innerHTML = esc(res.out || "") + (res.error ? `<span class="err">${esc(res.error)}</span>` : "");

    if (res.passed) {
      swapText(label, "Cast!");
      setTimeout(() => swapText(label, "Cast"), 1400);
      const first = !state.done[l.id];
      if (first) {
        // staged projects are meant to be cast many times, so only running out of misses costs the bonus
        const bonus = (state.misses[l.id] || 0) < (l.reveal_after || 1) ? FIRST_TRY_BONUS : 0;
        state.done[l.id] = true;
        const before = rankFor(state.xp);
        setXP(state.xp + XP_PER_SPELL + bonus, true);
        save();
        toast(`+${XP_PER_SPELL + bonus} XP${bonus ? (l.reveal_after ? " (no-peeking bonus)" : " (first-try bonus)") : ""}`);
        if (rankFor(state.xp) !== before) toast(`New rank: ${rankFor(state.xp)}!`, 3600);
        renderSidebar();
        const chDone = data.lessons.filter((x) => x.chapter === l.chapter).every((x) => state.done[x.id]);
        if (chDone) {
          const all = data.lessons.every((x) => state.done[x.id]);
          confetti(btn);
          toast(all ? "Every spell learned. Professor Hoot is proud." : `Chapter ${l.chapter} complete!`, 4000);
        }
      }
      $("#result").innerHTML = passBox(l, i, first);
      $("#reveal").classList.add("hidden");
      wireNext(i);
    } else {
      swapText(label, "Cast");
      state.misses[l.id] = (state.misses[l.id] || 0) + 1;
      save();
      if (state.misses[l.id] >= (l.reveal_after || REVEAL_AFTER)) $("#reveal").classList.remove("hidden");
      showFail(res.error ? res.help : res.message);
    }
  }

  function showFail(msg) {
    const r = $("#result");
    r.innerHTML = `<div class="result fail"><span aria-hidden="true">✗</span><div class="grow">${esc(msg)}</div></div>`;
    const box = $(".result", r);
    if (!reduceMotion) { box.classList.remove("shake"); void box.offsetWidth; box.classList.add("shake"); }
  }

  // ---------------- editor niceties ----------------
  function wireEditor(ta, onRun) {
    // phone keyboards type curly quotes, which Python can't read
    ta.addEventListener("input", () => {
      if (!/[\u201C\u201D\u2018\u2019\u00A0]/.test(ta.value)) return;
      const at = ta.selectionStart;
      ta.value = ta.value.replace(/[\u201C\u201D]/g, '"').replace(/[\u2018\u2019]/g, "'").replace(/\u00A0/g, " ");
      ta.setSelectionRange(at, at);
    });
    ta.addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); onRun(); return; }
      if (e.key === "Tab" && !e.shiftKey) {
        e.preventDefault();
        insert(ta, "    ");
      } else if (e.key === "Enter" && !e.ctrlKey && !e.metaKey) {
        const before = ta.value.slice(0, ta.selectionStart);
        const line = before.slice(before.lastIndexOf("\n") + 1);
        let indent = (line.match(/^\s*/) || [""])[0];
        if (/:\s*(#.*)?$/.test(line)) indent += "    ";
        e.preventDefault();
        insert(ta, "\n" + indent);
      }
    });
  }
  function insert(ta, text) {
    const s = ta.selectionStart, en = ta.selectionEnd;
    ta.setRangeText(text, s, en, "end");
    ta.dispatchEvent(new Event("input"));
  }

  // ---------------- spell book ----------------
  function renderBook() {
    $("#cardGrid").innerHTML = data.lessons.map((l, i) => {
      const done = !!state.done[l.id];
      return `<div class="spell-card ${done ? "" : "locked"}" data-id="${l.id}">
        <div class="sigil">${done ? SIGILS[i % SIGILS.length] : "?"}</div>
        <div><div class="name">${done ? esc(l.spell) : "Unlearned spell"}</div>
        <div class="what">${done ? esc(l.title) : "Chapter " + l.chapter}</div></div>
      </div>`;
    }).join("");
    if (finePointer && !reduceMotion) {
      document.querySelectorAll(".spell-card:not(.locked)").forEach((card) => {
        card.addEventListener("mousemove", (e) => {
          const r = card.getBoundingClientRect();
          const x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
          card.style.transform = `rotateY(${(x - .5) * 14}deg) rotateX(${(.5 - y) * 14}deg)`;
          card.style.setProperty("--mx", x * 100 + "%");
          card.style.setProperty("--my", y * 100 + "%");
        });
        card.addEventListener("mouseleave", () => { card.style.transform = ""; });
      });
    }
    document.querySelectorAll(".spell-card:not(.locked)").forEach((card) => {
      card.style.cursor = "pointer";
      card.addEventListener("click", () => openLesson(card.dataset.id));
    });
  }

  // ---------------- sandbox ----------------
  function wireSandbox() {
    const ta = $("#sandboxCode"), btn = $("#sandboxRun"), label = $(".swap", btn), out = $("#sandboxOut");
    const saved = localStorage.getItem(STORE_KEY + ".sandbox");
    if (saved) ta.value = saved;
    ta.addEventListener("input", () => { try { localStorage.setItem(STORE_KEY + ".sandbox", ta.value); } catch {} });
    const go = async () => {
      btn.disabled = true; swapText(label, "Casting…"); out.textContent = "";
      try {
        const res = await py.run(ta.value, null, []);
        out.innerHTML = esc(res.out || "") + (res.error ? `<span class="err">${esc(res.error)}\n${esc(res.help)}</span>` : "");
        for (const src of res.figures) out.append(Object.assign(new Image(), { src, alt: "Your figure" }));
      } catch (err) {
        out.innerHTML = `<span class="err">${esc(err.message === "TIMEOUT" ? "Stopped: the spell ran longer than allowed." : err.message)}</span>`;
      }
      btn.disabled = false; swapText(label, "Cast");
    };
    btn.onclick = go;
    wireEditor(ta, go);
  }

  // ---------------- views ----------------
  function showView(name) {
    document.querySelectorAll(".view").forEach((v) => v.classList.toggle("hidden", v.id !== "view-" + name));
    document.querySelectorAll(".tab").forEach((t) => {
      t.classList.toggle("active", t.dataset.view === name);
      t.setAttribute("aria-pressed", t.dataset.view === name ? "true" : "false");
    });
    if (name === "book") renderBook();
  }

  // ---------------- confetti (rare wins only) ----------------
  function confetti(fromEl) {
    if (reduceMotion) return;
    const c = $("#confetti"), ctx = c.getContext("2d");
    c.width = innerWidth * devicePixelRatio; c.height = innerHeight * devicePixelRatio;
    ctx.scale(devicePixelRatio, devicePixelRatio);
    const r = fromEl.getBoundingClientRect();
    const ox = r.left + r.width / 2, oy = r.top + r.height / 2;
    const colors = ["#f4c95d", "#9b7bff", "#4fd1c5", "#ff6b81", "#ffffff"];
    const parts = Array.from({ length: 120 }, () => ({
      x: ox, y: oy, vx: (Math.random() - .5) * 12, vy: -Math.random() * 12 - 3,
      s: Math.random() * 5 + 3, c: colors[(Math.random() * colors.length) | 0], a: Math.random() * 6, life: 1,
    }));
    let frame = 0;
    (function tick() {
      ctx.clearRect(0, 0, innerWidth, innerHeight);
      for (const p of parts) {
        p.vy += .35; p.x += p.vx; p.y += p.vy; p.a += .2; p.life -= .011;
        ctx.globalAlpha = Math.max(p.life, 0);
        ctx.fillStyle = p.c;
        ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.a); ctx.fillRect(-p.s / 2, -p.s / 2, p.s, p.s * .6); ctx.restore();
      }
      if (++frame < 90) requestAnimationFrame(tick); else ctx.clearRect(0, 0, innerWidth, innerHeight);
    })();
  }

  // ---------------- boot ----------------
  async function boot() {
    try {
      const resp = await fetch("lessons.json", { cache: "no-cache" });
      data = await resp.json();
    } catch {
      $("#lessonPane").innerHTML = `<div class="result fail">The lessons couldn't load. Reload the page to try again.</div>`;
      return;
    }
    setXP(state.xp || 0, false);
    $("#chapterList").addEventListener("click", (e) => {
      const b = e.target.closest(".lesson-link");
      if (b) openLesson(b.dataset.id);
    });
    document.querySelectorAll(".tab").forEach((t) => t.addEventListener("click", () => showView(t.dataset.view)));
    $("#menuBtn").addEventListener("click", () => {
      const open = $("#sidebar").classList.toggle("open");
      $("#menuBtn").setAttribute("aria-expanded", open ? "true" : "false");
    });
    wireSandbox();
    const fromHash = location.hash.slice(1);
    const start = (fromHash && lessonIndex(fromHash) >= 0 && isUnlocked(lessonIndex(fromHash))) ? fromHash
      : (state.current && lessonIndex(state.current) >= 0 ? state.current : data.lessons[firstOpenIndex()].id);
    openLesson(start, { push: false });
  }
  boot();
})();
