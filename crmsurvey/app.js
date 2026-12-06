"use strict";
const CFG = { container: "iCloud.com.julioaris.elios3prospectos", token: "71243c3249f0e6c59d3713320ff2a3e2d4b8b74f8183d0eaf3ad3aa6d770006b", env: "production" };
const ETAPAS = [["Nuevo", 10], ["Contactado", 20], ["Reunión", 40], ["Propuesta", 60], ["Negociación", 80], ["Ganado", 100], ["Perdido", 0]];
const $ = (s, r = document) => r.querySelector(s);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const S = { base: [], radar: [], visits: new Map(), accounts: new Map(), estados: new Map(), ediciones: new Map(), tags: new Map(),
  prospects: [], tab: "panel", f: { seg: "", pais: "", q: "", etapa: "" }, zone: null, db: null, shared: false, user: "", syncToken: null, ok: false };

// ---------- utilidades ----------
function stableHash(s) { let h = 1469598103934665603n; const M = (1n << 64n) - 1n;
  for (const b of new TextEncoder().encode(s)) { h ^= BigInt(b); h = (h * 1099511628211n) & M; } return h.toString(16); }
const nowISO = () => new Date().toISOString().replace(/\.\d{3}Z$/, "Z");
const fmtD = s => { const d = new Date(s); return isNaN(d) ? "" : d.toLocaleString("es-CL", { dateStyle: "medium", timeStyle: "short" }); };
const usd = n => n >= 1e9 ? "US$ " + (n / 1e9).toFixed(1) + " B" : n >= 1e6 ? "US$ " + (n / 1e6).toFixed(0) + " M" : "US$ " + Math.round(n || 0).toLocaleString("es-CL");
const usdM = n => n >= 1000 ? "US$ " + (n / 1000).toFixed(1) + " B" : "US$ " + Math.round(n) + " M";
const pkey = p => p.origKey || (p.emp + "|" + p.proy);

// ---------- acceso: descifra la base con la clave del equipo ----------
async function descifrar(pass) {
  const buf = Uint8Array.from(atob((await (await fetch("data.enc?" + Date.now())).text()).trim()), c => c.charCodeAt(0));
  const salt = buf.slice(0, 16), iv = buf.slice(16, 28), ct = buf.slice(28);
  const km = await crypto.subtle.importKey("raw", new TextEncoder().encode(pass), "PBKDF2", false, ["deriveKey"]);
  const key = await crypto.subtle.deriveKey({ name: "PBKDF2", salt, iterations: 200000, hash: "SHA-256" }, km, { name: "AES-GCM", length: 256 }, false, ["decrypt"]);
  return JSON.parse(new TextDecoder().decode(await crypto.subtle.decrypt({ name: "AES-GCM", iv }, key, ct)));
}
$("#enter").onclick = async () => {
  const p = $("#pass").value; $("#msg").textContent = "";
  try { S.base = await descifrar(p); sessionStorage.setItem("k", p); }
  catch (e) { $("#msg").textContent = "Clave incorrecta"; return; }
  $("#gate").style.display = "none"; $("#app").style.display = "grid"; rebuild(); route(); iniciarCloud();
};
$("#pass").addEventListener("keydown", e => { if (e.key === "Enter") $("#enter").click(); });
if (sessionStorage.getItem("k")) { $("#pass").value = sessionStorage.getItem("k"); $("#enter").click(); }

// ---------- modelo ----------
const KP = ["pais", "emp", "proy", "sec", "eta", "eg", "reg", "com", "ubi", "des", "cap", "obras", "sit", "fin", "ctr", "url", "seg"];
function aplicar(p) {
  const k = pkey(p), est = S.estados.get(k), ed = S.ediciones.get(k);
  if (!est && !ed) return p;
  const q = { ...p };
  if (est) { q.eta = est.etapa; if (est.link) q.url = est.link; if (est.inactivo) { q.sc = Math.min(q.sc, 5); if (est.etapa !== "Paralizado") q.inv = 0; } }
  if (ed) { q.origKey = k; for (const [f, v] of Object.entries(ed.campos || {})) if (KP.includes(f)) q[f] = v;
    if (ed.inv != null) q.inv = ed.inv; if (ed.campos && ed.campos.sc != null) q.sc = Math.max(0, Math.min(100, parseInt(ed.campos.sc) || 0)); }
  return q;
}
function rebuild() { S.prospects = [...S.radar, ...S.base].map(aplicar).sort((a, b) => b.sc - a.sc); }
const acct = p => S.accounts.get(pkey(p)) || { key: pkey(p), etapa: "Nuevo", responsable: "", valorUSD: 0, probabilidad: 10, proximaAccion: "", notas: "", contactos: [], contactosEditados: {}, contactosOcultos: [], modificado: nowISO() };
const visitsOf = k => [...S.visits.values()].filter(v => v.prospectKey === k && !v.eliminada).sort((a, b) => b.fecha.localeCompare(a.fecha));
function filtrados() {
  const f = S.f, q = f.q.toLowerCase();
  return S.prospects.filter(p => (!f.seg || (p.segs || []).includes(f.seg) || p.seg === f.seg) && (!f.pais || p.pais === f.pais) &&
    (!f.etapa || acct(p).etapa === f.etapa) && (!q || (p.emp + " " + p.proy + " " + p.reg + " " + p.com).toLowerCase().includes(q)));
}

// ---------- iCloud (CloudKit JS) ----------
function setSt(txt, cls) { $("#st").innerHTML = `<i class="dot ${cls || ""}"></i>${esc(txt)}`; }
function iniciarCloud() {
  CloudKit.configure({ containers: [{ containerIdentifier: CFG.container, environment: CFG.env,
    apiTokenAuth: { apiToken: CFG.token, persist: true, signInButton: { id: "apple-sign-in-button", theme: "white-with-outline" }, signOutButton: { id: "apple-sign-out-button", theme: "white-with-outline" } } }] });
  const c = CloudKit.getDefaultContainer(); S.container = c;
  const entrar = async id => { $("#apple-sign-in-button").style.display = "none"; $("#apple-sign-out-button").style.display = "";
    $("#who").textContent = id && id.nameComponents ? (id.nameComponents.givenName || "") : ""; await conectar(); setInterval(() => pull(), 5000); };
  c.setUpAuth().then(id => { if (id) entrar(id); else { setSt("Inicia sesión con tu Apple ID", "bad"); c.whenUserSignsIn().then(entrar); } });
  c.whenUserSignsOut().then(() => location.reload());
}
async function conectar() {
  setSt("Conectando…");
  try {
    const sh = S.container.getDatabaseWithDatabaseScope(CloudKit.DatabaseScope.SHARED);
    const zs = await sh.fetchAllRecordZones();
    const z = (zs.zones || [])[0];
    if (z) { S.db = sh; S.zone = z.zoneID; S.shared = true; }
    else { S.db = S.container.getDatabaseWithDatabaseScope(CloudKit.DatabaseScope.PRIVATE); S.zone = { zoneName: "CRM" }; }
    await pull(true);
  } catch (e) { setSt("Error de conexión: " + (e.message || e), "bad"); }
}
let pulling = false;
async function pull(first) {
  if (!S.db || pulling) return; pulling = true;
  try {
    let more = true, ch = false;
    while (more) {
      const r = await S.db.fetchRecordChanges({ zoneID: S.zone, syncToken: S.syncToken || undefined, resultsLimit: 200 });
      if (r.hasErrors) throw (r.errors[0] || new Error("sin acceso"));
      for (const rec of r.records || []) { if (rec.deleted || rec.recordType !== "Dato" || !rec.fields) continue; S.tags.set(rec.recordName, rec.recordChangeTag); ch = apply(rec) || ch; }
      S.syncToken = r.syncToken; more = r.moreComing;
    }
    S.ok = true; setSt((S.shared ? "Grupo compartido · " : "Anfitrión · ") + "sincronizado " + new Date().toLocaleTimeString("es-CL", { hour: "2-digit", minute: "2-digit", second: "2-digit" }), "ok");
    if (ch || first) { rebuild(); route(true); }
  } catch (e) { setSt("Sin acceso al grupo: " + (e.message || e.ckErrorCode || e), "bad"); }
  pulling = false;
}
function apply(rec) {
  let p; try { p = JSON.parse(rec.fields.payload.value); } catch { return false; }
  const kind = rec.fields.kind.value;
  if (kind === "visit") { const c = S.visits.get(p.id); if (c && c.modificado >= p.modificado) return false; S.visits.set(p.id, p); return true; }
  if (kind === "account") { const c = S.accounts.get(p.key); if (c && c.modificado >= p.modificado) return false; S.accounts.set(p.key, p); return true; }
  if (kind === "estado") { const c = S.estados.get(p.key); if (c && c.fecha >= p.e.fecha) return false; S.estados.set(p.key, { ...p.e }); return true; }
  if (kind === "edicion") { const c = S.ediciones.get(p.key); if (c && c.modificado >= p.modificado) return false; S.ediciones.set(p.key, p); return true; }
  if (kind === "prospect") { const k = pkey(p); if (![...S.radar, ...S.base].some(x => pkey(x) === k)) { S.radar.push(p); return true; } }
  return false;
}
async function guardar(kind, id, payload, intento = 0) {
  const rec = { recordType: "Dato", recordName: id, fields: { kind: { value: kind }, payload: { value: JSON.stringify(payload) }, modificado: { value: Date.now() } } };
  if (S.tags.has(id)) rec.recordChangeTag = S.tags.get(id);
  const r = await S.db.saveRecords([rec], { zoneID: S.zone });
  if (r.hasErrors) { const e = r.errors[0]; if (intento < 2 && /CONFLICT|409/i.test(JSON.stringify(e))) { S.syncToken = null; await pull(); const t = S.tags.get(id); if (t) rec.recordChangeTag = t; else delete rec.recordChangeTag; return guardar(kind, id, payload, intento + 1); }
    alert("No se pudo guardar: " + (e.reason || e.serverErrorCode || "error")); return false; }
  const n = (r.records || [])[0]; if (n) S.tags.set(id, n.recordChangeTag); return true;
}

// ---------- acciones ----------
const autor = () => localStorage.getItem("autor") || S.user || "Web";
async function nuevaVisita(p, texto, resultado) {
  const v = { id: crypto.randomUUID().toUpperCase(), prospectKey: pkey(p), prospectName: p.emp + " — " + p.proy, fecha: nowISO(), contacto: "", resultado: resultado || "Seguimiento",
    comentarios: texto, proximaAccion: "", proximaHecha: false, autor: autor(), modificado: nowISO(), adjuntos: [], eliminada: false };
  S.visits.set(v.id, v); route(true); await guardar("visit", v.id, v);
}
async function moverEtapa(p, etapa) {
  const a = { ...acct(p) }, antes = a.etapa; if (antes === etapa) return;
  a.etapa = etapa; a.probabilidad = (ETAPAS.find(e => e[0] === etapa) || [0, 10])[1]; a.modificado = nowISO();
  S.accounts.set(a.key, a); route(true);
  await guardar("account", "acc-" + stableHash(a.key), a);
  await nuevaVisita(p, "Etapa: " + antes + " → " + etapa, "Seguimiento");
}
async function eliminarVisita(id) {
  const v = S.visits.get(id); if (!v || !confirm("¿Eliminar este comentario?")) return;
  v.eliminada = true; v.modificado = nowISO(); route(true); await guardar("visit", id, v);
}
async function guardarCuenta(p, campos) {
  const a = { ...acct(p), ...campos, modificado: nowISO() }; S.accounts.set(a.key, a); await guardar("account", "acc-" + stableHash(a.key), a);
}

// ---------- vistas ----------
const nav = [["panel", "Panel"], ["clientes", "Clientes"], ["pipeline", "Pipeline"], ["seguimiento", "Seguimiento"], ["manuales", "Míos"]];
function route(keep) {
  $("#nav").innerHTML = nav.map(([k, t]) => `<a class="${S.tab === k ? "on" : ""}" onclick="go('${k}')">${t}</a>`).join("");
  const st = $("#main").scrollTop; $("#main").innerHTML = bar() + ({ panel: vPanel, clientes: vClientes, pipeline: vPipeline, seguimiento: vSeg, manuales: vManuales }[S.tab])();
  if (keep) $("#main").scrollTop = st; if (S.tab === "pipeline") dnd(); if (S.open) abrirD(S.open, true);
}
window.go = t => { S.tab = t; if (t !== "pipeline") S.f.etapa = S.f.etapa; route(); };
function opts(arr, cur, all) { return `<option value="">${all}</option>` + arr.map(x => `<option ${x === cur ? "selected" : ""}>${esc(x)}</option>`).join(""); }
function bar() {
  if (S.tab === "seguimiento") return `<div class="bar"><b>Actividad del equipo</b><span class="mut">se actualiza sola cada 5 s</span></div>`;
  const paises = [...new Set(S.prospects.map(p => p.pais))].sort(), segs = [...new Set(S.prospects.flatMap(p => p.segs || []))].sort();
  return `<div class="bar"><select onchange="S.f.seg=this.value;route()">${opts(segs, S.f.seg, "Todos los sectores")}</select>
  <select onchange="S.f.pais=this.value;route()">${opts(paises, S.f.pais, "Todos los países")}</select>
  <select onchange="S.f.etapa=this.value;route()">${opts(ETAPAS.map(e => e[0]), S.f.etapa, "Todas las etapas")}</select>
  <input placeholder="Buscar empresa o proyecto…" value="${esc(S.f.q)}" onchange="S.f.q=this.value;route()">
  ${(S.f.seg || S.f.pais || S.f.q || S.f.etapa) ? `<button class="btn g" onclick="S.f={seg:'',pais:'',q:'',etapa:''};route()">Quitar filtros</button>` : ""}</div>`;
}
function vPanel() {
  const L = filtrados(), emp = new Set(L.map(p => p.emp)), inv = L.reduce((s, p) => s + (p.inv || 0), 0);
  const por = {}; ETAPAS.forEach(e => por[e[0]] = 0); L.forEach(p => por[acct(p).etapa] = (por[acct(p).etapa] || 0) + 1);
  const max = Math.max(1, ...Object.values(por)), vis = [...S.visits.values()].filter(v => !v.eliminada).length;
  const pipe = L.reduce((s, p) => { const a = acct(p); return s + (a.valorUSD || 0) * (a.probabilidad || 0) / 100; }, 0);
  return `<div class="kpis"><div class="kpi" onclick="go('clientes')"><small>Proyectos</small><div>${L.length}</div></div>
  <div class="kpi" onclick="go('clientes')"><small>Empresas</small><div>${emp.size}</div></div>
  <div class="kpi"><small>Inversión total</small><div>${usdM(inv)}</div></div>
  <div class="kpi" onclick="go('pipeline')"><small>Pipeline ponderado</small><div>${usd(pipe)}</div></div>
  <div class="kpi" onclick="go('seguimiento')"><small>Registros de seguimiento</small><div>${vis}</div></div></div>
  <div class="card"><h3>Embudo por etapa</h3>${ETAPAS.map(([e]) => `<div class="hb" onclick="S.f.etapa='${e}';go('clientes')"><span>${e}</span><em><i style="width:${por[e] / max * 100}%"></i></em><b>${por[e]}</b></div>`).join("")}</div>
  <div class="card"><h3>Top 10 por puntaje</h3>${tabla(L.slice(0, 10))}</div>`;
}
function tabla(L) {
  return `<table><tr><th>Puntaje</th><th>Empresa</th><th>Proyecto</th><th>País</th><th>Segmento</th><th>Etapa</th><th>Inversión</th></tr>${L.map(p => `<tr class="row" data-k="${esc(pkey(p))}" onclick="abrirD(this.dataset.k)">
  <td><span class="sc">${p.sc}</span></td><td><b>${esc(p.emp)}</b></td><td>${esc(p.proy.slice(0, 90))}</td><td>${esc(p.pais)}</td><td>${esc(p.seg)}</td><td><span class="tag y">${esc(acct(p).etapa)}</span></td><td>${p.inv ? usdM(p.inv) : "—"}</td></tr>`).join("")}</table>`;
}
function vClientes() { const L = filtrados(); return `<div class="card"><h3>${L.length} proyectos</h3>${tabla(L.slice(0, 400))}</div>`; }
function vManuales() { const L = filtrados().filter(p => p.source === "Manual"); return `<div class="card"><h3>Proyectos agregados a mano (${L.length})</h3>${L.length ? tabla(L) : '<span class="mut">Aún no hay. Se crean desde la app del iPhone (Clientes → +).</span>'}</div>`; }
function vPipeline() {
  const L = filtrados();
  return `<div class="kan">${ETAPAS.map(([e]) => { const c = L.filter(p => acct(p).etapa === e);
    return `<div class="col" data-e="${e}"><h4>${e}<span class="mut">${c.length}</span></h4>${c.slice(0, 80).map(p => `<div class="k" draggable="true" data-k="${esc(pkey(p))}" onclick="abrirD(this.dataset.k)"><b>${esc(p.emp)}</b><small>${esc(p.proy.slice(0, 70))}</small><div style="margin-top:6px"><span class="sc">${p.sc}</span> <span class="tag">${esc(p.pais)}</span></div></div>`).join("")}</div>`; }).join("")}</div>`;
}
function dnd() {
  document.querySelectorAll(".k").forEach(k => k.addEventListener("dragstart", ev => ev.dataTransfer.setData("text", k.dataset.k)));
  document.querySelectorAll(".col").forEach(c => { c.addEventListener("dragover", ev => { ev.preventDefault(); c.classList.add("over"); }); c.addEventListener("dragleave", () => c.classList.remove("over"));
    c.addEventListener("drop", ev => { ev.preventDefault(); c.classList.remove("over"); const p = S.prospects.find(x => pkey(x) === ev.dataTransfer.getData("text")); if (p) moverEtapa(p, c.dataset.e); }); });
}
function vSeg() {
  const L = [...S.visits.values()].filter(v => !v.eliminada).sort((a, b) => b.fecha.localeCompare(a.fecha)).slice(0, 300);
  return `<div class="card feed">${L.length ? L.map(v => `<div class="it"><small>${fmtD(v.fecha)} · <b>${esc(v.autor)}</b> · ${esc(v.resultado)}</small><div><a style="cursor:pointer;color:var(--y)" onclick="abrirD(this.dataset.k)" data-k="${esc(v.prospectKey)}">${esc(v.prospectName)}</a></div><p>${esc(v.comentarios)}</p></div>`).join("") : '<span class="mut">Sin registros todavía.</span>'}</div>`;
}
function closeD() { S.open = null; $("#drawer").classList.remove("on"); }
window.closeD = closeD;
window.abrirD = (k, refresh) => {
  const p = S.prospects.find(x => pkey(x) === k); if (!p) return; S.open = k; const a = acct(p);
  const ct = (p.ct || []).map(c => `<div>${esc(c.n)} <span class="mut">· ${esc(c.c || "")}</span><br><small class="mut">${(c.m || []).map(esc).join(", ")} ${(c.t || []).map(esc).join(", ")}</small></div>`).join("") || '<span class="mut">Sin contactos</span>';
  const hist = visitsOf(k).map(v => `<div class="it" style="border-bottom:1px solid #1d1d20;padding:8px 0"><small class="mut">${fmtD(v.fecha)} · <b>${esc(v.autor)}</b></small> <a class="mut" style="cursor:pointer;float:right" onclick="eliminarVisita('${v.id}')">eliminar</a><div style="white-space:pre-wrap">${esc(v.comentarios)}</div></div>`).join("") || '<span class="mut">Sin comentarios</span>';
  const ta = $("#cmt"), keepTxt = refresh && ta ? ta.value : "";
  $("#dbody").innerHTML = `<h2>${esc(p.emp)}</h2><div class="mut">${esc(p.proy)}</div>
  <div style="margin:10px 0"><span class="sc">${p.sc}</span> <span class="tag">${esc(p.pais)}</span> <span class="tag">${esc(p.seg)}</span> ${p.inv ? `<span class="tag y">${usdM(p.inv)}</span>` : ""}</div>
  <div class="f"><label class="mut">Etapa</label><select onchange="moverEtapa(S.prospects.find(x=>pkey(x)===S.open),this.value)">${ETAPAS.map(([e]) => `<option ${e === a.etapa ? "selected" : ""}>${e}</option>`).join("")}</select></div>
  <h3>De qué trata</h3><p>${esc(p.des || "—")}</p><dl class="dl"><dt>Capacidad</dt><dd>${esc(p.cap || "—")}</dd><dt>Ubicación</dt><dd>${esc([p.reg, p.com].filter(Boolean).join(", ") || "—")}</dd><dt>Obras</dt><dd>${esc(p.obras || "—")}</dd><dt>Situación</dt><dd style="white-space:pre-wrap">${esc(p.sit || "—")}</dd></dl>
  ${p.url ? `<a class="btn g" target="_blank" rel="noopener" href="${esc(p.url)}">Abrir fuente</a>` : ""}
  <h3 style="margin-top:16px">Contactos</h3>${ct}
  <h3 style="margin-top:16px">Comentarios</h3><div class="f"><textarea id="cmt" placeholder="Escribe una anotación para el equipo…">${esc(keepTxt)}</textarea>
  <button class="btn" onclick="const t=$('#cmt').value.trim();if(t){nuevaVisita(S.prospects.find(x=>pkey(x)===S.open),t);$('#cmt').value=''}">Guardar comentario</button>
  <input id="aut" placeholder="Tu nombre" value="${esc(autor())}" onchange="localStorage.setItem('autor',this.value)"></div>${hist}`;
  $("#drawer").classList.add("on");
};
