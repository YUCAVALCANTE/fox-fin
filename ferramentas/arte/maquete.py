# Fox.fin: maquete em miniatura (GDD: "cenários em miniatura", verde profundo, marfim, cobre e azul).
# Peças, materiais, luz e bichos em miniatura, modelados por código e renderizados no Cycles (pacote bpy do Blender).
# Só gera imagens; o jogo não usa nada disto em tempo de execução. Ver gerar_maquete.py.
import bpy, math, random
from mathutils import Vector

COR = dict(verde='#1F4D3F', verde2='#2F6B57', salvia='#8FB09E', marfim='#F4EBD6', creme='#E6D3AE', grafite='#1E2B2A', cobre='#B4643A', cobre2='#8E4A26',
           azul='#2F5D8A', azul2='#8DB0CC', latao='#C9A04C', madeira='#7A4A2B', madeira2='#A9713F', nogueira='#4A2C1B', rosa='#D9A08A', branco='#FBF7EC',
           raposa='#D2622A', preto='#241A17', vermelho='#A8382B', ouro='#E3B34E')


def rgb(c):
    c = COR.get(c, c).lstrip('#')
    v = [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v) + (1,)


_mats = {}


def mat(cor, rug=.55, metal=0, brilho=0, tecido=0, veio=0, vidro=0):
    """material: rug = aspereza; tecido = feltro (relevo fino); veio = madeira; brilho = emite luz"""
    ch = (cor, rug, metal, brilho, tecido, veio, vidro)
    if ch in _mats: return _mats[ch]
    m = bpy.data.materials.new(str(ch)); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = rgb(cor); b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = metal
    if brilho: b.inputs['Emission Color'].default_value = rgb(cor); b.inputs['Emission Strength'].default_value = brilho
    if vidro: b.inputs['Transmission Weight'].default_value = vidro; b.inputs['Roughness'].default_value = .05
    if tecido or veio:
        co = nt.nodes.new('ShaderNodeTexCoord'); no = nt.nodes.new('ShaderNodeTexNoise'); mp = nt.nodes.new('ShaderNodeMapping')
        nt.links.new(co.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], no.inputs['Vector'])
        no.inputs['Scale'].default_value = 60 if tecido else 5; no.inputs['Detail'].default_value = 5
        if veio: mp.inputs['Scale'].default_value = (.6, 7, 7)
        bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = tecido or .12; bu.inputs['Distance'].default_value = .02
        nt.links.new(no.outputs['Fac'], bu.inputs['Height']); nt.links.new(bu.outputs['Normal'], b.inputs['Normal'])
        rp = nt.nodes.new('ShaderNodeMix'); rp.data_type = 'RGBA'; c = rgb(cor); k = .62 if veio else .8
        rp.inputs['A'].default_value = tuple(x * k for x in c[:3]) + (1,); rp.inputs['B'].default_value = tuple(min(1, x * 1.18) for x in c[:3]) + (1,)
        nt.links.new(no.outputs['Fac'], rp.inputs['Factor']); nt.links.new(rp.outputs['Result'], b.inputs['Base Color'])
        if tecido: b.inputs['Sheen Weight'].default_value = .5
    _mats[ch] = m
    return m


FELTRO = dict(rug=.95, tecido=.35)
MAD = dict(rug=.45, veio=1)
LATAO = dict(rug=.25, metal=1)


def _fim(o, m, bisel=0, liso=True):
    if m is not None: o.data.materials.append(m if not isinstance(m, str) else mat(m))
    if bisel: b = o.modifiers.new('b', 'BEVEL'); b.width = bisel; b.segments = 3; b.limit_method = 'ANGLE'
    if liso:
        for p in o.data.polygons: p.use_smooth = True
        if bisel: o.modifiers.new('n', 'WEIGHTED_NORMAL')
    return o


def caixa(x, y, z, w, d, h, m, bisel=.012, rot=(0, 0, 0)):
    """caixa com centro em x, y e base em z"""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z + h / 2), rotation=rot); o = bpy.context.object; o.scale = (w, d, h)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return _fim(o, m, min(bisel, w / 3, d / 3, h / 3))


def cil(x, y, z, r, h, m, r2=None, bisel=.008, rot=(0, 0, 0), n=40):
    bpy.ops.mesh.primitive_cone_add(vertices=n, radius1=r, radius2=r if r2 is None else r2, depth=h, location=(x, y, z + h / 2), rotation=rot)
    return _fim(bpy.context.object, m, bisel)


def bola(x, y, z, r, m, esc=(1, 1, 1), rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, radius=r, location=(x, y, z), rotation=rot); o = bpy.context.object; o.scale = esc
    return _fim(o, m)


def anel(x, y, z, r, t, m, rot=(math.pi / 2, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=t, location=(x, y, z), rotation=rot, major_segments=40, minor_segments=12)
    return _fim(bpy.context.object, m)


def fio(pts, r, m, fecha=False):
    c = bpy.data.curves.new('f', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 4; sp = c.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts): p.co = (*q, 1)
    sp.use_cyclic_u = fecha; c.use_fill_caps = True; o = bpy.data.objects.new('f', c); bpy.context.collection.objects.link(o); c.materials.append(m); return o


def chapa(pts, y, esp, m, bisel=.006):
    """forma plana recortada (x, z) com espessura no eixo y"""
    me = bpy.data.meshes.new('c'); n = len(pts); v = [(x, y, z) for x, z in pts] + [(x, y + esp, z) for x, z in pts]
    f = [list(range(n)), list(range(2 * n - 1, n - 1, -1))] + [[(i + 1) % n, i, n + i, n + (i + 1) % n] for i in range(n)]
    me.from_pydata(v, [], f); me.validate(); o = bpy.data.objects.new('c', me); bpy.context.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(); bpy.ops.object.mode_set(mode='OBJECT'); o.select_set(False)
    return _fim(o, m, bisel, False)


def letra(t, x, y, z, tam, m, esp=.012, rot=(math.pi / 2, 0, 0), serifa=True):
    c = bpy.data.curves.new('t', 'FONT'); c.body = t; c.size = tam; c.extrude = esp; c.align_x = 'CENTER'; c.align_y = 'CENTER'
    if serifa:
        try: c.font = bpy.data.fonts.load(FONTE, check_existing=True)
        except Exception: pass
    o = bpy.data.objects.new('t', c); bpy.context.collection.objects.link(o); o.location = (x, y, z); o.rotation_euler = rot; c.materials.append(m); return o


FONTE = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'


# ---------- bichos: volumes fundidos num só, com a cor pintada por região ----------
def fundir(bolas, pinta, voxel=.016, suave=8, m=None):
    """bolas: (x, y, z, r) ou (x, y, z, rx, ry, rz); pinta(x, y, z) -> cor"""
    obs = []
    for b in bolas:
        x, y, z, *r = b; r = r * 3 if len(r) == 1 else r
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=1, location=(x, y, z)); o = bpy.context.object; o.scale = r; obs.append(o)
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]; bpy.ops.object.join(); o = bpy.context.object; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = voxel; r.use_smooth_shade = True
    s = o.modifiers.new('s', 'SMOOTH'); s.iterations = suave; s.factor = .6
    bpy.ops.object.modifier_apply(modifier='r'); bpy.ops.object.modifier_apply(modifier='s'); bpy.ops.object.select_all(action='DESELECT')
    a = o.data.color_attributes.new('cor', 'FLOAT_COLOR', 'POINT')
    e = voxel * .9; viz = [(0, 0, 0), (e, 0, 0), (-e, 0, 0), (0, e, 0), (0, -e, 0), (0, 0, e), (0, 0, -e)]  # média dos vizinhos: a divisa das cores fica macia
    for v, c in zip(o.data.vertices, a.data):
        q = [rgb(pinta(v.co.x + i, v.co.y + j, v.co.z + k)) for i, j, k in viz]; c.color = tuple(sum(w[n] for w in q) / 7 for n in range(3)) + (1,)
    o.data.materials.clear(); o.data.materials.append(m or pelo())
    return o


def pelo():
    if 'pelo' in _mats: return _mats['pelo']
    m = bpy.data.materials.new('pelo'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    at = nt.nodes.new('ShaderNodeVertexColor'); at.layer_name = 'cor'; no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 55; no.inputs['Detail'].default_value = 6
    co = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(co.outputs['Object'], no.inputs['Vector'])
    hs = nt.nodes.new('ShaderNodeHueSaturation'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = .72; mr.inputs['To Max'].default_value = 1.22
    nt.links.new(no.outputs['Fac'], mr.inputs['Value']); nt.links.new(mr.outputs['Result'], hs.inputs['Value']); nt.links.new(at.outputs['Color'], hs.inputs['Color']); nt.links.new(hs.outputs['Color'], b.inputs['Base Color'])
    bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .45; bu.inputs['Distance'].default_value = .02; nt.links.new(no.outputs['Fac'], bu.inputs['Height']); nt.links.new(bu.outputs['Normal'], b.inputs['Normal'])
    b.inputs['Roughness'].default_value = .9; b.inputs['Sheen Weight'].default_value = .6; _mats['pelo'] = m; return m


def torno(perfil, x, y, z, m, n=40):
    """peça de torno: perfil [(raio, altura)] girado no eixo vertical"""
    v = [(x + r * math.cos(2 * math.pi * k / n), y + r * math.sin(2 * math.pi * k / n), z + h) for r, h in perfil for k in range(n)]
    f = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(perfil) - 1) for k in range(n)] + [tuple(range(n - 1, -1, -1)), tuple(range(len(v) - n, len(v)))]
    me = bpy.data.meshes.new('t'); me.from_pydata(v, [], f); o = bpy.data.objects.new('t', me); bpy.context.collection.objects.link(o); return _fim(o, m)


def linha(a, b, ra, rb, n=8):
    return [tuple(a[i] + (b[i] - a[i]) * t / n for i in range(3)) + (ra + (rb - ra) * t / n,) for t in range(n + 1)]


def curva(pts, n=26):
    """pontos (x, y, z, r) suavizados (Catmull-Rom)"""
    out = []; P = [pts[0]] + list(pts) + [pts[-1]]
    for i in range(1, len(P) - 2):
        for k in range(n // (len(pts) - 1)):
            t = k / (n // (len(pts) - 1))
            out.append(tuple(.5 * (2 * P[i][j] + (P[i + 1][j] - P[i - 1][j]) * t + (2 * P[i - 1][j] - 5 * P[i][j] + 4 * P[i + 1][j] - P[i + 2][j]) * t * t + (3 * P[i][j] - P[i - 1][j] - 3 * P[i + 1][j] + P[i + 2][j]) * t ** 3) for j in range(4)))
    return out + [pts[-1]]


def grupo(fn, x, y, z, esc=1, gira=0):
    """roda fn e prende tudo num pivô: a miniatura inteira muda de lugar, tamanho e direção"""
    antes = set(bpy.data.objects); fn(); novos = [o for o in bpy.data.objects if o not in antes]
    e = bpy.data.objects.new('g', None); bpy.context.collection.objects.link(e)
    for o in novos:
        if o.parent is None: o.parent = e
    e.location = (x, y, z); e.scale = (esc,) * 3; e.rotation_euler = (0, 0, math.radians(gira)); return e


def raposa(olho='aberto', braco='mesa', partes=('corpo', 'cauda', 'cabeca'), oculos=True):
    """raposa-vermelha de colete verde, em pé, pés em z = 0, cerca de 2,1 de altura, olhando para -y"""
    if 'corpo' in partes:
        fundir([(0, 0, .74, .255, .215, .36), (0, .01, 1.0, .215, .18, .28), (0, .0, .55, .24, .21, .2)], lambda x, y, z: 'verde')
        # peito branco, gravata e botões
        fundir([(0, -.09, 1.08, .12, .13, .2), (0, -.145, .95, .07, .09, .17)], lambda x, y, z: 'branco', suave=5)
        chapa([(-.035, 1.13), (.035, 1.13), (.022, 1.08), (.05, .84), (0, .78), (-.05, .84), (-.022, 1.08)], -.262, .03, mat('cobre', **FELTRO))
        for z in (.7, .58): bola(0.0, -.222, z, .02, mat('latao', **LATAO))
        for s in (-1, 1):
            fundir(linha((s * .13, 0, .42), (s * .14, -.01, .1), .12, .075) + [(s * .14, -.07, .05, .085, .13, .05)], lambda x, y, z: 'preto')
            if braco == 'aceno' and s == 1: p = [(s * .2, 0, 1.08, .08), (s * .38, -.06, 1.04, .072), (s * .47, -.1, 1.3, .06)]
            elif braco == 'mesa': p = [(s * .2, 0, 1.08, .08), (s * .32, -.1, .84, .075), (s * .19, -.3, .78, .06)]
            else: p = [(s * .2, 0, 1.08, .08), (s * .3, -.02, .86, .075), (s * .28, -.12, .62, .06)]
            fundir(curva(p, 18), lambda x, y, z: 'verde2'); a = p[-1]; bola(a[0], a[1] - .015, a[2] + (.05 if a[2] > 1.2 else -.02), .078, mat('preto', **FELTRO))
    if 'cauda' in partes:
        fundir(curva([(.1, .2, .42, .09), (.42, .3, .3, .15), (.72, .26, .5, .2), (.78, .2, .85, .18), (.7, .16, 1.12, .05)], 40), lambda x, y, z: 'branco' if z > .88 + .03 * math.sin(x * 22) else 'raposa', voxel=.011)
    if 'cabeca' in partes:
        H = 1.5
        def pinta(x, y, z):
            z -= H; ax = abs(x)
            if ax > .1 and z > .22:  # orelhas
                t = (z - .17) / .42; dentro = abs(ax - (.19 + .1 * t)) < .085 * (1 - t * 1.25)
                return 'preto' if z > .47 else ('#F0D9C0' if y < -.01 - .02 * (1 - t) and dentro else 'raposa')
            if y < .1:
                lim = -.02 - .28 * max(0, .2 - ax) - (.05 if y < -.42 else 0) + max(0, ax - .22) * .5
                if z < lim: return 'branco'
            return 'raposa'
        b = [(0, 0, H, .34, .29, .27), (-.2, -.06, H - .09, .19, .18, .15), (.2, -.06, H - .09, .19, .18, .15)]
        b += linha((0, -.2, H - .08), (0, -.56, H - .12), .145, .07, 10)
        for s in (-1, 1):
            for k in range(13):
                t = k / 12; r = .15 * (1 - t) + .016; b.append((s * (.19 + .1 * t), .02 + .02 * t, H + .17 + .42 * t, r, r * .45 + .015, r * .7 + .01))
            for k in range(6): b.append((s * (.3 + .09 * k / 5), -.02, H - .1 - .05 * k / 5, .1 - .014 * k, .1 - .014 * k, .07 - .009 * k))  # tufo da bochecha
        fundir(b, pinta, voxel=.01, suave=9)
        bola(0, -.63, H - .1, .052, mat('preto', .2), (1.15, .8, .85))
        for s in (-1, 1):
            if olho == 'aberto':
                bola(s * .135, -.262, H + .045, .05, mat('#17100E', .08), (1, .6, 1.12)); bola(s * .135 + .015, -.293, H + .066, .013, mat('branco', brilho=1.2))
            else:
                g = 1 if olho == 'feliz' else -1
                fio([(s * .135 + .062 * math.cos(a), -.288 + .02 * abs(math.cos(a)), H + .035 + g * .035 * math.sin(a)) for a in [i * math.pi / 10 for i in range(11)]], .012, mat('#17100E', .3))
            if oculos: anel(s * .135, -.345, H + .055, .092, .011, mat('latao', **LATAO)); fio([(s * .226, -.34, H + .07), (s * .285, -.13, H + .09)], .009, mat('latao', **LATAO))
        if oculos: fio([(-.046, -.348, H + .075), (0, -.356, H + .098), (.046, -.348, H + .075)], .01, mat('latao', **LATAO))


def busto(cor, gola='branco', gravata=None):
    """ombros vestidos dos ajudantes, do peito para cima"""
    fundir([(0, .02, .74, .27, .22, .36), (0, .02, 1.02, .23, .19, .26), (-.24, 0, .9, .11, .11, .26), (.24, 0, .9, .11, .11, .26)], lambda x, y, z: cor)
    fundir([(0, -.09, 1.1, .13, .12, .18), (0, -.15, .96, .07, .08, .17)], lambda x, y, z: gola, suave=5)
    if gravata: chapa([(-.035, 1.13), (.035, 1.13), (.022, 1.08), (.05, .84), (0, .78), (-.05, .84), (-.022, 1.08)], -.275, .03, mat(gravata, **FELTRO))


def olhos(x, y, z, r=.046):
    for s in (-1, 1): bola(s * x, y, z, r, mat('#17100E', .08), (1, .6, 1.12)); bola(s * x + .014, y - .029, z + .02, .012, mat('branco', brilho=1.2))


def lebre():
    """Tino, o aprendiz: lebre-europeia, orelhas compridas de ponta preta, avental de trabalho azul"""
    H = 1.46; busto('azul2', 'branco', 'ouro')
    def pinta(x, y, z):
        z -= H; ax = abs(x)
        if z > .24:
            t = (z - .2) / .72; return '#2A1E18' if t > .84 else ('#E8B9A0' if y < .055 + .06 * t and abs(ax - (.1 + .13 * t)) < .05 * math.sin(math.pi * min(1, .12 + t)) else '#A9794E')
        if y < -.12 and z < -.05 and ax < .15 - (z + .05) * .2: return 'branco'
        if y < 0 and ((ax - .16) / .1) ** 2 + ((z - .05) / .095) ** 2 < 1: return '#E9D5B5'
        return '#A9794E' if z > -.16 else '#D9C09A'
    b = [(0, 0, H, .27, .26, .27), (0, -.16, H - .07, .16, .19, .15), (-.1, -.2, H - .1, .1, .12, .09), (.1, -.2, H - .1, .1, .12, .09)]
    for s in (-1, 1):
        for k in range(16): t = k / 15; b.append((s * (.1 + .13 * t), .05 + .06 * t, H + .2 + .72 * t, .035 + .05 * math.sin(math.pi * min(1, .15 + t * .82)), .03, .06))
    fundir(b, pinta, voxel=.011, suave=7); olhos(.165, -.2, H + .05, .055)
    bola(0, -.345, H - .02, .034, mat('#C9826E', .4), (1.2, .7, .8)); fio([(0, -.345, H - .05), (0, -.34, H - .1), (.05, -.325, H - .13)], .007, mat('grafite')); fio([(0, -.34, H - .1), (-.05, -.325, H - .13)], .007, mat('grafite'))
    for s in (-1, 1):
        for k in range(3): fio([(s * .09, -.3, H - .08 - k * .02), (s * .3, -.3, H - .04 - k * .05)], .003, mat('branco'))


def texuga():
    """Vera, a mentora: texugo-europeu, focinho listrado, casaco cobre"""
    H = 1.46; busto('cobre', 'creme', 'verde')
    def pinta(x, y, z):
        z -= H; ax = abs(x)
        if ax > .19 and z > .17: return 'branco' if z > .27 else '#231B1A'
        meio = .045 + max(0, .1 - y) * .02
        if y < .22 and z < -.13: return 'branco'
        if y < .2: return 'branco' if ax < meio else '#231B1A' if ax < .185 + max(0, y + .1) * .3 else 'branco'
        return '#8B8680'
    b = [(0, 0, H, .32, .28, .25), (-.17, -.05, H - .08, .18, .19, .15), (.17, -.05, H - .08, .18, .19, .15)] + linha((0, -.18, H - .08), (0, -.46, H - .11), .145, .082, 9) + [(s * .24, .04, H + .22, .075, .05, .075) for s in (-1, 1)]
    fundir(b, pinta, voxel=.011, suave=7); [bola(s * .125, -.262, H + .03, .052, mat('creme', .5), (1, .45, 1)) for s in (-1, 1)]; olhos(.125, -.275, H + .03, .04); bola(0, -.545, H - .08, .055, mat('preto', .2), (1.2, .8, .8))
    for s in (-1, 1): (anel(s * .125, -.345, H + .045, .085, .011, mat('latao', **LATAO)), fio([(s * .21, -.34, H + .06), (s * .265, -.14, H + .08)], .009, mat('latao', **LATAO)))
    fio([(-.043, -.348, H + .065), (0, -.356, H + .09), (.043, -.348, H + .065)], .011, mat('latao', **LATAO))


def cervo():
    """o Comitê: veado-vermelho de galhada, paletó azul-escuro"""
    H = 1.5; busto('azul', 'branco', 'vermelho')
    fundir([(0, .02, 1.22, .13, .13, .2)], lambda x, y, z: '#9A5B34')
    def pinta(x, y, z):
        z -= H; ax = abs(x)
        if ax > .24: return '#F0D9C0' if y < .02 and ax < .46 else '#7E4526'
        if y < -.4: return '#EAD3B4' if z < -.1 else '#7E4526'
        if y < -.1 and ((ax - .12) / .1) ** 2 + ((z - .04) / .095) ** 2 < 1: return '#E9CDAA'
        return '#EAD3B4' if z < -.17 else '#A8633A'
    b = [(0, 0, H, .22, .23, .23), (0, .02, H - .1, .19, .2, .17)] + linha((0, -.12, H - .03), (0, -.5, H - .16), .17, .1, 10)
    for s in (-1, 1): b += [(s * (.2 + .27 * k / 9), .04, H + .1 + .07 * k / 9, .05, .03, .02 + .055 * math.sin(math.pi * min(1, .15 + k / 10))) for k in range(10)]
    fundir(b, pinta, voxel=.011, suave=7); olhos(.125, -.225, H + .04, .048); bola(0, -.6, H - .13, .055, mat('preto', .2), (1.25, .7, .75))
    g = mat('#C9A87A', .7)
    for s in (-1, 1):
        fio([p[:3] for p in curva([(s * .09, .02, H + .18, 0), (s * .22, .06, H + .42, 0), (s * .4, .08, H + .62, 0), (s * .38, .08, H + .9, 0)], 24)], .024, g)
        for a, c in (((.14, .27), (.17, .46)), ((.29, .5), (.24, .7)), ((.4, .64), (.54, .8)), ((.4, .74), (.31, .88))): fio([(s * a[0], .05, H + a[1]), (s * (a[0] + c[0]) / 2 + s * .012, .03, H + (a[1] + c[1]) / 2), (s * c[0], .03, H + c[1])], .017, g)


# ---------- palco ----------
def limpa():
    _mats.clear(); bpy.ops.wm.read_factory_settings(use_empty=True)


def luz(x, y, z, forca, tam, cor='#FFE2B8', alvo=(0, 0, .8)):
    l = bpy.data.lights.new('l', 'AREA'); l.energy = forca; l.size = tam; l.color = rgb(cor)[:3]; o = bpy.data.objects.new('l', l); bpy.context.collection.objects.link(o)
    o.location = (x, y, z); o.rotation_euler = (Vector(alvo) - Vector((x, y, z))).to_track_quat('-Z', 'Y').to_euler(); return o


def ponto(x, y, z, forca, cor='#FFC980', r=.06):
    l = bpy.data.lights.new('p', 'POINT'); l.energy = forca; l.shadow_soft_size = r; l.color = rgb(cor)[:3]; o = bpy.data.objects.new('p', l); bpy.context.collection.objects.link(o); o.location = (x, y, z); return o


def camera_plana(cx, cz, larg, y=-20):
    """câmera sem perspectiva, de frente: larg = largura do quadro"""
    c = bpy.data.cameras.new('o'); c.type = 'ORTHO'; c.ortho_scale = larg; c.sensor_fit = 'HORIZONTAL'; o = bpy.data.objects.new('o', c); bpy.context.collection.objects.link(o); o.location = (cx, y, cz); o.rotation_euler = (math.pi / 2, 0, 0); bpy.context.scene.camera = o; return o


def camera(x, y, z, alvo, lente=50, foco=None, abertura=4):
    c = bpy.data.cameras.new('c'); c.lens = lente; o = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(o); o.location = (x, y, z)
    o.rotation_euler = (Vector(alvo) - o.location).to_track_quat('-Z', 'Y').to_euler()
    if foco: c.dof.use_dof = True; c.dof.focus_distance = foco; c.dof.aperture_fstop = abertura
    bpy.context.scene.camera = o; return o


def render(arq, w, h, amostras=48, transparente=False, mundo=.35, cor='#DCE6EA'):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = amostras; s.cycles.use_denoising = True; s.cycles.max_bounces = 6
    s.render.resolution_x = w; s.render.resolution_y = h; s.render.film_transparent = transparente
    s.world = s.world or bpy.data.worlds.new('w'); s.world.use_nodes = True; bg = s.world.node_tree.nodes.get('Background') or s.world.node_tree.nodes.new('ShaderNodeBackground')
    bg.inputs['Color'].default_value = rgb(cor); bg.inputs['Strength'].default_value = mundo
    s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'
    s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'; s.render.filepath = arq; bpy.ops.render.render(write_still=True)
