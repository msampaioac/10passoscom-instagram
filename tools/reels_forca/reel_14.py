"""A força do Brasil, Reel 14 (74 segundos): A barbearia da esquina, pequenos negócios sob regimes comunistas. Avatar na abertura e no final."""
from voz import *
P = sys.argv[1]
T, caps = falas(P, """Em *1968, um governo tomou até a *barbearia da *esquina. Foi em *Cuba, e foram mais de *cinquenta *e *cinco *mil pequenos negócios: *mercearia, *lavanderia, *sapataria. *Metade era tocada pela *família ou pelo *dono *sozinho. E não foi *só *lá. Na *União *Soviética, o comércio *privado caiu de *um *quarto das vendas pra *zero, em *cinco *anos. Na *Polônia, mais de *cinquenta *mil *lojas privadas *sumiram em *dois *anos, e quem cobrasse *acima do que o governo aceitava podia pegar até *cinco *anos de *prisão. E o *resultado no *balcão? *Fila na Polônia, e *falta de *produto em Cuba. Aí os *próprios *regimes *recuaram. A *China tinha *cento *e *quarenta *mil autônomos em *1978. *Abriu a economia e, em *2025, passou de *cento *e *oitenta *milhões de negócios *privados. *Cuba só liberou a *pequena *empresa em *2021, *cinquenta *e *três *anos depois. O pequeno negócio parece *pequeno, até o dia em que ele *some. Por isso, *valoriza a sua *liberdade de *decidir: o seu *preço, o seu *produto, o seu *cliente. E *protege ela com *gestão: saiba *quanto *custa o que você vende, e guarda *caixa pra *não *depender de ninguém. Se o seu negócio *fechasse *amanhã, do que o seu *bairro ia *sentir *falta? *Comenta *aqui. Se esse conteúdo é *útil pra *você, *compartilha e me *segue.""")
AV += [(0, 110, 0), (1766, 99999, 110)]   # avatar só na abertura e no final (3 créditos)
C = []
def cena(frase, foto, els, x=.5, y=.5): C.append(dict(ini=T.corte(frase) if frase else 0, fundo=("f", foto, x, y), els=els))
ILUS = fonte_(1150, "Imagens ilustrativas"); AVISO = fonte_(1150, "Regimes comunistas de partido único")
cena("", 41581625, [(.2, etiqueta(270, "1968", RED, TXT, 80)), (T("tomou"), quadro(350, ["O governo tomou até", "a barbearia da esquina"], tam=66))])
cena("Foi em Cuba", 1637110, [(T("Foi em Cuba"), recorte(14, 1)), (T("Foi em Cuba"), ILUS)])
cena("Metade era", 14832520, [(T("Metade era"), quadro(230, ["Metade: só a família", "ou o dono sozinho"], tam=66))])
Y, HH = 230, 760
cena("E não foi", 30116207, [(T("E não foi"), AVISO), (T("Na União"), grade(Y, HH, "Comércio privado nas vendas", "Fontes: V. Popov e dados soviéticos de 1928")),
     (T("um quarto"), barra(Y, HH, 0, 2, 24, 24, "1928", "24%", AMB, "União Soviética")), (T("zero"), barra(Y, HH, 1, 2, .5, 24, "1933", "0%", RED, "União Soviética"))])
cena("Na Polônia", 59601, [(T("Na Polônia"), recorte(14, 2)), (T("Na Polônia"), AVISO)], x=.6)
cena("e quem cobrasse", 17431265, [(T("e quem"), quadro(230, ["Cobrou acima do", "que o governo aceita?"], tam=66)), (T("até cinco anos"), etiqueta(540, "Até 5 anos de prisão", RED, TXT, 66)), (T("até cinco anos"), fonte_(650, "Lei polonesa de 2 de junho de 1947"))])
cena("E o resultado", 1604200, [(T("E o resultado"), topo(230, "O resultado no balcão")), (T("Fila na"), quadro(350, ["Polônia: fila"], tam=72))], x=.5)
cena("e falta de", 11817616, [(0, topo(230, "O resultado no balcão")), (T("e falta de"), quadro(350, ["Cuba: falta de produto"], tam=66)), (T("e falta de"), ILUS)], x=.72)
cena("Aí os próprios", 37991376, [(T("os próprios"), quadro(230, ["Os próprios regimes", "recuaram"], tam=70))], x=.55)
cena("A China", 5404043, [(T("A China"), topo(230, "CHINA, 1978")), (T("cento e quarenta"), quadro(350, ["140 mil autônomos"], tam=76))])
cena("Abriu a", 34222596, [(T("Abriu a"), recorte(14, 3))], x=.7)
cena("Cuba só", 35342062, [(T("Cuba só"), recorte(14, 4))], x=.7)
cena("O pequeno negócio", 3105409, [(T("O pequeno"), quadro(1090, ["Parece pequeno", "até o dia em que some"], tam=66))])
cena("Por isso", 8475183, [(T("valoriza"), quadro(880, ["Valorize sua liberdade", "de decidir"], tam=66)), (T("o seu preço"), placa(230, 1165, "PREÇO")), (T("o seu produto"), placa(540, 1165, "PRODUTO", RED, TXT)), (T("o seu cliente"), placa(860, 1165, "CLIENTE"))], x=.6)
cena("E protege", 5900077, [(T("com gestão"), topo(740, "PROTEJA COM GESTÃO")), (T("saiba quanto"), quadro(860, ["Saiba quanto custa", "o que você vende"], "1")), (T("guarda caixa"), quadro(1100, ["Guarde caixa para", "não depender"], "2"))], x=.7)
cena("Se o seu negócio", 10740102, [(T("fechasse"), quadro(230, ["Se você fechasse amanhã,", "o bairro sentiria falta?"], tam=62)), (T("Comenta aqui"), etiqueta(540, "Comente aqui"))], x=.62)
cena("Se esse conteúdo", 6317981, [(T("e me segue"), siga())])
for c in C: c["els"] = [(max(t, c["ini"]), e) for t, e in c["els"]]
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
