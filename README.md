# Agendador do Instagram @10passoscom

Publica sozinho os 200 posts da agenda (`agenda.csv`) pela API oficial do Instagram, às 9h, 11h, 13h e 15h de Brasília, de 18/12/2026 a 05/02/2027.

Ordem do dia: Dica de Gestão, Citação livre, Citação de livro, Frase autoral. Cada post sai com legenda e 5 hashtags.

## Como funciona
- `posts/`: as 200 artes em JPEG (o Instagram só aceita JPEG pela API).
- `agenda.csv`: data, hora, arquivo e legenda de cada post.
- `publicar.py`: publica o que estiver na hora (no máximo 2 por execução) e anota em `publicados.csv`, para nunca repetir.
- `.github/workflows/publicar.yml`: o GitHub roda o script 4 vezes por dia.

Para mudar uma legenda, uma data ou tirar um post, é só editar a linha dele no `agenda.csv`.

## Configuração (uma vez só)

### 1. Repositório público
As imagens precisam de um link público para o Instagram baixar.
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
