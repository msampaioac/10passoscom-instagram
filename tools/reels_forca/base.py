"""Apoio da série "A força do Brasil": avatar no canto (canto.py) com recortes no estilo de jornal."""
import sys
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path[:0] = [str(AQUI), str(AQUI.parent / "reels_dores")]
from kit import *
import canto
from canto import quadro, etiqueta, balao
from dados import R as ROTEIROS, CTA

def recorte(n, j, y=205):
    """Recorte j do roteiro n (recortes/NN_j.webp), centralizado, com o topo em y."""
    r = Image.open(AQUI / "recortes" / f"{n:02d}_{j}.webp").convert("RGBA"); im, _ = camada()
    im.paste(r, ((W - r.width) // 2, y)); return im
def conta(y, linhas, resultado, exemplo=True):
    """Cartão claro com uma conta de exemplo."""
    im, d = camada(); h = 150 + 84 * len(linhas) + (56 if exemplo else 0); cartao(d, (80, y, 1000, y + h), fill=TXT, r=30)
    for i, (a, b) in enumerate(linhas):
        texto(d, 126, y + 66 + i * 84, a, 52, NAVY, b=False, anchor="lm"); texto(d, 954, y + 66 + i * 84, b, 58, NAVY, anchor="rm")
    z = y + 36 + 84 * len(linhas); cartao(d, (106, z, 974, z + 96), fill=AMB, r=22); texto(d, 540, z + 48, resultado, 58, NAVY)
    if exemplo: texto(d, 540, z + 132, "Exemplo ilustrativo", 40, NAVY, b=False)
    return im
def desce(camada_, dy):
    """A mesma camada, dy pixels mais abaixo (para não cobrir rostos)."""
    im, _ = camada(); im.paste(camada_, (0, dy)); return im
