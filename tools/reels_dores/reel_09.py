"""Reel 09: Cada mês um valor diferente"""
import sys
from kit import *
P = sys.argv[1]
FALA = """Num mês entra bastante, no outro quase nada. Como organizar a vida assim?
O problema começa no mês bom. A gente gasta tudo e, quando vem o mês fraco, não sobrou nada.
Primeira solução: defina a sua retirada pela média. Some o que sobrou nos últimos seis meses, antes de você tirar a sua parte, e divida por seis. Retire um pouco menos que isso, todo mês, igual.
Segunda solução: no mês bom, guarde a diferença. É ela que completa a sua retirada quando o movimento cair. E procure uma venda que se repete, como um pacote mensal ou um cliente fixo.
Comece pela média dos seus últimos seis meses.
Se esse conteúdo é útil pra você, compartilha e me segue."""
ANCORAS = []
T = Tempos(FALA, P, ANCORAS)
caps = legendas("""Num mês entra|*bastante,|no outro|*quase nada.|Como *organizar|a vida assim?|O problema começa|no *mês *bom.|A gente|*gasta *tudo e,|quando vem o|*mês *fraco,|não *sobrou *nada.|
Primeira *solução:|defina a sua|*retirada pela *média.|Some o que *sobrou|nos últimos|*seis *meses,|antes de você|tirar a *sua *parte,|e *divida por seis.|Retire um pouco|*menos que isso,|*todo *mês, igual.|
Segunda *solução:|no mês bom,|*guarde a diferença.|É ela que *completa|a sua *retirada|quando o|movimento *cair.|E procure uma|*venda que se *repete,|como um *pacote|*mensal|ou um *cliente *fixo.|
Comece pela|*média dos seus|últimos *seis *meses.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, av=1, els=[(.35, faixa(["Cada mês", "um valor diferente?"]))]))
# dor
b, d = camada(); cartao(d, (110, 1180, 970, 1320), fill=RED); texto(d, 540, 1250, "Mês fraco: não sobrou nada", 58)
C.append(dict(ini=T.corte("O problema"), foto=Foto(f"{P}/ph/L8515596.jpg", (90, 460, 990, 1340), (.55, .5)),
              els=[(0, titulo(["No mês bom,", "gasta tudo"])), (T("não sobrou"), b)]))
# solução 1
C.append(dict(ini=T.corte("Primeira solução"), av=1, els=[(T("Primeira solução"), faixa(["Defina a retirada", "pela média"], "1"))]))
MESES = [3000, 1200, 2400, 1800, 2700, 900]
assert sum(MESES) == 12000 and sum(MESES) / 6 == 2000
def mil(v): return f"{v:,}".replace(",", ".")
graf, d = camada(); texto(d, 540, 460, "O que sobrou em cada mês (R$)", 48, b=False)
for i, v in enumerate(MESES):
    x = 95 + i * 150; h = int(v / 3000 * 300)
    d.rounded_rectangle((x, 880 - h, x + 140, 880), 16, fill=(66, 112, 140)); texto(d, x + 70, 880 - h - 32, mil(v), 44); texto(d, x + 70, 918, f"{i + 1}º", 40, b=False)
conta, d = camada(); cartao(d, (90, 980, 990, 1110)); texto(d, 540, 1045, "12.000 ÷ 6 = média de R$ 2.000", 54)
ret, d = camada(); cartao(d, (90, 1140, 990, 1280), fill=AMB); texto(d, 540, 1210, "Retire R$ 1.800 todo mês", 62, NAVY)
C.append(dict(ini=T.corte("Some o que"), els=[(0, titulo(["Faça a média", "de 6 meses"], "1")), (0, exemplo(1345)), (T("sobrou nos"), graf), (T("divida"), conta), (T("Retire um"), ret)]))
# solução 2
def quadro(y, tit, partes, cor):
    im, d = camada(); cartao(d, (90, y, 990, y + 370)); texto(d, 540, y + 62, tit, 58, AMB)
    for i, (a, v) in enumerate(partes): texto(d, 140, y + 130 + i * 66, a, 52, b=False, anchor="lm"); texto(d, 940, y + 130 + i * 66, v, 56, anchor="rm")
    return im
def fim(y, a, v, cor, c):
    im, d = camada(); cartao(d, (110, y, 970, y + 110), fill=cor, r=22); texto(d, 140, y + 55, a, 54, c, anchor="lm"); texto(d, 940, y + 55, v, 60, c, anchor="rm"); return im
C.append(dict(ini=T.corte("Segunda solução"), els=[(0, titulo(["O mês bom paga", "o mês fraco"], "2")), (0, exemplo(1330)),
    (T("no mês bom", 2), quadro(430, "Mês bom", [("Sobrou", "R$ 3.000"), ("Sua retirada", "− R$ 1.800")], AMB)), (T("guarde a"), fim(675, "Guarde", "R$ 1.200", AMB, NAVY)),
    (T("É ela"), quadro(850, "Mês fraco", [("Sobrou", "R$ 900"), ("Da reserva", "+ R$ 900")], AMB)), (T("a sua retirada quando"), fim(1095, "Sua retirada", "R$ 1.800", AMB, NAVY))]))
def etq(x, s):
    im, d = camada(); cartao(d, (x - 210, 1215, x + 210, 1325), fill=AMB, r=22); texto(d, x, 1270, s, 54, NAVY); return im
C.append(dict(ini=T.corte("E procure"), foto=Foto(f"{P}/ph/L7697322.jpg", (90, 460, 990, 1340), (.5, .3)),
              els=[(0, titulo(["Busque uma venda", "que se repete"], "2")), (T("pacote mensal"), etq(320, "Pacote mensal")), (T("cliente fixo"), etq(760, "Cliente fixo"))]))
# fechamento
C.append(dict(ini=T.corte("Comece pela"), foto=Foto(f"{P}/ph/L6159661.jpg", (90, 460, 990, 1340), (.62, .5)),
              els=[(0, titulo(["Comece hoje:", "calcule a sua média"]))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), av=1, els=[(T("e me segue"), siga())]))
if __name__ == "__main__": Reel(P, C, caps, T.dur, globals().get("TROCA")).rodar()
