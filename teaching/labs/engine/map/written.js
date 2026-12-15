/*
 * Written concept maps: the arrows are drawn and numbered, and a student writes what each
 * one means. See _layouts/map-written.html and HANDOFF.md, "Written concept maps".
 *
 * The page carries its map as inline SVG (#map-0) and its data as JSON in #cm-data: one map
 * (boxes, arrows with their SVG paths and number circles, the worksheet's instructions and
 * final question), the answer keys of every map on the same worksheet, and a config with the
 * storage key, the course line of the export, the practice prompt and the KaTeX macros.
 * Everything else is the same on every map page.
 */
const DATA = JSON.parse(document.getElementById("cm-data").textContent);
const CFG = DATA.config;
const STORE = CFG.store;
const MACROS = CFG.macros || {};
let PRACTICE_LABEL = "";     // the practice button's caption, read from the page in init()
// The map pages of one worksheet keep their answers under one STORE, keyed by map ("1:A>D", "series:final").
// times: when each answer was last saved, for merging a progress file.
function fromStore() {
  try {
    const s = JSON.parse(localStorage.getItem(STORE));
    if (s && typeof s === "object") {
      if (!s.answers || typeof s.answers !== "object") s.answers = {};
      if (!s.times || typeof s.times !== "object") s.times = {};
      return s;
    }
  } catch (e) {}
  return null;
}
let saved = fromStore() || { answers: {}, times: {} };
// Every change starts from what is in storage now, not from what this page read when it opened,
// so saving here never overwrites an answer saved meanwhile on the other map's page in another tab.
function update(change) {
  saved = fromStore() || saved;
  change(saved);
  try { localStorage.setItem(STORE, JSON.stringify(saved)); } catch (e) {}
}

const cur = 0;               // the page has one map, DATA.maps[0]
let view = { kind: "none" }; // what the panel under the map shows: none, arrow, box or final
let side = "arrows";         // the column beside it: arrows or boxes
let practice = null;         // { arrow, left, running, revealed, timer }
let lastPractice = null;
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const relSym = a => a.both ? "$\\leftrightarrow$" : a.fail ? "$\\nrightarrow$" : "$\\to$";
const key = (m, a) => m.key + ":" + a.from + ">" + a.to;
const answerOf = (m, a) => (saved.answers[key(m, a)] || "");
const finalKey = m => m.key + ":final";
const finalOf = m => (saved.answers[finalKey(m)] || "");

function typeset(el) {
  if (window.renderMathInElement) {
    renderMathInElement(el, { delimiters: [{ left: "$$", right: "$$", display: true }, { left: "$", right: "$", display: false }], macros: MACROS, throwOnError: false });
  }
}
// Box titles, box meanings, hints and the final questions are typeset once into hidden templates and copied from there.
function stashHTML(id) { const el = document.getElementById(id); return el ? el.innerHTML : ""; }
function buildStash() {
  const st = $("stash"); let h = "";
  DATA.maps.forEach((m, mi) => {
    for (const [L, b] of Object.entries(m.boxes)) {
      h += `<div id="bt-${mi}-${L}">${b.title}</div><div id="bm-${mi}-${L}">${b.meaning}</div>`;
    }
    m.arrows.forEach(a => {
      if (a.wsHint) h += `<div id="wh-${mi}-${a.n}">${a.wsHint}</div>`;
      if (a.hint) h += `<div id="ht-${mi}-${a.n}">${a.hint}</div>`;
    });
    h += `<div id="in-${mi}">${m.instructions}</div><div id="fq-${mi}">${m.finalQ}</div>`;
  });
  st.innerHTML = h; typeset(st);
}
const boxTitle = (mi, L) => stashHTML(`bt-${mi}-${L}`);
const boxMeaning = (mi, L) => stashHTML(`bm-${mi}-${L}`);
const wsHint = (mi, a) => a.wsHint ? ` <span class="m2-muted">(${stashHTML(`wh-${mi}-${a.n}`)})</span>` : "";
const boxCard = (mi, L) => `<div class="m2-box"><span class="m2-box__t">${L}. ${boxTitle(mi, L)}</span>${boxMeaning(mi, L)}</div>`;

// ---------------------------------------------------------------- map layers
const NS = "http://www.w3.org/2000/svg";
function el(tag, attrs, parent) { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; }

function setupMaps() {
  DATA.maps.forEach((m, mi) => {
    const svg = $("map-" + mi);
    const hit = svg.querySelector(".hit");
    m.arrows.forEach(a => {
      const p = el("path", { d: a.d, class: "hit-arrow" }, hit);
      p.addEventListener("click", () => openArrow(a.n, true));
    });
    for (const [L, b] of Object.entries(m.boxes)) {
      const [lx, ly, lw] = b.letter, x0 = Math.min(b.x, lx) - 2, y0 = Math.min(b.y, ly) - 2;   // the box and its letter
      const r = el("rect", { x: x0, y: y0, width: Math.max(b.x + b.w, lx + lw) + 2 - x0, height: b.y + b.h + 2 - y0, class: "hit-box" }, hit);
      r.addEventListener("mouseenter", ev => showTip(mi, L, ev));
      r.addEventListener("mousemove", moveTip);
      r.addEventListener("mouseleave", hideTip);
      r.addEventListener("click", ev => { openBox(L); showTip(mi, L, ev); });
    }
    m.arrows.forEach(a => {
      const c = el("circle", { cx: a.cx, cy: a.cy, r: a.r + 1.5, class: "hit-circle" }, hit);
      c.addEventListener("click", () => openArrow(a.n, true));
    });
  });
}
function drawMarks() {
  DATA.maps.forEach((m, mi) => {
    const svg = $("map-" + mi);
    const marks = svg.querySelector(".marks"); marks.innerHTML = "";
    const hl = svg.querySelector(".hl"); hl.innerHTML = "";
    m.arrows.forEach(a => { if (answerOf(m, a).trim()) el("circle", { cx: a.cx + a.r * 0.95, cy: a.cy - a.r * 0.95, r: 1.9, class: "done-dot" }, marks); });
    let n = null;
    if (mi === cur && practice) n = practice.arrow;
    else if (mi === cur && view.kind === "arrow") n = view.n;
    if (n !== null) {
      const a = m.arrows.find(x => x.n === n);
      el("path", { d: a.d, class: "hl-path" + (a.fail ? " fail" : a.special ? " special" : "") }, hl);
      el("path", { d: a.head, class: "hl-head" }, hl);
      el("circle", { cx: a.cx, cy: a.cy, r: a.r, class: "hl-circle" }, hl);
      const t = el("text", { x: a.cx, y: a.cy + 0.3, class: "hl-num" }, hl); t.textContent = a.n;
    }
    // Practice: dim the map, and show the arrow and its two boxes at full strength through a mask.
    const wrap = svg.querySelector(".artwrap"), focus = svg.querySelector(".focus"), mask = svg.querySelector("mask");
    if (mi === cur && practice) {
      const a = m.arrows.find(x => x.n === practice.arrow);
      mask.innerHTML = "";
      const vb = m.viewBox;
      el("rect", { x: vb[0], y: vb[1], width: vb[2], height: vb[3], fill: "black" }, mask);
      [a.from, a.to].forEach(L => { const b = m.boxes[L];
        el("rect", { x: b.x - 2, y: b.y - 2, width: b.w + 4, height: b.h + 4, fill: "white" }, mask);
        const [lx, ly, lw, lh] = b.letter;
        el("rect", { x: lx - 1, y: ly - 1, width: lw + 2, height: lh + 2, fill: "white" }, mask); });
      el("path", { d: a.d, stroke: "white", "stroke-width": 9, fill: "none" }, mask);
      el("path", { d: a.head, stroke: "white", "stroke-width": 4, fill: "white" }, mask);
      wrap.classList.add("dim"); focus.style.display = "";
      svg.classList.add("practising");
    } else {
      wrap.classList.remove("dim"); focus.style.display = "none"; svg.classList.remove("practising");
    }
  });
}

// ---------------------------------------------------------------- tooltip
function showTip(mi, L, ev) {
  if (practice) return;
  const t = $("tip");
  t.innerHTML = `<span class="m2-box__t">${L}. ${boxTitle(mi, L)}</span><div>${boxMeaning(mi, L)}</div>`;
  t.style.display = "block"; moveTip(ev);
}
function moveTip(ev) {
  const t = $("tip"); if (t.style.display !== "block") return;
  const pad = 14, w = t.offsetWidth, h = t.offsetHeight;
  let x = ev.clientX + pad, y = ev.clientY + pad;
  if (x + w > window.innerWidth - 8) x = ev.clientX - w - pad;
  if (y + h > window.innerHeight - 8) y = Math.max(8, window.innerHeight - h - 8);
  t.style.left = Math.max(8, x) + "px"; t.style.top = y + "px";
}
function hideTip() { $("tip").style.display = "none"; }

// ---------------------------------------------------------------- the board
function render() {
  const m = DATA.maps[cur];
  $("m2-count").textContent = `${m.arrows.filter(a => answerOf(m, a).trim()).length} of ${m.arrows.length} arrows answered`;
  $("practiceBtn").textContent = practice ? "Stop practice" : PRACTICE_LABEL;
  const B = $("practiceBar");
  B.hidden = !practice;
  B.innerHTML = practice ? practiceHTML(m) : "";
  const P = $("panel"), S = $("side");
  if (view.kind === "arrow") P.innerHTML = arrowHTML(m, m.arrows.find(a => a.n === view.n));
  else if (view.kind === "box") P.innerHTML = boxHTML(m, view.L);
  else if (view.kind === "final") P.innerHTML = finalHTML(m);
  else P.innerHTML = `<p class="cm-work__body">Choose an arrow on the map or in the list.</p>`;
  S.innerHTML = sideHTML(m);
  [B, P, S].forEach(typeset);
  wire();
  drawMarks();
}
function sideHTML(m) {
  let h = `<div class="m2-row m2-row--top"><button type="button" class="cm-btn m2-tab ${side === "arrows" ? "is-on" : ""}" data-side="arrows">Arrows</button><button type="button" class="cm-btn m2-tab ${side === "boxes" ? "is-on" : ""}" data-side="boxes">Boxes</button></div>`;
  if (side === "boxes") {
    return h + `<div class="cm-list">` + Object.keys(m.boxes).map(L => `<button type="button" class="cm-option" data-box="${L}"><span class="m2-box__t">${L}. ${boxTitle(cur, L)}</span>${boxMeaning(cur, L)}</button>`).join("") + `</div>`;
  }
  h += `<div class="m2-list">`;
  m.arrows.forEach(a => {
    const on = view.kind === "arrow" && view.n === a.n;
    h += `<button type="button" class="cm-option m2-item${on ? " is-chosen" : ""}" data-arrow="${a.n}"><span>${a.n}. ${a.from} ${relSym(a)} ${a.to}</span><span class="m2-done">${answerOf(m, a).trim() ? "✓" : ""}</span>`
      + (a.wsHint ? `<span class="m2-item__hint">${stashHTML(`wh-${cur}-${a.n}`)}</span>` : "") + `</button>`;
  });
  h += `<button type="button" class="cm-option m2-item m2-item--final${view.kind === "final" ? " is-chosen" : ""}" data-final><span>Final question</span><span class="m2-done">${finalOf(m).trim() ? "✓" : ""}</span></button>`;
  return h + `</div>`;
}
function arrowHTML(m, a) {
  const ans = answerOf(m, a);
  const task = a.fail ? "This dashed arrow stands for a relationship that doesn't hold. State the relationship that fails, explain why, and give an example where there is one."
             : a.special ? "This dotted arrow marks a theorem whose hypotheses differ from those of its neighbors. State the theorem and the hypotheses it needs."
             : "Write a sentence or two that state the relationship and the theorem or the reason behind it.";
  return `<div class="cm-work__head"><span class="cm-work__tag">Arrow ${a.n}</span><span class="cm-work__name">${a.from} ${relSym(a)} ${a.to}</span>${wsHint(cur, a)}</div>
    <p class="m2-muted">${boxTitle(cur, a.from)} ${relSym(a)} ${boxTitle(cur, a.to)}</p>
    <p class="cm-work__body">${task}</p>
    <textarea id="ans" class="m2-field" placeholder="Your answer">${esc(ans)}</textarea>
    <div class="m2-row"><button type="button" class="cm-btn cm-btn--primary" data-save>Save answer</button><span class="m2-muted" id="saveStatus">${ans.trim() ? "Saved in this browser." : "Not saved yet."}</span></div>
    ${a.hint ? `<div class="m2-row"><button type="button" class="cm-btn" data-hint ${ans.trim() ? "" : "disabled"}>Show hint</button>${ans.trim() ? "" : `<span class="m2-muted">Save an answer to show the hint.</span>`}</div>
    <div id="hintBox" class="m2-hint" hidden>${stashHTML(`ht-${cur}-${a.n}`)}</div>` : ""}
    <h2>The two boxes</h2><div class="m2-boxes">${boxCard(cur, a.from)}${boxCard(cur, a.to)}</div>
    <div class="m2-row"><button type="button" class="cm-btn" data-tomap>Back to the map</button></div>`;
}
function boxHTML(m, L) {
  const out = m.arrows.filter(a => a.from === L), inc = m.arrows.filter(a => a.to === L);
  const lst = arr => arr.length ? `<div class="m2-list">${arr.map(a => `<button type="button" class="cm-option m2-item" data-arrow="${a.n}"><span>${a.n}. ${a.from} ${relSym(a)} ${a.to}</span><span class="m2-done">${answerOf(m, a).trim() ? "✓" : ""}</span></button>`).join("")}</div>` : `<p class="m2-muted">None.</p>`;
  return `<div class="cm-work__head"><span class="cm-work__tag">Box ${L}</span><span class="cm-work__name">${boxTitle(cur, L)}</span></div>
    <div class="cm-work__body">${boxMeaning(cur, L)}</div>
    <h2>Arrows from this box</h2>${lst(out)}<h2>Arrows into this box</h2>${lst(inc)}`;
}
function finalHTML(m) {
  const ans = finalOf(m);
  return `<div class="cm-work__head"><span class="cm-work__tag">Final question</span></div>
    <p class="cm-work__body">${stashHTML(`fq-${cur}`)}</p>
    <textarea id="ans" class="m2-field" placeholder="Your answer">${esc(ans)}</textarea>
    <div class="m2-row"><button type="button" class="cm-btn cm-btn--primary" data-save>Save answer</button><span class="m2-muted" id="saveStatus">${ans.trim() ? "Saved in this browser." : "Not saved yet."}</span></div>`;
}
const fmt = s => s + " s";
function practiceHTML(m) {
  const a = m.arrows.find(x => x.n === practice.arrow), ans = answerOf(m, a);
  let h = `<div class="cm-work__head"><span class="cm-work__tag">${esc(PRACTICE_LABEL)}</span><span class="cm-work__name">Arrow ${a.n}. ${a.from} ${relSym(a)} ${a.to}</span>${wsHint(cur, a)}</div>
    <p class="m2-muted">${boxTitle(cur, a.from)} ${relSym(a)} ${boxTitle(cur, a.to)}</p>
    <p class="cm-work__body">${esc(CFG.practicePrompt)}</p>
    <div class="m2-row"><span class="m2-timer ${practice.left <= 10 ? "is-low" : ""}" id="timer">${practice.left > 0 ? fmt(practice.left) : "Time is up."}</span>
      <button type="button" class="cm-btn" data-pause ${practice.left > 0 ? "" : "disabled"}>${practice.running ? "Pause" : "Resume"}</button>
      <button type="button" class="cm-btn cm-btn--primary" data-reveal ${practice.revealed ? "disabled" : ""}>Reveal</button>
      <button type="button" class="cm-btn" data-next>Next arrow</button><button type="button" class="cm-btn" data-stop>Stop</button></div>`;
  if (practice.revealed) {
    h += (a.hint ? `<h2>Hint</h2><div class="m2-hint">${stashHTML(`ht-${cur}-${a.n}`)}</div>` : "")
      + `<h2>The two boxes</h2><div class="m2-boxes">${boxCard(cur, a.from)}${boxCard(cur, a.to)}</div>
      <h2>Your saved answer</h2>${ans.trim() ? `<div class="m2-box">${esc(ans).replace(/\n/g, "<br>")}</div>` : `<p class="m2-muted">You haven't saved an answer for this arrow.</p>`}`;
  }
  return h;
}
function wire() {
  const root = $("cm-root");
  root.querySelectorAll("[data-side]").forEach(b => b.onclick = () => { side = b.dataset.side; render(); });
  root.querySelectorAll("#panel [data-arrow], #side [data-arrow]").forEach(b => b.onclick = () => openArrow(+b.dataset.arrow, false));
  root.querySelectorAll("#side [data-box]").forEach(b => b.onclick = () => openBox(b.dataset.box));
  root.querySelectorAll("[data-final]").forEach(b => b.onclick = () => { if (!practice) { hideTip(); view = { kind: "final" }; render(); } });
  const tm = root.querySelector("[data-tomap]"); if (tm) tm.onclick = () => $("m2-status").scrollIntoView({ behavior: "smooth", block: "start" });
  const save = root.querySelector("#panel [data-save]");
  if (save) save.onclick = () => {
    const m = DATA.maps[cur], v = $("ans").value;
    const k = view.kind === "final" ? finalKey(m) : key(m, m.arrows.find(x => x.n === view.n));
    update(s => { if (v.trim()) s.answers[k] = v; else delete s.answers[k]; s.times[k] = Date.now(); });
    render();
  };
  const hint = root.querySelector("[data-hint]");
  if (hint) hint.onclick = () => { const hb = $("hintBox"); hb.hidden = !hb.hidden; hint.textContent = hb.hidden ? "Show hint" : "Hide hint"; };
  const ta = $("ans");
  if (ta) ta.oninput = () => { $("saveStatus").textContent = "Not saved yet."; };
  const pz = root.querySelector("[data-pause]"); if (pz) pz.onclick = () => { practice.running ? stopClock() : startClock(); render(); };
  const rv = root.querySelector("[data-reveal]"); if (rv) rv.onclick = () => { practice.revealed = true; stopClock(); render(); };
  const nx = root.querySelector("[data-next]"); if (nx) nx.onclick = () => startPractice();
  const sp = root.querySelector("[data-stop]"); if (sp) sp.onclick = () => endPractice();
}

// ---------------------------------------------------------------- actions
function showPanel() {
  const P = $("panel"), r = P.getBoundingClientRect();
  if (r.top > window.innerHeight - 80) P.scrollIntoView({ behavior: "smooth", block: "start" });
}
function openArrow(n, fromMap) { if (practice) return; hideTip(); view = { kind: "arrow", n }; render(); if (fromMap) showPanel(); }
function openBox(L) { if (practice) return; view = { kind: "box", L }; render(); }
function startClock() {
  stopClock(); practice.running = true;
  practice.timer = setInterval(() => {
    practice.left -= 1;
    const t = $("timer");
    if (practice.left <= 0) { stopClock(); render(); return; }
    if (t) { t.textContent = fmt(practice.left); t.classList.toggle("is-low", practice.left <= 10); }
  }, 1000);
}
function stopClock() { if (practice && practice.timer) { clearInterval(practice.timer); practice.timer = null; } if (practice) practice.running = false; }
function startPractice() {
  const m = DATA.maps[cur];
  const pool = m.arrows.map(a => a.n).filter(n => n !== lastPractice);
  const n = pool[Math.floor(Math.random() * pool.length)];
  if (practice) stopClock();
  practice = { arrow: n, left: 60, running: false, revealed: false, timer: null };
  lastPractice = n; hideTip(); startClock(); render();
  $("m2-status").scrollIntoView({ behavior: "smooth", block: "start" });
}
function endPractice(rerender = true) { stopClock(); practice = null; if (rerender) render(); }

// ---------------------------------------------------------------- export
// This page's map, every arrow and the final question with the saved answers. PDF through the browser's print dialog, Word as a .docx built here.
const exportDate = () => new Date().toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric" });
const studentName = () => (saved.name || "").trim();
const fileBase = () => CFG.fileTitle + (studentName() ? " - " + studentName().replace(/[\\/:*?"<>|]+/g, "").trim() : "");
const doneCount = m => m.arrows.filter(a => answerOf(m, a).trim()).length;
function unsavedText() {
  const ta = $("ans");
  if (!ta || practice) return null;
  const m = DATA.maps[cur];
  if (view.kind === "final") return ta.value.trim() !== finalOf(m).trim() ? "the final question" : null;
  if (view.kind !== "arrow") return null;
  const a = m.arrows.find(x => x.n === view.n);
  return ta.value.trim() !== answerOf(m, a).trim() ? `arrow ${a.n}` : null;
}
// Export needs an answer for every arrow and the final question (his ruling, 2026-12-02, made when one page had both maps).
function ranges(ns) {
  const out = [];
  for (let i = 0; i < ns.length; i++) {
    let j = i;
    while (j + 1 < ns.length && ns[j + 1] === ns[j] + 1) j++;
    out.push(j > i ? `${ns[i]}\u2013${ns[j]}` : `${ns[i]}`);
    i = j;
  }
  return out.join(", ");
}
function missingList() {
  const m = DATA.maps[cur], parts = [];
  const arrows = m.arrows.filter(a => !answerOf(m, a).trim()).map(a => a.n);
  if (arrows.length) parts.push((arrows.length === 1 ? "arrow " : "arrows ") + ranges(arrows));
  if (!finalOf(m).trim()) parts.push("the final question");
  return parts;
}
function openExport() {
  hideTip();
  const u = unsavedText(), note = $("unsavedNote"), miss = missingList(), mn = $("missingNote");
  note.textContent = u ? `The answer you are writing for ${u} isn't saved, so it isn't in the file.` : "";
  note.hidden = !u;
  mn.innerHTML = miss.length ? `<p>You can export once every arrow and the final question have an answer. Still missing: ${esc(miss.join(" and "))}.</p>` : "";
  mn.hidden = !miss.length;
  $("exportDocx").disabled = $("exportPdf").disabled = miss.length > 0;
  $("nameInput").value = saved.name || "";
  openDlg("exportDlg");
}
function formHTML() {
  let h = `<h1>Concept Maps</h1><div class="pf-sub">${esc(CFG.course)}</div>
    <p>Name: ${studentName() ? esc(studentName()) : "_______________________________"}</p><p class="pf-muted">Exported ${esc(exportDate())}</p>`;
  DATA.maps.forEach((m, mi) => {
    h += `<section class="pf-map${mi ? " pf-brk" : ""}"><h2>${esc(m.title)}</h2><p class="pf-muted">${doneCount(m)} of ${m.arrows.length} arrows answered.</p>`;
    m.arrows.forEach(a => {
      const ans = answerOf(m, a).trim();
      h += `<div class="pf-arrow"><div class="pf-head"><b>${a.n}. ${a.from} ${relSym(a)} ${a.to}</b>${wsHint(mi, a)}</div>`
        + `<div class="pf-boxes">${boxTitle(mi, a.from)} ${relSym(a)} ${boxTitle(mi, a.to)}</div>`
        + (ans ? `<div class="pf-answer">${esc(ans)}</div>` : `<div class="pf-answer pf-none">No answer saved.</div>`) + `</div>`;
    });
    const fa = finalOf(m).trim();
    h += `<div class="pf-arrow"><div class="pf-head"><b>Final question</b></div><div class="pf-boxes">${stashHTML(`fq-${mi}`)}</div>`
      + (fa ? `<div class="pf-answer">${esc(fa)}</div>` : `<div class="pf-answer pf-none">No answer saved.</div>`) + `</div>`;
    h += `</section>`;
  });
  return h;
}
function exportPdf() {
  if (missingList().length) return;
  const f = $("printForm");
  f.innerHTML = formHTML(); typeset(f);
  closeDlg("exportDlg");
  const title = document.title;
  const done = () => { document.body.classList.remove("m2-exporting"); document.title = title; window.removeEventListener("afterprint", done); };
  window.addEventListener("afterprint", done);
  document.title = fileBase();
  document.body.classList.add("m2-exporting");
  window.print();
}

// Word: a minimal .docx (four XML parts in an uncompressed zip)
const xesc = s => String(s).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
function wrun(text, o = {}) {
  let p = "";
  if (o.b) p += "<w:b/>";
  if (o.i) p += "<w:i/>";
  if (o.color) p += `<w:color w:val="${o.color}"/>`;
  if (o.sz) p += `<w:sz w:val="${o.sz}"/><w:szCs w:val="${o.sz}"/>`;
  if (o.sub) p += `<w:vertAlign w:val="subscript"/>`;
  else if (o.sup) p += `<w:vertAlign w:val="superscript"/>`;
  return `<w:r>${p ? `<w:rPr>${p}</w:rPr>` : ""}<w:t xml:space="preserve">${xesc(text)}</w:t></w:r>`;
}
function wpara(runs, o = {}) {
  let p = "";
  if (o.keep) p += "<w:keepNext/>";
  if (o.brk) p += "<w:pageBreakBefore/>";
  if (o.before !== undefined || o.after !== undefined) p += `<w:spacing w:before="${o.before || 0}" w:after="${o.after === undefined ? 80 : o.after}"/>`;
  return `<w:p>${p ? `<w:pPr>${p}</w:pPr>` : ""}${runs}</w:p>`;
}
const wruns = (runs, o = {}) => runs.map(([t, f]) => wrun(t, Object.assign({}, o, { i: f.includes("i"), sub: f.includes("s"), sup: f.includes("p") }))).join("");
function documentXML() {
  const gray = { color: "444444" };
  let b = wpara(wrun("Concept Maps", { b: true, sz: 34, color: "800000" }), { after: 0 })
    + wpara(wrun(CFG.course, gray), { after: 200 })
    + wpara(wrun("Name: " + (studentName() || "_______________________________")))
    + wpara(wrun("Exported " + exportDate(), gray), { after: 120 });
  DATA.maps.forEach((m, mi) => {
    b += wpara(wrun(m.title, { b: true, sz: 28, color: "800000" }), { keep: true, brk: mi > 0, before: mi ? 0 : 280, after: 40 });
    b += wpara(wrun(`${doneCount(m)} of ${m.arrows.length} arrows answered.`, gray), { after: 120 });
    m.arrows.forEach(a => {
      const sym = a.both ? "↔" : a.fail ? "↛" : "→", small = { color: "444444", sz: 21 };
      let head = wrun(`${a.n}. ${a.from} ${sym} ${a.to}`, { b: true, sz: 24 });
      if (a.wsHintRuns) head += wrun(" (", gray) + wruns(a.wsHintRuns, gray) + wrun(")", gray);
      b += wpara(head, { keep: true, before: 200, after: 20 });
      b += wpara(wruns(m.boxes[a.from].titleRuns, small) + wrun(` ${sym} `, small) + wruns(m.boxes[a.to].titleRuns, small), { keep: true, after: 60 });
      const ans = answerOf(m, a).trim();
      if (ans) ans.split(/\r?\n/).forEach(line => { b += wpara(wrun(line)); });
      else b += wpara(wrun("No answer saved.", { i: true, color: "666666" }));
    });
    const fa = finalOf(m).trim();
    b += wpara(wrun("Final question", { b: true, sz: 24 }), { keep: true, before: 200, after: 20 });
    b += wpara(wruns(m.finalRuns, { color: "444444", sz: 21 }), { keep: true, after: 60 });
    if (fa) fa.split(/\r?\n/).forEach(line => { b += wpara(wrun(line)); });
    else b += wpara(wrun("No answer saved.", { i: true, color: "666666" }));
  });
  return `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>${b}`
    + `<w:sectPr><w:pgSz w:w="12240" w:h="15840"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="720" w:footer="720" w:gutter="0"/></w:sectPr></w:body></w:document>`;
}
const DOCX_PARTS = {
  "[Content_Types].xml": `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/></Types>`,
  "_rels/.rels": `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>`,
  "word/_rels/document.xml.rels": `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>`,
  "word/styles.xml": `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="Times New Roman" w:cs="Times New Roman"/><w:sz w:val="22"/><w:szCs w:val="22"/><w:lang w:val="en-US"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:after="80" w:line="264" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style></w:styles>`
};
const CRC_TABLE = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
function crc32(b) { let c = 0xFFFFFFFF; for (let i = 0; i < b.length; i++) c = CRC_TABLE[(c ^ b[i]) & 0xFF] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; }
function zipStore(files) {
  const enc = new TextEncoder(), d = new Date(), out = [], central = [];
  const time = (d.getHours() << 11) | (d.getMinutes() << 5) | (d.getSeconds() >> 1);
  const date = ((d.getFullYear() - 1980) << 9) | ((d.getMonth() + 1) << 5) | d.getDate();
  let offset = 0, cdSize = 0;
  for (const [name, text] of files) {
    const nm = enc.encode(name), data = enc.encode(text), crc = crc32(data);
    const h = new DataView(new ArrayBuffer(30));
    [[0, 0x04034b50, 4], [4, 20, 2], [6, 0, 2], [8, 0, 2], [10, time, 2], [12, date, 2], [14, crc, 4], [18, data.length, 4], [22, data.length, 4], [26, nm.length, 2], [28, 0, 2]]
      .forEach(([o, v, n]) => n === 4 ? h.setUint32(o, v, true) : h.setUint16(o, v, true));
    out.push(new Uint8Array(h.buffer), nm, data);
    const c = new DataView(new ArrayBuffer(46));
    [[0, 0x02014b50, 4], [4, 20, 2], [6, 20, 2], [8, 0, 2], [10, 0, 2], [12, time, 2], [14, date, 2], [16, crc, 4], [20, data.length, 4], [24, data.length, 4], [28, nm.length, 2], [30, 0, 2], [32, 0, 2], [34, 0, 2], [36, 0, 2], [38, 0, 4], [42, offset, 4]]
      .forEach(([o, v, n]) => n === 4 ? c.setUint32(o, v, true) : c.setUint16(o, v, true));
    central.push(new Uint8Array(c.buffer), nm);
    offset += 30 + nm.length + data.length; cdSize += 46 + nm.length;
  }
  const e = new DataView(new ArrayBuffer(22));
  [[0, 0x06054b50, 4], [4, 0, 2], [6, 0, 2], [8, files.length, 2], [10, files.length, 2], [12, cdSize, 4], [16, offset, 4], [20, 0, 2]]
    .forEach(([o, v, n]) => n === 4 ? e.setUint32(o, v, true) : e.setUint16(o, v, true));
  const parts = [...out, ...central, new Uint8Array(e.buffer)], all = new Uint8Array(parts.reduce((s, p) => s + p.length, 0));
  let k = 0; for (const p of parts) { all.set(p, k); k += p.length; }
  return all;
}
const makeDocx = () => zipStore([...Object.entries(DOCX_PARTS).slice(0, 1), ["word/document.xml", documentXML()], ...Object.entries(DOCX_PARTS).slice(1)]);
function exportDocx() {
  if (missingList().length) return;
  const url = URL.createObjectURL(new Blob([makeDocx()], { type: "application/vnd.openxmlformats-officedocument.wordprocessingml.document" }));
  const link = document.createElement("a");
  link.href = url; link.download = fileBase() + ".docx";
  document.body.appendChild(link); link.click(); link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 10000);
}

// ---------------------------------------------------------------- progress file
// Save progress downloads every answer to the worksheet's maps, finished or not, with the time each was last saved.
// Load progress merges a file in answer by answer, keeping whichever version was saved later,
// so an old file never overwrites newer work in this browser.
const PROGRESS_KIND = CFG.progressKind;
function localDate() { const d = new Date(), z = n => String(n).padStart(2, "0"); return `${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())}`; }
function progressPayload() {
  return { kind: PROGRESS_KIND, version: 1, saved: new Date().toISOString(), name: saved.name || "", answers: saved.answers, times: saved.times };
}
function progressNote(text) { const n = $("progressNote"); n.textContent = text; n.hidden = !text; }
function saveProgress() {
  hideTip();
  saved = fromStore() || saved;   // with whatever another map's page has saved since this one opened
  const n = Object.values(saved.answers).filter(v => v.trim()).length;
  if (!n) { progressNote("There are no saved answers yet."); return; }
  const fname = `Concept map progress${studentName() ? " - " + studentName().replace(/[\\/:*?"<>|]+/g, "").trim() : ""} - ${localDate()}.json`;
  const url = URL.createObjectURL(new Blob([JSON.stringify(progressPayload(), null, 1)], { type: "application/json" }));
  const link = document.createElement("a");
  link.href = url; link.download = fname;
  document.body.appendChild(link); link.click(); link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 10000);
  const u = unsavedText();
  progressNote(`Downloaded ${fname}, with ${n} ${n === 1 ? "answer" : "answers"}.` + (u ? ` The answer you are writing for ${u} isn't saved, so it isn't in the file.` : ""));
}
function mergeProgress(data) {
  if (!data || data.kind !== PROGRESS_KIND || typeof data.answers !== "object") return "This file isn't a progress file from this page.";
  const fileA = data.answers || {}, fileT = data.times || {}, valid = new Set(DATA.keys);   // the keys of every map on the worksheet
  let fromFile = 0, keptHere = 0;
  update(s => {
    for (const k of new Set([...Object.keys(fileA), ...Object.keys(fileT)])) {
      if (!valid.has(k)) continue;
      const af = typeof fileA[k] === "string" ? fileA[k] : "", ah = s.answers[k] || "";
      const tf = +fileT[k] || 0, th = +s.times[k] || 0;
      if (af.trim() === ah.trim()) { if (tf > th) s.times[k] = tf; continue; }
      if (tf > th || (tf === th && !ah.trim())) {
        if (af.trim()) { s.answers[k] = af; fromFile++; } else delete s.answers[k];
        if (tf) s.times[k] = tf;
      } else if (af.trim() && ah.trim()) keptHere++;
    }
    if (!(s.name || "").trim() && typeof data.name === "string") s.name = data.name;
  });
  render();
  if (!fromFile && !keptHere) return "Every answer in the file is already in this browser.";
  if (!fromFile) return `The ${keptHere === 1 ? "answer that differs was" : keptHere + " answers that differ were"} saved later in this browser, so none came from the file.`;
  return `Loaded ${fromFile} ${fromFile === 1 ? "answer" : "answers"} from the file.`
    + (keptHere ? ` ${keptHere} ${keptHere === 1 ? "answer" : "answers"} in this browser had been saved later, so ${keptHere === 1 ? "it was" : "they were"} kept.` : "");
}
function loadProgress(file) {
  const u = unsavedText();
  if (u) { progressNote(`Save the answer you are writing for ${u} first, or loading will replace it.`); return; }
  file.text().then(t => { let data = null; try { data = JSON.parse(t); } catch (e) {} progressNote(mergeProgress(data)); })
    .catch(() => progressNote("This file couldn't be read."));
}

// ---------------------------------------------------------------- start
function openDlg(id) { $(id).classList.add("is-open"); }
function closeDlg(id) { $(id).classList.remove("is-open"); }
function init() {
  PRACTICE_LABEL = $("practiceBtn").textContent.trim();
  document.body.appendChild($("printForm"));   // printed on its own, outside the page
  $("practiceBtn").onclick = () => practice ? endPractice() : startPractice();
  $("aboutBtn").onclick = () => { $("aboutInstr").innerHTML = `<h2>From the worksheet, ${esc(DATA.maps[cur].title)}</h2>` + stashHTML(`in-${cur}`); openDlg("about"); };
  $("aboutClose").onclick = () => closeDlg("about");
  $("exportBtn").onclick = openExport;
  $("exportClose").onclick = () => closeDlg("exportDlg");
  ["about", "exportDlg"].forEach(id => $(id).addEventListener("click", e => { if (e.target.id === id) closeDlg(id); }));
  $("nameInput").oninput = () => { const v = $("nameInput").value; update(s => { s.name = v; }); };
  $("exportDocx").onclick = exportDocx;
  $("exportPdf").onclick = exportPdf;
  $("saveProgress").onclick = saveProgress;
  $("loadProgress").onclick = () => { progressNote(""); $("progressFile").click(); };
  $("progressFile").onchange = e => { const f = e.target.files[0]; e.target.value = ""; if (f) loadProgress(f); };
  document.addEventListener("keydown", e => {
    if (e.key !== "Escape") return;
    for (const id of ["about", "exportDlg"]) if ($(id).classList.contains("is-open")) { closeDlg(id); return; }
    if (!practice && view.kind !== "none") { view = { kind: "none" }; render(); }
  });
  document.addEventListener("click", e => { if (!e.target.closest(".hit-box")) hideTip(); });
  buildStash(); setupMaps(); render();
}
window.addEventListener("load", init);
