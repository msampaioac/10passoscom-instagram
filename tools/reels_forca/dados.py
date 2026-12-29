CTA="Se esse conteúdo é útil pra vc, compartilha e me segue."
U=dict(
atlas=("Sebrae, Atlas dos Pequenos Negócios, set/2025","https://agenciasebrae.com.br/dados/quase-metade-da-populacao-brasileira-depende-direta-ou-indiretamente-dos-pequenos-negocios-para-ter-uma-fonte-de-renda/"),
emp=("Sebrae, com dados do Caged, ago/2026","https://ce.agenciasebrae.com.br/economia-e-politica/micro-e-pequenas-empresas-lideram-a-criacao-de-empregos-no-primeiro-semestre-de-2026/"),
pib=("Sebrae, jun/2026","https://agenciasebrae.com.br/cultura-empreendedora/o-brasil-que-empreende-gera-inclusao-e-sustenta-o-futuro-da-nossa-economia/"),
ibge=("IBGE, Demografia das Empresas 2022","https://agenciabrasil.ebc.com.br/economia/noticia/2024-12/brasil-tinha-79-milhoes-de-empresas-ativas-em-2022-diz-ibge/"),
cons=("Estudo do Sebrae, DataSebrae, set/2026","https://datasebrae.com.br/wp-content/uploads/2026/09/Avaliacao-de-impacto-da-Consultoria-Sebrae-na-Sobrevivencia-dos-PN-no-Brasil_v3.pdf"),
cad=("Sebrae e Ministério do Desenvolvimento Social, mai/2026","https://agenciasebrae.com.br/dados/do-cadunico-ao-mei-como-politicas-publicas-impulsionam-o-empreendedorismo-formal/"),
gem=("Pesquisa GEM 2025, Sebrae","https://sebraepr.com.br/wp-content/uploads/2026/04/GEM-Apresentacao-Global-Entrepreneurship-Monitor-2025.pdf"),
pagro=("CNA e Cepea, mai/2026","https://cnabrasil.org.br/noticias/cna-e-cepea-apontam-crescimento-de-12-2-do-pib-do-agronegocio-em-2025"),
eagro=("CNA e Cepea, out/2026","https://cnabrasil.org.br/storage/arquivos/dagro.mt_agronegocio_sumario_2tri2026.14out2026_expediente.pdf"),
emb=("Estudo da Embrapa, mar/2021","https://www.noticiasagricolas.com.br/noticia/281828"),
boi=("ABIEC, Beef Report 2026, no Canal Rural","https://www.canalrural.com.br/pecuaria/beef-report-2026-aponta-producao-recorde-e-r-115-trilhao-na-pecuaria-de-corte/"),
usda=("USDA, out/2026","https://apps.fas.usda.gov/psdonline/circulars/livestock_poultry.pdf"),
censo=("IBGE, Censo Agropecuário 2017","https://biblioteca.ibge.gov.br/visualizacao/periodicos/3096/agro_2017_agricultura_familiar.pdf"),
exp=("Ministério da Agricultura, dez/2026","https://www.gov.br/agricultura/pt-br/assuntos/noticias/2026/exportacoes-do-agronegocio-brasileiro-batem-recorde-em-novembro-e-somam-us-164-6-bilhoes-no-ano"),
rank=("Ministério da Agricultura, com dados do USDA, ago/2026","https://www.gov.br/agricultura/pt-br/assuntos/politica-agricola/todas-publicacoes-de-politica-agricola/agropecuaria-brasileira-em-numeros/abn-2026-08.pdf"),
)
# recorte: chapéu, manchete, número, legenda, gráfico, chave da fonte, texto da fonte na tela
# gráfico: ("dez", n) | ("barras", [(rótulo, valor, texto)...])
R=[
dict(t="Quase metade do Brasil depende de um pequeno negócio",
f="Empresário, você sustenta mais gente do que imagina. Quase metade do Brasil depende de um pequeno negócio: são 97 milhões de pessoas, segundo o Sebrae, e mais de 43 milhões vivem direto da renda do dono. Quando a sua empresa vai bem, tem aluguel pago, mesa cheia e filho na escola, na sua casa e na casa de quem trabalha com você. Mas quando vai mal, todo mundo sente. Por isso, gestão não é burocracia, é proteção. Então faz a conta hoje: lista quem depende da sua empresa e calcula por quantos meses o caixa aguenta se as vendas caírem. Se a resposta te assustar, começa a reserva ainda neste mês.",
c=[("Renda das famílias","Pequenos negócios sustentam quase metade do país","96,7 milhões","de pessoas dependem deles, direta ou indiretamente",("dez",4.5),"atlas"),
   ("Renda das famílias","Muita família vive só da empresa","43,7 milhões","de pessoas dependem diretamente da renda do dono do negócio",None,"atlas")],
d="""Quantas pessoas dependem da sua empresa?

Segundo o Sebrae, cerca de 97 milhões de brasileiros dependem, direta ou indiretamente, da renda de um pequeno negócio. É 45% da população. Na conta entram os donos, os funcionários e as famílias deles.

Isso muda o jeito de olhar para a gestão. Controlar o caixa é cuidar de gente.

Faça este exercício em 15 minutos:

1️⃣ Liste quem depende do negócio: você, sua família, sua equipe e as famílias deles.
2️⃣ Some os gastos fixos do mês: aluguel, salários, energia, internet, sistema e a sua retirada.
3️⃣ Divida o dinheiro que está no caixa pelos gastos fixos. O resultado é o seu fôlego, em meses.

Exemplo ilustrativo: R$ 12.000 no caixa ÷ R$ 8.000 de gastos fixos = 1 mês e meio de fôlego.

Ficou abaixo do que você gostaria? Defina um valor para guardar toda semana, mesmo pequeno, e deixe separado do dinheiro do dia a dia. Refaça a conta todo mês e acompanhe se o fôlego aumenta.

Quantas pessoas a sua empresa ajuda a sustentar? Conte nos comentários. 👇

Fonte: Sebrae, Atlas dos Pequenos Negócios (2025).""",
h="#empreendedorismo #pequenosnegocios #gestaofinanceira #empresario #fluxodecaixa"),

dict(t="Quem gera emprego no Brasil é você",
f="Quem mais gera emprego no Brasil não é a gigante, é você, dono de micro ou pequena empresa. No primeiro semestre de 2026, de cada dez vagas com carteira criadas no país, quase seis vieram dos pequenos: foram 543 mil. E tem mais: de cada cem reais pagos em salário, cerca de 40 saem de um pequeno negócio. Você move a economia, então agora cuida da sua equipe. Primeiro, diz com clareza o que você espera de cada pessoa: tarefa, prazo e resultado. Segundo, separa quinze minutos por semana com a equipe, pra ver o que funcionou, o que travou e o que muda. Equipe que sabe pra onde vai erra menos.",
c=[("Emprego","Pequenas empresas lideram a criação de vagas","543,5 mil","de 921,6 mil vagas formais criadas de janeiro a junho de 2026",("barras",[("Micro e pequenas",59,"59%"),("Demais",41,"41%")]),"emp"),
   ("Salários","Pequenos pagam boa parte dos salários do país","R$ 40","de cada R$ 100 pagos em salários saem de pequenos negócios",("dez",4),"pib")],
d="""Micro e pequenas empresas criaram 543,5 mil das 921,6 mil vagas com carteira abertas no Brasil no primeiro semestre de 2026. São 59%, segundo o Sebrae, com dados do Caged.

Se você tem equipe, faz parte desse número. E uma equipe rende mais quando sabe o que se espera dela. Organize assim:

1️⃣ Escreva o papel de cada pessoa: de 5 a 7 tarefas, com o prazo de cada uma.
2️⃣ Defina um resultado que dê para medir. Exemplo ilustrativo: responder todo cliente em até 30 minutos.
3️⃣ Faça a reunião de 15 minutos, no mesmo dia e horário:
• 5 minutos: o que deu certo na semana;
• 5 minutos: o que travou;
• 5 minutos: o que muda e quem cuida.
4️⃣ Anote o combinado e comece a próxima reunião por ele.
5️⃣ Elogie em público e corrija em particular, falando do fato, não da pessoa.

Ainda trabalha sozinho? Escreva as suas tarefas da semana e marque as que só você pode fazer. As outras mostram o que dá para simplificar, automatizar ou passar adiante quando a empresa crescer.

Qual combinado faria mais diferença na sua equipe hoje? 👇

Fontes: Sebrae/Caged (ago/2026) e Sebrae (jun/2026).""",
h="#empreendedorismo #geracaodeemprego #gestaodeequipe #pequenasempresas #empresario"),

dict(t="Seis em cada dez empresas não chegam a cinco anos",
f="De cada dez empresas abertas no Brasil, seis fecham antes de completar cinco anos, segundo o IBGE. Abrir é coragem, mas ficar aberto é gestão, e os números mostram isso: num estudo do Sebrae, quem recebeu consultoria teve um risco de fechar 68% menor. Então, o que você pode fazer agora? Primeiro, reserva uma hora por semana, sempre no mesmo dia, só pra olhar os números: quanto entrou, quanto saiu e quanto sobrou. Segundo, escolhe uma única meta pros próximos 90 dias, com valor, prazo e responsável. Quem olha a empresa toda semana corrige o erro enquanto ele é pequeno.",
c=[("Empresas","A maioria fecha antes dos cinco anos","37,9%","das empresas abertas em 2017 seguiam ativas em 2022. A pesquisa não inclui MEI",("dez",3.8),"ibge"),
   ("Gestão","Apoio em gestão reduz o risco de fechar","68% menor","foi o risco de fechar com consultoria do Sebrae. Abaixo, ativas após 5 anos",("barras",[("Com consultoria",77,"77%"),("Sem consultoria",55,"55%")]),"cons")],
d="""De cada 10 empresas abertas em 2017, só cerca de 4 continuavam ativas cinco anos depois, segundo o IBGE. A pesquisa não inclui os MEI.

Já um estudo do Sebrae comparou negócios que receberam consultoria com negócios que não receberam. Depois de cinco anos, 77% dos atendidos estavam ativos, contra cerca de 55% dos demais. Não é garantia, mas mostra o peso da gestão.

Comece com uma reunião semanal de 1 hora, mesmo que seja só você e o caderno:

⏱️ 20 minutos: quanto entrou, quanto saiu e quanto sobrou na semana.
⏱️ 15 minutos: o que vendeu mais, o que encalhou e quem ainda não pagou.
⏱️ 15 minutos: o que atrapalhou e qual foi a causa.
⏱️ 10 minutos: três ações para a próxima semana, com dono e prazo.

Depois, escolha uma meta para 90 dias. Exemplo ilustrativo: aumentar a sobra mensal de R$ 2.000 para R$ 3.000 em 90 dias, revendo preços e cortando desperdício.

Uma meta clara vale mais do que dez intenções.

Em que dia da semana você vai fazer a sua reunião? Escreva aqui para firmar o compromisso. 👇

Fontes: IBGE, Demografia das Empresas (2022), e Sebrae (set/2026).""",
h="#gestaoempresarial #empreendedorismo #planejamento #pequenasempresas #empresario"),

dict(t="O negócio que muda a vida de uma família",
f="Empreender pode mudar a vida de uma família. Cerca de 2 milhões e 600 mil brasileiros estavam no cadastro das famílias de baixa renda e, depois disso, abriram a própria empresa. Entre os empreendedores desse cadastro, mais da metade são mulheres. Atrás de cada número, tem alguém que começou com o que tinha. Se você já passou dessa fase, não esqueça o que te trouxe até aqui: atender bem e gastar com cuidado. E faça duas coisas hoje. Defina um valor fixo para a sua retirada. E separe uma parte do que sobra para reinvestir. É assim que a empresa ganha força para cuidar da sua família.",
c=[("Recomeço","Do cadastro social ao próprio CNPJ","2,6 milhões","de pessoas abriram MEI depois de entrar no Cadastro Único",("barras",[("Abriram depois",57,"57%"),("Já tinham CNPJ",43,"43%")]),"cad"),
   ("Quem empreende","Mulheres são maioria entre eles","55,3%","dos MEI que estão no Cadastro Único são mulheres",("dez",5.5),"cad")],
d="""Cerca de 2,6 milhões de brasileiros abriram uma empresa como MEI depois de entrar no Cadastro Único, que reúne as famílias de baixa renda. O levantamento é do Sebrae com o Ministério do Desenvolvimento Social. Entre os MEI do cadastro, 55,3% são mulheres.

O dado não diz que empreender resolve tudo. Diz que muita gente escolheu começar com pouco.

Seja qual for o tamanho da sua empresa hoje, duas decisões ajudam o negócio a mudar a vida da família de verdade:

1️⃣ Retirada fixa. Escolha um valor mensal que o negócio consegue pagar e transfira sempre no mesmo dia. Acabou? Espere o próximo mês. Nada de tirar do caixa aos poucos.
2️⃣ Reinvestimento com destino. Do que sobrar, separe uma parte com objetivo definido: equipamento, estoque, curso ou divulgação.

Exemplo ilustrativo: sobraram R$ 1.500 no mês. R$ 600 vão para a reserva, R$ 600 para a troca do equipamento e R$ 300 para divulgação.

Anote a evolução a cada três meses. Ver o caminho percorrido também dá força para continuar.

Com o que você começou o seu negócio? Conte a sua história aqui. 👇

Fonte: Sebrae e MDS (mai/2026).""",
h="#empreendedorismo #historiadesucesso #mulheresempreendedoras #gestaofinanceira #pequenosnegocios"),

dict(t="42 milhões querem abrir um negócio. E você, está pronto?",
f="Empresário, 42 milhões de brasileiros querem abrir um negócio nos próximos três anos, e no mundo só a Índia tem mais gente com esse plano. Ter a própria empresa já é o segundo maior sonho do brasileiro, atrás apenas da casa própria. Muita gente quer estar onde você já está, e isso é orgulho, mas também é aviso: vem mais concorrência. Então sai na frente com dois testes. Primeiro, pede pra um amigo comprar de você como se fosse um cliente novo e te contar onde travou. Segundo, compra em dois concorrentes e anota o que cada um faz melhor. Depois, escolhe um ponto e melhora ainda nesta semana.",
c=[("Pesquisa GEM","Negócio próprio é o segundo maior sonho","40%","dos adultos sonham em ter o próprio negócio. Um ano antes, eram 34%",("barras",[("2025",40,"40%"),("2024",34,"34%")]),"gem"),
   ("Pesquisa GEM","Brasil é o segundo país em futuros empreendedores","42,5 milhões","de brasileiros pretendem abrir empresa em até três anos",None,"gem")],
d="""42,5 milhões de brasileiros pretendem abrir uma empresa em até três anos, segundo a pesquisa GEM 2025, divulgada pelo Sebrae. O negócio próprio é o segundo maior sonho do país: 40% dos adultos.

Nem todos vão abrir, claro. Mas quem já está no mercado pode usar esse tempo para melhorar. E o jeito mais simples é olhar a própria empresa com os olhos do cliente.

Faça o teste do cliente em uma semana:

1️⃣ Peça a um amigo que nunca comprou de você para fazer uma compra completa. Não ajude e não avise a equipe.
2️⃣ Ele anota cinco pontos: quanto tempo levou para achar o contato, para receber resposta, para entender o preço, para pagar e para receber.
3️⃣ Pergunte: "Em que momento você quase desistiu?". Ouça sem se defender.
4️⃣ Compre algo em dois concorrentes e use os mesmos cinco pontos.
5️⃣ Compare lado a lado e escolha um ponto para melhorar em 7 dias.

Exemplo ilustrativo: o seu WhatsApp respondeu em 3 horas e o do concorrente, em 20 minutos. O primeiro ajuste já apareceu.

Não é para copiar o outro. É para saber o que o cliente encontra quando compara.

Repita o teste a cada seis meses, com outra pessoa.

Se você comprasse da sua empresa hoje, onde iria travar? 👇

Fonte: GEM 2025/Sebrae.""",
h="#empreendedorismo #diferencialcompetitivo #atendimentoaocliente #vendas #empresario"),

dict(t="De cada quatro reais do Brasil, um vem do agro",
f="De cada quatro reais que o Brasil produz, um vem do agro: foram 3 trilhões e 200 bilhões de reais em 2025. E de cada quatro trabalhadores do país, um está nele, são 28 milhões de pessoas. Agora presta atenção, empresário: isso não é só fazenda, é transporte, oficina, embalagem, uniforme, marmita, loja e restaurante. Você também pode vender pra essa cadeia. Então faz assim: primeiro, lista dez empresas da sua região que atendem o produtor, como cooperativa, revenda, transportadora e frigorífico. Segundo, descobre o que elas compram todo mês e quem decide a compra. Depois, oferece uma solução pronta, com prazo e preço claros. O dinheiro do agro também passa pela sua rua.",
c=[("Economia","Agro responde por um quarto do PIB","R$ 3,20 trilhões","foi o PIB do agronegócio em 2025, 25,13% do total do país",("barras",[("2025",25.13,"25,1%"),("2024",22.9,"22,9%")]),"pagro"),
   ("Trabalho","Agro bate recorde de pessoas trabalhando","28,4 milhões","de pessoas no 2º trimestre de 2026, 26% dos trabalhadores do país",("dez",2.6),"eagro")],
d="""O agronegócio movimentou R$ 3,20 trilhões em 2025, 25,13% do PIB, segundo a CNA e o Cepea. No segundo trimestre de 2026, 28,4 milhões de pessoas trabalhavam nele.

Essa conta vai além da porteira. Inclui insumos, indústria, transporte, comércio e serviços. Por isso, empresas da cidade também podem vender para essa cadeia.

Como procurar essa oportunidade:

1️⃣ Mapeie 10 empresas da região: cooperativas, revendas, transportadoras, armazéns, frigoríficos, agroindústrias e feiras.
2️⃣ Descubra a compra que se repete. Refeição, uniforme, manutenção, limpeza, gráfica, peças, hospedagem?
3️⃣ Encontre quem decide. Pergunte: "Quem cuida da compra de vocês nessa área?".
4️⃣ Leve uma oferta simples: o que você entrega, em quanto tempo, por quanto e como resolve um imprevisto.
5️⃣ Comece pequeno. Um pedido de teste bem entregue abre a porta para o próximo.

Antes de prometer, faça a conta do volume. Exemplo ilustrativo: 20 marmitas por dia × R$ 20 = R$ 400 por dia. Em 22 dias, são R$ 8.800 por mês. Você consegue entregar essa quantidade todo dia, no horário? Se não, comece com um setor da empresa e cresça aos poucos.

Qual empresa do agro da sua região poderia ser sua cliente? 👇

Fontes: CNA e Cepea (mai e out/2026).""",
h="#agronegocio #empreendedorismo #vendas #oportunidadedenegocio #empresario"),

dict(t="O Brasil alimenta 800 milhões de pessoas",
f="O Brasil produz comida para cerca de 800 milhões de pessoas, contando os brasileiros, segundo estimativa da Embrapa. É quase quatro vezes a nossa população, e a nossa fatia no mundo cresceu. E como o produtor consegue, sem controlar a chuva nem o preço? Antes de plantar, ele calcula quanto precisa colher pra pagar a safra. Faz o mesmo na sua empresa. Primeiro, divide os gastos fixos do mês pelo que sobra em cada venda: 4.500 reais de gastos, com 15 de sobra por venda, dão 300 vendas. Segundo, transforma isso em meta do dia: 300 vendas em 25 dias são 12 por dia. Colheita boa começa antes do plantio.",
c=[("Alimentos","Brasil alimenta quase quatro vezes a própria população","800 milhões","de pessoas, incluindo os brasileiros. Estimativa com dados de 2019 e 2020",("barras",[("Alimentadas",800,"800 mi"),("População",212,"212 mi")]),"emb"),
   ("Grãos","Fatia do Brasil no mundo cresce em uma década","de 6% para 8%","da produção mundial de grãos, entre 2011 e 2020",("barras",[("2020",8,"8%"),("2011",6,"6%")]),"emb")],
d="""Um estudo da Embrapa estimou que o Brasil alimenta cerca de 800 milhões de pessoas, incluindo os brasileiros. É uma estimativa, feita com dados de 2019 e 2020, e dá a dimensão do trabalho de quem produz.

O produtor não controla a chuva nem o preço. Por isso, faz a conta antes de plantar. Na sua empresa, essa conta se chama ponto de equilíbrio: a quantidade de vendas que paga o mês.

Como calcular:

1️⃣ Some os gastos fixos do mês, incluindo a sua retirada.
2️⃣ Veja quanto sobra em cada venda: preço menos material, embalagem, entrega e taxa.
3️⃣ Divida o primeiro número pelo segundo. Esse é o mínimo de vendas do mês.
4️⃣ Divida pelos dias de trabalho. Agora você tem a meta do dia.
5️⃣ Marque no calendário o dia em que as contas ficaram pagas. Dali em diante, começa o lucro.

Exemplo ilustrativo: R$ 4.500 de gastos fixos ÷ R$ 15 de sobra por venda = 300 vendas. Em 25 dias de trabalho, são 12 por dia.

Deu um número alto demais? Existem três caminhos: reduzir gasto fixo, gastar menos em cada venda ou rever o preço. Teste um de cada vez e refaça a conta.

Vende produtos diferentes? Use a sobra média por venda.

Quantas vendas por dia pagam o seu mês? 👇

Fonte: Embrapa (mar/2021).""",
h="#agronegocio #planejamento #gestaoempresarial #empreendedorismo #empresario"),

dict(t="Mais carne em menos pasto: a lição do agro",
f="Em 2025, o Brasil foi o maior produtor de carne bovina do mundo, com mais de 12 milhões de toneladas, vendidas também para 177 países. Mas o número que mais interessa a você, empresário, é outro: desde 1990, a produtividade da pecuária quase triplicou, e a área de pasto diminuiu 18%. Na sua empresa, antes de buscar mais espaço ou mais gente, descobre o que rende mais. Primeiro, divide o que sobra em cada serviço pelas horas que ele toma: 90 reais em três horas são 30 por hora, e 60 reais em uma hora só rendem o dobro. Segundo, dá mais espaço na agenda pro que rende mais. Crescer é usar melhor o que você já tem.",
c=[("Pecuária","Brasil lidera a produção de carne bovina em 2025","12,6 milhões","de toneladas, à frente dos Estados Unidos",("barras",[("Brasil",12.605,"12,6"),("EUA",11.839,"11,8")]),"usda"),
   ("Produtividade","Pecuária produz mais em menos área","+183%","de produtividade entre 1990 e 2025, com 18% menos pasto",None,"boi")],
d="""Em 2025, o Brasil produziu 12,6 milhões de toneladas de carne bovina e ficou à frente dos Estados Unidos, segundo o USDA. A carne chegou a 177 países, e a maior parte, 63,3%, ficou no mercado interno, segundo a ABIEC.

A grande lição está em outro número. Entre 1990 e 2025, a produtividade subiu 183%, enquanto a área de pastagem caiu 18%, segundo a ABIEC.

Produtividade é tirar mais resultado do que você já tem. Descubra o que rende mais na sua empresa:

1️⃣ Escolha os 3 produtos ou serviços que mais saem.
2️⃣ Calcule quanto sobra em cada um, depois de pagar o material e as taxas.
3️⃣ Marque no relógio o tempo total: atender, produzir, entregar e limpar.
4️⃣ Divida a sobra pelo tempo. O resultado é quanto cada um rende por hora.
5️⃣ Coloque o campeão em destaque: melhor horário, primeira posição no cardápio ou na vitrine e mais divulgação.

Exemplo ilustrativo: o serviço A deixa R$ 90 e leva 3 horas, ou seja, R$ 30 por hora. O serviço B deixa R$ 60 e leva 1 hora, ou seja, R$ 60 por hora. O A parece melhor, mas o B rende o dobro.

E o que rende pouco? Não precisa acabar. Veja se dá para fazer em menos tempo, juntar com outro serviço ou rever o preço.

Tem loja? Troque a hora pelo espaço: quanto sobra por prateleira.

Qual dos seus serviços rende mais por hora? 👇

Fontes: USDA (out/2026) e ABIEC, Beef Report 2026.
Obs.: a Conab estimou uma produção menor para 2025, de 11,38 milhões de toneladas.""",
h="#agronegocio #produtividade #gestaoempresarial #empreendedorismo #pecuaria"),

dict(t="A maior parte do campo é empresa de família",
f="Agro é só fazenda gigante? O Censo do IBGE mostra outra coisa: de cada quatro propriedades rurais do país, três são da agricultura familiar, e elas ocupam mais de 10 milhões de pessoas, duas de cada três que trabalham no campo. É empresa de família, talvez como a sua. E empresa de família tem um risco: todo mundo manda e ninguém decide. Resolve com dois acordos. Primeiro, escreve quem decide o quê, com um nome só para compra, venda, dinheiro e equipe. Segundo, combina um limite: até 500 reais, essa pessoa decide sozinha, e acima disso a família conversa antes. Família unida ajuda, e com papel definido, ajuda muito mais.",
c=[("Campo","Três em cada quatro propriedades são familiares","77%","dos estabelecimentos rurais são da agricultura familiar",("dez",7.7),"censo"),
   ("Trabalho no campo","Famílias ocupam a maior parte dos trabalhadores","10 milhões","de pessoas, 67% dos ocupados na agropecuária",("barras",[("Familiar",67,"67%"),("Demais",33,"33%")]),"censo")],
d="""77% das propriedades rurais do Brasil são da agricultura familiar. Elas ocupam mais de 10 milhões de pessoas, 67% de quem trabalha na agropecuária, segundo o Censo Agropecuário de 2017, do IBGE.

No campo ou na cidade, trabalhar em família traz confiança. Também traz confusão quando ninguém sabe quem decide.

Monte o quadro de papéis da família em 30 minutos:

1️⃣ Liste as áreas: compras, vendas, dinheiro, produção ou atendimento e equipe.
2️⃣ Coloque um responsável em cada uma. Só um nome por área.
3️⃣ Combine o limite de decisão. Exemplo ilustrativo: até R$ 500, o responsável decide sozinho. Acima disso, a família conversa antes.
4️⃣ Defina o desempate. Se não houver acordo, vale a palavra de quem cuida da área, e a decisão é avaliada depois de 30 dias.
5️⃣ Escolha onde se fala de trabalho. Discussão de sócio não acontece na frente do cliente nem na mesa do jantar.

E quando alguém passar por cima do combinado? Mostre o quadro, não o defeito da pessoa. A conversa fica mais leve.

Deixe o quadro em um lugar visível e revise quando alguém entrar, sair ou mudar de função.

Um bom acordo protege a empresa e, principalmente, a família.

Você trabalha com alguém da família? Qual é o maior desafio? 👇

Fonte: IBGE, Censo Agropecuário 2017.""",
h="#empresafamiliar #agriculturafamiliar #gestaoempresarial #empreendedorismo #agronegocio"),

dict(t="O que o agro sabe sobre vender para o mundo",
f="De janeiro a novembro de 2026, o agro brasileiro vendeu 164 bilhões de dólares para o mundo. É quase meio bilhão de dólares por dia, e 46% de tudo o que o Brasil exporta. Somos os maiores exportadores do mundo de café, açúcar, suco de laranja, soja e carne bovina. E ninguém chega lá no improviso: comprador de fora exige qualidade igual em toda entrega. O seu cliente também. Faz dois ajustes hoje. Primeiro, tira uma foto do seu produto ou serviço bem feito e compara cada entrega com ela. Segundo, antes de um pedido grande ou diferente, mostra uma amostra e espera o cliente aprovar. Quem entrega sempre igual vende de novo, no bairro ou no mundo.",
c=[("Exportação","Agro bate recorde de vendas ao exterior","US$ 164,6 bilhões","de janeiro a novembro de 2026, 46,1% do que o Brasil exportou",("barras",[("Agro",46.1,"46,1%"),("Demais",53.9,"53,9%")]),"exp"),
   ("Ranking mundial","Brasil é o número 1 em exportação","1º lugar","em café, açúcar, suco de laranja, soja e carne bovina, safra 2025/26",None,"rank")],
d="""De janeiro a novembro de 2026, o agro brasileiro exportou US$ 164,6 bilhões, 46,1% de tudo o que o país vendeu para fora, segundo o Ministério da Agricultura. O Brasil é o maior exportador de café, açúcar, suco de laranja, soja e carne bovina.

Para vender ao mundo, é preciso entregar o mesmo padrão sempre. A sua empresa ganha com a mesma disciplina.

Crie o seu padrão de qualidade:

1️⃣ Escolha o produto ou serviço campeão de vendas.
2️⃣ Faça um bem feito e fotografe de três ângulos. Essa é a sua foto-padrão.
3️⃣ Anote ao lado o que dá para medir: peso, tamanho, cor, quantidade ou temperatura.
4️⃣ Defina o que é aceitável e o que volta. Exemplo ilustrativo: marmita de 500 g pode sair com 490 g a 510 g. Fora disso, corrige antes de fechar.
5️⃣ Deixe a foto onde o trabalho acontece e compare antes de cada entrega.

E a amostra? Use quando o pedido for grande, personalizado ou novo. Pode ser uma unidade pronta, um pedaço pintado da parede ou a prévia da arte. Só continue depois do "pode fazer".

Exemplo ilustrativo: em um pedido de 100 lembranças, refazer 1 amostra custa pouco. Refazer as 100 custa o lucro do mês.

Qual produto ou serviço vai ganhar a primeira foto-padrão? 👇

Fontes: Ministério da Agricultura (ago e dez/2026), com dados do USDA.""",
h="#agronegocio #exportacao #qualidade #gestaoempresarial #empreendedorismo"),
]
if __name__=="__main__":
    for i,r in enumerate(R,1):
        n=len((r['f']+' '+CTA).split()); print(i,n,'desc',len(r['d'])+len(r['h'])+2,len(r['h'].split()),r['t'])
        assert len(r['h'].split())==5 and len(r['d'])<2100
    print(543.5/921.6,164.6e3/334,800/212,12000/8000,2800*3,40*26,6000/20000)
