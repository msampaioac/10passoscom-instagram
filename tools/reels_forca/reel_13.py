"""A força do Brasil, Reel 13 (90 segundos): Duas cadeiras, a economia e a gestão falam de 2027.

Diferente dos anteriores: a voz inteira foi gravada primeiro (voz.wav + fala.json, com o tempo de cada
palavra) e o avatar só nos trechos de AV, num único a.webm. Fora deles, a foto ocupa a tela toda.
"""
import json, os
from base import *
import canto as K
from kit import _norm
P = sys.argv[1]
canto.TRONCO = dict(trechos=[(0, 20.4), (26.4, 35.9)], limpo=(20.8, 25.2))  # mãos transparentes (tempos de a.webm)
canto.MANCHA = (110, 1290, 970, 1840)  # sombra fraca no restante
AV = [(0, 272, 0), (836, 955, 272), (1439, 99999, 391)]   # (quadro inicial, final, quadro em a.webm)

if not os.path.exists(f"{P}/som.m4a"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{P}/voz.wav", "-af", "loudnorm=I=-16:TP=-1.5,aresample=48000",
                    "-ac", "2", "-c:a", "aac", "-b:a", "192k", f"{P}/som.m4a"], check=True)
canto.preparar(P)

FALA = """Imagina duas cadeiras na mesa da sua empresa. Numa senta a economia, na outra senta a gestão. E as duas vieram falar de 2027. A economia fala primeiro: não espera o juro te salvar. Em 2020, ele chegou a dois por cento ao ano. Hoje está em treze vírgula setenta e cinco, e o mercado só espera doze vírgula setenta e cinco no fim de 2027. E o país deve crescer só zero vírgula seis por cento. O comércio já sentiu, e fechou 2026 com a menor confiança desde 2020. E numa pesquisa com noventa e dois empresários, menos de um em cada dez quer investir mais. Aí a gestão puxa a cadeira: então para de olhar só pra venda e olha pro custo do dinheiro. Dez mil reais no capital de giro, por um ano, custam uns dois mil e quinhentos de juros. No cheque especial da empresa, passa de trinta e seis mil. É o mesmo dinheiro, só mudou a porta. E faz outra conta: você vende dez mil e sobram mil. Se vender dez por cento a mais, sobram mil e cem. Se cortar cinco por cento do custo, sobram mil quatrocentos e cinquenta. Mas cautela não é parar. Mesmo com juro alto, a venda de veículos chegou ao maior nível desde 2014. Tem cliente comprando. No fim, as duas concordam em três coisas: cresce com o dinheiro do cliente, não com o do banco. Corta o que não traz resultado. E guarda caixa antes de precisar. 2027 não vai premiar quem tem mais coragem, vai premiar quem tem mais conta feita. E na sua empresa, qual cadeira está vazia: a da economia ou a da gestão? Comenta aqui. Se esse conteúdo é útil pra você, compartilha e me segue."""
class TemposVoz(Tempos):
    """Tempos vindos da própria voz gerada; depois de pausa, a palavra começa no fim da pausa."""
    def __init__(self, pasta):
        ws = json.load(open(f"{pasta}/fala.json"))["original_words"]
        self.w = FALA.split(); assert [_norm(w["text"]) for w in ws] == [_norm(w) for w in self.w]; self.ini = [w["start_time"] for w in ws]
        log = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{pasta}/voz.wav", "-af", "silencedetect=-38dB:0.12",
                              "-f", "null", "-"], capture_output=True, text=True).stderr
        self.pausas = list(zip([float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)],
                               [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]))
        self.dur = 89.48
        for i in range(1, len(self.w)):
            if self.w[i - 1][-1] in ",.:?":
                q = min((p[1] for p in self.pausas), key=lambda x: abs(x - self.ini[i]))
                if abs(q - self.ini[i]) < .4: self.ini[i] = q
if not os.path.exists(f"{P}/ph/L111421030.jpg"):   # cadeiras mais altas, para o avatar não cobrir
    f_ = Image.open(f"{P}/ph/L11142103.jpg").convert("RGB"); d_ = round(f_.height * .22)
    n_ = Image.new("RGB", f_.size, f_.getpixel((f_.width // 2, f_.height - 3))); n_.paste(f_, (0, -d_)); n_.save(f"{P}/ph/L111421030.jpg", quality=95)
T = TemposVoz(P)
caps = legendas("""Imagina *duas|*cadeiras na mesa|da sua *empresa.|Numa senta|a *economia,|na outra senta a *gestão.|E as duas vieram|falar de *2027.|A *economia fala|*primeiro:|*não *espera|o *juro te *salvar.|Em *2020,|ele chegou a *dois|*por *cento ao ano.|*Hoje está em *treze|*vírgula *setenta *e *cinco,|e o mercado só *espera|*doze *vírgula *setenta|*e *cinco no fim de *2027.|E o *país deve *crescer|só *zero *vírgula|*seis por cento.|O *comércio já *sentiu,|e fechou *2026|com a *menor|*confiança desde *2020.|E numa *pesquisa|com *noventa *e *dois|empresários,|*menos *de *um *em *cada|*dez quer *investir *mais.|Aí a *gestão|puxa a *cadeira:|então *para de olhar|só pra *venda e *olha|pro *custo do *dinheiro.|*Dez *mil *reais|no *capital *de *giro,|por *um *ano,|custam uns *dois *mil|*e *quinhentos de *juros.|No *cheque *especial|da empresa,|passa de *trinta|*e *seis *mil.|É o *mesmo *dinheiro,|só *mudou a *porta.|E faz *outra *conta:|você *vende *dez|*mil e *sobram *mil.|Se *vender *dez|*por *cento *a *mais,|sobram *mil *e *cem.|Se *cortar *cinco|*por *cento do *custo,|sobram *mil|*quatrocentos|*e *cinquenta.|Mas *cautela|*não é *parar.|Mesmo com *juro *alto,|a venda de *veículos|chegou ao *maior|*nível desde *2014.|Tem *cliente|*comprando.|No fim,|as *duas *concordam|em *três *coisas:|*cresce com o *dinheiro|do *cliente,|*não com o do *banco.|*Corta o que *não *traz|*resultado.|E *guarda|*caixa antes de *precisar.|*2027|não vai *premiar quem|tem mais *coragem,|vai *premiar quem|tem mais *conta *feita.|E na sua *empresa,|qual *cadeira está *vazia:|a da *economia|ou a da *gestão?|*Comenta *aqui.|Se esse conteúdo|é *útil pra *você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})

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
ECO, GES = "A ECONOMIA", "A GESTÃO"
C = []
def cena(ini, foto, els, x=.5, y=.5): C.append(dict(ini=ini, fundo=("f", foto, x, y), els=els))
cena(0, 111421030, [(.3, quadro(230, ["2 cadeiras na mesa", "da sua empresa"], tam=68)), (T("Numa senta") + .3, placa(320, 690, "ECONOMIA")),
     (T("a gestão"), placa(770, 690, "GESTÃO", RED, TXT)), (T("vieram falar"), quadro(475, ["Assunto: 2027"], tam=72))])
cena(T.corte("A economia fala"), 35881993, [(T("A economia fala"), topo(610, ECO)), (T("não espera"), quadro(730, ["Não espere o juro", "te salvar"]))])
Y, HH = 340, 700
cena(10.88, 26775609, [(0, topo(230, ECO)), (T("Em 2020"), grade(Y, HH, "Juro básico (Selic), ao ano", "Fontes: Agência Brasil e Boletim Focus")),
     (T("dois por cento"), barra(Y, HH, 0, 3, 2, 13.75, "2020", "2%", CLARO, "agosto")), (T("treze vírgula"), barra(Y, HH, 1, 3, 13.75, 13.75, "Hoje", "13,75%", AMB, "dez/2026")),
     (T("doze vírgula"), barra(Y, HH, 2, 3, 12.75, 13.75, "Fim de 2027", "12,75%", CLARO, "previsão"))])
cena(T.corte("E o país"), 34157987, [(T("E o país"), recorte(13, 1))])
cena(T.corte("O comércio já"), 8311898, [(T("O comércio"), recorte(13, 2, 160))], y=.6)
cena(T.corte("E numa pesquisa"), 7654453, [(T("E numa pesquisa"), recorte(13, 3))], x=.3)
cena(33.44, 7691667, [(T("Aí a gestão"), topo(230, GES, RED, TXT)), (T("e olha pro"), quadro(350, ["Olhe o custo do dinheiro"]))], x=.6)
G = [(0, topo(230, GES, RED, TXT)), (T("Dez mil reais"), topo(350, "R$ 10 mil emprestados por 1 ano")),
     (T("no capital"), lado(470, "Capital de giro", "25,2% ao ano", "R$ 2.520")), (T("No cheque especial"), lado(640, "Cheque especial", "365,8% ao ano", "R$ 36.580", VERM)),
     (T("no capital"), fonte_(840, "Só os juros. Exemplo ilustrativo")), (T("no capital"), fonte_(916, "Taxas de outubro: InfoMoney, 30/12/2026"))]
cena(38.2, 7680742, G)
cena(T.corte("É o mesmo"), 16499804, [(0, topo(230, GES, RED, TXT)), (T("É o mesmo"), quadro(350, ["Mesmo dinheiro,", "outra porta"], tam=68))])
cena(T.corte("E faz outra"), 6963030, [(0, topo(230, GES, RED, TXT)), (T("você vende"), lado(350, "Hoje", "Vende R$ 10.000, gasta R$ 9.000", "R$ 1.000", tam=60)),
     (T("Se vender"), lado(520, "Vender 10% a mais", "Venda e custo sobem 10%", "R$ 1.100", tam=60)), (T("Se cortar"), lado(690, "Cortar 5% do custo", "Gasta R$ 8.550", "R$ 1.450", VERM, 60)),
     (T("você vende"), fonte_(890, "Quanto sobra no mês. Exemplo ilustrativo"))])
cena(57.56, 34164499, [(T("Mas cautela"), quadro(870, ["Cautela não é parar"], tam=70))])
cena(T.corte("Mesmo com juro"), 7144212, [(T("a venda de"), recorte(13, 4))])
cena(T.corte("Tem cliente"), 9050571, [(T("Tem cliente"), etiqueta(290, "Tem cliente comprando"))])
cena(T.corte("No fim as"), 111421030, [(T("as duas concordam"), quadro(230, ["As duas concordam", "em 3 coisas"], tam=68)), (0, placa(320, 690, "ECONOMIA")), (0, placa(770, 690, "GESTÃO", RED, TXT))])
cena(T.corte("cresce com"), 5418887, [(T("cresce com"), quadro(230, ["Cresça com dinheiro", "do cliente"], "1"))])
cena(T.corte("Corta o que"), 6169659, [(T("Corta o"), quadro(230, ["Corte o que não", "traz resultado"], "2"))])
cena(T.corte("E guarda"), 3738387, [(T("guarda caixa"), quadro(230, ["Guarde caixa antes", "de precisar"], "3"))])
cena(T.corte("2027 não"), 3763998, [(T("vai premiar quem tem mais conta"), quadro(230, ["2027 premia quem", "tem conta feita"], tam=66))])
cena(T.corte("E na sua"), 37940416, [(T("qual cadeira"), quadro(230, ["Qual cadeira está", "vazia na sua empresa?"], tam=66)), (T("a da economia"), placa(320, 540, "ECONOMIA?")), (T("ou a da"), placa(760, 540, "GESTÃO?", RED, TXT)), (T("Comenta aqui"), etiqueta(700, "Comente aqui"))])
cena(T.corte("Se esse conteúdo"), 2079455, [(T("e me segue"), siga())])
for c in C: c["els"] = [(max(t, c["ini"]), e) for t, e in c["els"]]

def trecho(a, b):
    """Quadro de a.webm para o quadro a da linha do tempo, ou None sem avatar."""
    for i, f, m in AV:
        if i <= a < f: assert b <= f, (a, b, f); return a - i + m
_orig = K._cena
def _cena(pasta, k, c, a, b):
    m = trecho(a, b)
    if m is not None:
        real = K._pipe
        # só o avatar tem tempo deslocado
        def pipe(args, vf, qtd, pix, a=a, m=m):
            args = [str(max(0, m / FPS - .001)) if args[0] == "-c:v" and i == 3 else x for i, x in enumerate(args)]
            return real(args, vf, qtd, pix)
        g = dict(_orig.__globals__); g["_pipe"] = pipe
        class Desloca:   # o tronco limpo também usa o tempo de a.webm
            def aplicar(self, im, n):
                n = n - a + m; t = K._tronco
                if n < 8: t.desl[n] = (*t.desl[n][:2], 1)
                return t.aplicar(im, n)
        g["_tronco"] = Desloca()
        return type(_orig)(_orig.__code__, g)(pasta, k, c, a, b)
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
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
