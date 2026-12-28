"""A força do Brasil, Reel 05: 42 milhões querem abrir um negócio. E você, está pronto?"""
from base import *
P = sys.argv[1]; canto.preparar(P)
FALA = """Empresário, quarenta e dois milhões de brasileiros querem abrir um negócio nos próximos três anos, e no mundo, só a Índia tem mais gente com esse plano. Ter a própria empresa já é o segundo maior sonho do brasileiro, atrás apenas da casa própria. Muita gente quer estar onde você já está, e isso é orgulho, mas também é aviso: vem mais concorrência. Então sai na frente com dois testes. Primeiro, pede pra um amigo comprar de você como se fosse um cliente novo, e te contar onde travou. Segundo, compra em dois concorrentes, e anota o que cada um faz melhor. Depois, escolhe um ponto e melhora ainda nesta semana. Se esse conteúdo é útil pra você, compartilha e me segue."""
T = Tempos(FALA, P)
caps = legendas("""*Empresário,|*quarenta *e *dois|*milhões de brasileiros|querem *abrir|*um *negócio|nos próximos|*três *anos,|e no mundo,|só a *Índia|tem mais gente|com esse plano.|Ter a *própria|*empresa já é|o *segundo|*maior *sonho|do brasileiro,|atrás apenas|da *casa *própria.|Muita gente|quer estar|onde você *já *está,|e isso é *orgulho,|mas também|é *aviso:|vem mais|*concorrência.|Então *sai *na *frente|com *dois *testes.|Primeiro, pede|pra um *amigo|*comprar *de *você|como se fosse|um *cliente *novo,|e te contar|*onde *travou.|Segundo, compra|em *dois|*concorrentes,|e *anota|o que cada um|*faz *melhor.|Depois, escolhe|*um *ponto|e *melhora ainda|*nesta *semana.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, fundo=("f", 11041517, .5, .5), els=[(.2, recorte(5, 2))]))
C.append(dict(ini=T("e no mundo") - .06, fundo=("f", 1778809, .75, .5), els=[(T("só a Índia"), quadro(230, ["2º lugar no mundo,", "atrás só da Índia"], tam=64))]))
C.append(dict(ini=T.corte("Ter a"), fundo=("f", 40726672, .7, .5), els=[(T("Ter a"), recorte(5, 1))]))
C.append(dict(ini=T("atrás apenas") - .06, fundo=("f", 7579196, .45, .5), els=[(T("da casa"), etiqueta(230, "1º sonho: a casa própria", tam=54))]))
C.append(dict(ini=T.corte("Muita gente"), fundo=("f", 38209393, .55, .5), els=[(T("onde você"), etiqueta(250, "Você já está lá"))]))
C.append(dict(ini=T("mas também") - .06, fundo=("f", 20792616, .5, .5), els=[(T("vem mais"), quadro(230, ["Aviso:", "vem mais concorrência"], tam=66))]))
C.append(dict(ini=T.corte("Então sai"), fundo=("f", 36753978, .42, .5), els=[]))
C.append(dict(ini=T.corte("Primeiro, pede"), fundo=("f", 6545445, .55, .5), els=[(T("pra um amigo"), quadro(230, ["Peça a um amigo", "para comprar de você"], "1")), (T("e te contar"), etiqueta(540, "Onde ele travou?"))]))
C.append(dict(ini=T.corte("Segundo, compra"), fundo=("f", 36730431, .3, .5), els=[(T("em dois"), quadro(800, ["Compre em", "2 concorrentes"], "2"))]))
C.append(dict(ini=T("e anota") - .06, fundo=("f", 7971838, .5, .5), els=[(T("e anota"), conta(300, [("Você", "3 horas"), ("Concorrente", "20 minutos")], "Tempo para responder"))]))
C.append(dict(ini=T.corte("Depois, escolhe"), fundo=("f", 8936887, .5, .5), els=[(T("um ponto"), etiqueta(320, "1 melhoria nesta semana"))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), fundo=("f", 4442103, .6, .5), els=[(T("e me segue"), desce(siga(), 640))]))
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
