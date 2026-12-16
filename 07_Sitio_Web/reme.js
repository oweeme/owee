/* Reme, guia de estudio de Owee. Solo reglas y datos del propio sitio: sin red, sin servicios externos, sin IA. */
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var DATA = window.REME_DATA;
  var estado = { meta: null, nivel: null, tiempo: null };

  var RUTAS = {
    cero: {
      nuevo: [["nivel-0.html", "Nivel 0 — Ver y oír", "Vocales, sílabas, glifos y números. Empieza aquí."], ["pronunciacion.html", "Pronunciación", "Cómo suena cada letra."], ["escritura.html", "Escritura", "Los glifos de Owee."]],
      basico: [["nivel-1.html", "Nivel 1 — Primeras frases", "Saludos, familia, números y frases cortas."], ["gramatica.html", "Gramática", "Las reglas con ejemplos."]],
      avanzado: [["nivel-2.html", "Nivel 2", "Más estructuras y lectura."], ["nivel-3.html", "Nivel 3", "Textos y conversación."]]
    },
    leer: {
      nuevo: [["literatura.html", "Literatura y canciones", "Empieza por la canción de cuna «Naku sule» (12.4): son versos cortos."]],
      basico: [["literatura.html", "Relatos del mundo de Owee", "Lee «La viajera y el mensaje» (12.3) y «Los seis y el vacío» (12.5), con audio."]],
      avanzado: [["literatura.html", "Epopeya y cánticos", "Los cánticos 12.9 a 12.11 y la epopeya 12.8, con glifos y romano."]]
    },
    palabra: {
      nuevo: [["diccionario.html", "Diccionario", "Busca una palabra en español o en Owee."], ["traductor.html", "Traductor", "Prueba una frase."]],
      basico: [["diccionario.html", "Diccionario", "Filtra por área: informática, ciencias, vida diaria."], ["nombres.html", "Nombres propios", "Cómo se escribe un nombre."]],
      avanzado: [["crear.html", "Crear palabras", "Si falta una palabra, comprueba y propón una."], ["diccionario.html", "Diccionario", "Compuestos y partes."]]
    },
    escribir: {
      nuevo: [["escritura.html", "Escritura", "Los 60 bloques silábicos y los dígitos."], ["teclado.html", "Teclado", "Escribe con el teclado de Owee."]],
      basico: [["teclado.html", "Teclado", "Escribe frases en Owee."], ["traductor.html", "Traductor", "Comprueba lo que escribes."]],
      avanzado: [["crear.html", "Crear palabras", "Construye compuestos nuevos."], ["gramatica.html", "Gramática", "Revisa las reglas de los compuestos."]]
    },
    ciencias: {
      nuevo: [["matematicas.html", "Matemáticas", "Números y operaciones en Owee."]],
      basico: [["fisica.html", "Física", "Fuerzas, energía, ondas."], ["quimica.html", "Química", "Elementos y reacciones."], ["astronomia.html", "Astronomía", "Cielo y calendarios."]],
      avanzado: [["informatica.html", "Informática", "Sistema operativo, redes, programación."]]
    },
    oweelinux: {
      nuevo: [["descargas.html", "Descargas", "Fuente, teclado y paquetes para usar Owee en tu equipo."]],
      basico: [["descargas.html", "Descargas", "Fuente, teclado y traducciones del sistema."], ["informatica.html", "Informática", "El vocabulario de la interfaz."]],
      avanzado: [["informatica.html", "Informática", "Todos los términos del sistema."], ["descargas.html", "Descargas", "Paquetes y archivos de traducción."]]
    }
  };
  var TIEMPO = { corto: "Tienes poco tiempo: haz solo la primera cosa y vuelve mañana.", medio: "Con una hora puedes hacer las dos primeras con calma.", largo: "Con tiempo, recórrelas en orden y repite en voz alta lo que oyes." };

  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html) e.innerHTML = html; return e; }
  function animo() {
    var f = DATA.animo[Math.floor(Math.random() * DATA.animo.length)];
    $("animo").innerHTML = "";
    var o = el("div", "o", ""); o.textContent = window.Owee ? Owee.toScript(f[0], { digits: true }) : f[0];
    $("animo").appendChild(o);
    $("animo").appendChild(el("div", "", "<code>" + f[0] + "</code>"));
    $("animo").appendChild(el("small", "", f[1]));
  }
  function ruta() {
    var r = (RUTAS[estado.meta] || {})[estado.nivel] || [];
    var out = $("resultado"); out.innerHTML = "";
    if (!estado.meta || !estado.nivel || !estado.tiempo) { out.appendChild(el("p", "", "Elige las tres cosas y te digo por dónde seguir.")); return; }
    var lista = estado.tiempo === "corto" ? r.slice(0, 1) : estado.tiempo === "medio" ? r.slice(0, 2) : r;
    var g = el("div", "grid");
    lista.forEach(function (x) { g.appendChild(el("a", "card", "<h3>" + x[1] + "</h3><p>" + x[2] + "</p>")); g.lastChild.href = x[0]; });
    out.appendChild(el("p", "", "<strong>" + TIEMPO[estado.tiempo] + "</strong>"));
    out.appendChild(g);
    animo();
  }
  function opciones(id, clave) {
    var cont = $(id);
    cont.addEventListener("click", function (ev) {
      var b = ev.target.closest("button"); if (!b) return;
      estado[clave] = b.dataset.v;
      Array.prototype.forEach.call(cont.querySelectorAll("button"), function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      ruta();
    });
  }
  opciones("q-meta", "meta"); opciones("q-nivel", "nivel"); opciones("q-tiempo", "tiempo");
  $("otro").addEventListener("click", animo);

  // ---- Novedades: avisa si hay algo nuevo desde la ultima visita (se guarda solo en este navegador)
  (function () {
    var vista = null; try { vista = localStorage.getItem("reme-version"); } catch (e) {}
    var nuevas = DATA.novedades.filter(function (n) { return !vista || n[0] > vista; });
    var c = $("nuevo"); c.innerHTML = "";
    c.appendChild(el("p", "", nuevas.length && vista ? "<strong>Hay " + nuevas.length + " novedad" + (nuevas.length > 1 ? "es" : "") + " desde tu última visita.</strong>" : "El diccionario tiene <strong>" + DATA.palabras + "</strong> palabras."));
    var ul = el("ul");
    DATA.novedades.slice(0, 6).forEach(function (n) {
      var li = el("li", "", "<small>" + n[0] + "</small> — <a href=\"" + n[2] + "\">" + n[1] + "</a>");
      if (vista && n[0] > vista) li.style.fontWeight = "600";
      ul.appendChild(li);
    });
    c.appendChild(ul);
    try { localStorage.setItem("reme-version", DATA.version); } catch (e) {}
  })();

  // ---- Buscador: usa el diccionario publicado en este mismo sitio (assets/diccionario_owee.json)
  var DIC = null, cargando = false;
  function norm(s) { return (s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, ""); }
  function buscar() {
    var q = norm($("busca").value.trim()), out = $("bres"); out.innerHTML = "";
    $("bn").textContent = "";
    if (q.length < 2) return;
    if (!DIC) {
      if (!cargando) { cargando = true; fetch("assets/diccionario_owee.json").then(function (r) { return r.json(); }).then(function (d) { DIC = d; buscar(); }).catch(function () { $("bn").textContent = "No se pudo cargar el diccionario."; cargando = false; }); }
      $("bn").textContent = "Cargando…"; return;
    }
    var res = DIC.filter(function (e) { return norm(e.espanol).indexOf(q) >= 0 || norm(e.ingles).indexOf(q) >= 0 || e.owee.indexOf(q) === 0; });
    res.sort(function (a, b) { var A = norm(a.espanol).indexOf(q) === 0 || a.owee === q ? 0 : 1, B = norm(b.espanol).indexOf(q) === 0 || b.owee === q ? 0 : 1; return A - B || a.owee.length - b.owee.length; });
    $("bn").textContent = res.length + " resultado" + (res.length === 1 ? "" : "s") + (res.length > 8 ? " (se muestran 8; el diccionario completo tiene más)" : "");
    res.slice(0, 8).forEach(function (e) {
      var c = el("a", "card", ""); c.href = "diccionario.html";
      var o = el("div", "o", ""); o.textContent = window.Owee ? Owee.toScript(e.owee, { digits: true }) : e.owee;
      c.appendChild(o); c.appendChild(el("h3", "", e.owee)); c.appendChild(el("p", "")); c.lastChild.textContent = e.espanol + (e.ingles ? " · " + e.ingles : "");
      out.appendChild(c);
    });
  }
  $("busca").addEventListener("input", buscar);
  window.addEventListener("DOMContentLoaded", animo);
  animo(); ruta();
})();
