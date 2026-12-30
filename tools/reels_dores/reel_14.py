"""Reel 14: Posta todo dia e não vende (avatar no canto)"""
import sys
from kit import *
import canto
from canto import quadro, etiqueta, balao
P = sys.argv[1]
canto.preparar(P)
FALA = """Você posta, posta, posta e ninguém compra? Postar sem saber pra quê cansa você e confunde quem segue, e curtida não paga fornecedor. Primeiro, faz só três posts por semana e dá uma função pra cada um: um que ensina, respondendo uma dúvida de cliente, um que prova, mostrando o seu trabalho pronto, e um que convida, dizendo o que você vende e como comprar. Segundo, muda o que você mede: toda semana, anota quantas pessoas te chamaram e quantas compraram, e repete o tipo de post que trouxe conversa. Agora, escreve a dúvida que você mais ouve, porque ela é o seu próximo post. Se esse conteúdo é útil pra você, compartilha e me segue."""
ANCORAS = []
T = Tempos(FALA, P, ANCORAS)
caps = legendas("""Você *posta,|*posta, *posta|e *ninguém *compra?|Postar sem saber|*pra *quê|*cansa você|e *confunde|quem segue,|e *curtida|*não *paga|*fornecedor.|Primeiro, faz só|*três *posts|por semana|e dá uma *função|pra cada um:|um que *ensina,|respondendo|uma *dúvida|de cliente,|um que *prova,|mostrando o|seu *trabalho|*pronto,|e um que *convida,|dizendo o que|você *vende|e *como *comprar.|Segundo, muda|o que você *mede:|toda *semana,|anota quantas|pessoas te|*chamaram|e quantas|*compraram,|e *repete o tipo|de post que|trouxe *conversa.|Agora, escreve|a *dúvida que você|*mais *ouve,|porque ela é|o seu *próximo|*post.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
def item(y, s):
    im, d = camada(); cartao(d, (80, y - 58, 1000, y + 58), fill=(16, 39, 55, 236), r=26); visto(d, 150, y); texto(d, 226, y, s, 56, anchor="lm"); return im
C = []
C.append(dict(ini=0, fundo=("f", 33736848, .5, .5), els=[(.2, quadro(230, ["Posta todo dia", "e ninguém compra?"], tam=66))]))
C.append(dict(ini=T.corte("Postar sem"), fundo=("f", 14899692, .5, .5), els=[(T("pra quê"), quadro(230, ["Postar sem saber para quê", "cansa e confunde"], tam=58))]))
C.append(dict(ini=T("e curtida") - .06, fundo=("f", 5699851, .39, .5), els=[(T("não paga"), etiqueta(990, "Curtida não paga fornecedor", fill=RED, cor=TXT))]))
C.append(dict(ini=T.corte("Primeiro, faz"), fundo=("f", 6172482, .4, .5), els=[(T("três posts"), quadro(230, ["3 posts por semana,", "cada um com uma função"], "1", tam=56))]))
C.append(dict(ini=T("um que ensina") - .06, fundo=("f", 17094499, .5, .5), els=[(T("ensina"), quadro(230, ["Um que ensina", "Responde a uma dúvida"], tam=60))]))
C.append(dict(ini=T("um que prova") - .06, fundo=("f", 8478133, .5, .5), els=[(T("prova"), quadro(230, ["Um que prova", "Mostra o trabalho pronto"], tam=60))]))
C.append(dict(ini=T("e um que convida") - .06, fundo=("f", 12898964, .4, .5), els=[(T("convida"), quadro(230, ["Um que convida", "O que vende e como comprar"], tam=58))]))
C.append(dict(ini=T.corte("Segundo, muda"), fundo=("f", 6929190, .75, .5), els=[(T("o que você mede"), quadro(230, ["Meça conversa,", "não curtida"], "2"))]))
C.append(dict(ini=T("toda semana") - .06, fundo=("f", 4238524, .85, .5), els=[(T("toda semana"), etiqueta(280, "Anote toda semana", tam=56)), (T("chamaram"), item(430, "Quantos chamaram")), (T("compraram"), item(565, "Quantos compraram"))]))
C.append(dict(ini=T("e repete") - .06, fundo=("f", 5047098, .42, .5), els=[(T("e repete"), etiqueta(990, "Repita o que trouxe conversa"))]))
C.append(dict(ini=T.corte("Agora, escreve"), fundo=("f", 5196810, .6, .5), els=[(T("dúvida que você"), quadro(230, ["A dúvida que você mais ouve", "é o seu próximo post"], tam=56))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), fundo=("f", 7966072, .5, .5), els=[(T("e me segue"), siga())]))
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
