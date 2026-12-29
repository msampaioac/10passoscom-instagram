"""A força do Brasil, Reel 11 (teste): Quem move o Brasil"""
from base import *
P = sys.argv[1]; canto.preparar(P)
FALA = """Quem move o Brasil acorda cedo e abre a porta do próprio negócio. De cada cem reais que o país produz, oitenta e quatro vêm de fora da administração pública, segundo o IBGE. E pra cada empregado do setor público, tem quatro trabalhando no setor privado. A escola, o hospital e a estrada são pagos com imposto, e esse dinheiro nasce do trabalho de quem produz, vende e compra. Então, empresário, nunca se ache pequeno: você gera renda, emprego e futuro. Quer fazer a economia girar ainda mais? Primeiro, troca uma compra de fora por uma empresa da sua cidade. Segundo, indica hoje um pequeno negócio nas suas redes e marca o dono. Quando quem empreende cresce, o Brasil cresce junto. Se esse conteúdo é útil pra você, compartilha e me segue."""
T = Tempos(FALA, P)
caps = legendas("""Quem *move|o *Brasil|*acorda *cedo|e *abre *a *porta|do *próprio *negócio.|De cada *cem *reais|que o país produz,|*oitenta *e *quatro|vêm *de *fora|da administração|pública,|segundo o *IBGE.|E pra cada|empregado do|setor *público,|tem *quatro|trabalhando|no setor *privado.|A *escola,|o *hospital|e a *estrada|são pagos|com *imposto,|e esse dinheiro|*nasce *do *trabalho|de quem *produz,|*vende|e *compra.|Então,|*empresário,|nunca se ache|*pequeno:|você gera *renda,|*emprego|e *futuro.|Quer fazer|a *economia *girar|ainda mais?|Primeiro, troca|uma *compra|*de *fora|por uma empresa|da *sua *cidade.|Segundo, *indica|hoje|um *pequeno *negócio|nas suas redes|e *marca *o *dono.|Quando quem|*empreende *cresce,|o *Brasil|cresce *junto.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, fundo=("f", 5413720, .62, .5), els=[(.2, quadro(780, ["Quem move o Brasil", "abre a porta todo dia"], tam=64))]))
C.append(dict(ini=T.corte("De cada cem"), fundo=("f", 20799061, .5, .5), els=[(T("oitenta e quatro"), recorte(11, 1))]))
C.append(dict(ini=T.corte("E pra cada"), fundo=("f", 37931328, .6, .5), els=[(T("tem quatro"), recorte(11, 2))]))
C.append(dict(ini=T.corte("A escola"), fundo=("f", 8423020, .2, .5), els=[(T("escola"), etiqueta(320, "Escola"))]))
C.append(dict(ini=T("o hospital") - .06, fundo=("f", 31499386, .5, .5), els=[(T("o hospital"), etiqueta(320, "Hospital"))]))
C.append(dict(ini=T("e a estrada") - .06, fundo=("f", 7443758, .5, .5), els=[(T("e a estrada"), etiqueta(320, "Estrada")), (T("são pagos"), etiqueta(450, "Pagos com imposto"))]))
C.append(dict(ini=T("e esse dinheiro") - .06, fundo=("f", 13834327, .5, .5), els=[(T("nasce do"), etiqueta(960, "O dinheiro nasce do trabalho", tam=52))]))
C.append(dict(ini=T("vende") - .06, fundo=("f", 5424976, .5, .5), els=[(T("vende"), etiqueta(320, "De quem vende e compra", tam=52))]))
C.append(dict(ini=T.corte("Então, empresário"), fundo=("f", 4975402, .5, .5), els=[(T("você gera"), quadro(780, ["Você gera renda,", "emprego e futuro"]))]))
C.append(dict(ini=T.corte("Quer fazer"), fundo=("f", 4315571, .5, .5), els=[(T("a economia"), quadro(230, ["Faça a economia", "girar ainda mais"]))]))
C.append(dict(ini=T.corte("Primeiro, troca"), fundo=("f", 7490852, .55, .5), els=[(T("uma compra"), quadro(230, ["Compre de uma empresa", "da sua cidade"], "1", tam=56))]))
C.append(dict(ini=T.corte("Segundo, indica"), fundo=("f", 3760118, .75, .5), els=[(T("um pequeno"), quadro(230, ["Indique um pequeno", "negócio e marque o dono"], "2", tam=56))]))
C.append(dict(ini=T.corte("Quando quem"), fundo=("f", 15849438, .5, .5), els=[(T("o Brasil", 2), etiqueta(960, "Quem empreende faz crescer", tam=52))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), fundo=("f", 7697212, .55, .5), els=[(T("e me segue"), desce(siga(), 590))]))
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
