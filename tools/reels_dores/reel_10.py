"""Reel 10: Dívida no cartão e no cheque especial"""
import sys
from kit import *
P = sys.argv[1]
FALA = """Você está usando o cheque especial para pagar o cartão?
Essas são algumas das dívidas mais caras que existem. O negócio vende, e o banco fica com o resultado.
Primeira solução: faça uma lista. Para quem você deve, quanto falta, qual o juro e quando vence. Mantenha as parcelas em dia e use o que sobrar na mais cara.
Segunda solução: negocie. Pergunte ao banco por um parcelamento com juro menor e compare o total até a última parcela, não só o valor da prestação. A parcela precisa caber no mês fraco. E pare de usar o limite, senão a dívida volta.
Dívida anotada tem plano. Escreva a sua lista hoje.
Se esse conteúdo é útil pra você, compartilha e me segue."""
ANCORAS = []
T = Tempos(FALA, P, ANCORAS)
caps = legendas("""Você está usando|o *cheque *especial|para pagar|o *cartão?|Essas são algumas|das *dívidas|*mais *caras|que existem.|O negócio *vende,|e o *banco fica|com o *resultado.|
Primeira *solução:|faça uma *lista.|Para *quem|você deve,|*quanto falta,|qual o *juro e|quando *vence.|Mantenha as|parcelas *em *dia|e use o que *sobrar|na *mais *cara.|
Segunda *solução:|*negocie.|Pergunte ao banco|por um parcelamento|com *juro *menor|e compare o *total|até a *última *parcela,|não só o valor|da *prestação.|A parcela precisa|caber no *mês *fraco.|E *pare de usar|o *limite, senão|a dívida *volta.|
Dívida *anotada|tem *plano.|Escreva a sua|*lista *hoje.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, av=1, els=[(.35, faixa(["Cheque especial", "para pagar o cartão?"]))]))
# dor
b, d = camada(); cartao(d, (110, 1180, 970, 1320), fill=RED); texto(d, 540, 1250, "O banco fica com o resultado", 56)
C.append(dict(ini=T.corte("Essas são"), foto=Foto(f"{P}/ph/L7926655.jpg", (90, 460, 990, 1340), (.62, .5)),
              els=[(0, titulo(["Estão entre as dívidas", "mais caras"])), (T("e o banco"), b)]))
# solução 1
DIV = [("Cartão", "1.500", "14%", "dia 10"), ("Cheque esp.", "800", "8%", "dia 1º"), ("Empréstimo", "2.000", "3%", "dia 20")]
COL = [(125, "lm", "Dívida"), (585, "rm", "Falta (R$)"), (775, "rm", "Juro/mês"), (955, "rm", "Vence")]
Y = [620, 760, 900]
base, d = camada()
for y in Y: cartao(d, (90, y - 60, 990, y + 60), r=20)
def coluna(k):
    im, d = camada(); x, a, t = COL[k]; texto(d, x, 520, t, 36, AMB, anchor=a)
    for y, l in zip(Y, DIV): texto(d, x, y, l[k], 48, b=k in (0, 2), anchor=a)
    return im
dia, d = camada(); visto(d, 150, 1050); texto(d, 210, 1050, "Todas as parcelas em dia", 54, anchor="lm")
cara, d = camada(); cartao(d, (90, Y[0] - 60, 990, Y[0] + 60), fill=AMB, r=20)
for k, (x, a, _) in enumerate(COL): texto(d, x, Y[0], DIV[0][k], 48, NAVY, b=k in (0, 2), anchor=a)
cartao(d, (90, 1130, 990, 1260), fill=AMB); texto(d, 540, 1195, "O que sobrar: na mais cara", 58, NAVY)
C.append(dict(ini=T.corte("Primeira solução"), els=[(0, titulo(["Faça a lista", "das suas dívidas"], "1")), (0, exemplo(1335)), (T("faça uma lista"), base), (T("Para quem"), coluna(0)),
    (T("quanto falta"), coluna(1)), (T("qual o juro"), coluna(2)), (T("quando vence"), coluna(3)), (T("Mantenha"), dia), (T("e use o"), cara)]))
# solução 2
C.append(dict(ini=T.corte("Segunda solução"), av=1, els=[(T("Segunda solução"), faixa(["Negocie um juro menor", "com o banco"], "2"))]))
assert 12 * 200 == 2400 and 24 * 130 == 3120
def prop(y, a, v, bom):
    im, d = camada(); cartao(d, (90, y, 990, y + 260), fill=CARD); texto(d, 140, y + 75, a, 58, anchor="lm")
    texto(d, 140, y + 180, "Total", 52, b=False, anchor="lm"); texto(d, 940, y + 180, v, 84, AMB if bom else TXT, anchor="rm"); return im
dif, d = camada(); cartao(d, (90, 1080, 990, 1240), fill=RED); texto(d, 540, 1125, "A parcela menor sai", 48, b=False); texto(d, 540, 1190, "R$ 720 mais cara", 64)
tc = T("e compare")
C.append(dict(ini=tc - .06, els=[(0, titulo(["Compare o total,", "não só a parcela"], "2")), (0, exemplo(1330)), (T("o total até"), prop(470, "12 vezes de R$ 200", "R$ 2.400", 1)),
    (T("última parcela"), prop(770, "24 vezes de R$ 130", "R$ 3.120", 0)), (T("não só"), dif)]))
def item(y, s):
    im, d = camada(); cartao(d, (90, y - 110, 990, y + 110)); visto(d, 175, y)
    texto(d, 235, y, s, 54, anchor="lm"); return im
C.append(dict(ini=T.corte("A parcela precisa"), els=[(0, titulo(["Antes de fechar", "o acordo"], "2")), (T("A parcela precisa"), item(680, "Parcela cabe no mês fraco")), (T("E pare"), item(950, "Parar de usar o limite"))]))
# fechamento
C.append(dict(ini=T.corte("Dívida anotada"), foto=Foto(f"{P}/ph/L9218633.jpg", (90, 460, 990, 1340), (.5, .55)),
              els=[(0, titulo(["Dívida anotada", "tem plano"]))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), av=1, els=[(T("e me segue"), siga())]))
if __name__ == "__main__": Reel(P, C, caps, T.dur, globals().get("TROCA")).rodar()
