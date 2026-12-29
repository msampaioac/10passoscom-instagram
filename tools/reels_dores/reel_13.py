"""Reel 13: Quem é o seu cliente ideal? (avatar no canto)"""
import sys
from kit import *
import canto
from canto import quadro, etiqueta, balao
P = sys.argv[1]
canto.preparar(P)
canto.TRONCO = dict(trechos=[(11.3, 14.5)], limpo=(2, 6.8))  # mãos erguidas e paradas por 1,6 s
FALA = """Quando perguntam pra quem você vende, você responde "pra todo mundo"? Quem fala com todo mundo não chama a atenção de ninguém, e ainda gasta tempo com quem nunca ia comprar. Primeiro, olha pra quem já compra: escolhe os seus cinco melhores clientes, aqueles que pagam em dia, voltam e dão pouco problema, e vê o que eles têm em comum, como idade, bairro, profissão ou necessidade. Segundo, pergunta pra três deles: "Por que você escolheu comprar comigo?". Anota as palavras exatas e usa no seu anúncio, no seu perfil e na sua conversa de venda. No final, completa a frase: "Eu ajudo tal pessoa a resolver tal problema". Se esse conteúdo é útil pra você, compartilha e me segue."""
ANCORAS = []
T = Tempos(FALA, P, ANCORAS)
caps = legendas("""Quando perguntam|*pra *quem *você *vende,|você responde|*"pra *todo *mundo"?|Quem fala|com *todo *mundo|não chama a atenção|*de *ninguém,|e ainda|*gasta *tempo|com quem nunca|ia *comprar.|Primeiro, olha|pra quem|*já *compra:|escolhe os seus|*cinco *melhores|*clientes,|aqueles que|*pagam *em *dia,|*voltam|e dão|*pouco *problema,|e vê o que|eles têm|*em *comum,|como *idade,|*bairro,|*profissão|ou *necessidade.|Segundo, pergunta|pra *três *deles:|"Por que você|*escolheu comprar|*comigo?".|Anota as|*palavras *exatas|e usa no|seu *anúncio,|no seu *perfil|e na sua *conversa|*de *venda.|No final,|completa a *frase:|"Eu ajudo|*tal *pessoa|a resolver|*tal *problema".|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
def item(y, s, marca=True):
    im, d = camada(); cartao(d, (80, y - 58, 1000, y + 58), fill=(16, 39, 55, 236), r=26)
    if marca: visto(d, 150, y)
    else: d.ellipse((132, y - 18, 168, y + 18), fill=AMB)
    texto(d, 226, y, s, 56, anchor="lm"); return im
C = []
C.append(dict(ini=0, fundo=("f", 30848031, .75, .5), els=[(.2, quadro(230, ["Pra quem você vende?", "“Pra todo mundo”"], tam=66))]))
C.append(dict(ini=T.corte("Quem fala"), fundo=("f", 7678605, .5, .5), els=[(T("não chama"), quadro(230, ["Falar com todos", "não atrai ninguém"], tam=66))]))
C.append(dict(ini=T("e ainda") - .06, fundo=("f", 833487, .5, .5), els=[(T("gasta tempo"), etiqueta(960, "Tempo com quem não compra", fill=RED, cor=TXT, tam=54))]))
S1 = quadro(780, ["Olhe para seus 5", "melhores clientes"], "1")
C.append(dict(ini=T.corte("Primeiro, olha"), fundo=("f", 8475146, .5, .5), els=[(T("quem já compra"), S1)]))
C.append(dict(ini=T("aqueles que") - .06, fundo=("f", 6612710, .9, .5), els=[(T("pagam em"), item(270, "Pagam em dia")), (T("voltam"), item(410, "Voltam")), (T("pouco problema"), item(550, "Dão pouco problema"))]))
C.append(dict(ini=T("e vê o") - .06, fundo=("f", 28725281, .5, .5), els=[(T("eles têm"), quadro(190, ["O que eles", "têm em comum?"])), (T("idade"), item(490, "Idade", False)), (T("bairro"), item(625, "Bairro", False)), (T("profissão"), item(760, "Profissão", False)), (T("necessidade"), item(895, "Necessidade", False))]))
C.append(dict(ini=T.corte("Segundo, pergunta"), fundo=("f", 6765523, .35, .5), els=[(T("pergunta pra"), quadro(190, ["Pergunte para", "3 deles"], "2")), (T("Por que"), balao(440, ["“Por que você escolheu", "comprar comigo?”"]))]))
C.append(dict(ini=T.corte("Anota as"), fundo=("f", 7699433, .5, .5), els=[(T("palavras exatas"), etiqueta(320, "Anote as palavras exatas", tam=56))]))
C.append(dict(ini=T("e usa no") - .06, fundo=("f", 4692171, .55, .5), els=[(T("e usa no"), quadro(190, ["Use essas", "palavras"], "2")), (T("anúncio"), item(490, "No anúncio")), (T("perfil"), item(625, "No perfil")), (T("conversa"), item(760, "Na conversa de venda"))]))
C.append(dict(ini=T.corte("No final"), fundo=("f", 6779331, .3, .5), els=[(T("completa a"), etiqueta(280, "Complete a frase", tam=56)), (T("Eu ajudo"), balao(400, ["“Eu ajudo ______", "a resolver ______”"]))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), fundo=("f", 8475204, .3, .5), els=[(T("e me segue"), siga())]))
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
