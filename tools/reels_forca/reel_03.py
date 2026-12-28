"""A força do Brasil, Reel 03: Seis em cada dez empresas não chegam a cinco anos"""
from base import *
P = sys.argv[1]; canto.preparar(P)
canto.TRONCO = dict(trechos=[(.2, 21.4)], limpo=(36.2, 37.4))  # mãos transparentes na gravação
canto.MANCHA = (110, 1290, 970, 1840)  # sombra fraca no restante; os gestos curtos ficam
FALA = """De cada dez empresas abertas no Brasil, seis fecham antes de completar cinco anos, segundo o IBGE. Abrir é coragem, mas ficar aberto é gestão, e os números mostram isso: num estudo do Sebrae, quem recebeu consultoria teve um risco de fechar sessenta e oito por cento menor. Então, o que você pode fazer agora? Primeiro, reserva uma hora por semana, sempre no mesmo dia, só pra olhar os números: quanto entrou, quanto saiu e quanto sobrou. Segundo, escolhe uma única meta pros próximos noventa dias, com valor, prazo e responsável. Quem olha a empresa toda semana corrige o erro enquanto ele é pequeno. Se esse conteúdo é útil pra você, compartilha e me segue."""
T = Tempos(FALA, P)
caps = legendas("""De cada *dez *empresas|abertas no Brasil,|*seis *fecham|antes de completar|*cinco *anos,|segundo o *IBGE.|*Abrir é *coragem,|mas *ficar *aberto|é *gestão,|e os *números|mostram isso:|num estudo do *Sebrae,|quem recebeu|*consultoria|teve um risco|de *fechar|*sessenta *e *oito|*por *cento *menor.|Então, o que você|pode fazer *agora?|Primeiro, reserva|*uma *hora|por *semana,|sempre no *mesmo *dia,|só pra olhar|os *números:|quanto *entrou,|quanto *saiu|e quanto *sobrou.|Segundo, escolhe|uma *única *meta|pros próximos|*noventa *dias,|com *valor, *prazo|e *responsável.|Quem olha a empresa|*toda *semana|*corrige o erro|enquanto ele|é *pequeno.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
C = []
C.append(dict(ini=0, fundo=("f", 8475171, .9, .5), els=[(.2, quadro(230, ["6 em cada 10 empresas", "fecham antes dos 5 anos"], tam=64))]))
C.append(dict(ini=T("antes de completar") - .06, fundo=("f", 29177654, .5, .5), els=[(T("antes de completar"), recorte(3, 1))]))
C.append(dict(ini=T.corte("Abrir é"), fundo=("f", 8475169, .47, .5), els=[(T("Abrir é"), etiqueta(250, "Abrir é coragem"))]))
C.append(dict(ini=T("mas ficar") - .06, fundo=("f", 5325006, .5, .5), els=[(T("ficar aberto"), etiqueta(900, "Ficar aberto é gestão"))]))
C.append(dict(ini=T("num estudo") - .06, fundo=("v", 4486705, 0, .42), els=[(T("num estudo"), recorte(3, 2))]))
C.append(dict(ini=T.corte("Então, o"), fundo=("v", 5173824, 4, .6), els=[]))
C.append(dict(ini=T.corte("Primeiro, reserva"), fundo=("f", 7857526, .45, .5), els=[(T("uma hora"), quadro(330, ["Reserve 1 hora", "por semana"], "1")), (T("sempre no"), etiqueta(640, "Sempre no mesmo dia"))]))
C.append(dict(ini=T("quanto entrou") - .06, fundo=("f", 6962993, .5, .5), els=[(T("quanto entrou"), conta(300, [("Entrou no mês", "R$ 10.000"), ("− Saiu no mês", "R$ 8.000")], "= Sobrou R$ 2.000"))]))
C.append(dict(ini=T.corte("Segundo, escolhe"), fundo=("v", 7196309, 0, .5), els=[(T("uma única"), quadro(230, ["Escolha 1 meta", "para os próximos 90 dias"], "2", tam=58))]))
C.append(dict(ini=T("com valor") - .06, fundo=("f", 7289725, .4, .5), els=[(T("com valor"), conta(700, [("Sobrar no mês", "R$ 3.000"), ("Prazo", "90 dias")], "Responsável: você"))]))
C.append(dict(ini=T.corte("Quem olha"), fundo=("f", 7019314, .4, .5), els=[(T("corrige o"), quadro(230, ["Olhe toda semana", "e corrija cedo"], tam=66))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), fundo=("f", 9885410, .6, .5), els=[(T("e me segue"), desce(siga(), 640))]))
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
