"""O imposto no seu dia, versão do lobo (59 segundos): um lobo realista de terno é "o Imposto" e fala em tela cheia e no canto.
Voz de biblioteca do ElevenLabs com uma camada grave de rosnado. Fontes e valores: docs/ROTEIRO_IMPOSTO_NO_SEU_DIA.md.
Comandos: fundo [cenas a refazer, separadas por vírgula], folha, video."""
from sombrio import *
import lobo_cena as LC
P = sys.argv[1]
T, caps = falas(P, """*Prazer, eu sou o *imposto, e vou te acompanhar o *dia *inteiro. Se você trabalha de *carteira *assinada, eu saio do *salário *antes de ele cair na conta. Se você é *MEI, eu venho *todo *mês, e se tem uma *pequena *empresa, eu venho em cima de *cada *venda. Foi ao *mercado? Eu já tô *dentro do *preço. A empresa comprou *estoque? *Também tô lá. Comprou um *imóvel? Eu *apareço, pra *você e pra *empresa. Vendeu com *lucro? *Apareço de *novo, pros *dois. Abriu uma *cerveja? Quase *quarenta *por *cento do preço *sou *eu, e o *bar ainda paga a *parte *dele. Resolveu *investir? Eu fico com uma *parte do que *rendeu, seu ou da *empresa. E se der *prejuízo? Na *bolsa, você *abate do próximo ganho. Mas a *pequena *empresa no Simples me paga até no *mês *ruim, porque eu olho a *venda, e *não o *lucro. E se *errar a conta, eu volto com *multa e *juros. Quer evitar *susto comigo? Me coloca no *preço *antes de vender, e me *separa no *dia em que o dinheiro entra. Se esse conteúdo é *útil pra *você, *compartilha e *segue a *10Passos.""")
PES, EMP = ("BRASILEIRO COMUM", AMB, NAVY), ("MEI E PEQUENA EMPRESA", RED, TXT)
def alt(n, nota=None): return 96 + 82 * n + (54 if nota else 14)
def ficha(y, dono, linhas, nota=None, so=None):
    """Cartão com faixa de quem paga e linhas tributo | valor. so: quantas linhas mostrar."""
    im, d = camada(); s, cor, tx = dono; h = alt(len(linhas), nota)
    cartao(d, (70, y, 1010, y + h), fill=(16, 39, 55, 244), r=28); cartao(d, (70, y, 1010, y + 84), fill=cor, r=28)
    d.rectangle((70, y + 50, 1010, y + 84), fill=cor); texto(d, 540, y + 43, s, 46, tx)
    for i, (a, b) in enumerate(linhas[:so]):
        z = y + 84 + 12 + 41 + 82 * i; assert d.textlength(a, font=fonte(44, False)) + d.textlength(b, font=fonte(50)) < 850, (a, b)
        texto(d, 106, z, a, 44, b=False, anchor="lm"); texto(d, 974, z, b, 50, AMB, anchor="rm")
        if i: d.line((106, z - 41, 974, z - 41), fill=LINE, width=2)
    if nota: assert d.textlength(nota, font=fonte(34, False)) < 870, nota; texto(d, 540, y + h - 32, nota, 34, (206, 218, 226), b=False)
    return im
C = []
def cena(frase, foto, els, x=.5, y=.5): C.append(dict(ini=T.corte(frase) if frase else 0, fundo=("f", foto, x, y), els=els))
TUDO = ((540, 1076), 1076)   # queixo parado: a cabeça cresce para cima e não encosta nos cartões
def lobo(frase, els, a=1, b=1.05, foco=TUDO): C.append(dict(ini=T.corte(frase) if frase else 0, fundo=("l", a, b, *foco), els=els))
def um(t, dono, linhas, nota=None, fonte=None, y=230):
    r = [(t, ficha(y, dono, linhas, nota))]
    return r + ([(t, fonte_(y + alt(len(linhas), nota) + 48, "Fonte: " + fonte))] if fonte else [])
lobo("", [(0, quadro(1096, ["Prazer,", "eu sou o imposto"], tam=82)), (T("e vou te"), etiqueta(1392, "O imposto no seu dia", RED, TXT, 58))])
cena("Se você trabalha", 31335990, um(T("Se você trabalha"), PES, [("INSS", "7,5% a 14%"), ("Imposto de Renda", "até 27,5%")], "Imposto de Renda zero até R$ 5.000 por mês", "INSS e Receita Federal"), x=.38)
cena("Se você é MEI", "18022034s", um(T("Se você é MEI"), ("MEI", RED, TXT), [("Guia do mês", "R$ 88,15 a R$ 93,15")], "Valores de 2027, conforme a atividade", "Sebrae"))
cena("e se tem uma", 8475161, um(T("e se tem uma"), ("PEQUENA EMPRESA NO SIMPLES", RED, TXT), [("Comércio", "a partir de 4%"), ("Serviços", "a partir de 6%")], "Alguns serviços: a partir de 15,5%", "Lei Complementar 123"), x=.5)
cena("Foi ao mercado", "4971951s", um(T("Foi ao mercado"), PES, [("ICMS", "17% a 23%"), ("PIS, Cofins e IPI", "no preço"), ("ISS, nos serviços", "2% a 5%")], "ICMS: alíquota geral, conforme o estado", "leis estaduais e LC 116"))
cena("A empresa comprou", 5156696, um(T("A empresa comprou"), EMP, [("No estoque", "ICMS, PIS, Cofins, IPI"), ("Na venda", "DAS")]))
cena("Comprou um imóvel", 7641904, um(T("pra você e"), PES, [("ITBI", "ex.: 3% do valor")]) + um(T("pra empresa"), EMP, [("ITBI", "ex.: 3% do valor")], "Quem define é a prefeitura", "Prefeitura de Belo Horizonte", 450), x=.38)
cena("Vendeu com lucro", 7579042, um(T("Vendeu com"), PES, [("Sobre o lucro", "15% a 22,5%")], "Há casos de isenção") + um(T("pros dois"), EMP, [("Sobre o lucro", "15% a 22,5%")], "Simples: pago fora da guia mensal", "Receita Federal e Lei 13.259", 500), x=.27)
cena("Abriu uma", 5858056, um(T("Quase quarenta"), PES, [("Cerveja em lata", "39,07% do preço"), ("Cachaça", "43,86% do preço")], "Estimativa com base no Impostômetro", "ES Brasil, fevereiro de 2026"), x=.42)
cena("e o bar", 4779182, um(T("e o bar"), EMP, [("O bar paga", "a guia do MEI"), ("ou", "a guia do Simples")]), x=.75)
cena("Resolveu investir", 27742643, um(T("Resolveu"), PES, [("Renda fixa", "22,5% a 15%"), ("Ações", "15%"), ("Day trade", "20%")]) + um(T("da empresa", 1), EMP, [("Renda fixa", "22,5% a 15%"), ("Ações", "15%")], "Sobre o rendimento. Empresa no Simples", "Receita Federal e CRC-SP", 610), x=.5)
C[-1]["esc"] = .5
lobo("E se der", [], 1.34, 1.42, ((540, 760), 800))
cena("Na bolsa", "17781647c", um(T("Na bolsa"), PES, [("Perdeu em ações?", "abate do ganho")], "Só de ganhos futuros na bolsa", "Receita Federal"), x=1)
SIM = ("PEQUENA EMPRESA NO SIMPLES", RED, TXT); CT = [("Vendeu no mês", "R$ 10.000"), ("Resultado", "prejuízo"), ("Simples de 4%", "R$ 400")]
cena("Mas a pequena", 10398557, [(T("Mas a"), ficha(230, SIM, CT, "Exemplo ilustrativo", 1)), (T("mês ruim"), ficha(230, SIM, CT, "Exemplo ilustrativo", 2)), (T("porque eu"), ficha(230, SIM, CT, "Exemplo ilustrativo"))])
lobo("E se errar", um(T("com multa"), ("PARA OS DOIS", AMB, NAVY), [("Multa", "75%"), ("Juros", "Selic")], "Quando a Receita faz a cobrança", "Receita Federal", 1096), 1.02, 1.08)
lobo("Quer evitar", [(T("Quer evitar"), topo(1096, "COMO EVITAR O SUSTO")), (T("Me coloca"), quadro(1212, ["Coloque no preço", "antes de vender"], "1"))], 1.03, 1)
lobo("e me separa", [(0, topo(1096, "COMO EVITAR O SUSTO")), (T("e me separa"), quadro(1212, ["Separe no dia", "em que o dinheiro entra"], "2", 58))], 1.06, 1.08)
lobo("Se esse conteúdo", [(T("e segue"), placa(540, 1370, "Siga @10passoscom", RED, TXT, 62))], 1.06, 1)
for c in C: c["els"] = [(max(t, c["ini"]), e) for t, e in c["els"]]
if __name__ == "__main__":
    for c in C: c["ini"] = round(c["ini"] * FPS) / FPS
    if sys.argv[2] == "fundo":
        so = [int(k) for k in sys.argv[3].split(",")] if len(sys.argv) > 3 else None; LC.ligar(P, T.dur)
        if not so: som(P, T.dur, [.15] + [c["ini"] for c in C[1:] if c["fundo"][0] == "l"], f"{P}/uivo.wav")
        LC.fundo(P, C, T.dur, so)
    else: canto.rodar(P, C, caps, T.dur)
