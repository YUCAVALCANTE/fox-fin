# Fox.fin: renderiza a maquete do Instituto Meridian em img/maquete/*.webp.
# Preparar: python3.11 -m venv /tmp/bl && /tmp/bl/bin/pip install bpy==5.0.1 pillow
# Usar:     /tmp/bl/bin/python ferramentas/arte/gerar_maquete.py [salas | 07 | fox | retratos | predio | escritorio | faixas | paredes]
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from maquete import *
import predio
from salas import monta_sala, SALAS
from PIL import Image

SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'img', 'maquete')
os.makedirs(SAIDA, exist_ok=True)
RASCUNHO = float(os.environ.get('RASCUNHO', 1))  # RASCUNHO=.5 renderiza menor, para conferir rápido


def grava(nome, w, h, amostras=64, q=80, **k):
    t = os.path.join(tempfile.gettempdir(), f'mq-{nome}.png'); render(t, int(w * RASCUNHO), int(h * RASCUNHO), int(amostras * RASCUNHO), **k)
    Image.open(t).save(os.path.join(SAIDA, nome + '.webp'), quality=q, method=6); print('ok', nome, flush=True)


def palco_bicho():
    luz(-3, -4, 4.5, 260, 2.5); luz(3.5, -3, 2.5, 70, 3, '#CFE0FF'); luz(1, 3, 4, 200, 1.5)


def fox():
    """camadas da mascote, todas no mesmo quadro (js/jogo/mascote.js anima cada uma), e a figura inteira"""
    for nome, k in (('fox-corpo', dict(partes=('corpo',), braco='aceno')), ('fox-corpo-mesa', dict(partes=('corpo',), braco='mesa')), ('fox-cauda', dict(partes=('cauda',))),
                    ('fox-cabeca', dict(partes=('cabeca',))), ('fox-pisca', dict(partes=('cabeca',), olho='fechado')), ('fox-feliz', dict(partes=('cabeca',), olho='feliz')), ('fox', dict(braco='aceno'))):
        limpa(); raposa(**k); palco_bicho(); camera_plana(.15, 1.09, 1.92); grava(nome, 600, 720, 48, 84, transparente=True, mundo=.5)


def retratos():
    for nome, f, fundo, cz, w in (('fox', raposa, 'salvia', 1.5, 1.25), ('tino', lebre, 'creme', 1.6, 1.36), ('vera', texuga, 'salvia', 1.38, 1.12), ('comite', cervo, 'creme', 1.66, 1.46)):
        limpa(); f(); caixa(0, 1.4, -1, 8, .1, 8, mat(fundo, .9), 0); palco_bicho(); camera_plana(0, cz, w); grava(f'retrato-{nome}', 320, 320, 48, 84, mundo=.5)


def predio_todo():
    limpa(); predio.fachada(); luz(-9, -16, 20, 5200, 9, '#FFE9C8', (0, 0, 8)); luz(14, -12, 6, 900, 8, '#9DBBE8', (0, 0, 8)); camera_plana(0, predio.AT / 2, predio.LT, -40); grava('predio', 1536, 1216, 40, 84, transparente=True, mundo=.3)


def escritorio():
    limpa(); random.seed(1); predio.escritorio(); predio.cam_escritorio(); grava('escritorio', 1320, 782, 48, 82, mundo=.3)
    limpa(); random.seed(1); predio.mesa_escritorio(); predio.cam_escritorio(); ponto(.1, -.6, 2.95, 30); grava('mesa', 1320, 782, 48, 84, transparente=True, mundo=.3)


def faixas():
    for t in ('caderno', 'revisao', 'certificado'): limpa(); predio.faixa(t); grava(f'faixa-{t}', 1600, 236, 48, 80, mundo=.3)


def paredes():
    for l in 'ed': limpa(); predio.parede(l); grava(f'parede-{l}', 480, 860, 48, 82, transparente=True, mundo=.4)


GRUPOS = dict(fox=fox, retratos=retratos, predio=predio_todo, escritorio=escritorio, faixas=faixas, paredes=paredes)

if __name__ == '__main__':
    alvos = sys.argv[1:] or ['salas', *GRUPOS]
    if 'salas' in alvos: alvos = [a for a in alvos if a != 'salas'] + list(SALAS)
    for a in alvos:
        if a in SALAS: monta_sala(a); grava(f'sala-{a}', 800, 540, 40, mundo=.25)
        else: GRUPOS[a]()
