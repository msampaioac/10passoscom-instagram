"""A força do Brasil, Reel 09: A maior parte do campo é empresa de família"""
from base import *
P = sys.argv[1]; canto.preparar(P)
FALA = """Agro é só fazenda gigante? O Censo do IBGE mostra outra coisa: de cada quatro propriedades rurais do país, três são da agricultura familiar, e elas ocupam mais de dez milhões de pessoas, duas de cada três que trabalham no campo. É empresa de família, talvez como a sua. E empresa de família tem um risco: todo mundo manda e ninguém decide. Resolve com dois acordos. Primeiro, escreve quem decide o quê, com um nome só para compra, venda, dinheiro e equipe. Segundo, combina um limite: até quinhentos reais, essa pessoa decide sozinha, e acima disso a família conversa antes. Família unida ajuda, e com papel definido, ajuda muito mais. Se esse conteúdo é útil pra você, compartilha e me segue."""
T = Tempos(FALA, P)
caps = legendas("""Agro é só|*fazenda *gigante?|O Censo do *IBGE|mostra|outra coisa:|de cada *quatro|propriedades|rurais do país,|*três são da|*agricultura|*familiar,|e elas ocupam|mais de *dez|*milhões de pessoas,|*duas de cada *três|que trabalham|no *campo.|É *empresa|de *família,|talvez como a *sua.|E empresa|de família|tem um *risco:|*todo *mundo|*manda|e *ninguém *decide.|Resolve com|*dois *acordos.|Primeiro, escreve|*quem *decide|o quê,|com *um *nome só|para *compra,|*venda,|*dinheiro|e *equipe.|Segundo, combina|um *limite:|até *quinhentos|reais,|essa pessoa|decide *sozinha,|e *acima disso|a *família|*conversa antes.|Família *unida|ajuda,|e com *papel|*definido,|ajuda *muito *mais.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, fundo=("f", 1595104, .2, .5), els=[(.2, quadro(230, ["Agro é só", "fazenda gigante?"], tam=70))]))
C.append(dict(ini=T.corte("O Censo"), fundo=("f", 33747001, .5, .5), els=[(T("de cada quatro"), recorte(9, 1))]))
C.append(dict(ini=T("e elas ocupam") - .06, fundo=("f", 7658789, .55, .5), els=[(T("mais de dez"), recorte(9, 2))]))
C.append(dict(ini=T.corte("É empresa"), fundo=("f", 41329288, .5, .5), els=[(T("talvez como"), etiqueta(930, "Talvez como a sua"))]))
C.append(dict(ini=T.corte("E empresa"), fundo=("f", 36799061, .55, .5), els=[(T("todo mundo"), etiqueta(250, "Todo mundo manda")), (T("e ninguém"), etiqueta(380, "Ninguém decide"))]))
C.append(dict(ini=T.corte("Resolve com"), fundo=("f", 14299948, .5, .5), els=[(T("escreve quem"), quadro(230, ["Escreva quem", "decide o quê"], "1")),
    (T("compra"), etiqueta(515, "Compra")), (T("venda,"), etiqueta(645, "Venda")), (T("dinheiro"), etiqueta(775, "Dinheiro")), (T("equipe."), etiqueta(905, "Equipe"))]))
C.append(dict(ini=T.corte("Segundo, combina"), fundo=("f", 6170644, .5, .5), els=[(T("um limite"), quadro(230, ["Combine um limite", "de decisão"], "2"))]))
C.append(dict(ini=T("até quinhentos") - .06, fundo=("f", 6964038, .3, .5), els=[(T("até quinhentos"), conta(230, [("Até R$ 500", "1 pessoa decide")], "Acima: a família conversa"))]))
C.append(dict(ini=T.corte("Família unida"), fundo=("f", 7457020, .5, .5), els=[]))
C.append(dict(ini=T.corte("Se esse conteúdo"), fundo=("f", 5425791, .5, .5), els=[(T("e me segue"), siga())]))
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
