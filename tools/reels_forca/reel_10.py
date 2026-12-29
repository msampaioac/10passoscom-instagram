"""A força do Brasil, Reel 10: O que o agro sabe sobre vender para o mundo"""
from base import *
P = sys.argv[1]; canto.preparar(P)
FALA = """De janeiro a novembro de dois mil e vinte e seis, o agro brasileiro vendeu cento e sessenta e quatro bilhões de dólares para o mundo. É quase meio bilhão de dólares por dia, e quarenta e seis por cento de tudo o que o Brasil exporta. Somos os maiores exportadores do mundo de café, açúcar, suco de laranja, soja e carne bovina. E ninguém chega lá no improviso: comprador de fora exige qualidade igual em toda entrega, e o seu cliente também. Então faz dois ajustes hoje. Primeiro, tira uma foto do seu produto ou serviço bem feito e compara cada entrega com ela. Segundo, antes de um pedido grande ou diferente, mostra uma amostra e espera o cliente aprovar. Quem entrega sempre igual vende de novo, no bairro ou no mundo. Se esse conteúdo é útil pra você, compartilha e me segue."""
T = Tempos(FALA, P)
caps = legendas("""De janeiro|a novembro|de dois mil|e vinte e seis,|o *agro *brasileiro|vendeu *cento|*e *sessenta *e *quatro|*bilhões de dólares|para o *mundo.|É quase|*meio *bilhão|de dólares *por *dia,|e *quarenta *e *seis|*por *cento de tudo|o que o Brasil|*exporta.|Somos os *maiores|*exportadores|do mundo|de *café,|*açúcar,|*suco de laranja,|*soja|e *carne bovina.|E ninguém|chega lá|no *improviso:|comprador de fora|exige *qualidade|*igual em toda|entrega,|e o *seu *cliente|também.|Então faz|*dois *ajustes|hoje.|Primeiro, tira|uma *foto|do seu produto|ou serviço|*bem *feito|e *compara|cada *entrega|com ela.|Segundo, antes|de um pedido|*grande|ou *diferente,|mostra|uma *amostra|e espera o cliente|*aprovar.|Quem entrega|*sempre *igual|*vende *de *novo,|no bairro|ou no *mundo.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, fundo=("f", 39978004, .4, .5), els=[(.2, quadro(230, ["US$ 164 bilhões", "do agro para o mundo"], tam=66))]))
C.append(dict(ini=T.corte("É quase meio"), fundo=("f", 35421778, .5, .5), els=[(T("É quase meio"), recorte(10, 1))]))
C.append(dict(ini=T.corte("Somos os maiores"), fundo=("f", 37828492, .75, .5), els=[(T("Somos os maiores"), recorte(10, 2))]))
C.append(dict(ini=T("café") - .06, fundo=("f", 23017740, .5, .5), els=[(T("café"), etiqueta(320, "Café"))]))
C.append(dict(ini=T("açúcar") - .06, fundo=("f", 9622885, .5, .5), els=[(T("açúcar"), etiqueta(320, "Açúcar"))]))
C.append(dict(ini=T("suco de") - .06, fundo=("f", 5668181, .5, .5), els=[(T("suco de"), etiqueta(320, "Suco de laranja"))]))
C.append(dict(ini=T("soja") - .06, fundo=("f", 31226914, .5, .5), els=[(T("soja"), etiqueta(320, "Soja")), (T("e carne bovina"), etiqueta(450, "Carne bovina"))]))
C.append(dict(ini=T.corte("E ninguém"), fundo=("f", 7018659, .5, .5), els=[(T("exige qualidade"), quadro(230, ["Qualidade igual", "em toda entrega"]))]))
C.append(dict(ini=T("e o seu cliente") - .06, fundo=("f", 10460961, .5, .5), els=[(T("e o seu cliente"), etiqueta(320, "O seu cliente também quer", tam=52))]))
C.append(dict(ini=T.corte("Primeiro, tira"), fundo=("f", 693267, .45, .5), els=[(T("uma foto"), quadro(230, ["Fotografe o bem feito", "e compare cada entrega"], "1", tam=56))]))
C.append(dict(ini=T.corte("Segundo, antes"), fundo=("f", 6580005, .5, .5), els=[(T("antes de"), quadro(230, ["Pedido grande?", "Mostre uma amostra"], "2", tam=60))]))
C.append(dict(ini=T.corte("Quem entrega"), fundo=("f", 5847172, .5, .5), els=[(T("vende de novo"), etiqueta(250, "Entrega igual, cliente volta", tam=52))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), fundo=("f", 7125704, .5, .5), els=[(T("e me segue"), siga())]))
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
