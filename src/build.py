# -*- coding: utf-8 -*-
"""Gera o site estático do Grupo Hendrix na pasta docs/.

Uso:  python3 src/build.py
Não precisa instalar nada além do Python 3.
"""
import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from conteudo import (EMPRESA, IMG, ENDOSSO, GRUPOS, SERVICOS, SEGMENTOS,  # noqa: E402
                      DIFERENCIAIS, FAQ_GERAL)

RAIZ = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs")
E = html.escape
SERV = {s["slug"]: s for s in SERVICOS}
SEG = {s["slug"]: s for s in SEGMENTOS}
GRUPO_NOME = {g[0]: g[1] for g in GRUPOS}
PAGINAS = []  # para o sitemap

# --------------------------------------------------------------------------- ícones
_I = {
    "escudo": '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6l8-3z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "pessoa": '<circle cx="12" cy="7" r="3.5"/><path d="M5 21v-1.5A5.5 5.5 0 0 1 10.5 14h3a5.5 5.5 0 0 1 5.5 5.5V21"/>',
    "caminhao": '<path d="M3 6h11v10H3z"/><path d="M14 10h4l3 3v3h-7"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
    "estrela": '<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.5 6.7 19.4l1.2-6L3.4 9.3l6-.7L12 3z"/>',
    "sirene": '<path d="M6 18v-6a6 6 0 0 1 12 0v6"/><path d="M4 18h16v3H4z"/><path d="M12 2v2M4.2 5.2l1.4 1.4M19.8 5.2l-1.4 1.4"/>',
    "evento": '<path d="M4 8h16v12H4z"/><path d="M4 12h16M8 4v4M16 4v4"/>',
    "monitor": '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M8 20h8M12 16v4"/><path d="M7 12l3-3 2 2 4-4"/>',
    "alarme": '<path d="M6 17V11a6 6 0 0 1 12 0v6"/><path d="M4 17h16"/><path d="M10 20a2 2 0 0 0 4 0"/><path d="M3 7l2 1M21 7l-2 1"/>',
    "portaria": '<rect x="4" y="3" width="10" height="18" rx="1"/><path d="M14 8h6v8h-6"/><circle cx="11" cy="12" r=".8"/>',
    "digital": '<path d="M12 4a7 7 0 0 0-7 7v2"/><path d="M19 11a7 7 0 0 0-3.5-6"/><path d="M8.5 20c.9-1.8 1.5-4 1.5-6.5a2 2 0 0 1 4 0c0 2-.2 3.8-.8 5.5"/><path d="M5.5 17c.5-1 .5-2.5.5-4M17.5 17.5c.3-1.3.5-2.6.5-4"/>',
    "olho": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "totem": '<rect x="8" y="2" width="8" height="12" rx="1.5"/><circle cx="12" cy="6.5" r="2"/><path d="M12 14v6M8 22h8"/>',
    "cracha": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M10 3v3h4V3"/><circle cx="12" cy="11" r="2.5"/><path d="M8.5 17c.6-1.8 1.9-2.7 3.5-2.7s2.9.9 3.5 2.7"/>',
    "recepcao": '<path d="M3 20h18"/><path d="M5 20v-6h14v6"/><circle cx="12" cy="7" r="3"/>',
    "limpeza": '<path d="M14 3l-3 9"/><path d="M6 21l2-9h7l2 9z"/><path d="M9.5 16v3M13.5 16v3"/>',
    "pasta": '<path d="M3 7h18v13H3z"/><path d="M8 7V4h8v3"/><path d="M3 12h18"/>',
    "folha": '<path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15"/><path d="M5 19l8-8"/>',
    "predio": '<path d="M4 21V4h10v17"/><path d="M14 9h6v12"/><path d="M7 8h1M10 8h1M7 12h1M10 12h1M7 16h1M10 16h1M17 13h1M17 17h1"/><path d="M2 21h20"/>',
    "fabrica": '<path d="M3 21V10l6 4V10l6 4V5h6v16z"/><path d="M7 18h2M12 18h2M17 18h2"/>',
    "loja": '<path d="M4 9l1.5-5h13L20 9"/><path d="M4 9h16v2a3 3 0 0 1-5.3 1.9A3 3 0 0 1 12 14a3 3 0 0 1-2.7-1.1A3 3 0 0 1 4 11z"/><path d="M5 13v8h14v-8"/>',
    "saude": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M12 8v8M8 12h8"/>',
    "escola": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
    "maleta": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5h6v2M3 13h18"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/>',
    "telefone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    "email": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "local": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "relogio": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "grupo": '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20v-1a5 5 0 0 1 5-5h2a5 5 0 0 1 5 5v1M15 14h2a4 4 0 0 1 4 4v2"/>',
    "documento": '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13h7M9 17h5"/>',
    "seta": '<path d="M6 9l6 6 6-6"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "instagram": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/>',
}
_WHATS = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>')


def icone(nome, classe=""):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true"%s>%s</svg>') % (
        (' class="%s"' % classe) if classe else "", _I[nome])


# --------------------------------------------------------------------------- utilidades
def img_src(chave, pre):
    v = IMG[chave]
    return v if v.startswith("http") else pre + v


def url_servico(s, pre):
    return "%sservicos/%s/" % (pre, s["slug"])


def url_segmento(s, pre):
    return "%ssegmentos/%s/" % (pre, s["slug"])


def tel_html(classe=""):
    return '<a href="tel:%s"%s>%s</a>' % (EMPRESA["telefone_link"], (' class="%s"' % classe) if classe else "", EMPRESA["telefone"])


def whats_url(texto="Olá! Gostaria de um orçamento com a Hendrix."):
    if not EMPRESA["whatsapp"]:
        return ""
    from urllib.parse import quote
    return "https://wa.me/%s?text=%s" % (EMPRESA["whatsapp"], quote(texto))


def endereco_linha():
    return "%s, %s, %s/%s, CEP %s" % (EMPRESA["endereco"], EMPRESA["bairro"], EMPRESA["cidade"], EMPRESA["uf"], EMPRESA["cep"])


# --------------------------------------------------------------------------- layout
def cabecalho(pre, ativo):
    def col(grupo):
        itens = "".join(
            '<li><a href="%s">%s<small>%s</small></a></li>' % (url_servico(s, pre), E(s["titulo"]), E(s["resumo"][:58].rsplit(" ", 1)[0] + "…"))
            for s in SERVICOS if s["grupo"] == grupo)
        return '<div><h4>%s</h4><ul>%s</ul></div>' % (GRUPO_NOME[grupo], itens)

    mega = "".join(col(g[0]) for g in GRUPOS)
    segs = "".join('<li><a href="%s">%s</a></li>' % (url_segmento(s, pre), E(s["titulo"])) for s in SEGMENTOS)

    def at(chave):
        return ' ativo' if ativo == chave else ''

    return f"""
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<div class="topo-barra">
  <div class="container">
    <div class="lado grupo-marcas" aria-label="Empresas do Grupo Hendrix">
      <span class="grupo-rotulo">Grupo Hendrix</span>
      <a href="{pre}servicos/#seguranca"><img src="{pre}assets/logo/seguranca-privada-branco.png" alt="Hendrix Segurança Privada" height="26"></a>
      <a href="{pre}servicos/#facilities"><img src="{pre}assets/logo/facilities-branco.png" alt="Hendrix Serviços Facilities" height="26"></a>
      <a href="{pre}servicos/alarme-monitorado/"><img src="{pre}assets/logo/hendrix-alarmes-branco.svg" alt="Hendrix Alarmes Monitorados" height="26"></a>
    </div>
    <span class="selo selo-mobile">Autorizada pela Polícia Federal · <strong>Alvará nº {EMPRESA['alvara']}</strong></span>
    <div class="lado">
      <span class="selo esconder-mobile">Alvará PF nº {EMPRESA['alvara']}</span>
      {tel_html()}
      <a class="esconder-mobile" href="mailto:{EMPRESA['email']}">{EMPRESA['email']}</a>
      <a class="esconder-mobile" href="{pre}trabalhe-conosco/">Trabalhe conosco</a>
    </div>
  </div>
</div>
<header class="cabecalho">
  <div class="container">
    <a class="logo" href="{pre}" aria-label="Grupo Hendrix, página inicial"><img src="{pre}assets/logo/hendrix-branco.svg" alt="Hendrix Segurança" width="165" height="46"></a>
    <button class="menu-botao" aria-expanded="false" aria-controls="menu-principal" aria-label="Abrir menu">{icone('menu')}</button>
    <nav class="menu" id="menu-principal" aria-label="Menu principal">
      <ul>
        <li><a class="menu-link{at('sobre')}" href="{pre}quem-somos/">Quem somos</a></li>
        <li>
          <button class="menu-link{at('servicos')}" data-submenu="sub-servicos" aria-expanded="false">Serviços {icone('seta', 'seta')}</button>
          <div class="submenu submenu-mega" id="sub-servicos">{mega}<div class="ver-todos"><a class="link-seta" href="{pre}servicos/">Ver todos os serviços</a></div></div>
        </li>
        <li>
          <button class="menu-link{at('segmentos')}" data-submenu="sub-segmentos" aria-expanded="false">Segmentos {icone('seta', 'seta')}</button>
          <div class="submenu submenu-simples" id="sub-segmentos"><h4>Soluções para</h4><ul>{segs}</ul><div class="ver-todos"><a class="link-seta" href="{pre}segmentos/">Todos os segmentos</a></div></div>
        </li>
        <li><a class="menu-link{at('tecnologia')}" href="{pre}servicos/vigia-remoto/">Vigia Remoto</a></li>
        <li><a class="menu-link{at('contato')}" href="{pre}contato/">Contato</a></li>
      </ul>
      <a class="btn btn-primario" href="{pre}orcamento/">Solicitar orçamento</a>
    </nav>
  </div>
</header>"""


def rodape(pre):
    servs = lambda g: "".join('<li><a href="%s">%s</a></li>' % (url_servico(s, pre), E(s["titulo"])) for s in SERVICOS if s["grupo"] == g)
    flutuante = (f'<a class="flutuante whats" href="{whats_url()}" target="_blank" rel="noopener">{_WHATS}<span class="txt">WhatsApp</span></a>'
                 if EMPRESA["whatsapp"] else
                 f'<a class="flutuante" href="{pre}orcamento/">{icone("documento")}<span class="txt">Orçamento rápido</span></a>')
    return f"""
<footer class="rodape">
  <div class="container">
    <div class="rodape-grade">
      <div>
        <a class="logo" href="{pre}"><img src="{pre}assets/logo/hendrix-branco.svg" alt="Hendrix Segurança" width="186" height="52"></a>
        <p>Segurança privada, tecnologia e facilities para empresas, indústrias e condomínios em todo o Paraná.</p>
        <div class="alvara">{icone('escudo')}<span>Autorizada pela Polícia Federal<br><strong>Alvará nº {EMPRESA['alvara']}</strong></span></div>
        <div class="redes"><a href="https://instagram.com/{EMPRESA['instagram']}" target="_blank" rel="noopener" aria-label="Instagram da Hendrix">{icone('instagram')}</a></div>
      </div>
      <div><h4>Segurança</h4><ul>{servs('seguranca')}</ul></div>
      <div><h4>Tecnologia</h4><ul>{servs('tecnologia')}</ul><h4 style="margin-top:22px">Facilities</h4><ul>{servs('facilities')}</ul></div>
      <div>
        <h4>Fale com a Hendrix</h4>
        <ul>
          <li>{tel_html()}</li>
          <li><a href="mailto:{EMPRESA['email']}">{EMPRESA['email']}</a></li>
          <li>{E(EMPRESA['endereco'])}<br>{E(EMPRESA['bairro'])}, {E(EMPRESA['cidade'])}/{EMPRESA['uf']}<br>CEP {EMPRESA['cep']}</li>
          <li><a href="{pre}orcamento/">Solicitar orçamento</a></li>
          <li><a href="{pre}trabalhe-conosco/">Trabalhe conosco</a></li>
          <li><a href="{pre}quem-somos/">Quem somos</a></li>
        </ul>
      </div>
    </div>
    <div class="rodape-base">
      <span>© <span id="ano">2026</span> Hendrix Segurança Privada. Todos os direitos reservados.</span>
      <span><a href="{pre}privacidade/">Política de privacidade (LGPD)</a></span>
    </div>
  </div>
</footer>
{flutuante}
<script src="{pre}assets/js/site.js" defer></script>"""


def pagina(caminho, titulo, descricao, corpo, ativo="", imagem_og=None, extra_head="", jsonld=None):
    profundidade = caminho.count("/")
    pre = "../" * profundidade
    url = EMPRESA["dominio"] + "/" + (caminho[:-len("index.html")] if caminho.endswith("index.html") else caminho)
    og = imagem_og or "assets/img/sede-frente.jpg"
    og_url = og if og.startswith("http") else EMPRESA["dominio"] + "/" + og
    titulo_full = titulo if "Hendrix" in titulo else "%s | Hendrix Segurança" % titulo
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">%s</script>' % json.dumps(jsonld, ensure_ascii=False)
    doc = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(titulo_full)}</title>
<meta name="description" content="{E(descricao)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#01203f">
<script>document.documentElement.className+=" js"</script>
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Hendrix Segurança">
<meta property="og:title" content="{E(titulo_full)}">
<meta property="og:description" content="{E(descricao)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_url}">
<link rel="icon" href="{pre}assets/logo/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Mulish:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/css/site.css">
{extra_head}{ld}
</head>
<body>
{cabecalho(pre, ativo)}
<main id="conteudo">
{corpo(pre)}
</main>
{rodape(pre)}
</body>
</html>
"""
    destino = os.path.join(RAIZ, caminho)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8") as f:
        f.write(doc)
    if caminho != "404.html":
        PAGINAS.append(url)


# --------------------------------------------------------------------------- blocos reutilizáveis
def faixa_cta(pre, titulo="Vamos avaliar a segurança do seu espaço?",
              texto="Visita técnica e diagnóstico de risco gratuitos. Você fala direto com quem decide."):
    return f"""
<section class="faixa-cta">
  <div class="container">
    <div>
      <h2>{E(titulo)}</h2>
      <p>{E(texto)}</p>
    </div>
    <div class="acoes">
      <a class="btn btn-escuro" href="{pre}orcamento/">Solicitar orçamento</a>
      <a class="btn btn-contorno" href="tel:{EMPRESA['telefone_link']}">{icone('telefone')} {EMPRESA['telefone']}</a>
    </div>
  </div>
</section>"""


def faq(itens, titulo="Perguntas frequentes"):
    det = "".join('<details><summary>%s</summary><p>%s</p></details>' % (E(p), E(r)) for p, r in itens)
    return f'<div class="faq"><h2>{E(titulo)}</h2>{det}</div>'


def faq_jsonld(itens):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": p, "acceptedAnswer": {"@type": "Answer", "text": r}} for p, r in itens]}


def card_servico(s, pre):
    return f"""<a class="servico-card revelar" href="{url_servico(s, pre)}">
  <div class="img"><img src="{img_src(s['img'], pre)}" alt="" loading="lazy" width="640" height="360"></div>
  <div class="corpo"><h3>{E(s['titulo'])}</h3><p>{E(s['resumo'])}</p><span class="link-seta">Saiba mais</span></div>
</a>"""


def hero_interno(pre, migalhas, eyebrow, titulo, sub, imagem, acoes=True):
    mig = ' <span>/</span> '.join('<a href="%s">%s</a>' % (pre + u, E(n)) if u is not None else E(n) for n, u in migalhas)
    bt = (f'<div class="acoes"><a class="btn btn-primario" href="{pre}orcamento/">Solicitar orçamento</a>'
          f'<a class="btn btn-contorno" href="tel:{EMPRESA["telefone_link"]}">{icone("telefone")} {EMPRESA["telefone"]}</a></div>') if acoes else ""
    return f"""
<section class="hero hero-interna">
  <img class="hero-img" src="{img_src(imagem, pre)}" alt="" fetchpriority="high">
  <div class="container">
    <nav class="migalhas" aria-label="Você está em">{mig}</nav>
    <span class="eyebrow">{E(eyebrow)}</span>
    <h1>{E(titulo)}</h1>
    <p class="sub">{E(sub)}</p>
    {bt}
  </div>
</section>"""


ORG_LD = {
    "@context": "https://schema.org",
    "@type": "LocalBusiness",
    "@id": EMPRESA["dominio"] + "/#empresa",
    "name": "Hendrix Segurança Privada",
    "alternateName": "Grupo Hendrix",
    "url": EMPRESA["dominio"],
    "logo": EMPRESA["dominio"] + "/assets/logo/hendrix.svg",
    "image": EMPRESA["dominio"] + "/assets/img/sede-frente.jpg",
    "telephone": "+55 41 3203-0343",
    "email": EMPRESA["email"],
    "foundingDate": EMPRESA["fundacao"],
    "address": {"@type": "PostalAddress", "streetAddress": EMPRESA["endereco"], "addressLocality": EMPRESA["cidade"],
                "addressRegion": EMPRESA["uf"], "postalCode": EMPRESA["cep"], "addressCountry": "BR"},
    "areaServed": {"@type": "State", "name": "Paraná"},
    "openingHours": "Mo-Su 00:00-23:59",
    "sameAs": ["https://instagram.com/" + EMPRESA["instagram"]],
}


# --------------------------------------------------------------------------- páginas
def home():
    publicos = [
        ("condominios", "predio", "Condomínios", "condominio",
         "Portaria que não fica vazia, controle de quem entra e custo sob controle para o síndico.",
         ["portaria-remota", "portaria-e-recepcao", "controle-de-acesso", "vigilancia-desarmada", "limpeza-e-conservacao"]),
        ("industrias", "fabrica", "Indústrias e logística", "galpao",
         "Perímetro protegido, controle de caminhões e prestadores e tecnologia que detecta invasões antes do prejuízo.",
         ["vigilancia-armada", "controlador-de-acesso", "analise-de-video-com-ia", "escolta-armada", "pronta-resposta"]),
        ("empresas-e-escritorios", "maleta", "Empresas", "recepcao",
         "Segurança, recepção, limpeza e apoio em um contrato só, com atendimento direto pelos gestores.",
         ["portaria-e-recepcao", "controlador-de-acesso", "vigilancia-desarmada", "limpeza-e-conservacao", "apoio-administrativo"]),
        ("comercio-e-varejo", "loja", "Comércio", "shopping",
         "Prevenção de perdas na loja e resposta rápida quando o alarme dispara fora do horário.",
         ["alarme-monitorado", "pronta-resposta", "vigilancia-desarmada", "central-de-monitoramento", "vigia-remoto"]),
    ]

    def corpo(pre):
        abas = "".join(
            f'<button class="aba" role="tab" id="aba-{i}" aria-controls="painel-{i}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{icone(ic)}{E(n)}</button>'
            for i, (_, ic, n, _, _, _) in enumerate(publicos))
        paineis = ""
        for i, (seg, ic, n, im, txt, sv) in enumerate(publicos):
            chips = "".join('<a class="chip" href="%s">%s</a>' % (url_servico(SERV[s], pre), E(SERV[s]["titulo"])) for s in sv)
            paineis += f"""<div class="painel" role="tabpanel" id="painel-{i}" aria-labelledby="aba-{i}"{'' if i == 0 else ' hidden'}>
  <div><h3 style="font-size:1.6rem">{E(n)}</h3><p style="color:var(--texto-suave);font-size:1.08rem">{E(txt)}</p>
  <div class="chips">{chips}</div><a class="btn btn-escuro" href="{url_segmento(SEG[seg], pre)}">Ver soluções para {E(n.lower())}</a></div>
  <div class="painel-img"><img src="{img_src(im, pre)}" alt="" loading="lazy"></div>
</div>"""

        pilares_img = {"seguranca": "vig_viatura", "tecnologia": "central_2", "facilities": "recepcao"}
        pilares_logo = {"seguranca": ("seguranca-privada-azul.png", "Hendrix Segurança Privada"),
                        "tecnologia": ("hendrix-alarmes.svg", "Hendrix Alarmes Monitorados"),
                        "facilities": ("facilities-azul.png", "Hendrix Serviços Facilities")}
        pilares = ""
        for g, nome, desc in GRUPOS:
            itens = "".join('<li><a href="%s">%s</a></li>' % (url_servico(s, pre), E(s["titulo"])) for s in SERVICOS if s["grupo"] == g)
            pilares += f"""<article class="pilar revelar">
  <div class="pilar-img"><img src="{img_src(pilares_img[g], pre)}" alt="" loading="lazy"><span class="tag">{nome}</span></div>
  <div class="pilar-corpo"><img class="pilar-logo" src="{pre}assets/logo/{pilares_logo[g][0]}" alt="{pilares_logo[g][1]}" loading="lazy"><p style="color:var(--texto-suave)">{E(desc)}</p><ul>{itens}</ul></div>
</article>"""

        difs = "".join(f'<div class="cartao revelar"><div class="icone">{icone(ic)}</div><h3>{E(t)}</h3><p>{E(d)}</p></div>' for ic, t, d in DIFERENCIAIS)

        return f"""
<section class="hero">
  <img class="hero-img" src="{pre}assets/img/sede-frente.jpg" alt="Sede da Hendrix Segurança em Curitiba com viaturas da frota" fetchpriority="high">
  <div class="container">
    <span class="eyebrow">Segurança privada · Tecnologia · Facilities</span>
    <h1>Seu posto nunca fica descoberto.</h1>
    <p class="sub">Vigilância, monitoramento 24h e facilities com central própria, equipe tática na rua dia e noite e autorização da Polícia Federal. Em todo o Paraná, com atendimento direto de quem decide.</p>
    <div class="acoes">
      <a class="btn btn-primario" href="{pre}orcamento/">Solicitar diagnóstico gratuito</a>
      <a class="btn btn-contorno" href="{pre}servicos/">Conhecer os serviços</a>
    </div>
  </div>
</section>

<section class="confianca" aria-label="A Hendrix em números">
  <div class="container">
    <div class="item">{icone('grupo')}<div><div class="num">{EMPRESA['colaboradores']}+</div><div class="rotulo">colaboradores em campo</div></div></div>
    <div class="item">{icone('relogio')}<div><div class="num">24h</div><div class="rotulo">central própria e equipe tática na rua</div></div></div>
    <div class="item">{icone('estrela')}<div><div class="num">20+</div><div class="rotulo">anos de experiência da nossa liderança</div></div></div>
    <div class="item">{icone('escudo')}<div><div class="num">PF</div><div class="rotulo">Alvará nº {EMPRESA['alvara']} · todo o Paraná</div></div></div>
  </div>
</section>

<section class="secao">
  <div class="container">
    <div class="secao-cab"><span class="eyebrow eyebrow-escuro">Soluções por tipo de cliente</span>
      <h2>Do que você precisa proteger?</h2>
      <p>Cada operação tem riscos diferentes. Escolha o seu perfil e veja as soluções que mais fazem sentido.</p></div>
    <div class="abas-lista" role="tablist" aria-label="Tipos de cliente">{abas}</div>
    {paineis}
  </div>
</section>

<section class="secao secao-alt">
  <div class="container">
    <div class="secao-cab"><span class="eyebrow eyebrow-escuro">Empresas do Grupo Hendrix</span>
      <h2>Três especialidades, um só parceiro</h2>
      <p>O Grupo Hendrix reúne segurança privada, alarmes monitorados e serviços de facilities. Você pode contratar uma empresa ou reunir tudo em um contrato, com a mesma gestão e um único ponto de contato.</p></div>
    <div class="grade g3">{pilares}</div>
  </div>
</section>

<section class="secao">
  <div class="container">
    <div class="garantia revelar">
      <div>
        <span class="eyebrow">O compromisso Hendrix</span>
        <h2>Posto 100% coberto. Sem exceção.</h2>
        <p>O maior risco de um contrato de segurança é o posto vazio: o vigilante que faltou, o porteiro que saiu de férias, a troca que não chegou. Na Hendrix, uma reserva técnica de profissionais garante a substituição, e a nossa equipe tática dá apoio enquanto isso. O seu patrimônio não fica exposto.</p>
        <a class="btn btn-primario" href="{pre}orcamento/" style="margin-top:10px">Quero esse compromisso</a>
      </div>
      <div class="selo-grande"><div class="circulo"><span>100%</span></div><small>dos postos cobertos</small></div>
    </div>
  </div>
</section>

<section class="secao secao-escura">
  <div class="container">
    <div class="secao-cab"><span class="eyebrow">Por que a Hendrix</span>
      <h2>O que um cliente encontra aqui e não encontra nas gigantes</h2>
      <p>Estrutura de empresa grande, atendimento de quem conhece cada posto.</p></div>
    <div class="grade g3">{difs}</div>
  </div>
</section>

<section class="secao">
  <div class="container">
    <div class="dividido">
      <div class="dividido-img"><img src="{pre}assets/img/central-7221.jpg" alt="Operadores na central de monitoramento 24h da Hendrix" loading="lazy"></div>
      <div>
        <span class="eyebrow eyebrow-escuro">Tecnologia própria</span>
        <h2>Câmeras que avisam antes do prejuízo</h2>
        <p>Desenvolvemos o nosso próprio software de análise de vídeo. Ele transforma câmeras em sensores inteligentes e avisa a central quando algo sai do padrão, para que a equipe aja antes do problema acontecer.</p>
        <ul class="check">
          <li>Reconhecimento facial e listas de alerta</li>
          <li>Linha e zona de intrusão (cerca virtual)</li>
          <li>Detecção de uso de EPI em indústrias</li>
          <li>Leitura automática de placas de veículos</li>
          <li>Regras adaptadas a cada cliente, porque o software é nosso</li>
        </ul>
        <a class="link-seta" href="{pre}servicos/analise-de-video-com-ia/">Conhecer a análise de vídeo com IA</a>
      </div>
    </div>
  </div>
</section>

<section class="secao secao-escura vigia-home">
  <div class="container dividido inverso">
    <div class="dividido-img vigia-home-img"><img src="{pre}assets/img/vigia-noite-avenida.jpg" alt="Totem Vigia Remoto da Hendrix à noite" loading="lazy"></div>
    <div>
      <span class="eyebrow">Novo · Tecnologia Hendrix</span>
      <h2>Vigia Remoto: o totem que vigia, analisa e chama a equipe</h2>
      <p>Totem de monitoramento com IA própria, energia solar, giroflex e ligação direta com a central 24h e a equipe tática. Ideal para ruas de condomínio, estacionamentos, pátios e obras.</p>
      <ul class="check">
        <li>Reconhecimento facial e leitura de placas</li>
        <li>Zona de intrusão, perímetro e detecção de EPI</li>
        <li>Resposta humana 24h, não só gravação</li>
      </ul>
      <a class="btn btn-primario" href="{pre}servicos/vigia-remoto/">Conhecer o Vigia Remoto</a>
    </div>
  </div>
</section>

<section class="secao secao-alt">
  <div class="container">
    <div class="secao-cab"><span class="eyebrow eyebrow-escuro">Estrutura real</span>
      <h2>Sede, frota, central e equipe que você pode visitar</h2>
      <p>Nada de imagem genérica: esta é a Hendrix. Venha tomar um café na nossa sede em Curitiba.</p></div>
    <div class="galeria">
      <figure><img src="{pre}assets/img/sede-frota.jpg" alt="Fachada da sede da Hendrix com viaturas" loading="lazy"><figcaption>Sede e frota em Curitiba</figcaption></figure>
      <figure><img src="{pre}assets/img/central-7248.jpg" alt="Operadora na central de monitoramento" loading="lazy"><figcaption>Central 24h</figcaption></figure>
      <figure><img src="{pre}assets/img/vigilante-viatura.jpg" alt="Vigilante Hendrix ao lado da viatura" loading="lazy"><figcaption>Equipe tática</figcaption></figure>
      <figure><img src="{pre}assets/img/reuniao.jpg" alt="Reunião da equipe de gestão da Hendrix" loading="lazy"><figcaption>Gestão próxima</figcaption></figure>
      <figure><img src="{pre}assets/img/vigilante-sede.jpg" alt="Vigilante Hendrix uniformizado" loading="lazy"><figcaption>Profissionais treinados</figcaption></figure>
    </div>
  </div>
</section>

<section class="secao">
  <div class="container">
    <div class="secao-cab centro"><span class="eyebrow eyebrow-escuro">Como funciona</span>
      <h2>Do primeiro contato ao posto funcionando</h2></div>
    <div class="grade g4 passos">
      <div class="passo revelar"><h3>Diagnóstico gratuito</h3><p>Visitamos o local, entendemos a rotina e mapeamos os riscos.</p></div>
      <div class="passo revelar"><h3>Proposta sob medida</h3><p>Você recebe a combinação certa de pessoas e tecnologia, sem excesso.</p></div>
      <div class="passo revelar"><h3>Implantação</h3><p>Seleção da equipe, instalação dos equipamentos e treinamento no local.</p></div>
      <div class="passo revelar"><h3>Acompanhamento</h3><p>Supervisão constante, relatórios e contato direto com a gestão.</p></div>
    </div>
  </div>
</section>

<section class="secao secao-alt">
  <div class="container" style="max-width:900px">{faq(FAQ_GERAL)}</div>
</section>
{faixa_cta(pre)}"""

    pagina("index.html", "Hendrix Segurança | Segurança Privada, Monitoramento 24h e Facilities no Paraná",
           "Vigilância armada e desarmada, monitoramento 24h com central própria, portaria remota e facilities em Curitiba e todo o Paraná. Autorizada pela Polícia Federal. Posto 100% coberto.",
           corpo, jsonld=[ORG_LD, faq_jsonld(FAQ_GERAL)])


def pagina_servico(s):
    def corpo(pre):
        inclui = "".join("<li>%s</li>" % E(x) for x in s["inclui"])
        bens = "".join('<div class="beneficio"><strong>%s</strong><span>%s</span></div>' % (E(a), E(b)) for a, b in s["beneficios"])
        ideal = "".join('<a class="chip" href="%s">%s</a>' % (url_segmento(SEG[x], pre), E(SEG[x]["titulo"])) for x in s["ideal"])
        mesmo_grupo = "".join('<li><a href="%s"%s>%s</a></li>' % (url_servico(o, pre), ' aria-current="page"' if o is s else "", E(o["titulo"]))
                              for o in SERVICOS if o["grupo"] == s["grupo"])
        relacionados = [o for o in SERVICOS if o is not s and any(seg in o["ideal"] for seg in s["ideal"]) and o["grupo"] != s["grupo"]][:3]
        rel = "".join(card_servico(o, pre) for o in relacionados)
        return hero_interno(pre, [("Início", ""), ("Serviços", "servicos/"), (GRUPO_NOME[s["grupo"]], None)],
                            GRUPO_NOME[s["grupo"]], s["titulo"], s["resumo"], s["img"]) + f"""
<section class="secao">
  <div class="container servico-layout">
    <article class="conteudo">
      <p class="lead">{E(s['intro'])}</p>
      <h2>O que está incluído</h2>
      <ul class="check">{inclui}</ul>
      <h2>Por que contratar com a Hendrix</h2>
      <div class="beneficios">{bens}</div>
      <h2>Indicado para</h2>
      <div class="chips">{ideal}</div>
      <p class="endosso">{E(ENDOSSO)}</p>
      <div style="margin-top:48px">{faq(s['faq'])}</div>
    </article>
    <aside class="lateral">
      <div class="caixa-cta">
        <h3>Peça uma proposta de {E(s['titulo'].lower())}</h3>
        <p>Visita técnica e diagnóstico de risco gratuitos, sem compromisso.</p>
        <a class="btn btn-primario" href="{pre}orcamento/?servico={s['slug']}">Solicitar orçamento</a>
        <a class="tel" href="tel:{EMPRESA['telefone_link']}">ou ligue {EMPRESA['telefone']}</a>
      </div>
      <div class="caixa-lista"><h4>{GRUPO_NOME[s['grupo']]}</h4><ul>{mesmo_grupo}</ul></div>
    </aside>
  </div>
</section>
{('<section class="secao secao-alt"><div class="container"><div class="secao-cab"><h2>Combina bem com</h2></div><div class="grade g3">' + rel + '</div></div></section>') if rel else ''}
{faixa_cta(pre)}"""

    ld = [{"@context": "https://schema.org", "@type": "Service", "name": s["titulo"], "description": s["resumo"],
           "provider": {"@id": ORG_LD["@id"]}, "areaServed": {"@type": "State", "name": "Paraná"}},
          faq_jsonld(s["faq"])]
    pagina("servicos/%s/index.html" % s["slug"], s["titulo_seo"], s["resumo"] + " Hendrix Segurança, autorizada pela Polícia Federal.",
           corpo, ativo="tecnologia" if s["slug"] == "analise-de-video-com-ia" else "servicos", imagem_og=IMG[s["img"]], jsonld=ld)


def pagina_vigia():
    s = SERV["vigia-remoto"]
    recursos = [
        ("pessoa", "Reconhecimento facial", "Identifica rostos cadastrados e listas de alerta, e avisa a central quando alguém de interesse aparece."),
        ("caminhao", "Leitura de placas (LPR)", "Lê placas de veículos automaticamente e registra entradas, saídas e veículos suspeitos."),
        ("escudo", "Zona de intrusão", "Cria áreas virtuais proibidas: se alguém entra fora do horário, o alerta sai na hora."),
        ("olho", "Proteção de perímetro", "Linha virtual em muros, cercas e portões para detectar quem tenta cruzar o limite."),
        ("check", "Detecção de EPI", "Confere o uso de capacete, colete e outros equipamentos em indústrias e obras."),
        ("sirene", "Giroflex e iluminação", "Luz forte e giroflex azul deixam a presença da segurança clara, de dia e de noite."),
        ("folha", "Energia solar", "Painel solar no topo do totem, que reduz a dependência da rede elétrica do local."),
        ("monitor", "Central Hendrix 24h", "Cada alerta é verificado por um operador da nossa central própria, em Curitiba."),
    ]
    usos = [("predio", "Condomínios e ruas"), ("loja", "Comércio e estacionamentos"), ("fabrica", "Indústrias e pátios"),
            ("caminhao", "Logística e cargas"), ("maleta", "Empresas e sedes"), ("evento", "Obras e eventos")]

    def corpo(pre):
        rec = "".join(f'<div class="cartao revelar"><div class="icone">{icone(ic)}</div><h3>{E(t)}</h3><p>{E(d)}</p></div>' for ic, t, d in recursos)
        uso = "".join(f'<div class="uso">{icone(ic)}<span>{E(t)}</span></div>' for ic, t in usos)
        return f"""
<section class="hero hero-produto">
  <div class="container produto-grade">
    <div>
      <nav class="migalhas" aria-label="Você está em"><a href="{pre}">Início</a> <span>/</span> <a href="{pre}servicos/">Serviços</a> <span>/</span> Tecnologia</nav>
      <span class="eyebrow">Tecnologia Hendrix · Proteção ativa 24h</span>
      <h1>Vigia Remoto</h1>
      <p class="sub">O totem de monitoramento da Hendrix. Câmeras com inteligência artificial, energia solar, giroflex e conexão direta com a nossa central 24h e a equipe tática. Vigilância visível onde não faz sentido manter um posto fixo.</p>
      <div class="selos-produto">
        <span>{icone('olho')}IA com software próprio</span><span>{icone('folha')}Energia solar</span><span>{icone('monitor')}Central 24h</span><span>{icone('sirene')}Equipe tática</span>
      </div>
      <div class="acoes">
        <a class="btn btn-primario" href="{pre}orcamento/?servico=vigia-remoto">Quero um Vigia Remoto</a>
        <a class="btn btn-contorno" href="#como-funciona">Como funciona</a>
      </div>
    </div>
    <figure class="produto-foto"><img src="{pre}assets/img/vigia-noite-rua.jpg" alt="Totem Vigia Remoto da Hendrix iluminado à noite em uma avenida" fetchpriority="high"></figure>
  </div>
</section>

<section class="secao">
  <div class="container dividido">
    <div>
      <span class="eyebrow eyebrow-escuro">O que é</span>
      <h2>Um vigilante que não pisca, não falta e não dorme</h2>
      <p class="lead" style="font-size:1.15rem">O Vigia Remoto é um totem instalado no seu condomínio, rua, pátio ou estacionamento. Ele combina câmeras com inteligência artificial, iluminação e giroflex, e fica ligado o tempo todo à central de monitoramento da Hendrix.</p>
      <p>Muitos totens do mercado só gravam imagens. O Vigia Remoto analisa o que acontece em tempo real com o <strong>software de IA desenvolvido pela própria Hendrix</strong> e, quando detecta algo fora do normal, um operador verifica e a nossa <strong>equipe tática</strong> pode ser enviada ao local.</p>
      <ul class="check">
        <li>Presença ostensiva que inibe a ação antes que ela aconteça</li>
        <li>Regras de IA configuradas para a realidade de cada local</li>
        <li>Resposta humana: central própria e viaturas na rua 24h</li>
      </ul>
    </div>
    <div class="video-produto">
      <video src="{pre}assets/video/vigia-remoto.mp4" poster="{pre}assets/img/vigia-video-capa.jpg" autoplay muted loop playsinline preload="metadata" aria-label="Vídeo do totem Vigia Remoto instalado"></video>
    </div>
  </div>
</section>

<section class="secao secao-escura">
  <div class="container">
    <div class="secao-cab"><span class="eyebrow">Recursos</span><h2>Inteligência artificial que trabalha para você</h2>
      <p>Uma única estrutura, vários recursos. Você escolhe o que faz sentido para o seu local.</p></div>
    <div class="grade g4">{rec}</div>
  </div>
</section>

<section class="secao" id="como-funciona">
  <div class="container">
    <div class="secao-cab centro"><span class="eyebrow eyebrow-escuro">Como funciona</span><h2>Da detecção à ação em quatro passos</h2></div>
    <div class="grade g4 passos">
      <div class="passo revelar"><h3>Detecta</h3><p>As câmeras e a IA identificam pessoas, veículos, placas e movimentos fora do padrão.</p></div>
      <div class="passo revelar"><h3>Alerta</h3><p>O evento chega na hora à central de monitoramento da Hendrix, com as imagens.</p></div>
      <div class="passo revelar"><h3>Verifica</h3><p>Um operador confere a situação e entra em contato com o responsável pelo local.</p></div>
      <div class="passo revelar"><h3>Age</h3><p>Se for preciso, a equipe tática vai até o local e as autoridades são acionadas.</p></div>
    </div>
  </div>
</section>

<section class="secao secao-alt">
  <div class="container dividido inverso">
    <div class="dividido-img"><img src="{pre}assets/img/vigia-noite-sede.jpg" alt="Vigia Remoto em frente à sede da Hendrix à noite" loading="lazy"></div>
    <div>
      <span class="eyebrow eyebrow-escuro">Onde usar</span>
      <h2>Proteção para áreas abertas e locais sem posto fixo</h2>
      <p>O Vigia Remoto cobre áreas em que manter um vigilante 24h seria caro ou pouco eficiente, e pode trabalhar junto com a vigilância presencial onde o risco é maior.</p>
      <div class="usos">{uso}</div>
    </div>
  </div>
</section>

<section class="secao">
  <div class="container">
    <div class="secao-cab"><span class="eyebrow eyebrow-escuro">Por que o Vigia Remoto</span><h2>O que ele tem que outros totens não têm</h2></div>
    <div class="grade g3">
      <div class="cartao revelar"><div class="icone">{icone('olho')}</div><h3>Software próprio</h3><p>A IA foi desenvolvida pela Hendrix. Ajustamos regras, horários e alertas para o seu local, sem depender de fabricante.</p></div>
      <div class="cartao revelar"><div class="icone">{icone('sirene')}</div><h3>Resposta com equipe tática</h3><p>Não ficamos só na gravação: a central verifica e a nossa equipe tática pode ir até o local, 24 horas por dia.</p></div>
      <div class="cartao revelar"><div class="icone">{icone('escudo')}</div><h3>Empresa de segurança autorizada</h3><p>Operado por uma empresa de segurança privada autorizada pela Polícia Federal (Alvará nº {EMPRESA['alvara']}).</p></div>
    </div>
  </div>
</section>

<section class="secao secao-alt">
  <div class="container">
    <div class="galeria">
      <figure><img src="{pre}assets/img/vigia-dia-sede.jpg" alt="Vigia Remoto durante o dia" loading="lazy"><figcaption>Instalação na sede da Hendrix</figcaption></figure>
      <figure><img src="{pre}assets/img/vigia-noite-avenida.jpg" alt="Vigia Remoto iluminando a avenida" loading="lazy"><figcaption>Iluminação e giroflex à noite</figcaption></figure>
      <figure><img src="{pre}assets/img/vigia-dia-viatura.jpg" alt="Vigia Remoto ao lado de viatura Hendrix" loading="lazy"><figcaption>Integrado à equipe tática</figcaption></figure>
      <figure><img src="{pre}assets/img/vigia-noite-calcada.jpg" alt="Vigia Remoto em calçada à noite" loading="lazy"><figcaption>Presença 24h</figcaption></figure>
      <figure><img src="{pre}assets/img/central-7255.jpg" alt="Central de monitoramento Hendrix" loading="lazy"><figcaption>Central própria</figcaption></figure>
    </div>
  </div>
</section>

<section class="secao">
  <div class="container" style="max-width:900px">{faq(s['faq'])}</div>
</section>
{faixa_cta(pre, 'Leve o Vigia Remoto para o seu local', 'Fazemos a visita técnica e o diagnóstico de risco sem custo e indicamos o melhor ponto de instalação.')}"""

    ld = [{"@context": "https://schema.org", "@type": "Service", "name": "Vigia Remoto", "serviceType": "Totem de monitoramento com inteligência artificial",
           "description": s["resumo"], "provider": {"@id": ORG_LD["@id"]}, "areaServed": {"@type": "State", "name": "Paraná"}},
          faq_jsonld(s["faq"])]
    pagina("servicos/vigia-remoto/index.html", s["titulo_seo"],
           "Vigia Remoto da Hendrix: totem de monitoramento com IA (reconhecimento facial, leitura de placas, intrusão, perímetro e EPI), energia solar, central 24h e equipe tática.",
           corpo, ativo="tecnologia", imagem_og="assets/img/vigia-dia-viatura.jpg", jsonld=ld)
    # endereço antigo
    destino = os.path.join(RAIZ, "servicos/totens-de-seguranca/index.html")
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8") as f:
        f.write('<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=../vigia-remoto/"><link rel="canonical" href="%s/servicos/vigia-remoto/"><a href="../vigia-remoto/">Vigia Remoto</a>' % EMPRESA["dominio"])


def pagina_servicos():
    def corpo(pre):
        blocos = ""
        for g, nome, desc in GRUPOS:
            cards = "".join(card_servico(s, pre) for s in SERVICOS if s["grupo"] == g)
            blocos += f'<div class="grupo-titulo" id="{g}"><h2>{nome}</h2></div><p style="color:var(--texto-suave);margin-top:-8px;margin-bottom:24px">{E(desc)}</p><div class="grade g3">{cards}</div>'
        return hero_interno(pre, [("Início", ""), ("Serviços", None)], "Nossos serviços", "Tudo o que o seu patrimônio precisa, em um só parceiro",
                            "Segurança, tecnologia e facilities que podem ser contratados separadamente ou integrados em um único contrato.", "central_3") + \
            f'<section class="secao"><div class="container">{blocos}</div></section>' + faixa_cta(pre)

    pagina("servicos/index.html", "Serviços de Segurança, Tecnologia e Facilities",
           "Conheça todos os serviços da Hendrix: vigilância, escolta, central 24h, alarme monitorado, portaria remota, controle de acesso, limpeza e mais.",
           corpo, ativo="servicos")


def pagina_segmento(sg):
    def corpo(pre):
        dores = "".join("<li>%s</li>" % E(d) for d in sg["dores"])
        cards = "".join(card_servico(SERV[x], pre) for x in sg["servicos"])
        outros = "".join('<li><a href="%s"%s>%s</a></li>' % (url_segmento(o, pre), ' aria-current="page"' if o is sg else "", E(o["titulo"])) for o in SEGMENTOS)
        return hero_interno(pre, [("Início", ""), ("Segmentos", "segmentos/"), (sg["titulo"], None)], "Soluções para " + sg["titulo"].lower(),
                            sg["titulo_seo"].split(" em ")[0].split(" no ")[0], sg["resumo"], sg["img"]) + f"""
<section class="secao">
  <div class="container servico-layout">
    <article class="conteudo">
      <p class="lead">{E(sg['intro'])}</p>
      <h2>Desafios que resolvemos</h2>
      <ul class="check">{dores}</ul>
      <p class="endosso">{E(ENDOSSO)}</p>
    </article>
    <aside class="lateral">
      <div class="caixa-cta"><h3>Fale com um especialista</h3><p>Diagnóstico de risco gratuito para {E(sg['titulo'].lower())}.</p>
        <a class="btn btn-primario" href="{pre}orcamento/?segmento={sg['slug']}">Solicitar orçamento</a>
        <a class="tel" href="tel:{EMPRESA['telefone_link']}">ou ligue {EMPRESA['telefone']}</a></div>
      <div class="caixa-lista"><h4>Outros segmentos</h4><ul>{outros}</ul></div>
    </aside>
  </div>
</section>
<section class="secao secao-alt"><div class="container"><div class="secao-cab"><span class="eyebrow eyebrow-escuro">Soluções recomendadas</span><h2>Serviços para {E(sg['titulo'].lower())}</h2></div><div class="grade g3">{cards}</div></div></section>
{faixa_cta(pre)}"""

    pagina("segmentos/%s/index.html" % sg["slug"], sg["titulo_seo"], sg["resumo"] + " " + sg["intro"][:110].rsplit(" ", 1)[0] + "…",
           corpo, ativo="segmentos", imagem_og=IMG[sg["img"]])


def pagina_segmentos():
    def corpo(pre):
        cards = "".join(f"""<a class="servico-card revelar" href="{url_segmento(s, pre)}"><div class="img"><img src="{img_src(s['img'], pre)}" alt="" loading="lazy"></div>
<div class="corpo"><h3>{E(s['titulo'])}</h3><p>{E(s['resumo'])}</p><span class="link-seta">Ver soluções</span></div></a>""" for s in SEGMENTOS)
        return hero_interno(pre, [("Início", ""), ("Segmentos", None)], "Segmentos", "Soluções para cada tipo de operação",
                            "Condomínios, indústrias, logística, varejo, saúde, educação e empresas: cada um com seus riscos e a sua solução.", "sede_frota") + \
            f'<section class="secao"><div class="container"><div class="grade g3">{cards}</div></div></section>' + faixa_cta(pre)

    pagina("segmentos/index.html", "Segmentos atendidos", "Soluções de segurança e facilities da Hendrix para condomínios, indústrias, logística, varejo, saúde, educação e empresas.",
           corpo, ativo="segmentos")


def pagina_sobre():
    def corpo(pre):
        return hero_interno(pre, [("Início", ""), ("Quem somos", None)], "Quem somos", "Nascemos para fazer segurança do jeito certo",
                            "Fundada em 2021 em Curitiba por profissionais com mais de 20 anos no setor, a Hendrix une estrutura, tecnologia e atendimento próximo.", "sede_frota", acoes=False) + f"""
<section class="secao">
  <div class="container dividido">
    <div>
      <span class="eyebrow eyebrow-escuro">Nossa história</span>
      <h2>Experiência de duas décadas, empresa feita para hoje</h2>
      <p>O Grupo Hendrix nasceu em 2021, em Curitiba, de uma necessidade clara do mercado: segurança qualificada, com profissionais bem preparados e uma gestão que realmente acompanha cada posto.</p>
      <p>Os fundadores já somavam mais de 20 anos de atuação em segurança privada antes de abrir a empresa. Eles conheciam de perto os problemas que mais incomodam o cliente: o posto que fica vazio, o fornecedor que demora para responder, a falta de alguém para tomar decisões.</p>
      <p>Por isso a Hendrix foi construída sobre três pilares: <strong>postos sempre cobertos</strong>, <strong>estrutura própria</strong> (central de monitoramento, frota e equipe tática 24h) e <strong>atendimento direto</strong> com quem decide. Hoje somos mais de {EMPRESA['colaboradores']} colaboradores atendendo empresas, indústrias e condomínios em todo o Paraná.</p>
    </div>
    <div class="dividido-img"><img src="{pre}assets/img/sede-vertical.jpg" alt="Sede da Hendrix em Curitiba" loading="lazy"></div>
  </div>
</section>
<section class="secao secao-alt">
  <div class="container">
    <div class="numeros">
      <div class="numero"><strong>2021</strong><span>ano de fundação, em Curitiba</span></div>
      <div class="numero"><strong>{EMPRESA['colaboradores']}+</strong><span>colaboradores</span></div>
      <div class="numero"><strong>20+</strong><span>anos de experiência da liderança</span></div>
      <div class="numero"><strong>24h</strong><span>central própria e equipe tática</span></div>
    </div>
  </div>
</section>
<section class="secao">
  <div class="container">
    <div class="grade g3">
      <div class="cartao revelar"><div class="icone">{icone('escudo')}</div><h3>Missão</h3><p>Proteger pessoas e patrimônios com profissionais preparados, tecnologia própria e a garantia de que nenhum posto fica descoberto.</p></div>
      <div class="cartao revelar"><div class="icone">{icone('olho')}</div><h3>Visão</h3><p>Ser a referência em segurança privada e facilities no Paraná pela confiança, pela proximidade com o cliente e pela qualidade da operação.</p></div>
      <div class="cartao revelar"><div class="icone">{icone('check')}</div><h3>Valores</h3><p>Compromisso com a palavra, respeito às pessoas, conformidade com a lei, transparência e melhoria contínua.</p></div>
    </div>
  </div>
</section>
<section class="secao secao-escura">
  <div class="container dividido inverso">
    <div class="dividido-img"><img src="{pre}assets/img/vigilante-retrato.jpg" alt="Vigilante da Hendrix" loading="lazy"></div>
    <div>
      <span class="eyebrow">Regularização e compliance</span>
      <h2>Segurança jurídica para quem contrata</h2>
      <p>Segurança privada é atividade regulamentada. Contratar uma empresa irregular pode trazer responsabilidade para o síndico e para a empresa contratante.</p>
      <ul class="check">
        <li>Autorização da Polícia Federal para atuar em todo o Paraná · Alvará nº {EMPRESA['alvara']}</li>
        <li>Vigilantes com formação e reciclagem em dia</li>
        <li>Todos os colaboradores contratados e geridos pela Hendrix</li>
        <li>Tratamento de dados e imagens conforme a LGPD</li>
      </ul>
    </div>
  </div>
</section>
<section class="secao">
  <div class="container">
    <div class="secao-cab"><span class="eyebrow eyebrow-escuro">Nossa estrutura</span><h2>Central de monitoramento própria</h2>
      <p>Operadores acompanham câmeras e alarmes 24 horas por dia, na nossa sede, e acionam a equipe tática sempre que necessário.</p></div>
    <div class="galeria">
      <figure><img src="{pre}assets/img/central-7213.jpg" alt="Central de monitoramento Hendrix" loading="lazy"></figure>
      <figure><img src="{pre}assets/img/central-7255.jpg" alt="Telas de monitoramento" loading="lazy"></figure>
      <figure><img src="{pre}assets/img/central-7237.jpg" alt="Operadores em turno" loading="lazy"></figure>
      <figure><img src="{pre}assets/img/vigilante-colete.jpg" alt="Vigilante com colete" loading="lazy"></figure>
      <figure><img src="{pre}assets/img/vigilante-sede.jpg" alt="Vigilante em frente à sede" loading="lazy"></figure>
    </div>
  </div>
</section>
{faixa_cta(pre, 'Venha conhecer a Hendrix', 'Agende uma visita à nossa sede e à central de monitoramento em Curitiba.')}"""

    pagina("quem-somos/index.html", "Quem somos", "Conheça a história do Grupo Hendrix: fundado em 2021 em Curitiba, com mais de 400 colaboradores, central própria 24h e autorização da Polícia Federal.",
           corpo, ativo="sobre", imagem_og="assets/img/sede-frota.jpg")


def pagina_orcamento():
    def opc(nome, valor, rotulo, ic, tipo="radio"):
        return f'<label class="opcao"><input type="{tipo}" name="{nome}" value="{E(valor)}"><span>{icone(ic)}{E(rotulo)}</span></label>'

    locais = [("Condomínio", "predio"), ("Indústria", "fabrica"), ("Logística / transporte", "caminhao"), ("Comércio / varejo", "loja"),
              ("Empresa / escritório", "maleta"), ("Saúde", "saude"), ("Educação", "escola"), ("Evento", "evento"), ("Residência", "pessoa")]
    seg_por_local = {"condominios": "Condomínio", "industrias": "Indústria", "logistica-e-transporte": "Logística / transporte",
                     "comercio-e-varejo": "Comércio / varejo", "empresas-e-escritorios": "Empresa / escritório", "saude": "Saúde", "educacao": "Educação"}

    def corpo(pre):
        op_local = "".join(opc("local", n, n, ic) for n, ic in locais)
        op_serv = ""
        for g, nome, _ in GRUPOS:
            op_serv += f'<p class="rotulo-grupo" style="margin-top:18px">{nome}</p><div class="opcoes">' + \
                "".join(f'<label class="opcao"><input type="checkbox" name="servicos" value="{E(s["titulo"])}" data-slug="{s["slug"]}"><span>{icone(s["icone"])}{E(s["titulo"])}</span></label>'
                        for s in SERVICOS if s["grupo"] == g) + '</div>'
        return f"""
<section class="hero hero-interna" style="min-height:340px">
  <img class="hero-img" src="{pre}assets/img/central-7260.jpg" alt="">
  <div class="container">
    <nav class="migalhas" aria-label="Você está em"><a href="{pre}">Início</a> <span>/</span> Orçamento</nav>
    <span class="eyebrow">Orçamento em 4 passos</span>
    <h1>Conte o que você precisa proteger</h1>
    <p class="sub">Leva menos de 2 minutos. Um especialista da Hendrix retorna para agendar o diagnóstico de risco gratuito.</p>
  </div>
</section>
<section class="secao" style="padding-top:56px">
  <div class="container" style="max-width:860px">
    <form class="form-cartao" id="form-orcamento" novalidate data-endpoint="{E(EMPRESA['form_endpoint'])}" data-email="{EMPRESA['email']}" data-whats="{EMPRESA['whatsapp']}">
      <div class="progresso" aria-hidden="true"><span class="feito"></span><span></span><span></span><span></span></div>
      <p class="sr-only" aria-live="polite" id="passo-atual">Passo 1 de 4</p>

      <fieldset class="etapa" data-etapa="1" style="border:0;padding:0;margin:0">
        <legend><h2>1. Onde será o serviço?</h2></legend>
        <div class="opcoes">{op_local}</div>
        <p class="erro-campo" data-erro="local">Escolha uma opção para continuar.</p>
      </fieldset>

      <fieldset class="etapa" data-etapa="2" hidden style="border:0;padding:0;margin:0">
        <legend><h2>2. Quais serviços interessam?</h2></legend>
        <p style="color:var(--texto-suave)">Pode marcar mais de um. Se não tiver certeza, avance: ajudamos você a definir no diagnóstico.</p>
        {op_serv}
      </fieldset>

      <fieldset class="etapa" data-etapa="3" hidden style="border:0;padding:0;margin:0">
        <legend><h2>3. Conte um pouco mais</h2></legend>
        <div class="linha-campos">
          <div class="campo"><label for="cidade">Cidade</label><input id="cidade" name="cidade" autocomplete="address-level2" placeholder="Ex.: Curitiba"></div>
          <div class="campo"><label for="horario">Horário de cobertura</label>
            <select id="horario" name="horario"><option value="">Selecione</option><option>24 horas</option><option>Diurno</option><option>Noturno</option><option>Fins de semana</option><option>Evento ou serviço pontual</option><option>Ainda não sei</option></select></div>
        </div>
        <div class="linha-campos">
          <div class="campo"><label for="fornecedor">Já tem um fornecedor hoje?</label>
            <select id="fornecedor" name="fornecedor"><option value="">Selecione</option><option>Sim, quero trocar</option><option>Sim, quero complementar</option><option>Não, será a primeira contratação</option></select></div>
          <div class="campo"><label for="prazo">Para quando?</label>
            <select id="prazo" name="prazo"><option value="">Selecione</option><option>Urgente</option><option>Neste mês</option><option>Nos próximos 3 meses</option><option>Só pesquisando</option></select></div>
        </div>
        <div class="campo"><label for="detalhes">Detalhes (opcional)</label><textarea id="detalhes" name="detalhes" rows="4" placeholder="Ex.: condomínio com 120 apartamentos, 2 portarias, queremos reduzir o custo da portaria."></textarea></div>
      </fieldset>

      <fieldset class="etapa" data-etapa="4" hidden style="border:0;padding:0;margin:0">
        <legend><h2>4. Como falamos com você?</h2></legend>
        <div class="linha-campos">
          <div class="campo"><label for="nome">Nome *</label><input id="nome" name="nome" autocomplete="name" required><p class="erro-campo">Informe seu nome.</p></div>
          <div class="campo"><label for="cargo">Cargo</label><input id="cargo" name="cargo" placeholder="Ex.: síndico, gestor de facilities"></div>
        </div>
        <div class="campo"><label for="empresa">Empresa ou condomínio</label><input id="empresa" name="empresa" autocomplete="organization"></div>
        <div class="linha-campos">
          <div class="campo"><label for="telefone">Telefone / WhatsApp *</label><input id="telefone" name="telefone" type="tel" autocomplete="tel" required placeholder="(41) 90000-0000"><p class="erro-campo">Informe um telefone válido.</p></div>
          <div class="campo"><label for="email">E-mail</label><input id="email" name="email" type="email" autocomplete="email"><p class="erro-campo">Verifique o e-mail.</p></div>
        </div>
        <label class="consentimento"><input type="checkbox" name="lgpd" id="lgpd" required> <span>Autorizo a Hendrix a usar estes dados para responder ao meu pedido, conforme a <a href="{pre}privacidade/" target="_blank">política de privacidade</a>.</span></label>
        <p class="erro-campo" data-erro="lgpd">É preciso autorizar para enviarmos o retorno.</p>
      </fieldset>

      <div class="sucesso" hidden>
        <div class="icone">{icone('check')}</div>
        <h2>Pedido recebido!</h2>
        <p>Obrigado. Um especialista da Hendrix vai entrar em contato em breve. Se preferir, ligue agora para <a href="tel:{EMPRESA['telefone_link']}">{EMPRESA['telefone']}</a>.</p>
      </div>

      <div class="etapa-nav">
        <button type="button" class="btn btn-claro" data-voltar hidden>Voltar</button>
        <button type="button" class="btn btn-primario" data-avancar style="margin-left:auto">Continuar</button>
        <button type="submit" class="btn btn-primario" data-enviar hidden style="margin-left:auto">Enviar pedido</button>
      </div>
    </form>
    <p style="text-align:center;color:var(--texto-suave);margin-top:22px">Prefere falar agora? Ligue {tel_html()} ou escreva para <a href="mailto:{EMPRESA['email']}">{EMPRESA['email']}</a>.</p>
  </div>
</section>
<script>window.HENDRIX_SEG = {json.dumps(seg_por_local, ensure_ascii=False)};</script>
<script src="{pre}assets/js/orcamento.js" defer></script>"""

    pagina("orcamento/index.html", "Solicitar orçamento", "Peça um orçamento de segurança, monitoramento ou facilities em 4 passos. Diagnóstico de risco gratuito.", corpo)


def pagina_contato():
    def corpo(pre):
        mapa_q = "Rua Prefeito Ângelo Lopes, 743, Curitiba, PR"
        from urllib.parse import quote
        return hero_interno(pre, [("Início", ""), ("Contato", None)], "Contato", "Fale com quem decide",
                            "Sem call center e sem fila. Nossa equipe comercial responde rápido e encaminha você para o gestor certo.", "sede", acoes=False) + f"""
<section class="secao">
  <div class="container dividido">
    <div>
      <div class="contato-info">
        <div class="item"><div class="icone">{icone('telefone')}</div><div><strong>Telefone</strong>{tel_html()}</div></div>
        <div class="item"><div class="icone">{icone('email')}</div><div><strong>E-mail comercial</strong><a href="mailto:{EMPRESA['email']}">{EMPRESA['email']}</a></div></div>
        <div class="item"><div class="icone">{icone('local')}</div><div><strong>Matriz</strong>{E(endereco_linha())}</div></div>
        <div class="item"><div class="icone">{icone('relogio')}</div><div><strong>Central de monitoramento</strong>Operação 24 horas, todos os dias</div></div>
        <div class="item"><div class="icone">{icone('instagram')}</div><div><strong>Instagram</strong><a href="https://instagram.com/{EMPRESA['instagram']}" target="_blank" rel="noopener">@{EMPRESA['instagram']}</a></div></div>
      </div>
      <div style="margin-top:30px;display:flex;gap:12px;flex-wrap:wrap">
        <a class="btn btn-primario" href="{pre}orcamento/">Solicitar orçamento</a>
        <a class="btn btn-claro" href="{pre}trabalhe-conosco/">Quero trabalhar na Hendrix</a>
      </div>
    </div>
    <div class="mapa"><iframe title="Mapa da sede da Hendrix em Curitiba" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
      src="https://www.google.com/maps?q={quote(mapa_q)}&output=embed"></iframe></div>
  </div>
</section>"""

    pagina("contato/index.html", "Contato", "Fale com a Hendrix Segurança: (41) 3203-0343, comercial@hendrixseguranca.com.br. Matriz no Alto da XV, Curitiba.", corpo, ativo="contato")


def pagina_trabalhe():
    def corpo(pre):
        return hero_interno(pre, [("Início", ""), ("Trabalhe conosco", None)], "Carreiras", "Faça parte da equipe Hendrix",
                            "Mais de 400 profissionais já trabalham com a gente. Valorizamos treinamento, respeito e oportunidades de crescimento.", "vig_sede", acoes=False) + f"""
<section class="secao">
  <div class="container dividido">
    <div>
      <h2>Quem procuramos</h2>
      <ul class="check">
        <li>Vigilantes com curso de formação e reciclagem em dia</li>
        <li>Porteiros, recepcionistas e controladores de acesso</li>
        <li>Auxiliares de limpeza, jardinagem e manutenção</li>
        <li>Operadores de monitoramento</li>
        <li>Profissionais administrativos e de supervisão</li>
      </ul>
      <h2 style="margin-top:1.4em">Como se candidatar</h2>
      <p>Envie seu currículo para <a href="mailto:{EMPRESA['email']}?subject=Curr%C3%ADculo%20-%20Trabalhe%20conosco">{EMPRESA['email']}</a> com o assunto <strong>“Currículo – cargo desejado”</strong>, informando a cidade onde mora.</p>
      <p style="color:var(--texto-suave);font-size:.95rem">A Hendrix não cobra nenhum valor em processos seletivos.</p>
    </div>
    <div class="dividido-img"><img src="{pre}assets/img/vigilante-viatura.jpg" alt="Profissional da Hendrix" loading="lazy"></div>
  </div>
</section>"""

    pagina("trabalhe-conosco/index.html", "Trabalhe conosco", "Vagas para vigilantes, porteiros, limpeza, monitoramento e administrativo na Hendrix Segurança.", corpo)


def pagina_privacidade():
    def corpo(pre):
        return f"""
<section class="secao"><div class="container conteudo" style="max-width:820px">
<h1 style="font-size:2.2rem">Política de privacidade</h1>
<p>Esta política explica como a Hendrix Segurança Privada trata os dados pessoais coletados neste site, em conformidade com a Lei nº 13.709/2018 (LGPD).</p>
<h2>Quais dados coletamos</h2>
<p>Coletamos apenas os dados que você informa nos formulários (nome, cargo, empresa, telefone, e-mail, cidade e informações sobre o serviço desejado) e dados técnicos de navegação necessários para o funcionamento do site.</p>
<h2>Para que usamos</h2>
<p>Usamos os dados para responder ao seu pedido de contato ou orçamento, agendar visitas técnicas e enviar propostas. Não vendemos nem compartilhamos seus dados com terceiros para fins de marketing.</p>
<h2>Por quanto tempo guardamos</h2>
<p>Pelo tempo necessário para atender à sua solicitação e cumprir obrigações legais.</p>
<h2>Seus direitos</h2>
<p>Você pode pedir acesso, correção ou exclusão dos seus dados a qualquer momento pelo e-mail <a href="mailto:{EMPRESA['email']}">{EMPRESA['email']}</a>.</p>
<h2>Imagens de monitoramento</h2>
<p>As imagens captadas nos serviços de monitoramento são tratadas exclusivamente para a finalidade de segurança prevista em contrato, com acesso restrito e controlado.</p>
<p style="color:var(--texto-suave)">Última atualização: novembro de 2026.</p>
</div></section>"""

    pagina("privacidade/index.html", "Política de privacidade", "Como a Hendrix Segurança trata os dados pessoais, conforme a LGPD.", corpo)


def pagina_404():
    def corpo(pre):
        return f"""<section class="secao"><div class="container" style="text-align:center;max-width:640px">
<h1>Página não encontrada</h1><p>O endereço pode ter mudado. Que tal voltar ao início ou falar com a gente?</p>
<div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:20px"><a class="btn btn-primario" href="/">Ir para o início</a><a class="btn btn-claro" href="/orcamento/">Solicitar orçamento</a></div></div></section>"""

    pagina("404.html", "Página não encontrada", "Página não encontrada.", corpo)


def extras():
    with open(os.path.join(RAIZ, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for u in PAGINAS:
            f.write("  <url><loc>%s</loc></url>\n" % u)
        f.write("</urlset>\n")
    with open(os.path.join(RAIZ, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % EMPRESA["dominio"])
    with open(os.path.join(RAIZ, "CNAME"), "w") as f:
        f.write("hendrixseguranca.com.br\n")
    with open(os.path.join(RAIZ, ".nojekyll"), "w") as f:
        f.write("")


if __name__ == "__main__":
    home()
    pagina_servicos()
    for s in SERVICOS:
        if s["slug"] != "vigia-remoto":
            pagina_servico(s)
    pagina_vigia()
    pagina_segmentos()
    for sg in SEGMENTOS:
        pagina_segmento(sg)
    pagina_sobre()
    pagina_orcamento()
    pagina_contato()
    pagina_trabalhe()
    pagina_privacidade()
    pagina_404()
    extras()
    print("%d páginas geradas em %s" % (len(PAGINAS) + 1, RAIZ))
