"""Personagem sombrio "o Imposto": imagem parada que fala. Olhos e boca de luz seguem o volume da voz; cabeça e corpo se movem de leve.
Não há boca de verdade nem sincronia labial: o rosto fica na sombra de propósito.

Cena com fundo=("p", "rua"|"busto"|"perto", zoom_ini, zoom_fim) usa o personagem em tela cheia;
fundo=("f", foto, x, y) usa a foto escurecida com o personagem no canto inferior esquerdo.
Pasta de trabalho: rua.png, busto.png, perto.png, recorte_verde.png (1080x1920), voz.wav, fala.json, ph/.
"""
import wave
import cv2
import numpy as np
from voz import *
cv2.setNumThreads(1)
# olhos, pescoço (eixo da cabeça), faixa em que o movimento da cabeça some, raio do olho, boca (y, meia largura)
PERS = dict(rua=dict(olhos=[(513, 349), (571, 349)], eixo=(540, 400), faixa=(390, 440), r=7, boca=None),
            busto=dict(olhos=[(467, 480), (610, 480)], eixo=(540, 600), faixa=(560, 680), r=17, boca=(560, 52)),
            perto=dict(olhos=[(417, 770), (676, 770)], eixo=(545, 1000), faixa=(900, 1120), r=30, boca=(925, 100)),
            canto=dict(olhos=[(469, 482), (609, 482)], eixo=(540, 600), faixa=(560, 680), r=17, boca=(562, 52)))
ESC, CX, CTOPO = .62, -38, 75          # personagem no canto: escala, posição e corte acima do chapéu
LUZ = np.array((255, 168, 40), np.float32)
def envelope(pasta, n):
    with wave.open(f"{pasta}/voz.wav") as f: sr = f.getframerate(); x = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32)
    p = sr // FPS; r = np.array([np.sqrt(np.mean(x[i * p:(i + 1) * p] ** 2)) if (i + 1) * p <= len(x) else 0 for i in range(n)])
    r = np.clip(r / np.percentile(r, 92), 0, 1.15) ** .8; s = np.zeros(n); v = 0
    for i in range(n): v = max(r[i], v * .62); s[i] = v
    return r, np.convolve(np.pad(s, 4, "edge"), np.ones(9) / 9, "valid")
def _suave(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
_YY, _XX = np.mgrid[0:H, 0:W].astype(np.float32)
def _piscar(t):
    d = (t + 1.3) % 4.7; return 1 - .92 * max(0, 1 - abs(d - .12) / .11)
def animar(img, k, n, E, S):
    """Um quadro do personagem: respiração, inclinação da cabeça, olhos e boca de luz."""
    c = PERS[k]; t = n / FPS; e, s = E[n], S[n]; w = 1 - _suave(*c["faixa"], _YY)
    esc = c["r"] / 17; ang = np.deg2rad(1.5 * np.sin(t * .83) + .8 * np.sin(t * 1.9 + 1)) * (.5 + .7 * s)
    dx, dy = esc * (5 * np.sin(t * .61 + 2)), esc * (9 * s - 3)
    ex, ey = c["eixo"]; ca, sa = np.cos(ang), np.sin(ang)
    X, Y = _XX - ex - dx, _YY - ey - dy
    mx = _XX + w * (ca * X + sa * Y + ex - _XX); my = _YY + w * (-sa * X + ca * Y + ey - _YY)
    my = my + (H - my) * .006 * (.5 + .5 * np.sin(t * 1.5))
    q = cv2.remap(img, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    pos = lambda x, y: (ca * (x - ex) - sa * (y - ey) + ex + dx, sa * (x - ex) + ca * (y - ey) + ey + dy)
    R = c["r"]; x0, x1, y0, y1 = int(ex - 13 * R), int(ex + 13 * R), int(c["olhos"][0][1] - 9 * R), int(c["olhos"][0][1] + 13 * R)
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    yy, xx = _YY[y0:y1, x0:x1], _XX[y0:y1, x0:x1]; g = np.zeros_like(yy); p = _piscar(t); apaga = np.ones_like(yy)
    for o in c["olhos"]:
        a, b = pos(*o); d2 = (xx - a) ** 2 + ((yy - b) * 1.15) ** 2
        g += p * (.12 + .75 * s) * (.55 * np.exp(-d2 / (2 * (R * 1.1) ** 2)) + .28 * np.exp(-d2 / (2 * (R * 3.4) ** 2)))
        apaga *= 1 - (1 - p) * np.exp(-d2 / (2 * (R * 1.5) ** 2))
    if c["boca"]:
        by, mw = c["boca"]; m = np.zeros_like(yy, np.uint8); xs = np.linspace(-1, 1, 41); rng = np.random.default_rng(n // 2)
        alt = (1 - xs ** 2) * e * mw * .17 * (.35 + .65 * rng.random(41)) + 1.2 * esc * (1 - np.abs(xs) ** 3)
        cur = by - mw * .17 * xs ** 2
        cima = [pos(ex - 2 + u * mw, v - h) for u, v, h in zip(xs, cur, alt)]; baixo = [pos(ex - 2 + u * mw, v + h) for u, v, h in zip(xs, cur, alt)]
        pol = np.array([((a - x0) * 16, (b - y0) * 16) for a, b in cima + baixo[::-1]], np.int32)
        cv2.fillPoly(m, [pol], 255, cv2.LINE_AA, 4); m = m.astype(np.float32) / 255; forca = .25 + .75 * min(1, s * 1.3)
        g += forca * (.8 * m + .9 * cv2.GaussianBlur(m, (0, 0), 7 * esc))
    r = q[y0:y1, x0:x1, :3]; r *= apaga[..., None]; r += g[..., None] * LUZ
    nucleo = np.clip(g - .75, 0, 1)[..., None]; r += nucleo * np.array((0, 60, 110), np.float32)
    if q.shape[2] == 4: q[y0:y1, x0:x1, 3] = np.maximum(q[y0:y1, x0:x1, 3], np.clip(g, 0, 1) * q[y0:y1, x0:x1, 3])
    return q
def _nevoa(sem):
    """Fumaça que se repete na horizontal, em baixa resolução."""
    rng = np.random.default_rng(sem); a = np.zeros((480, 540), np.float32)
    for k, p in ((4, 1), (8, .6), (16, .35), (32, .2)):
        b = rng.random((k, k), np.float32); b = np.concatenate([b, b[:, :1]], 1); b = np.concatenate([b, b[:1]], 0)
        a += p * cv2.resize(b, (541, 481), interpolation=cv2.INTER_CUBIC)[:480, :540]
    return np.clip((a - a.mean()) / a.std() * .35 + .15, 0, 1)
def _recorte(pasta):
    q = np.asarray(Image.open(f"{pasta}/recorte_verde.png").convert("RGB")).astype(np.float32); g = q[..., 1] - np.maximum(q[..., 0], q[..., 2])
    a = 1 - np.clip(g / 255, 0, 1); a = np.clip((a - .06) / .9, 0, 1); q[..., 1] = np.minimum(q[..., 1], np.maximum(q[..., 0], q[..., 2]))
    return np.dstack([q / np.maximum(a, .25)[..., None].clip(None, 1), a * 255]).clip(0, 255).astype(np.uint8)
def _noir(q):
    """Foto em tom noturno, sem apagar o assunto."""
    c = q.astype(np.float32) / 255; g = c @ np.array((.3, .59, .11), np.float32); c = .42 * c + .58 * g[..., None]
    c = np.clip((c - .5) * 1.15 + .47, 0, 1) ** 1.25; return c * np.array((.62, .70, .84), np.float32) * 255
_VIN = (1 - .62 * np.clip((((_XX - 540) / 760) ** 2 + ((_YY - 900) / 1150) ** 2), 0, 1))[..., None]
_BASE = np.asarray(K._sombra(), np.float32)[..., None] / 255
def _quadros(pasta, c, a, b):
    E, S = ENV; tipo, pid, p, q = c["fundo"]; fumo = _nevoa(a % 97)
    if tipo == "p": img = np.asarray(Image.open(f"{pasta}/{pid}.png").convert("RGB"))
    else:
        foto = Foto(f"{pasta}/ph/L{pid}.jpg", (0, 0, W, H), (p, q)); foto.m = Image.new("L", (W, H), 255); rec = _recorte(pasta)
        aw, ah = round(W * ESC), round((H - CTOPO) * ESC); bor = np.clip((aw - np.arange(aw)) / 80, 0, 1)[None, :, None]
    for n in range(a, b):
        u = (n - a) / max(1, b - a); t = n / FPS
        if tipo == "p":
            x = animar(img, pid, n, E, S); z = p + (q - p) * (u * u * (3 - 2 * u)); ex, ey = PERS[pid]["eixo"]
            tre = 5 * max(0, S[n] - .75) * (pid == "perto")
            M = np.float32([[z, 0, (1 - z) * ex + tre * np.sin(n * 2.1)], [0, z, (1 - z) * ey + tre * np.sin(n * 2.9)]])
            x = cv2.warpAffine(x, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); ganho = .17
        else:
            im = Image.new("RGB", (W, H)); foto.desenhar(im, u); x = _noir(np.asarray(im)) * _VIN; ganho = .10
        f = np.roll(fumo, int(t * 16) % 540, 1); f = cv2.resize(f, (W, H), interpolation=cv2.INTER_LINEAR)[..., None] * (.25 + .75 * _YY / H)[..., None]
        x = x + f * ganho * np.array((95, 120, 155), np.float32)
        x = x * (1 - .8 * _BASE) + np.array((6, 12, 18), np.float32) * .8 * _BASE
        if tipo == "f":
            r = cv2.resize(animar(rec, "canto", n, E, S).clip(0, 255)[CTOPO:], (aw, ah), interpolation=cv2.INTER_AREA); al = r[..., 3:] / 255 * bor
            hy = H - ah; x0 = max(0, -CX); dx = max(0, CX); larg = aw - x0; halo = cv2.GaussianBlur(al[..., 0], (0, 0), 26)[..., None] * bor
            z = x[hy:, dx:dx + larg]; r, al, halo = r[:, x0:], al[:, x0:], halo[:, x0:]
            z[:] = z * (1 - .55 * halo) + halo * np.array((30, 52, 82), np.float32) * .8
            z[:] = z * (1 - al) + r[..., :3] * al * 1.25
        if a and n - a < 4 and not c.get("seco"): x = x * (.25, .5, .75, .92)[n - a]
        yield x.clip(0, 255).astype(np.uint8)
def _cena(pasta, k, c, a, b):
    w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "-", "-c:v", "libx264", "-threads", "1", "-preset", "veryfast", "-crf", "12", "-vf",
        "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
        "-color_trc", "bt709", f"{pasta}/b{k}.mp4"], stdin=subprocess.PIPE)
    for x in _quadros(pasta, c, a, b): w.stdin.write(x.tobytes())
    w.stdin.close(); assert w.wait() == 0
K._cena = _cena
ENV = None
def ligar(pasta, dur):
    global ENV; ENV = envelope(pasta, round(dur * FPS) + 2)
def som(pasta, dur, golpes, uivo=None):
    """som.m4a: voz com leve eco, zumbido grave e golpes nos momentos marcados. Tudo sintetizado aqui, sem música de terceiros."""
    sr = 48000; n = int(dur * sr); t = np.arange(n) / sr; rng = np.random.default_rng(7)
    d = sum(a * np.sin(2 * np.pi * f * t + 1.5 * np.sin(2 * np.pi * v * t)) for f, a, v in
            ((55, .5, .11), (82.4, .22, .07), (110, .2, .13), (130.8, .13, .09), (164.8, .07, .05), (233.1, .035, .17)))
    d *= .7 + .3 * np.sin(2 * np.pi * .09 * t); v = np.cumsum(rng.standard_normal(n)); v -= np.convolve(v[::100], np.ones(25) / 25, "same").repeat(100)[:n]
    d = .11 * d + .02 * v / np.abs(v).max() * 4; d *= np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / 1.0)
    for g in golpes:
        i = int(g * sr); m = min(n - i, 2 * sr); u = np.arange(m) / sr
        d[i:i + m] += .55 * np.exp(-3.2 * u) * np.sin(2 * np.pi * (38 * u + 9 * (1 - np.exp(-9 * u)))) * np.minimum(1, u / .004)
    if uivo:                                                        # uivo distante (48 kHz, mono) na abertura e no final
        with wave.open(uivo) as f: u = np.frombuffer(f.readframes(f.getnframes()), np.int16) / 32768
        for g, a in ((.1, .5), (max(0, dur - 5.2), .42)): i = int(g * sr); m = min(n - i, len(u)); d[i:i + m] += a * u[:m] * np.minimum(1, (m - np.arange(m)) / (.5 * sr))
    x = (np.clip(d, -1, 1) * 32767).astype(np.int16)
    with wave.open(f"{pasta}/trilha.wav", "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes(x.tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{pasta}/voz.wav", "-i", f"{pasta}/trilha.wav", "-filter_complex",
        "[0:a]aecho=0.9:0.6:55|110:0.16|0.09,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,asplit[v][k];[1:a]volume=0.75[t];"
        "[t][k]sidechaincompress=threshold=0.05:ratio=2.5:attack=20:release=350[m];[v][m]amix=2:normalize=0:duration=longest,"
        f"atrim=0:{dur},alimiter=limit=0.84:level=0,aresample=48000[o]", "-map", "[o]", "-ac", "2", "-c:a", "aac", "-b:a", "192k", f"{pasta}/som.m4a"], check=True)
