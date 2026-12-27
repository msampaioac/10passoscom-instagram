"""Reel 05: Falta dinheiro para girar o negócio"""
import sys
from kit import *
P = sys.argv[1]
FALA = """O cliente paga em trinta dias, mas o fornecedor quer receber hoje. E agora?
O dinheiro que segura o negócio nesse intervalo se chama capital de giro. Sem ele, até quem vende bem se aperta.
Primeira solução: encurte essa distância. Peça uma entrada antes de começar o serviço. Ofereça uma condição melhor para quem paga à vista. E negocie mais prazo com o fornecedor.
Segunda solução: procure dinheiro parado. Produto encalhado é dinheiro na prateleira. Faça uma promoção, recupere o valor e, na próxima compra, leve menos do que gira devagar.
Antes de buscar empréstimo, anote quanto tem para receber e quanto tem parado.
Se esse conteúdo é útil pra você, compartilha e me segue."""
# A pausa vem antes de "e, na próxima compra".
ANCORAS = [("e na próxima", 35.6)]
T = Tempos(FALA, P, ANCORAS)
caps = legendas("""O cliente paga|em *trinta dias,|mas o fornecedor|quer receber *hoje.|E *agora?|O *dinheiro que|segura o negócio|nesse intervalo|se chama|*capital de *giro.|Sem ele, até|quem *vende bem|se *aperta.|
Primeira *solução:|*encurte essa|distância.|Peça uma *entrada|antes de começar|o serviço.|Ofereça uma|*condição melhor|para quem paga|*à *vista.|E negocie|mais *prazo com|o fornecedor.|
Segunda *solução:|procure dinheiro|*parado.|Produto *encalhado|é dinheiro na|*prateleira.|Faça uma|*promoção,|*recupere o valor|e, na próxima|compra,|leve *menos do|que gira devagar.|
Antes de buscar|*empréstimo,|anote quanto tem|para *receber|e quanto tem|*parado.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, av=1, els=[(.35, faixa(["Falta dinheiro para", "girar o negócio?"]))]))
# dor
def bloco(y, h, a, b, fundo=CARD, cor=TXT):
    im, d = camada(); cartao(d, (90, y, 990, y + h), fill=fundo)
    texto(d, 540, y + h * .33, a, 50, AMB if fundo == CARD else cor, b=False); texto(d, 540, y + h * .69, b, 66, cor); return im
s, d = camada(); seta(d, 540, 680, 850); texto(d, 590, 760, "30 dias", 52, AMB, anchor="lm")
C.append(dict(ini=T.corte("O dinheiro que"), els=[(0, titulo(["O intervalo que", "aperta o caixa"])), (0, bloco(450, 210, "Hoje", "Pago o fornecedor")),
    (T("segura"), s), (T("nesse intervalo"), bloco(870, 210, "Daqui a 30 dias", "Recebo do cliente")),
    (T("capital"), bloco(1130, 210, "O que segura até lá", "Capital de giro", AMB, NAVY))]))
C.append(dict(ini=T.corte("Sem ele"), foto=Foto(f"{P}/ph/L5900129.jpg", (90, 460, 990, 1340), (.6, .42)),
              els=[(0, titulo(["Até quem vende", "bem se aperta"]))]))
# solução 1
t1 = titulo(["Receba antes,", "pague depois"], "1")
C.append(dict(ini=T.corte("Primeira solução"), foto=Foto(f"{P}/ph/L7844012.jpg", (90, 460, 990, 1340), (.5, .5)), els=[(0, t1)]))
def item(y, a, b):
    im, d = camada(); cartao(d, (90, y, 990, y + 230)); visto(d, 180, y + 115)
    texto(d, 260, y + 78, a, 60, anchor="lm"); texto(d, 260, y + 155, b, 48, b=False, anchor="lm"); return im
C.append(dict(ini=T.corte("Peça uma"), fixo=t1, els=[(T("Peça uma"), item(470, "Peça uma entrada", "antes de começar")),
    (T("condição"), item(750, "Melhore a condição", "para quem paga à vista")), (T("mais prazo"), item(1030, "Negocie mais prazo", "com o fornecedor"))]))
# solução 2
C.append(dict(ini=T.corte("Segunda solução"), av=1, els=[(T("Segunda solução"), faixa(["Procure", "dinheiro parado"], "2"))]))
t2 = titulo(["Procure", "dinheiro parado"], "2")
b, d = camada(); cartao(d, (130, 1180, 950, 1320), fill=RED); texto(d, 540, 1250, "Dinheiro na prateleira", 68)
C.append(dict(ini=T.corte("Produto encalhado"), foto=Foto(f"{P}/ph/L6648402.jpg", (90, 460, 990, 1340), (.5, .33)), els=[(0, t2), (T("é dinheiro"), b)]))
C.append(dict(ini=T.corte("Faça uma"), fixo=t2, els=[(T("Faça uma"), item(470, "Faça uma promoção", "do que está encalhado")),
    (T("recupere"), item(750, "Recupere o valor", "que estava parado")), (T("menos do"), item(1030, "Compre menos", "do que gira devagar"))]))
# fechamento
def pergunta(y, a, b):
    im, d = camada(); cartao(d, (90, y, 990, y + 300)); texto(d, 540, y + 105, a, 56, b=False); texto(d, 540, y + 205, b, 76, AMB); return im
C.append(dict(ini=T.corte("Antes de buscar"), els=[(0, titulo(["Antes do", "empréstimo, anote:"])), (T("anote quanto"), pergunta(490, "Quanto você tem", "para receber")),
    (T("e quanto tem"), pergunta(850, "Quanto você tem", "parado"))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), av=1, els=[(T("e me segue"), siga())]))
if __name__ == "__main__": Reel(P, C, caps, T.dur, globals().get("TROCA")).rodar()
