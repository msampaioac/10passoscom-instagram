"""A força do Brasil, Reel 01: Quase metade do Brasil depende de um pequeno negócio"""
from base import *
P = sys.argv[1]; canto.preparar(P)
canto.MANCHA = (120, 1330, 540, 1830)  # sombra de mão na gravação da versão 3
FALA = """Empresário, você sustenta mais gente do que imagina. Quase metade do Brasil depende de um pequeno negócio: são noventa e sete milhões de pessoas, segundo o Sebrae, e mais de quarenta e três milhões vivem direto da renda do dono. Quando a sua empresa vai bem, tem aluguel pago, mesa cheia e filho na escola, na sua casa e na casa de quem trabalha com você. Mas quando vai mal, todo mundo sente. Por isso, gestão não é burocracia, é proteção. Então faz a conta hoje: lista quem depende da sua empresa e calcula por quantos meses o caixa aguenta se as vendas caírem. Se a resposta te assustar, começa a reserva ainda neste mês. Se esse conteúdo é útil pra você, compartilha e me segue."""
T = Tempos(FALA, P)
caps = legendas("""*Empresário,|você *sustenta|*mais *gente|do que imagina.|*Quase *metade|do *Brasil depende|de um *pequeno|*negócio:|são *noventa *e *sete|*milhões de pessoas,|segundo o *Sebrae,|e mais de|*quarenta *e *três|*milhões vivem|direto da renda|do *dono.|Quando a sua|empresa *vai *bem,|tem *aluguel *pago,|*mesa *cheia|e *filho na *escola,|na *sua casa|e na casa de quem|*trabalha com você.|Mas quando *vai *mal,|todo mundo *sente.|Por isso, *gestão|*não é burocracia,|é *proteção.|Então *faz *a *conta|*hoje:|*lista quem depende|da sua *empresa|e *calcula|por *quantos *meses|o *caixa *aguenta|se as vendas *caírem.|Se a resposta|te *assustar,|começa a *reserva|ainda *neste *mês.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, fundo=("f", 37358114, .72, .5), els=[(.2, quadro(760, ["Você sustenta mais", "gente do que imagina"], tam=70))]))
C.append(dict(ini=T.corte("Quase metade"), fundo=("f", 1518419, .5, .5), els=[(T("Quase metade"), recorte(1, 1))]))
C.append(dict(ini=T.corte("E mais de"), fundo=("f", 6996355, .42, .5), els=[(T("E mais de"), recorte(1, 2))]))
C.append(dict(ini=T.corte("Quando a sua"), fundo=("v", 5990511, 13, .42), els=[(T("tem aluguel"), etiqueta(850, "Aluguel pago")), (T("mesa cheia"), etiqueta(980, "Mesa cheia"))]))
C.append(dict(ini=T("e filho") - .06, fundo=("v", 5183601, 4, .6), els=[(T("filho na"), etiqueta(980, "Filho na escola"))]))
C.append(dict(ini=T.corte("Na sua casa"), fundo=("f", 4353574, .45, .5), els=[(T("na casa de quem"), quadro(780, ["Na sua casa e na casa", "de quem trabalha com você"], tam=62))]))
C.append(dict(ini=T.corte("Mas quando vai"), fundo=("v", 8298286, 12.5, .52), els=[(T("todo mundo"), etiqueta(290, "Todo mundo sente", fill=RED, cor=TXT))]))
C.append(dict(ini=T.corte("Por isso"), fundo=("f", 4484047, .5, .5), els=[(T("gestão não"), quadro(780, ["Gestão não é burocracia.", "É proteção."], tam=64))]))
C.append(dict(ini=T.corte("Então faz"), fundo=("v", 7026689, 0, .5), els=[(T("lista quem"), quadro(560, ["Liste quem depende", "da sua empresa"], "1"))]))
C.append(dict(ini=T.corte("e calcula"), fundo=("f", 8296969, .5, .5), els=[(T("e calcula"), quadro(230, ["Calcule o fôlego", "do seu caixa"], "2")),
    (T("o caixa aguenta"), conta(480, [("Dinheiro no caixa", "R$ 12.000"), ("÷ Gastos fixos do mês", "R$ 8.000")], "= 1 mês e meio de fôlego"))]))
C.append(dict(ini=T.corte("Se a resposta"), fundo=("f", 5668885, .66, .5), els=[(T("começa a reserva"), etiqueta(980, "Comece a reserva neste mês"))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), fundo=("f", 3983712, .48, .5), els=[(T("e me segue"), desce(siga(), 640))]))
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
