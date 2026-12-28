// SPDX-License-Identifier: AGPL-3.0-or-later
// Tema, casillas y botones de copiar. No envía nada.
(function () {
  "use strict";
  // Al abrir o recargar la web, siempre el tema del sistema (lo pone el guion de la cabecera). El que se
  // elige con el botón vale mientras se pasa de una página a otra, o hasta que cambia el del sistema.
  var CLAVE = "agentes-expandidos:tema", raiz = document.documentElement;
  document.querySelector(".tema").addEventListener("click", function () {
    raiz.dataset.theme = raiz.dataset.theme === "dark" ? "light" : "dark";
    try { sessionStorage.setItem(CLAVE, raiz.dataset.theme); } catch (e) {}
  });
  matchMedia("(prefers-color-scheme: dark)").addEventListener("change", function (ev) {
    raiz.dataset.theme = ev.matches ? "dark" : "light";
    try { sessionStorage.removeItem(CLAVE); } catch (e) {}
  });

  function copiar(texto) {
    if (navigator.clipboard && isSecureContext) { return navigator.clipboard.writeText(texto); }
    var t = document.createElement("textarea");
    t.value = texto; t.style.position = "fixed"; t.style.opacity = "0";
    document.body.appendChild(t); t.select();
    var bien = document.execCommand("copy");
    t.remove();
    return bien ? Promise.resolve() : Promise.reject();
  }
  document.querySelectorAll("[data-copiar]").forEach(function (boton) {
    var rotulo = boton.querySelector("span"), inicial = rotulo.textContent;
    rotulo.setAttribute("aria-live", "polite");
    boton.addEventListener("click", function () {
      copiar(document.getElementById(boton.dataset.copiar).textContent).then(function () {
        boton.classList.add("copiado"); rotulo.textContent = boton.dataset.copiado;
      }, function () { rotulo.textContent = boton.dataset.error; }).then(function () {
        setTimeout(function () { boton.classList.remove("copiado"); rotulo.textContent = inicial; }, 2500);
      });
    });
  });

  // Curiosidad necesita la memoria: al marcarla se marca la memoria, y al quitar la memoria se quita ella.
  var m = document.getElementById("p-m"), c = document.getElementById("p-c");
  if (m) {
    c.addEventListener("change", function () { if (c.checked) { m.checked = true; } });
    m.addEventListener("change", function () { if (!m.checked) { c.checked = false; } });
    if (c.checked) { m.checked = true; }
  }

  // Un enlace directo a una pieza la abre.
  function abrir() {
    var d = location.hash && document.getElementById(location.hash.slice(1));
    if (d && d.tagName === "DETAILS") { d.open = true; }
  }
  addEventListener("hashchange", abrir); abrir();
})();
