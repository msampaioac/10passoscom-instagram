# Instruções para produção e agendamento de Reels — 10Passos.com

Este repositório é a fonte de verdade do minicurso gratuito de gestão estratégica para o MEI de Marcelo Sampaio. Antes de produzir, revisar, editar ou agendar qualquer vídeo:

1. Ler a versão atual de [docs/PADRAO_PRODUCAO_REELS_MEI.md](docs/PADRAO_PRODUCAO_REELS_MEI.md), o [arquivo técnico de configuração](docs/REELS_MEI_CONFIG.json) e a aula correspondente de [docs/MINICURSO_GESTAO_ESTRATEGICA_MEI_20_REELS.md](docs/MINICURSO_GESTAO_ESTRATEGICA_MEI_20_REELS.md). Conferir o aprendizado da última aula. O padrão é cumulativo, não depende de memória de conversa.
2. Preservar look e voz aprovados, imagens em tela cheia, paleta marinho/marfim/âmbar/vermelho profundo (sem verde), composição, tipografia, baseline fixa e animações didáticas sincronizadas. Para legendas, reutilizar [tools/render_reels_caption.py](tools/render_reels_caption.py); rodar `python tools/render_reels_caption.py --self-test` antes de integrar. Revisar todas as legendas e os quadros representativos da versão final. Não alterar elementos aprovados em revisões pontuais.
3. Verificar fontes e descrição miniaula com cinco hashtags. Não antecipar publicação nem anunciar GePro sem autorização.
4. Antes de agendar, verificar mídia final e ID único em `agenda.csv` e `publicados.csv`. Agendar no primeiro dia disponível às 06h Acre (08h Brasília / 11h UTC), uma aula por dia. Preservar a fila dos outros posts e os vídeos anteriores. Confirmar publicação apenas com o registro de execução.
5. Atualizar as fontes de verdade (guia, configuração se alterada e registro da aula) a cada nova versão e correção, registrando dados, decisões e limitações. Evitar duplicar ou contradizer parâmetros. O pedido explícito atual do proprietário prevalece; registrar exceções sem apagar regras gerais. Não salvar credenciais, links assinados, IDs privados ou mídias intermediárias nestes documentos.

Adotar o procedimento completo do guia, inclusive na retomada após uma interrupção. Não declarar produção ou agendamento concluídos sem verificar os artefatos.
