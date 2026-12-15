<!-- Test steps for a written concept map page, driven by the page's hash; see run.sh and preview.py. -->
<script>
window.addEventListener("load", () => setTimeout(() => {
  const steps = location.hash.slice(1).split("&").filter(Boolean);
  const screenPt = (x, y) => { const svg = document.getElementById("map-" + cur); const pt = svg.createSVGPoint(); pt.x = x; pt.y = y; return pt.matrixTransform(svg.getScreenCTM()); };
  const log = [];
  for (const step of steps) {
    const [k, v] = step.split("=");
    try {
      if (k === "measure") { const wide = [...document.querySelectorAll("body *")].filter(e => e.getBoundingClientRect().right > document.documentElement.clientWidth + 1).slice(0, 6).map(e => e.tagName + "." + (e.className && e.className.baseVal === undefined ? e.className : "")); log.push("inner " + innerWidth + " client " + document.documentElement.clientWidth + " scroll " + document.documentElement.scrollWidth + " wide: " + wide.join(", ")); }
      if (k === "styles") { for (const e of [document.documentElement, document.body, document.getElementById("printForm")]) { const c = getComputedStyle(e); log.push(e.tagName + " border:" + c.border + " outline:" + c.outline + " shadow:" + c.boxShadow + " bg:" + c.backgroundColor + " pad:" + c.padding + " margin:" + c.margin); } }
      if (k === "seedall") { update(s => { DATA.maps.forEach(m => { m.arrows.forEach(a => { s.answers[key(m, a)] = "Answer to arrow " + a.n + "."; }); s.answers[finalKey(m)] = "Final answer."; }); if (v) delete s.answers[v]; }); render(); }
      // KaTeX failures anywhere on the page, the hidden stash and the About text included
      if (k === "katex") { document.getElementById("aboutBtn").click(); const f = document.getElementById("printForm"); f.innerHTML = formHTML(); typeset(f);
        const errs = [...document.querySelectorAll(".katex-error")]; log.push("KATEX errors=" + errs.length + " " + errs.slice(0, 4).map(e => e.getAttribute("title") || e.textContent).join(" ; ")); f.innerHTML = ""; }
      if (k === "btns") log.push("docx disabled=" + document.getElementById("exportDocx").disabled + " pdf disabled=" + document.getElementById("exportPdf").disabled);
      if (k === "mergetest") {
        update(s => { s.answers = { "1:A>D": "browser new", "1:B>D": "browser old", "1:G>J": "same" };
          s.times = { "1:A>D": 200, "1:B>D": 100, "1:G>J": 50, "1:final": 300 }; s.name = ""; });
        const file = { kind: "math21100-concept-maps-progress", version: 1, name: "From File",
          answers: { "1:A>D": "file old", "1:B>D": "file new", "1:G>J": "same", "1:final": "file final", "2:A>B": "file only", "9:Z>Z": "unknown" },
          times: { "1:A>D": 150, "1:B>D": 180, "1:G>J": 60, "1:final": 250, "2:A>B": 10, "9:Z>Z": 5 } };
        log.push("MSG " + mergeProgress(file));
        log.push("STATE " + JSON.stringify(saved.answers) + " TIMES " + JSON.stringify(saved.times) + " NAME " + saved.name);
        log.push("BAD " + mergeProgress({ kind: "something else", answers: {} }) + " / " + mergeProgress(null));
        log.push("SAME " + mergeProgress(file));
        const payload = progressPayload(); log.push("PAYLOAD keys " + Object.keys(payload).join(",") + " answers " + Object.keys(payload.answers).length);
        openArrow(5, false); const t = document.getElementById("ans"); t.value = "typing"; 
        loadProgress(new File([JSON.stringify(file)], "p.json")); log.push("BLOCK " + document.getElementById("progressNote").textContent);
      }
      if (k === "roundtrip") {
        update(s => { s.answers = {}; s.times = {}; }); render();
        const f = { kind: "math21100-concept-maps-progress", version: 1, name: "R", answers: { "2:R>W": "from a real file" }, times: { "2:R>W": 1 } };
        loadProgress(new File([JSON.stringify(f)], "p.json"));
        setTimeout(() => { const d = document.createElement("div"); d.id = "rt"; d.textContent = "RT " + document.getElementById("progressNote").textContent + " | " + JSON.stringify(saved.answers); document.body.appendChild(d); }, 4000);
      }
      if (k === "light") document.documentElement.removeAttribute("data-theme");
      if (k === "dark") document.documentElement.setAttribute("data-theme", "dark");
      if (k === "seed2") {
        update(s => { [["1:A>D", 1], ["1:B>D", 2], ["1:G>J", 8], ["2:A>B", 1], ["2:R>W", 26]].forEach(([kk, n]) => { s.answers[kk] = "(Your answer to arrow " + n + " appears here, with its line breaks.)\nSecond line of the answer."; });
          s.answers["1:final"] = "(Your answer to the final question of Map 1 appears here.)"; s.answers["2:final"] = "(Your answer to the final question of Map 2 appears here.)";
          s.name = "Student Name"; }); render();
      }
      // the other map's page, open in another tab, saves an answer after this page has loaded; then this page saves one
      if (k === "othertab") {
        const o = JSON.parse(localStorage.getItem(STORE) || "{}"); o.answers = o.answers || {}; o.times = o.times || {};
        const ok = DATA.maps[0].key === "1" ? "2:A>B" : "1:A>D"; o.answers[ok] = "saved in the other tab"; o.times[ok] = Date.now();
        localStorage.setItem(STORE, JSON.stringify(o));
        openArrow(1, false); const t = document.getElementById("ans"); t.value = "saved in this tab"; document.querySelector("#panel [data-save]").click();
        const now = JSON.parse(localStorage.getItem(STORE)).answers;
        log.push("OTHERTAB other=" + JSON.stringify(now[ok]) + " this=" + JSON.stringify(now[key(DATA.maps[0], DATA.maps[0].arrows[0])]));
      }
      if (k === "arrow") openArrow(+v, false);
      if (k === "type") { const t = document.getElementById("ans"); t.value = decodeURIComponent(v); t.dispatchEvent(new Event("input")); }
      if (k === "save") document.querySelector("#panel [data-save]").click();
      if (k === "hint") document.querySelector("[data-hint]").click();
      if (k === "final") document.querySelector("[data-final]").click();
      if (k === "side") document.querySelector(`[data-side="${v}"]`).click();
      if (k === "box") openBox(v);
      if (k === "export") document.getElementById("exportBtn").click();
      if (k === "about") document.getElementById("aboutBtn").click();
      if (k === "practice") { Math.random = () => +v / 100; document.getElementById("practiceBtn").click(); }
      if (k === "reveal") document.querySelector("[data-reveal]").click();
      if (k === "scroll") window.scrollTo(0, +v);
      if (k === "clickarrow") { const a = DATA.maps[cur].arrows.find(x => x.n === +v); const sp = screenPt(a.cx, a.cy); const t = document.elementFromPoint(sp.x, sp.y); log.push("hit:" + t.getAttribute("class")); t.dispatchEvent(new MouseEvent("click", { bubbles: true })); }
      if (k === "tip") { const b = DATA.maps[cur].boxes[v]; const sp = screenPt(b.x + b.w / 2, b.y + b.h / 2); const t = document.elementFromPoint(sp.x, sp.y); log.push("hit:" + t.getAttribute("class")); t.dispatchEvent(new MouseEvent("mouseenter", { clientX: sp.x, clientY: sp.y })); }
      if (k === "form") { const f = document.getElementById("printForm"); f.innerHTML = formHTML(); typeset(f); document.body.classList.add("m2-exporting"); }
      if (k === "docx") { const b = makeDocx(); let s = ""; for (let i = 0; i < b.length; i++) s += String.fromCharCode(b[i]); const pre = document.createElement("pre"); pre.id = "docx64"; pre.textContent = btoa(s); document.body.appendChild(pre); }
    } catch (e) { log.push("ERR " + step + " " + e); }
  }
  if (log.length) { const d = document.createElement("div"); d.id = "testlog"; d.textContent = log.join(" | "); d.style.cssText = "position:fixed;bottom:0;left:0;background:#ff0;color:#000;font:12px monospace;z-index:99"; document.body.appendChild(d); }
}, 2500));
window.addEventListener("error", e => { const d = document.createElement("div"); d.id = "jserr"; d.textContent = "JSERR " + e.message; d.style.cssText = "position:fixed;top:0;left:0;background:#f88;color:#000;z-index:99"; document.body.appendChild(d); });
</script>
