"""Reel 02: Vendeu bem, mas sobrou quanto?"""
import sys
from kit import *
P = sys.argv[1]
FALA = """Se eu perguntar quanto a sua empresa lucrou no mês passado, você sabe responder?
Muita gente responde com o valor das vendas. Mas venda não é lucro.
Primeira solução: faça a conta completa. Exemplo: uma marmitaria vendeu cinco mil e oitocentos. Gastou dois mil e seiscentos para produzir, mil e cem de contas, e a dona retirou mil e seiscentos. Sobraram quinhentos reais. Esse é o lucro.
Segunda solução: marque um fechamento no último dia de todo mês. Quinze minutos, sempre a mesma conta, anotada no mesmo lugar. Em três meses, você já enxerga se está melhorando ou piorando.
Lucro não se adivinha, se calcula. Faça a conta hoje.
Se esse conteúdo é útil pra você, compartilha e me segue."""
T = Tempos(FALA, P)
caps = legendas("""Se eu perguntar|quanto a sua|empresa *lucrou|no mês passado,|você sabe *responder?|Muita gente|responde com o|valor das *vendas.|Mas *venda|não é *lucro.|
Primeira *solução:|faça a *conta|*completa.|Exemplo: uma|*marmitaria vendeu|cinco mil e|*oitocentos.|Gastou dois mil|e seiscentos|para *produzir,|mil e cem de *contas,|e a dona *retirou|mil e seiscentos.|Sobraram|*quinhentos reais.|Esse é o *lucro.|
Segunda *solução:|marque um|*fechamento|no *último dia|de todo mês.|Quinze *minutos,|sempre a *mesma|conta, anotada|no *mesmo lugar.|Em *três meses,|você já *enxerga|se está *melhorando|ou *piorando.|
*Lucro não se|adivinha, se|*calcula.|Faça a conta *hoje.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, av=1, els=[(.35, faixa(["Vendeu bem,", "mas sobrou quanto?"]))]))
# dor
b, d = camada(); cartao(d, (150, 1180, 930, 1320), fill=RED); texto(d, 540, 1250, "Venda não é lucro", 72)
C.append(dict(ini=T.corte("Muita gente"), foto=Foto(f"{P}/ph/L6768475.jpg", (90, 460, 990, 1340), (.5, .36)),
              els=[(0, titulo(["A resposta comum:", "o valor das vendas"])), (T("Mas venda"), b)]))
# solução 1
t1 = titulo(["Vendas menos", "todos os gastos"], "1")
C.append(dict(ini=T.corte("Primeira solução"), foto=Foto(f"{P}/ph/L6995260.jpg", (90, 460, 990, 1340), (.5, .5)), els=[(0, t1)]))
def linha(y, nome, valor, cor=TXT, fundo=None, tam=58):
    im, d = camada()
    if fundo: cartao(d, (90, y - 75, 990, y + 75), fill=fundo)
    texto(d, 140, y, nome, tam, cor, anchor="lm"); texto(d, 940, y, valor, tam, cor, anchor="rm"); return im
base, d = camada(); cartao(d, (90, 450, 990, 1150), outline=LINE)
for y in (625, 800, 975): d.line((140, y, 940, y), fill=LINE, width=3)
C.append(dict(ini=T("vendeu cinco") - .12, fixo=t1, els=[(0, base), (0, exemplo(1368)), (T("cinco mil"), linha(540, "Vendas", "R$ 5.800")),
    (T("dois mil"), linha(712, "Para produzir", "− R$ 2.600")), (T("mil e cem"), linha(887, "Contas do mês", "− R$ 1.100")),
    (T("retirou"), linha(1062, "Retirada da dona", "− R$ 1.600")), (T("Sobraram"), linha(1245, "Lucro", "R$ 500", NAVY, AMB, 72))]))
# solução 2
C.append(dict(ini=T.corte("Segunda solução"), av=1, els=[(T("Segunda solução"), faixa(["Marque o fechamento", "último dia do mês"], "2"))]))
t2 = titulo(["Fechamento no", "último dia do mês"], "2")
cal, d = camada(); cartao(d, (140, 450, 940, 960), fill=TXT); d.rounded_rectangle((140, 450, 940, 540), 28, fill=RED); d.rectangle((140, 505, 940, 540), fill=RED)
texto(d, 540, 497, "Agenda do mês", 50)
for k in range(30):
    x, y = 200 + k % 7 * 113, 590 + k // 7 * 78
    if k == 29: continue
    texto(d, x, y, str(k + 1), 42, NAVY, b=False)
x, y = 200 + 29 % 7 * 113, 590 + 29 // 7 * 78
dia, d = camada(); d.ellipse((x - 48, y - 42, x + 48, y + 42), fill=AMB); texto(d, x, y, "30", 48, NAVY)
def item(y, s):
    im, d = camada(); visto(d, 230, y); texto(d, 290, y, s, 58, anchor="lm"); return im
C.append(dict(ini=T("no último") - .1, fixo=t2, els=[(0, cal), (T("último dia"), dia), (T("Quinze"), item(1050, "15 minutos")),
    (T("sempre"), item(1160, "A mesma conta")), (T("anotada"), item(1270, "No mesmo lugar"))]))
def barra(k, v):
    im, d = camada(); x = 280 + k * 260; h = v * .8
    d.rounded_rectangle((x - 85, 1180 - h, x + 85, 1180), 14, fill=AMB if k == 2 else (120, 150, 168))
    texto(d, x, 1180 - h - 45, f"R$ {v}", 50); texto(d, x, 1232, f"Mês {k + 1}", 46, b=False); return im
eixo, d = camada(); d.line((150, 1182, 930, 1182), fill=TXT, width=4); texto(d, 540, 470, "Lucro de cada mês", 52, AMB)
t = T("Em três meses")
C.append(dict(ini=T.corte("Em três meses"), els=[(0, titulo(["Em 3 meses", "você enxerga"])), (0, eixo), (0, exemplo(1330)),
    (t + .1, barra(0, 500)), (t + .5, barra(1, 560)), (t + .9, barra(2, 680))]))
# fechamento
C.append(dict(ini=T.corte("Lucro não se"), foto=Foto(f"{P}/ph/L8715602.jpg", (90, 460, 990, 1340), (.55, .5)),
              els=[(0, titulo(["Lucro se calcula.", "Faça a conta hoje"]))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), av=1, els=[(T("e me segue"), siga())]))
if __name__ == "__main__": Reel(P, C, caps, T.dur, globals().get("TROCA")).rodar()
