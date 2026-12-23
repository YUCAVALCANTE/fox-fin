# Fox.fin: as 20 salas do Instituto Meridian em miniatura. Cada sala mostra o assunto do mundo dela.
# Caixa aberta na frente: x de -2 a 2, y de 0 (frente) a 2.5 (fundo), z de 0 a 2.7. Sem palavras escritas: o jogo é bilíngue.
from maquete import *
from maquete import _mats

L, P, A = 4, 2.5, 2.7
pi = math.pi
M = lambda: mat('madeira', **MAD)
M2 = lambda: mat('madeira2', **MAD)
N = lambda: mat('nogueira', **MAD)
O = lambda: mat('latao', **LATAO)
F = lambda c: mat(c, **FELTRO)


def caixa_sala(parede, piso='madeira2', lambri=None, listras=None):
    caixa(0, P + .05, 0, L + .4, .1, A, mat(parede, .9), 0); caixa(-L / 2 - .05, P / 2, 0, .1, P, A, mat(parede, .9), 0); caixa(L / 2 + .05, P / 2, 0, .1, P, A, mat(parede, .9), 0)
    caixa(0, P / 2, A, L + .2, P + .2, .1, mat('marfim', .9), 0)
    caixa(0, P / 2, -.2, L + .2, P + .3, .1, mat('nogueira', .9), 0)  # contrapiso: sem ele a luz vaza entre as tábuas
    if piso == 'xadrez':
        for i in range(10):
            for j in range(7): caixa(-1.8 + i * .4, .2 + j * .4, -.06, .4, .4, .06, mat('marfim' if (i + j) % 2 else 'grafite', .25), .004)
    else:
        for i in range(12): caixa(-L / 2 + L / 24 + i * L / 12, P / 2, -.06, L / 12 - .008, P + .1, .06, mat(piso, .4, veio=1), .004)
    if listras:
        for i in range(17): caixa(-2 + i * .25, P - .003, 0, .1, .01, A, mat(listras, .9), 0)
    if lambri:
        caixa(0, P - .015, 0, L, .03, .85, mat(lambri, .5), 0); caixa(0, P - .03, .85, L, .06, .05, mat(lambri, .5))
        for i in range(8): caixa(-1.75 + i * .5, P - .04, .16, .38, .02, .54, mat(lambri, .5), .01)
        for s in (-1, 1): caixa(s * (L / 2 - .015), P / 2, 0, .03, P, .85, mat(lambri, .5), 0); caixa(s * (L / 2 - .03), P / 2, .85, .06, P, .05, mat(lambri, .5))
    caixa(0, P - .03, 0, L, .06, .12, mat('marfim', .6)); caixa(0, P - .04, A - .1, L, .08, .1, mat('marfim', .6))


def pendente(x, y, z, cor='verde', forca=26):
    fio([(x, y, A), (x, y, z + .2)], .008, mat('grafite')); cil(x, y, z, .24, .17, mat(cor, .35), .06); bola(x, y, z + .02, .06, mat('#FFE2A0', brilho=9)); ponto(x, y, z - .06, forca)


def mesa(x, y, w, d, h=.72, m=None, gaveta=True):
    m = m or M(); caixa(x, y, h - .06, w, d, .06, m, .015)
    if gaveta:
        for s in (-1, 1):
            caixa(x + s * (w / 2 - .2), y, 0, .34, d - .1, h - .06, m)
            for k in range(3): caixa(x + s * (w / 2 - .2), y - d / 2 + .045, .07 + k * .2, .28, .02, .17, m); bola(x + s * (w / 2 - .2), y - d / 2 + .02, .16 + k * .2, .018, O())
    else:
        for s in (-1, 1):
            for q in (-1, 1): cil(x + s * (w / 2 - .06), y + q * (d / 2 - .06), 0, .025, h - .05, m, .035)


def cadeira(x, y, cor='cobre', gira=0):
    def f():
        for s in (-1, 1):
            for q in (-1, 1): cil(s * .15, q * .15, 0, .018, .4, N(), .024)
        caixa(0, 0, .4, .4, .4, .08, F(cor), .03); caixa(0, .18, .46, .38, .06, .46, F(cor), .03)
    grupo(f, x, y, 0, 1, gira)


def livros(x0, x1, y, z, seed=0, h=.26, d=.2):
    r = random.Random(seed); x = x0
    while x < x1 - .05:
        w = .03 + r.random() * .035; hh = h * (.72 + r.random() * .28); caixa(x + w / 2, y, z, w, d, hh, mat(r.choice(['verde', 'azul', 'cobre', 'creme', 'cobre2', 'verde2', 'latao', 'grafite']), .6), .005); x += w + .003


def estante(x, y, w, h, n=4, seed=1, m=None, cheio=True):
    m = m or M(); d = .32
    for s in (-1, 1): caixa(x + s * (w / 2 - .02), y, 0, .04, d, h, m)
    caixa(x, y + d / 2 - .01, 0, w, .02, h, m, 0)
    for k in range(n + 1): caixa(x, y, k * (h - .04) / n, w, d, .04, m)
    if cheio:
        for k in range(n): livros(x - w / 2 + .05, x + w / 2 - (.06 if k % 2 else .25), y - .02, k * (h - .04) / n + .04, seed * 10 + k, (h - .04) / n - .08)


def quadro(x, z, w, h, cor='marfim', mold=None, y=P):
    caixa(x, y - .03, z, w + .1, .05, h + .1, mold or O(), .012); caixa(x, y - .06, z + .05, w, .02, h, mat(cor, .8), 0)


def tapete(x, y, w, d, c1='cobre2', c2='creme'):
    caixa(x, y, 0, w, d, .015, F(c1), .006); caixa(x, y, .012, w - .16, d - .16, .008, F(c2), 0); caixa(x, y, .018, w - .22, d - .22, .006, F(c1), 0)


def moedas(x, y, z, n, r=.07, cor=None):
    rr = random.Random(n + int(x * 100))
    for k in range(n): cil(x + rr.uniform(-.006, .006), y + rr.uniform(-.006, .006), z + k * .026, r, .024, cor or O(), bisel=.004)


def planta(x, y, e=1, cor='verde2'):
    def f():
        cil(0, 0, 0, .12, .24, mat('cobre', .7), .16); cil(0, 0, .22, .15, .02, mat('preto', 1))
        r = random.Random(5)
        for k in range(11):
            a = k * 2.4; h = .35 + r.random() * .4; pts = [(0, 0, .22, .012), (math.cos(a) * .1, math.sin(a) * .1, .22 + h * .6, .03), (math.cos(a) * .27, math.sin(a) * .22, .22 + h, .006)]
            fundir_folha(pts, cor)
    grupo(f, x, y, 0, e)


def fundir_folha(pts, cor):
    p = curva(pts, 12)
    for a in p[2:]: pass
    v, f = [], []
    for i, (x, y, z, r) in enumerate(p):
        w = .055 * math.sin(pi * min(1, i / (len(p) - 1) + .04)) + .004; n = math.hypot(x, y) or 1; v += [(x - y / n * w, y + x / n * w, z), (x, y, z - w * .35), (x + y / n * w, y - x / n * w, z)]
        if i: b = len(v) - 6; f += [(b, b + 1, b + 4, b + 3), (b + 1, b + 2, b + 5, b + 4)]
    me = bpy.data.meshes.new('fl'); me.from_pydata(v, [], f); o = bpy.data.objects.new('fl', me); bpy.context.collection.objects.link(o); m = mat(cor, .5); o.data.materials.append(m)
    for q in me.polygons: q.use_smooth = True
    s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .006


def janela(x, z, w, h, ceu='#BFD8DC', arco=False, y=P):
    caixa(x, y - .02, z, w + .16, .05, h + .16, mat('marfim', .5)); caixa(x, y - .05, z + .08, w, .02, h, mat(ceu, .9, brilho=.55), 0)
    caixa(x, y - .07, z + .08, .035, .03, h, mat('marfim', .5)); caixa(x, y - .07, z + .08 + h / 2, w, .03, .035, mat('marfim', .5)); caixa(x, y - .09, z - .02, w + .26, .18, .05, mat('marfim', .5))


def luminaria(x, y, z, cor='verde', forca=5):
    cil(x, y, z, .09, .025, O()); fio([(x, y, z), (x, y, z + .26)], .012, O()); cil(x, y, z + .24, .15, .1, mat(cor, .3), .07); bola(x, y, z + .25, .035, mat('#FFE2A0', brilho=9)); ponto(x, y, z + .2, forca)


def lupa(x, y, z, r, rot=(pi / 2, 0, 0)):
    anel(x, y, z, r, r * .12, O(), rot); v = bpy.context.object
    def f(): pass
    return v


def papel(x, y, z, w=.24, d=.3, g=0, linhas=5, cor='branco'):
    def f():
        caixa(0, 0, 0, w, d, .006, mat(cor, .9), 0)
        for k in range(linhas): caixa(-.01, d / 2 - .05 - k * (d - .08) / linhas, .006, w * (.72 if k % 3 else .5), .008, .002, mat('azul', .9), 0)
    grupo(f, x, y, z, 1, g)


def engrenagem(x, y, z, r, n, m, esp=.07):
    pts = []
    for i in range(n * 4): a = i / (n * 4) * 2 * pi; q = r if i % 4 in (0, 1) else r * .82; pts.append((x + q * math.cos(a), z + q * math.sin(a)))
    chapa(pts, y, esp, m, .006); cil(x, y - .03, z - .02, r * .22, .04, mat('grafite', .4), rot=(pi / 2, 0, 0))


def relogio(x, z, r, h, m, y=P):
    cil(x, y - .05, z - .04, r * 1.14, .08, O(), rot=(pi / 2, 0, 0)); cil(x, y - .1, z - .02, r, .04, mat('branco', .5), rot=(pi / 2, 0, 0))
    for k in range(12): a = k * pi / 6; caixa(x + math.sin(a) * r * .82, y - .125, z + math.cos(a) * r * .82 - .012, .024, .01, .024, mat('grafite'), 0)
    for a, c, e in ((h / 12 * 2 * pi, .5, .016), (m / 60 * 2 * pi, .76, .011)): fio([(x, y - .13, z), (x + math.sin(a) * r * c, y - .13, z + math.cos(a) * r * c)], e, mat('grafite'))


def globo(x, y, z, r):
    terra = [(-.55, .5, .34), (-.38, .3, .2), (-.28, -.15, .24), (-.18, -.45, .2), (.2, .5, .2), (.38, .58, .3), (.22, .05, .28), (.32, -.3, .2), (.72, .35, .3), (.75, -.4, .16), (0, .86, .16)]
    fundir([(x, y, z, r)], lambda a, b, c: 'verde2' if any(math.hypot((a - x) / r - u, (c - z) / r - w) < q + .035 * math.sin(a / r * 19 + c / r * 13) for u, w, q in terra) else 'azul', voxel=r / 34, suave=2)
    anel(x, y, z, r * 1.13, r * .035, O(), (pi / 2, .4, 0)); cil(x, y, z - r * 1.42, r * .5, r * .1, N()); cil(x, y, z - r * 1.36, r * .07, r * .3, O())


# ---------- as salas ----------
def s01():  # a pergunta do modelo: painel de hipóteses ligadas por fio e uma lupa enorme
    caixa_sala('verde', lambri='nogueira'); quadro(-.55, 1.12, 1.9, 1.1, 'madeira2', N()); r = random.Random(3); pt = [(-1.3, 1.95), (-.75, 2.05), (-.1, 1.92), (.22, 1.45), (-.45, 1.5), (-1.2, 1.42)]
    for i, (x, z) in enumerate(pt): caixa(x, P - .08, z - .14, .27, .01, .22, mat(['branco', 'ouro', 'azul2', 'branco', 'rosa', 'branco'][i], .9), 0, (0, r.uniform(-.12, .12), 0)); bola(x, P - .1, z + .06, .026, mat('vermelho', .3))
    for a, b in ((0, 4), (1, 4), (2, 4), (3, 4), (5, 4), (2, 3)): fio([(pt[a][0], P - .11, pt[a][1] + .06), (pt[b][0], P - .11, pt[b][1] + .06)], .007, mat('vermelho', .7))
    tapete(0, 1.1, 2.6, 1.2); mesa(-.5, 1.3, 1.6, .7); papel(-.8, 1.2, .72, g=12); papel(-.42, 1.25, .72, g=-8); luminaria(.12, 1.42, .72)
    def lp(): anel(0, 0, 0, .46, .055, O(), (pi / 2, 0, 0)); cil(0, 0, -.03, .44, .02, mat('#DDEFF2', vidro=.95), rot=(pi / 2, 0, 0)); cil(0, 0, -1.02, .055, .55, N(), .04)
    g = grupo(lp, 1.12, 1.1, 1.04); g.rotation_euler = (-.12, .1, -.1); planta(1.62, 2.1, 1.15); pendente(-.5, 1.2, 2.2, 'cobre')


def s02():  # planilha: a parede é uma grade de células, com linha, coluna e total acesos
    caixa_sala('marfim', 'xadrez'); m = mat('verde', .5)
    for i in range(9):
        for j in range(6):
            x, z = -1.52 + i * .38, .52 + j * .33; caixa(x, P - .1, z, .36, .16, .31, mat('creme', .8), .008); caixa(x, P - .17, z + .03, .29, .06, .25, mat('cobre' if j == 1 else 'azul' if i == 6 else 'verde2' if (i * 5 + j * 3) % 7 == 0 else 'branco', .7), .01)
    caixa(-1.52 + 6 * .38, P - .24, .52 + .33 + .0, .4, .06, .32, mat('ouro', .4, brilho=.35), .012)
    mesa(-.35, 1.2, 1.9, .75, gaveta=False)
    def ab():
        for s in (-1, 1): caixa(s * .42, 0, 0, .05, .08, .62, N())
        for z in (0, .57): caixa(0, 0, z, .88, .08, .05, N())
        for k in range(4):
            fio([(-.4, 0, .14 + k * .12), (.4, 0, .14 + k * .12)], .008, O()); 
            for i in range(9): bola(-.34 + i * .062 + (.13 if i > 3 + k % 3 else 0), 0, .14 + k * .12, .035, mat(['cobre', 'verde', 'azul', 'ouro'][k], .3), (.8, 1, 1))
    grupo(ab, -.7, 1.3, .72, 1, 14); papel(.1, 1.15, .72, .34, .3, 6); cadeira(1.15, 1.05, 'verde', -35); pendente(-.35, 1.1, 2.15, 'verde')


def s03():  # valor do dinheiro no tempo: porta de cofre, ampulheta e pilhas que crescem
    caixa_sala('azul', 'xadrez', listras='#29547F'); y = P - .12; met = mat('#8C9AA0', .3, 1)
    cil(.75, y, 1.05, 1.02, .18, met, rot=(pi / 2, 0, 0), n=64); cil(.75, y - .12, 1.08, .86, .12, mat('#B7C1C4', .25, 1), rot=(pi / 2, 0, 0), n=64)
    for k in range(12): a = k * pi / 6; bola(.75 + .94 * math.cos(a), y - .1, 1.14 + .94 * math.sin(a), .045, O())
    anel(.75, y - .28, 1.14, .36, .035, O()); bola(.75, y - .26, 1.14, .1, O())
    for k in range(6): a = k * pi / 3 + .3; fio([(.75, y - .28, 1.14), (.75 + .5 * math.cos(a), y - .28, 1.14 + .5 * math.sin(a))], .024, O()); bola(.75 + .5 * math.cos(a), y - .28, 1.14 + .5 * math.sin(a), .045, O())
    def amp():
        for z in (0, 1.16): cil(0, 0, z, .36, .07, N())
        for k in range(3): a = k * 2.1 + .5; cil(.29 * math.cos(a), .29 * math.sin(a), .06, .022, 1.1, O())
        v = mat('#E4F1F2', vidro=.96)
        for z0, s in ((.62, 1), (.62, -1)): bola(0, 0, z0 + s * .27, .24, v, (1, 1, 1.12))
        bola(0, 0, .28, .2, F('ouro'), (1, 1, .75)); bola(0, 0, .82, .14, F('ouro'), (1, 1, .7)); fio([(0, 0, .8), (0, 0, .3)], .012, F('ouro'))
    grupo(amp, -1.2, 1.35, 0, 1.15)
    for i, n in enumerate((2, 4, 7, 12)): moedas(-.42 + i * .3, .75, 0, n, .11)
    pendente(-.3, 1.2, 2.25, 'cobre', 30)


def s04():  # economia: luneta na janela redonda, termômetro de preços e barômetro
    caixa_sala('#C9D6C6', lambri='verde'); cil(-.1, P - .04, 1.62, .78, .08, mat('marfim', .5), rot=(pi / 2, 0, 0), n=64); cil(-.1, P - .1, 1.64, .68, .04, mat('#F2C48A', brilho=.55), rot=(pi / 2, 0, 0), n=64)
    for x, w, h, c in ((-.55, .22, .5, 'verde'), (-.3, .2, .75, 'verde2'), (-.05, .2, .42, 'verde'), (.18, .2, .62, 'verde2'), (.4, .18, .36, 'verde')): caixa(x, P - .13, 1.13, w, .02, h, mat(c, .9), 0)
    caixa(-.1, P - .15, 1.0, 1.5, .1, .12, mat('marfim', .5)); caixa(-.1, P - .14, 1.1, .05, .04, 1.2, mat('marfim', .5))
    def lun():
        def tubo(): cil(0, 0, -.5, .13, .6, O()); cil(0, 0, .1, .1, .5, mat('cobre2', .4)); cil(0, 0, .58, .075, .34, O()); anel(0, 0, -.48, .13, .025, O(), (0, 0, 0))
        g = grupo(tubo, 0, 0, 1.05); g.rotation_euler = (2.2, 0, 0)
        for k in range(3): a = k * 2.1 + .5; fio([(0, 0, 1.0), (.42 * math.cos(a), .42 * math.sin(a), 0)], .028, N())
    grupo(lun, .1, 1.35, 0, 1.12, 18)
    globo(-1.4, 1.5, 1.0, .32); cil(-1.4, 1.5, 0, .22, .54, N(), .16)
    caixa(1.45, P - .06, .95, .34, .06, 1.35, N()); cil(1.45, P - .13, 1.15, .04, 1.02, mat('branco', .3)); cil(1.45, P - .16, 1.12, .03, .62, mat('vermelho', .3)); bola(1.45, P - .15, 1.12, .1, mat('vermelho', .25))
    for k in range(6): caixa(1.55, P - .1, 1.3 + k * .15, .06, .02, .012, O(), 0)
    tapete(.1, .9, 1.9, .9, 'azul', 'creme'); pendente(-1.1, 1.2, 2.2, 'verde')


def balanca(x, y, z, e=1):
    def f():
        cil(0, 0, 0, .3, .06, N()); cil(0, 0, .06, .035, 1.0, O()); bola(0, 0, 1.1, .06, O()); fio([(-.62, 0, 1.0), (0, 0, 1.06), (.62, 0, 1.0)], .024, O())
        for s in (-1, 1):
            for k in range(3): a = k * 2.1; fio([(s * .62, 0, 1.0), (s * .62 + .24 * math.cos(a), .24 * math.sin(a), .42)], .006, O())
            cil(s * .62, 0, .38, .16, .06, O(), .27)
        moedas(-.66, 0, .44, 6, .09); moedas(-.52, .08, .44, 3, .08); caixa(.6, 0, .44, .2, .16, .12, mat('verde', .6)); caixa(.62, 0, .56, .18, .15, .06, mat('cobre', .6))
    grupo(f, x, y, z, e)


def s05():  # contabilidade: balança em equilíbrio e livros-razão
    caixa_sala('cobre2', lambri='nogueira'); estante(-1.42, P - .2, 1.0, 2.35, 5, 5); estante(1.42, P - .2, 1.0, 2.35, 5, 6); mesa(0, 1.35, 1.7, .75); balanca(0, 1.4, .72, 1.18); tapete(0, .8, 2.5, 1.0, 'verde')
    def lv():
        for s in (-1, 1): caixa(s * .15, 0, 0, .29, .36, .03, mat('branco', .9), .01, (0, -s * .08, 0))
        for k in range(5): caixa(-.15, .11 - k * .05, .045, .2, .006, .002, mat('azul'), 0); caixa(.15, .11 - k * .05, .045, .2, .006, .002, mat('cobre'), 0)
    grupo(lv, 0, 1.1, .72, .9); pendente(0, 1.0, 2.35, 'verde', 30)


def s06():  # receita: balcão de loja com toldo, produtos e máquina registradora
    caixa_sala('creme', 'xadrez')
    for i in range(12): caixa(-1.65 + i * .3, 1.95, 1.93, .3, .75, .05, F('cobre' if i % 2 else 'branco'), .004, (.5, 0, 0)); cil(-1.65 + i * .3, 1.62, 1.72, .15, .02, F('cobre' if i % 2 else 'branco'), rot=(pi / 2 + .1, 0, 0))
    for z in (1.0, 1.42):
        caixa(0, P - .14, z, 3.4, .26, .04, M())
        for i in range(13): x = -1.5 + i * .25; (cil(x, P - .15, z + .04, .075, .2, mat(['verde2', 'azul', 'ouro', 'cobre'][i % 4], .3), bisel=.012), cil(x, P - .15, z + .24, .05, .05, N())) if (i + int(z * 2)) % 2 else caixa(x, P - .15, z + .04, .16, .14, .22, mat(['rosa', 'salvia', 'marfim'][i % 3], .7))
    caixa(0, 1.15, 0, 3.0, .6, .74, mat('verde', .5), .02); caixa(0, 1.12, .74, 3.12, .7, .06, M2(), .02)
    for i in range(6): caixa(-1.22 + i * .49, .84, .12, .4, .03, .5, mat('verde2', .5), .012)
    def reg():
        caixa(0, 0, 0, .5, .42, .16, N()); caixa(0, .06, .16, .46, .28, .2, mat('cobre2', .4), .03); caixa(0, .12, .36, .3, .1, .18, O(), .03); caixa(0, .06, .4, .24, .01, .1, mat('branco', brilho=.2), 0)
        for i in range(4):
            for j in range(3): cil(-.14 + i * .09, -.02 - j * .06, .3 - j * .05, .026, .06, mat('branco', .3))
        fio([(.25, .05, .2), (.36, .05, .36)], .016, O()); bola(.36, .05, .38, .035, mat('preto', .2))
    grupo(reg, -.75, 1.15, .8, 1.1, 10)
    for i, (h, c) in enumerate(((.12, 'azul2'), (.2, 'salvia'), (.3, 'ouro'), (.42, 'cobre'))): caixa(.3 + i * .22, 1.15, .8, .16, .16, h, mat(c, .6))
    pendente(-.8, .9, 2.3, 'verde', 20); pendente(.9, .9, 2.3, 'verde', 20)


def s07():  # custos: bancada, engrenagens e ferramentas no painel
    caixa_sala('#B9C4BE', 'madeira'); caixa(-.75, P - .04, 1.05, 2.2, .05, 1.25, M2())
    for i in range(12):
        for j in range(6): cil(-1.72 + i * .18, P - .075, 1.16 + j * .2, .012, .02, mat('nogueira'), rot=(pi / 2, 0, 0), n=10)
    y = P - .13; caixa(-1.55, y, 1.35, .06, .04, .6, N()); caixa(-1.55, y, 1.93, .26, .07, .1, mat('#77838A', .3, 1)); chapa([(-1.2, 1.4), (-1.12, 1.4), (-1.1, 1.95), (-1.28, 2.0)], y, .02, mat('#AEB9BD', .3, 1)); cil(-1.16, y, 1.16, .04, .26, mat('cobre', .4))
    anel(-.75, y, 1.9, .12, .03, mat('#77838A', .3, 1)); caixa(-.75, y, 1.25, .07, .04, .56, mat('#77838A', .3, 1)); chapa([(-.42, 1.3), (-.1, 1.3), (-.42, 2.0)], y, .02, M())
    engrenagem(.95, P - .22, 1.62, .55, 14, O()); engrenagem(1.6, P - .22, 1.12, .32, 9, mat('cobre', .35, 1)); engrenagem(.42, P - .22, .98, .3, 9, mat('#8C9AA0', .3, 1))
    mesa(-.4, 1.35, 2.3, .8, .78, M(), False); caixa(-.4, 1.35, .16, 2.1, .6, .05, M()); caixa(-1.1, 1.3, .21, .5, .4, .3, mat('verde2', .6)); caixa(.2, 1.3, .21, .6, .4, .22, mat('azul', .6))
    def pr(): caixa(0, 0, 0, .5, .4, .1, mat('verde', .4)); [caixa(s * .19, .05, .1, .07, .12, .55, mat('verde', .4)) for s in (-1, 1)]; caixa(0, .05, .62, .5, .16, .12, mat('verde', .4), .03); cil(0, .05, .3, .05, .34, mat('#AEB9BD', .2, 1)); caixa(0, .05, .26, .26, .2, .06, mat('#77838A', .3, 1)); anel(0, .05, .9, .2, .025, O(), (0, 0, 0)); cil(0, .05, .72, .025, .18, O())
    grupo(pr, -.95, 1.38, .78); moedas(-.3, 1.2, .78, 3); moedas(-.12, 1.2, .78, 5); moedas(.06, 1.2, .78, 2); caixa(.45, 1.35, .78, .22, .22, .22, M2()); pendente(-.4, 1.0, 2.2, 'cobre', 30)


def caixote(x, y, z, w, d, h, m=None, g=0):
    def f():
        m1 = m or M2(); caixa(0, 0, 0, w, d, h, m1)
        for k in (0, 1): caixa(0, -d / 2 - .008, k * (h - .06), w, .02, .06, M())
        for s in (-1, 1): caixa(s * (w / 2 - .03), -d / 2 - .008, 0, .06, .02, h, M())
    grupo(f, x, y, z, 1, g)


def s08():  # capital de giro: estoque cheio, carrinho e a roda que devolve o caixa
    caixa_sala('verde2', 'madeira2'); mt = mat('#3C4B49', .4, 1); r = random.Random(8)
    for s in (-1, 1):
        for q in (-.95, .95): caixa(s * 1.05 + q * .82, P - .3, 0, .05, .4, 2.3, mt)
        for z in (.05, .75, 1.45, 2.15):
            caixa(s * 1.05, P - .3, z, 1.65, .44, .05, mt)
            if z < 2: x = s * 1.05 - .72
            while z < 2 and x < s * 1.05 + .55: w = .22 + r.random() * .2; caixote(x + w / 2, P - .3, z + .05, w - .02, .34, .24 + r.random() * .3, mat(r.choice(['madeira2', 'creme', 'cobre', 'azul', 'rosa']), .8)); x += w
    def car(): caixa(0, .02, .06, .5, .32, .03, mat('cobre', .4)); [cil(s * .2, .16, .0, .09, .05, mat('preto', .5), rot=(0, pi / 2, 0)) for s in (-1, 1)]; [fio([(s * .2, .18, .08), (s * .2, .34, 1.15), (s * .2, .46, 1.22)], .02, mat('cobre', .4)) for s in (-1, 1)]; fio([(-.2, .3, .8), (.2, .3, .8)], .016, mat('cobre', .4)); caixote(0, .02, .09, .46, .3, .34); caixote(.02, .03, .43, .38, .28, .28, mat('creme', .8))
    grupo(car, 1.05, .9, 0, 1.05, -28)
    # ciclo no piso: três setas em volta do caixa
    def seta(k, c):
        n = 14; a0 = k * 2.094 + .25; a1 = a0 + 1.35; R, q = .62, .1
        pts = [((R + q) * math.cos(a0 + (a1 - a0) * i / n), (R + q) * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)] + [((R + 2.2 * q) * math.cos(a1), (R + 2.2 * q) * math.sin(a1)), (R * math.cos(a1 + .42), R * math.sin(a1 + .42)), ((R - 2.2 * q) * math.cos(a1), (R - 2.2 * q) * math.sin(a1))] + [((R - q) * math.cos(a1 - (a1 - a0) * i / n), (R - q) * math.sin(a1 - (a1 - a0) * i / n)) for i in range(n + 1)]
        chapa(pts, 0, .03, mat(c, .5), .004)
    for k, c in enumerate(('ouro', 'cobre', 'azul2')): g = grupo(lambda: seta(k, c), -.75, 1.0, .0); g.rotation_euler = (pi / 2, 0, 0)
    moedas(-.75, 1.0, 0, 9, .15); pendente(0, 1.1, 2.3, 'cobre', 34)


def s09():  # ativos: caldeira com chaminé, manômetro e o furgão da empresa
    caixa_sala('#D8C7A6', 'xadrez', listras='#CDB98F'); c = mat('cobre', .3, 1)
    cil(-.95, 1.75, .25, .58, 1.2, c, bisel=.05); bola(-.95, 1.75, 1.45, .58, c, (1, 1, .42)); cil(-.95, 1.75, 1.6, .13, 1.2, mat('grafite', .4)); 
    for z in (.42, .85, 1.28): anel(-.95, 1.75, z, .59, .025, O(), (0, 0, 0))
    for k in range(3): cil(-1.35 + k * .4, 1.6, 0, .05, .28, mat('grafite', .4))
    cil(-.95, 1.12, .92, .18, .08, O(), rot=(pi / 2, 0, 0)); cil(-.95, 1.06, .93, .15, .04, mat('branco', .4), rot=(pi / 2, 0, 0)); fio([(-.95, 1.05, .95), (-.87, 1.05, 1.06)], .01, mat('vermelho')); caixa(-.95, 1.17, .4, .36, .06, .3, mat('grafite', .4), .03); caixa(-.95, 1.13, .47, .22, .02, .15, mat('#FF9A3C', brilho=5), 0)
    fio([(-.4, 1.75, 1.2), (-.05, 1.75, 1.2), (-.05, 1.75, .7), (.3, 2.2, .7), (.3, 2.3, 2.7)], .055, O())
    def van():
        caixa(-.2, 0, .16, .86, .56, .36, mat('verde', .3), .07); caixa(-.2, 0, .46, .84, .54, .34, mat('marfim', .4), .1); caixa(.4, 0, .16, .44, .52, .26, mat('verde', .3), .08); caixa(.3, 0, .36, .26, .5, .34, mat('verde', .3), .08); caixa(-.06, 0, .12, 1.16, .5, .08, mat('grafite', .5), .02)
        for x in (-.42, .36):
            for y in (-.3, .22): cil(x, y + .04, .06, .13, .08, mat('preto', .6), rot=(pi / 2, 0, 0)); cil(x, y + .03, .08, .06, .1, O(), rot=(pi / 2, 0, 0))
        caixa(.31, -.25, .46, .17, .02, .16, mat('azul2', .1), .02); caixa(-.28, -.272, .55, .4, .012, .14, O(), .02); bola(.62, -.16, .3, .04, mat('#FFE9B0', brilho=3))
    grupo(van, .95, 1.05, 0, 1.45, 12); pendente(.8, 1.3, 2.25, 'verde', 30)


def s10():  # financiamento: guichê de banco com grade de latão, colunas e sacos de moedas
    caixa_sala('marfim', 'xadrez', lambri='verde')
    for x in (-1.75, 1.75): cil(x, P - .25, .12, .17, 2.3, mat('branco', .35), .145); caixa(x, P - .25, 0, .46, .46, .12, mat('branco', .4)); caixa(x, P - .25, 2.42, .46, .46, .14, mat('branco', .4))
    caixa(0, 1.7, 0, 3.0, .5, .9, M(), .02); caixa(0, 1.66, .9, 3.1, .62, .06, mat('grafite', .15), .015)
    for i in range(3):
        x = -1.0 + i; caixa(x, 1.42, .15, .8, .04, .6, N())
        for k in range(9): cil(x - .36 + k * .09, 1.78, .96, .011, .78, O(), n=12)
        for z in (.98, 1.3, 1.7): fio([(x - .4, 1.78, z), (x + .4, 1.78, z)], .013, O())
        fio([(x + .4 * math.cos(a * pi / 12), 1.78, 1.7 + .3 * math.sin(a * pi / 12)) for a in range(13)], .024, O()); [caixa(x + s * .46, 1.78, .94, .07, .09, .9, M()) for s in (-1, 1)]
    for x, e in ((.55, 1), (.95, .8)): torno([(r * e, h * e) for r, h in ((.2, 0), (.27, .05), (.29, .16), (.26, .3), (.17, .42), (.085, .49), (.08, .52), (.13, .58), (.16, .63), (.05, .6))], x, .85, 0, F('creme')); cil(x, .57 * e + .27, .13 * e, .1 * e, .012, O(), rot=(pi / 2, 0, 0)); anel(x, .85, .505 * e, .085 * e, .02, mat('cobre', .6), (0, 0, 0))
    moedas(1.35, .8, 0, 6, .1); moedas(1.18, .62, 0, 2, .1); moedas(-1, 1.5, .96, 8, .07); moedas(-.82, 1.5, .96, 5, .07); moedas(-.64, 1.5, .96, 2, .07); papel(.0, 1.5, .96, .26, .2, 6, 4); tapete(-.6, .75, 1.7, .8, 'cobre2'); pendente(-.5, .95, 2.3, 'verde', 22); pendente(.6, .95, 2.3, 'verde', 22)


def s11():  # três demonstrações: três tanques ligados por canos; o que sai de um entra no outro
    caixa_sala('azul', 'madeira', lambri='grafite'); v = mat('#E8F2F2', vidro=.96)
    for i, (c, n) in enumerate((('verde2', .95), ('cobre', .62), ('ouro', .78))):
        x = -1.25 + i * 1.25; cil(x, 1.6, 0, .42, .3, N()); cil(x, 1.6, .3, .36, 1.35, v); cil(x, 1.6, .32, .335, n, mat(c, .25), bisel=.01); cil(x, 1.6, 1.62, .4, .1, O()); anel(x, 1.6, .32, .37, .03, O(), (0, 0, 0)); bola(x, 1.6, 1.78, .1, O()); cil(x, 1.13, .1, .1, .05, mat('branco', .4), rot=(pi / 2, 0, 0))
        fio([(x, 1.08, .125), (x + .05, 1.08, .17)], .008, mat('vermelho'))
    for i in range(2): x = -1.25 + i * 1.25; fio([(x + .12, 1.6, 1.7), (x + .12, 1.6, 2.1), (x + 1.13, 1.6, 2.1), (x + 1.13, 1.6, 1.7)], .055, O()); anel(x + .625, 1.6, 2.1, .13, .025, mat('vermelho', .4)); fio([(x + .52, 1.55, 2.1), (x + .73, 1.55, 2.1)], .016, mat('vermelho', .4))
    fio([(1.25, 1.95, .5), (1.25, 2.3, .5), (-1.25, 2.3, .5), (-1.25, 1.95, .5)], .05, O()); tapete(0, .65, 2.4, .7, 'cobre2'); pendente(-.62, .9, 2.35, 'cobre', 24); pendente(.62, .9, 2.35, 'cobre', 24)


def s12():  # planejamento: calendário de parede, linha do tempo e cadeiras do time
    caixa_sala('salvia', lambri='marfim'); quadro(0, 1.0, 2.8, 1.3, 'branco', N())
    for i in range(6):
        for j in range(2): x, z = -1.14 + i * .455, 1.12 + (1 - j) * .6; caixa(x, P - .08, z, .4, .02, .53, mat('creme', .9), .004); caixa(x, P - .1, z + .43, .4, .02, .1, mat(['verde', 'cobre'][j], .7), .004); [caixa(x - .13 + (k % 4) * .087, P - .095, z + .3 - (k // 4) * .11, .055, .01, .07, mat('ouro' if (k + i * 3 + j) % 7 == 0 else 'branco', .8), 0) for k in range(12)]
    for x, z in ((-.7, 1.95), (.22, 1.95), (.68, 1.35)): bola(x, P - .13, z, .045, mat('vermelho', .3))
    mesa(0, 1.25, 2.6, .8, .72, M(), False); fio([(-1.1, 1.15, .76), (1.1, 1.15, .76)], .018, mat('azul', .5))
    for i in range(5): x = -1.1 + i * .55; cil(x, 1.15, .72, .05, .09, O()); (caixa(x, 1.32, .72, .14, .14, .1 + i * .09, mat(['azul2', 'salvia', 'ouro', 'cobre', 'verde'][i], .6)))
    for i in range(3): cadeira(-.85 + i * .85, .62, ['cobre', 'azul', 'cobre'][i], 180)
    pendente(-.65, 1.1, 2.3, 'cobre', 20); pendente(.65, 1.1, 2.3, 'cobre', 20)


def s13():  # projetos: prédio em obra, andaimes e guindaste
    caixa_sala('#F0C98B', 'madeira2'); caixa(0, 1.35, 0, 3.4, 1.6, .1, mat('#8A7A5C', 1), .03); cz = mat('#C9C2B2', .8)
    for k in range(4):
        z = .1 + k * .44; caixa(-.65, 1.6, z + .4, 1.3, .8, .05, cz)
        for x in (-1.2, -.65, -.1):
            for y in (1.27, 1.93): caixa(x, y, z, .07, .07, .42, cz)
        if k < 2: [caixa(-1.2 + .55 * i + .275, 1.94, z, .46, .03, .4, mat('cobre', .8), 0) for i in range(2)]
    for x in (-1.35, -.65, .05): fio([(x, 1.12, .1), (x, 1.12, 2.05)], .018, O())
    for z in (.5, .94, 1.38, 1.82): fio([(-1.4, 1.12, z), (.1, 1.12, z)], .014, O()); caixa(-.65, 1.16, z - .02, 1.45, .14, .02, M())
    a = mat('ouro', .45); gx = 1.05
    for sx in (-1, 1):
        for sy in (-1, 1): fio([(gx + sx * .1, 1.6 + sy * .1, .1), (gx + sx * .1, 1.6 + sy * .1, 2.3)], .02, a)
    for k in range(10): fio([(gx - .1 * (-1) ** k, 1.5, .1 + k * .22), (gx + .1 * (-1) ** k, 1.5, .32 + k * .22)], .011, a)
    caixa(gx, 1.6, 2.24, .3, .3, .22, a, .03); fio([(gx + .7, 1.6, 2.4), (gx - 1.9, 1.6, 2.4)], .035, a); fio([(gx + .7, 1.6, 2.4), (gx, 1.6, 2.62), (gx - 1.9, 1.6, 2.4)], .013, a); caixa(gx + .62, 1.6, 2.18, .26, .22, .22, mat('grafite', .5)); fio([(-.45, 1.6, 2.4), (-.45, 1.6, 2.26)], .012, mat('grafite')); [fio([(-.45, 1.6, 2.27), (-.45 + s * .2, 1.6, 2.12)], .009, mat('grafite')) for s in (-1, 1)]; caixa(-.45, 1.6, 2.03, .5, .1, .1, mat('cobre2', .5))
    def cap(): torno([(.19 * math.cos(a * pi / 24), .02 + .17 * math.sin(a * pi / 24)) for a in range(12)], 0, 0, 0, mat('ouro', .3)); cil(0, -.03, 0, .22, .025, mat('ouro', .3)); fio([(0, -.19 * math.cos(a * pi / 12), .025 + .18 * math.sin(a * pi / 12)) for a in range(13)], .018, mat('ouro', .3))
    grupo(cap, .55, .92, .1, 1.15); caixote(1.45, .95, .1, .4, .36, .3); caixote(1.38, .98, .4, .3, .28, .22); [caixa(-.2 + (i % 3) * .17, .78, .1 + (i // 3) * .07, .16, .09, .065, mat('cobre', .9)) for i in range(6)]; ponto(0, .5, 2.3, 30)


def s14():  # custo de capital: a composição (dívida e capital próprio) no anel da parede e os pesos na mesa
    caixa_sala('verde', lambri='nogueira', listras='#1A4437')
    for a0, a1, c, r in ((.0, .36, 'cobre', .0), (.36, 1, 'ouro', 0)):
        n = 40; pts = [(0 + (.72) * math.sin(2 * pi * (a0 + (a1 - a0) * i / n) + .02 * 0), 1.66 + .72 * math.cos(2 * pi * (a0 + (a1 - a0) * i / n))) for i in range(n + 1)] + [(.36 * math.sin(2 * pi * (a1 - (a1 - a0) * i / n)), 1.66 + .36 * math.cos(2 * pi * (a1 - (a1 - a0) * i / n))) for i in range(n + 1)]
        dx = .035 if a0 == 0 else -.03; chapa([(x + dx, z) for x, z in pts], P - (.2 if a0 == 0 else .15), .12, mat(c, .4, .6), .012)
    mesa(0, 1.3, 2.3, .8)
    def peso(e, c): cil(0, 0, 0, .15, .26, c, .13, .02); cil(0, 0, .26, .05, .06, c); bola(0, 0, .35, .065, c)
    for i, e in enumerate((1.25, 1.0, .75, .55)): grupo(lambda: peso(1, O()), -.85 + i * .3 - i * i * .01, 1.25, .72, e)
    caixa(.65, 1.3, .72, .62, .46, .1, N()); caixa(.65, 1.3, .82, .54, .38, .04, F('vermelho')); [bola(.48 + i * .17, 1.24, .9, .05 + i * .012, mat('cobre', .3, 1)) for i in range(3)]
    cadeira(-1.45, 1.0, 'cobre', 30); planta(1.68, 2.05, 1.1); pendente(0, 1.0, 2.35, 'cobre', 30)


def s15():  # valuation: uma gema na redoma, sob a luz, com cordão de veludo
    caixa_sala('#3A2A3F', 'xadrez', lambri='nogueira'); cil(0, 1.6, 0, .5, .1, N()); cil(0, 1.6, .1, .3, .72, mat('branco', .25), .26); cil(0, 1.6, .82, .42, .08, O()); cil(0, 1.6, .9, .3, .06, F('verde'))
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0, radius2=.27, depth=.32, location=(0, 1.6, 1.2)); g = bpy.context.object; gm = mat('#5FC7B0', .05, 0, .35); g.data.materials.append(gm); bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=.27, radius2=.15, depth=.12, location=(0, 1.6, 1.42)); bpy.context.object.data.materials.append(gm)
    v = mat('#F2F8F8', vidro=.98); cil(0, 1.6, .92, .4, .62, v, bisel=0); bola(0, 1.6, 1.54, .4, v, (1, 1, .8)); bola(0, 1.6, 1.9, .05, O())
    for x in (-1.15, -.55, .55, 1.15): cil(x, .85 + (.0 if abs(x) < 1 else .35), 0, .11, .03, O()); cil(x, .85 + (.0 if abs(x) < 1 else .35), 0, .022, .72, O()); bola(x, .85 + (.0 if abs(x) < 1 else .35), .75, .045, O())
    for s in (-1, 1): fio([(s * (.55 + .6 * t / 10), .85 + .35 * t / 10, .68 - .22 * math.sin(pi * t / 10)) for t in range(11)], .03, F('vermelho'))
    for x, c in ((-1.35, 'azul2'), (1.35, 'rosa')): quadro(x, 1.2, .7, .9, c); [caixa(x - .2 + k * .2, P - .08, 1.32, .11, .02, .2 + .18 * k, mat('verde' if x < 0 else 'cobre', .7), 0) for k in range(3)]
    luz(0, .9, 2.6, 60, .3, '#FFF0D0', (0, 1.6, 1.2)); ponto(-1.35, 1.6, 2.4, 10); ponto(1.35, 1.6, 2.4, 10)


def s16():  # cenários: três palcos, com sol, nuvem e tempestade
    caixa_sala('creme', lambri='verde')
    for i, (ceu, chao) in enumerate((('#9CCBE0', 'verde2'), ('#C4CCCB', 'salvia'), ('#3E4C63', '#2C4A45'))):
        x = -1.25 + i * 1.25; caixa(x, 2.0, .62, 1.12, .9, .06, M()); caixa(x, 2.0, 1.86, 1.12, .9, .07, M()); [caixa(x + s * .53, 2.0, .62, .06, .9, 1.28, M()) for s in (-1, 1)]; caixa(x, 2.4, .66, 1.02, .02, 1.22, mat(ceu, .9, brilho=.25), 0); caixa(x, 2.0, .66, 1.0, .8, .05, F(chao))
        casa_x = x - .1; caixa(casa_x, 1.95, .7, .3, .26, .26, mat('branco', .8)); chapa([(casa_x - .2, .95), (casa_x + .2, .95), (casa_x, 1.16)], 1.8, .3, mat('cobre', .7))
        for q in (.24, .36): cil(x + q, 2.05, .7, .08, .26, F('verde' if i < 2 else 'grafite'), 0)
    bola(-1.0, 2.25, 1.62, .15, mat('ouro', brilho=2.2)); 
    for bx, bz, c in ((0, 1.6, 'branco'), (1.25, 1.62, '#5C6878')): fundir([(bx - .2, 2.1, bz - .03, .1), (bx - .05, 2.1, bz + .04, .14), (bx + .12, 2.1, bz, .12), (bx + .24, 2.1, bz - .03, .08)], lambda a, b, d: c, voxel=.02)
    chapa([(1.3, 1.5), (1.18, 1.28), (1.26, 1.28), (1.18, 1.05), (1.38, 1.34), (1.29, 1.34), (1.38, 1.5)], 1.98, .03, mat('ouro', brilho=2)); [fio([(1.0 + k * .11, 1.95, 1.46), (.96 + k * .11, 1.95, 1.34)], .008, mat('azul2')) for k in range(6)]
    for i in range(3): x = -1.25 + i * 1.25; caixa(x, 1.95, 0, 1.0, .7, .62, mat('verde2', .5), .02); cil(x, 1.55, .3, .07, .05, O(), rot=(pi / 2, 0, 0))
    tapete(0, .8, 2.8, .8, 'cobre2'); 
    def al(): caixa(0, 0, 0, .3, .3, .06, N()); cil(0, 0, .06, .03, .42, O()); g = [bola(0, 0, .5, .05, mat('vermelho', .3))]
    grupo(al, 0, .9, 0, 1.3); pendente(-.6, 1.0, 2.3, 'cobre', 22); pendente(.65, 1.0, 2.3, 'cobre', 22)


def s17():  # risco: tábua de Galton formando a curva em sino e dados gigantes
    caixa_sala('azul', 'xadrez', listras='#29547F'); caixa(-.45, P - .1, .55, 1.9, .12, 1.95, N(), .02); caixa(-.45, P - .17, .63, 1.76, .04, 1.79, mat('marfim', .7), 0); y = P - .22
    for j in range(7):
        for i in range(j + 3): cil(-.45 + (i - (j + 2) / 2) * .17, y, 2.16 - j * .13, .016, .05, O(), rot=(pi / 2, 0, 0), n=12)
    alt = (1, 2, 4, 6, 7, 6, 4, 2, 1)
    for i, n in enumerate(alt):
        x = -.45 + (i - 4) * .185; [bola(x, y - .01, .72 + k * .088, .043, mat(['cobre', 'ouro', 'verde2'][abs(i - 4) % 3], .25)) for k in range(n)]
    for i in range(10): caixa(-.45 + (i - 4.5) * .185, y, .64, .014, .07, .66, O(), 0)
    bola(-.45, y - .02, 2.3, .05, mat('vermelho', .3)); bola(-.29, y - .02, 1.75, .045, mat('vermelho', .3))
    def dado(c, p, faces):
        caixa(0, 0, -.3, .6, .6, .6, mat(c, .3), .08)
        P6 = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 5: [(-1, -1), (1, 1), (0, 0), (-1, 1), (1, -1)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}
        for a, b in P6[faces[0]]: bola(a * .16, -.3, b * .16, .055, mat(p, .4), (1, .25, 1))
        for a, b in P6[faces[1]]: bola(a * .16, b * .16, .3, .055, mat(p, .4), (1, 1, .25))
        for a, b in P6[faces[2]]: bola(-.3, a * .16, b * .16, .055, mat(p, .4), (.25, 1, 1))
    grupo(lambda: dado('branco', 'vermelho', (5, 3, 2)), .75, 1.05, .33, 1.08, 24); g = grupo(lambda: dado('cobre', 'branco', (3, 6, 1)), 1.45, 1.5, .3, 1, -20); g = grupo(lambda: dado('verde', 'branco', (6, 2, 5)), 1.2, 1.4, .9, .85, 38)
    pendente(.9, 1.0, 2.3, 'cobre', 30); pendente(-.7, 1.0, 2.35, 'cobre', 16)


def s18():  # global: globo grande, relógios de quatro praças e malas
    caixa_sala('cobre', lambri='nogueira')
    for i, (h, m) in enumerate(((9, 0), (12, 0), (14, 0), (21, 0))): relogio(-1.35 + i * .9, 2.12, .27, h, m)
    globo(0, 1.4, 1.05, .56); cil(0, 1.4, 0, .36, .1, N()); cil(0, 1.4, .1, .09, .2, N(), .12)
    def mala(w, h, c): caixa(0, 0, 0, w, .24, h, mat(c, .6), .04); [caixa(s * w * .28, -.005, 0, .05, .26, h + .004, mat('madeira2', .5), .01) for s in (-1, 1)]; fio([(-.09, 0, h), (-.09, 0, h + .08), (.09, 0, h + .08), (.09, 0, h)], .016, N())
    grupo(lambda: mala(.72, .5, 'verde'), 1.25, 1.25, 0, 1, -14); grupo(lambda: mala(.5, .36, 'azul'), 1.25, 1.27, .5, 1, 8); mesa(-1.3, 1.6, 1.0, .6, gaveta=False)
    for i, (n, c) in enumerate(((7, O()), (4, mat('#C3CBCD', .25, 1)), (9, mat('cobre', .3, 1)))): moedas(-1.6 + i * .26, 1.5, .72, n, .085, c)
    tapete(0, .9, 2.2, .9, 'azul'); pendente(-1.0, 1.0, 2.3, 'verde', 20); pendente(1.0, 1.0, 2.3, 'verde', 20)


def s19():  # auditoria: arquivos, lupa sobre o documento e o carimbo
    caixa_sala('#8FA39A', 'madeira')
    for i in range(4):
        x = -1.55 + i * .5; caixa(x, P - .3, 0, .48, .5, 1.5, mat('verde', .4), .015)
        for k in range(4): ab = .22 if (i, k) == (2, 2) else 0; caixa(x, P - .55 - ab / 2, .05 + k * .36, .42, .03 + ab, .32, mat('verde2', .4), .01); caixa(x, P - .575 - ab, .2 + k * .36, .16, .02, .05, O(), .006)
        if i == 2: [caixa(x - .14 + q * .06, P - .66, .82 + .32, .045, .14, .12, mat(['branco', 'creme', 'rosa', 'branco', 'ouro'][q], .9), 0) for q in range(5)]
    livros(-1.75, -.6, P - .3, 1.5, 19, .36); globo(-.05, P - .3, 1.78, .19); janela(1.15, 1.15, 1.0, 1.05, '#8FB7C9'); caixa(1.15, P - .062, 1.23, 1.0, .01, .28, mat('verde2', .9), 0); bola(1.4, P - .06, 1.92, .1, mat('ouro', brilho=1.5), (1, .1, 1))
    mesa(.75, 1.15, 1.8, .8); 
    def doc(): caixa(0, 0, 0, .56, .66, .012, mat('branco', .9), 0); [caixa(-.03, .24 - k * .07, .012, .4 if k % 3 else .28, .014, .003, mat('azul' if k != 4 else 'vermelho'), 0) for k in range(8)]
    grupo(doc, .55, 1.1, .72, .95, 9)
    def lp(): anel(0, 0, 0, .19, .025, O(), (0, 0, 0)); cil(0, 0, -.005, .18, .012, mat('#E4F1F2', vidro=.95)); fio([(.19, -.03, 0), (.46, -.12, 0)], .03, N())
    grupo(lp, .55, 1.12, .82, 1); cil(1.15, 1.05, .72, .1, .05, N()); cil(1.15, 1.05, .77, .035, .12, N()); bola(1.15, 1.05, .93, .07, mat('vermelho', .3)); luminaria(1.45, 1.3, .72, 'verde', 6); cadeira(.35, .55, 'cobre', 190); pendente(-.7, 1.1, 2.3, 'cobre', 28)


def s20():  # comitê: palco com cortina, púlpito, gráfico da expansão e plateia
    caixa_sala('nogueira', 'madeira2'); caixa(0, 1.95, 0, 3.7, 1.1, .32, M(), .02)
    for s in (-1, 1):
        for k in range(8): cil(s * (1.12 + k * .11), 2.1 + .05 * (k % 2), .32, .08, 2.3, F('vermelho'), .07)
        anel(s * 1.5, 2.0, 1.2, .3, .03, O(), (0, 0, 0))
    for k in range(11): cil(-1.75 + k * .35, 1.95, 2.42, .19, .1, F('vermelho'), rot=(pi / 2, 0, 0)); 
    fio([(-1.9, 1.85, 2.42), (1.9, 1.85, 2.42)], .02, O()); caixa(.0, P - .1, .85, 1.75, .06, 1.2, O(), .02); caixa(0, P - .14, .9, 1.62, .03, 1.1, mat('marfim', .9, brilho=.35), 0)
    for k, h in enumerate((.18, .3, .28, .48, .7)): caixa(-.55 + k * .27, P - .18, 1.0, .17, .03, h, mat(['azul', 'azul', 'cobre', 'verde', 'verde'][k], .7), 0)
    fio([(-.55, P - .21, 1.25), (-.28, P - .21, 1.38), (0, P - .21, 1.34), (.26, P - .21, 1.56), (.55, P - .21, 1.82)], .014, mat('ouro', .4)); 
    caixa(-.95, 1.65, .32, .42, .3, .62, N(), .02); caixa(-.95, 1.6, .94, .5, .38, .05, N(), .015, (.25, 0, 0)); fio([(-.95, 1.7, .98), (-.95, 1.6, 1.2)], .01, O()); bola(-.95, 1.59, 1.22, .035, mat('grafite', .4))
    for j in range(2):
        for i in range(6 - j): x = -1.5 + i * .6 + j * .3; g = [(x - .21, 0), (x + .21, 0), (x + .23, .42)] + [(x + .23 * math.cos(a * pi / 12), .42 + .2 * math.sin(a * pi / 12)) for a in range(13)] + [(x - .23, .42)]; chapa(g, .46 + j * .5, .09, F('azul' if j else 'azul2'), .03); [caixa(x + s * .23, .62 + j * .5, 0, .05, .3, .4, N(), .02) for s in (-1, 1)]
    luz(-.6, .6, 2.6, 45, .3, '#FFF0D0', (-.4, 2.2, 1.1)); luz(.8, .6, 2.6, 35, .3, '#FFE0B0', (.4, 2.2, 1.2)); ponto(0, .6, 2.4, 9)


SALAS = {f'{i:02d}': globals()[f's{i:02d}'] for i in range(1, 21)}


def monta_sala(n):
    limpa(); random.seed(int(n)); SALAS[n](); luz(-.6, -3.2, 2.9, 85, 2.4, '#FFF1DC', (0, 1.4, .9)); luz(2.6, -2.5, 1.6, 22, 2, '#CFE0FF', (0, 1.5, .8))
    c = camera(0, -7.6, 1.46, (0, 1, 1.35), 50); c.rotation_euler = (pi / 2, 0, 0); c.data.sensor_width = 36; c.data.lens = 36 * 7.6 / L; c.data.shift_y = (A / 2 - 1.46) / L
