/* Formulário de orçamento em etapas.
   Se data-endpoint estiver preenchido, envia JSON por POST (Formspree, FormSubmit, CRM...).
   Se estiver vazio, abre um e-mail pronto para o comercial. */
(function () {
  "use strict";
  var form = document.getElementById("form-orcamento");
  if (!form) return;

  var etapas = form.querySelectorAll(".etapa");
  var barras = form.querySelectorAll(".progresso span");
  var bVoltar = form.querySelector("[data-voltar]");
  var bAvancar = form.querySelector("[data-avancar]");
  var bEnviar = form.querySelector("[data-enviar]");
  var aviso = document.getElementById("passo-atual");
  var atual = 0;

  // Pré-seleção vinda das páginas de serviço/segmento (?servico=... ou ?segmento=...)
  var params = new URLSearchParams(location.search);
  var serv = params.get("servico");
  if (serv) {
    var cb = form.querySelector('input[data-slug="' + serv.replace(/[^a-z0-9-]/g, "") + '"]');
    if (cb) cb.checked = true;
  }
  var seg = params.get("segmento");
  if (seg && window.HENDRIX_SEG && window.HENDRIX_SEG[seg]) {
    form.querySelectorAll('input[name="local"]').forEach(function (r) {
      if (r.value === window.HENDRIX_SEG[seg]) r.checked = true;
    });
  }

  function mostrar(i) {
    etapas.forEach(function (e, n) { e.hidden = n !== i; });
    barras.forEach(function (b, n) { b.classList.toggle("feito", n <= i); });
    bVoltar.hidden = i === 0;
    bAvancar.hidden = i === etapas.length - 1;
    bEnviar.hidden = i !== etapas.length - 1;
    if (aviso) aviso.textContent = "Passo " + (i + 1) + " de " + etapas.length;
    var h = etapas[i].querySelector("h2");
    if (h) { h.setAttribute("tabindex", "-1"); h.focus({ preventScroll: true }); }
    form.scrollIntoView({ behavior: "smooth", block: "start" });
    atual = i;
  }

  function marcarErro(campo, erro) {
    var c = campo.closest(".campo");
    if (c) c.classList.toggle("invalido", erro);
    return !erro;
  }

  function validar(i) {
    var ok = true;
    if (i === 0) {
      var marcado = form.querySelector('input[name="local"]:checked');
      form.querySelector('[data-erro="local"]').style.display = marcado ? "none" : "block";
      ok = !!marcado;
    }
    if (i === 3) {
      var nome = form.nome, tel = form.telefone, email = form.email, lgpd = form.lgpd;
      ok = marcarErro(nome, nome.value.trim().length < 2) && ok;
      ok = marcarErro(tel, tel.value.replace(/\D/g, "").length < 10) && ok;
      ok = marcarErro(email, email.value !== "" && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value)) && ok;
      form.querySelector('[data-erro="lgpd"]').style.display = lgpd.checked ? "none" : "block";
      ok = lgpd.checked && ok;
    }
    return ok;
  }

  bAvancar.addEventListener("click", function () { if (validar(atual)) mostrar(atual + 1); });
  bVoltar.addEventListener("click", function () { mostrar(atual - 1); });

  function dados() {
    var d = {};
    new FormData(form).forEach(function (v, k) {
      if (k === "lgpd") return;
      d[k] = d[k] ? d[k] + ", " + v : v;
    });
    d.origem = location.href;
    return d;
  }

  function texto(d) {
    var rotulos = { local: "Local", servicos: "Serviços", cidade: "Cidade", horario: "Horário", fornecedor: "Fornecedor atual",
      prazo: "Prazo", detalhes: "Detalhes", nome: "Nome", cargo: "Cargo", empresa: "Empresa", telefone: "Telefone", email: "E-mail" };
    return Object.keys(rotulos).filter(function (k) { return d[k]; })
      .map(function (k) { return rotulos[k] + ": " + d[k]; }).join("\n");
  }

  function sucesso() {
    etapas.forEach(function (e) { e.hidden = true; });
    form.querySelector(".progresso").hidden = true;
    form.querySelector(".etapa-nav").hidden = true;
    form.querySelector(".sucesso").hidden = false;
    if (window.dataLayer) window.dataLayer.push({ event: "lead_orcamento" });
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!validar(3)) return;
    var d = dados();
    var endpoint = form.getAttribute("data-endpoint");
    if (endpoint) {
      bEnviar.disabled = true;
      bEnviar.textContent = "Enviando…";
      fetch(endpoint, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(d) })
        .then(function (r) { if (!r.ok) throw new Error(r.status); sucesso(); })
        .catch(function () {
          bEnviar.disabled = false;
          bEnviar.textContent = "Enviar pedido";
          alert("Não foi possível enviar agora. Ligue para (41) 3203-0343 ou tente novamente.");
        });
      return;
    }
    var assunto = "Pedido de orçamento pelo site - " + (d.empresa || d.nome);
    location.href = "mailto:" + form.getAttribute("data-email") + "?subject=" + encodeURIComponent(assunto) + "&body=" + encodeURIComponent(texto(d));
    sucesso();
  });
})();
