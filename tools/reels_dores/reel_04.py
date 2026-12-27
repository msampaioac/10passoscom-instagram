"""Reel 04: Seu preço paga o seu trabalho?"""
import sys
from kit import *
P = sys.argv[1]
FALA = """Você colocou o seu preço olhando para o preço do vizinho?
O vizinho tem outros custos. Copiando o preço dele, você pode estar pagando para trabalhar.
Primeira solução: some o que você gasta em cada venda. Material, embalagem, entrega e taxa do cartão. Exemplo: a marmita custa nove reais e é vendida a vinte. Sobram onze.
Segunda solução: lembre que esses onze reais ainda precisam pagar as contas do mês e o seu trabalho. Divida as contas fixas e a sua retirada pela quantidade que você vende no mês. Se o resultado passar de onze, o preço está baixo ou o custo está alto.
Faça essa conta ainda hoje.
Se esse conteúdo é útil pra você, compartilha e me segue."""
# Vírgulas com pausa dentro de um bloco do SRT: começo da palavra seguinte.
ANCORAS = [("embalagem", 14.98), ("lembre", 25.01), ("o preço está", 38.07), ("compartilha", 45.14)]
T = Tempos(FALA, P, ANCORAS)
caps = legendas("""Você colocou|o seu *preço|olhando para|o preço do *vizinho?|O vizinho tem|*outros custos.|Copiando o|*preço dele,|você pode estar|*pagando para|*trabalhar.|
Primeira *solução:|some o que|você *gasta em|cada *venda.|*Material,|*embalagem,|*entrega|e *taxa do cartão.|Exemplo:|a *marmita custa|*nove reais|e é vendida|a *vinte.|Sobram *onze.|
Segunda *solução:|lembre que esses|*onze reais|ainda precisam|pagar as *contas|do mês e o|seu *trabalho.|Divida as|*contas fixas|e a sua *retirada|pela *quantidade|que você vende|no mês.|Se o resultado|passar de *onze,|o preço está|*baixo|ou o custo|está *alto.|
Faça essa *conta|ainda hoje.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
# Trechos com avatar regravados: mãos paradas e com brilho na primeira gravação.
TROCA = [(0, 90, 0), (585, 767, 90), (1067, 1179, 272)]
C.append(dict(ini=0, av=1, els=[(.35, faixa(["Seu preço paga", "o seu trabalho?"]))]))
# dor
b, d = camada(); cartao(d, (130, 1180, 950, 1320), fill=RED); texto(d, 540, 1250, "Pagando para trabalhar", 66)
C.append(dict(ini=T.corte("O vizinho tem"), foto=Foto(f"{P}/ph/L8902301.jpg", (90, 460, 990, 1340), (.5, .55)),
              els=[(0, titulo(["Copiar o preço", "do vizinho?"])), (T("pagando"), b)]))
# solução 1
t1 = titulo(["Some o custo", "de cada venda"], "1")
C.append(dict(ini=T.corte("Primeira solução"), foto=Foto(f"{P}/ph/L4393657.jpg", (90, 460, 990, 1340), (.66, .5)), els=[(0, t1)]))
def item(y, s):
    im, d = camada(); cartao(d, (140, y - 75, 940, y + 75)); visto(d, 220, y); texto(d, 290, y, s, 62, anchor="lm"); return im
C.append(dict(ini=T.corte("Material"), fixo=t1, els=[(T("Material"), item(560, "Material")), (T("embalagem"), item(740, "Embalagem")),
    (T("entrega"), item(920, "Entrega")), (T("taxa"), item(1100, "Taxa do cartão"))]))
def linha(y, nome, valor, cor=TXT, fundo=None, tam=62, h=85):
    im, d = camada()
    if fundo: cartao(d, (90, y - h, 990, y + h), fill=fundo)
    texto(d, 140, y, nome, tam, cor, anchor="lm"); texto(d, 940, y, valor, tam, cor, anchor="rm"); return im
base, d = camada(); cartao(d, (90, 470, 990, 1000), outline=LINE); texto(d, 540, 555, "Uma marmita", 62, AMB)
for y in (640, 820): d.line((140, y, 940, y), fill=LINE, width=3)
C.append(dict(ini=T.corte("Exemplo"), fixo=t1, els=[(0, base), (0, exemplo(1290)), (T("custa nove"), linha(730, "Custo", "R$ 9")),
    (T("vendida"), linha(910, "Preço de venda", "R$ 20")), (T("Sobram"), linha(1115, "Sobram", "R$ 11", NAVY, AMB, 76))]))
# solução 2
C.append(dict(ini=T.corte("Segunda solução"), av=1, els=[(T("Segunda solução"), faixa(["Inclua as contas", "e o seu trabalho"], "2"))]))
t2 = titulo(["Inclua as contas", "e o seu trabalho"], "2")
base, d = camada(); cartao(d, (90, 450, 990, 1010), outline=LINE)
for y in (635, 822): d.line((140, y, 940, y), fill=LINE, width=3)
C.append(dict(ini=T.corte("Divida as"), fixo=t2, els=[(0, base), (0, exemplo(1300)), (T("contas fixas"), linha(542, "Contas do mês", "R$ 1.100", tam=58)),
    (T("retirada"), linha(729, "Sua retirada", "+ R$ 1.600", tam=58)), (T("quantidade"), linha(916, "Marmitas no mês", "÷ 290", tam=58)),
    (T("no mês"), linha(1125, "Cada uma paga", "R$ 9,31", NAVY, AMB, 62))]))
def bloco(y, a, b_, fundo, cor=TXT):
    im, d = camada(); cartao(d, (90, y, 990, y + 300), fill=fundo)
    texto(d, 540, y + 100, a, 58, cor, b=False); texto(d, 540, y + 205, b_, 78, cor); return im
def meio(x0, a, b_):
    im, d = camada(); cartao(d, (x0, 860, x0 + 435, 1160), fill=RED)
    texto(d, x0 + 217, 960, a, 58, b=False); texto(d, x0 + 217, 1065, b_, 78); return im
C.append(dict(ini=T.corte("Se o resultado"), fixo=t2, els=[(0, exemplo(1300)), (T("Se o resultado"), bloco(480, "O resultado passou de", "R$ 11?", CARD)),
    (T("o preço está"), meio(90, "Preço", "baixo")), (T("ou o custo"), meio(555, "Custo", "alto"))]))
# fechamento
C.append(dict(ini=T.corte("Faça essa"), foto=Foto(f"{P}/ph/L4452605.jpg", (90, 460, 990, 1340), (.5, .5)),
              els=[(0, titulo(["Faça essa conta", "ainda hoje"]))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), av=1, els=[(T("e me segue"), siga())]))
if __name__ == "__main__": Reel(P, C, caps, T.dur, globals().get("TROCA")).rodar()
