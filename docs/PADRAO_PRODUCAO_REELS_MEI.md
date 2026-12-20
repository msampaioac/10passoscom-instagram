# Padrão de produção de Reels educativos para MEI

**Versão:** 2.7 · 20/12/2026  
**Objetivo:** transformar o aprendizado das edições de vídeos sobre planejamento estratégico, identidade empresarial e dores do microempreendedor individual em um padrão repetível de roteiro, edição, revisão e entrega.

## 0. Regra permanente: aprendizado cumulativo

**Antes de produzir qualquer novo vídeo, consultar a versão mais recente deste guia e os aprendizados do vídeo imediatamente anterior.** A produção parte do padrão acumulado, não de um modelo genérico novo. Manter tudo que funcionou e foi aprovado (look selecionado, legibilidade, ritmo, paleta, sincronização, visualizações claras, estilo e restrições editoriais), adaptando apenas ao novo tema e às instruções explícitas do solicitante.

A cada vídeo ou revisão concluída:

1. Identificar o que funcionou, o que foi solicitado como correção e quais decisões são reutilizáveis.
2. Incorporar as correções ao padrão antes de começar o próximo vídeo; não repetir uma falha já corrigida.
3. Atualizar o histórico de aprendizados e versionar o guia no GitHub. Registrar limitações de revisão ou gênese dos materiais quando relevantes.
4. Usar o checklist deste guia na produção e na entrega. Não regenerar gravações válidas só para aprimorar legendas, imagens ou gráficos.
5. Em conflito, a orientação explícita para o vídeo atual prevalece; registrar exceções sem apagar o padrão geral. Não publicar fora da autorização registrada na seção 5.2 nem trocar avatar/look sem autorização.

Assim, cada entrega é uma evolução cumulativa da anterior, com consistência editorial e melhora contínua.

**Evitar repetição de conteúdo:** antes de propor cada aula, comparar a abertura, dados, abordagem, exemplo e exercício com os roteiros anteriores e, quando pertinente, com a transcrição dos vídeos produzidos fora da série. Se houver sobreposição relevante, reformular para apresentar uma entrega nova e conectada à sequência pedagógica. Reutilizar conceitos apenas quando a retomada for intencional e produzir aplicação diferente. Não reutilizar o mesmo dado por comodidade; escolher fonte primária nova e população/período verificáveis.

## 0.1. Contrato de produção permanente — referência técnica atual

**Não reiniciar a edição a partir de um modelo genérico.** O padrão é cumulativo e aplica-se a todos os próximos vídeos de Marcelo Sampaio / 10Passos.com. A configuração [REELS_MEI_CONFIG.json](REELS_MEI_CONFIG.json) concentra os valores a reutilizar; este documento explica a intenção de cada parâmetro. A instrução [AGENTS.md](../AGENTS.md) obriga a consulta do padrão e do roteiro antes de executar novas tarefas no repositório. Em caso de mudança explicitamente solicitada, sincronizar os parâmetros, o histórico e o checklist; não sobrescrever correções anteriores.

| Elemento | Padrão operacional vigente |
|---|---|
| Vídeo | Vertical 9:16, 1080 × 1920, MP4 H.264/AAC, 25 fps quando compatível com a gravação; miniaula ~60 s, sem aceleração artificial. |
| Apresentador | **Marcelo Sampaio podcasting at desk**, look já selecionado; voz clonada autorizada, ritmo natural, imagem original de tela cheia. Não presumir aprovação de um novo look. |
| Identidade | Fundo marinho #102737; texto branco/marfim #F4F7F3; âmbar #FFB600 como destaque principal; vermelho profundo #790909 pontual, com texto claro; ouro #DAA520 pontual. Sem destaque verde. |
| Legenda | Uma única linha, mesma fonte negrito 72 px, largura efetiva de texto ≤820 px, centro x540/y1480, fundo local 114 px, baseline global y1505 px (local y82). Mesmo eixo em todos os trechos e cores. |
| Composição | Fotografias realistas, licenciadas e ilustrativas; apresentador e fotos preservados em tela cheia. Separar áreas de gráfico, imagem, títulos, créditos e legenda; não cobrir rosto ou ponto focal. |
| Animação | Revelar elementos conforme a narrativa; usar movimento suave e espaçamento constante. Geometria, alinhamento e proporções calculados em pixels; não produzir movimento meramente decorativo. |
| Círculo Dourado | Centro (540,730), raios 300/200/100 px, traço 8 px; rótulos centralizados nas faixas; realce por cor sem deformar, redimensionar ou deslocar os círculos. |
| Dados | Fonte primária, período, população e denominador; gráficos proporcionais com escala 0–100% para percentuais; exemplo hipotético rotulado. Capa oficial do livro, autoria/editora quando citado. |
| Encerramento | Exercício aplicável pelo MEI, síntese e continuidade pedagógica. Sem publicidade GePro. |
| Distribuição | Um Reel por dia, 06h Acre / 08h Brasília / 11h UTC, sem alterar os outros quatro posts; descrição em formato de miniaula + cinco hashtags. |

**Regressões proibidas:** (1) âncora `lt` ou centralização vertical por palavra; (2) legenda com duas linhas, alta demais, ou cobrindo elementos importantes; (3) faixa vazia exclusiva que recorte avatar ou fotos; (4) círculos, cartões, números e gráficos com tamanhos/posições incoerentes; (5) uso de verde em vez da paleta atual; (6) imagens genéricas que não explicam a fala; (7) reaproveitamento da gravação anterior como se fosse uma nova aula; (8) modificar elementos não solicitados numa revisão; (9) agendar um arquivo não disponível; (10) confundir agendamento com publicação.

**Reutilização técnica de legendas:** o módulo [render_reels_caption.py](../tools/render_reels_caption.py) fornece a composição de uma legenda RGBA e a divisão em linhas únicas (cada uma exibida em um intervalo próprio). Usar como base e validar seus testes antes de renderizar. Para alterações especializadas, preservar as métricas, o som, o conteúdo, o enquadramento, o layout e os demais elementos aprovados. Não usar o script antigo da aula 02 que alinhava palavras pelo topo. O módulo não gera o avatar, nem alinha áudio, nem edita o vídeo sozinho; o SRT real e a revisão visual continuam obrigatórios.

**Registro obrigatório após cada entrega:** anotar aula, data, versão, objetivo, roteiro e descrição, look/voz, resolução/duração, fontes de fotos e estatísticas, sequência visual e animações, métricas de legenda, resultados da revisão, correções realizadas, limitações, arquivo final e estado efetivamente verificado da fila. Usar o histórico deste guia e a seção da aula no documento do minicurso. Registrar também as solicitações de correção rejeitadas, para não repeti-las. Manter o master no HeyGen e o MP4 de publicação no repositório; se necessário gerar cópia otimizada com resolução, duração e áudio preservados. Conferir SHA/bytes, caminho, ID único, horário e descrição antes de confirmar agendamento. Se houver interrupção de transferência, retomar a partir do arquivo final e verificar o repositório antes de qualquer nova gravação ou escrita; não duplicar a agenda.

**Revisão antes de agendar:** medir cada bloco de legenda e comparar integralmente o texto com a fala/roteiro; inspecionar todos os tipos de cena e transição, trechos longos e palavras com letras maiúsculas, acentos e descendentes. Utilizar como referência mínima o controle da aula 04 (16 quadros amostrados e 5 recortes ampliados); ampliar a amostragem conforme a complexidade. A linha-guia de QA deve aparecer apenas no recorte de inspeção, nunca no MP4. Verificar decodificação, duração, áudio, legibilidade em celular e ausência de recortes/overlap. Reportar as limitações reais da inspeção.

## 1. Direção editorial

- Público prioritário: microempreendedor individual (MEI), com linguagem simples, respeitosa, prática e orientada à tomada de decisão.
- Gancho nos primeiros segundos: uma situação concreta que o empreendedor reconheça (por exemplo, trabalhar o dia inteiro e não saber quanto sobrou no fim do mês).
- Desenvolver o problema com evidências ou exemplos, apresentar uma solução aplicável e encerrar com uma síntese memorável.
- Para temas de gestão, mostrar **como** a ferramenta ajuda a resolver a dor — não apenas definir o conceito.
- Manter conteúdo educativo, sem publicidade ou menção a produtos/serviços enquanto não houver autorização específica.
- Roteiro de aproximadamente 30 a 40 segundos para vídeos avulsos, salvo solicitação específica. Para o minicurso gratuito de gestão estratégica para o MEI, prever aproximadamente 60 segundos por aula; preservar a duração natural da fala, ajustando o roteiro quando necessário, sem acelerar artificialmente para cumprir um número exato. Consultar os [20 roteiros e descrições do minicurso](MINICURSO_GESTAO_ESTRATEGICA_MEI_20_REELS.md).

### Estrutura sugerida

| Etapa | Plano para ~40 s | Função |
|---|---:|---|
| Gancho | 0–7 s | Identificação com a dor |
| Evidência | 7–17 s | Dados verificáveis e visualização clara |
| Solução | 17–31 s | Explicar ações concretas e suas consequências |
| Síntese | 31–40 s | Encerramento em primeira pessoa, com frase de impacto |

Os tempos são referências de planejamento. A edição final segue as falas e os tempos reais da gravação.

## 2. Apresentador e direção de arte

- Usar o avatar/look explicitamente aprovado, preferencialmente com aparência de consultor de negócios, vestuário profissional e ambiente compatível (estúdio ou escritório de consultoria).
- Confirmar separadamente o look e o roteiro antes de iniciar gravação. Não substituir o avatar silenciosamente.
- Preservar voz autorizada, enquadramento original, fundo e ritmo natural. Alterar roupa ou cenário somente quando solicitado.
- Usar formato **9:16, 1080 × 1920, MP4 (H.264/AAC)**, adequado a Reels. Preservar a cadência nativa da gravação.
- Identidade editorial: manter o fundo azul-marinho profundo (`#102737`) e a tipografia branca de alto contraste (`#F4F7F3`). A partir da aula 02/20, substituir o verde-esmeralda de destaque pela paleta institucional 10Passos.com (Manual Técnico E40-R6 aprovado): **Âmbar `#FFB600`** como destaque principal para palavras-chave, números, conceitos, setas e elementos animados; **Vermelho Profundo `#790909`** como destaque complementar e pontual para dores, ênfases editoriais e chamadas à ação, preferencialmente em caixas preenchidas com texto branco/marfim para preservar o contraste. Não aplicar vermelho escuro como texto isolado sobre fundo escuro; não usar branco sobre âmbar. Manter o ouro institucional (`#DAA520`) pontual quando necessário. Não alterar o avatar, o cenário, o ritmo, o roteiro, a descrição ou os demais elementos aprovados por causa da troca cromática.
- Evitar poluição visual, interfaces que se assemelhem a slides carregados, textos pequenos e animações meramente decorativas.

## 3. Legendas

- Legendar toda a fala, sincronizando as entradas e saídas com os tempos reais do áudio (SRT/alinhamento).
- Usar fonte sem serifa em negrito, branca com contorno escuro/sombra leve. No padrão vigente em 1080 × 1920, fixar 72 px em toda a edição e subdividir blocos longos, sem reduzir o tamanho por palavra ou cena.
- Destacar uma palavra ou expressão relevante por trecho em âmbar `#FFB600`: MEI, propósito, custos, demanda, metas, resultados, decisões. Usar vermelho profundo `#790909` somente como fundo de uma chamada pontual com texto claro, conforme contraste e finalidade. Não usar verde como cor editorial de destaque.
- Usar exclusivamente **uma linha por vez** nas legendas, com frases curtas e divisão natural dos trechos longos; evitar cobrir rosto, microfone, o ponto focal da imagem, créditos, informação principal do gráfico ou áreas de interface das redes sociais. Manter o enquadramento original e a imagem em tela cheia; não criar faixas exclusivas, recortes ou áreas vazias para resolver um problema pontual de legenda sem solicitação.
- Centralizar horizontalmente cada frase pela caixa efetivamente desenhada de texto e manter o mesmo eixo vertical da caixa de legenda. **Obrigatório: todas as palavras da linha devem compartilhar uma única linha de base tipográfica (baseline)**, com fonte, tamanho, peso e métricas verticais constantes; desenhar cada trecho colorido sobre a mesma coordenada de baseline (no Pillow, `anchor="ls"`), nunca alinhando cada palavra pelo topo (`anchor="lt"`) ou pelo centro de sua caixa individual. Não recortar/recentralizar verticalmente cada palavra ou frase segundo a altura dos glifos; acentos, capitais, ascendentes e descendentes mantêm suas alturas naturais, mas a baseline é invariável. Calcular a baseline fixa dentro do fundo local com as métricas de ascensão/descensão da fonte. Uma única linha, sem quebra. Na aula 02, preservar estilo e fundo local da legenda e posicionar o centro em x=540, y=1480 em 1080 × 1920, 120 px abaixo da revisão 3. Fonte 72 px, faixa máxima de texto 820 px, fundo local de altura fixa 114 px; para novos vídeos, conferir o posicionamento conforme a tomada e a interface da rede social, sem recortar a imagem nem impor uma faixa vazia.
- Conferir ortografia, pontuação, acentuação e representação dos percentuais (25,5%, 23,1%).

## 4. Imagens e animações: clareza antes de decoração

Cada imagem deve traduzir algo que está sendo falado. Evitar cartões abstratos ou elementos que exijam interpretação extra.

**Aprendizado da sequência “Sem identidade”:** em vez de cinco cartões indistintos, utilizar três fachadas comerciais idênticas, identificando a empresa central com uma seta e as laterais como concorrentes. A conclusão é visualmente imediata: “O cliente não vê diferença”. Trata-se de um exemplo didático, não de uma estatística.

**Aprendizado da sequência de propósito:** quando houver referência a um livro, inserir a capa oficial da edição citada no momento da fala, em canto que não obstrua o rosto, com identificação de autoria/editora. O diagrama Por quê → Como → O quê deve revelar suas partes progressivamente e com nomes legíveis. Círculo Dourado: usar um centro fixo, raios com diferença exata em pixels e contornos de espessura constante; posicionar os rótulos pelo centro óptico das faixas e não animar a escala ou o deslocamento dos anéis. Na aula 02, raios 300/200/100 px e traço de 8 px, centro x=540, y=730, em 1080 × 1920. A animação realça a cor sem alterar a geometria. Utilizar fontes confiáveis e imagens cuja utilização esteja autorizada; não usar uma capa inventada como se fosse a real.

**Aprendizado da sequência de dor:** utilizar imagens profissionais, realistas e coerentes com a rotina de pequenos negócios, por exemplo:

- Empreendedor verificando contas e calculadora ao fim do mês.
- Proprietário de pequeno comércio ouvindo um cliente para entender o mercado.
- Empreendedor registrando prioridades, recursos e metas em um plano de ação.

Intercalar imagens com o apresentador em tela cheia, com movimento suave e sem reutilizar a mesma imagem em intervalos distintos. Imagens geradas ou ilustrativas não são evidência documental de uma empresa real. Usar visualização clara e simples, com uma informação dominante por cena.

## 5. Estatísticas e evidências

- Pesquisar fontes primárias/autoritativas (Sebrae, IBGE, FGV etc.) e verificar população, período, pergunta/indicador e significado antes de escrever o roteiro.
- Não confundir dados de MEI com os de todas as micro e pequenas empresas. Não somar percentuais de respostas possivelmente sobrepostas nem extrapolar causalidade.
- Mostrar cada percentual em tamanho grande, acompanhado do seu significado e da fonte/data na mesma tela. Em gráficos de percentuais, usar escala de 0% a 100% e preenchimento proporcional; comunicar uma estatística por vez quando possível.
- Diferenciar dado verificado de exemplo hipotético, colocando a indicação “Exemplo ilustrativo” em comparações fictícias de meta e realizado.
- Quando a pesquisa não sustentar uma afirmação, reescrever ou retirar a afirmação.

### Exemplo aplicado: dor do MEI

Na [Sondagem Econômica do MEI divulgada pelo Sebrae em 30/06/2025](https://agenciasebrae.com.br/economia-e-politica/otimismo-marca-o-mes-de-maio-entre-microempreendedores-individuais/), referente a maio de 2025, os MEIs apontaram como fatores limitativos o custo financeiro (25,5%) e a demanda insuficiente (23,1%). Apresentar os valores separadamente, com fonte “Sebrae · maio de 2025”, e esclarecer que são obstáculos declarados na pesquisa — não taxas de fechamento de empresas.

Aplicar o conceito de planejamento estratégico em seguida: conhecer mercado e oportunidades, definir metas de vendas, organizar recursos, acompanhar resultados e ajustar as ações. A comparação entre vendas planejadas e realizadas pode ser visualizada por barras, explicitamente como exemplo ilustrativo.

## 5.1. Descrição de cada vídeo (obrigatória)

Todo vídeo novo deve ser entregue acompanhado de uma descrição pronta para copiar no Instagram, mesmo que não haja solicitação separada de descrição. Não confundir descrição de publicação com legendas sincronizadas da fala.

Para cada aula do [minicurso gratuito de gestão estratégica para o MEI](MINICURSO_GESTAO_ESTRATEGICA_MEI_20_REELS.md), a descrição deve começar, sem emoji, título ou hashtags antes dela, pela linha literal abaixo, alterando somente o número de ordem da aula, sempre com dois dígitos:

> Vídeo 01/20 - Minicurso gratuito de gestão estratégica para o MEI.

Para a segunda aula, usar `Vídeo 02/20 - Minicurso gratuito de gestão estratégica para o MEI.`, e assim sucessivamente até `Vídeo 20/20 - Minicurso gratuito de gestão estratégica para o MEI.`. Não atribuir uma numeração falsa a vídeos que não façam parte da série.

Após a linha inicial, escrever uma **miniaula escrita complementar ao vídeo**, não apenas uma legenda curta. Apresentar título da aula, dor do MEI e possíveis causas (sem atribuir causalidade sem evidência), explicar o conceito e por que importa, orientar uma ação concreta, incluir exercício prático ou passos aplicáveis e concluir com uma síntese ou incentivo coerente. A descrição deve aprofundar o aprendizado, ser legível em parágrafos e respeitar a capacidade de publicação do Instagram. Preservar a mesma proposta do roteiro, fontes e contexto. Quando houver dados estatísticos, indicar a fonte e o período ou data de divulgação; incluir o link do documento oficial quando disponível. Finalizar com **exatamente cinco hashtags relevantes** ao tema, sem repetições, preferindo `#MEI` e termos específicos da aula. Para vídeos avulsos, também entregar uma descrição temática com exatamente cinco hashtags; não usar o cabeçalho do minicurso se não pertencer a ele. Manter o conteúdo educativo, sem promoção do GePro, enquanto não houver autorização.

**Exemplo de descrição da aula 01:**

Vídeo 01/20 - Minicurso gratuito de gestão estratégica para o MEI.

Sua empresa tem identidade ou apenas um CNPJ?

Muitos empreendedores enfrentam dificuldades para conquistar clientes, fidelizar consumidores e se diferenciar da concorrência. Frequentemente, acreditam que o problema está apenas no preço ou na falta de divulgação, quando uma das possíveis causas é a ausência de uma identidade empresarial clara.

Ter identidade empresarial vai muito além de possuir um nome, um logotipo ou um CNPJ. Significa compreender quem sua empresa é, por que ela existe, quais princípios orientam suas decisões e qual valor entrega aos clientes.

Quando essa identidade está bem definida, fica mais fácil direcionar suas estratégias, comunicar seus diferenciais e construir relacionamentos de confiança com o mercado.

Exercício prático:

1. Qual problema minha empresa resolve?
2. Por que meus clientes deveriam escolher meu negócio?
3. Quais três características desejo que sejam associadas à minha empresa?

Escreva suas respostas. Elas serão o ponto de partida para a construção da sua identidade empresarial e do seu planejamento estratégico.

Lembre-se: ser pequeno não significa pensar pequeno.

#MEI #IdentidadeEmpresarial #PlanejamentoEstrategico #Empreendedorismo #GestaoEmpresarial

Documentar a descrição juntamente com roteiro, direção visual e referências. Conferir numeração, texto e quantidade de hashtags antes da entrega. Produzir a descrição isoladamente não autoriza publicar o vídeo; aplicar a autorização de agendamento dos vídeos finais do minicurso da seção 5.2.

## 5.2. Integração com a fila de publicação do Instagram

**Autorização do proprietário (19/12/2026):** os novos vídeos do minicurso, a partir da aula 01/20, devem ser enviados à automação existente do perfil @10passoscom depois da conclusão da versão final. Não incluir os vídeos produzidos antes do minicurso. A autorização é para colocar o arquivo final na agenda automática, não para postar de imediato ou publicar versões brutas/testes.

**Horário diário:** 06:00 no Acre (Rio Branco), 08:00 em Brasília, 11:00 UTC. É uma hora antes do primeiro post existente. Preservar integralmente os quatro posts da agenda (07:00, 10:00, 13:00 e 16:00 no Acre). Incluir no máximo uma aula por dia, em ordem de 01/20 a 20/20, na primeira data futura disponível. Se o vídeo não estiver pronto para a janela do dia, utilizar a próxima data disponível, sem compensar com duas aulas no mesmo dia.

**Fluxo para cada nova entrega:**

1. Revisar o roteiro, o look autorizado, a versão final MP4 e a descrição (incluindo datas/fontes, cabeçalho numerado e cinco hashtags).
2. Enviar somente o MP4 final para `posts/05_reels/minicurso_mei_NN.mp4` no repositório `msampaioac/10passoscom-instagram` (NN = 01 a 20). A rotina existente `.github/workflows/importar-reels.yml` importa arquivos por ID do Google Drive; também é possível enviar o MP4 ao GitHub por um método autorizado de transferência de arquivo. Verificar o arquivo efetivamente disponível no repositório antes de agendar. Não tratar link temporário de download do HeyGen como URL pública permanente nem gravar tokens ou links assinados no repositório público.
3. Inserir uma linha em `agenda.csv` na ordem cronológica, preservando as linhas já existentes e usando o ID único `mini-mei-NN`, série `05_reels`, caminho do arquivo e descrição integral. Data/hora de Brasília: `AAAA-MM-DD 08:00`; data/hora UTC: `AAAA-MM-DDT11:00:00Z`. Escapar a legenda corretamente (CSV, com quebras de linha e aspas quando necessárias). Retirar sintaxe Markdown de links na descrição do Instagram, mantendo URL oficial legível quando aplicável.
4. Conferir a inexistência de outro Reel na mesma data e do ID em `agenda.csv` ou `publicados.csv`. Verificar a sequência das aulas, que o arquivo está pronto, que o horário é futuro e que a agenda anterior permanece intacta. Não criar entradas de vídeos ainda não gerados.
5. Deixar `publicar.py` e `.github/workflows/publicar.yml` executarem no horário. O agendador reconhece MP4 e usa a publicação REELS; o relógio auxiliar `.github/workflows/relogio.yml` inclui 11:05 UTC como acionamento de apoio (horário alvo da agenda: 11:00 UTC). Consultar `publicados.csv` para comprovar publicação; se falhar, não duplicar nem publicar duas aulas num mesmo dia. Não declarar um Reel publicado só por estar agendado.
6. Após incluir a linha, verificar no GitHub o caminho, legenda, ID e data/hora e informar ao solicitante se o vídeo foi realmente enviado e está agendado. Se a transferência falhar, preservar o arquivo final e informar o bloqueio, sem criar linha que aponta para mídia inexistente.

A importação, o agendamento e a publicação fazem parte de etapas distintas. Nenhuma publicação imediata deve ser disparada à margem do agendador. A programação está sujeita aos atrasos do GitHub Actions e da API do Instagram.

## 6. Fluxo operacional e controle de qualidade

1. Definir tema, público, objetivo, duração aproximada e formato.
2. Pesquisar e validar os dados; propor roteiro, direção visual e descrição de publicação com exatamente cinco hashtags; aplicar o cabeçalho numerado quando for aula do minicurso.
3. Confirmar look escolhido e roteiro antes de gerar a fala. Verificar disponibilidade da geração.
4. Preparar imagens e gráficos vinculados às frases do roteiro; guardar referências e fontes.
5. Renderizar a fala e compor imagens, infográficos, legendas e trilha discreta conforme os tempos reais. Preservar áudio e lip sync.
6. Revisar a montagem em tamanho de celular: legibilidade, hierarquia, compreensão sem ambiguidade, transições, sincronismo, áudio e ausência de cortes de fala. Conferir especialmente o início, os números, a explicação visual e a conclusão.
7. Corrigir problemas em edição, sem consumir uma nova geração de avatar se a gravação continua válida. Caso falte saldo, preservar os materiais e solicitar autorização antes de qualquer nova gravação.
8. Exportar, verificar dimensões, duração, reprodução e áudio; salvar como versão identificável, sem apagar versões anteriores. Informar se a revisão se limitou a quadros e análise técnica de áudio, em vez de afirmar que houve escuta integral.
9. Entregar o vídeo final e a respectiva descrição; para os novos Reels do minicurso, completar a transferência e inclusão na fila conforme a seção 5.2. Não publicar imediatamente nem alterar os quatro posts existentes.

### Checklist de aceitação

- [ ] Look profissional aprovado.
- [ ] Roteiro aprovado, com gancho, dor, solução e encerramento.
- [ ] Estatísticas verificadas e contextualizadas.
- [ ] Legendas em uma única linha, grandes, legíveis, sincronizadas, alinhadas pelo centro na mesma altura em todas as cenas, medidas individualmente pela caixa efetivamente desenhada, com todas as palavras na mesma baseline (inclusive destaques, maiúsculas, acentos e descendentes), e verificadas em quadros renderizados (incluir as mais longas, transições e palavras com alturas de glifos diferentes), suficientemente baixas para não cobrir o ponto focal, e com palavras de destaque; manter enquadramento original.
- [ ] Imagens concretas e profissionais que explicam a fala.
- [ ] Gráficos e comparações legíveis; resultados hipotéticos rotulados; conferir alinhamento geométrico e espaçamento em pixels dos diagramas em todos os estágios.
- [ ] Capa oficial identificada quando houver citação de livro.
- [ ] Voz, contexto e duração natural preservados; trilha sem competir com a fala.
- [ ] MP4 vertical Full HD conferido e versão final salva.
- [ ] Descrição de Instagram individual em formato de miniaula escrita: título, dor e possíveis causas, importância, orientação, exercício prático, exatamente cinco hashtags relevantes e fonte/período dos dados quando aplicável.
- [ ] Para aula do minicurso, descrição começa com `Vídeo NN/20 - Minicurso gratuito de gestão estratégica para o MEI.` (NN de 01 a 20, conforme a aula).
- [ ] Para novos Reels do minicurso, arquivo final disponível em `posts/05_reels/`, registro válido e único em `agenda.csv` às 06:00 no Acre e descrição verificada; se bloqueado, informar.
- [ ] Sem divulgação de produto nem postagem fora da autorização de agendamento.

## 7. Histórico do aprendizado (atualização contínua)

| Referência | Aprendizado incorporado |
|---|---|
| Planejamento estratégico para o MEI | O look de consultor precisa ser explicitamente conferido; não presumir que o visual desejado foi aplicado. |
| Identidade forte para o MEI — Comece pelo Porquê | Legendas maiores; capa oficial na citação; Círculo Dourado em etapas; substituir cartões abstratos pela metáfora das fachadas idênticas. Versão revisada: 27 s. |
| Dor do MEI — Planejamento estratégico | Apresentar dados estatísticos em gráficos proporcionais com fonte; imagens realistas da dor e das ações de gestão; exemplo visual de meta versus realizado. Edição final: 43 s, Full HD vertical. |
| Pandemia — Planejamento estratégico e gestão de riscos | Contextualizar os fechamentos definitivos estimados pelo IBGE na primeira quinzena de junho de 2020: todas as causas de encerramento, não exclusivamente a pandemia nem especificamente MEIs. Mostrar os denominadores separadamente. Distinguir imagem ilustrativa de registro histórico. Explicar gestão de riscos em três passos concretos: queda nas vendas, reserva financeira e canais alternativos de venda. Usar fotos licenciadas ([Pexels](https://www.pexels.com/license/)) e preservar a gravação válida. Edição final: 33 s, Full HD vertical; revisão por quadros e análise técnica de áudio. |
| Minicurso gratuito de gestão estratégica para o MEI — 20 Reels | Documentar roteiro completo, objetivo, direção visual, referências e descrição pronta para Instagram por aula. Cada vídeo novo tem descrição com exatamente cinco hashtags; nas 20 aulas, usar cabeçalho obrigatório numerado de 01/20 a 20/20. Duração aproximada de 60 s. |
| Integração com agendador Instagram (19/12/2026) | Um novo Reel diário, a partir de 01/20, uma hora antes do primeiro post: 06h Acre, 08h Brasília, 11h UTC. Preservar os quatro posts e os vídeos anteriores fora da fila; enviar somente o MP4 final e registrar descrição em `agenda.csv`. |

| Aula 01/20 — Identidade empresarial | Abrir com “CNPJ ≠ identidade” em cartão de leitura imediata; contrastar propostas reais com fotos ilustrativas de padarias (Pexels, Tim Douglas #6205541; Joan Jaimes Lara #31459831); colocar rótulos fora dos rostos e das zonas de legenda; fechar com exercício prático (Artem Podrez #6779331). O look de podcast à mesa foi escolhido expressamente, em vez do escritório sugerido. Preservar fala natural mesmo abaixo de 60 s: 48,7 s. Revisão por quadros amostrados e análise técnica de áudio; não houve escuta integral. Para publicar MP4 acima do limite de transferência, manter o original no HeyGen e criar cópia 1080 × 1920 H.264/AAC, 25 fps, otimizando bitrate sem mudar edição, áudio ou duração; comparar resolução, duração e qualidade amostrada antes de incluir na agenda. |

| Aula 02/20 — ajuste de direção de arte (20/12/2026) | Por solicitação do Marcelo, substituir todos os destaques verdes pelos tons de marca confirmados no Manual Técnico E40-R6: âmbar `#FFB600` para conceitos, palavras-chave e números; vermelho profundo `#790909` para ênfases pontuais com texto claro e contraste adequado. Manter o restante do padrão aprovado; não alterar retroativamente a aula 01 já publicada. |

| Aula 02/20 — Propósito empresarial | Aplicação da nova paleta da marca, com âmbar para palavras-chave e vermelho profundo com letras claras para propósito, exercício e ênfase. Capa oficial da [edição comemorativa (Sextante, 2026)](https://sextante.com.br/products/comece-pelo-porque-edicao-comemorativa-revista-e-atualizada), identificada com autor e editora; Círculo Dourado revelado em etapas na ordem real da fala (O quê, Como, Por quê), núcleo em vermelho profundo. Fotos ilustrativas licenciadas Pexels: [Alex Ozerov-Meyer, corte de cabelo](https://www.pexels.com/photo/woman-holding-comb-and-scissors-17784000/) e [RDNE Stock Project, autoestima](https://www.pexels.com/photo/a-woman-looking-at-the-mirror-7755209/). Corrigir sobreposição de legendas com crédito do livro e contorno do diagrama, preservando a zona central de leitura; enquadrar foto para manter o sorriso identificável. Duração natural 42,56 s, 1080 × 1920; revisão por quadros de amostra e análise técnica de áudio, sem escuta integral. |

| Aula 02/20 — revisão visual e correção da revisão (20/12/2026) | A primeira revisão separou a legenda numa faixa própria e reenquadrou o avatar, abordagem rejeitada pelo Marcelo por mudar desnecessariamente a composição. Orientação definitiva: restaurar imagens e avatar de tela cheia, manter identidade e estilo da legenda, apenas alinhá-la e posicioná-la mais abaixo; refazer somente a geometria do Círculo Dourado com diferença radial de 100 px, contorno uniforme e centro estável, rótulos centrados nas faixas. Não fazer alterações adicionais não solicitadas. Preservar roteiro, áudio, descrição, horário e demais posts. |

| Aula 02/20 — revisão exclusiva de legendas | Marcelo esclareceu: não alterar absolutamente nenhum outro elemento do vídeo; legendas apenas em uma linha por vez, centralizadas e um pouco abaixo da revisão anterior. Eixo fixo x=540, y=1480, em 1080 × 1920. Dividir os blocos longos dentro dos intervalos anteriores (sincronismo interno aproximado); preservar cores, fundo local, layout visual, diagrama e áudio. Verificar a ausência de legendas anteriores residuais. |

| Aula 03/20 — missão e propósito | Reutilizar rigorosamente a legenda aprovada na aula 02: linha única em todas as cenas, eixo x=540/y=1480, fonte 72 px, largura textual máxima 820 px, fundo local 114 px. Validar numericamente a caixa pintada de todas as legendas, o alinhamento vertical/horizontal e a ausência de quebra, com conferência de quadros renderizados; usar SRT real, preservar a sequência textual completa e não separar nomes próprios. 43 legendas medidas; 16 quadros revisados. Gráfico de propósito e missão em estágios narrados, caixas com espaçamento constante, rótulos centrados; imagens ilustrativas distintas de confeitaria, celebração, trabalho artesanal e atendimento. Manter o look original em tela cheia; não criar área vazia para legendas. Duração natural 52,52 s. Revisão por amostragem de quadros e análise técnica do áudio, sem escuta integral. |

| Aula 03/20 → aula 04/20 — correção tipográfica solicitada por Marcelo | O posicionamento geral das legendas estava centralizado, mas palavras da mesma linha ainda apresentavam alturas distintas: o código anterior usava a âncora de topo `lt` separadamente em cada palavra. A solução é uma baseline comum fixa (`ls`) para todas as palavras, mantendo o eixo x=540, y=1480 do fundo local, altura 114 px, mesma fonte/tamanho e destaques cromáticos. Validar a baseline das palavras e o centro horizontal de todas as frases; inspecionar especialmente trechos com acentos, maiúsculas e descendentes na imagem renderizada. Aplicar em todos os próximos vídeos; não modificar vídeos já produzidos sem solicitação. |

| Aula 04/20 — validação da linha de base comum | Aplicar `anchor="ls"` a cada palavra, com baseline global y=1505 px (82 px no fundo local de 114 px), eixo de centro x=540/y=1480 e fonte 72 px. Recortar somente horizontalmente; não recalcular altura ou deslocamento vertical a partir da caixa de tinta de palavras isoladas. Acentos, ascendentes e descendentes mantêm suas formas tipográficas naturais, sem alterar a baseline. Verificação numérica de 42 legendas, revisão de 16 quadros e 5 recortes ampliados com linha-guia de QA (ausente no vídeo final). Cores âmbar e vermelho profundo, fotos ilustrativas de manutenção e atendimento profissional, gráfico de etapas com espaçamento consistente. Duração natural 47,64 s. Revisão amostrada de imagem e análise técnica de áudio, sem escuta integral; subdivisão interna dos intervalos SRT aproximada. Manter esse ajuste em todos os próximos Reels. Não modificar vídeos anteriores sem solicitação. |

| Aula 04/20 — persistência do padrão e conclusão do agendamento | Em 20/12/2026, o arquivo final foi transferido ao GitHub como cópia otimizada (10.598.470 bytes, SHA Git ed1ee3912ac92f91729aaa9ece9cfcc8dfd26b9f), mesma resolução, duração e áudio do master. Fila `mini-mei-04`, 23/12/2026 às 06h Acre, verificada; quatro posts preservados. Por solicitação do Marcelo, consolidar o contrato de produção permanente, preservar as correções, disponibilizar parâmetros e componente de legenda reutilizáveis; requerer consulta e validação em cada nova produção. |

| Aula 05/20 — valores empresariais (20/12/2026) | Aplicar o padrão v2.5 sem mudança de parâmetros: mesmas cores, avatar, voz e fonte; 46 legendas em linha única, baseline global y=1505, centro x=540/y=1480. A transcrição SRT corresponde integralmente ao roteiro; subdivisões internas aproximadas. Fotos profissionais ilustrativas licenciadas Pexels: [Alena Darmel, transparência](https://www.pexels.com/photo/a-person-signing-a-document-7641990/), [Tima Miroshnichenko, qualidade](https://www.pexels.com/photo/tape-measure-on-a-person-s-arm-6765648/), [iMin Technology, compromisso](https://www.pexels.com/photo/smiling-employee-giving-a-paper-bag-with-receipt-to-a-customer-12935094/). Na revisão, optar por foto horizontal integral em cartão marinho quando o corte vertical comprometer rostos e ação; nunca recortar o avatar. Definição revelada em três etapas e exercício em duas etapas. Duração natural 45,20 s; 16 quadros e 5 recortes verificados, análise técnica de áudio (sem escuta integral). Master e arquivos editáveis salvos no HeyGen; cópia final 9.033.337 bytes, SHA Git ef0eddb13f17a19f239c5145bf93713f8b14db34, 1080 × 1920, 25 fps, H.264/AAC, áudio idêntico ao master, SSIM amostral 0,994353. Fila `mini-mei-05`, 24/12/2026 06h Acre; demais posts preservados. |

| Aula 06/20 — posicionamento estratégico (20/12/2026) | Marcelo aprovou a aula 05 e escolheu expressamente o look **Curlyhaired host at a studio microphone** para a aula 06, mantendo a voz clonada anterior e todos os parâmetros de edição do v2.5. Não presumir que a troca seja uma alteração geral do avatar para toda a série; confirmar novas escolhas. Três fachadas fictícias de igual geometria, identificação da empresa central e concorrentes, destaque progressivo preço → valor percebido; ilustrações didáticas, não estatísticas. Fotos ilustrativas licenciadas Pexels: [Michael Burrows, costura](https://www.pexels.com/photo/female-seamstress-sewing-during-work-in-studio-7148012/), [Pavel Danilyuk, ajuste de roupa](https://www.pexels.com/photo/a-tailor-using-a-measuring-tape-6461072/); manter foto vertical sem rótulo sobre rosto e foto horizontal integral em cartão marinho. Exercício em três estágios. SRT coincide com roteiro; 44 blocos, baseline y=1505, centro x=540/y=1480, subdivisões internas aproximadas. 16 quadros e 5 recortes ampliados verificados, análise técnica de áudio sem escuta integral. Duração natural 48,12 s. Master e projeto editável no HeyGen; cópia final 9.799.249 bytes, SHA Git ff687a89bb50aa0329625f61cbe134868683a6e7, 1080 × 1920, 25 fps H.264/AAC, áudio idêntico, SSIM amostral 0,995335. Agendar `mini-mei-06` para 25/12/2026 às 06h Acre; preservar quatro posts. |

| Aula 07/20 — guerra de preços (20/12/2026) | Marcelo aprovou a aula 06 e autorizou o próximo vídeo com o mesmo look Curlyhaired host at a studio microphone e voz clonada. Manter os parâmetros de edição v2.5. Dado primário confirmado na [Sondagem Econômica do MEI (Sebrae, maio/2025, divulgada em 30/06/2025)](https://agenciasebrae.com.br/economia-e-politica/otimismo-marca-o-mes-de-maio-entre-microempreendedores-individuais/): 22,1% dos MEIs consultados apontaram concorrência no próprio setor como fator limitativo. Escala 0–100, preenchimento 186/840 px (arredondado ao pixel mais próximo de 22,1%), revelação progressiva, fonte e período em área separada da legenda; não inferir causalidade ou taxa de falência. Fotos ilustrativas Pexels: [Komang dewi, entrega](https://www.pexels.com/photo/a-woman-packing-orders-7436476/), [Mike Jones, escuta do cliente](https://www.pexels.com/photo/a-woman-at-a-counter-talking-to-a-customer-9050560/). Comparação preço/valor e sequência ouvir, identificar, comunicar. SRT integralmente coincidente com o roteiro; 43 blocos, centro x=540/y=1480 e baseline y=1505, subdivisões internas aproximadas. 16 quadros e 5 recortes verificados, análise técnica de áudio sem escuta integral. Duração natural 48,04 s. Master e projeto editável no HeyGen; cópia final 9.433.253 bytes, SHA Git e4d87aafb73670f2d63b92108f19b18d1f39b941, 1080 × 1920, 25 fps H.264/AAC, áudio idêntico, SSIM amostral 0,996984. Fila `mini-mei-07`, 26/12/2026 06h Acre; preservar os quatro posts. |

| Aula 08/20 — experiência do cliente (20/12/2026) | Marcelo aprovou o roteiro, a descrição e a continuidade do look Curlyhaired host at a studio microphone, com voz clonada autorizada. Preservar parâmetros v2.5. Contraste de experiências no mesmo restaurante hipotético (rotulado exemplo ilustrativo, sem associar pessoas reais a atendimento ruim), jornada progressiva em quatro cartões com três momentos numerados: primeiro contato e atendimento agrupados, entrega e pós-venda. Fotografias ilustrativas licenciadas Pexels: [Nano Erdozain, atendimento](https://www.pexels.com/photo/smiling-waitress-serving-pizza-to-customer-at-cafe-28945097/), [cottonbro studio, celular/avaliação](https://www.pexels.com/photo/person-holding-black-smartphone-near-white-ceramic-cup-on-white-table-4255419/). Evitar transição que sobreponha texto/gráfico a rosto: usar passagem de 0,20 s por marinho entre fotografia/avatar e gráfico; dissolução apenas entre estados gráficos. Na revisão, reagrupar palavras funcionais isoladas em frases naturais, mantendo todas as palavras na ordem do roteiro e a largura máxima de 820 px. SRT coincide integralmente com roteiro; 41 blocos, baseline y=1505 e centro x=540/y=1480; subdivisões internas aproximadas. 16 quadros e 5 recortes ampliados revisados, análise técnica de áudio (média −19,3 dB, pico −2,9 dB, sem escuta integral). Duração natural 45,64 s, sem dados estatísticos. Master e projeto editável no HeyGen; cópia final 9.193.341 bytes, SHA Git 0b2044111a45ed8ddd12af6d495806f29c3e5245, 1080 × 1920, 25 fps H.264/AAC, áudio idêntico, SSIM amostral 0,996797. Fila `mini-mei-08`, 27/12/2026 06h Acre; preservar os quatro posts. |

**Orientação pedagógica do Marcelo — 20/12/2026, aulas 09–20:** construir o planejamento estratégico do próprio MEI cumulativamente (dor concreta → possíveis causas → solução → exercício/entrega para o plano de 90 dias). Manter os oito vídeos já produzidos e a identidade visual v2.5; usar confeitaria fictícia como exemplo recorrente a partir da aula 11. Cada descrição deve aprofundar a dor e orientar a entrega prática. Roteiros e descrições revisados na versão 2.8 do documento do minicurso; confirmar o novo look selecionado e apresentar roteiro/descrição antes de gerar. Nenhuma nova linha de agenda até validar cada mídia final.

**Aula 09/20 — diagnóstico de mercado (20/12/2026):** Marcelo selecionou o Photo Avatar e aprovou roteiro/descrição. Não pressupor esta escolha para as outras aulas; confirmar look antes de gerar. Preservar identidade v2.5 e incorporar nesta revisão o aprendizado de transições: uma dissolução de 0,20 s chegou a sobrepor títulos de dois gráficos; substituir por passagem suave através do fundo marinho (#102737) entre cenas com títulos diferentes, fotografias ou avatar, mantendo a legenda independente. Revelar elementos internos progressivamente sem deformar geometria. Três possíveis causas de vendas baixas (solução, público e comunicação) são hipóteses, não conclusões; usar vermelho profundo em cartões conceituais, não em fotos que possam associar pessoas reais à dor. Dado primário [Sebrae, sondagem maio/2025, divulgada em 30/06/2025](https://agenciasebrae.com.br/economia-e-politica/otimismo-marca-o-mes-de-maio-entre-microempreendedores-individuais/): 23,1% dos MEIs consultados apontaram demanda insuficiente como fator limitativo; gráfico 194/840 px, escala 0–100%, população, período e fonte separados da legenda. Fotos licenciadas Pexels: [Hiep Nguyen](https://www.pexels.com/photo/a-man-sitting-on-a-chair-in-a-shop-and-using-his-phone-18703295/) e [Centre for Ageing Better](https://www.pexels.com/photo/barista-talking-to-client-behind-counter-11284048/). Exercício: conversar com cinco clientes e identificar melhoria na oferta. 43 blocos de legenda, eixo x540/y1480, baseline y1505, largura ≤820 px por bloco; correspondência integral SRT/roteiro e tempos internos aproximados. 16 quadros e 5 recortes revisados; áudio analisado tecnicamente, não escutado integralmente. 49,76 s, 1080 × 1920, H.264/AAC a 25 fps. Diante do limite diário de edição no sandbox HeyGen, renderizar em ambiente de edição alternativo usando o mesmo módulo de legendas e parâmetros, sem regenerar narração válida; transferir master e materiais ao projeto pelo fluxo autorizado e verificar estado pronto. Master pronto no HeyGen, cópia final 9.391.893 bytes, Git SHA `8ea45c6e6bf184899496015298e386277d602ab2`, áudio idêntico, SSIM amostral 0,981214. Agenda `mini-mei-09` em 28/12/2026, 06h Acre, sem mexer nos quatro posts.

**Aula 10/20 — diagnóstico financeiro (20/12/2026):** Marcelo solicitou revisão de repetição. Comparar os 20 roteiros e vídeo “Dor do MEI | Planejamento Estratégico” (transcrição original) confirmou repetição de gancho e estatística de 25,5% do Sebrae maio/2025, não uma duplicação integral. Reformular para “O dinheiro da empresa é seu?”: separação pessoal/empresa, resultado simplificado versus caixa, projeção financeira de 30 dias como entrega para o plano de 90 dias. Novo dado de 63% dos MEIs consultados que usavam contas de pessoa física para pagar despesas empresariais, [Sebrae — Hábitos de Uso de Produtos Financeiros, segunda edição, divulgada em 22/03/2023](https://agenciasebrae.com.br/dados/tres-a-cada-cinco-empresarios-ja-pagaram-despesas-da-empresa-com-sua-conta-pessoa-fisica/); entrevistas dez/2022–jan/2023, 6.126 no total de todos os portes, não chamar esse total de amostra exclusiva de MEIs. Gráfico 529/840 px, escala 0–100%. Cartões com valores exatos e exemplo ilustrativo; não inferir saldo a partir do faturamento/lucro; sequência de registros e previsão = saldo inicial + recebimentos previstos − pagamentos previstos. Fotos neutras e licenciadas [Mikhail Nilov](https://www.pexels.com/photo/woman-sitting-at-table-while-using-a-calculator-8297211/) e [kaboompics](https://www.pexels.com/photo/person-holding-oink-calculator-7680744/) ([licença Pexels](https://www.pexels.com/license/)). Usar etapa de revelação mantendo o título e cartões existentes estáveis, sem transição que oculte toda a construção; passagem de 0,20 s por marinho entre cenas distintas. Apresentador conclui o gancho antes das imagens; reservar leitura do exercício durante a conclusão. Photo Avatar explicitamente confirmado para esta aula e voz clonada utilizada; manter parâmetros técnicos v2.6 sem alterações. 46 blocos, eixo x540/y1480, baseline y1505, 123 palavras coincidentes com o SRT; subdivisões internas aproximadas. 22 quadros e cinco recortes ampliados revisados, áudio verificado tecnicamente (−19,6 dB média, −2,7 dB pico) sem escuta integral. 54,08 s, 1080 × 1920, H.264/AAC 25 fps. Montagem alternativa devido ao limite diário do sandbox HeyGen; master pronto no projeto e materiais transferidos. Cópia final 8.796.736 bytes, SHA Git `a460b19e34a61134232f9e73874153f7815db858`, áudio idêntico, SSIM amostral 0,984079. Fila `mini-mei-10` em 29/12/2026 às 06h Acre, preservados os quatro posts.


**Vídeo avulso — “Assuma Suas Decisões” (protagonismo, 20/12/2026):** revisão de vídeo anterior à série, por solicitação de Marcelo. Manter integralmente a narração original (incluindo a atribuição já presente na gravação), avatar, enquadramento, cortes e imagens de apoio; substituir somente a cartela final e acrescentar títulos em área superior com contraste marinho, destaques em âmbar e marfim, três etapas de escolhas/riscos/direção reveladas progressivamente, transições discretas e legendas com baseline fixa. Sem nova geração de avatar/voz, sem novas estatísticas ou imagens de terceiros. 26 blocos em linha única, centro x540/y1480, baseline y1505, fonte 72 px, largura efetiva ≤820 px. O vídeo de origem não disponibilizava SRT; tempos de legenda aproximados a partir de cortes e pausas da forma de onda e roteiro das cenas; não afirmar sincronização palavra por palavra nem escuta integral. Registrar esta exceção, mantendo SRT real como regra para novas aulas. Teste do módulo aprovado; revisão visual de 17 quadros e cinco recortes ampliados; 700 quadros, 28,011 s, 1080 × 1920, H.264/AAC 25 fps, 13.869.019 bytes, fluxo de áudio original idêntico por SHA-256. Master pronto e salvo em projeto separado no HeyGen; original preservado. Nenhuma publicação ou alteração na agenda, no minicurso ou nos parâmetros técnicos. Aguardar aprovação editorial.

**Revisão pontual do vídeo avulso “Assuma Suas Decisões” — 20/12/2026:** por pedido explícito de Marcelo, remover exclusivamente a camada de legendas inferiores da versão editada; títulos superiores, destaques, cartela final, imagens, animações, enquadramento, cortes e áudio permanecem iguais. Exceção restrita a este vídeo, sem mudar a regra permanente de legendas para os próximos Reels. Renderização da mesma composição com a camada de legenda desativada; 17 quadros revisados, 700 frames, 28,011 s, 1080 × 1920, H.264/AAC, 25 fps, 13.903.138 bytes; áudio idêntico por SHA-256. Versão anterior preservada no histórico e revisão salva na biblioteca. Nenhuma publicação ou alteração de agenda.

Este guia documenta o padrão editorial e a integração com a fila; não contém mídias, credenciais ou identificadores privados.
