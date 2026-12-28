"""A força do Brasil, Reel 07: O Brasil alimenta 800 milhões de pessoas"""
from base import *
P = sys.argv[1]; canto.preparar(P)
FALA = """O Brasil produz comida para cerca de oitocentos milhões de pessoas, contando os brasileiros, segundo estimativa da Embrapa. É quase quatro vezes a nossa população, e a nossa fatia no mundo cresceu. E como o produtor consegue, sem controlar a chuva nem o preço? Antes de plantar, ele calcula quanto precisa colher pra pagar a safra. Faz o mesmo na sua empresa: primeiro, divide os gastos fixos do mês pelo que sobra em cada venda. Quatro mil e quinhentos reais de gastos, com quinze de sobra por venda, dão trezentas vendas. Segundo, transforma isso em meta do dia: trezentas vendas em vinte e cinco dias são doze por dia. Colheita boa começa antes do plantio. Se esse conteúdo é útil pra você, compartilha e me segue."""
T = Tempos(FALA, P)
caps = legendas("""O Brasil *produz|*comida para|cerca de|*oitocentos *milhões|de pessoas,|contando|os *brasileiros,|segundo estimativa|da *Embrapa.|É quase *quatro *vezes|a nossa *população,|e a nossa fatia|no mundo *cresceu.|E como o *produtor|consegue,|sem controlar|a *chuva|nem o *preço?|*Antes de plantar,|ele *calcula|quanto precisa *colher|pra *pagar *a *safra.|Faz o *mesmo|na *sua *empresa:|primeiro, divide|os *gastos *fixos|do mês|pelo que *sobra|em *cada *venda.|*Quatro *mil|e *quinhentos reais|de gastos,|com *quinze|de sobra|por venda,|dão *trezentas|*vendas.|Segundo, transforma|isso em *meta|*do *dia:|*trezentas vendas|em *vinte|*e *cinco dias|são *doze por dia.|*Colheita *boa|começa *antes|do *plantio.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, fundo=("f", 37121072, .5, .5), els=[(.2, quadro(230, ["O Brasil alimenta", "800 milhões de pessoas"], tam=66))]))
C.append(dict(ini=T("contando os") - .06, fundo=("f", 2252584, .5, .5), els=[(T("contando os"), recorte(7, 1))]))
C.append(dict(ini=T("e a nossa fatia") - .06, fundo=("f", 2965707, .6, .5), els=[(T("e a nossa fatia"), recorte(7, 2))]))
C.append(dict(ini=T.corte("E como o"), fundo=("f", 17437555, .6, .5), els=[(T("sem controlar"), etiqueta(320, "Sem controlar a chuva")), (T("nem o preço"), etiqueta(450, "Nem o preço"))]))
C.append(dict(ini=T.corte("Antes de plantar"), fundo=("f", 21711160, .75, .5), els=[(T("ele calcula"), etiqueta(320, "Primeiro, ele faz a conta", tam=52))]))
C.append(dict(ini=T.corte("Faz o mesmo"), fundo=("f", 5410129, .5, .5), els=[]))
C.append(dict(ini=T("primeiro, divide") - .06, fundo=("f", 8296978, .5, .5), els=[(T("divide os"), quadro(230, ["Divida os gastos fixos", "pela sobra por venda"], "1", tam=58))]))
C.append(dict(ini=T.corte("Quatro mil"), fundo=("f", 6969967, .5, .5), els=[(T("Quatro mil"), conta(230, [("Gastos fixos do mês", "R$ 4.500"), ("Sobra por venda", "÷ R$ 15")], "= 300 vendas por mês"))]))
C.append(dict(ini=T.corte("Segundo, transforma"), fundo=("f", 6892909, .5, .5), els=[(T("isso em meta"), quadro(230, ["Transforme isso", "em meta do dia"], "2"))]))
C.append(dict(ini=T("trezentas vendas em") - .06, fundo=("f", 7778195, .6, .5), els=[(T("trezentas vendas em"), conta(230, [("Vendas no mês", "300"), ("Dias de trabalho", "÷ 25")], "= 12 vendas por dia"))]))
C.append(dict(ini=T.corte("Colheita boa"), fundo=("f", 974314, .5, .5), els=[(T("Colheita boa"), quadro(230, ["Colheita boa começa", "antes do plantio"]))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), fundo=("f", 265216, .5, .5), els=[(T("e me segue"), siga())]))
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
