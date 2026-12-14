# Plano de associação de CSVs do Google Drive

**Situação** — Aprovado. Entrega 1 implementada e testada localmente, com HML pendente.

## Entrega 1

1. Reusar o cliente autenticado de `conexao_drive.py`. Listar com `files.list`, seguindo `nextPageToken` e restringindo a seleção a CSVs, sem itens na lixeira. Usar nome e MIME como sinais de elegibilidade e confirmar a legibilidade no servidor. Buscar metadados e baixar o conteúdo pelo ID com `files.get` e `alt=media`. Preservar o contrato de `enviar_csv_drive`.
2. Resolver `drive:<id>` como referência Drive e preservar valores legados literalmente. Usar ID como valor de seleção e nome como rótulo. Reusar os pontos de gravação do repositório e a comparação com o registro original. Nunca sobrescrever um vínculo indisponível por uma seleção vazia implícita.
3. Integrar seleção e prévia aos controles de cadastro e edição. Em consulta, abrir sob demanda o anexo do conteúdo escolhido. Em Indicadores, manter a origem local e acrescentar a origem Drive. Reusar pandas e as tabelas existentes, sem baixar cada anexo da grade automaticamente. Manter paridade do comportamento local com `app_visual_demo.py`.
4. Limitar o download a 5 MiB e a prévia a 10 linhas. Validar CSV UTF-8 com ou sem BOM em memória e usar mensagens específicas para sessão sem token, autorização, arquivo indisponível e erro de leitura. Evitar cache compartilhado de arquivos privados e impedir que estado de seleção ou prévia sobreviva à troca de conta.
5. Usar `unittest` e mocks para API, referências e falhas. Usar `AppTest` para gravação explícita, preservação de vínculo, leitura sem gravação e regressão local. Rodar a suíte de exportação atual. Em HML, selecionar um CSV previamente exportado pelo app, associar, reabrir após renomear e conferir a prévia na consulta e em Indicadores.

## Entrega 2

1. Validar a configuração do Picker no projeto Google Cloud do cliente OAuth da HML. Manter `drive.file`. Usar o número do projeto como App ID e uma chave de navegador dedicada, restrita à Picker API e aos referenciadores da HML e de `https://docs.google.com/*`, exigido pelo iframe do Google. Usar a origem da página HML em `setOrigin`. A chamada à Drive API para consultar arquivos continua usando o cliente OAuth existente no servidor.
2. Usar as permissões de leitura concedidas pelo proprietário no Google Drive. Testar duas contas autorizadas no aplicativo antes e depois do compartilhamento, usando o Picker na segunda conta quando a autorização por arquivo for necessária. Manter a conta de serviço do Sheets no papel atual.
3. Agrupar e filtrar referências por `id_projeto` a partir dos registros existentes. Se o mesmo arquivo estiver associado a conteúdos de projetos diferentes, ele aparece em cada projeto correspondente.
4. Automatizar cancelamento e retorno do Picker no limite do componente, validação do ID e agrupamento por projeto. Comprovar seleção real e compartilhamento em HML com duas contas e dados fictícios. Revisar permissões, credenciais e política de privacidade antes do PR.

**Plano técnico mínimo de CA6.** Submeter à revisão de segurança um componente Streamlit de seleção única com a biblioteca oficial do Picker. Ao clicar para abrir, passar o token de acesso da sessão ao componente apenas em memória, com a conta já autenticada. Impedir registro, cache, armazenamento no navegador e transmissão por URL. Descartar o token no encerramento do seletor e manter o fluxo atual de reautenticação. O componente retorna somente o ID selecionado ou o cancelamento. O servidor resolve o ID com a conta atual e reaproveita a validação de acesso, tipo, tamanho e leitura. Cancelamento e falhas preservam o vínculo. O salvamento explícito continua sendo a única gravação. Homologar com um CSV fora da lista inicial e confirmar cancelamento e recusa de um ID inválido ou inacessível. [Integração web](https://developers.google.com/workspace/drive/picker/guides/web-picker) · [Métodos do Picker](https://developers.google.com/workspace/drive/picker/reference/picker.pickerbuilder)

## Fluxo SDD

Levar a especificação e o plano aprovados para `planning` antes de criar a branch `spec/2026-12-01_associacao_csv_drive`. Garantir que a branch de implementação tenha uma base autorizada com o cliente Drive existente. Preencher a validação por entrega, atualizar a documentação funcional e manter a aplicação existente e a homologação da exportação separadas.

Para a implementação local, a branch da especificação partiu de `c19bdc0`, que contém `origin/planning` no histórico e inclui o cliente Drive e a renovação de sessão. Os documentos permanecem na árvore de trabalho. O registro da especificação e do plano em `planning` fica pendente de autorização para commit e push.

Referências oficiais: [escopo drive.file](https://developers.google.com/workspace/drive/api/guides/api-specific-auth), [leitura por ID](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/get) e [Google Picker](https://developers.google.com/workspace/drive/picker/guides/overview).
