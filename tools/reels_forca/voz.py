"""Reel com voz.wav + fala.json do HeyGen e fotos em tela cheia; avatar só nos trechos de AV, ou em nenhum. Desde o Reel 14.

falas(P, texto) devolve (tempos, legendas). No texto, * marca o destaque; a quebra das legendas é automática.
"""
import json, os
from base import *
import canto as K
from kit import _norm
FIM = 0.06
class TemposVoz(Tempos):
    def __init__(self, pasta, fala):
        ws = json.load(open(f"{pasta}/fala.json"))["original_words"]; self.w = fala.split()
        assert [_norm(w["text"]) for w in ws] == [_norm(w) for w in self.w]; self.ini = [w["start_time"] for w in ws]
        log = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{pasta}/voz.wav", "-af", "silencedetect=-38dB:0.12",
                              "-f", "null", "-"], capture_output=True, text=True).stderr
        self.pausas = list(zip([float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)],
                               [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]))
        self.dur = int(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                             f"{pasta}/voz.wav"], capture_output=True, text=True).stdout) * FPS) / FPS
        for i in range(1, len(self.w)):
            if self.w[i - 1][-1] in ",.:?":
                q = min((p[1] for p in self.pausas), key=lambda x: abs(x - self.ini[i]))
                if abs(q - self.ini[i]) < .4: self.ini[i] = q
SOLTAS = set("a o as os e em de do da no na com por só ou um uma que não pra se".split())
def agrupar(ws, ini, fim):
    """Quebra o texto em legendas de uma linha: respeita largura e pontuação e evita legenda rápida demais."""
    n = len(ws); st = ini + [fim]; best = [1e9] * n + [0]; nx = [0] * n
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, min(n, i + 6) + 1):
            t = [w.lstrip("*") for w in ws[i:j]]
            if any(x[-1] in ".:?!" for x in t[:-1]): break
            try:
                if R.ink(t, FONT, CFG, COL).width > CFG["largura_max_texto_px"]: break
            except ValueError: break
            c = 1 + max(0, .6 - st[j] + st[i]) ** 2 * 60 + 2 * any(x[-1] == "," for x in t[:-1]) + 1.2 * (t[-1].lower() in SOLTAS)
            if c + best[j] < best[i]: best[i] = c + best[j]; nx[i] = j
    i, g = 0, []
    while i < n: g.append(" ".join(ws[i:nx[i]])); i = nx[i]
    return "|".join(g)
def falas(P, texto):
    if not os.path.exists(f"{P}/som.m4a"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{P}/voz.wav", "-af", "loudnorm=I=-16:TP=-1.5,aresample=48000",
                        "-ac", "2", "-c:a", "aac", "-b:a", "192k", f"{P}/som.m4a"], check=True)
    canto.preparar(P); T = TemposVoz(P, texto.replace("*", ""))
    return T, legendas(agrupar(texto.split(), T.ini, T.dur), T, {"você,": "vc,"})

AZUL = (16, 39, 55, 240); VERM = (121, 9, 9, 244); CLARO = (150, 170, 184)
def topo(y, s, cor=AMB, tx=NAVY):
    im, d = camada(); cartao(d, (80, y, 1000, y + 96), fill=cor, r=26); texto(d, 540, y + 48, s, 52, tx); return im
def fonte_(y, s):
    im, d = camada(); w = d.textlength(s, font=fonte(34, False)) / 2 + 30
    cartao(d, (540 - w, y - 32, 540 + w, y + 32), fill=(8, 20, 29, 225), r=18); texto(d, 540, y, s, 34, b=False); return im
def placa(cx, y, s, cor=AMB, tx=NAVY, tam=50):
    im, d = camada(); w = d.textlength(s, font=fonte(tam)) / 2 + 36
    cartao(d, (cx - w, y - 50, cx + w, y + 50), fill=cor, r=24); texto(d, cx, y, s, tam, tx); return im
def lado(y, s, sub, v, fill=AZUL, tam=72):
    im, d = camada(); cartao(d, (80, y, 1000, y + 150), fill=fill, r=28)
    texto(d, 122, y + 50, s, 48, anchor="lm"); texto(d, 122, y + 106, sub, 38, b=False, anchor="lm")
    texto(d, 960, y + 75, v, tam, TXT if fill == VERM else AMB, anchor="rm"); return im
def grade(y, h, t, rodape):
    im, d = camada(); cartao(d, (80, y, 1000, y + h), fill=AZUL, r=30)
    texto(d, 540, y + 62, t, 50, AMB); texto(d, 540, y + h - 40, rodape, 34, b=False); return im
def barra(y, h, k, n, v, maximo, rotulo, valor, cor, sub):
    im, d = camada(); passo = 860 / n; cx = 110 + passo * (k + .5); base = y + h - 176; alt = (h - 360) * v / maximo
    d.rounded_rectangle((cx - passo * .3, base - alt, cx + passo * .3, base), 14, fill=cor)
    texto(d, cx, base - alt - 36, valor, 54); texto(d, cx, base + 36, rotulo, 44); texto(d, cx, base + 80, sub, 34, b=False)
    return im

AV = []   # (quadro inicial, quadro final, quadro em a.webm) dos trechos com avatar
_canto = K._cena
def _cena(pasta, k, c, a, b):
    for i, f, m in AV:
        if i <= a < f: assert b <= f, (a, b, f); return _canto(pasta, k, c, a, b, a - i + m)
    """Cena sem avatar: foto em tela cheia, com movimento lento."""
    _, pid, p, q = c["fundo"]; som = K._sombra(); escuro = Image.new("RGB", (W, H), (8, 20, 29))
    foto = Foto(f"{pasta}/ph/L{pid}.jpg", (0, 0, W, H), (p, q)); foto.m = Image.new("L", (W, H), 255)
    w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "-", "-c:v", "libx264", "-threads", "2", "-preset", "veryfast", "-crf", "11", "-vf",
        "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
        "-color_trc", "bt709", f"{pasta}/b{k}.mp4"], stdin=subprocess.PIPE)
    for n in range(b - a):
        x = Image.new("RGB", (W, H)); foto.desenhar(x, n / (b - a)); x.paste(escuro, (0, 0), som); w.stdin.write(x.tobytes())
    w.stdin.close(); assert w.wait() == 0
K._cena = _cena
