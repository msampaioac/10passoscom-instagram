"""Reel 07: A taxa do cartão comeu o seu lucro"""
import sys
from kit import *
P = sys.argv[1]
FALA = """Você sabe quanto a maquininha tira de cada venda sua?
Parece pouco, mas a taxa sai direto do seu lucro. Num exemplo: você vende por cem reais e, antes da taxa, lucra vinte. Uma taxa de quatro por cento leva quatro reais. Um quinto do seu lucro foi embora.
Primeira solução: descubra a sua taxa real. Abra o aplicativo da maquininha e veja débito, crédito à vista, parcelado e antecipação. Depois, compare com outras duas empresas e peça para negociar.
Segunda solução: ofereça um desconto para quem paga no Pix ou no dinheiro. Mas ele precisa ser menor do que a taxa que você economiza.
Confira a sua taxa hoje.
Se esse conteúdo é útil pra você, compartilha e me segue."""
ANCORAS = []
T = Tempos(FALA, P, ANCORAS)
caps = legendas("""Você sabe quanto|a *maquininha tira|de cada *venda sua?|Parece pouco,|mas a *taxa sai|direto do|seu *lucro.|Num exemplo:|você vende por|*cem *reais e,|antes da taxa,|lucra *vinte.|Uma taxa de|*quatro *por *cento|leva *quatro *reais.|*Um *quinto do|seu *lucro|foi embora.|
Primeira *solução:|descubra a sua|*taxa *real.|Abra o *aplicativo|da maquininha|e veja *débito,|*crédito à vista,|*parcelado e|*antecipação.|Depois,|*compare com outras|*duas empresas|e peça para|*negociar.|
Segunda *solução:|ofereça um|*desconto para|quem paga no *Pix|ou no *dinheiro.|Mas ele precisa|ser *menor|do que a *taxa|que você *economiza.|
Confira a sua|*taxa *hoje.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, av=1, els=[(.35, faixa(["Quanto a maquininha", "tira de você?"]))]))
# dor
C.append(dict(ini=T.corte("Parece pouco"), foto=Foto(f"{P}/ph/L11344562.jpg", (90, 460, 990, 1340), (.45, .55)),
              els=[(0, titulo(["A taxa sai", "do seu lucro"]))]))
venda, d = camada(); cartao(d, (90, 440, 990, 590)); texto(d, 150, 515, "Você vende por", 58, b=False, anchor="lm"); texto(d, 930, 515, "R$ 100", 76, anchor="rm")
lucro, d = camada(); texto(d, 150, 670, "Lucro antes da taxa", 58, b=False, anchor="lm"); texto(d, 930, 670, "R$ 20", 76, AMB, anchor="rm")
def bloco(i, taxa=False):
    x = 90 + i * 184; im, d = camada(); cartao(d, (x, 740, x + 164, 960), fill=RED if taxa else AMB, r=22)
    texto(d, x + 82, 850, "R$ 4", 58, TXT if taxa else NAVY); return im
vinte, d = camada()
for i in range(5): vinte.alpha_composite(bloco(i))
leva = bloco(4, True); d = ImageDraw.Draw(leva); texto(d, 540, 1030, "A taxa de 4% leva R$ 4", 58)
quinto, d = camada(); cartao(d, (130, 1110, 950, 1250), fill=RED); texto(d, 540, 1180, "1/5 do lucro foi embora", 62)
C.append(dict(ini=T.corte("Num exemplo"), els=[(0, titulo(["Faça a conta", "em uma venda"])), (0, exemplo(1330)), (T("você vende"), venda), (T("lucra vinte"), lucro),
    (T("lucra vinte") + .25, vinte), (T("leva quatro"), leva), (T("Um quinto"), quinto)]))
# solução 1
t1 = titulo(["Descubra a sua", "taxa real"], "1")
C.append(dict(ini=T.corte("Primeira solução"), foto=Foto(f"{P}/ph/L7552714.jpg", (90, 460, 990, 1340), (.6, .38)), els=[(0, t1)]))
def item(y, s):
    im, d = camada(); cartao(d, (140, y - 75, 940, y + 75)); visto(d, 220, y); texto(d, 290, y, s, 62, anchor="lm"); return im
app, d = camada(); texto(d, 540, 490, "No aplicativo, veja:", 56, b=False)
C.append(dict(ini=T.corte("e veja"), fixo=t1, els=[(0, app), (T("débito"), item(640, "Débito")), (T("crédito à"), item(815, "Crédito à vista")),
    (T("parcelado"), item(990, "Parcelado")), (T("antecipação"), item(1165, "Antecipação"))]))
def emp(y, s, c=CARD):
    im, d = camada(); cartao(d, (140, y - 85, 940, y + 85), fill=c); texto(d, 540, y, s, 62); return im
duas = emp(765, "Outra empresa"); duas.alpha_composite(emp(960, "Mais uma empresa"))
neg, d = camada(); cartao(d, (140, 1100, 940, 1280), fill=AMB); texto(d, 540, 1190, "Peça para negociar", 66, NAVY)
C.append(dict(ini=T.corte("Depois compare"), els=[(0, titulo(["Compare as taxas", "e negocie"], "1")), (T("compare"), emp(570, "Sua maquininha")),
    (T("duas empresas"), duas), (T("e peça"), neg)]))
# solução 2
C.append(dict(ini=T.corte("Segunda solução"), av=1, els=[(T("Segunda solução"), faixa(["Dê desconto no Pix", "ou no dinheiro"], "2"))]))
def barra(y, rot, larg, c, valor, ct):
    im, d = camada(); texto(d, 120, y, rot, 58, anchor="lm"); cartao(d, (120, y + 60, 120 + larg, y + 200), fill=c, r=22); texto(d, 160, y + 130, valor, 72, ct, anchor="lm"); return im
reg, d = camada(); cartao(d, (120, 1150, 960, 1300)); texto(d, 540, 1225, "Sobram R$ 2 a mais para você", 54)
venda2, d = camada(); texto(d, 540, 1345, "Exemplo ilustrativo: venda de R$ 100", 40, b=False)
C.append(dict(ini=T.corte("Mas ele"), els=[(0, titulo(["O desconto precisa", "ser menor"], "2")), (0, venda2), (T("ser menor"), barra(520, "Desconto que você dá: 2%", 420, AMB, "R$ 2", NAVY)),
    (T("do que a taxa"), barra(830, "Taxa que você economiza: 4%", 840, RED, "R$ 4", TXT)), (T("economiza"), reg)]))
# fechamento
C.append(dict(ini=T.corte("Confira a sua"), foto=Foto(f"{P}/ph/L6023608.jpg", (90, 460, 990, 1340), (.58, .5)),
              els=[(0, titulo(["Confira a sua", "taxa hoje"]))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), av=1, els=[(T("e me segue"), siga())]))
if __name__ == "__main__": Reel(P, C, caps, T.dur, globals().get("TROCA")).rodar()
