# Associação de CSVs do Google Drive aos conteúdos

**Situação** — Especificação e plano aprovados. Implementação autorizada para a Entrega 1.

## Objetivo

Permitir que pessoas autorizadas localizem e visualizem CSVs do Drive e os associem a conteúdos no fluxo editorial existente. A referência persistente é `drive:<id>`, na coluna `csv_associado`. O arquivo continua no Drive e é lido com a autorização da pessoa autenticada.

## Entregas

1. **CSVs já acessíveis ao aplicativo.** Listar os CSVs acessíveis com o escopo `drive.file`, inclusive exportações do mesmo app quando disponíveis para a conta. Selecionar, ler e visualizar no cadastro, edição, consulta e Indicadores. Cadastro e edição gravam a associação ao salvar; consulta e Indicadores permitem seleção e visualização em modo de leitura.
2. **Seleção, colaboração e organização.** Usar Google Picker para selecionar CSVs ainda indisponíveis para o app, validar o acesso colaborativo com duas contas e organizar as referências por `id_projeto` usando as associações dos conteúdos. O compartilhamento é feito pelo proprietário no Drive, com teste de eventual autorização adicional pelo Picker na segunda conta. A organização inicial consiste em filtrar ou agrupar as referências, sem mover arquivos ou criar pastas automaticamente.

## Compatibilidade

- Manter as nove colunas do Sheets, a chave composta e a verificação de concorrência. Gravar uma referência Drive por conteúdo neste incremento. Valores vazios, nomes locais e listas legadas separadas por `;` continuam válidos sem migração.
- Preservar navegação, formulários, tabelas, upload local com prévia, CSVs de indicadores no disco, importação JSON, modo CSV local e demo visual. A opção Drive integra os controles existentes na interface autenticada.
- Preservar download e envio dos aprovados, o destino e o link da exportação atual. O campo `csv_associado` segue na exportação como texto.
- A lista do Drive reflete os arquivos acessíveis ao aplicativo para a conta atual. A referência gravada não concede compartilhamento. Tratar arquivo indisponível, sessão sem token, autorização insuficiente, falha de rede e CSV inválido sem perder uma associação existente ou bloquear o uso local.

## Critérios de aceitação

| ID | Entrega | Resultado esperado |
|---|---|---|
| CA1 | 1 | A lista apresenta CSVs acessíveis, percorre a paginação, exclui itens na lixeira e diferencia arquivos homônimos por ID. Sem token, os controles locais continuam disponíveis. |
| CA2 | 1 | Cadastro e edição permitem selecionar e visualizar um CSV válido em memória. Salvar persiste `drive:<id>`; cancelar preserva a associação anterior. Renomear o arquivo mantém a referência funcional. |
| CA3 | 1 | Consulta permite abrir o CSV associado ao conteúdo selecionado e Indicadores permite escolher um CSV acessível para visualização. A leitura não grava dados ou associações. |
| CA4 | 1 | Arquivo removido, acesso insuficiente, falha de rede, CSV inválido ou acima do limite produzem mensagens úteis sem expor token ou erro bruto. Ao editar outros campos, o vínculo indisponível permanece; a substituição exige seleção válida e salvamento explícito. |
| CA5 | 1 | Nove colunas, associações legadas, importação, modo local, demo visual, concorrência e download/envio de aprovados continuam funcionando. |
| CA6 | 2 | Picker permite selecionar e visualizar um CSV elegível fora da listagem inicial. Cancelar preserva os dados, e a seleção é validada no servidor antes de ser gravada. |
| CA7 | 2 | Uma segunda conta autorizada no aplicativo consegue ler o arquivo após o compartilhamento e a autorização por arquivo quando necessária. Uma conta sem acesso vê aviso e a referência permanece intacta. |
| CA8 | 2 | É possível localizar os CSVs associados por `id_projeto`, sem misturar projetos ou criar registros, pastas ou permissões no Drive. |

O [incremento de exportação](../2026-11-25_google-drive/validation.md) mantém sua própria homologação e suas pendências.
