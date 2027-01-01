"""Cenas com o lobo (lobo.py): tela cheia ou no canto inferior esquerdo, sobre fotos escurecidas de sombrio.py.

fundo=("l", zoom_ini, zoom_fim, (x, y), tela_y): lobo em tela cheia; o ponto (x, y) da imagem fica em (540, tela_y).
fundo=("f", foto, x, y): foto com o lobo no canto; c["esc"] muda o tamanho.
"""
import wave
import cv2
import numpy as np
import sombrio as S
from lobo import Lobo, _s
from voz import *
def abertura(pasta, n):
    """Abertura da boca por quadro: volume da voz e quanto a vogal é aberta (energia de 500 a 1100 Hz contra 150 a 400 Hz)."""
    with wave.open(f"{pasta}/voz.wav") as f: sr = f.getframerate(); x = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32)
    p = sr // FPS; jan = np.hanning(2 * p); fr = np.fft.rfftfreq(2 * p, 1 / sr); x = np.concatenate([np.zeros(p // 2), x, np.zeros(3 * p)])
    vol, ab = np.zeros(n), np.zeros(n)
    for i in range(n):
        q = x[i * p:(i + 2) * p]
        if len(q) < 2 * p: continue
        e = np.abs(np.fft.rfft(q * jan)) ** 2; a = e[(fr > 500) & (fr < 1100)].sum(); b = e[(fr > 150) & (fr < 400)].sum()
        vol[i] = np.sqrt(e[(fr > 150) & (fr < 4000)].sum()); ab[i] = a / (a + b + 1)
    vol = np.clip(vol / np.percentile(vol, 90), 0, 1.1); o = np.argsort(np.argsort(ab)) / n
    r = vol ** .75 * (.42 + .58 * o); alvo = np.where(r < .10, 0, .17 + .72 * r); s = np.zeros(n); v = 0
    for i in range(n): v += np.clip(alvo[i] - v, -.26, .30); s[i] = v
    k = np.convolve(np.pad(s, 1, "edge"), (.2, .6, .2), "valid"); return np.where(s > .16, np.maximum(k, .165), np.where(s < .02, 0, s)).clip(0, .92)
def _quadros(pasta, c, a, b):
    P, E = BOCA; L = Lobo(pasta); tipo = c["fundo"][0]; fumo = S._nevoa(a % 97)
    if tipo == "f":
        _, pid, px, py = c["fundo"]; foto = Foto(f"{pasta}/ph/L{pid}.jpg", (0, 0, W, H), (px, py)); foto.m = Image.new("L", (W, H), 255)
        esc = c.get("esc", .56); corte = 60 if esc > .52 else 0; aw, ah = round(W * esc), round((H - corte) * esc); cx = -44
        bor = np.clip((aw - np.arange(aw)) / 70, 0, 1)[None, :, None]
    for n in range(a, b):
        u = (n - a) / max(1, b - a); t = n / FPS; r = L.quadro(t, P[n], E[n])
        f = np.roll(fumo, int(t * 16) % 540, 1); f = cv2.resize(f, (W, H), interpolation=cv2.INTER_LINEAR)[..., None] * (.25 + .75 * S._YY / H)[..., None]
        if tipo == "l":
            _, z0, z1, (ex, ey), ty = c["fundo"]; z = z0 + (z1 - z0) * (u * u * (3 - 2 * u))
            r[..., :3] += f * .22 * np.array((70, 110, 170), np.float32) * (1 - .8 * r[..., 3:] / 255)
            x = cv2.warpAffine(r[..., :3], np.float32([[z, 0, 540 - z * ex], [0, z, ty - z * ey]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            x *= 1.12
        else:
            im = Image.new("RGB", (W, H)); foto.desenhar(im, u); x = S._noir(np.asarray(im)) * S._VIN * 1.12 + f * .10 * np.array((95, 120, 155), np.float32)
        x = x * (1 - .8 * S._BASE) + np.array((6, 12, 18), np.float32) * .8 * S._BASE
        if tipo == "f":
            r = cv2.resize(r.clip(0, 255)[corte:], (aw, ah), interpolation=cv2.INTER_AREA); al = r[..., 3:] / 255 * bor
            halo = cv2.GaussianBlur(al[..., 0], (0, 0), 22)[..., None] * bor; z = x[H - ah:, :aw + cx]; r, al, halo = r[:, -cx:], al[:, -cx:], halo[:, -cx:]
            z[:] = z * (1 - .5 * halo) + halo * np.array((16, 34, 60), np.float32); z[:] = z * (1 - al) + r[..., :3] * al * 1.18
        if a and n - a < 3 and not c.get("seco"): x = x * (.35, .65, .9)[n - a]
        yield x.clip(0, 255).astype(np.uint8)
S._quadros = _quadros; BOCA = None
def ligar(pasta, dur):
    global BOCA; n = round(dur * FPS) + 3; BOCA = abertura(pasta, n), S.envelope(pasta, n)[1]
def fundo(pasta, cenas, dur, so=None):
    """Como canto.fundo, mas em processos separados; so = lista de cenas a refazer."""
    from multiprocessing import get_context
    n = int(dur * FPS); q = [round(c["ini"] * FPS) for c in cenas] + [n]; ks = sorted(so or range(len(cenas)), key=lambda k: q[k] - q[k + 1])
    with get_context("fork").Pool(4) as p: p.starmap(S._cena, [(pasta, k, cenas[k], q[k], q[k + 1]) for k in ks], 1)
    with open(f"{pasta}/b.txt", "w") as f: f.write("".join(f"file b{k}.mp4\n" for k in range(len(cenas))))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", f"{pasta}/b.txt", "-i", f"{pasta}/som.m4a", "-map", "0:v",
                    "-map", "1:a", "-c", "copy", f"{pasta}/novo.mp4"], check=True); os.replace(f"{pasta}/novo.mp4", f"{pasta}/a.mp4")
