# Padrão de produção dos carrosséis

**Versão:** 1.2 · 23/12/2026
**Perfil:** @10passoscom
**Público:** microempreendedores individuais (MEI).
**Situação:** os 45 carrosséis de 23/12/2026 a 05/02/2027 aprovados e agendados. Em 09/01 está o tema 04; o 03 entra no lugar se um contador conferir até 08/01; 03 aguarda a conferência de um contador.

## 1. O que todo carrossel precisa ter

Definido por Marcelo Sampaio em 23/12/2026:

- De **5 a 7 slides**.
- Conteúdo educativo, informativo, atual e útil, que prenda quem está lendo.
- **Descrição instrutiva e educativa** no post.
- **5 hashtags**.
- Linguagem sempre dirigida ao empresário: "você", "seu negócio". Citar o MEI quando a regra for do MEI.

## 2. Missão e propósito

Pedido de Marcelo Sampaio em 23/12/2026: os carrosséis devem atender à missão e ao propósito da 10Passos.com e entregar valor real para o MEI.

- **Propósito:** transformar vidas e negócios por meio do fortalecimento da gestão empresarial.
- **Missão:** fortalecer a capacidade de gestão dos empreendedores por meio de conhecimento, orientação e tecnologia acessível, promovendo autonomia, produtividade e crescimento sustentável.

Um tema só segue para roteiro se responder "sim" às quatro perguntas:

1. **Resolve** uma dificuldade real de quem administra o negócio sozinho?
2. **Ensina** a planejar, acompanhar, proteger ou executar, em vez de só informar?
3. **Entrega** uma ferramenta que o MEI usa na hora: conta, lista, rotina, mensagem ou plano?
4. **Dá autonomia**, deixando a decisão com o empreendedor, sem prometer resultado?

Notícia ou regra nova só vira carrossel quando leva a uma decisão de gestão. Para os exemplos, usar de preferência a Marmitaria Sabor Caseiro, empresa fictícia do segmento de alimentação, sempre identificada como fictícia.

## 3. Estrutura dos slides (proposta)

| Slide | Função |
|---|---|
| 1 | Capa: uma pergunta ou um problema que o MEI reconhece |
| 2 | O ponto principal, já com a informação mais importante |
| 3 a 5 | Explicação em passos, exemplo com números ou comparação |
| 6 | O que fazer agora: lista curta para aplicar |
| 7 | Chamada final: salvar, enviar para alguém ou comentar, e seguir @10passoscom |

Com 5 ou 6 slides, reduzir a explicação e manter a capa, a parte prática e a chamada final.

## 4. Texto

- Uma ideia por slide, em frases curtas e palavras do dia a dia.
- Explicar siglas e termos técnicos na primeira vez que aparecem.
- Exemplo com números inventados deve ser identificado como exemplo.
- Não prometer resultado, não inventar dado ou depoimento e não criar falsa urgência.
- Antes de escrever, comparar com a agenda e com o [minicurso](MINICURSO_GESTAO_ESTRATEGICA_MEI_20_REELS.md) para não repetir conteúdo.

## 5. Descrição do post

1. Abertura com o tema e por que ele importa.
2. Explicação curta, que complementa os slides em vez de repeti-los.
3. Exercício prático ou passo a passo.
4. Pergunta para os comentários.
5. Exatamente 5 hashtags.

## 6. Fontes

- Regra, prazo, valor ou estatística só entra com fonte oficial (governo, Senado, Câmara, Receita Federal, IBGE, Sebrae).
- Registrar o link e a data da consulta no roteiro.
- Conferir de novo antes de publicar, porque regras e prazos do MEI mudam.

## 7. Visual (proposta)

- Artes feitas no Canva, conforme pedido de Marcelo Sampaio.
- 1080 × 1350 px, o mesmo formato das séries de frases e citações.
- Cores: preto `#0E0F12`, branco `#FFFFFF`, marfim `#F5F0E0`, âmbar `#FFB600` e vermelho `#790909`. Sem verde.
- Âmbar como texto só no fundo preto. Vermelho como texto só no fundo branco. No preto, vermelho apenas como faixa com texto branco.
- `@10passoscom` no topo, como nas outras séries.

## 8. Etapas

1. Tema aprovado.
2. Roteiro e descrição aprovados.
3. Artes produzidas e aprovadas.
4. Arquivos finais em [`posts/06_carrosseis/`](../posts/06_carrosseis/README.md).
5. Data e horário aprovados e linha incluída em `agenda.csv`.

Não pular etapas.

## 9. Publicação

- **Horário:** todos os dias às 17h no Acre (22h UTC), de 23/12/2026 a 05/02/2027. Datas no [calendário](CALENDARIO_CARROSSEIS.md).
- O `publicar.py` publica carrossel quando o campo `arquivo` da `agenda.csv` traz a **pasta** do carrossel, com `slide_01.jpg` em diante. O `relogio.yml` tem o horário das 22:05 UTC.
- Para conferir sem publicar: executar "Publicar no Instagram" com a pasta no campo `preparar`.
- A linha só entra em `agenda.csv` depois que Marcelo Sampaio aprovar a arte e a descrição.
