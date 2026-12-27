"""Reel 03: O dinheiro entra e some"""
import sys
from kit import *
P = sys.argv[1]
FALA = """Vendeu bem na semana, e na sexta faltou dinheiro para pagar o fornecedor?
Isso acontece quando você olha só o saldo do banco. O saldo mostra hoje. Ele não avisa o que vence amanhã.
Primeira solução: anote toda entrada e toda saída no mesmo dia. Caderno, planilha ou aplicativo, tanto faz. O que não pode é confiar na memória.
Segunda solução: olhe trinta dias para a frente. Escreva o que você tem hoje, some o que vai receber e tire o que vai pagar, semana por semana. Se uma semana ficar no vermelho, você descobre a tempo de cobrar, negociar ou adiar uma compra.
Comece pelos próximos sete dias.
Se esse conteúdo é útil pra você, compartilha e me segue."""
# Vírgulas com pausa dentro de um bloco do SRT: começo da palavra seguinte.
T = Tempos(FALA, P, [("some o que", 28.88), ("e tire", 30.56), ("você descobre", 35.58), ("negociar", 37.48)])
caps = legendas("""Vendeu bem|na semana,|e na *sexta faltou|*dinheiro para|pagar o *fornecedor?|Isso acontece|quando você olha|só o *saldo|do banco.|O saldo mostra|*hoje.|Ele *não avisa|o que vence|*amanhã.|
Primeira *solução:|anote toda *entrada|e toda *saída|no *mesmo dia.|*Caderno, planilha|ou aplicativo,|tanto faz.|O que não pode|é confiar na|*memória.|
Segunda *solução:|olhe *trinta dias|para a frente.|Escreva o que|você *tem hoje,|some o que|vai *receber|e tire o que|vai *pagar,|semana por|*semana.|Se uma semana|ficar no *vermelho,|você descobre|a tempo de|*cobrar,|*negociar|ou *adiar|uma compra.|
Comece pelos|próximos *sete dias.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, av=1, els=[(.35, faixa(["O dinheiro entra", "e some?"]))]))
# dor
C.append(dict(ini=T.corte("Isso acontece"), foto=Foto(f"{P}/ph/L23496925.jpg", (90, 460, 990, 1340), (.62, .5)),
              els=[(0, titulo(["Você olha só", "o saldo do banco?"]))]))
def bloco(y, a, b, fundo, cor=TXT):
    im, d = camada(); cartao(d, (90, y, 990, y + 340), fill=fundo)
    texto(d, 540, y + 110, a, 72, cor); texto(d, 540, y + 230, b, 54, cor, b=False); return im
C.append(dict(ini=T.corte("O saldo mostra"), els=[(0, titulo(["O saldo mostra", "só o dia de hoje"])),
    (T("O saldo mostra"), bloco(470, "Hoje", "O dinheiro que está na conta", CARD)),
    (T("não avisa"), bloco(870, "Amanhã", "As contas que vão vencer", RED))]))
# solução 1
t1 = titulo(["Anote tudo o que", "entra e sai"], "1")
C.append(dict(ini=T.corte("Primeira solução"), foto=Foto(f"{P}/ph/L7675006.jpg", (90, 460, 990, 1340), (.45, .5)), els=[(0, t1)]))
def item(y, s):
    im, d = camada(); cartao(d, (140, y - 70, 940, y + 70)); visto(d, 220, y); texto(d, 290, y, s, 62, anchor="lm"); return im
nao, d = camada(); cartao(d, (140, 1130, 940, 1290), fill=RED)
for a, b in (((198, 1188), (242, 1232)), ((198, 1232), (242, 1188))): d.line((a, b), fill=TXT, width=11)
texto(d, 290, 1210, "Só na memória", 62, anchor="lm")
C.append(dict(ini=T.corte("Caderno"), fixo=t1, els=[(T("Caderno"), item(550, "Caderno")), (T("planilha"), item(725, "Planilha")),
    (T("aplicativo"), item(900, "Aplicativo")), (T("confiar"), nao)]))
# solução 2
C.append(dict(ini=T.corte("Segunda solução"), av=1, els=[(T("Segunda solução"), faixa(["Olhe os próximos", "30 dias"], "2"))]))
t2 = titulo(["Olhe os próximos", "30 dias"], "2")
def linha(y, nome, valor, cor=TXT, fundo=None, tam=58):
    im, d = camada()
    if fundo: cartao(d, (90, y - 80, 990, y + 80), fill=fundo)
    texto(d, 140, y, nome, tam, cor, anchor="lm"); texto(d, 940, y, valor, tam, cor, anchor="rm"); return im
base, d = camada(); cartao(d, (90, 450, 990, 1020), outline=LINE)
for y in (640, 830): d.line((140, y, 940, y), fill=LINE, width=3)
C.append(dict(ini=T.corte("Escreva o que"), fixo=t2, els=[(0, base), (0, exemplo(1300)), (T("tem hoje"), linha(545, "Tenho hoje", "R$ 800")),
    (T("vai receber"), linha(735, "Vou receber", "+ R$ 1.200")), (T("vai pagar"), linha(925, "Vou pagar", "− R$ 2.300")),
    (T("semana por semana") + .1, linha(1130, "Vai faltar", "R$ 300", NAVY, AMB, 72))]))
def semana(k, s, ruim=False):
    im, d = camada(); x = 90 + k * 230
    cartao(d, (x, 460, x + 210, 720), fill=RED if ruim else CARD, r=22)
    texto(d, x + 105, 525, "Semana", 42, b=False); texto(d, x + 105, 590, str(k + 1), 64)
    texto(d, x + 105, 670, s, 44, TXT if ruim else AMB); return im
def acao(y, s):
    im, d = camada(); visto(d, 200, y); texto(d, 265, y, s, 62, anchor="lm"); return im
sub, d = camada(); texto(d, 540, 850, "Dá tempo de agir:", 54, AMB)
C.append(dict(ini=T.corte("Se uma semana"), fixo=t2, els=[(0, exemplo(1320)), (0, semana(0, "Sobra")), (0, semana(1, "Sobra")), (0, semana(2, "?")), (0, semana(3, "Sobra")),
    (T("vermelho"), semana(2, "Falta", True)), (T("você descobre"), sub), (T("cobrar"), acao(960, "Cobrar quem deve")),
    (T("negociar"), acao(1075, "Negociar o prazo")), (T("adiar"), acao(1190, "Adiar uma compra"))]))
# fechamento
C.append(dict(ini=T.corte("Comece pelos"), foto=Foto(f"{P}/ph/L5239790.jpg", (90, 460, 990, 1340), (.5, .5)),
              els=[(0, titulo(["Comece pelos", "próximos 7 dias"]))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), av=1, els=[(T("e me segue"), siga())]))
if __name__ == "__main__": Reel(P, C, caps, T.dur, globals().get("TROCA")).rodar()
