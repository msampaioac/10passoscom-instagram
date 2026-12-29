"""Reel 12: Como atrair mais clientes (avatar no canto)"""
import sys
from kit import *
import canto
from canto import quadro, etiqueta, balao
P = sys.argv[1]
canto.preparar(P)
FALA = """Você é bom no que faz, mas o telefone não toca? O cliente não compra de quem ele não conhece, então, antes de pensar em anúncio pago, arruma o básico. Primeiro, fala do problema que você resolve: em vez de "faço manutenção de ar-condicionado", diz "seu ar parou de gelar? Eu resolvo na sua casa". Quem tem o problema se reconhece. Segundo, vai aonde o cliente está: escolhe três lugares que ele já frequenta, como um grupo do bairro, uma feira e um comércio parceiro, e toda semana aparece em um deles com uma dica útil e um convite simples, sem mensagem em massa. Depois de um mês, fica onde surgiu mais conversa. Se esse conteúdo é útil pra você, compartilha e me segue."""
ANCORAS = []
T = Tempos(FALA, P, ANCORAS)
caps = legendas("""Você é *bom|no que faz,|mas o *telefone|*não *toca?|O cliente|*não *compra de quem|ele *não *conhece,|então, antes|de pensar|em *anúncio *pago,|arruma o *básico.|Primeiro, fala|do *problema|que você *resolve:|em vez de|"faço *manutenção|de ar-condicionado",|diz "seu ar|*parou *de *gelar?|Eu *resolvo|na *sua *casa".|Quem tem|o *problema|se *reconhece.|Segundo, vai|*aonde o *cliente|*está:|escolhe|*três *lugares|que ele já|*frequenta,|como um *grupo|do bairro,|uma *feira|e um *comércio|*parceiro,|e *toda *semana|aparece|em um deles|com uma *dica *útil|e um *convite|*simples,|sem mensagem|*em *massa.|Depois de *um *mês,|fica onde surgiu|*mais *conversa.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
def lugar(y, n, s):
    im, d = camada(); cartao(d, (80, y - 62, 1000, y + 62), fill=(16, 39, 55, 236), r=26)
    d.ellipse((108, y - 42, 192, y + 42), fill=AMB); texto(d, 150, y, n, 52, NAVY); texto(d, 226, y, s, 58, anchor="lm"); return im
L = [lugar(482, "1", "Grupo do bairro"), lugar(622, "2", "Feira"), lugar(762, "3", "Comércio parceiro")]
S2 = quadro(190, ["Vá aonde", "o cliente está"], "2")
C = []
C.append(dict(ini=0, fundo=("v", 7660187, .2, .5), els=[(.2, quadro(230, ["Bom no que faz,", "mas o telefone não toca?"], tam=66))]))
C.append(dict(ini=T.corte("O cliente não"), fundo=("v", 3796613, 0, .1), els=[(T("não compra"), quadro(230, ["Ninguém compra de", "quem não conhece"], tam=66))]))
C.append(dict(ini=T("então antes") - .06, fundo=("f", 40012869, .5, .45), els=[(T("arruma o"), etiqueta(960, "Primeiro, arrume o básico"))]))
C.append(dict(ini=T.corte("Primeiro fala"), fundo=("f", 5463583, .5, .5), els=[(T("do problema"), quadro(230, ["Fale do problema", "que você resolve"], "1"))]))
def frase(y, cor, tit, linhas):
    im, d = camada(); h = 120 + 74 * len(linhas); cartao(d, (80, y, 1000, y + h), fill=TXT, r=30); cartao(d, (80, y, 1000, y + 84), fill=cor, r=30)
    d.rectangle((80, y + 50, 1000, y + 84), fill=cor); texto(d, 540, y + 43, tit, 46, TXT if cor == RED else NAVY)
    for i, s in enumerate(linhas): texto(d, 540, y + 84 + 52 + i * 74, s, 54, NAVY)
    return im
R1 = frase(230, RED, "Em vez de", ["“Faço manutenção de", "ar-condicionado”"]); R2 = frase(540, AMB, "Diga", ["“Seu ar parou de gelar?", "Eu resolvo na sua casa”"])
C.append(dict(ini=T("em vez de") - .06, fundo=("f", 32588555, .5, .3), els=[(T("em vez de"), R1)]))
C.append(dict(ini=T("diz seu ar") - .06, fundo=("v", 8943403, 1, .04), els=[(0, R1), (T("diz seu"), R2)]))
C.append(dict(ini=T.corte("Segundo vai"), fundo=("v", 4625286, 1.0, .47), els=[(T("aonde o"), S2), (T("um grupo"), L[0])]))
C.append(dict(ini=T("uma feira") - .06, fundo=("v", 14614813, 4.0, .55), els=[(0, S2), (0, L[0]), (T("uma feira"), L[1])]))
C.append(dict(ini=T("e um comércio") - .06, fundo=("f", 8422724, .45, .5), els=[(0, S2), (0, L[0]), (0, L[1]), (T("um comércio"), L[2])]))
C.append(dict(ini=T("e toda semana") - .06, fundo=("v", 7976535, .5, .47), els=[(T("toda semana"), quadro(230, ["Toda semana:", "uma dica e um convite"], tam=64)), (T("sem mensagem"), etiqueta(540, "Sem mensagem em massa", fill=RED, cor=TXT))]))
C.append(dict(ini=T.corte("Depois de um"), fundo=("f", 3856116, .45, .5), els=[(T("Depois de um"), quadro(780, ["Depois de 1 mês, fique", "onde há mais conversa"], tam=62))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), fundo=("v", 5089224, 8, .62), els=[(T("e me segue"), siga())]))
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
