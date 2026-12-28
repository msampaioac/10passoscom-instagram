"""A força do Brasil, Reel 08: Mais carne em menos pasto: a lição do agro"""
from base import *
P = sys.argv[1]; canto.preparar(P)
FALA = """Em dois mil e vinte e cinco, o Brasil foi o maior produtor de carne bovina do mundo, com mais de doze milhões de toneladas, vendidas também para cento e setenta e sete países. Mas o número que mais interessa a você, empresário, é outro: desde mil novecentos e noventa, a produtividade da pecuária quase triplicou, e a área de pasto diminuiu dezoito por cento. Na sua empresa, antes de buscar mais espaço ou mais gente, descobre o que rende mais. Primeiro, divide o que sobra em cada serviço pelas horas que ele toma: noventa reais em três horas são trinta por hora, e sessenta reais em uma hora só rendem o dobro. Segundo, dá mais espaço na agenda pro que rende mais. Crescer é usar melhor o que você já tem. Se esse conteúdo é útil pra você, compartilha e me segue."""
T = Tempos(FALA, P)
class SoNoFinal(dict):
    """Troca "você," por "vc," só na chamada final."""
    vez = 0
    def get(self, w, padrao=None):
        if w != "você,": return padrao
        self.vez += 1; return "vc," if self.vez == 2 else w
caps = legendas("""Em dois mil|e vinte e cinco,|o Brasil foi|o *maior *produtor|de *carne *bovina|do mundo,|com mais de|*doze *milhões|de toneladas,|vendidas também|para *cento|*e *setenta *e *sete|*países.|Mas o *número|que mais *interessa|a você,|*empresário,|é outro:|desde mil|novecentos|e noventa,|a *produtividade|da pecuária|quase *triplicou,|e a área de *pasto|*diminuiu|*dezoito por cento.|Na *sua *empresa,|antes de buscar|mais *espaço|ou mais *gente,|descobre o que|*rende *mais.|Primeiro, divide|o que *sobra|em cada serviço|pelas *horas|que ele toma:|*noventa reais|em *três horas|são *trinta por hora,|e *sessenta reais|em *uma hora só|rendem o *dobro.|Segundo, dá|*mais *espaço|na *agenda|pro que *rende|*mais.|*Crescer é usar|*melhor o que|você *já *tem.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, SoNoFinal({"você,": "vc,"}))
C = []
C.append(dict(ini=0, fundo=("f", 38908511, .5, .5), els=[(.2, quadro(230, ["Brasil: maior produtor", "de carne bovina do mundo"], tam=60))]))
C.append(dict(ini=T("com mais de") - .06, fundo=("f", 28893428, .5, .5), els=[(T("com mais de"), recorte(8, 1))]))
C.append(dict(ini=T("vendidas também") - .06, fundo=("f", 13559095, .6, .5), els=[(T("para cento"), etiqueta(320, "Vendida para 177 países"))]))
C.append(dict(ini=T.corte("Mas o número"), fundo=("f", 35290685, .5, .5), els=[]))
C.append(dict(ini=T.corte("desde mil"), fundo=("f", 8460407, .75, .5), els=[(T("a produtividade"), recorte(8, 2))]))
C.append(dict(ini=T.corte("Na sua empresa"), fundo=("f", 40752458, .69, .5), els=[(T("descobre o que"), etiqueta(930, "Descubra o que rende mais", tam=52))]))
C.append(dict(ini=T.corte("Primeiro, divide"), fundo=("f", 8327633, .5, .5), els=[(T("o que sobra"), quadro(230, ["Divida o que sobra", "pelas horas do serviço"], "1", tam=58))]))
C.append(dict(ini=T.corte("noventa reais"), fundo=("f", 3992875, .85, .5), els=[(T("noventa reais"), conta(640, [("Serviço A: sobra", "R$ 90"), ("Tempo", "÷ 3 horas")], "= R$ 30 por hora"))]))
C.append(dict(ini=T("e sessenta reais") - .06, fundo=("f", 4677851, .5, .5), els=[(T("e sessenta reais"), conta(230, [("Serviço B: sobra", "R$ 60"), ("Tempo", "÷ 1 hora")], "= R$ 60 por hora"))]))
C.append(dict(ini=T.corte("Segundo, dá"), fundo=("f", 6170652, .5, .5), els=[(T("mais espaço na"), quadro(230, ["Dê mais agenda", "ao que rende mais"], "2"))]))
C.append(dict(ini=T.corte("Crescer é"), fundo=("f", 8470688, .5, .5), els=[(T("melhor o que"), etiqueta(250, "Use melhor o que já tem", tam=52))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), fundo=("f", 34676155, .6, .5), els=[(T("e me segue"), siga())]))
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
