"""Reel 06: O cliente não pagou"""
import sys
from kit import *
P = sys.argv[1]
FALA = """Você já deixou de cobrar um cliente por vergonha?
O serviço foi feito, o material foi gasto, e a conta ficou com você. Cobrar não é falta de educação. É parte do trabalho.
Primeira solução: combine antes. Valor, data e forma de pagamento por escrito, nem que seja no WhatsApp. E peça uma entrada nos serviços maiores.
Segunda solução: crie uma rotina de cobrança. Um lembrete um dia antes. Outro no dia seguinte ao atraso, assim: "Oi, tudo bem? O pagamento de ontem ainda não apareceu aqui. Consegue me confirmar hoje?" Se não der, combine uma nova data.
Cobrança com educação e com data preserva o cliente e o caixa.
Se esse conteúdo é útil pra você, compartilha e me segue."""
ANCORAS = []
T = Tempos(FALA, P, ANCORAS)
caps = legendas("""Você já deixou|de *cobrar|um cliente por|*vergonha?|O serviço|foi *feito,|o material|foi *gasto,|e a *conta ficou|com você.|Cobrar *não é|falta de educação.|É parte do|*trabalho.|
Primeira *solução:|*combine antes.|*Valor,|*data e forma|de *pagamento|por *escrito,|nem que seja|no WhatsApp.|E peça uma|*entrada nos|serviços maiores.|
Segunda *solução:|crie uma *rotina|de cobrança.|Um *lembrete|um dia *antes.|Outro no|dia *seguinte|ao atraso,|assim:|"Oi, tudo bem?|O pagamento|de ontem ainda|não apareceu aqui.|Consegue me|confirmar *hoje?"|Se não der,|combine uma|*nova data.|
Cobrança com|*educação e|com *data|preserva o|*cliente e o *caixa.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, av=1, els=[(.35, faixa(["O cliente", "não pagou?"]))]))
# dor
b, d = camada(); cartao(d, (130, 1180, 950, 1320), fill=RED); texto(d, 540, 1250, "A conta ficou com você", 66)
C.append(dict(ini=T.corte("O serviço"), foto=Foto(f"{P}/ph/L5691686.jpg", (90, 460, 990, 1340), (.5, .72)),
              els=[(0, titulo(["Serviço feito,", "material gasto"])), (T("e a conta"), b)]))
def frase(y, s, bom):
    im, d = camada(); cartao(d, (90, y, 990, y + 260), fill=AMB if bom else CARD); c = NAVY if bom else TXT; m = y + 130
    if bom: visto(d, 190, m, NAVY)
    else:
        for a, b_ in (((168, m - 22), (212, m + 22)), ((168, m + 22), (212, m - 22))): d.line((a, b_), fill=c, width=11)
    texto(d, 270, m, s, 68, c, anchor="lm"); return im
C.append(dict(ini=T.corte("Cobrar não"), els=[(0, titulo(["Cobrar é..."])), (T("Cobrar não"), frase(530, "Falta de educação", False)),
    (T("É parte"), frase(850, "Parte do trabalho", True))]))
# solução 1
t1 = titulo(["Combine antes", "de entregar"], "1")
C.append(dict(ini=T.corte("Primeira solução"), foto=Foto(f"{P}/ph/L8985720.jpg", (90, 460, 990, 1340), (.6, .22)), els=[(0, t1)]))
def item(y, s):
    im, d = camada(); cartao(d, (140, y - 70, 940, y + 70)); visto(d, 220, y); texto(d, 290, y, s, 60, anchor="lm"); return im
esc, d = camada(); texto(d, 540, 1010, "Tudo por escrito", 58, AMB)
ent, d = camada(); cartao(d, (140, 1100, 940, 1320), fill=AMB); texto(d, 540, 1170, "Serviço maior?", 50, NAVY, b=False); texto(d, 540, 1250, "Peça uma entrada", 64, NAVY)
C.append(dict(ini=T.corte("Valor data"), fixo=t1, els=[(T("Valor"), item(530, "Valor")), (T("data e forma"), item(695, "Data")),
    (T("forma"), item(860, "Forma de pagamento")), (T("por escrito"), esc), (T("E peça"), ent)]))
# solução 2
C.append(dict(ini=T.corte("Segunda solução"), av=1, els=[(T("Segunda solução"), faixa(["Crie uma rotina", "de cobrança"], "2"))]))
t2 = titulo(["Crie uma rotina", "de cobrança"], "2")
def passo(y, a, b_):
    im, d = camada(); cartao(d, (90, y, 990, y + 280)); texto(d, 540, y + 95, a, 54, AMB, b=False); texto(d, 540, y + 190, b_, 66); return im
C.append(dict(ini=T.corte("Um lembrete"), fixo=t2, els=[(T("Um lembrete"), passo(510, "1 dia antes", "Mande um lembrete")), (T("Outro no"), passo(850, "1 dia depois do atraso", "Mande outra mensagem"))]))
bolha, d = camada(); cartao(d, (110, 480, 970, 1090), fill=TXT); d.polygon([(200, 1085), (300, 1085), (170, 1150)], fill=TXT)
def fala(ys, linhas):
    im, d = camada()
    for i, s in enumerate(linhas): texto(d, 165, ys + i * 78, s, 56, NAVY, b=False, anchor="lm")
    return im
nova, d = camada(); cartao(d, (110, 1190, 970, 1330), fill=AMB); texto(d, 540, 1260, "Não deu? Nova data", 64, NAVY)
C.append(dict(ini=T("assim") - .12, fixo=t2, els=[(0, bolha), (T("Oi"), fala(560, ["Oi, tudo bem?"])),
    (T("O pagamento"), fala(660, ["O pagamento de ontem", "ainda não apareceu aqui."])), (T("Consegue"), fala(850, ["Consegue me confirmar", "hoje?"])),
    (T("Se não der"), nova)]))
# fechamento
C.append(dict(ini=T.corte("Cobrança com"), foto=Foto(f"{P}/ph/L8837510.jpg", (90, 460, 990, 1340), (.5, .5)),
              els=[(0, titulo(["Com educação", "e com data"]))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), av=1, els=[(T("e me segue"), siga())]))
if __name__ == "__main__": Reel(P, C, caps, T.dur, globals().get("TROCA")).rodar()
