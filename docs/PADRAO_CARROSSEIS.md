# Padrão de produção dos carrosséis

**Versão:** 1.0 · 23/12/2026
**Perfil:** @10passoscom
**Público:** microempreendedores individuais (MEI).
**Situação:** etapa de temas e roteiros. Nenhuma arte produzida e nenhum carrossel agendado.

## 1. O que todo carrossel precisa ter

Definido por Marcelo Sampaio em 23/12/2026:

- De **5 a 7 slides**.
- Conteúdo educativo, informativo, atual e útil, que prenda quem está lendo.
- **Descrição instrutiva e educativa** no post.
- **5 hashtags**.

## 2. Estrutura dos slides (proposta)

| Slide | Função |
|---|---|
| 1 | Capa: uma pergunta ou um problema que o MEI reconhece |
| 2 | O ponto principal, já com a informação mais importante |
| 3 a 5 | Explicação em passos, exemplo com números ou comparação |
| 6 | O que fazer agora: lista curta para aplicar |
| 7 | Chamada final: salvar, enviar para alguém ou comentar, e seguir @10passoscom |

Com 5 ou 6 slides, reduzir a explicação e manter a capa, a parte prática e a chamada final.

## 3. Texto

- Uma ideia por slide, em frases curtas e palavras do dia a dia.
- Explicar siglas e termos técnicos na primeira vez que aparecem.
- Exemplo com números inventados deve ser identificado como exemplo.
- Não prometer resultado, não inventar dado ou depoimento e não criar falsa urgência.
- Antes de escrever, comparar com a agenda e com o [minicurso](MINICURSO_GESTAO_ESTRATEGICA_MEI_20_REELS.md) para não repetir conteúdo.

## 4. Descrição do post

1. Abertura com o tema e por que ele importa.
2. Explicação curta, que complementa os slides em vez de repeti-los.
3. Exercício prático ou passo a passo.
4. Pergunta para os comentários.
5. Exatamente 5 hashtags.

## 5. Fontes

- Regra, prazo, valor ou estatística só entra com fonte oficial (governo, Senado, Câmara, Receita Federal, IBGE, Sebrae).
- Registrar o link e a data da consulta no roteiro.
- Conferir de novo antes de publicar, porque regras e prazos do MEI mudam.

## 6. Visual (proposta)

- Artes feitas no Canva, conforme pedido de Marcelo Sampaio.
- 1080 × 1350 px, o mesmo formato das séries de frases e citações.
- Cores: preto `#0E0F12`, branco `#FFFFFF`, marfim `#F5F0E0`, âmbar `#FFB600` e vermelho `#790909`. Sem verde.
- Âmbar como texto só no fundo preto. Vermelho como texto só no fundo branco. No preto, vermelho apenas como faixa com texto branco.
- `@10passoscom` no topo, como nas outras séries.

## 7. Etapas

1. Tema aprovado.
2. Roteiro e descrição aprovados.
3. Artes produzidas e aprovadas.
4. Arquivos finais em [`posts/06_carrosseis/`](../posts/06_carrosseis/README.md).
5. Data e horário aprovados e linha incluída em `agenda.csv`.

Não pular etapas.

## 8. Publicação: o que falta

O `publicar.py` atual publica imagem única e vídeo. **Ele ainda não publica carrossel.** Antes de agendar o primeiro, é preciso adaptar e testar o script e, se o horário for novo, ajustar também o `relogio.yml`. Até lá, não incluir carrossel em `agenda.csv`.
