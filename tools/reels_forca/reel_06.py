"""A força do Brasil, Reel 06: De cada quatro reais do Brasil, um vem do agro"""
from base import *
P = sys.argv[1]; canto.preparar(P)
canto.TRONCO = dict(trechos=[(.3, 25.2)], limpo=(25.8, 28.0))  # mãos transparentes na gravação
FALA = """De cada quatro reais que o Brasil produz, um vem do agro: foram três trilhões e duzentos bilhões de reais em dois mil e vinte e cinco. E de cada quatro trabalhadores do país, um está nele, são vinte e oito milhões de pessoas. Agora presta atenção, empresário: isso não é só fazenda, é transporte, oficina, embalagem, uniforme, marmita, loja e restaurante. Você também pode vender pra essa cadeia. Então faz assim: primeiro, lista dez empresas da sua região que atendem o produtor, como cooperativa, revenda, transportadora e frigorífico. Segundo, descobre o que elas compram todo mês e quem decide a compra. Depois, oferece uma solução pronta, com prazo e preço claros. O dinheiro do agro também passa pela sua rua. Se esse conteúdo é útil pra você, compartilha e me segue."""
T = Tempos(FALA, P)
caps = legendas("""De cada *quatro *reais|que o Brasil produz,|*um vem do *agro:|foram *três *trilhões|e *duzentos *bilhões|de reais em|dois mil|e vinte e cinco.|E de cada *quatro|*trabalhadores do país,|*um está nele,|são *vinte *e *oito|*milhões *de *pessoas.|Agora presta|*atenção, empresário:|isso não é|*só *fazenda,|é *transporte,|*oficina,|*embalagem,|*uniforme,|*marmita,|*loja e *restaurante.|Você também|*pode *vender|pra essa *cadeia.|Então faz assim:|primeiro, lista|*dez *empresas|da *sua *região|que atendem|o *produtor,|como *cooperativa,|*revenda,|*transportadora|e *frigorífico.|Segundo, descobre|o que elas *compram|*todo *mês|e *quem *decide|a compra.|Depois, oferece|uma *solução *pronta,|com *prazo|e *preço *claros.|O dinheiro do *agro|também passa|pela *sua *rua.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, fundo=("f", 41001488, .5, .5), els=[(.2, quadro(230, ["De cada R$ 4 do Brasil,", "R$ 1 vem do agro"], tam=66))]))
C.append(dict(ini=T("foram três") - .06, fundo=("f", 31226915, .45, .5), els=[(T("foram três"), recorte(6, 1))]))
C.append(dict(ini=T.corte("E de cada"), fundo=("f", 30717830, .7, .5), els=[(T("E de cada"), recorte(6, 2))]))
C.append(dict(ini=T.corte("Agora presta"), fundo=("f", 4975405, .38, .5), els=[(T("isso não"), etiqueta(880, "Não é só fazenda"))]))
C.append(dict(ini=T("é transporte") - .06, fundo=("f", 20862827, 0, .5), els=[(T("é transporte"), etiqueta(320, "Transporte"))]))
C.append(dict(ini=T("oficina") - .06, fundo=("f", 6720551, .6, .5), els=[(T("oficina"), etiqueta(320, "Oficina"))]))
C.append(dict(ini=T("embalagem") - .06, fundo=("f", 4481259, .4, .5), els=[(T("embalagem"), etiqueta(320, "Embalagem")), (T("uniforme"), etiqueta(450, "Uniforme"))]))
C.append(dict(ini=T("marmita") - .06, fundo=("f", 30635719, .5, .5), els=[(T("marmita"), etiqueta(320, "Marmita")), (T("loja e"), etiqueta(450, "Loja e restaurante"))]))
C.append(dict(ini=T.corte("Você também"), fundo=("f", 5313173, .62, .5), els=[(T("pode vender"), etiqueta(250, "Você pode vender para eles", tam=52))]))
C.append(dict(ini=T.corte("Então faz"), fundo=("f", 33813082, .15, .5), els=[(T("primeiro, lista"), quadro(230, ["Liste 10 empresas", "da sua região"], "1")),
    (T("como cooperativa"), etiqueta(540, "Cooperativa e revenda", tam=52)), (T("transportadora e"), etiqueta(670, "Transportadora e frigorífico", tam=52))]))
C.append(dict(ini=T.corte("Segundo, descobre"), fundo=("f", 7541360, .7, .5), els=[(T("o que elas"), quadro(230, ["Descubra o que compram", "e quem decide"], "2", tam=54))]))
C.append(dict(ini=T.corte("Depois, oferece"), fundo=("f", 6995300, .5, .5), els=[(T("uma solução"), conta(300, [("20 marmitas × R$ 20", "R$ 400"), ("Dias de entrega", "× 22")], "= R$ 8.800 por mês"))]))
C.append(dict(ini=T.corte("O dinheiro"), fundo=("f", 29812833, .4, .5), els=[(T("também passa"), etiqueta(250, "O agro passa pela sua rua", tam=52))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), fundo=("f", 7125559, .5, .5), els=[(T("e me segue"), desce(siga(), 640))]))
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
