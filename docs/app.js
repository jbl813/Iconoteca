const REPO = "https://raw.githubusercontent.com/jbl813/Iconoteca/main/";
const STYLES = ["lineal-color","flat-black","flat-white","outline-black","outline-white","flat-color","neon","pastel","duotone","gradient"];
const LABELS = {"lineal-color":"Lineal Color","flat-black":"Flat Preto","flat-white":"Flat Branco","outline-black":"Outline Preto","outline-white":"Outline Branco","flat-color":"Flat Color","neon":"Neon","pastel":"Pastel","duotone":"Duotone","gradient":"Gradient"};
const DARK_STYLES = new Set(["flat-white","outline-white","neon"]);
const state = { q:"", cat:"all", style:"lineal-color", shown:120, darkBg:false };
let icons = [];
let current = null;

async function loadData() {
  try {
    const r = await fetch(REPO + "icons.json");
    const j = await r.json();
    return j.icons;
  } catch (e) {
    const r = await fetch("../icons.json");
    const j = await r.json();
    return j.icons;
  }
}

function iconUrl(icon, kind) {
  const p = icon.styles[state.style][kind];
  return REPO + p;
}

function tileBg() {
  if (state.darkBg) return "#2b2d31";
  return DARK_STYLES.has(state.style) ? "#2b2d31" : "#ffffff";
}

function renderStyles() {
  const el = document.getElementById("styles");
  el.innerHTML = STYLES.map(s =>
    `<button data-style="${s}" class="${s === state.style ? "active" : ""}">${LABELS[s]}</button>`
  ).join("");
  el.querySelectorAll("button").forEach(b => b.onclick = () => {
    state.style = b.dataset.style; state.shown = 120;
    renderStyles(); renderGrid();
  });
}

function renderCats() {
  const counts = {};
  icons.forEach(i => counts[i.category] = (counts[i.category] || 0) + 1);
  const cats = Object.keys(counts).sort();
  const total = icons.length;
  const el = document.getElementById("cats");
  el.innerHTML = `<li data-cat="all" class="${state.cat === "all" ? "active" : ""}">Todas <span>${total}</span></li>` +
    cats.map(c => `<li data-cat="${c}" class="${state.cat === c ? "active" : ""}">${c} <span>${counts[c]}</span></li>`).join("");
  el.querySelectorAll("li").forEach(li => li.onclick = () => {
    state.cat = li.dataset.cat; state.shown = 120;
    renderCats(); renderGrid();
  });
}

function filtered() {
  const q = state.q.trim().toLowerCase();
  return icons.filter(i =>
    (state.cat === "all" || i.category === state.cat) &&
    (!q || i.name.toLowerCase().includes(q) || i.category.toLowerCase().includes(q)));
}

function renderGrid() {
  const list = filtered();
  const show = list.slice(0, state.shown);
  const grid = document.getElementById("grid");
  const bg = tileBg();
  grid.innerHTML = show.map(i => `
    <button class="tile" data-name="${i.name}" style="background:${bg}" title="${i.name}">
      <span class="quick-dl" data-name="${i.name}" title="Baixar SVG rápido"><svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12"/><path d="m6 11 6 6 6-6"/><path d="M4 21h16"/></svg></span>
      <img loading="lazy" src="${iconUrl(i, "svg")}" alt="${i.name}">
      <span class="tile-name">${i.name}</span>
    </button>`).join("");
  grid.querySelectorAll(".tile").forEach(t => t.onclick = () => openModal(t.dataset.name));
  grid.querySelectorAll(".quick-dl").forEach(q => q.onclick = e => {
    e.stopPropagation();
    const icon = icons.find(i => i.name === q.dataset.name);
    if (icon) downloadIcon(icon, "svg");
  });
  document.getElementById("showing").textContent =
    `Mostrando ${show.length} de ${list.length} ícones`;
  document.getElementById("more").style.display = list.length > state.shown ? "block" : "none";
  document.getElementById("count").textContent = icons.length;
}

function openModal(name) {
  current = icons.find(i => i.name === name);
  if (!current) return;
  document.getElementById("m-name").textContent = current.name;
  document.getElementById("m-cat").textContent = current.category + " · " + LABELS[state.style];
  document.getElementById("preview").innerHTML =
    `<img src="${iconUrl(current, "svg")}" alt="${current.name}">`;
  document.getElementById("preview").style.background = tileBg();
  document.getElementById("m-status").textContent = "";
  document.getElementById("modal").classList.remove("hidden");
}

function closeModal() { document.getElementById("modal").classList.add("hidden"); }

// Baixa um ícone direto da grade, sem abrir o modal
async function downloadIcon(icon, kind) {
  try {
    const r = await fetch(REPO + icon.styles[state.style][kind]);
    const blob = await r.blob();
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `${icon.name}-${state.style}.${kind}`;
    a.click();
    URL.revokeObjectURL(a.href);
  } catch (e) { /* falha silenciosa: o usuário pode abrir o modal */ }
}

async function download(kind) {
  if (!current) return;
  const st = document.getElementById("m-status");
  st.textContent = "Baixando…";
  try {
    if (kind === "png") { await downloadPng(); st.textContent = "Baixado!"; return; }
    const r = await fetch(iconUrl(current, kind));
    const blob = await r.blob();
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `${current.name}-${state.style}.${kind}`;
    a.click();
    URL.revokeObjectURL(a.href);
    st.textContent = "Baixado!";
  } catch (e) { st.textContent = "Falha no download. Tente novamente."; }
}

// PNG gerado no navegador a partir do SVG: o repo publica só SVGs
// (os PNGs de 128 px não vão no ZIP), então baixar o .png direto do
// GitHub daria 404. Rasteriza o SVG em 512x512 com fundo transparente.
async function downloadPng() {
  const r = await fetch(iconUrl(current, "svg"));
  let svg = await r.text();
  if (!/width=/.test(svg)) svg = svg.replace("<svg", '<svg width="512" height="512"');
  const blob = new Blob([svg], { type: "image/svg+xml;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  try {
    const img = await new Promise((res, rej) => {
      const im = new Image();
      im.onload = () => res(im);
      im.onerror = rej;
      im.src = url;
    });
    const c = document.createElement("canvas");
    c.width = 512; c.height = 512;
    c.getContext("2d").drawImage(img, 0, 0, 512, 512);
    const a = document.createElement("a");
    a.href = c.toDataURL("image/png");
    a.download = `${current.name}-${state.style}.png`;
    a.click();
  } finally { URL.revokeObjectURL(url); }
}

async function copySvg() {
  if (!current) return;
  const st = document.getElementById("m-status");
  try {
    const r = await fetch(iconUrl(current, "svg"));
    await navigator.clipboard.writeText(await r.text());
    st.textContent = "SVG copiado!";
  } catch (e) { st.textContent = "Não foi possível copiar."; }
}

async function copyUrl() {
  if (!current) return;
  const st = document.getElementById("m-status");
  try {
    await navigator.clipboard.writeText(iconUrl(current, "svg"));
    st.textContent = "Link copiado!";
  } catch (e) { st.textContent = "Não foi possível copiar."; }
}

document.getElementById("search").addEventListener("input", e => {
  state.q = e.target.value; state.shown = 120; renderGrid();
});
document.getElementById("more").onclick = () => { state.shown += 240; renderGrid(); };
document.getElementById("close").onclick = closeModal;
document.addEventListener("keydown", e => { if (e.key === "Escape") closeModal(); });
document.getElementById("modal").addEventListener("click", e => { if (e.target.id === "modal") closeModal(); });
document.getElementById("dl-svg").onclick = () => download("svg");
document.getElementById("dl-png").onclick = () => download("png");
document.getElementById("cp-svg").onclick = copySvg;
document.getElementById("cp-url").onclick = copyUrl;
document.getElementById("bg-light").onclick = () => { state.darkBg = false; syncBg(); renderGrid(); };
document.getElementById("bg-dark").onclick = () => { state.darkBg = true; syncBg(); renderGrid(); };
function syncBg() {
  document.getElementById("bg-light").classList.toggle("active", !state.darkBg);
  document.getElementById("bg-dark").classList.toggle("active", state.darkBg);
}

loadData().then(list => {
  icons = list;
  renderStyles(); renderCats(); renderGrid();
}).catch(() => {
  document.getElementById("grid").innerHTML =
    "<p>Não foi possível carregar o catálogo. Verifique a conexão e recarregue a página.</p>";
});
