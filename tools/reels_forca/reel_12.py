"""A força do Brasil, Reel 12 (2 minutos): Pandemia ou hoje, quando foi pior para quem empreende?"""
from base import *
P = sys.argv[1]; canto.preparar(P)
FALA = """Pandemia ou hoje: quando foi pior pra quem empreende? Fica até o fim, que os números assustam. Na pandemia, de 2020 a 2022, no governo Bolsonaro, mais de quatro milhões e cem mil empresas fecharam. No governo Lula, de 2023 até outubro de 2026, já foram mais de nove milhões e oitocentas mil. A conta inclui MEI. E olha ano a ano: em 2022, foi mais de um milhão e seiscentas mil. Em 2025, quase dois milhões e oitocentas mil. Também abriu muita empresa nesse tempo. Agora, quem pediu socorro na Justiça. Recuperação judicial é quando a empresa não consegue pagar o que deve e pede prazo pra não quebrar. Na pandemia, foram dois mil e novecentos pedidos. De 2023 até julho de 2026, mais de sete mil e quinhentos. E as que quebraram de vez? Falências decretadas: menos de duas mil na pandemia, mais de duas mil e oitocentas agora. E isso sem lockdown. Aí vem o imposto. Em 2022, a carga tributária era de trinta e um vírgula dois por cento de tudo o que o país produz. Em 2025, chegou a trinta e dois vírgula quatro, a maior desde 2010. E um terço das indústrias aponta o imposto entre os maiores problemas. Tem empresa procurando outro país. Em 2025, a Lupo abriu uma fábrica no Paraguai, e a presidente citou os impostos daqui como motivo. Na pandemia, a Ford também fechou as fábricas no Brasil, mas por prejuízo. E a confiança? Na pandemia, a indústria perdeu a confiança e recuperou em poucos meses. Agora, já são dois anos seguidos sem confiança. Por que ficou assim? Na pandemia, teve crédito de emergência e juro de dois por cento. Muita empresa empurrou a dívida pra frente. O juro começou a subir em 2021, chegou a quinze por cento em 2025, e a conta venceu. Juro e imposto você não controla, mas a sua conta, sim. Pega tudo o que você vendeu no mês e separa quanto foi pra juros e quanto foi pra imposto. Anota e compara todo mês. Se esse número sobe, segura parcela nova e conversa com o credor antes de atrasar. E na sua empresa, qual época foi mais difícil: a pandemia ou agora? Comenta aqui. Se esse conteúdo é útil pra você, compartilha e me segue."""
T = Tempos(FALA, P)
caps = legendas("""*Pandemia *ou *hoje:|quando foi *pior|pra quem|*empreende?|Fica até o *fim,|que os números|*assustam.|Na *pandemia,|de *2020 *a *2022,|no governo|*Bolsonaro,|mais de|*quatro *milhões|e *cem *mil|empresas *fecharam.|No governo *Lula,|de *2023|até *outubro|*de *2026,|já foram|mais de|*nove *milhões|e *oitocentas *mil.|A conta|inclui *MEI.|E olha|*ano *a *ano:|em *2022,|foi mais de|*um *milhão|e *seiscentas *mil.|Em *2025,|quase|*dois *milhões|e *oitocentas *mil.|Também *abriu|muita empresa|nesse tempo.|Agora, quem|pediu *socorro|na *Justiça.|*Recuperação|*judicial|é quando a empresa|*não *consegue|*pagar o que deve|e *pede *prazo|pra não *quebrar.|Na *pandemia,|foram *dois *mil|e *novecentos|*pedidos.|De *2023|até *julho *de *2026,|mais de|*sete *mil|e *quinhentos.|E as que|*quebraram|*de *vez?|*Falências|*decretadas:|menos de|*duas *mil|na pandemia,|mais de|*duas *mil|e *oitocentas|*agora.|E isso|sem *lockdown.|Aí vem|o *imposto.|Em *2022,|a *carga|*tributária|era de *trinta|*e *um *vírgula|*dois por cento|de tudo o que|o país *produz.|Em *2025,|chegou a|*trinta *e *dois|*vírgula *quatro,|a *maior|desde *2010.|E *um *terço|das *indústrias|aponta o *imposto|entre os maiores|*problemas.|Tem empresa|procurando|*outro *país.|Em *2025,|a *Lupo|abriu uma *fábrica|no *Paraguai,|e a presidente|citou os *impostos|daqui como *motivo.|Na *pandemia,|a *Ford também|*fechou|as fábricas|no *Brasil,|mas por *prejuízo.|E a *confiança?|Na pandemia,|a *indústria|*perdeu|a *confiança|e *recuperou|em poucos *meses.|Agora, já são|*dois *anos|*seguidos|*sem *confiança.|Por que|ficou *assim?|Na *pandemia,|teve *crédito|de *emergência|e *juro de|*dois *por *cento.|Muita empresa|*empurrou|a *dívida|pra *frente.|O *juro começou|a *subir em *2021,|chegou a|*quinze *por *cento|em *2025,|e a *conta|*venceu.|Juro e *imposto|você *não *controla,|mas a *sua *conta,|*sim.|Pega tudo|o que você *vendeu|no mês|e separa quanto|foi pra *juros|e quanto foi|pra *imposto.|*Anota|e *compara|*todo *mês.|Se esse número|*sobe,|*segura|*parcela *nova|e *conversa|com o *credor|antes de *atrasar.|E na sua *empresa,|qual época|foi mais *difícil:|a *pandemia|ou *agora?|*Comenta aqui.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})

AZUL = (16, 39, 55, 240); VERM = (121, 9, 9, 244)
def lado(y, s, sub, v, fill=AZUL, tam=76):
    """Linha do placar: período, governo e número."""
    im, d = camada(); cartao(d, (80, y, 1000, y + 150), fill=fill, r=28)
    texto(d, 122, y + 50, s, 46, anchor="lm"); texto(d, 122, y + 106, sub, 40, b=False, anchor="lm")
    texto(d, 960, y + 75, v, tam, TXT if fill == VERM else AMB, anchor="rm"); return im
def topo(y, s):
    im, d = camada(); cartao(d, (80, y, 1000, y + 96), fill=AMB, r=26); texto(d, 540, y + 48, s, 52, NAVY); return im
def fonte_(y, s):
    im, d = camada(); w = d.textlength(s, font=fonte(34, False)) / 2 + 30
    cartao(d, (540 - w, y - 32, 540 + w, y + 32), fill=(8, 20, 29, 225), r=18); texto(d, 540, y, s, 34, b=False); return im
def grade(y, h, titulo_, rodape):
    """Cartão vazio do gráfico de barras."""
    im, d = camada(); cartao(d, (80, y, 1000, y + h), fill=AZUL, r=30)
    texto(d, 540, y + 62, titulo_, 50, AMB); texto(d, 540, y + h - 40, rodape, 34, b=False); return im
def barra(y, h, k, n, v, maximo, rotulo, valor, cor=AMB, sub=None):
    im, d = camada(); passo = 860 / n; cx = 110 + passo * (k + .5); base = y + h - (150 if sub is None else 176); alt = (h - 360) * v / maximo
    d.rounded_rectangle((cx - passo * .33, base - alt, cx + passo * .33, base), 14, fill=cor)
    texto(d, cx, base - alt - 34, valor, 46); texto(d, cx, base + 36, rotulo, 42)
    if sub: texto(d, cx, base + 76, sub, 32, b=False)
    return im
CLARO = (150, 170, 184)
C = []
def cena(ini, foto, els, x=.5, y=.5): C.append(dict(ini=ini, fundo=("f", foto, x, y), els=els))
A1, A2 = "2020 a 2022", "Bolsonaro, na pandemia"
B2 = "Governo Lula"
cena(0, 19536195, [(.2, quadro(230, ["Pandemia ou hoje:", "quando foi pior?"], tam=68))])
cena(T.corte("Fica até"), 7793186, [(T("que os números"), etiqueta(290, "Os números assustam"))])
cena(T.corte("Na pandemia, de"), 38150409, [(T("Na pandemia de"), topo(230, "Empresas fechadas")), (T("mais de quatro"), lado(350, A1, A2, "4,1 milhões", tam=64)), (T("mais de quatro"), fonte_(560, "Fonte: Receita Federal. Inclui MEI"))])
F = [(0, topo(230, "Empresas fechadas")), (0, lado(350, A1, A2, "4,1 milhões", tam=64)), (0, fonte_(730, "Fonte: Receita Federal. Inclui MEI"))]
cena(T.corte("No governo Lula"), 34331633, F + [(T("já foram"), lado(520, "2023 a out/2026", B2, "9,8 milhões", VERM, 64)), (T("A conta"), etiqueta(850, "A conta inclui MEI"))])
Y, HH = 210, 800; D = [("2022", 1.67, "1,67", CLARO, "Bolsonaro"), ("2023", 2.13, "2,13", AMB, "Lula"), ("2024", 2.39, "2,39", AMB, "Lula"), ("2025", 2.79, "2,79", AMB, "Lula"), ("2026", 2.50, "2,50", AMB, "até out.")]
t22, t25 = T("em 2022 foi"), T("Em 2025 quase")
tb = [t22, t25 - .5, t25 - .25, t25, t25 + 1.6]
cena(T.corte("E olha"), 8551121, [(T("ano a ano"), grade(Y, HH, "Empresas fechadas, em milhões", "Fonte: Receita Federal. Inclui MEI"))] + [(tb[k], barra(Y, HH, k, 5, v, 2.79, r, s, c, u)) for k, (r, v, s, c, u) in enumerate(D)])
cena(T.corte("Também abriu"), 4473356, [(T("abriu"), topo(700, "Empresas abertas (Receita Federal)")), (T("abriu"), lado(806, A1, A2, "11 milhões", tam=60)), (T("muita empresa"), lado(966, "2023 a set/2026", B2, "17,5 milhões", tam=60))])
cena(T.corte("Agora, quem"), 6077447, [(T("pediu socorro"), quadro(230, ["Pedir socorro", "na Justiça"]))], x=.45)
cena(T.corte("Recuperação judicial é"), 5900137, [(T("Recuperação judicial"), topo(230, "Recuperação judicial")), (T("e pede prazo"), etiqueta(400, "Pede prazo para não quebrar"))])
R1 = lado(350, A1, A2, "2.903")
cena(T.corte("Na pandemia, foram"), 5668484, [(T("Na pandemia foram"), topo(230, "Pedidos de recuperação judicial")), (T("dois mil e novecentos"), R1), (T("mais de sete"), lado(520, "2023 a jul/2026", B2, "+ de 7.500", VERM, 70)), (T("dois mil e novecentos"), fonte_(730, "Fonte: Serasa. A contagem mudou em 2025"))])
cena(T.corte("E as que"), 4846415, [(T("quebraram"), quadro(230, ["E as que quebraram", "de vez?"]))])
cena(T.corte("Falências decretadas"), 30876482, [(T("Falências"), topo(230, "Falências decretadas")), (T("menos de duas"), lado(350, A1, A2, "– de 2 mil", tam=70)), (T("mais de duas"), lado(520, "2023 a out/2026", B2, "+ de 2.800", VERM, 70)), (T("menos de duas"), fonte_(730, "Fontes: Serasa e Agrolink (2025 e 2026)")), (T("sem lockdown"), etiqueta(850, "E sem lockdown"))])
cena(T.corte("Aí vem"), 7821716, [(T("o imposto"), quadro(230, ["E o imposto?"], tam=72))], x=.6)
cena(T.corte("Em 2022, a carga"), 9434443, [(T("a carga"), topo(230, "Carga tributária")), (T("trinta e um"), lado(350, "2022", "Governo Bolsonaro", "31,2%")), (T("trinta e dois"), lado(520, "2025", B2, "32,4%", VERM)), (T("trinta e um"), fonte_(730, "Fonte: Tesouro Nacional, em % do PIB")), (T("a maior"), etiqueta(850, "A maior desde 2010"))])
cena(T.corte("E um terço"), 27102106, [(T("um terço"), quadro(230, ["33,3% das indústrias", "citam o imposto"], tam=66)), (T("um terço"), fonte_(500, "Fonte: CNI, 2º trimestre de 2026"))], x=.6)
cena(T.corte("Tem empresa"), 17761703, [(T("outro país"), etiqueta(300, "Procurando outro país"))])
cena(T.corte("Em 2025, a Lupo"), 32048352, [(T("Lupo"), topo(850, "Lupo, 2025")), (T("abriu uma"), etiqueta(1015, "Abriu fábrica no Paraguai"))], x=.42)
cena(T("e a presidente") - .06, 15595843, [(T("e a presidente"), topo(230, "Lupo, 2025")), (T("citou os"), etiqueta(400, "Motivo citado: impostos", fill=RED, cor=TXT)), (T("citou os"), fonte_(505, "A empresa continua produzindo no Brasil"))], x=.6)
cena(T.corte("Na pandemia, a Ford"), 31326403, [(T("Ford"), topo(230, "Ford, 2021")), (T("fechou as"), etiqueta(400, "Fechou as fábricas no Brasil", tam=50)), (T("mas por"), etiqueta(525, "Motivo: prejuízo", fill=RED, cor=TXT))])
cena(T.corte("E a confiança"), 8428065, [(T("confiança"), quadro(990, ["E a confiança?"], tam=72))], x=.46)
cena(T.corte("Na pandemia, a indústria"), 4492087, [(T("a indústria"), topo(230, "Confiança da indústria")), (T("perdeu"), lado(350, "Pior mês de 2020", "Pandemia", "34,5", VERM)), (T("e recuperou"), lado(520, "Agosto de 2020", "Pandemia", "57")), (T("perdeu"), fonte_(730, "Fonte: CNI. Abaixo de 50, falta confiança"))])
cena(T.corte("Agora, já são"), 11667731, [(T("Agora já"), topo(230, "Confiança da indústria")), (T("dois anos"), lado(350, "Dezembro de 2026", "24 meses abaixo de 50", "42,2", VERM)), (T("dois anos"), fonte_(560, "Fonte: CNI. Abaixo de 50, falta confiança"))])
cena(T.corte("Por que ficou"), 24350605, [(T("Por que"), quadro(230, ["Por que ficou assim?"], tam=66))])
cena(T.corte("Na pandemia, teve"), 5934222, [(T("teve crédito"), etiqueta(225, "Crédito de emergência")), (T("juro de"), etiqueta(345, "Juro básico: 2% ao ano"))], x=.47)
cena(T.corte("Muita empresa", 2), 8069139, [(T("empurrou"), quadro(200, ["Dívida empurrada", "para a frente"]))])
S = [("2020", 2, "2%", CLARO), ("2022", 13.75, "13,75%", CLARO), ("2025", 15, "15%", AMB), ("2026", 13.75, "13,75%", AMB)]
ts = [T("O juro"), T("subir em"), T("quinze"), T("em 2025 e a")]
cena(T.corte("O juro começou"), 32068929, [(T("O juro"), grade(Y, 760, "Juro básico (Selic), ao ano", "Fonte: Banco Central"))] + [(ts[k], barra(Y, 760, k, 4, v, 15, r, s, c, "Bolsonaro" if k < 2 else "Lula")) for k, (r, v, s, c) in enumerate(S)])
cena(T("e a conta venceu") - .06, 8297227, [(T("e a conta venceu"), etiqueta(950, "A conta venceu", fill=RED, cor=TXT, tam=62))], x=.45)
cena(T.corte("Juro e imposto"), 13977914, [(T("mas a sua"), quadro(230, ["A sua conta,", "você controla"]))])
def linha(y, s, v, fill=AZUL):
    im, d = camada(); cartao(d, (80, y, 1000, y + 116), fill=fill, r=26); texto(d, 126, y + 58, s, 52, anchor="lm"); texto(d, 954, y + 58, v, 60, AMB, anchor="rm"); return im
cena(T.corte("Pega tudo"), 5410118, [(T("você vendeu"), linha(340, "Vendeu no mês", "R$ 10.000")), (T("juros e quanto"), linha(472, "Pagou de juros", "R$ 600")), (T("imposto anota"), linha(604, "Pagou de imposto", "R$ 500")), (T("imposto anota") + .35, topo(736, "R$ 1.100 = 11% da venda")), (T("você vendeu"), fonte_(880, "Exemplo ilustrativo"))], x=.3)
cena(T.corte("Anota e"), 8640107, [(T("e compara"), etiqueta(230, "Anote e compare todo mês"))], x=.55)
cena(T.corte("Se esse número"), 8085267, [(T("segura parcela"), quadro(230, ["Subiu? Segure", "parcela nova"], "1"))])
cena(T("e conversa") - .06, 2422280, [(T("e conversa"), quadro(820, ["Converse com o credor", "antes de atrasar"], "2", tam=54))], x=.3)
cena(T.corte("E na sua"), 35704478, [(T("qual época"), quadro(200, ["Pandemia ou agora:", "qual foi pior?"])), (T("Comenta aqui"), etiqueta(980, "Comente aqui"))])
cena(T.corte("Se esse conteúdo"), 12935085, [(T("e me segue"), desce(siga(), 640))], x=.35)
for c in C: c["els"] = [(max(t, c["ini"]), e) for t, e in c["els"]]
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
