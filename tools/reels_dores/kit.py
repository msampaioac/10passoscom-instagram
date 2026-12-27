"""Kit de montagem dos Reels da série "Dores do MEI".

Cada Reel tem um arquivo reel_NN.py com a fala, as legendas e as cenas.
Entrada (pasta de trabalho, fora do repositório): a.mp4 (gravação), a.srt
(legenda do HeyGen) e ph/L<id>.jpg (fotos do Pexels).

  python reel_NN.py PASTA folha 1,5,9 saida.jpg    quadros para conferir
  python reel_NN.py PASTA video saida.mp4          vídeo final

Se trechos do avatar forem regravados com o mesmo áudio, salvar tudo em
troca.mp4 e informar no reel_NN.py, para cada trecho, TROCA=[(quadro_inicial,
quadro_final, quadro_em_troca), ...]; o áudio continua o de a.mp4.
"""
import bisect, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import render_reels_caption as R
from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H, FPS = 1080, 1920, 25
NAVY = (16, 39, 55); TXT = (244, 247, 243); AMB = (255, 182, 0)
RED = (121, 9, 9); CARD = (27, 58, 79); LINE = (64, 98, 120)
CFG, COL = R.settings()
CFG.update(centro_y_px=1560, baseline_global_px=1585)  # decisão do Marcelo para esta série
FONT = R.load_font(CFG)
BOLD = next(str(p) for p in R.FONTS if Path(p).is_file())
REG = BOLD.replace("-Bold", "-Regular")

# ---------- desenho ----------
def fonte(s, b=True): return ImageFont.truetype(BOLD if b else REG, s)
def camada():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)
def texto(d, x, y, s, size, fill=TXT, b=True, anchor="mm"):
    d.text((x, y), s, font=fonte(size, b), fill=fill, anchor=anchor)
def cartao(d, box, fill=CARD, outline=None, w=4, r=28):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=w)
def seta(d, x, y1, y2, c=AMB):
    d.line((x, y1, x, y2 - 24), fill=c, width=12)
    d.polygon([(x - 30, y2 - 32), (x + 30, y2 - 32), (x, y2)], fill=c)
def visto(d, x, y, c=AMB):
    d.line([(x - 22, y), (x - 5, y + 18), (x + 26, y - 22)], fill=c, width=11, joint="curve")
def titulo(linhas, num=None, y=250):
    im, d = camada()
    if num:
        d.ellipse((90, y - 6, 210, y + 114), fill=AMB); texto(d, 150, y + 55, num, 76, NAVY)
        for i, s in enumerate(linhas): texto(d, 240, y + 22 + i * 72, s, 64, anchor="lm")
    else:
        for i, s in enumerate(linhas): texto(d, 540, y + 22 + i * 80, s, 70)
    return im
def faixa(linhas, num=None):
    """Título sobre o avatar, acima da cabeça."""
    im, d = camada(); cartao(d, (110, 214, 970, 384), fill=(16, 39, 55, 232), r=26)
    if num:
        d.ellipse((136, 249, 236, 349), fill=AMB); texto(d, 186, 299, num, 62, NAVY)
    for i, s in enumerate(linhas):
        c = AMB if i else TXT
        if num: texto(d, 262, 266 + i * 68, s, 56, c, anchor="lm")
        else: texto(d, 540, 266 + i * 68, s, 56, c)
    return im
def siga():
    im, d = camada(); cartao(d, (150, 234, 930, 364), fill=RED, r=26)
    texto(d, 540, 299, "Siga @10passoscom", 62); return im
def exemplo(y):
    im, d = camada(); texto(d, 540, y, "Exemplo ilustrativo", 40, b=False); return im

class Foto:
    def __init__(self, arq, box, foco=(.5, .5)):
        im = ImageOps.exif_transpose(Image.open(arq)).convert("RGB")
        self.box = box; w, h = box[2] - box[0], box[3] - box[1]; r = w / h
        cw = min(im.width, im.height * r); ch = cw / r
        x = max(0, min(im.width - cw, foco[0] * im.width - cw / 2))
        y = max(0, min(im.height - ch, foco[1] * im.height - ch / 2))
        self.im = im.crop((int(x), int(y), int(x + cw), int(y + ch))); self.w, self.h = w, h
        self.m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(self.m).rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=255)
    def desenhar(self, c, p):
        z = 1 + .045 * p; iw, ih = self.im.size; a, b = iw / z, ih / z
        c.paste(self.im.resize((self.w, self.h), Image.BILINEAR,
                box=((iw - a) / 2, (ih - b) / 2, (iw + a) / 2, (ih + b) / 2)), self.box[:2], self.m)

# ---------- tempos ----------
def _norm(s): return re.sub(r"[^\wà-ÿ]", "", s.lower())
class Tempos:
    """Tempo de cada palavra: SRT do HeyGen, corrigido pelas pausas do áudio.
    Dentro de cada bloco do SRT o tempo é estimado pelo tamanho da palavra."""
    def __init__(self, fala, pasta, ancoras=()):
        self.w = fala.split()
        seg = lambda s: sum(float(x) * m for x, m in zip(s.replace(",", ".").split(":"), (3600, 60, 1)))
        log = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{pasta}/a.mp4", "-vn", "-af",
              "silencedetect=-38dB:0.18", "-f", "null", "-"], capture_output=True, text=True).stderr
        self.pausas = list(zip([float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)],
                               [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]))
        self.dur = float(re.search(r"Duration: 00:00:([\d.]+)", log)[1])
        blocos = [b.split("\n") for b in open(f"{pasta}/a.srt", encoding="utf-8").read()
                  .replace("\r", "").strip().split("\n\n")]
        A = {}; fim = {}; k = 0
        for b in blocos:
            s, e = [seg(x) for x in b[1].split(" --> ")]; ws = " ".join(b[2:]).split()
            if [_norm(x) for x in ws] != [_norm(x) for x in self.w[k:k + len(ws)]]:
                print("SRT difere da fala:", ws, self.w[k:k + len(ws)])
            c = [q[1] for q in self.pausas if s - .05 <= q[1] <= s + .25]
            A[k] = c[0] if c else s; k += len(ws); fim[k - 1] = e
        assert k == len(self.w), (k, len(self.w))
        fixas = {self.idx(frase): t for frase, t in ancoras}
        A.update(fixas); self.fim_bloco = fim; self._interpolar(A)
        # palavra depois de pontuação: começa no fim da pausa mais próxima
        for i in range(1, len(self.w)):
            if self.w[i - 1][-1] in ",.:;?!" and i not in fixas:
                q = min((p[1] for p in self.pausas), key=lambda x: abs(x - self.ini[i]))
                if abs(q - self.ini[i]) < .35: A[i] = q
        self._interpolar(A)
    def _interpolar(self, A):
        fim = self.fim_bloco; ks = sorted(A) + [len(self.w)]; self.ini = [0.] * len(self.w)
        for a, z in zip(ks, ks[1:]):
            t0 = A[a]; t1 = A[z] if z in A and (z - 1) not in fim else fim.get(z - 1, self.dur)
            p = [len(x) + 1.5 for x in self.w[a:z]]; soma = 0
            for i in range(a, z): self.ini[i] = t0 + (t1 - t0) * soma / sum(p); soma += p[i - a]
    def idx(self, frase, n=1):
        p = [_norm(x) for x in frase.split()]; W_ = [_norm(x) for x in self.w]
        r = [i for i in range(len(W_)) if W_[i:i + len(p)] == p]
        if len(r) < n: raise ValueError(f"não achei: {frase}")
        return r[n - 1]
    def __call__(self, frase, n=1): return self.ini[self.idx(frase, n)]
    def corte(self, frase, n=1):
        """Troca de cena no meio da pausa anterior à frase."""
        t = self(frase, n); q = [p for p in self.pausas if abs(p[1] - t) < .3]
        return max(q[0][1] - .2, (q[0][0] + q[0][1]) / 2) if q else t - .06

def legendas(trechos, T, tela=None):
    """trechos: 'texto do *destaque|...'. tela: {palavra falada: palavra na tela}."""
    out, k, falado = [], 0, []
    for c in trechos.replace("\n", "").split("|"):
        ws = c.split(); hl = [i for i, w in enumerate(ws) if w[0] == "*"]; ws = [w.lstrip("*") for w in ws]
        falado += ws; s = T.ini[k]; k += len(ws)
        prox = T.ini[k] if k < len(T.w) else T.dur - .06
        q = [p[0] for p in T.pausas if s < p[0] < prox - .3 and p[1] > prox - .15]
        e = min(prox, q[-1] + .12) if q else prox
        ws = [(tela or {}).get(w, w) for w in ws]
        out.append((s, e, ws) + R.caption(ws, FONT, CFG, COL, hl))
    assert falado == T.w, [x for x in zip(falado, T.w) if x[0] != x[1]][:3]
    print(len(out), "legendas; largura máx.", max(c[3].width - 46 for c in out),
          "px; menor duração %.2f s" % min(c[1] - c[0] for c in out))
    return out

# ---------- composição ----------
class Reel:
    """cenas: dicts com ini, els=[(tempo, camada)], e av=1, foto=Foto ou fixo=camada."""
    def __init__(self, pasta, cenas, caps, dur, troca=None):
        self.p, self.S, self.caps, self.troca = pasta, cenas, caps, troca
        for a, b in zip(cenas, cenas[1:] + [dict(ini=99)]): a["fim"] = b["ini"]
        self.n = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
                 "stream=nb_frames", "-of", "csv=p=0", f"{pasta}/a.mp4"], capture_output=True, text=True).stdout.strip(", \n"))
        self.cache = {}; self.passagem = True
    def quadro(self, n, av):
        t = n / FPS; i = max(k for k, s in enumerate(self.S) if s["ini"] <= t + 1e-6); s = self.S[i]
        els = [e for e in s["els"] if e[0] <= t + 1e-6]
        al = [min(1, (t - e[0] + .04) / .16) for e in els]
        prontos = tuple(k for k, a in enumerate(al) if a >= .999); c = None
        if s.get("av"): c = av.copy()
        elif s.get("foto"):
            c = Image.new("RGB", (W, H), NAVY); s["foto"].desenhar(c, (t - s["ini"]) / (s["fim"] - s["ini"]))
        if c is None:
            if (i, prontos) not in self.cache:
                b = Image.new("RGB", (W, H), NAVY)
                if s.get("fixo"): b.paste(s["fixo"], (0, 0), s["fixo"])
                for k in prontos: b.paste(els[k][1], (0, 0), els[k][1])
                self.cache = {(i, prontos): b}
            c = self.cache[(i, prontos)].copy()
        else:
            for k in prontos: c.paste(els[k][1], (0, 0), els[k][1])
        for k, a in enumerate(al):
            if k not in prontos: c.paste(els[k][1], (0, 0), els[k][1].getchannel("A").point(lambda v, a=a: int(v * a)))
        f = 0  # passagem de 0,20 s pelo fundo marinho
        if self.passagem and i and t - s["ini"] < .1: f = 1 - (t - s["ini"] + .02) / .1
        if self.passagem and s["fim"] - t <= .1: f = max(f, 1 - (s["fim"] - t - .02) / .1)
        if f > 0: c = Image.blend(c, Image.new("RGB", (W, H), NAVY), min(1, f))
        for a, b, _, tile, pos in self.caps:
            if a <= t + 1e-6 < b: c.paste(tile, pos, tile)
        return c
    def fonte_do(self, n):
        for a, b, m in self.troca or ():
            if a <= n < b: return f"{self.p}/troca.mp4", n - a + m
        return f"{self.p}/a.mp4", n
    def ler(self, n, qtd):
        arq, m = self.fonte_do(n)
        return subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "1", "-ss", str(max(0, m / FPS - .001)), "-i", arq,
               "-frames:v", str(qtd), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE).stdout
    def folha(self, tempos, saida):
        sh = Image.new("RGB", (1800, (len(tempos) + 5) // 6 * 533))
        for j, t in enumerate(tempos):
            n = min(self.n - 1, round(t * FPS)); av = Image.frombytes("RGB", (W, H), self.ler(n, 1).read())
            sh.paste(self.quadro(n, av).resize((300, 533)), (j % 6 * 300, j // 6 * 533))
        sh.save(saida)
    def parte(self, a, b, saida):
        r = self.ler(a, b - a)
        w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
            "-i", "-", "-c:v", "libx264", "-threads", "2", "-preset", "medium", "-crf", "19", "-vf",
            "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
            "-color_trc", "bt709", saida], stdin=subprocess.PIPE)
        for n in range(a, b):
            bruto = r.read(W * H * 3); assert len(bruto) == W * H * 3, n
            w.stdin.write(self.quadro(n, Image.frombytes("RGB", (W, H), bruto)).tobytes())
        w.stdin.close(); assert w.wait() == 0
    def video(self, saida):
        cortes = {0, self.n} | {round(self.n * k / 4) for k in (1, 2, 3)} | {q for t in self.troca or () for q in t[:2]}
        cortes = sorted(cortes); cmds = []
        for i, (a, b) in enumerate(zip(cortes, cortes[1:])):
            cmds.append([sys.executable, sys.argv[0], self.p, "parte", str(a), str(b), f"{self.p}/p{i}.mp4"])
        with ThreadPoolExecutor(4) as ex: list(ex.map(lambda c: subprocess.run(c, check=True, stdout=subprocess.DEVNULL), cmds))
        with open(f"{self.p}/partes.txt", "w") as f: f.write("".join(f"file p{i}.mp4\n" for i in range(len(cmds))))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", f"{self.p}/partes.txt", "-i", f"{self.p}/a.mp4",
            "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", saida], check=True)
    def rodar(self):
        print("cortes", [round(s["ini"], 2) for s in self.S]); a = sys.argv
        if a[2] == "folha": self.folha([float(x) for x in a[3].split(",")], a[4])
        elif a[2] == "parte": self.parte(int(a[3]), int(a[4]), a[5])
        else: self.video(a[3])
