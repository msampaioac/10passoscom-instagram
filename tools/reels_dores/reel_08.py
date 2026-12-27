"""Reel 08: Um imprevisto e o caixa zera"""
import sys
from kit import *
P = sys.argv[1]
FALA = """Se a sua principal ferramenta quebrar amanhã, você tem dinheiro para consertar?
Sem reserva, qualquer imprevisto vira dívida. E a dívida continua chegando depois que o problema passou.
Primeira solução: comece com uma meta de um mês. Some as contas fixas do negócio e a sua retirada. Se der dois mil e setecentos, esse é o primeiro alvo.
Segunda solução: guarde uma parte de tudo o que entra, antes de gastar. Pode ser cinco por cento. Quem vende cinco mil e oitocentos por mês separa duzentos e noventa. Em dez meses, passa daquela meta. Deixe em outra conta, com resgate fácil.
Reserva não nasce da sobra, nasce do hábito.
Se esse conteúdo é útil pra você, compartilha e me segue."""
ANCORAS = []
T = Tempos(FALA, P, ANCORAS)
caps = legendas("""Se a sua principal|*ferramenta quebrar|*amanhã,|você tem *dinheiro|para *consertar?|Sem *reserva,|qualquer *imprevisto|vira *dívida.|E a *dívida|continua chegando|depois que o|problema *passou.|
Primeira *solução:|comece com uma|*meta de *um *mês.|Some as|*contas *fixas|do negócio e a|sua *retirada.|Se der *dois *mil|e *setecentos,|esse é o|*primeiro *alvo.|
Segunda *solução:|*guarde uma parte|de tudo o|que *entra,|*antes de gastar.|Pode ser *cinco|*por *cento.|Quem vende cinco|mil e oitocentos|por mês separa|*duzentos e *noventa.|Em *dez *meses,|*passa daquela meta.|Deixe em *outra *conta,|com *resgate fácil.|
Reserva não nasce|da *sobra,|nasce do *hábito.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, av=1, els=[(.35, faixa(["Se a ferramenta", "quebrar amanhã?"]))]))
C.append(dict(ini=T.corte("você tem"), foto=Foto(f"{P}/ph/L38709543.jpg", (90, 460, 990, 1340), (.6, .42)),
              els=[(0, titulo(["Você tem dinheiro", "para consertar?"]))]))
# dor
b, d = camada(); cartao(d, (110, 1180, 970, 1320), fill=RED); texto(d, 540, 1250, "A dívida continua chegando", 58)
C.append(dict(ini=T.corte("Sem reserva"), foto=Foto(f"{P}/ph/L38190063.jpg", (90, 460, 990, 1340), (.45, .5)),
              els=[(0, titulo(["Sem reserva,", "imprevisto vira dívida"])), (T("E a dívida"), b)]))
# solução 1
t1 = titulo(["Comece com a meta", "de 1 mês"], "1")
C.append(dict(ini=T.corte("Primeira solução"), foto=Foto(f"{P}/ph/L7680753.jpg", (90, 460, 990, 1340), (.74, .5)), els=[(0, t1)]))
def linha(y, rot, valor, fill=CARD, c=TXT):
    im, d = camada(); cartao(d, (90, y - 80, 990, y + 80), fill=fill); texto(d, 140, y, rot, 56, c, b=fill != CARD, anchor="lm"); texto(d, 940, y, valor, 72, c, anchor="rm"); return im
def sinal(y, s):
    im, d = camada(); texto(d, 540, y, s, 80, AMB); return im
ret = linha(790, "Sua retirada", "R$ 1.600"); ret.alpha_composite(sinal(665, "+"))
alvo = linha(1050, "Primeiro alvo", "R$ 2.700", AMB, NAVY); alvo.alpha_composite(sinal(920, "="))
C.append(dict(ini=T.corte("Some as"), fixo=t1, els=[(0, exemplo(1250)), (T("contas fixas"), linha(540, "Contas fixas", "R$ 1.100")), (T("sua retirada"), ret), (T("dois mil"), alvo)]))
# solução 2
C.append(dict(ini=T.corte("Segunda solução"), av=1, els=[(T("Segunda solução"), faixa(["Guarde uma parte", "de tudo o que entra"], "2"))]))
t2 = titulo(["Guarde 5%", "antes de gastar"], "2")
meta, d = camada(); visto(d, 200, 1180); texto(d, 270, 1180, "Passou da meta de R$ 2.700", 52, AMB, anchor="lm")
C.append(dict(ini=T.corte("Pode ser"), fixo=t2, els=[(0, exemplo(1330)), (T("Quem vende"), linha(550, "Vendas do mês", "R$ 5.800")), (T("duzentos"), linha(760, "Guardar 5%", "R$ 290")),
    (T("Em dez"), linha(1010, "Em 10 meses", "R$ 2.900", AMB, NAVY)), (T("passa daquela"), meta)]))
def item(y, s):
    im, d = camada(); cartao(d, (140, y - 110, 940, y + 110)); visto(d, 230, y); texto(d, 310, y, s, 70, anchor="lm"); return im
C.append(dict(ini=T.corte("Deixe em"), els=[(0, titulo(["Onde deixar", "a reserva"], "2")), (T("outra conta"), item(680, "Em outra conta")), (T("resgate"), item(950, "Resgate fácil"))]))
# fechamento
C.append(dict(ini=T.corte("Reserva não"), foto=Foto(f"{P}/ph/L3833052.jpg", (90, 460, 990, 1340), (.4, .5)),
              els=[(0, titulo(["Reserva nasce", "do hábito"]))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), av=1, els=[(T("e me segue"), siga())]))
# avatar regravado com o mesmo áudio (movimento livre e suave)
TROCA = [(0, 130, 0), (581, 719, 130), (1081, 1183, 268)]
if __name__ == "__main__": Reel(P, C, caps, T.dur, globals().get("TROCA")).rodar()
