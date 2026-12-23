# Fox.fin: o prédio do Instituto Meridian (fachada vazada, as salas entram por trás), o escritório da Fox,
# as faixas do Caderno, da Revisão e do Certificado e as paredes das telas de lição.
from salas import *

# medidas do prédio, as mesmas de js/jogo/cena.js: 5 salas de 4 x 2.7 por andar
LT, AT, X0, Z0, VX, VZ = 24, 19, 1.68, 1.5, .16, .3


def fachada():
    p = mat('marfim', .7); p2 = mat('creme', .75); W = 5 * L + 4 * VX; H = 4 * A + 3 * VZ; x = lambda v: v - LT / 2
    for k in range(5): caixa(0, 0, Z0 - VZ + k * (A + VZ), W + .1, .6, VZ, p, .03); caixa(0, -.35, Z0 - VZ + k * (A + VZ) + .16, W + 2.0, .3, .12, p2, .03)
    for i in range(4): caixa(x(X0 + (i + 1) * (L + VX) - VX / 2), 0, Z0, VX, .5, H, p, .01)
    for s in (-1, 1):
        caixa(s * (W / 2 + .5), .1, Z0 - .3, 1.0, .6, H + .6, p2, .02)
        for k in range(4): z = Z0 + k * (A + VZ); cil(s * (W / 2 + .5), -.3, z + .2, .27, A - .45, p, .23); caixa(s * (W / 2 + .5), -.3, z, .76, .7, .2, p, .03); caixa(s * (W / 2 + .5), -.3, z + A - .26, .76, .7, .2, p, .03)
    for k in range(3): caixa(0, -.4 - k * .25, Z0 - .72 - k * .26, W + 2.1 + k * .5, 1.0 + k * .3, .27, [p2, p, p2][k], .03)
    zt = Z0 + H + VZ - .3; caixa(0, -.2, zt, W + 2.3, 1.1, .34, p, .05)
    for i in range(46): caixa(-W / 2 - .8 + i * (W + 1.6) / 45, -.72, zt - .16, .22, .2, .16, p2, .02)
    t = zt + .34; chapa([(-W / 2 - 1.1, t), (W / 2 + 1.1, t), (4.6, t + 1.35), (-4.6, t + 1.35)], -.3, .8, p2, .04)
    for s in (-1, 1): fio([(s * (W / 2 + 1.1), -.45, t + .06), (s * 4.6, -.45, t + 1.38)], .11, p)
    caixa(0, -.35, t + 1.3, 9.4, 1.0, .22, p, .04); caixa(0, -.45, t + .2, 7.6, .3, .92, mat('verde', .4), .05); caixa(0, -.5, t + .1, 7.8, .16, 1.12, O(), .05)
    caixa(0, -.62, t + .2, 7.6, .16, .92, mat('verde', .4), .03)
    b = t + 1.5; cil(0, 1.2, b, 2.5, .85, p2); 
    for k in range(9): a = pi + (k + .5) * pi / 9; caixa(2.5 * math.cos(a), 1.2 + 2.5 * math.sin(a), b + .12, .34, .34, .56, mat('#FFD98C', brilho=2.4), .04, (0, 0, a)); a = pi + k * pi / 9; cil(2.56 * math.cos(a), 1.2 + 2.56 * math.sin(a), b, .09, .85, p)
    cil(0, 1.2, b + .82, 2.72, .16, p); torno([(2.5 * math.cos(q * pi / 40), .98 + 1.75 * math.sin(q * pi / 40)) for q in range(20)], 0, 1.2, b, mat('verde2', .35, .3), 64)
    for k in range(13): a = pi + k * pi / 12; fio([(2.53 * math.cos(q * pi / 40) * math.cos(a), 1.2 + 2.53 * math.cos(q * pi / 40) * math.sin(a), b + .98 + 1.77 * math.sin(q * pi / 40)) for q in range(20)], .035, O())
    cil(0, 1.2, b + 2.66, .32, .4, p); bola(0, 1.2, b + 3.12, .2, O()); 
    for s in (-1, 1):  # jardim: buxos e postes de luz
        for i, (q, r) in enumerate(((11.0, .42), (10.2, .3))): bola(s * q, -1.7, .36 + r * .4, r, F('verde2'), (1.1, 1, 1))
        fio([(s * 11.55, -1.6, .2), (s * 11.55, -1.6, 2.2)], .05, mat('grafite', .4)); bola(s * 11.55, -1.6, 2.38, .2, mat('#FFE2A0', brilho=6)); cil(s * 11.55, -1.6, 2.52, .13, .12, mat('grafite', .4), .03)
    caixa(0, -1, .0, 23.8, 4, .3, F('verde'), .1)


def cam_escritorio():
    luz(-1.2, -3.5, 3.4, 130, 2.4, '#FFF1DC', (0, 1.4, .9)); luz(3, -2.5, 2, 36, 2, '#CFE0FF', (0, 1.5, .8)); camera(0, -8.2, 1.62, (0, 1, 1.42), 58)


def escritorio():
    """fundo do escritório da Fox: janela em arco com a cidade ao amanhecer, estante, gráfico e planta"""
    W, H, y = 6.2, 3.5, 2.5
    caixa(0, y + .05, 0, W + .4, .1, H, mat('verde', .9), 0); [caixa(s * (W / 2 + .05), y / 2, 0, .1, y + 1, H, mat('verde', .9), 0) for s in (-1, 1)]; caixa(0, y / 2, H, W + .4, y + 1, .1, mat('marfim', .9), 0)
    for i in range(18): caixa(-W / 2 + W / 36 + i * W / 18, y / 2 - .5, -.06, W / 18 - .008, y + 1.2, .06, M2(), .004)
    caixa(0, y - .02, 0, W, .04, .95, N(), 0); caixa(0, y - .04, .95, W, .09, .06, N()); [caixa(-2.86 + i * .52, y - .05, .18, .4, .02, .62, N(), .012) for i in range(12)]; caixa(0, y - .05, 0, W, .06, .12, N()); caixa(0, y - .06, H - .14, W, .12, .14, mat('marfim', .6), .03)
    # janela em arco
    jx, jw, jz, jh = -1.35, 1.75, 1.12, .88; arco = lambda r, d=0: [(jx - r, jz - d), (jx + r, jz - d)] + [(jx + r * math.cos(a * pi / 20), jz + jh + r * math.sin(a * pi / 20)) for a in range(21)]
    chapa(arco(jw / 2 + .11, .08), y - .06, .08, mat('marfim', .5), .02); chapa(arco(jw / 2), y - .075, .02, mat('#F0A868', brilho=.5), 0)
    r = random.Random(4); bola(jx + .42, y - .08, jz + .95, .17, mat('#FFEBC0', brilho=2.5), (1, .1, 1))
    for c, n, hh, yy in (('#B98E77', 9, .75, .09), ('#6F7F78', 7, .5, .11)):
        for i in range(n): w = jw / n; h = hh * (.6 + r.random() * .75); xx = jx - jw / 2 + w * (i + .5); caixa(xx, y - yy, jz, w * .92, .012, h, mat(c, .9, brilho=.18), 0); [caixa(xx - w * .22 + (q % 2) * w * .4, y - yy - .01, jz + .1 + (q // 2) * .13, .035, .006, .05, mat('#FFE3A0', brilho=2), 0) for q in range(int(h / .13) * 2 - 1) if r.random() > .45]
    caixa(jx, y - .13, jz, .045, .04, jh + jw / 2, mat('marfim', .5)); caixa(jx, y - .13, jz + jh, jw, .04, .045, mat('marfim', .5)); caixa(jx, y - .13, jz + jh / 2, jw, .04, .035, mat('marfim', .5)); caixa(jx, y - .16, jz - .09, jw + .34, .3, .07, mat('marfim', .5), .015)
    for s in (-1, 1): [cil(jx + s * (jw / 2 + .16 + k * .085), y - .16 - .03 * (k % 2), .5, .055, 2.57, F('cobre'), .05) for k in range(4)]; anel(jx + s * (jw / 2 + .29), y - .18, 1.35, .19, .022, O(), (0, 0, 0))
    fio([(jx - 1.5, y - .18, 3.1), (jx + 1.5, y - .18, 3.1)], .03, O()); [bola(jx + s * 1.52, y - .18, 3.1, .06, O()) for s in (-1, 1)]
    estante(2.05, y - .2, 1.7, 2.75, 5, 3); globo(2.55, y - .25, 3.0, .19); caixa(1.5, y - .25, 2.75, .4, .24, .1, mat('verde2', .6)); caixa(1.52, y - .25, 2.85, .34, .22, .08, mat('cobre', .6))
    quadro(.62, 1.75, .78, .78, 'marfim'); [caixa(.62 - .25 + k * .17, y - .08, 1.86, .11, .02, h, mat(c, .7), 0) for k, (h, c) in enumerate(((.16, 'azul2'), (.28, 'azul'), (.24, 'cobre'), (.46, 'verde2')))]
    planta(-2.72, 1.75, 1.45); pendente(.1, 1.2, 2.95, 'cobre', 45); ponto(2.2, 1.0, 3.1, 14)


def mesa_escritorio():
    """a mesa, na frente da Fox"""
    caixa(0, -.55, .82, 3.7, .95, .08, M(), .02); caixa(0, -.5, 0, 3.4, .8, .83, N(), .02)
    for i in range(3): caixa(-1.12 + i * 1.12, -.92, .12, .96, .04, .58, M(), .02); caixa(-1.12 + i * 1.12, -.945, .2, .76, .03, .42, N(), .015)
    for s in (-1, 1): bola(s * 1.12, -.97, .42, .035, O())
    caixa(0, -.97, .3, .5, .02, .22, O(), .03); luminaria(-1.42, -.45, .9, 'verde', 9)
    def pl(): caixa(0, 0, 0, .74, .5, .012, mat('branco', .9), 0); [caixa(-.29 + (i % 6) * .116, .17 - (i // 6) * .085, .012, .1, .068, .004, mat('verde' if i < 6 else 'ouro' if i == 27 else 'azul2' if i % 6 == 0 else 'creme', .8), 0) for i in range(30)]
    g = grupo(pl, -.52, -.68, .91, 1, 6)
    cil(1.05, -.6, .9, .11, .2, mat('azul', .25), .125, .015); cil(1.05, -.6, 1.085, .1, .012, mat('nogueira', .2)); anel(1.18, -.6, 1.0, .06, .02, mat('azul', .25))
    caixa(1.5, -.45, .9, .44, .32, .07, mat('cobre', .6)); caixa(1.52, -.45, .97, .4, .3, .06, mat('creme', .7)); caixa(1.48, -.45, 1.03, .42, .3, .07, mat('verde2', .6)); [moedas(.42 + i * .19, -.62, .9, n, .075) for i, n in enumerate((2, 4, 6))]


def faixa(tipo):
    W, y = 14, 1.2; cor = {'caderno': 'verde', 'revisao': 'azul', 'certificado': 'cobre2'}[tipo]
    caixa(0, y + .05, 0, W + 4, .1, 2.6, mat(cor, .9), 0); caixa(0, .2, -.06, W + 4, 3, .06, M2(), 0); caixa(0, y - .03, 0, W + 4, .06, .14, mat('marfim', .6))
    if tipo == 'caderno':
        for i in range(8): x = -6.4 + i * 1.83; (estante(x, y - .2, 1.7, 1.9, 4, 30 + i) if i != 4 else None)
        for s in (-1, 1): fio([(.93 + s * .16, y - .42, 0), (.93 + s * .13, y - .12, 1.9)], .025, O())
        [fio([(.78, y - .4 + k * .045, .25 + k * .27), (1.08, y - .4 + k * .045, .25 + k * .27)], .018, O()) for k in range(6)]; planta(4.4, .4, .95)
    elif tipo == 'revisao':
        r = random.Random(6)
        for i in range(4): x = -5.1 + i * 3.4; quadro(x, .55, 2.5, 1.15, 'madeira2', N(), y); [caixa(x - .95 + (k % 5) * .47, y - .08, .68 + (k // 5) * .52, .34, .012, .36, mat(r.choice(['branco', 'ouro', 'azul2', 'rosa', 'creme']), .9), 0, (0, r.uniform(-.1, .1), 0)) for k in range(10)]
        for x, h in ((-3.4, 9), (0, 12), (3.4, 15)): relogio(x, 1.3, .32, h, 10, y)
    else:
        for i in range(5): x = -5.6 + i * 2.8; quadro(x, .75, .95, .95, 'creme', O(), y); cil(x, y - .1, 1.12, .2, .03, mat('verde2', .5), rot=(pi / 2, 0, 0)); bola(x, y - .13, 1.18, .09, O(), (1, .4, 1))
        for i in range(4): x = -4.2 + i * 2.8; cil(x, .6, 0, .2, .8, mat('branco', .4), .17); torno([(.02, 0), (.1, 0), (.03, .08), (.03, .16), (.13, .26), (.16, .42), (.13, .42), (.02, .3)], x, .6, .8, O())
    for i in range(5): ponto(-5.6 + i * 2.8, .1, 2.35, 9)
    luz(0, -5, 3, 160, 5, '#FFF1DC', (0, 1, .8)); camera_plana(0, .96, 13)


def parede(lado):
    """móveis soltos dos lados da mesa de estudo"""
    y = 1
    if lado == 'e':
        jz, jh, r = 2.0, 1.4, .82; arco = lambda q, d=0: [(-q, jz - d), (q, jz - d)] + [(q * math.cos(a * pi / 20), jz + jh + q * math.sin(a * pi / 20)) for a in range(21)]
        chapa(arco(r + .12, .1), y - .06, .08, N(), .02); chapa(arco(r), y - .08, .02, mat('#F0A868', brilho=.45), 0); q = random.Random(2)
        for i in range(7): h = .5 + q.random() * .8; caixa(-.7 + i * .235, y - .1, jz, .21, .012, h, mat('#6F7F78', .9, brilho=.18), 0); [caixa(-.74 + i * .235 + (k % 2) * .08, y - .11, jz + .1 + (k // 2) * .16, .035, .006, .06, mat('#FFE3A0', brilho=2), 0) for k in range(int(h / .16) * 2 - 1) if q.random() > .4]
        caixa(0, y - .13, jz, .05, .04, jh + r, N()); caixa(0, y - .13, jz + jh, 2 * r, .04, .05, N()); caixa(0, y - .13, jz + .7, 2 * r, .04, .04, N()); caixa(0, y - .18, jz - .1, 2.1, .3, .08, N(), .015)
        for s in (-1, 1): [cil(s * (.93 + k * .09), y - .2 - .03 * (k % 2), 1.5, .06, 2.9, F('cobre'), .055) for k in range(4)]; anel(s * 1.05, y - .22, 2.5, .21, .024, O(), (0, 0, 0))
        fio([(-1.35, y - .2, 4.42), (1.35, y - .2, 4.42)], .032, O()); planta(0, .4, 1.75)
    else:
        estante(0, y - .2, 2.0, 3.7, 5, 44); globo(.45, y - .25, 4.1, .27); caixote(-.4, y - .25, 3.7, .6, .3, .3); luminaria(-.35, y - .3, 4.0, 'verde', 6)
    luz(-3, -5, 5, 330, 3, '#FFF1DC', (0, 1, 2.4)); luz(3, -4, 2, 70, 3, '#CFE0FF', (0, 1, 2.2)); camera_plana(0, 2.4, 2.75)
