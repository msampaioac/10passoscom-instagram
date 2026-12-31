"""Formato "avatar no canto": avatar sem fundo, pequeno, no canto inferior
esquerdo, com vídeos e fotos em tela cheia ao fundo.

Entrada na pasta de trabalho: a.webm (gravação do HeyGen com transparência),
a.srt, v/<id>.mp4 (vídeos do Pexels) e ph/L<id>.jpg (fotos do Pexels).

  python reel_NN.py PASTA fundo        gera a.mp4 (fundos + avatar + áudio)
  python reel_NN.py PASTA folha ...    conferência, como nos outros Reels
  python reel_NN.py PASTA video ...    vídeo final

Cada cena leva fundo=("v", id, início_s, foco_x) ou ("f", id, foco_x, foco_y).
"""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageChops, ImageDraw, ImageFilter
from kit import AMB, FPS, H, NAVY, TXT, W, Foto, Reel, camada, cartao, fonte, texto

ESCALA, AV_X, TOPO = .62, -70, 540      # tamanho, posição e corte acima da cabeça
AW, AH = round(1080 * ESCALA), round((1920 - TOPO) * ESCALA)

def quadro(y, linhas, num=None, tam=62):
    """Cartão marinho com o texto principal da cena."""
    im, d = camada(); h = 60 + 80 * len(linhas); cartao(d, (80, y, 1000, y + h), fill=(16, 39, 55, 236), r=30)
    if num: d.ellipse((112, y + h // 2 - 54, 220, y + h // 2 + 54), fill=AMB); texto(d, 166, y + h // 2, num, 66, NAVY)
    for i, s in enumerate(linhas):
        c = AMB if i else TXT
        if num: texto(d, 252, y + 70 + i * 80, s, tam, c, anchor="lm")
        else: texto(d, 540, y + 70 + i * 80, s, tam, c)
    return im
def etiqueta(y, s, fill=AMB, cor=NAVY, tam=54):
    im, d = camada(); w = d.textlength(s, font=fonte(tam)) / 2 + 50
    cartao(d, (540 - w, y - 56, 540 + w, y + 56), fill=fill, r=26); texto(d, 540, y, s, tam, cor); return im
def balao(y, linhas):
    """Balão de conversa claro."""
    im, d = camada(); h = 60 + 78 * len(linhas); cartao(d, (110, y, 970, y + h), fill=TXT, r=36)
    d.polygon([(200, y + h - 4), (300, y + h - 4), (200, y + h + 56)], fill=TXT)
    for i, s in enumerate(linhas): texto(d, 160, y + 69 + i * 78, s, 58, NAVY, anchor="lm")
    return im

def preparar(pasta):
    """a.mp4 provisório, só com o áudio, para calcular os tempos."""
    if not os.path.exists(f"{pasta}/som.m4a"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{pasta}/a.webm", "-vn", "-c:a", "aac", "-b:a", "192k",
                        "-ar", "48000", f"{pasta}/som.m4a"], check=True)
    if not os.path.exists(f"{pasta}/a.mp4"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{pasta}/som.m4a", "-c", "copy", f"{pasta}/a.mp4"], check=True)

def _sombra():
    m = Image.new("L", (1, H))
    for y in range(H):
        m.putpixel((0, y), int(255 * max(.10, .5 * (1 - y / 560), .9 * min(1, (y - 1330) / 460))))
    return m.resize((W, H))

def _borda():
    """Suaviza o lado direito, onde a gravação corta o braço."""
    m = Image.new("L", (AW, 1), 255)
    for i in range(70): m.putpixel((AW - 1 - i, 0), int(255 * i / 70))
    return m.resize((AW, AH))

MANCHA = None   # (x0, y0, x1, y1) na gravação 1080x1920: apaga sombra de mão na camiseta preta
def _limpar(im):
    """Leva os tons escuros da região ao preto da camiseta. Mãos de verdade, bem mais claras, ficam iguais."""
    m = Image.new("L", im.size); d = ImageDraw.Draw(m); x0, y0, x1, y1 = MANCHA
    d.rounded_rectangle([round(x0 * ESCALA), round((y0 - TOPO) * ESCALA), round(x1 * ESCALA), round((y1 - TOPO) * ESCALA)], 40, fill=255)
    return m.filter(ImageFilter.GaussianBlur(14))
def _tom(v, a=58):
    b = a + 37; return v if v <= 22 or v >= b else 22 if v <= a else round(22 + (v - a) * (b - 22) / 37)

TRONCO = None   # dict(trechos=[(ini, fim)], limpo=(ini, fim)): troca o tronco nos trechos com defeito nas mãos
class Tronco:
    """Cobre o peito e os braços, nos trechos com defeito, com o mesmo tronco de um trecho sem mãos da gravação.
    Cada quadro é alinhado pelos ombros; rosto, voz e boca não mudam."""
    def __init__(self, pasta):
        import numpy as np
        self.np = np; a, b = TRONCO["limpo"]; self.n = int((b - a) * FPS); self.pasta = pasta
        r = self._ler(a, self.n); self.d = np.frombuffer(r, np.uint8).reshape(-1, AH, AW, 4); self.n = len(self.d)
        x = np.abs(np.arange(AW) / ESCALA - 540)[None]; y = (np.arange(AH) / ESCALA + TOPO)[:, None]
        borda = 1205 + 95 * np.clip((230 - x) / 70, 0, 1)
        self.m = np.clip((y - borda) / 30, 0, 1).astype(np.float32)
        f = lambda v: round((v - TOPO) * ESCALA)
        self.faixa = slice(f(1080), f(1270)); self.ref = [self._perfil(q) for q in self.d]
        self.desl = {}
        for ini, fim in TRONCO["trechos"]:
            i0, i1 = round(ini * FPS), round(fim * FPS)
            t = np.frombuffer(self._ler(i0 / FPS, i1 - i0), np.uint8).reshape(-1, AH, AW, 4)
            v = np.array([self._casar(self._perfil(q), self.ref[self._idx(i0 + k)]) for k, q in enumerate(t)], float)
            v = np.stack([np.convolve(np.pad(v[:, c], 3, "edge"), np.ones(7) / 7, "valid") for c in (0, 1)], 1)
            for k in range(len(t)): self.desl[i0 + k] = (*np.rint(v[k]).astype(int), min(1, (k + 1) / 8, (len(t) - k) / 8))
    def _ler(self, t, qtd):
        return _pipe(["-c:v", "libvpx-vp9", "-ss", str(max(0, t - .001)), "-i", f"{self.pasta}/a.webm"],
                     f"crop=1080:{1920 - TOPO}:0:{TOPO},scale={AW}:{AH}:flags=lanczos,format=rgba", qtd, "rgba").read()
    def _idx(self, n):
        k = n % (2 * self.n - 2); return k if k < self.n else 2 * self.n - 2 - k
    def _perfil(self, q):
        return q[self.faixa, :, 3].astype(self.np.float32)          # contorno dos ombros
    def _casar(self, a, b, r=14):
        np = self.np; e = lambda dy, dx: np.abs(a[r:-r:2, r:-r:2] - b[r - dy:b.shape[0] - r - dy:2, r - dx:b.shape[1] - r - dx:2]).mean()
        m = (0, 0)
        for passo in (4, 2, 1):
            m = min(((m[0] + i * passo, m[1] + j * passo) for i in range(-2, 3) for j in range(-2, 3)
                     if abs(m[0] + i * passo) <= r and abs(m[1] + j * passo) <= r), key=lambda v: e(*v))
        return m
    def aplicar(self, im, n):
        if n not in self.desl: return im
        np = self.np; dy, dx, f = self.desl[n]; d = self.d[self._idx(n)]
        yy = np.clip(np.arange(AH) - dy, 0, AH - 1); xx = np.clip(np.arange(AW) - dx, 0, AW - 1); d = d[yy][:, xx]
        m = (self.m * f)[..., None]; q = np.asarray(im)
        return Image.fromarray((q * (1 - m) + d * m + .5).astype(np.uint8), "RGBA")
_tronco = None

def _pipe(args, vf, qtd, pix):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "2", *args, "-vf", vf, "-frames:v", str(qtd),
                             "-f", "rawvideo", "-pix_fmt", pix, "-"], stdout=subprocess.PIPE).stdout

def _cena(pasta, k, cena, a, b, m=None):
    """m: quadro de a.webm em que a cena começa, quando o avatar foi gravado só em parte."""
    m = a if m is None else m
    tipo, pid, p, q = cena["fundo"]; som, bor = _sombra(), _borda(); escuro = Image.new("RGB", (W, H), (8, 20, 29))
    av = _pipe(["-c:v", "libvpx-vp9", "-ss", str(max(0, m / FPS - .001)), "-i", f"{pasta}/a.webm"],
               f"crop=1080:{1920 - TOPO}:0:{TOPO},scale={AW}:{AH}:flags=lanczos,format=rgba", b - a, "rgba")
    if tipo == "v":
        bg = _pipe(["-ss", str(p), "-i", f"{pasta}/v/{pid}.mp4"], f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:"
                   f"flags=lanczos,crop={W}:{H}:(iw-{W})*{q}:(ih-{H})/2,format=rgb24", b - a, "rgb24")
    else: foto = Foto(f"{pasta}/ph/L{pid}.jpg", (0, 0, W, H), (p, q)); foto.m = Image.new("L", (W, H), 255)
    limpa = _limpar(Image.new("L", (AW, AH))) if MANCHA else None; tons = [_tom(v, a) for a in (80, 58, 58) for v in range(256)]  # a sombra é avermelhada
    w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "-", "-c:v", "libx264", "-threads", "2", "-preset", "veryfast", "-crf", "11", "-vf",
        "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
        "-color_trc", "bt709", f"{pasta}/b{k}.mp4"], stdin=subprocess.PIPE)
    for n in range(b - a):
        if tipo == "v":
            r = bg.read(W * H * 3); assert len(r) == W * H * 3, f"vídeo {pid} curto demais: {n} de {b - a}"
            c = Image.frombytes("RGB", (W, H), r)
        else: c = Image.new("RGB", (W, H)); foto.desenhar(c, n / (b - a))
        c.paste(escuro, (0, 0), som)
        r = av.read(AW * AH * 4); assert len(r) == AW * AH * 4, ("avatar", k, n)
        i = Image.frombytes("RGBA", (AW, AH), r)
        if _tronco: i = _tronco.aplicar(i, m + n)
        rosto = i.convert("RGB")
        if limpa: rosto.paste(rosto.point(tons), (0, 0), limpa)
        c.paste(rosto, (AV_X, H - AH), ImageChops.multiply(i.getchannel("A"), bor)); w.stdin.write(c.tobytes())
    w.stdin.close(); assert w.wait() == 0

def fundo(pasta, cenas, dur):
    global _tronco
    if TRONCO: _tronco = Tronco(pasta)
    n = int(dur * FPS); q = [round(c["ini"] * FPS) for c in cenas] + [n]
    with ThreadPoolExecutor(4) as ex: list(ex.map(lambda k: _cena(pasta, k, cenas[k], q[k], q[k + 1]), range(len(cenas))))
    with open(f"{pasta}/b.txt", "w") as f: f.write("".join(f"file b{k}.mp4\n" for k in range(len(cenas))))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", f"{pasta}/b.txt", "-i", f"{pasta}/som.m4a", "-map", "0:v",
                    "-map", "1:a", "-c", "copy", f"{pasta}/novo.mp4"], check=True)
    os.replace(f"{pasta}/novo.mp4", f"{pasta}/a.mp4"); print("a.mp4 pronto:", n, "quadros")

def rodar(pasta, cenas, caps, dur):
    for c in cenas: c["av"] = 1; c["ini"] = round(c["ini"] * FPS) / FPS  # corte do texto no mesmo quadro do fundo
    if sys.argv[2] == "fundo": return fundo(pasta, cenas, dur)
    r = Reel(pasta, cenas, caps, dur); r.passagem = False; r.rodar()
