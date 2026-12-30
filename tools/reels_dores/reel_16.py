"""Reel 16: Demorou a responder, perdeu a venda (avatar no canto)"""
import sys
from kit import *
import canto
from canto import quadro, etiqueta, balao
P = sys.argv[1]
canto.preparar(P)
canto.TRONCO = dict(trechos=[(1.2, 19.4)], limpo=(19.6, 23.2))  # mãos transparentes na gravação
FALA = """Quantas vendas você perdeu hoje porque respondeu tarde? Quem pergunta o preço geralmente pergunta em mais de um lugar, e se você demora, outra pessoa responde. Primeiro, deixa respostas prontas: o WhatsApp Business é gratuito e tem respostas rápidas pra preço, prazo, endereço e pagamento. E ativa uma mensagem automática, dizendo a que horas você responde. Segundo, cria horários pra responder, como dez da manhã, uma da tarde e cinco da tarde. Assim você não larga o serviço a toda hora, e o cliente não fica sem retorno. E termina sempre com uma pergunta, tipo: "posso reservar pra quinta?". Começa pelas três perguntas que você mais recebe. Se esse conteúdo é útil pra você, compartilha e me segue."""
ANCORAS = []
T = Tempos(FALA, P, ANCORAS)
caps = legendas("""Quantas *vendas|você *perdeu *hoje|porque *respondeu|*tarde?|Quem pergunta|o *preço|geralmente pergunta|em *mais *de|*um *lugar,|e se você *demora,|*outra *pessoa|*responde.|Primeiro, deixa|respostas *prontas:|o *WhatsApp *Business|é *gratuito|e tem respostas|*rápidas|pra *preço,|*prazo,|*endereço|e *pagamento.|E ativa uma|mensagem *automática,|dizendo a que|*horas você responde.|Segundo, cria|*horários|pra responder,|como *dez da manhã,|*uma da tarde|e *cinco da tarde.|Assim você|*não *larga|o *serviço|a toda hora,|e o *cliente|não fica|*sem *retorno.|E termina sempre|com uma *pergunta,|tipo: "posso *reservar|pra *quinta?".|Começa pelas|*três *perguntas|que você|*mais *recebe.|Se esse conteúdo|é *útil pra você,|*compartilha|e me *segue.""", T, {"você,": "vc,"})
def item(y, s):
    im, d = camada(); cartao(d, (80, y - 58, 1000, y + 58), fill=(16, 39, 55, 236), r=26); visto(d, 150, y); texto(d, 226, y, s, 56, anchor="lm"); return im
C = []
def cena(ini, foto, els, x=.5, y=.5): C.append(dict(ini=ini, fundo=("f", foto, x, y), els=els))
cena(0, 7876983, [(T("respondeu tarde"), quadro(850, ["Respondeu tarde?", "Perdeu a venda"], tam=64))], x=.4)
cena(T.corte("Quem pergunta"), 36715576, [(T("em mais de"), quadro(865, ["Quem pergunta o preço", "pergunta em outros"], tam=60))], x=.72)
cena(T("e se você demora") - .06, 5901387, [(T("outra pessoa"), etiqueta(330, "Outra pessoa responde", fill=RED, cor=TXT))])
cena(T.corte("Primeiro, deixa"), 6621022, [(T("respostas prontas"), quadro(830, ["Respostas prontas"], "1"))], x=.45)
cena(T("o WhatsApp") - .06, 5410100, [(T("o WhatsApp"), etiqueta(270, "WhatsApp Business: gratuito", tam=52)), (T("preço prazo"), item(430, "Preço")), (T("prazo endereço"), item(565, "Prazo")), (T("endereço e"), item(700, "Endereço")), (T("pagamento"), item(835, "Pagamento"))], x=.7)
cena(T.corte("E ativa"), 10375885, [(T("mensagem automática"), balao(215, ["Oi! Recebi sua mensagem.", "Respondo até as 13h."]))])
cena(T.corte("Segundo, cria"), 29791985, [(T("horários"), quadro(230, ["Horários para responder"], "2", tam=58))])
cena(T("como dez") - .06, 3794377, [(T("como dez"), item(740, "10h da manhã")), (T("uma da tarde"), item(875, "1h da tarde")), (T("cinco da tarde"), item(1010, "5h da tarde"))])
cena(T.corte("Assim você"), 5974417, [(T("não larga"), etiqueta(1000, "Sem parar o serviço a toda hora", tam=50))])
cena(T("e o cliente") - .06, 6331240, [(T("não fica"), etiqueta(330, "Cliente sempre com retorno"))])
cena(T.corte("E termina"), 6567331, [(T("com uma pergunta"), etiqueta(790, "Termine com uma pergunta", tam=52)), (T("posso reservar"), balao(885, ["Posso reservar para quinta?"]))], x=.4)
cena(T.corte("Começa pelas"), 6334200, [(T("três perguntas"), quadro(840, ["Comece pelas 3 perguntas", "que mais recebe"], tam=58))])
cena(T.corte("Se esse conteúdo"), 3765177, [(T("e me segue"), siga())], x=.7)
if __name__ == "__main__": canto.rodar(P, C, caps, T.dur)
