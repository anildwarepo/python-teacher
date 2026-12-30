// Theme, menu, tabs, copy buttons, progress and search. No libraries needed.
const $ = (s, root = document) => root.querySelector(s);
const $$ = (s, root = document) => [...root.querySelectorAll(s)];
const base = document.body.dataset.base;
const page = document.body.dataset.page;
const store = {
  get(key) { try { return localStorage.getItem(key); } catch { return null; } },
  set(key, value) { try { localStorage.setItem(key, value); } catch { /* private mode */ } },
};

$(".theme").onclick = () => {
  const root = document.documentElement;
  const dark = root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
  root.dataset.theme = dark ? "light" : "dark";
  store.set("py-theme", root.dataset.theme);
};

const menu = $(".menu"), nav = $("#nav");
function toggleMenu(open) { nav.classList.toggle("open", open); menu.setAttribute("aria-expanded", nav.classList.contains("open")); }
menu.onclick = () => toggleMenu();
$("#nav [aria-current]")?.scrollIntoView({ block: "center" });
scrollTo(0, 0);

// ----- tabs -----
const tabs = $$("[role=tab]");
function choose(tab, focus) {
  for (const t of tabs) {
    const on = t === tab;
    t.setAttribute("aria-selected", on);
    t.tabIndex = on ? 0 : -1;
    $("#" + t.getAttribute("aria-controls")).hidden = !on;
  }
  if (focus) tab.focus();
}
tabs.forEach((tab, i) => {
  tab.onclick = () => choose(tab);
  tab.onkeydown = (event) => {
    const step = { ArrowRight: 1, ArrowLeft: -1 }[event.key];
    if (step) choose(tabs[(i + step + tabs.length) % tabs.length], true);
  };
});
if (tabs.length) choose(tabs[0]);

// ----- copy buttons -----
for (const block of $$(".code")) {
  const button = Object.assign(document.createElement("button"), { className: "copy", type: "button", textContent: "Copy" });
  button.onclick = async () => {
    try { await navigator.clipboard.writeText($("pre", block).innerText); button.textContent = "Copied"; }
    catch { button.textContent = "Select and copy"; }
    setTimeout(() => (button.textContent = "Copy"), 1500);
  };
  block.append(button);
}

// ----- progress -----
let done;
try { done = new Set(JSON.parse(store.get("py-done") || "[]")); } catch { done = new Set(); }
function showProgress() {
  $$("a[data-page]").forEach((a) => a.classList.toggle("is-done", done.has(a.dataset.page)));
  const button = $(".done");
  if (button) {
    button.setAttribute("aria-pressed", done.has(page));
    button.textContent = done.has(page) ? "✓ Done" : "Mark as done";
  }
  const meter = $(".meter");
  if (meter) {
    const all = $$(".dots a");
    const count = all.filter((a) => done.has(a.dataset.page)).length;
    $("span", meter).style.width = (100 * count) / all.length + "%";
    meter.setAttribute("aria-valuenow", count);
    $("#count").textContent = `${count} of ${all.length} done`;
    const next = all.find((a) => !done.has(a.dataset.page));
    if (count && next) { $("#start").href = next.href; $("#start").textContent = `Continue: ${next.title}`; }
  }
}
$(".done")?.addEventListener("click", () => {
  done.has(page) ? done.delete(page) : done.add(page);
  store.set("py-done", JSON.stringify([...done]));
  showProgress();
});
showProgress();

// ----- search -----
const input = $("#search"), results = $("#results");
const safe = (text) => text.replace(/[&<>"]/g, (c) => `&#${c.charCodeAt(0)};`);
function snippet(text, at, length) {
  const start = Math.max(0, at - 35);
  return (start ? "…" : "") + safe(text.slice(start, at)) + `<mark>${safe(text.slice(at, at + length))}</mark>` + safe(text.slice(at + length, at + length + 50)) + "…";
}
input.oninput = () => {
  const q = input.value.trim().toLowerCase();
  results.hidden = q.length < 2;
  if (results.hidden) return;
  const found = window.COURSE.map((p) => {
    const text = p.x.toLowerCase();
    return { p, at: text.indexOf(q), score: (p.t.toLowerCase().includes(q) ? 50 : 0) + text.split(q).length - 1 };
  }).filter((r) => r.score).sort((a, b) => b.score - a.score).slice(0, 8);
  results.innerHTML = found.map(({ p, at }) =>
    `<a href="${base}${p.u}"><b>${safe(p.t)}</b><small>${safe(p.l)}</small>${at < 0 ? "" : `<small>${snippet(p.x, at, q.length)}</small>`}</a>`
  ).join("") || "<p>Nothing found. Try a shorter word.</p>";
};
document.addEventListener("click", (event) => { if (!event.target.closest(".search")) results.hidden = true; });
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") { results.hidden = true; toggleMenu(false); }
  if (event.key === "/" && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) { event.preventDefault(); input.focus(); }
});
