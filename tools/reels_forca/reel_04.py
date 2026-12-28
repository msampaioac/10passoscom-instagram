"""A força do Brasil, Reel 04: O negócio que muda a vida de uma família"""
from base import *
P = sys.argv[1]; canto.preparar(P)
canto.TRONCO = dict(trechos=[(10.9, 14.3)], limpo=(33.3, 34.6))  # mãos paradas no ar por 2 s na gravação
FALA = """Empreender pode mudar a vida de uma família: cerca de dois milhões e seiscentos mil brasileiros estavam no cadastro das famílias de baixa renda e, depois disso, abriram a própria empresa. E entre os empreendedores desse cadastro, mais da metade são mulheres. Atrás de cada número, tem alguém que começou com o que tinha. E se você já passou dessa fase, não esquece o que te trouxe até aqui: atender bem e gastar com cuidado. Então faz duas coisas hoje: define um valor fixo pra sua retirada, e separa uma parte do que sobra pra reinvestir. É assim que a empresa ganha força pra cuidar da sua família. Se esse conteúdo é útil pra você, compartilha e me segue."""
T = Tempos(FALA, P)
caps = legendas("""*Empreender pode|*mudar *a *vida|de uma *família:|cerca de|*dois *milhões|*e *seiscentos *mil|*brasileiros|estavam no *cadastro|das famílias|de *baixa *renda|e, depois disso,|*abriram a própria|*empresa.|E entre os|*empreendedores|desse cadastro,|mais da *metade|são *mulheres.|Atrás de|cada *número,|tem *alguém|que *começou|com *o *que *tinha.|E se você já passou|dessa fase,|não *esquece|o que te trouxe|até aqui:|*atender *bem|e *gastar|com *cuidado.|Então faz|*duas *coisas *hoje:|define um|*valor *fixo|pra sua *retirada,|e *separa uma parte|do que *sobra|pra *reinvestir.|É assim que|a *empresa|ganha *força|pra *cuidar|da *sua *família.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, fundo=("f", 7358409, .5, .5), els=[(.2, quadro(125, ["Empreender pode mudar", "a vida de uma família"], tam=60))]))
C.append(dict(ini=T.corte("cerca de"), fundo=("f", 29221025, .5, .6), els=[(T("cerca de"), recorte(4, 1))]))
C.append(dict(ini=T("depois disso") - .06, fundo=("f", 6461199, .53, .5), els=[(T("abriram a"), etiqueta(930, "Abriram a própria empresa"))]))
C.append(dict(ini=T.corte("E entre os"), fundo=("f", 6461157, .4, .5), els=[]))
C.append(dict(ini=T("desse cadastro") - .06, fundo=("f", 7256925, .6, .5), els=[(T("desse cadastro"), recorte(4, 2))]))
C.append(dict(ini=T.corte("Atrás de"), fundo=("f", 33495913, .6, .5), els=[(T("que começou"), etiqueta(320, "Começou com o que tinha"))]))
C.append(dict(ini=T.corte("E se você"), fundo=("f", 3811855, .55, .4), els=[]))
C.append(dict(ini=T.corte("atender bem"), fundo=("f", 4440852, .5, .5), els=[(T("atender bem"), etiqueta(320, "Atender bem")), (T("gastar com"), etiqueta(450, "Gastar com cuidado"))]))
C.append(dict(ini=T.corte("Então faz"), fundo=("f", 7542641, .5, .5), els=[(T("define um"), quadro(230, ["Defina um valor fixo", "para a sua retirada"], "1")),
    (T("valor fixo"), conta(500, [("Retirada", "R$ 2.500"), ("Data", "todo dia 5")], "Sem tirar aos poucos"))]))
C.append(dict(ini=T("separa uma parte") - .06, fundo=("f", 4492076, .5, .5), els=[(T("separa uma parte"), quadro(230, ["Separe uma parte", "para reinvestir"], "2")),
    (T("do que sobra"), conta(500, [("Reserva", "R$ 600"), ("Equipamento", "R$ 600"), ("Divulgação", "R$ 300")], "Sobra do mês: R$ 1.500"))]))
C.append(dict(ini=T.corte("É assim"), fundo=("f", 5727738, .57, .5), els=[(T("ganha força"), etiqueta(195, "Empresa forte cuida da família", tam=50))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), fundo=("f", 18022030, .5, .5), els=[(T("e me segue"), desce(siga(), 640))]))
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
