/* Grupo Hendrix — interações do site (sem dependências) */
(function () {
  "use strict";

  // Menu mobile
  var botao = document.querySelector(".menu-botao");
  var menu = document.getElementById("menu-principal");
  if (botao && menu) {
    botao.addEventListener("click", function () {
      var aberto = menu.classList.toggle("aberto");
      botao.setAttribute("aria-expanded", aberto ? "true" : "false");
      document.body.style.overflow = aberto ? "hidden" : "";
    });
  }

  // Submenus (clique e teclado)
  var gatilhos = document.querySelectorAll("[data-submenu]");
  function fecharTodos(exceto) {
    gatilhos.forEach(function (g) {
      if (g === exceto) return;
      g.setAttribute("aria-expanded", "false");
      var alvo = document.getElementById(g.getAttribute("data-submenu"));
      if (alvo) alvo.classList.remove("aberto");
    });
  }
  gatilhos.forEach(function (g) {
    var alvo = document.getElementById(g.getAttribute("data-submenu"));
    g.addEventListener("click", function (e) {
      e.stopPropagation();
      var abrir = g.getAttribute("aria-expanded") !== "true";
      fecharTodos(g);
      g.setAttribute("aria-expanded", abrir ? "true" : "false");
      if (alvo) alvo.classList.toggle("aberto", abrir);
    });
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest(".submenu")) fecharTodos(null);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") fecharTodos(null);
  });

  // Abas por tipo de cliente
  document.querySelectorAll("[role=tablist]").forEach(function (lista) {
    var abas = Array.prototype.slice.call(lista.querySelectorAll("[role=tab]"));
    function ativar(aba, foco) {
      abas.forEach(function (a) {
        var sel = a === aba;
        a.setAttribute("aria-selected", sel ? "true" : "false");
        a.tabIndex = sel ? 0 : -1;
        var p = document.getElementById(a.getAttribute("aria-controls"));
        if (p) p.hidden = !sel;
      });
      if (foco) aba.focus();
    }
    abas.forEach(function (aba, i) {
      aba.addEventListener("click", function () { ativar(aba, false); });
      aba.addEventListener("keydown", function (e) {
        if (e.key === "ArrowRight") ativar(abas[(i + 1) % abas.length], true);
        if (e.key === "ArrowLeft") ativar(abas[(i - 1 + abas.length) % abas.length], true);
      });
    });
  });

  // Animação de entrada
  var itens = document.querySelectorAll(".revelar");
  if ("IntersectionObserver" in window) {
    var obs = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("visivel"); obs.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -60px 0px" });
    itens.forEach(function (el) { obs.observe(el); });
  } else {
    itens.forEach(function (el) { el.classList.add("visivel"); });
  }

  // Ano no rodapé
  var ano = document.getElementById("ano");
  if (ano) ano.textContent = new Date().getFullYear();
})();
