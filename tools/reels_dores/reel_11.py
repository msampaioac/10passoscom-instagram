"""Reel 11: Só vende por indicação (formato novo: avatar no canto, vídeos ao fundo)"""
import sys
from kit import *
import canto
from canto import quadro, etiqueta, balao
P = sys.argv[1]
canto.preparar(P)
FALA = """Se ninguém indicar você este mês, de onde vem o próximo cliente?
Indicação é ótima. O perigo é depender só dela e ficar esperando alguém lembrar de você.
Primeira solução: não espere, peça. Logo depois da entrega, com o cliente satisfeito, diga: "Que bom que você gostou. Conhece alguém que também precisa disso?" Simples assim.
Segunda solução: abra mais um caminho. Só mais um. Pode ser o seu perfil gratuito no Google, para aparecer quando alguém procurar na sua cidade, ou uma parceria com um negócio que atende o mesmo público e não concorre com você.
Teste por trinta dias e pergunte a todo cliente novo: "Como você me encontrou?"
Se esse conteúdo é útil pra você, compartilha e me segue."""
ANCORAS = [("Se esse conteúdo", 42.53), ("Que bom que", 17.09), ("Como você me", 40.62)]
T = Tempos(FALA, P, ANCORAS)
caps = legendas("""Se *ninguém *indicar|você este mês,|de onde vem|o *próximo *cliente?|Indicação é *ótima.|O perigo é|*depender *só *dela|e ficar *esperando|alguém *lembrar|de você.|
Primeira *solução:|não espere, *peça.|Logo depois|da *entrega,|com o cliente|*satisfeito, diga:|"Que bom que|você *gostou.|*Conhece *alguém|que também|*precisa disso?"|*Simples assim.|
Segunda *solução:|abra *mais *um|*caminho.|Só *mais *um.|Pode ser o seu|perfil *gratuito|no *Google,|para *aparecer|quando alguém|*procurar|na sua cidade,|ou uma *parceria|com um negócio|que atende o|*mesmo *público|e *não *concorre|com você.|
Teste por|*trinta *dias|e *pergunte a todo|cliente *novo:|"Como você me|*encontrou?"|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, fundo=("v", 6689151, 6.5, .22), els=[(.2, quadro(830, ["De onde vem", "o próximo cliente?"], tam=72))]))
C.append(dict(ini=T.corte("Indicação é"), fundo=("f", 18483778, .5, .5), els=[(T("Indicação é"), etiqueta(960, "Indicação é ótima"))]))
C.append(dict(ini=T.corte("O perigo"), fundo=("f", 6653228, .72, .5), els=[(T("O perigo"), quadro(820, ["O perigo:", "depender só dela"], tam=68))]))
C.append(dict(ini=T.corte("Primeira solução"), fundo=("v", 7308090, 5.6, .5), els=[(T("Primeira solução"), quadro(230, ["Peça a indicação", "na hora certa"], "1"))]))
C.append(dict(ini=T.corte("Logo depois"), fundo=("v", 5240899, 14.6, .5), els=[(T("Logo depois"), quadro(230, ["Logo depois", "da entrega"], "1"))]))
C.append(dict(ini=T.corte("Que bom"), fundo=("f", 7525182, .5, .4), els=[(T("Que bom"), balao(250, ["Que bom que você gostou!"])),
    (T("Conhece"), balao(500, ["Conhece alguém que", "também precisa disso?"]))]))
C.append(dict(ini=T.corte("Segunda solução"), fundo=("f", 7697319, .5, .5), els=[(T("Segunda solução"), quadro(820, ["Abra um", "segundo canal"], "2"))]))
C.append(dict(ini=T.corte("Pode ser"), fundo=("v", 5058453, 1.5, .62), els=[(T("seu perfil"), quadro(230, ["Perfil gratuito", "no Google"], "2")), (T("na sua cidade"), etiqueta(1000, "Quem procura, encontra você", tam=50))]))
C.append(dict(ini=T.corte("ou uma parceria"), fundo=("f", 7691709, .5, .5), els=[(T("ou uma parceria"), quadro(700, ["Parceria com", "outro negócio"], "2"))]))
C.append(dict(ini=T("mesmo público") - .06, fundo=("v", 7525498, 2.0, .5), els=[(0, quadro(230, ["Quem faz bolo +", "quem aluga o espaço"], tam=66)), (T("e não concorre"), etiqueta(530, "Mesmo público, sem concorrer", tam=50))]))
im1, d = camada(); cartao(d, (80, 480, 1000, 1010), fill=(16, 39, 55, 236), r=30); texto(d, 540, 560, "Como você me encontrou?", 58, AMB)
for y, s in ((680, "Indicação"), (790, "Google"), (900, "Parceria")):
    d.rounded_rectangle((150, y - 30, 210, y + 30), 10, outline=TXT, width=5); texto(d, 250, y, s, 56, anchor="lm")
C.append(dict(ini=T.corte("Teste por"), fundo=("v", 6781906, 0, .5), els=[(T("Teste por"), quadro(230, ["Teste por", "30 dias"], tam=68)), (T("Como você me"), im1)]))
C.append(dict(ini=T.corte("Se esse conteúdo"), fundo=("v", 7792462, 5.5, .5), els=[(T("e me segue"), siga())]))
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
