"""A força do Brasil, Reel 02: Quem gera emprego no Brasil é você"""
from base import *
P = sys.argv[1]; canto.preparar(P)
canto.TRONCO = dict(trechos=[(1.4, 20.2), (29.6, 35.6)], limpo=(37.4, 41.6))  # mãos transparentes na gravação
FALA = """Quem mais gera emprego no Brasil não é a gigante, é você, dono de micro ou pequena empresa. No primeiro semestre de dois mil e vinte e seis, de cada dez vagas com carteira criadas no país, quase seis vieram dos pequenos: foram quinhentas e quarenta e três mil. E tem mais: de cada cem reais pagos em salário, cerca de quarenta saem de um pequeno negócio. Você move a economia, então agora cuida da sua equipe. Primeiro, diz com clareza o que você espera de cada pessoa: tarefa, prazo e resultado. Segundo, separa quinze minutos por semana com a equipe, pra ver o que funcionou, o que travou e o que muda. Equipe que sabe pra onde vai erra menos. Se esse conteúdo é útil pra você, compartilha e me segue."""
T = Tempos(FALA, P)
class SoNoFinal(dict):
    """A primeira vez que "você," aparece na fala fica por extenso; "vc" só no pedido final."""
    vez = 0
    def get(self, w, padrao=None):
        if w == "você,": self.vez += 1; return "vc," if self.vez > 1 else w
        return padrao
caps = legendas("""Quem mais gera|*emprego no Brasil|não é a *gigante,|é *você, *dono|de *micro ou *pequena|empresa.|No primeiro semestre|de dois mil|e vinte e seis,|de cada *dez *vagas|com carteira|criadas no país,|*quase *seis vieram|dos *pequenos:|foram *quinhentas|*e *quarenta *e *três *mil.|E tem mais:|de cada *cem *reais|pagos em *salário,|cerca de *quarenta|saem de um|*pequeno *negócio.|Você *move|*a *economia,|então agora *cuida|da *sua *equipe.|Primeiro, diz|com *clareza|o que você *espera|de cada pessoa:|*tarefa, *prazo|e *resultado.|Segundo, separa|*quinze *minutos|por *semana|com a equipe,|pra ver|o que *funcionou,|o que *travou|e o que *muda.|Equipe que *sabe|*pra *onde *vai|*erra *menos.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, SoNoFinal(x=1))
C = []
C.append(dict(ini=0, fundo=("f", 8101437, .5, .4), els=[(.2, quadro(300, ["Quem mais gera", "emprego no Brasil?"], tam=72))]))
C.append(dict(ini=T("é você, dono") - .06, fundo=("f", 8422729, .5, .3), els=[(T("é você, dono"), quadro(190, ["É você, dono de", "micro ou pequena empresa"], tam=62))]))
C.append(dict(ini=T.corte("No primeiro"), fundo=("f", 36122947, .5, .5), els=[(T("No primeiro"), recorte(2, 1))]))
C.append(dict(ini=T.corte("E tem mais"), fundo=("f", 4483561, .5, .6), els=[(T("E tem mais"), recorte(2, 2))]))
C.append(dict(ini=T.corte("Você move"), fundo=("f", 17671110, .5, .5), els=[(T("então agora"), quadro(292, ["Você move a economia.", "Cuide da sua equipe."], tam=66))]))
C.append(dict(ini=T.corte("Primeiro, diz"), fundo=("f", 12885859, .68, .5), els=[(T("com clareza"), quadro(710, ["Diga com clareza", "o que você espera"], "1")),
    (T("tarefa, prazo"), etiqueta(1010, "Tarefa + prazo + resultado"))]))
C.append(dict(ini=T.corte("Segundo, separa"), fundo=("v", 7252825, 1, .5), els=[(T("quinze minutos"), quadro(790, ["Reserve 15 minutos", "por semana com a equipe"], "2", tam=58))]))
C.append(dict(ini=T("pra ver") - .06, fundo=("f", 4480982, .4, .5), els=[(T("o que funcionou"), etiqueta(320, "O que funcionou")), (T("o que travou"), etiqueta(450, "O que travou")),
    (T("o que muda"), etiqueta(580, "O que muda"))]))
C.append(dict(ini=T.corte("Equipe que"), fundo=("f", 4349746, .68, .5), els=[(T("sabe pra"), quadro(300, ["Equipe que sabe pra onde", "vai erra menos"], tam=60))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), fundo=("f", 5792871, .56, .5), els=[(T("e me segue"), desce(siga(), 640))]))
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
