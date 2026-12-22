#!/usr/bin/env python3
"""Gera ementa/index.html do Fox.fin a partir de ferramentas/conteudo.py.
(O endereço raiz /fox-fin/ abre o jogo; a ementa mora em /fox-fin/ementa/.)

Uso:
  python3 ferramentas/gerar_pagina.py             # regrava ementa/index.html
  python3 ferramentas/gerar_pagina.py --conferir  # falha se ementa/index.html estiver desatualizado (CI)
"""
import html, json, math, os, random, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from conteudo import ATOS, CICLO, MISSOES, PERSONAGENS, ENTREGAS, LOCALIZACAO, RUBRICA, FRONTEIRAS, REFERENCIAS  # noqa: E402

RAIZ = os.path.dirname(AQUI)
URL = "https://yucavalcante.com/fox-fin/ementa/"
JOGO = "https://yucavalcante.com/fox-fin/"
TITULO = "Curso de modelagem financeira e Excel grátis · Fox.fin"
DESC = ("Aprenda modelagem financeira do zero, de graça e jogando: planilha, juros, VPL, TIR, "
        "três demonstrações, valuation e risco. 20 mundos, em português e inglês.")
OG_ALT = "A raposa Fox, de óculos e gravata azul, diante de uma planilha com um gráfico de valor presente, com o nome Fox.fin."


def e(s):
    return html.escape(s, quote=True)


def T(pt, en, tag="span", cls="", attrs=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{attrs} data-pt="{e(pt)}" data-en="{e(en)}">{e(pt)}</{tag}>'


def P(par, tag="span", cls="", attrs=""):
    return T(par[0], par[1], tag, cls, attrs)


# ---------- curvas de nível do fundo (curvas de nível, como num gráfico de superfície) ----------
def topografia():
    rnd = random.Random(11)
    caminhos = []
    for cx, cy, n, r0 in ((1040, 120, 7, 34), (180, 520, 6, 40), (760, 640, 5, 30)):
        fase = [rnd.uniform(0, 6.28) for _ in range(3)]
        for k in range(n):
            r = r0 + k * 34
            pts = []
            for i in range(73):
                a = i / 72 * 2 * math.pi
                d = r * (1 + 0.13 * math.sin(3 * a + fase[0]) + 0.07 * math.sin(5 * a + fase[1] + k * .3) + 0.04 * math.sin(2 * a + fase[2]))
                pts.append(f"{cx + d * math.cos(a) * 1.35:.1f} {cy + d * math.sin(a):.1f}")
            caminhos.append("M" + " L".join(pts) + "Z")
    return "".join(f'<path d="{c}"/>' for c in caminhos)


# ---------- ilustração do herói: a Fox diante da planilha ----------
RAPOSA = open(os.path.join(AQUI, "raposa.svg.inc"), encoding="utf-8").read().split("\n", 1)[1]


def prancha():
    linhas = [("A", "Investimento", "−300.000"), ("B", "Fluxo anual", "100.000"), ("C", "Taxa", "12%"), ("D", "VPL", "3.735")]
    cel = []
    for k, (ref, rot, val) in enumerate(linhas):
        y = 78 + k * 30
        cel.append(f'<text x="214" y="{y}" class="rot">{k + 2}</text><text x="250" y="{y}" class="cel">{rot}</text><text x="470" y="{y}" class="cel num" text-anchor="end">{val}</text>')
    pts = [(268, 316), (318, 300), (368, 286), (418, 276), (468, 268)]
    dots = "".join(f'<circle class="pt" cx="{x}" cy="{y}" r="3.4"/>' for x, y in pts)
    return f'''<svg class="prancha" viewBox="0 0 520 440" role="img" aria-labelledby="prancha-tit">
          <title id="prancha-tit" data-pt="A raposa Fox, de óculos e gravata azul, diante de uma planilha de valor presente líquido" data-en="Fox the fox, with glasses and a blue tie, in front of a net present value spreadsheet">A raposa Fox, de óculos e gravata azul, diante de uma planilha de valor presente líquido</title>
          <g class="papel-planilha">
            <rect class="mini-papel" x="196" y="40" width="296" height="300" rx="6"/>
            <path class="grade" d="M196 60H492M196 90H492M196 120H492M196 150H492M196 180H492M236 40V180"/>
            <text x="206" y="54" class="rot">fx</text><text x="236" y="54" class="rot formula">=VPL(taxa; fluxos) + investimento</text>
            {"".join(cel)}
            <path class="eixo" d="M250 210V328H480"/>
            <path class="tend" d="M268 316L468 268"/>
            {dots}
            <text x="252" y="204" class="rot" data-pt="valor presente acumulado" data-en="cumulative present value">valor presente acumulado</text>
          </g>
          <svg class="raposa" x="0" y="96" width="230" height="276" viewBox="84 14 230 276">{RAPOSA}</svg>
          <g class="anotacoes">
            <path class="guia" d="M300 40L280 22H250"/>
            <text x="120" y="20" class="rot" data-pt="toda conta tem fórmula visível" data-en="every number shows its formula">toda conta tem fórmula visível</text>
            <path class="guia" d="M492 165L506 165V360H470"/>
            <text x="300" y="372" class="rot" data-pt="VPL positivo, mas por pouco" data-en="positive NPV, but barely">VPL positivo, mas por pouco</text>
            <text x="24" y="420" class="legenda" data-pt="Fig. 1 · Fox, analista do Instituto Meridian" data-en="Fig. 1 · Fox, analyst at the Meridian Institute">Fig. 1 · Fox, analista do Instituto Meridian</text>
          </g>
        </svg>'''


def json_ld():
    secoes = []
    for ato in ATOS:
        for no, nome, cont, _m in ato["mundos"]:
            secoes.append({"@type": "Syllabus", "name": f"Mundo {no}: {nome}", "description": cont[0]})
    dado = {
        "@context": "https://schema.org",
        "@type": "Course",
        "name": "Curso de modelagem financeira grátis · Fox.fin",
        "description": "Aprenda modelagem financeira do zero jogando: 20 mundos, da planilha auditável e do valor do dinheiro no tempo às três demonstrações, valuation, cenários, risco e defesa diante de um comitê.",
        "url": URL,
        "inLanguage": ["pt-BR", "en"],
        "isAccessibleForFree": True,
        "educationalLevel": "Iniciante",
        "teaches": ["Modelagem financeira", "Excel financeiro", "Juros compostos", "Valor presente líquido (VPL)",
                    "Taxa interna de retorno (TIR)", "Três demonstrações financeiras", "Valuation por DCF", "Análise de cenários e risco"],
        "image": JOGO + "img/og.png",
        "provider": {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"},
        "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"},
        "offers": {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"},
        "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": "PT50H"},
        "license": "https://creativecommons.org/licenses/by-nc-sa/4.0/",
        "syllabusSections": secoes,
    }
    return json.dumps(dado, ensure_ascii=False, indent=1)


RAIZ_REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Mundos jogáveis: vêm do conteúdo do jogo (conteudo/mundos.json), para a ementa nunca prometer o que não está no ar
JOGAVEIS = [m["numero"] for m in json.load(open(os.path.join(RAIZ_REPO, "conteudo", "mundos.json"), encoding="utf-8"))["mundos"]]


def faixa(nums):
    return f"{nums[0]} a {nums[-1]}", f"{nums[0]} to {nums[-1]}"


def aulas_html():
    raiz = RAIZ_REPO
    mundos = json.load(open(os.path.join(raiz, "conteudo", "mundos.json"), encoding="utf-8"))["mundos"]
    itens = []
    for m in mundos:
        for mid in m["missoes"]:
            seo = json.load(open(os.path.join(raiz, "conteudo", "missoes", mid + ".json"), encoding="utf-8"))["seo"]
            pt = seo["titulo"]["pt"].split(":")[0]
            en = seo["titulo"]["en"].split(":")[0]
            itens.append(f'          <li><span class="aula-no">{m["numero"]}</span> <a href="aulas/{seo["slug"]}/">{T(pt, en)}</a></li>')
    return ('      <div class="aulas-abertas">\n'
            f'        <h3>{T("Aulas abertas dos mundos " + faixa(JOGAVEIS)[0], "Open lessons from worlds " + faixa(JOGAVEIS)[1])}</h3>\n'
            f'        <p>{T("Cada aula explica a ideia com exemplos e leva direto para a missão jogável.", "Each lesson explains the idea with examples and takes you straight to the playable mission.")}</p>\n'
            '        <ul>\n' + "\n".join(itens) + '\n        </ul>\n      </div>')


def mundo_html(no, nome, cont, missao, mvp):
    selo = T("No ar", "Live", "span", "mvp") if mvp else ""
    return f'''          <li class="mundo revela"{' data-mvp' if mvp else ''}>
            <div class="mundo-topo"><svg class="glifo" aria-hidden="true"><use href="img/glifos.svg#g{no}"/></svg><span class="mundo-no">{no}</span>{selo}</div>
            <h4 lang="en">{e(nome)}</h4>
            {P(cont, "p", "comp")}
            <p class="dominio">{T("Missão de domínio", "Mastery mission", "span", "dom-rot")}{P(missao, "span", "dom-txt")}</p>
          </li>'''


def ato_html(k, ato):
    mundos = "\n".join(mundo_html(no, nome, cont, m, no in JOGAVEIS) for no, nome, cont, m in ato["mundos"])
    mitos = ""
    if ato.get("mitos"):
        itens = "".join(f"<li>{P(m)}</li>" for m in ato["mitos"])
        mitos = f'''<div class="mitos">{T("Equívocos que o ato desmonta", "Misconceptions this act takes apart", "p", "mini-tit")}<ul>{itens}</ul></div>'''
    else:
        mitos = f'''<div class="mitos">{T("Extensões opcionais", "Optional extensions", "p", "mini-tit")}{P(ato["extensoes"], "p")}</div>'''
    return f'''      <article class="ato" id="ato-{k + 1}" aria-labelledby="ato-{k + 1}-tit">
        <header class="ato-cab revela">
          {P(ato["no"], "span", "ato-no")}
          <h3 id="ato-{k + 1}-tit" lang="en">{ato["nome"]}</h3>
          {P(ato["sub"], "p", "ato-sub")}
          {P(ato["meta"], "p", "ato-meta")}
        </header>
        <ol class="mundos">
{mundos}
        </ol>
        <div class="ato-pe revela">
          <div class="checkpoint">{T("Checkpoint do ato", "Act checkpoint", "p", "mini-tit")}{P(ato["checkpoint"], "p")}</div>
          {mitos}
        </div>
      </article>'''


def pagina():
    atos = "\n".join(ato_html(k, a) for k, a in enumerate(ATOS))
    aulas = aulas_html()
    ciclo = "\n".join(f'''        <li class="etapa revela"><span class="etapa-no">{k + 1}</span>{P(n, "h3")}{P(a, "p", "acao")}<p class="retorno">{T("Retorno", "Feedback", "span", "ret-rot")}{P(r, "span", "ret-txt")}</p></li>'''
                      for k, (n, a, r) in enumerate(CICLO))
    missoes = "\n".join(f'''        <article class="missao revela">
          <p class="missao-topo"><span class="missao-letra">{l}</span>{T(f"Mundo {m}", f"World {m}", "span", "missao-mundo")}</p>
          {P(t, "h3")}
          {P(d, "p")}
          <p class="criterio">{T("Critério", "Criterion", "span", "crit-rot")}{P(c, "span", "crit-txt")}</p>
        </article>''' for l, m, t, d, c in MISSOES)
    pers = "\n".join(f'''        <li class="pers revela pers-{s}">
          <svg class="emblema" aria-hidden="true"><use href="img/glifos.svg#e-{s}"/></svg>
          <h3>{n}</h3>
          {P(papel, "p", "papel")}
          {P(d, "p")}
        </li>''' for s, n, papel, d in PERSONAGENS)
    rub = "\n".join(f'''            <li><div class="rub-cab">{P(n, "span", "rub-nome")}<span class="rub-peso">{w}%</span></div><div class="rub-barra" aria-hidden="true"><span class="w{w}"></span></div>{P(d, "p", "rub-desc")}</li>'''
                    for w, n, d in RUBRICA)
    front = "\n".join(f'''          <li><a href="/{s}/">{n}</a>{P(d, "span")}</li>''' for s, n, d in FRONTEIRAS)
    entregas = "\n".join(f'''        <li class="entrega revela"><span class="entrega-no">{k + 1:02d}</span>{P(n, "h3")}{P(d, "p")}</li>''' for k, (n, d) in enumerate(ENTREGAS))
    local = "\n".join(f'''            <tr><th scope="row">{P(t)}</th><td>{P(br)}</td><td>{P(us)}</td></tr>''' for t, br, us in LOCALIZACAO)
    refs = "\n".join(f'          <li><a href="{u}" rel="noopener">{e(n)}</a></li>' for u, n in REFERENCIAS)
    if len(JOGAVEIS) == 20:
        AVISO_PT, AVISO_EN = "Os 20 mundos já estão no ar, do primeiro modelo ao projeto final diante do comitê.", "All 20 worlds are live, from the first model to the final project before the committee."
    else:
        fp, fe = faixa(JOGAVEIS)
        AVISO_PT = f"Os mundos {fp} já estão no ar; os outros chegam nos próximos lotes."
        AVISO_EN = f"Worlds {fe} are already live; the rest arrive in the next batches."

    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; connect-src 'self' https://*.goatcounter.com; manifest-src 'self'; base-uri 'none'; form-action 'none'; object-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{TITULO}</title>
<meta name="description" content="{e(DESC)}">
<meta name="theme-color" content="#1F4D3F">
<meta name="color-scheme" content="light">
<link rel="canonical" href="{URL}">
<link rel="alternate" hreflang="pt-BR" href="{URL}">
<link rel="icon" href="img/icone.svg" type="image/svg+xml">
<link rel="icon" href="img/favicon-48.png" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:title" content="Fox.fin · Model. Forecast. Decide.">
<meta property="og:description" content="Curso de modelagem financeira grátis, do zero e jogando: 20 mundos, da planilha ao comitê de investimento. Open source e bilíngue.">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{JOGO}img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(OG_ALT)}">
<meta property="og:locale" content="pt_BR">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="fontes/source-serif-4-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fontes/atkinson-hyperlegible-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/fox.css?v=1">
<script type="application/ld+json">
{json_ld()}
</script>
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
<body>
<a class="pular" href="#principal" data-pt="Pular para o conteúdo" data-en="Skip to content">Pular para o conteúdo</a>

<header class="topo" id="topo">
  <div class="topo-in">
    <a class="voltar-cf" href="/code-fauna/"><span aria-hidden="true">&lt;</span> Code Fauna<span class="so-leitor" data-pt=" (voltar ao ecossistema)" data-en=" (back to the ecosystem)"> (voltar ao ecossistema)</span></a>
    <a class="marca-topo" href="#inicio" aria-label="Fox.fin"><img src="img/icone.svg" alt="" width="34" height="34"><span>Fox<em>.fin</em></span></a>
    <nav class="menu" aria-label="Seções" data-pt-aria-label="Seções" data-en-aria-label="Sections">
      <a href="jogar/" data-pt="Jogar" data-en="Play">Jogar</a>
      <a href="#entregas" data-pt="O que você entrega" data-en="What you deliver">O que você entrega</a>
      <a href="#ementa" data-pt="Ementa" data-en="Syllabus">Ementa</a>
      <a href="#ciclo" data-pt="Como funciona" data-en="How it works">Como funciona</a>
      <a href="#personagens" data-pt="Personagens" data-en="Characters">Personagens</a>
      <a href="#projeto" data-pt="Projeto final" data-en="Final project">Projeto final</a>
    </nav>
    <div class="acoes-topo">
      <button type="button" class="b-topo" id="b-movimento" aria-pressed="false"><span class="ico-mov" aria-hidden="true"></span><span class="so-leitor" id="movimento-rotulo">Pausar animações</span></button>
      <button type="button" class="b-topo b-idioma" id="b-idioma" lang="en" aria-label="EN: Switch to English">EN</button>
    </div>
  </div>
</header>

<main id="principal">
  <section class="heroi" id="inicio" aria-labelledby="titulo">
    <svg class="topografia" viewBox="0 0 1400 760" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{topografia()}</svg>
    <div class="heroi-in">
      <div class="heroi-texto">
        <p class="sobretitulo"><span>Code Fauna</span><span>Nº 27</span><span>Studio</span><span data-pt="Finanças" data-en="Finance">Finanças</span></p>
        <h1 id="titulo"><span class="marca">Fox<em>.fin</em></span> <span class="h1-busca" data-pt="Curso de modelagem financeira e Excel grátis" data-en="A free financial modelling and Excel course">Curso de modelagem financeira e Excel grátis</span></h1>
        <p class="lema" lang="en">Model. Forecast. Decide.</p>
        <p class="lead" data-pt="No Instituto Meridian, cada caso começa com uma decisão e termina numa recomendação que você precisa defender. Ao lado da raposa Fox, você aprende modelagem financeira do zero: montar planilhas que se explicam, trazer dinheiro do futuro para hoje, ligar as três demonstrações, avaliar projetos e testar o risco. Sem decorar fórmulas soltas e sem recomendação de investimento." data-en="At the Meridian Institute, every case starts with a decision and ends with a recommendation you have to defend. Alongside Fox the fox, you learn financial modelling from zero: build spreadsheets that explain themselves, bring future money back to today, link the three statements, value projects and test the risk. No memorizing loose formulas and no investment advice.">No Instituto Meridian, cada caso começa com uma decisão e termina numa recomendação que você precisa defender. Ao lado da raposa Fox, você aprende modelagem financeira do zero: montar planilhas que se explicam, trazer dinheiro do futuro para hoje, ligar as três demonstrações, avaliar projetos e testar o risco. Sem decorar fórmulas soltas e sem recomendação de investimento.</p>
        <div class="heroi-acoes">
          <a class="cta" href="jogar/"><span data-pt="Jogar os mundos 01 a 04" data-en="Play worlds 01 to 04">Jogar os mundos 01 a 04</span> <span aria-hidden="true">→</span></a>
          <a class="cta fantasma" href="#ementa"><span data-pt="Ver a ementa" data-en="See the syllabus">Ver a ementa</span> <span aria-hidden="true">↓</span></a>
        </div>
        <p class="selo"><span class="ponto" aria-hidden="true"></span><span data-pt="Mundos 01 a 04 jogáveis · gratuito, open source, em português e inglês" data-en="Worlds 01 to 04 playable · free, open source, in Portuguese and English">Mundos 01 a 04 jogáveis · gratuito, open source, em português e inglês</span></p>
      </div>
      <figure class="heroi-arte">
        {prancha()}
      </figure>
    </div>
  </section>

  <section class="faixa-numeros" aria-label="O jogo em números" data-pt-aria-label="O jogo em números" data-en-aria-label="The game in numbers">
    <ul>
      <li class="revela"><strong>20</strong><span data-pt="mundos" data-en="worlds">mundos</span></li>
      <li class="revela"><strong>4</strong><span data-pt="atos" data-en="acts">atos</span></li>
      <li class="revela"><strong>6</strong><span data-pt="etapas por caso" data-en="steps per case">etapas por caso</span></li>
      <li class="revela"><strong>60</strong><span data-pt="meses no modelo final" data-en="months in the final model">meses no modelo final</span></li>
      <li class="revela"><strong>R$ 0</strong><span data-pt="para sempre" data-en="forever">para sempre</span></li>
    </ul>
  </section>

  <section class="entregas" id="entregas" aria-labelledby="entregas-tit">
    <div class="wrap">
      <div class="secao-cab">
        <p class="rotulo" data-pt="O que você entrega" data-en="What you deliver">O que você entrega</p>
        <h2 id="entregas-tit" data-pt="Um modelo de 60 meses que um comitê consegue auditar" data-en="A 60-month model a committee can audit">Um modelo de 60 meses que um comitê consegue auditar</h2>
        <p data-pt="Cada mundo constrói uma peça do projeto final, a expansão do Meridian: premissas datadas, operação, demonstrações integradas, financiamento, avaliação, risco e o memorando de recomendação." data-en="Each world builds one piece of the final project, the Meridian expansion: dated assumptions, operations, integrated statements, funding, valuation, risk and the recommendation memo.">Cada mundo constrói uma peça do projeto final, a expansão do Meridian: premissas datadas, operação, demonstrações integradas, financiamento, avaliação, risco e o memorando de recomendação.</p>
      </div>
      <ol class="lista-entregas">
{entregas}
      </ol>
    </div>
  </section>

  <section class="localizacao" id="localizacao" aria-labelledby="local-tit">
    <div class="wrap">
      <div class="secao-cab">
        <p class="rotulo" data-pt="Brasil e EUA" data-en="Brazil and the US">Brasil e EUA</p>
        <h2 id="local-tit" data-pt="Idioma é uma coisa, jurisdição é outra" data-en="Language is one thing, jurisdiction is another">Idioma é uma coisa, jurisdição é outra</h2>
        <p data-pt="Você pode estudar em português um caso americano, ou em inglês um caso brasileiro. Cada caso declara moeda, padrão contábil, regime tributário e data-base. Taxas são exemplos datados, nunca valores eternos." data-en="You can study a US case in Portuguese or a Brazilian case in English. Each case states its currency, accounting standard, tax regime and base date. Rates are dated examples, never eternal values.">Você pode estudar em português um caso americano, ou em inglês um caso brasileiro. Cada caso declara moeda, padrão contábil, regime tributário e data-base. Taxas são exemplos datados, nunca valores eternos.</p>
      </div>
      <div class="tabela-rola" tabindex="0" role="region" aria-label="Tabela: caso brasileiro e caso americano" data-pt-aria-label="Tabela: caso brasileiro e caso americano" data-en-aria-label="Table: Brazilian case and US case">
        <table class="tabela-local">
          <caption class="so-leitor" data-pt="Diferenças entre casos brasileiros e americanos" data-en="Differences between Brazilian and US cases">Diferenças entre casos brasileiros e americanos</caption>
          <thead><tr><th scope="col" data-pt="Tema" data-en="Topic">Tema</th><th scope="col" data-pt="Caso brasileiro" data-en="Brazilian case">Caso brasileiro</th><th scope="col" data-pt="Caso americano / internacional" data-en="US / international case">Caso americano / internacional</th></tr></thead>
          <tbody>
{local}
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="ementa" id="ementa" aria-labelledby="ementa-tit">
    <div class="wrap">
      <div class="secao-cab">
        <p class="rotulo" data-pt="Ementa" data-en="Syllabus">Ementa</p>
        <h2 id="ementa-tit" data-pt="Vinte mundos em quatro atos" data-en="Twenty worlds in four acts">Vinte mundos em quatro atos</h2>
        <p data-pt="Da primeira planilha ao comitê de investimento. Cada mundo termina com um caso novo de transferência, e a revisão espaçada traz os conceitos de volta sem punir ausências. {AVISO_PT}" data-en="From the first spreadsheet to the investment committee. Each world ends with a new transfer case, and spaced review brings concepts back without punishing absences. {AVISO_EN}">Da primeira planilha ao comitê de investimento. Cada mundo termina com um caso novo de transferência, e a revisão espaçada traz os conceitos de volta sem punir ausências. {AVISO_PT}</p>
      </div>
{atos}
{aulas}
    </div>
  </section>

  <section class="ciclo" id="ciclo" aria-labelledby="ciclo-tit">
    <div class="wrap">
      <div class="secao-cab">
        <p class="rotulo" data-pt="Como funciona" data-en="How it works">Como funciona</p>
        <h2 id="ciclo-tit" data-pt="Um caso em seis etapas" data-en="A case in six steps">Um caso em seis etapas</h2>
        <p data-pt="Antes de receber uma fórmula, você entende a decisão e prevê o resultado. XP registra prática, mas não substitui domínio, e dá para repetir qualquer missão sem perder progresso." data-en="Before you get a formula, you understand the decision and predict the result. XP records practice but does not replace mastery, and you can repeat any mission without losing progress.">Antes de receber uma fórmula, você entende a decisão e prevê o resultado. XP registra prática, mas não substitui domínio, e dá para repetir qualquer missão sem perder progresso.</p>
      </div>
      <ol class="etapas">
{ciclo}
      </ol>
      <div class="secao-cab sub">
        <h2 class="h2-menor" data-pt="Missão de exemplo" data-en="Sample mission">Missão de exemplo</h2>
        <p class="nota-sim" data-pt="Todos os números são cenários didáticos fictícios, não recomendação de investimento." data-en="All numbers are fictional teaching scenarios, not investment advice.">Todos os números são cenários didáticos fictícios, não recomendação de investimento.</p>
      </div>
      <div class="missoes">
{missoes}
      </div>
    </div>
  </section>

  <section class="personagens" id="personagens" aria-labelledby="pers-tit">
    <div class="wrap">
      <div class="secao-cab">
        <p class="rotulo" data-pt="Personagens" data-en="Characters">Personagens</p>
        <h2 id="pers-tit" data-pt="Sem vilão. Só premissas frágeis e pressa." data-en="No villain. Just fragile assumptions and haste.">Sem vilão. Só premissas frágeis e pressa.</h2>
        <p data-pt="Os obstáculos do instituto são premissas sem fonte, fórmulas escondidas, unidades misturadas e conclusões apressadas. Errar é chance de revisar, e uma recomendação condicional bem fundamentada é uma vitória legítima." data-en="The institute's obstacles are unsourced assumptions, hidden formulas, mixed units and hasty conclusions. A mistake is a chance to revise, and a well-founded conditional recommendation is a legitimate win.">Os obstáculos do instituto são premissas sem fonte, fórmulas escondidas, unidades misturadas e conclusões apressadas. Errar é chance de revisar, e uma recomendação condicional bem fundamentada é uma vitória legítima.</p>
      </div>
      <ul class="lista-pers">
{pers}
      </ul>
    </div>
  </section>

  <section class="projeto" id="projeto" aria-labelledby="projeto-tit">
    <div class="wrap projeto-in">
      <div>
        <p class="rotulo" data-pt="Projeto final" data-en="Final project">Projeto final</p>
        <h2 id="projeto-tit" data-pt="Meridian Expansion" data-en="Meridian Expansion">Meridian Expansion</h2>
        <p data-pt="A Meridian decide se expande um centro de experiências para uma segunda cidade, comparando Brasil e EUA. Você monta um modelo mensal de 60 meses com premissas, operação, as três demonstrações, financiamento, avaliação e cenários, e escreve um memorando ao comitê com recomendação condicional." data-en="Meridian is deciding whether to expand an experience centre to a second city, comparing Brazil and the US. You build a 60-month monthly model with assumptions, operations, the three statements, funding, valuation and scenarios, and write a memo to the committee with a conditional recommendation.">A Meridian decide se expande um centro de experiências para uma segunda cidade, comparando Brasil e EUA. Você monta um modelo mensal de 60 meses com premissas, operação, as três demonstrações, financiamento, avaliação e cenários, e escreve um memorando ao comitê com recomendação condicional.</p>
        <p class="conclusao" data-pt="Para concluir: pelo menos 80% de domínio na rubrica e nenhum erro crítico, como balanço que não fecha, moeda e taxa incompatíveis ou fórmula escondida num número fixo. Dá para revisar e reenviar. O certificado registra a conclusão do jogo, não uma certificação profissional." data-en="To finish: at least 80% mastery on the rubric and no critical errors, such as a balance sheet that doesn't balance, mismatched currency and rate, or a formula hidden behind a hard-coded number. You can revise and resubmit. The certificate records completion of the game, not a professional certification.">Para concluir: pelo menos 80% de domínio na rubrica e nenhum erro crítico, como balanço que não fecha, moeda e taxa incompatíveis ou fórmula escondida num número fixo. Dá para revisar e reenviar. O certificado registra a conclusão do jogo, não uma certificação profissional.</p>
      </div>
      <figure class="rubrica">
        <figcaption data-pt="Rubrica (peso de cada dimensão, total 100%)" data-en="Rubric (weight of each dimension, 100% total)">Rubrica (peso de cada dimensão, total 100%)</figcaption>
        <ul>
{rub}
        </ul>
      </figure>
    </div>
  </section>

  <section class="publico" aria-labelledby="publico-tit">
    <div class="wrap publico-in">
      <div>
        <p class="rotulo" data-pt="Para quem é" data-en="Who it is for">Para quem é</p>
        <h2 id="publico-tit" data-pt="Só precisa de porcentagem e vontade" data-en="All you need is percentages and curiosity">Só precisa de porcentagem e vontade</h2>
        <p data-pt="Para quem quer aprender Excel financeiro, estudantes de administração, economia e contabilidade, empreendedores e profissionais que precisam ler e montar modelos. O jogo revisa porcentagem e potências quando precisa. A planilha do jogo funciona no navegador, sem instalar nada." data-en="For anyone who wants to learn financial Excel, business, economics and accounting students, entrepreneurs and professionals who need to read and build models. The game reviews percentages and powers when needed. The game's spreadsheet runs in the browser, nothing to install.">Para quem quer aprender Excel financeiro, estudantes de administração, economia e contabilidade, empreendedores e profissionais que precisam ler e montar modelos. O jogo revisa porcentagem e potências quando precisa. A planilha do jogo funciona no navegador, sem instalar nada.</p>
        <p data-pt="Acessível por princípio: navegação por teclado, alternativas em tabela para todo gráfico, cor nunca como único sinal, células com nome e fórmula lidos pelo leitor de tela, animações que podem ser pausadas e nenhum cronômetro obrigatório." data-en="Accessible by principle: keyboard navigation, table alternatives for every chart, color never the only signal, cells with name and formula read by screen readers, animations that can be paused and no mandatory timers.">Acessível por princípio: navegação por teclado, alternativas em tabela para todo gráfico, cor nunca como único sinal, células com nome e fórmula lidos pelo leitor de tela, animações que podem ser pausadas e nenhum cronômetro obrigatório.</p>
      </div>
      <div>
        <h3 data-pt="Como ele conversa com os outros jogos" data-en="How it fits with the other games">Como ele conversa com os outros jogos</h3>
        <ul class="fronteiras">
{front}
        </ul>
        <p class="nota" data-pt="Faz parte do Code Fauna Studio, a coleção de jogos para profissões ao redor da tecnologia, e não é pré-requisito de nenhum outro jogo." data-en="Part of Code Fauna Studio, the collection of games for professions around technology, and not a prerequisite for any other game.">Faz parte do Code Fauna Studio, a coleção de jogos para profissões ao redor da tecnologia, e não é pré-requisito de nenhum outro jogo.</p>
      </div>
    </div>
  </section>
</main>

<footer class="rodape">
  <div class="wrap rodape-in">
    <div>
      <p class="marca-rodape"><img src="img/icone.svg" alt="" width="40" height="40"><span>Fox<em>.fin</em></span></p>
      <p data-pt="Um jogo da Code Fauna, coleção gratuita e open source de jogos para aprender tecnologia. Projeto de Yury Cavalcante." data-en="A Code Fauna game, a free and open source collection of games to learn tech. A project by Yury Cavalcante.">Um jogo da Code Fauna, coleção gratuita e open source de jogos para aprender tecnologia. Projeto de Yury Cavalcante.</p>
      <p class="links-rodape"><a href="/code-fauna/" data-pt="Todos os jogos" data-en="All games">Todos os jogos</a> <a href="https://github.com/YUCAVALCANTE/fox-fin">GitHub</a> <a href="/code-fauna/privacidade/" data-pt="Privacidade" data-en="Privacy">Privacidade</a> <a href="/code-fauna/termos/" data-pt="Termos de uso" data-en="Terms of use">Termos de uso</a></p>
    </div>
    <div>
      <p class="mini-tit" data-pt="Referências do currículo" data-en="Curriculum references">Referências do currículo</p>
      <ul class="refs">
{refs}
      </ul>
    </div>
    <div>
      <p class="mini-tit" data-pt="Licenças" data-en="Licenses">Licenças</p>
      <p data-pt="Código sob AGPL-3.0. Textos e arte sob CC BY-NC-SA 4.0: use em aulas e projetos sem fins lucrativos, citando a fonte, mas não venda. Fontes sob SIL OFL." data-en="Code under AGPL-3.0. Text and art under CC BY-NC-SA 4.0: use it in classes and non-profit projects with credit, but do not sell it. Fonts under SIL OFL.">Código sob AGPL-3.0. Textos e arte sob CC BY-NC-SA 4.0: use em aulas e projetos sem fins lucrativos, citando a fonte, mas não venda. Fontes sob SIL OFL.</p>
      <p class="lema-rodape" lang="en">Different worlds. Different languages. One journey.</p>
    </div>
  </div>
</footer>

<script src="js/fox.js"></script>
</body>
</html>
'''


def na_pasta_ementa(html_):
    """A página fica em ementa/: caminhos relativos sobem um nível; "jogar/" vira a raiz (o jogo)."""
    html_ = re.sub(r'(href|src)="(img/|js/|css/|fontes/|aulas/|manifest\.webmanifest)', r'\1="../\2', html_)
    return html_.replace('href="jogar/"', 'href="../"')


def main():
    saida = na_pasta_ementa(pagina())
    alvo = os.path.join(RAIZ, "ementa", "index.html")
    os.makedirs(os.path.dirname(alvo), exist_ok=True)
    if "--conferir" in sys.argv:
        atual = open(alvo, encoding="utf-8").read() if os.path.exists(alvo) else ""
        if atual != saida:
            print("ementa/index.html está desatualizado: rode python3 ferramentas/gerar_pagina.py")
            sys.exit(1)
        print("ementa/index.html em dia")
        return
    with open(alvo, "w", encoding="utf-8") as f:
        f.write(saida)
    print("ementa/index.html gerado")


if __name__ == "__main__":
    main()
