/* Reme: asistente flotante de Owee. Busca respuestas en el contenido publicado de este sitio (paginas, gramatica, curso,
   literatura) y en el diccionario. Solo reglas y busqueda local: sin IA, sin servicios externos, sin enviar datos. */
(function () {
  if (window.__reme) return; window.__reme = 1;
  var IND = null, DIC = null, cargando = null;
  var SUG = ["¿Cómo empiezo a aprender Owee?", "¿Cómo se dice «gracias»?", "¿Cómo se forman los compuestos?", "¿Cómo se hacen las preguntas?", "¿Quiénes son los dioses del mundo de Owee?", "¿Cómo escribo en glifos?"];
  var STOP = "de la el los las un una unos unas y o en a al del por para con sin que se su sus es son esta este esto estos estas como cual cuales quien quienes donde cuando mi tu me te lo le les ya muy mas pero si no hay ser fue ha han he hacer hace puedo puede puedes quiero quieres dime sobre cosas cosa algo todo toda todos todas owee".split(" ");
  function norm(s) { return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function el(t, c, h) { var e = document.createElement(t); if (c) e.className = c; if (h != null) e.innerHTML = h; return e; }
  function glifos(o) { return window.Owee && Owee.toScript ? Owee.toScript(o, { digits: true }) : o; }

  var css = "#reme-b{position:fixed;right:18px;bottom:18px;z-index:60;border:0;border-radius:99px;background:var(--accent,#3d7a49);color:var(--accent-ink,#fff);padding:12px 18px;font:600 .95rem Inter,system-ui,sans-serif;cursor:pointer;box-shadow:0 6px 22px rgba(0,0,0,.28);display:flex;gap:8px;align-items:center}" +
    "#reme-p{position:fixed;right:18px;bottom:18px;z-index:61;width:min(400px,calc(100vw - 24px));height:min(600px,calc(100vh - 36px));display:none;flex-direction:column;background:var(--surface,#faf7ee);color:var(--ink,#252223);border:1px solid var(--rule,#d6cfbb);border-radius:14px;box-shadow:0 12px 40px rgba(0,0,0,.35);overflow:hidden;font:.93rem/1.5 Inter,system-ui,sans-serif}" +
    "#reme-p.on{display:flex}#reme-b.off{display:none}" +
    "#reme-h{display:flex;align-items:center;gap:8px;padding:12px 14px;border-bottom:1px solid var(--rule,#d6cfbb);font-weight:700}#reme-h span{flex:1}#reme-h button{background:none;border:0;color:inherit;font-size:1.2rem;cursor:pointer;line-height:1}" +
    "#reme-m{flex:1;overflow:auto;padding:12px 14px;display:flex;flex-direction:column;gap:10px}" +
    ".rm-u{align-self:flex-end;background:var(--accent,#3d7a49);color:var(--accent-ink,#fff);padding:8px 12px;border-radius:14px 14px 3px 14px;max-width:85%}" +
    ".rm-r{align-self:flex-start;background:var(--soft,#ebe6d6);padding:10px 12px;border-radius:14px 14px 14px 3px;max-width:96%}.rm-r a{color:var(--link,#1d62a0)}" +
    ".rm-r .rh{font-weight:700;margin:0 0 2px}.rm-r .rs{margin:2px 0 4px;color:var(--ink2,#5f5a55);font-size:.88rem}.rm-r .rk{display:block;margin:8px 0 0;padding-top:8px;border-top:1px solid var(--rule,#d6cfbb)}.rm-r mark{background:var(--sel,#9cd5a3);color:var(--sel-ink,#0f1d0b);border-radius:3px;padding:0 2px}" +
    ".rm-w{display:flex;gap:10px;align-items:center;margin:6px 0;padding:6px 8px;border-radius:8px;background:var(--elev,#fffdf7)}.rm-w .o{font-size:1.5rem}.rm-w b{display:block}.rm-w small{color:var(--ink2,#5f5a55)}" +
    "#reme-s{display:flex;flex-wrap:wrap;gap:6px;padding:0 14px 8px}#reme-s button{border:1px solid var(--rule,#d6cfbb);background:var(--elev,#fffdf7);color:inherit;border-radius:99px;padding:5px 11px;font:inherit;font-size:.84rem;cursor:pointer}" +
    "#reme-f{display:flex;gap:8px;padding:10px 12px;border-top:1px solid var(--rule,#d6cfbb)}#reme-f input{flex:1;padding:9px 11px;border:1px solid var(--rule,#d6cfbb);border-radius:10px;background:var(--elev,#fffdf7);color:inherit;font:inherit}#reme-f button{border:0;border-radius:10px;background:var(--accent,#3d7a49);color:var(--accent-ink,#fff);padding:0 14px;font-weight:700;cursor:pointer}" +
    "#reme-t{display:flex;border-bottom:1px solid var(--rule,#d6cfbb)}#reme-t button{flex:1;padding:9px;border:0;background:none;color:inherit;font:600 .9rem Inter,system-ui,sans-serif;cursor:pointer;border-bottom:2px solid transparent}#reme-t button[aria-selected=true]{border-bottom-color:var(--accent,#3d7a49);color:var(--accent,#3d7a49)}" +
    "#reme-nt{display:none;flex:1;flex-direction:column;gap:8px;padding:10px 12px;overflow:auto}#reme-nt.on{display:flex}#reme-nt select,#reme-nt textarea{width:100%;padding:8px;border:1px solid var(--rule,#d6cfbb);border-radius:10px;background:var(--elev,#fffdf7);color:inherit;font:inherit}#reme-nt textarea{flex:1;min-height:110px;resize:vertical}#reme-nt .nb{display:flex;gap:6px;flex-wrap:wrap}#reme-nt .nb button{border:1px solid var(--rule,#d6cfbb);background:var(--elev,#fffdf7);color:inherit;border-radius:8px;padding:5px 10px;font:inherit;font-size:.85rem;cursor:pointer}#reme-nt .nb button[aria-pressed=true]{background:var(--accent,#3d7a49);color:var(--accent-ink,#fff);border-color:transparent}#reme-nt .pv{border:1px dashed var(--rule,#d6cfbb);border-radius:10px;padding:8px 10px;min-height:48px;white-space:pre-wrap;word-break:break-word}#reme-nt .pv.o{font-size:1.35rem;line-height:1.5}#reme-nt small{color:var(--ink2,#5f5a55)}" +
    "#reme-n{padding:4px 14px 8px;color:var(--ink2,#5f5a55);font-size:.74rem}@media print{#reme-b,#reme-p{display:none!important}}";
  var st = el("style", "", css); document.head.appendChild(st);

  var base = (function () { var s = document.currentScript || document.querySelector('script[src*="reme_widget"]'); return s ? s.src.replace(/reme_widget\.js.*$/, "") : "assets/"; })();
  var btn = el("button", "", "<span aria-hidden='true'>💬</span> Pregunta a Reme"); btn.id = "reme-b"; btn.type = "button"; btn.setAttribute("aria-label", "Abrir a Reme, el asistente de Owee");
  var pan = el("div", ""); pan.id = "reme-p"; pan.setAttribute("role", "dialog"); pan.setAttribute("aria-label", "Reme, asistente de Owee");
  pan.innerHTML = "<div id='reme-h'><span>💬 Reme · asistente de Owee</span><button type='button' id='reme-x' aria-label='Cerrar'>×</button></div>" +
    "<div id='reme-t' role='tablist'><button type='button' role='tab' id='tab-r' aria-selected='true'>Reme</button><button type='button' role='tab' id='tab-n' aria-selected='false'>Mis notas</button></div>" +
    "<div id='reme-nt'><div class='nb'><select id='nt-sel' aria-label='Elegir nota'></select></div>" +
    "<div class='nb'><button type='button' id='nt-new'>Nueva</button><button type='button' id='nt-del'>Borrar</button><button type='button' id='nt-dl'>Descargar</button><button type='button' id='nt-ro' aria-pressed='true'>Romano</button><button type='button' id='nt-gl' aria-pressed='false'>Glifos</button></div>" +
    "<textarea id='nt-txt' placeholder='Escribe tu nota en romano (o con el teclado de glifos)…' aria-label='Nota'></textarea><small id='nt-lab'>Así se ve en glifos:</small><div class='pv o' id='nt-pv'></div><small>Se guardan solo en este navegador, siempre en romano.</small></div>" +
    "<div id='reme-m' aria-live='polite'></div><div id='reme-s'></div><div id='reme-n'>Responde con lo que hay en este sitio. No usa IA ni envía tus preguntas a ningún lado.</div><form id='reme-f'><input id='reme-q' type='text' placeholder='Pregúntale a Reme…' autocomplete='off' aria-label='Tu pregunta'><button type='submit'>Enviar</button></form>";
  document.body.appendChild(btn); document.body.appendChild(pan);
  var M = pan.querySelector("#reme-m"), S = pan.querySelector("#reme-s"), Q = pan.querySelector("#reme-q");

  function say(cls, html) { var d = el("div", cls, html); M.appendChild(d); M.scrollTop = M.scrollHeight; return d; }
  function abrir() { pan.classList.add("on"); btn.classList.add("off"); if (!M.children.length) saludo(); Q.focus(); cargar(); }
  function cerrar() { pan.classList.remove("on"); btn.classList.remove("off"); btn.focus(); }
  btn.addEventListener("click", abrir); pan.querySelector("#reme-x").addEventListener("click", cerrar);
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && pan.classList.contains("on")) cerrar(); });

  function saludo() {
    say("rm-r", "Hola, soy <strong>Reme</strong> (<code>reme</code> = amistad). Pregúntame lo que quieras sobre Owee: cómo se dice algo, cómo funciona la gramática, qué lección sigue, los relatos y el mundo, el diccionario… Te respondo con lo que hay en este sitio y te llevo a la página.");
    S.innerHTML = ""; SUG.forEach(function (t) { var b = el("button", "", esc(t)); b.type = "button"; b.addEventListener("click", function () { preguntar(t); }); S.appendChild(b); });
  }

  function cargar() {
    if (cargando) return cargando;
    cargando = Promise.all([fetch(base + "reme_indice.json").then(function (r) { return r.json(); }), fetch(base + "diccionario_owee.json").then(function (r) { return r.json(); })]).then(function (x) {
      IND = x[0]; DIC = x[1];
      IND.c.forEach(function (c) { c._n = norm(c.t + " " + c.h + " " + c.x); c._h = norm(c.h + " " + c.p); });
      var df = {}; IND.c.forEach(function (c) { var seen = {}; c._n.split(/[^a-z0-9-]+/).forEach(function (w) { var k = w.slice(0, 5); if (k.length > 2 && !seen[k]) { seen[k] = 1; df[k] = (df[k] || 0) + 1; } }); }); IND._df = df;
    }).catch(function () { cargando = null; });
    return cargando;
  }

  function tokens(q) { return norm(q).split(/[^a-z0-9-]+/).filter(function (w) { return w.length > 2 && STOP.indexOf(w) < 0; }); }

  function palabras(q) {
    var n = norm(q), m = n.match(/(?:como se dice|como digo|como se escribe|traduc\w+|que significa|significado de|que es|que quiere decir|palabra para)\s+(.+)$/);
    var term = (m ? m[1] : n).replace(/[?¿!¡."«»]/g, "").replace(/^(la|el|los|las|un|una)\s+/, "").trim();
    if (!term || term.split(" ").length > 3) return [];
    var res = DIC.filter(function (e) { var s = norm(e.espanol), i = norm(e.ingles); return s.split(/[ \/(),;]+/).indexOf(term) >= 0 || s === term || i === term || e.owee === term || s.indexOf(term + " ") === 0 || s.indexOf("/ " + term) >= 0; });
    res.sort(function (a, b) { var A = norm(a.espanol).indexOf(term) === 0 ? 0 : 1, B = norm(b.espanol).indexOf(term) === 0 ? 0 : 1; return A - B || a.owee.length - b.owee.length; });
    return res.slice(0, 4);
  }

  function buscar(q) {
    var ts = tokens(q); if (!ts.length) return [];
    var N = IND.c.length, out = [];
    IND.c.forEach(function (c) {
      var s = 0, hit = 0;
      ts.forEach(function (t) {
        var k = t.slice(0, Math.max(4, Math.min(t.length, 6))), idf = Math.log(1 + N / (1 + (IND._df[k.slice(0, 5)] || 0)));
        var re = new RegExp("(^|[^a-z0-9])" + k.replace(/[-]/g, "\\-"), "g"), n = (c._n.match(re) || []).length;
        if (n) { hit++; s += idf * (1 + Math.log(1 + n)); }
        if (new RegExp("(^|[^a-z0-9])" + k).test(c._h)) s += idf * 2.5;
      });
      if (hit) s *= (0.5 + hit / ts.length); if (hit === ts.length) s *= 1.4;
      if (s > 0) out.push([s, c]);
    });
    out.sort(function (a, b) { return b[0] - a[0]; });
    var vistos = {}, fin = [];
    out.forEach(function (x) { var k = x[1].u.split("#")[0] + x[1].h; if (!vistos[k] && fin.length < 3) { vistos[k] = 1; fin.push(x[1]); } });
    return fin;
  }

  function resaltar(txt, ts) {
    var t = txt.length > 260 ? txt : txt, pos = -1, base = norm(t);
    for (var i = 0; i < ts.length && pos < 0; i++) pos = base.indexOf(ts[i].slice(0, Math.max(4, Math.min(ts[i].length, 6))));
    var ini = Math.max(0, pos - 70), frag = t.slice(ini, ini + 260);
    var h = esc((ini > 0 ? "…" : "") + frag + (ini + 260 < t.length ? "…" : ""));
    ts.forEach(function (w) { var k = w.slice(0, Math.max(4, Math.min(w.length, 6))); h = h.replace(new RegExp("(" + k.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "[a-záéíóúñ]*)", "gi"), "<mark>$1</mark>"); });
    return h;
  }

  var ANIMO = ["mene duma! tu pode! tu faro-pa! tu lurufa! tare, tare, tare!|¡Vamos, tú puedes, eres fuerte, ganas! ¡Sí, sí, sí!", "mene duma, tu daro, tu duma, tu pode, pu-duma|Vamos, tú actúas, tú avanzas, tú puedes, continúa.", "tu pode, pu-duma|Tú puedes, continúa.", "suma mora, pu-duma|La vida existe, continúa."];

  function responder(q) {
    var n = norm(q);
    if (/^(hola|buenas|buenos dias|buenas tardes|hey|saludos)\b/.test(n)) return say("rm-r", "¡Hola! <code>lena-fusu</code> (buenos días). ¿Qué quieres saber sobre Owee?");
    if (/(animo|animar|motiva|vamos|puedes lograrlo|no puedo|me cuesta|dificil)/.test(n)) {
      var f = ANIMO[Math.floor(Math.random() * ANIMO.length)].split("|");
      var d = say("rm-r", "<div class='rm-w'><span class='o'>" + esc(glifos(f[0])) + "</span><div><b>" + esc(f[0]) + "</b><small>" + esc(f[1]) + "</small></div></div>Ánimo. Aprender un idioma es avanzar un poco cada día.");
      return d;
    }
    var pal = palabras(q), ts = tokens(q), r = buscar(q), html = "";
    if (pal.length) {
      html += "<div class='rh'>En el diccionario:</div>";
      pal.forEach(function (e) { html += "<div class='rm-w'><span class='o'>" + esc(glifos(e.owee)) + "</span><div><b>" + esc(e.owee) + "</b><small>" + esc(e.espanol) + (e.ingles ? " · " + esc(e.ingles) : "") + "</small></div></div>"; });
      html += "<a class='rk' href='diccionario.html'>Abrir el diccionario completo →</a>";
    }
    if (pal.length && /(se dice|como digo|significa|traduc|palabra para|se escribe|quiere decir)/.test(n)) r = [];
    if (r.length) {
      html += (pal.length ? "<div class='rh' style='margin-top:10px'>Y en el sitio:</div>" : "");
      r.forEach(function (c) { html += "<div style='margin-top:8px'><div class='rh'>" + esc(c.h || c.p) + "</div><div class='rs'>" + resaltar(c.x, ts) + "</div><a href='" + esc(c.u) + "'>Ver en «" + esc(c.p) + "» →</a></div>"; });
    }
    if (!html) html = "No encontré eso. Prueba con otras palabras (por ejemplo «compuestos», «preguntas», «glifos», «dioses») o pregunta cómo se dice una palabra en Owee. También puedes mirar la <a href='reme.html'>guía de estudio</a>.";
    return say("rm-r", html);
  }

  function preguntar(q) {
    q = q.trim(); if (!q) return; S.innerHTML = ""; say("rm-u", esc(q)); Q.value = "";
    cargar().then(function () { if (!IND) return say("rm-r", "No pude cargar el contenido del sitio. Recarga la página."); responder(q); });
  }
  pan.querySelector("#reme-f").addEventListener("submit", function (e) { e.preventDefault(); preguntar(Q.value); });

  // ---- Mis notas: se escriben en romano o en glifos; se guardan siempre en romano, solo en este navegador
  var NT = pan.querySelector("#reme-nt"), SEL = pan.querySelector("#nt-sel"), TXT = pan.querySelector("#nt-txt"), PV = pan.querySelector("#nt-pv"), LAB = pan.querySelector("#nt-lab");
  var BR = pan.querySelector("#nt-ro"), BG = pan.querySelector("#nt-gl"), modo = "ro", notas = [], actual = 0;
  function leer() { try { notas = JSON.parse(localStorage.getItem("reme-notas") || "[]"); } catch (e) { notas = []; } if (!notas.length) notas = [{ t: "", f: Date.now() }]; }
  function guardar() { try { localStorage.setItem("reme-notas", JSON.stringify(notas)); } catch (e) {} }
  function aRomano(v) { return modo === "gl" && window.Owee && Owee.toRoman ? Owee.toRoman(v) : v; }
  function aVista(romano) { return modo === "gl" && window.Owee && Owee.toScript ? Owee.toScript(romano, { digits: true }) : romano; }
  function titulo(n, i) { var l = (n.t || "").split("\n")[0].trim(); return (i + 1) + ". " + (l ? l.slice(0, 32) : "(nota vacía)"); }
  function pintaLista() { SEL.innerHTML = ""; notas.forEach(function (n, i) { var o = el("option", "", ""); o.value = i; o.textContent = titulo(n, i); SEL.appendChild(o); }); SEL.value = actual; }
  function pintaNota() {
    TXT.value = aVista(notas[actual].t);
    TXT.className = modo === "gl" ? "o" : "";
    TXT.style.fontSize = modo === "gl" ? "1.3rem" : "";
    pintaPrevia();
  }
  function pintaPrevia() {
    var r = notas[actual].t;
    if (modo === "ro") { PV.className = "pv o"; PV.textContent = window.Owee && Owee.toScript ? Owee.toScript(r, { digits: true }) : r; LAB.textContent = "Así se ve en glifos:"; }
    else { PV.className = "pv"; PV.textContent = r; LAB.textContent = "En romano (así se guarda):"; }
  }
  function modoNotas(m) { modo = m; BR.setAttribute("aria-pressed", m === "ro"); BG.setAttribute("aria-pressed", m === "gl"); pintaNota(); }
  TXT.addEventListener("input", function () { notas[actual].t = aRomano(TXT.value); notas[actual].f = Date.now(); guardar(); pintaPrevia(); var o = SEL.options[actual]; if (o) o.textContent = titulo(notas[actual], actual); });
  SEL.addEventListener("change", function () { actual = +SEL.value; pintaNota(); });
  BR.addEventListener("click", function () { modoNotas("ro"); }); BG.addEventListener("click", function () { modoNotas("gl"); });
  pan.querySelector("#nt-new").addEventListener("click", function () { notas.push({ t: "", f: Date.now() }); actual = notas.length - 1; guardar(); pintaLista(); pintaNota(); TXT.focus(); });
  pan.querySelector("#nt-del").addEventListener("click", function () { if (notas[actual].t && !confirm("¿Borrar esta nota?")) return; notas.splice(actual, 1); if (!notas.length) notas = [{ t: "", f: Date.now() }]; actual = Math.max(0, actual - 1); guardar(); pintaLista(); pintaNota(); });
  pan.querySelector("#nt-dl").addEventListener("click", function () {
    var a = el("a"); a.href = URL.createObjectURL(new Blob([notas[actual].t], { type: "text/plain;charset=utf-8" })); a.download = "nota-owee-" + (actual + 1) + ".txt"; document.body.appendChild(a); a.click(); a.remove();
  });
  var TR = pan.querySelector("#tab-r"), TN = pan.querySelector("#tab-n");
  function pestana(n) {
    var enNotas = n === "n";
    TR.setAttribute("aria-selected", !enNotas); TN.setAttribute("aria-selected", enNotas);
    NT.classList.toggle("on", enNotas);
    ["#reme-m", "#reme-s", "#reme-n", "#reme-f"].forEach(function (q) { pan.querySelector(q).style.display = enNotas ? "none" : ""; });
    if (enNotas) { leer(); actual = Math.min(actual, notas.length - 1); pintaLista(); pintaNota(); TXT.focus(); } else Q.focus();
  }
  TR.addEventListener("click", function () { pestana("r"); }); TN.addEventListener("click", function () { pestana("n"); });
  leer();
})();
