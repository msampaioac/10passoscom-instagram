// Modelo: carrossel 32, "Quero vender mais" não é meta. Copie a pasta, troque os textos e gere de novo.
// Cada slide é [fundo, conteúdo]. Fundo 'preto' na capa e na chamada final; 'branco' nos demais.
// <span class="d"> pinta o destaque (âmbar no preto, vermelho no branco) e <b> deixa em negrito.
module.exports = ({ seta, fim, destaque, lista, passos, blocos, conta, nota, livro }) => [
  ['preto',`<h1>"Quero vender mais"</h1>${destaque('NÃO É<br>META',250,56)}<p style="margin:0">É um desejo. Veja como transformar em meta.</p>${seta}`],
  ['branco',`<h2>Meta responde a <span class="d">4 perguntas</span></h2>${passos(['Quanto?','Até quando?','Como vou chegar lá?','Quando vou conferir?'])}<p>Se faltar uma resposta, fica difícil saber <b>se você está perto ou longe</b>.</p>`],
  ['branco',`<h2>Veja <span class="d">a diferença</span></h2>${blocos([['Desejo','"Quero vender mais este ano."'],['Meta','"Vou vender R$ 6.400 por mês até março, oferecendo um plano semanal, e conferir toda sexta."']])}<p class="nota">Exemplo da Marmitaria Sabor Caseiro, empresa fictícia, que hoje vende R$ 5.800 por mês.</p>`],
  ['branco',`<h2>Divida <span class="d">até caber no dia</span></h2>${conta([['Falta vender por mês','R$ 600'],['Preço de cada marmita','R$ 20'],['Marmitas a mais no mês','30'],['Em 25 dias de trabalho','1 OU 2 POR DIA']])}<p>Agora parece possível? <b>É isso que a conta faz.</b></p><p class="nota" style="margin-top:20px">Valores de exemplo.</p>`],
  ['branco',`<h2>Antes de fechar <span class="d">o número</span></h2>${lista(['Cada venda a mais deixa lucro?','Você consegue atender com qualidade?','Tem dinheiro para comprar o material?'])}<p>Se a resposta for não, <b>arrume isso primeiro</b>. Vender mais com prejuízo aumenta o prejuízo.</p>`],
  ['branco',`<h2>Escreva <span class="d">a sua meta</span></h2>${passos(['Vou vender R$ ______ por mês','Até ______','Fazendo ______','Vou conferir toda ______'])}<p>Não bateu na primeira semana? <b>Mude o "fazendo"</b> antes de mudar a meta.</p>`],
  fim('Qual é a sua meta <span class="d">até março?</span>','Escreva nos comentários com número e data. Salve este post para conferir toda semana.'),
];
