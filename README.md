# Agendador do Instagram @10passoscom

Publica os conteúdos da agenda (`agenda.csv`) pela API oficial do Instagram. A agenda original de 200 posts de imagem vai de dezembro de 2026 a 05/02/2027. Os quatro horários regulares são 9h, 12h, 15h e 18h de Brasília (7h, 10h, 13h e 16h no Acre). O minicurso de 20 Reels tem uma janela diária adicional às **8h de Brasília (6h no Acre, 11h UTC)**, uma hora antes do primeiro post, sem substituir os posts existentes.

Ordem do dia: Reel do minicurso (quando houver arquivo final agendado), Dica de Gestão, Citação livre, Citação de livro, Frase autoral. Cada publicação sai com legenda e 5 hashtags.

## Como funciona
- `posts/`: artes em JPEG; `posts/05_reels/`: arquivos MP4 finais dos Reels (adicionados à medida que forem produzidos).
- `agenda.csv`: data, hora, arquivo e legenda de cada post.
- `publicar.py`: publica o que estiver na hora (no máximo 2 por execução) e anota em `publicados.csv`, para nunca repetir.
- `.github/workflows/publicar.yml`: o GitHub verifica a agenda a cada 10 minutos.
- `.github/workflows/relogio.yml`: acionamento auxiliar às 11:05, 12:05, 15:05, 18:05, 21:05, 22:05 e 23:05 UTC.
- `.github/workflows/importar-reels.yml`: rotina existente de importação de MP4 do Drive. Após importar, cadastrar o vídeo e sua legenda em `agenda.csv`.
- [Minicurso: roteiros e descrições](docs/MINICURSO_GESTAO_ESTRATEGICA_MEI_20_REELS.md) e [Skill de produção e integração com a agenda](docs/PADRAO_PRODUCAO_REELS_MEI.md).
- Reels das dores do MEI (18h no Acre, 20h em Brasília, a partir de 27/12/2026; cada um entra na agenda depois de aprovado): pasta `posts/07_reels_dores`, IDs `dor-NN`.
- Carrosséis (todo dia às 17h no Acre, até 05/02/2027; cada um entra na agenda depois de aprovado): [pasta das artes](posts/06_carrosseis/README.md), [padrão de produção](docs/PADRAO_CARROSSEIS.md), [calendário](docs/CALENDARIO_CARROSSEIS.md) e [temas e roteiros](docs/ROTEIROS_CARROSSEIS.md). Ferramentas para gerar e agendar: `tools/carrosseis/`.

Para mudar uma legenda, uma data ou tirar um post, é só editar a linha dele no `agenda.csv`.

## Configuração (uma vez só)

### 1. Repositório público
As imagens e os MP4 finais precisam de um link público para o Instagram baixar.
Settings > General > Danger Zone > Change visibility > Public.
(Não há senha nem token aqui. O token fica guardado como segredo, que ninguém vê.)

### 2. App na Meta e token
1. Abra https://developers.facebook.com/apps e clique em **Criar app**.
2. Caso de uso: **Gerenciar mensagens e conteúdo no Instagram** (API do Instagram). Tipo: Empresa. Nome: `Agendador 10passos`.
3. No painel do app: **API do Instagram > Configuração da API com login do Instagram**.
4. Em **Gerar tokens de acesso**, clique em **Adicionar conta** e entre com o @10passoscom.
   - Se pedir, vá em **Funções do app > Funções > Testadores do Instagram**, adicione `10passoscom` e aceite o convite no Instagram (Configurações > Apps e sites > Convites de testador).
5. Clique em **Gerar token** ao lado da conta e copie o token (começa com `IG`). Ele vale 60 dias.

### 3. Guardar o token no GitHub
Settings > Secrets and variables > Actions > **New repository secret**
- Name: `IG_TOKEN`
- Secret: cole o token

### 4. Testar sem publicar
Aba **Actions > Publicar no Instagram > Run workflow** (deixe marcado "Só testar"). O log deve mostrar `token válido para @10passoscom` e o próximo post.

Pronto. A partir daí ele publica sozinho nos horários.

## Bom saber
- Os posts não aparecem no Planejador do Business Suite (são publicados direto, na hora certa).
- O GitHub pode atrasar alguns minutos o horário agendado.
- Token vence em 60 dias (por volta de meados de fevereiro), depois do fim da agenda. Para uma nova agenda, gere outro token e troque o segredo.
- Post atrasado mais de 20 horas é pulado, para não sair tudo de uma vez.
