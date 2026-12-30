"""Reel 15: Tá caro, o outro faz por menos (avatar no canto)"""
import sys
from kit import *
import canto
from canto import quadro, etiqueta, balao
P = sys.argv[1]
canto.preparar(P)
FALA = """O cliente disse: "o outro faz por menos". O que você responde? Se a resposta é sempre desconto, você ensina o cliente a olhar só o preço, e sempre vai existir alguém mais barato. Primeiro, mostra a diferença: em vez de mandar só o valor, lista o que está incluído, como prazo, material, garantia e atendimento, e pergunta: "o outro orçamento inclui isso?". Muitas vezes, não inclui. Segundo, oferece duas opções: uma completa e uma mais simples, com menos itens. Se o cliente quer pagar menos, ele leva menos, e você não trabalha igual ganhando menos. Desconto sem troca sai direto do seu lucro. Se esse conteúdo é útil pra você, compartilha e me segue."""
ANCORAS = []
T = Tempos(FALA, P, ANCORAS)
caps = legendas("""O *cliente disse:|"o outro faz|por *menos".|O que você|*responde?|Se a resposta|é sempre *desconto,|você *ensina|o cliente a olhar|só o *preço,|e sempre vai|existir alguém|mais *barato.|Primeiro, mostra|a *diferença:|em vez de mandar|só o *valor,|lista o que está|*incluído,|como *prazo,|*material,|*garantia|e *atendimento,|e *pergunta:|"o outro orçamento|*inclui *isso?".|Muitas vezes,|*não *inclui.|Segundo, oferece|*duas *opções:|uma *completa|e uma mais|*simples,|com menos itens.|Se o cliente quer|*pagar *menos,|ele *leva *menos,|e você não|trabalha *igual|ganhando *menos.|Desconto|*sem *troca|sai direto|do seu *lucro.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
def item(y, s):
    im, d = camada(); cartao(d, (80, y - 58, 1000, y + 58), fill=(16, 39, 55, 236), r=26); visto(d, 150, y); texto(d, 226, y, s, 56, anchor="lm"); return im
def linha(y, s, v, cor=TXT, fill=(16, 39, 55, 236)):
    im, d = camada(); cartao(d, (80, y - 62, 1000, y + 62), fill=fill, r=26); texto(d, 130, y, s, 52, anchor="lm"); texto(d, 950, y, v, 62, cor, anchor="rm"); return im
C = []
C.append(dict(ini=0, fundo=("f", 8292817, .5, .5), els=[(T("o outro faz"), balao(800, ["O outro faz", "por menos."]))]))
C.append(dict(ini=T.corte("Se a resposta"), fundo=("f", 16097558, .3, .5), els=[(T("você ensina"), quadro(800, ["Só desconto ensina", "a olhar só o preço"], tam=60))]))
C.append(dict(ini=T("e sempre vai") - .06, fundo=("f", 5622289, .1, .5), els=[(T("alguém mais"), etiqueta(990, "Sempre há alguém mais barato", fill=RED, cor=TXT))]))
C.append(dict(ini=T.corte("Primeiro, mostra"), fundo=("f", 7641870, .5, .5), els=[(T("a diferença"), quadro(850, ["Mostre a diferença"], "1"))]))
C.append(dict(ini=T("lista o que") - .06, fundo=("f", 7218001, .5, .5), els=[(T("lista o que"), etiqueta(270, "O que está incluído", tam=56)), (T("prazo"), item(430, "Prazo")), (T("material"), item(565, "Material")), (T("garantia"), item(700, "Garantia")), (T("atendimento"), item(835, "Atendimento"))]))
C.append(dict(ini=T("e pergunta") - .06, fundo=("f", 3992863, .7, .5), els=[(T("o outro orçamento"), balao(800, ["O outro orçamento", "inclui isso?"]))]))
C.append(dict(ini=T.corte("Muitas vezes"), fundo=("f", 5493665, .5, .5), els=[(T("não inclui"), etiqueta(990, "Muitas vezes, não inclui"))]))
C.append(dict(ini=T.corte("Segundo, oferece"), fundo=("f", 7218002, .5, .5), els=[(T("duas opções"), quadro(480, ["Tenha duas opções"], "2")), (T("uma completa"), linha(745, "Completa", "R$ 200")), (T("simples"), linha(885, "Mais simples", "R$ 160")), (T("uma completa"), etiqueta(1010, "Exemplo ilustrativo", tam=40))]))
C.append(dict(ini=T.corte("Se o cliente"), fundo=("f", 6925800, 0, .5), els=[(T("ele leva"), quadro(800, ["Quer pagar menos?", "Leva menos"], tam=62))]))
C.append(dict(ini=T("e você não") - .06, fundo=("f", 5493656, .5, .5), els=[(T("trabalha igual"), quadro(230, ["Trabalhar igual", "e ganhar menos, não"], tam=60))]))
C.append(dict(ini=T.corte("Desconto sem"), fundo=("f", 40468468, .5, .5), els=[(T("sem troca"), quadro(190, ["Cobra R$ 200, gasta R$ 150"], tam=60)), (T("sem troca"), linha(410, "Sem desconto", "Sobra R$ 50")), (T("sai direto"), linha(550, "10% a menos", "Sobra R$ 30", fill=(121, 9, 9, 240))), (T("sem troca"), etiqueta(675, "Exemplo ilustrativo", tam=40))]))
C.append(dict(ini=T.corte("Se esse conteúdo"), fundo=("f", 8475205, .18, .5), els=[(T("e me segue"), siga())]))
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
