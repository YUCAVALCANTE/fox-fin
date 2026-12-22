"""Fox.fin · ajudantes comuns às listas de missões (gerar_missoes.py e mundos_*.py)."""


def P(pt, en):
    return {"pt": pt, "en": en}


def op(pt, en, ok=False, fb_pt="", fb_en=""):
    o = {"texto": P(pt, en), "ok": ok}
    if fb_pt:
        o["fb"] = P(fb_pt, fb_en)
    return o


def termo(t_pt, t_en, d_pt, d_en, dia_pt="", dia_en="", res_pt="", res_en=""):
    tm = {"termo": P(t_pt, t_en), "def": P(d_pt, d_en)}
    if dia_pt:
        tm["dia"] = P(dia_pt, dia_en)
    if res_pt:
        tm["reserva"] = P(res_pt, res_en)  # chave antiga: "no Instituto Meridian"
    return tm


def cel(ref, pt, en, valor=None, formula=None, fmt="moeda", entrada=None, check=False, un=None):
    c = {"ref": ref, "rotulo": P(pt, en), "fmt": fmt}
    if formula:
        c["formula"] = formula
    else:
        c["valor"] = valor
        c["entrada"] = True if entrada is None else entrada
    if check:
        c["check"] = True
    if un:
        c["unidade"] = P(*un)
    return c


def num(valor, tol, erros=(), casas=2, unidade=None, pergunta=None):
    r = {"tipo": "numero", "valor": round(valor, 6), "tol": tol, "casas": casas,
         "erros": [{"valor": round(v, 6), "tol": t, "fb": P(a, b)} for v, t, a, b in erros]}
    if unidade:
        r["unidade"] = P(*unidade)
    if pergunta:
        r["pergunta"] = P(*pergunta)
    return r


def vpl(taxa, fluxos):
    return sum(c / (1 + taxa) ** t for t, c in enumerate(fluxos))


def tir(fluxos):
    lo, hi = -0.99, 10.0
    for _ in range(300):
        m = (lo + hi) / 2
        if vpl(m, fluxos) > 0:
            lo = m
        else:
            hi = m
    return lo


ENTR = {"id": "e", "texto": P("Entrada (premissa)", "Input (assumption)")}
CALC = {"id": "c", "texto": P("Cálculo (fórmula)", "Calculation (formula)")}
SAID = {"id": "s", "texto": P("Saída (responde à pergunta)", "Output (answers the question)")}


def cats(*pares):
    """Categorias de uma bancada classificar: cats(('id', 'pt', 'en'), ...)."""
    return [{"id": i, "texto": P(a, b)} for i, a, b in pares]
