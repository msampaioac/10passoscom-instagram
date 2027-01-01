"""Lobo que fala a partir de duas fotos alinhadas: fechada.png e aberta.png (1080x1920), com as máscaras m_*.png.

A mandíbula da foto aberta sobe e desce atrás do lábio de cima, conforme a voz. A cabeça se inclina, os olhos piscam e o corpo respira.
Não é sincronia labial fonema a fonema: a abertura segue o volume e o timbre da voz.
"""
import cv2
import numpy as np
W, H = 1080, 1920
_YY, _XX = np.mgrid[0:H, 0:W].astype(np.float32)
CX = 545
LABIO = [(404, 800), (425, 846), (441, 878), (462, 892), (500, 895), (530, 889), (545, 886), (560, 889), (600, 895), (632, 890), (650, 876), (666, 846), (690, 800)]
QUEIXO = [(412, 838), (424, 900), (436, 960), (452, 1010), (478, 1046), (513, 1069), (545, 1076), (577, 1069), (612, 1046), (638, 1010), (652, 960), (662, 900), (676, 838)]
X0, X1, Y0, Y1 = 340, 750, 760, 1130            # janela da boca
OLHOS = [(418, 577), (668, 577)]
def _s(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
class Lobo:
    def __init__(self, pasta):
        le = lambda n: cv2.cvtColor(cv2.imread(f"{pasta}/{n}.png")[:, :, :3], cv2.COLOR_BGR2RGB).astype(np.float32)
        self.f, a = le("fechada"), le("aberta")
        M = np.float32([[1, 0, 1.7], [0, 1, -1.3]])          # encaixe da foto aberta na fechada
        a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        m = cv2.imread(f"{pasta}/m_fechada.png", 0).astype(np.float32); self.alfa = np.clip((m - 20) / 215, 0, 1)
        self.a = a[Y0:Y1, X0:X1]; self.x, self.y = _XX[Y0:Y1, X0:X1], _YY[Y0:Y1, X0:X1]
        px, py = zip(*LABIO); self.yu = np.interp(self.x[0], px, py)[None]
        q = np.zeros(self.a.shape[:2], np.uint8); pol = np.array([(x - X0, y - Y0) for x, y in LABIO[1:-1] + QUEIXO[::-1]], np.int32)
        cv2.fillPoly(q, [pol], 255, cv2.LINE_AA); self.q = cv2.GaussianBlur(q, (0, 0), 3.5).astype(np.float32) / 255
        u = np.abs(self.x - CX) / 128; self.d = 118 * np.clip(1 - u ** 2.4, 0, 1)
        self.g = _s(825, 890, self.y) * (1 - _s(965, 1070, self.y)) * np.clip(1 - (np.abs(self.x - CX) / 140) ** 2.4, 0, 1)
        self.baixo = 1 / (1 + np.exp(-(self.y - self.yu) / 1.6))              # 1 abaixo do lábio de cima
        foc = np.exp(-(np.maximum(0, np.abs(self.x - CX) - 105) / 24) ** 2) * _s(790, 830, self.y); self.cima = foc * (1 - self.baixo)
    def boca(self, p):
        """Janela da boca com abertura p (0 fechada, 1 toda aberta)."""
        f = self.f[Y0:Y1, X0:X1]
        if p < .01: return f
        k = _s(.03, .16, p); s = (1 - p) * self.d * (1 + .38 * (1 - k)); my = (self.y + s - Y0).astype(np.float32); mx = self.x - X0
        j = cv2.remap(self.a, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); q = cv2.remap(self.q, mx, my, cv2.INTER_LINEAR)
        somb = 1 - .45 * np.exp(-np.maximum(0, self.y - self.yu) / 14)        # sombra do lábio sobre a boca
        r = f * (1 - self.cima[..., None]) + self.a * self.cima[..., None]; m = (q * self.baixo)[..., None]
        r = r * (1 - m) + j * somb[..., None] * m
        if k > .999: return r
        # perto de fechar, as duas fotos são deformadas uma na direção da outra, para os lábios coincidirem na fusão
        v = lambda z, desl: cv2.remap(z.astype(np.float32), mx, (self.y - Y0 + desl * self.g).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        return v(f, 40 * k) * (1 - k) + v(r, -40 * (1 - k)) * k
    def quadro(self, t, p, s, olhar=1.0):
        """RGBA float do lobo no instante t; p = abertura da boca, s = energia suave da voz."""
        im = self.f.copy(); im[Y0:Y1, X0:X1] = self.boca(p)
        d = (t + .9) % 4.3; b = max(0, 1 - abs(d - .11) / .1); b = max(b, .9 * max(0, 1 - abs(d - 2.75) / .09) * (int(t / 4.3) % 3 == 1))
        for ex, ey in OLHOS:
            y0, y1, x0, x1 = ey - 75, ey + 45, ex - 70, ex + 70; yy, xx = _YY[y0:y1, x0:x1], _XX[y0:y1, x0:x1]
            d2 = ((xx - ex) / 46) ** 2 + ((yy - ey) / 27) ** 2
            if b > 0:                                               # pálpebra: o pelo de cima desce sobre o olho
                w = np.clip(1.5 - d2, 0, 1); borda = ey - 27 + 54 * b; cob = w * (1 - _s(borda - 5, borda + 5, yy))
                pal = cv2.remap(im, xx, yy - 46, cv2.INTER_LINEAR) * .62; im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - cob[..., None]) + pal * cob[..., None]
            g = (1 - b) * (.10 + .5 * s) * olhar * np.exp(-(((xx - ex) / 17) ** 2 + ((yy - ey) / 15) ** 2) / 1.2)
            z = im[y0:y1, x0:x1]; z += g[..., None] * np.array((150, 92, 14), np.float32)
        w = 1 - _s(900, 1120, _YY); e = 540, 1060                   # cabeça gira no pescoço; o corpo fica
        ang = np.deg2rad(1.5 * np.sin(t * .78) + .9 * np.sin(t * 1.83 + 1)) * (.5 + .7 * s); ca, sa = np.cos(ang), np.sin(ang)
        dx, dy = 6 * np.sin(t * .57 + 2), 10 * s - 9 * p * .6
        esc = 1 + .012 * s; X, Y = (_XX - e[0] - dx) / esc, (_YY - e[1] - dy) / esc
        mx = _XX + w * (ca * X + sa * Y + e[0] - _XX); my = _YY + w * (-sa * X + ca * Y + e[1] - _YY)
        my = my + (H - my) * .006 * (.5 + .5 * np.sin(t * 1.5))
        return cv2.remap(np.dstack([im, self.alfa * 255]), mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
