CTA="Se esse conteúdo é útil pra vc, compartilha e me segue."
U=dict(
atlas=("Sebrae, Atlas dos Pequenos Negócios, set/2025","https://agenciasebrae.com.br/dados/quase-metade-da-populacao-brasileira-depende-direta-ou-indiretamente-dos-pequenos-negocios-para-ter-uma-fonte-de-renda/"),
emp=("Sebrae, com dados do Caged, ago/2026","https://ce.agenciasebrae.com.br/economia-e-politica/micro-e-pequenas-empresas-lideram-a-criacao-de-empregos-no-primeiro-semestre-de-2026/"),
pib=("Sebrae, jun/2026","https://agenciasebrae.com.br/cultura-empreendedora/o-brasil-que-empreende-gera-inclusao-e-sustenta-o-futuro-da-nossa-economia/"),
ibge=("IBGE, Demografia das Empresas 2022, na Agência Brasil","https://agenciabrasil.ebc.com.br/economia/noticia/2024-12/brasil-tinha-79-milhoes-de-empresas-ativas-em-2022-diz-ibge/"),
cons=("Estudo do Sebrae, no TrendsCE, set/2026","https://www.trendsce.com.br/2026/09/29/consultoria-do-sebrae-reduz-em-quase-70-o-risco-de-fechamento-de-pequenos-negocios-aponta-estudo/"),
cad=("Sebrae e Ministério do Desenvolvimento Social, mai/2026","https://agenciasebrae.com.br/dados/do-cadunico-ao-mei-como-politicas-publicas-impulsionam-o-empreendedorismo-formal/"),
gem=("Pesquisa GEM 2025, Sebrae, jul/2026","https://go.agenciasebrae.com.br/economia-e-politica/empreender-vira-o-2o-maior-sonho-do-brasileiro-e-mobiliza-425-milhoes-de-pessoas/"),
pagro=("CNA e Cepea, mai/2026","https://cnabrasil.org.br/noticias/cna-e-cepea-apontam-crescimento-de-12-2-do-pib-do-agronegocio-em-2025"),
eagro=("CNA e Cepea, out/2026","https://cnabrasil.org.br/noticias/agro-bate-recorde-historico-de-empregos-no-2o-trimestre-de-2026"),
emb=("Estudo da Embrapa, mar/2021","https://www.noticiasagricolas.com.br/noticia/281828"),
boi=("ABIEC, Beef Report 2026, no Canal Rural","https://www.canalrural.com.br/pecuaria/beef-report-2026-aponta-producao-recorde-e-r-115-trilhao-na-pecuaria-de-corte/"),
usda=("USDA, no Canal Rural, dez/2025","https://www.canalrural.com.br/pecuaria/brasil-supera-eua-como-maior-produtor-de-carne-bovina-do-mundo-aponta-usda/"),
censo=("Censo Agropecuário 2017, IBGE, na Cultivar","https://revistacultivar.com.br/noticias/agricultura-familiar-emprega-mais-de-10-milhoes-de-pessoas-mostra-censo-agropecuario"),
exp=("Ministério da Agricultura, dez/2026","https://www.gov.br/agricultura/pt-br/assuntos/noticias/2026/exportacoes-do-agronegocio-brasileiro-batem-recorde-em-novembro-e-somam-us-164-6-bilhoes-no-ano"),
rank=("Ministério da Agricultura, com dados do USDA, ago/2026","https://www.gov.br/agricultura/pt-br/assuntos/politica-agricola/todas-publicacoes-de-politica-agricola/agropecuaria-brasileira-em-numeros/abn-2026-08.pdf"),
)
# recorte: chapéu, manchete, número, legenda, gráfico, chave da fonte, texto da fonte na tela
# gráfico: ("dez", n) | ("barras", [(rótulo, valor, texto)...])
R=[
dict(t="Quase metade do Brasil depende de um pequeno negócio",
f="Empresário, você sustenta mais gente do que imagina. Quase metade do Brasil depende de um pequeno negócio: são 97 milhões de pessoas, segundo o Sebrae. E mais de 43 milhões vivem direto da renda do dono. Quando a sua empresa vai bem, tem aluguel pago, mesa cheia e filho na escola. Na sua casa e na casa de quem trabalha com você. Quando vai mal, todos sentem. Por isso, gestão não é burocracia. É proteção. Faça a conta hoje: liste quem depende da sua empresa. Depois, calcule por quantos meses o caixa aguenta se as vendas caírem. Se a resposta assustar, comece a reserva neste mês.",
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
f="Quem mais gera emprego no Brasil não é a gigante. É você, dono de micro ou pequena empresa. No primeiro semestre de 2026, de cada dez vagas com carteira criadas no país, quase seis vieram dos pequenos. Foram 543 mil. E tem mais: de cada cem reais pagos em salário, cerca de 40 saem de um pequeno negócio. Você move a economia. Agora, cuide da sua equipe. Primeiro: diga com clareza o que espera de cada pessoa. Tarefa, prazo e resultado. Segundo: reserve quinze minutos por semana com a equipe. O que funcionou, o que travou e o que muda. Equipe que sabe para onde vai erra menos.",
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
f="De cada dez empresas abertas no Brasil, seis fecham antes de completar cinco anos. O dado é do IBGE. Abrir é coragem. Ficar aberto é gestão. E os números mostram isso: em um estudo do Sebrae, quem recebeu consultoria teve risco de fechar 68% menor. O que você pode fazer agora? Primeiro: reserve uma hora por semana, sempre no mesmo dia, só para olhar os números. Quanto entrou, quanto saiu, quanto sobrou. Segundo: escolha uma única meta para os próximos 90 dias. Com valor, prazo e responsável. Quem olha a empresa toda semana corrige o erro enquanto ele é pequeno.",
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
f="Empresário, 42 milhões de brasileiros querem abrir um negócio nos próximos três anos. No mundo, só a Índia tem mais gente com esse plano. Ter a própria empresa já é o segundo maior sonho do brasileiro, atrás apenas da casa própria. Muita gente quer estar onde você já está. Isso é orgulho, mas também é aviso: vem mais concorrência. E quem compete só por preço sofre primeiro. Então, saia na frente. Pergunte a cinco clientes por que eles compram de você. A resposta que mais se repetir é a sua diferença. Coloque essa diferença no atendimento, na vitrine e nas redes. Preço qualquer um copia. Confiança leva tempo.",
c=[("Pesquisa GEM","Negócio próprio é o segundo maior sonho","40%","dos adultos sonham em ter o próprio negócio. Um ano antes, eram 34%",("barras",[("2025",40,"40%"),("2024",34,"34%")]),"gem"),
   ("Pesquisa GEM","Brasil é o segundo país em futuros empreendedores","42,5 milhões","de brasileiros pretendem abrir empresa em até três anos",None,"gem")],
d="""42,5 milhões de brasileiros pretendem abrir uma empresa em até três anos, segundo a pesquisa GEM 2025, divulgada pelo Sebrae. O negócio próprio é o segundo maior sonho do país: 40% dos adultos.

Nem todos vão abrir, claro. Mas quem já está no mercado precisa saber responder: por que o cliente escolhe você?

Descubra a sua diferença em uma semana:

1️⃣ Escolha 5 clientes que compram sempre.
2️⃣ Pergunte a cada um: "O que fez você comprar de mim e não de outro?" e "O que eu poderia fazer melhor?".
3️⃣ Anote com as palavras deles, sem corrigir.
4️⃣ Marque o que apareceu mais de uma vez. Essa é a diferença que o cliente percebe.
5️⃣ Transforme em uma frase curta e use na vitrine, no WhatsApp e no perfil.

Exemplo ilustrativo: três clientes disseram "você entrega no dia que promete". A frase vira: "Combinou, chegou. Entrega no dia marcado".

E a segunda pergunta? Ela mostra o que melhorar antes que o concorrente melhore.

Se um cliente respondesse agora, o que ele diria do seu negócio? 👇

Fonte: GEM 2025/Sebrae (jul/2026).""",
h="#empreendedorismo #diferencialcompetitivo #atendimentoaocliente #vendas #empresario"),

dict(t="De cada quatro reais do Brasil, um vem do agro",
f="De cada quatro reais que o Brasil produz, um vem do agro. Foram 3 trilhões e 200 bilhões de reais em 2025. E de cada quatro trabalhadores do país, um está nele: 28 milhões de pessoas. Agora, preste atenção, empresário: isso não é só fazenda. É transporte, oficina, embalagem, uniforme, marmita, tecnologia, loja e restaurante. Você também pode vender para essa cadeia. Liste dez empresas da sua região que atendem o produtor. Cooperativa, revenda, transportadora, frigorífico. Descubra o que elas compram todo mês e quem decide a compra. Depois, ofereça uma solução pronta, com prazo e preço claros. O dinheiro do agro também passa pela sua rua.",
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

Cuidado: não dependa de um cliente só. Se ele parar de comprar, o seu caixa sente na hora. Acompanhe quanto cada cliente representa nas vendas.

Exemplo ilustrativo: R$ 6.000 de um cliente ÷ R$ 20.000 de vendas = 30% do faturamento em uma só mão.

Qual empresa do agro da sua região poderia ser sua cliente? 👇

Fontes: CNA e Cepea (mai e out/2026).""",
h="#agronegocio #empreendedorismo #vendas #oportunidadedenegocio #empresario"),

dict(t="O Brasil alimenta 800 milhões de pessoas",
f="O Brasil produz comida para cerca de 800 milhões de pessoas, contando os brasileiros. A estimativa é da Embrapa. É quase quatro vezes a nossa população. E a nossa fatia no mundo cresceu. E como o produtor consegue, sem controlar a chuva nem o preço? Ele planeja antes. Decide o que plantar, calcula o custo e se prepara para a safra ruim. Faça o mesmo na sua empresa. Pegue as vendas dos últimos doze meses e marque os três mais fortes e os três mais fracos. No mês forte, guarde. Antes do mês fraco, prepare a oferta e compre menos estoque. Colheita boa começa antes do plantio.",
c=[("Alimentos","Brasil alimenta quase quatro vezes a própria população","800 milhões","de pessoas, incluindo os brasileiros. Estimativa com dados de 2019 e 2020",("barras",[("Alimentadas",800,"800 mi"),("População",212,"212 mi")]),"emb"),
   ("Grãos","Fatia do Brasil no mundo cresce em uma década","de 6% para 8%","da produção mundial de grãos, entre 2011 e 2020",("barras",[("2020",8,"8%"),("2011",6,"6%")]),"emb")],
d="""Um estudo da Embrapa estimou que o Brasil alimenta cerca de 800 milhões de pessoas, incluindo os brasileiros. É uma estimativa, feita com dados de 2019 e 2020, e dá a dimensão do trabalho de quem produz.

O produtor não controla a chuva nem o preço. Por isso, planeja. A sua empresa também tem safra e entressafra. Monte o seu calendário:

1️⃣ Anote as vendas de cada um dos últimos 12 meses.
2️⃣ Some tudo e divida por 12. Essa é a sua média.
3️⃣ Marque os meses acima e abaixo da média.
4️⃣ Para o mês forte: reforce o estoque do que gira, organize a equipe e separe uma parte da sobra.
5️⃣ Para o mês fraco: reduza compras, chame clientes antigos e prepare uma oferta com 30 dias de antecedência.

Exemplo ilustrativo: média de R$ 15.000 por mês. Dezembro vende R$ 24.000 e fevereiro, R$ 9.000. Guardando R$ 6.000 em dezembro, você cobre a diferença de fevereiro (R$ 15.000 − R$ 9.000).

Se você tem menos de 12 meses de registro, comece agora. No ano que vem, essa informação vai valer muito.

Qual é o mês mais fraco do seu negócio? 👇

Fonte: Embrapa (mar/2021).""",
h="#agronegocio #planejamento #gestaoempresarial #empreendedorismo #empresario"),

dict(t="Mais carne em menos pasto: a lição do agro",
f="Em 2025, o Brasil foi o maior produtor de carne bovina do mundo. Foram mais de 12 milhões de toneladas, vendidas também para 177 países. Mas o número que mais interessa a você, empresário, é outro. Desde 1990, a produtividade da pecuária quase triplicou. E a área de pasto diminuiu 18%. Mais resultado, com menos espaço. Isso se chama produtividade. E na sua empresa? Antes de buscar mais espaço, mais estoque ou mais gente, olhe o desperdício. Primeiro: anote por uma semana tudo o que foi refeito, perdido ou ficou parado. Segundo: escolha a maior perda e corrija só ela neste mês. Crescer não é só fazer mais. É perder menos.",
c=[("Pecuária","Brasil lidera a produção de carne bovina em 2025","12,35 milhões","de toneladas, à frente dos Estados Unidos",("barras",[("Brasil",12.35,"12,35"),("EUA",11.81,"11,81")]),"usda"),
   ("Produtividade","Pecuária produz mais em menos área","+183%","de produtividade entre 1990 e 2025, com 18% menos pasto",None,"boi")],
d="""Em 2025, o Brasil produziu 12,35 milhões de toneladas de carne bovina e ficou à frente dos Estados Unidos, segundo o USDA. A carne chegou a 177 países, e a maior parte, 63,3%, ficou no mercado interno.

A grande lição está em outro número. Entre 1990 e 2025, a produtividade subiu 183%, enquanto a área de pastagem caiu 18%, segundo a ABIEC.

Como buscar produtividade na sua empresa:

1️⃣ Durante 7 dias, anote três coisas: o que foi refeito, o que foi perdido e o tempo parado.
2️⃣ Coloque valor em cada item, mesmo aproximado.
3️⃣ Ordene do maior para o menor.
4️⃣ Ataque só o primeiro da lista por 30 dias. Descubra a causa e mude o processo.
5️⃣ Meça de novo e compare.

Exemplo ilustrativo: uma lanchonete joga fora R$ 40 de comida por dia. Em 26 dias de trabalho, são R$ 1.040 por mês. Cortando metade, sobram R$ 520 todo mês, sem vender nada a mais.

Vale para salão, oficina, loja, clínica ou escritório. Retrabalho e espera também custam dinheiro.

Onde a sua empresa mais perde hoje: material, tempo ou retrabalho? 👇

Fontes: USDA (dez/2025) e ABIEC, Beef Report 2026.
Obs.: a Conab estimou uma produção menor para 2025, de 11,38 milhões de toneladas.""",
h="#agronegocio #produtividade #gestaoempresarial #empreendedorismo #pecuaria"),

dict(t="A maior parte do campo é empresa de família",
f="Agro é só fazenda gigante? O Censo do IBGE mostra outra coisa. De cada quatro propriedades rurais do país, três são da agricultura familiar. E elas ocupam mais de 10 milhões de pessoas, duas de cada três que trabalham no campo. É empresa de família. Talvez como a sua. E empresa de família tem um risco: misturar tudo. A conta da casa com a do negócio. A conversa de sócio com a do jantar. Resolva com dois acordos. Primeiro: escreva quem decide o quê. Compra, venda, dinheiro e equipe. Segundo: marque uma reunião por semana, com hora para começar e terminar. Família unida ajuda. Com papel definido, ajuda muito mais.",
c=[("Campo","Três em cada quatro propriedades são familiares","77%","dos estabelecimentos rurais são da agricultura familiar",("dez",7.7),"censo"),
   ("Trabalho no campo","Famílias ocupam a maior parte dos trabalhadores","10 milhões","de pessoas, 67% dos ocupados na agropecuária",("barras",[("Familiar",67,"67%"),("Demais",33,"33%")]),"censo")],
d="""77% das propriedades rurais do Brasil são da agricultura familiar. Elas ocupam mais de 10 milhões de pessoas, 67% de quem trabalha na agropecuária, segundo o Censo Agropecuário de 2017, do IBGE.

No campo ou na cidade, trabalhar em família traz confiança. Também traz confusão quando ninguém sabe quem decide.

Monte o quadro de papéis da família em 30 minutos:

1️⃣ Liste as áreas: compras, vendas, dinheiro, produção ou atendimento e equipe.
2️⃣ Coloque um responsável em cada uma. Só um nome por área.
3️⃣ Combine o limite de decisão. Exemplo ilustrativo: até R$ 500, o responsável decide sozinho. Acima disso, a família conversa antes.
4️⃣ Separe o dinheiro. A conta da casa não paga a empresa, e o caixa da empresa não paga a feira da casa.
5️⃣ Faça uma reunião semanal de 40 minutos: números, problemas e próximos passos. Assunto de casa fica fora.

Deixe o quadro em um lugar visível e revise a cada três meses.

Um bom acordo protege a empresa e, principalmente, a família.

Você trabalha com alguém da família? Qual é o maior desafio? 👇

Fonte: IBGE, Censo Agropecuário 2017.""",
h="#empresafamiliar #agriculturafamiliar #gestaoempresarial #empreendedorismo #agronegocio"),

dict(t="O que o agro sabe sobre vender para o mundo",
f="De janeiro a novembro de 2026, o agro brasileiro vendeu 164 bilhões de dólares para o mundo. É quase meio bilhão de dólares por dia, e 46% de tudo o que o Brasil exporta. Somos os primeiros do mundo em café, açúcar, suco de laranja, soja e carne bovina. E ninguém chega lá no improviso. Comprador de fora exige qualidade igual, prazo cumprido e combinado respeitado. O seu cliente também. Faça dois ajustes hoje. Primeiro: escreva o passo a passo do que você mais vende. Segundo: antes de prometer um prazo, confira a agenda e deixe uma folga. Quem cumpre o que promete vende de novo. No bairro ou no mundo.",
c=[("Exportação","Agro bate recorde de vendas ao exterior","US$ 164,6 bilhões","de janeiro a novembro de 2026, 46,1% do que o Brasil exportou",("barras",[("Agro",46.1,"46,1%"),("Demais",53.9,"53,9%")]),"exp"),
   ("Ranking mundial","Brasil é o número 1 em exportação","1º lugar","em café, açúcar, suco de laranja, soja e carne bovina, safra 2025/26",None,"rank")],
d="""De janeiro a novembro de 2026, o agro brasileiro exportou US$ 164,6 bilhões, 46,1% de tudo o que o país vendeu para fora, segundo o Ministério da Agricultura. O Brasil é o maior exportador de café, açúcar, suco de laranja, soja e carne bovina.

Para vender ao mundo, é preciso entregar o mesmo padrão sempre. A sua empresa ganha com a mesma disciplina.

Crie um padrão para o que você mais vende:

1️⃣ Escolha o produto ou serviço campeão de vendas.
2️⃣ Escreva o passo a passo, do pedido à entrega, em até 10 linhas.
3️⃣ Marque os 3 pontos em que mais acontece erro.
4️⃣ Crie uma conferência rápida antes de entregar: quantidade, qualidade e dados do cliente.
5️⃣ Peça para outra pessoa seguir o passo a passo. Se ela travar, o texto precisa melhorar.

E o prazo? Some o tempo real de cada etapa e coloque uma folga.

Exemplo ilustrativo: 2 dias para produzir + 1 dia para acabamento + 1 dia de folga = prometa 4 dias. Se entregar em 3, o cliente sai ganhando.

Se houver atraso, avise antes do cliente perguntar. Isso também é qualidade.

Qual produto ou serviço você vai padronizar primeiro? 👇

Fontes: Ministério da Agricultura (ago e dez/2026), com dados do USDA.""",
h="#agronegocio #exportacao #qualidade #gestaoempresarial #empreendedorismo"),
]
if __name__=="__main__":
    for i,r in enumerate(R,1):
        n=len((r['f']+' '+CTA).split()); print(i,n,'desc',len(r['d'])+len(r['h'])+2,len(r['h'].split()),r['t'])
        assert len(r['h'].split())==5 and len(r['d'])<2100
    print(543.5/921.6,164.6e3/334,800/212,12000/8000,2800*3,40*26,6000/20000)
