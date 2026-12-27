"""Reel 12: Como atrair mais clientes (avatar no canto)"""
import sys
from kit import *
import canto
from canto import quadro, etiqueta, balao
P = sys.argv[1]
canto.preparar(P)
FALA = """Você é bom no que faz, mas o telefone não toca?
O cliente não compra de quem ele não conhece. Antes de pensar em anúncio pago, arrume o básico.
Primeira solução: fale do problema que você resolve. Em vez de "faço manutenção de ar-condicionado", diga "seu ar parou de gelar? Eu resolvo na sua casa". Quem tem o problema se reconhece.
Segunda solução: vá aonde o cliente está. Escolha três lugares que ele já frequenta: um grupo do bairro, uma feira, um comércio parceiro. Toda semana, apareça em um deles com uma dica útil e um convite simples. Sem mensagem em massa.
Depois de um mês, fique onde surgiu mais conversa.
Se esse conteúdo é útil pra você, compartilha e me segue."""
ANCORAS = []
T = Tempos(FALA, P, ANCORAS)
caps = legendas("""Você é *bom|no que faz,|mas o *telefone|*não *toca?|O cliente|*não *compra de quem|ele *não *conhece.|Antes de pensar|em *anúncio *pago,|arrume o *básico.|
Primeira *solução:|fale do *problema|que você *resolve.|Em vez de|"faço *manutenção|de ar-condicionado",|diga "seu ar|*parou *de *gelar?|Eu *resolvo|na *sua *casa".|Quem tem|o *problema|se *reconhece.|
Segunda *solução:|vá *aonde|o *cliente *está.|Escolha *três *lugares|que ele já|*frequenta:|um *grupo do bairro,|uma *feira,|um *comércio|*parceiro.|Toda *semana,|apareça em um deles|com uma *dica *útil|e um *convite|*simples.|Sem mensagem|*em *massa.|
Depois de *um *mês,|fique onde surgiu|*mais *conversa.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
def lugar(y, n, s):
    im, d = camada(); cartao(d, (80, y - 62, 1000, y + 62), fill=(16, 39, 55, 236), r=26)
    d.ellipse((108, y - 42, 192, y + 42), fill=AMB); texto(d, 150, y, n, 52, NAVY); texto(d, 226, y, s, 58, anchor="lm"); return im
L = [lugar(540, "1", "Grupo do bairro"), lugar(690, "2", "Feira"), lugar(840, "3", "Comércio parceiro")]
S2 = quadro(230, ["Vá aonde", "o cliente está"], "2")
C = []
C.append(dict(ini=0, fundo=("v", 7660187, .2, .5), els=[(.2, quadro(230, ["Bom no que faz,", "mas o telefone não toca?"], tam=66))]))
C.append(dict(ini=T.corte("O cliente não"), fundo=("v", 3796613, 0, .1), els=[(T("não compra"), quadro(230, ["Ninguém compra de", "quem não conhece"], tam=66))]))
C.append(dict(ini=T.corte("Antes de pensar"), fundo=("f", 40012869, .5, .45), els=[(T("arrume o"), etiqueta(960, "Primeiro, arrume o básico"))]))
C.append(dict(ini=T.corte("Primeira solução"), fundo=("f", 5463583, .5, .5), els=[(T("Primeira solução"), quadro(230, ["Fale do problema", "que você resolve"], "1"))]))
def frase(y, cor, tit, linhas):
    im, d = camada(); h = 120 + 74 * len(linhas); cartao(d, (80, y, 1000, y + h), fill=TXT, r=30); cartao(d, (80, y, 1000, y + 84), fill=cor, r=30)
    d.rectangle((80, y + 50, 1000, y + 84), fill=cor); texto(d, 540, y + 43, tit, 46, TXT if cor == RED else NAVY)
    for i, s in enumerate(linhas): texto(d, 540, y + 84 + 52 + i * 74, s, 54, NAVY)
    return im
R1 = frase(230, RED, "Em vez de", ["“Faço manutenção de", "ar-condicionado”"]); R2 = frase(540, AMB, "Diga", ["“Seu ar parou de gelar?", "Eu resolvo na sua casa”"])
C.append(dict(ini=T.corte("Em vez de"), fundo=("f", 32588555, .5, .3), els=[(T("Em vez de"), R1)]))
C.append(dict(ini=T.corte("diga seu ar"), fundo=("v", 8943403, 1, .04), els=[(0, R1), (T("diga seu"), R2)]))
C.append(dict(ini=T.corte("Segunda solução"), fundo=("v", 4625286, 1.0, .47), els=[(T("Segunda solução"), S2), (T("um grupo"), L[0])]))
C.append(dict(ini=T.corte("uma feira"), fundo=("v", 14614813, 4.0, .55), els=[(0, S2), (0, L[0]), (T("uma feira"), L[1]), (T("um comércio"), L[2])]))
C.append(dict(ini=T("parceiro") - .06, fundo=("f", 8422724, .45, .5), els=[(0, S2), (0, L[0]), (0, L[1]), (0, L[2])]))
C.append(dict(ini=T.corte("Toda semana"), fundo=("v", 7976535, .5, .47), els=[(T("Toda semana"), quadro(230, ["Toda semana:", "uma dica e um convite"], tam=64)), (T("sem mensagem"), etiqueta(540, "Sem mensagem em massa", fill=RED, cor=TXT))]))
C.append(dict(ini=T.corte("Depois de um"), fundo=("f", 3856116, .45, .5), els=[(T("Depois de um"), quadro(780, ["Depois de 1 mês, fique", "onde há mais conversa"], tam=62))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), fundo=("v", 5089224, 8, .62), els=[(T("e me segue"), siga())]))
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
