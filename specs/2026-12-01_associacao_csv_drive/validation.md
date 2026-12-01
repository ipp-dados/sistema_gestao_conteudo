# Validação da associação de CSVs do Drive

**Situação** — Entrega 1 verificada localmente. HML pendente. Entrega 2 ainda não iniciada.

Em 01/12/2026, a suíte completa de `unittest` executou **25 testes com sucesso**, incluindo 14 novos e 11 de regressão, em Python 3.12.10 e Streamlit 1.67.0. Foram usados `AppTest`, API simulada e persistência em CSV temporário. A leitura dos arquivos de Secrets foi desabilitada. A execução com avisos habilitados indicou uso existente de `use_container_width` e avisos de `ScriptRunContext` no modo de teste.

| Critério | Evidência automatizada ou teste previsto | Evidência prevista em HML | Estado |
|---|---|---|---|
| CA1 | Duas páginas simuladas retornaram dois CSVs homônimos com IDs distintos e excluíram a lixeira e um arquivo de imagem. Uma resposta vazia retornou zero opções. Sem token, a interface manteve a opção local e não chamou a listagem. | Localizar na lista um CSV anteriormente exportado pelo app. | Local aprovado |
| CA2 | Prévia de cadastro e edição sem gravação, persistência de `drive:<id>` ao salvar e leitura pelo mesmo ID com metadados de arquivo renomeado. Sair da edição sem salvar preservou o vínculo anterior. | Associar no cadastro, reabrir o conteúdo após renomear no Drive e editar o vínculo. | Local aprovado |
| CA3 | Consulta sob demanda e seleção em Indicadores acionaram a leitura pelo ID sem gravação. Indicadores também manteve a leitura local. | Abrir a referência salva na consulta e visualizar o mesmo arquivo em Indicadores. | Local aprovado |
| CA4 | Token ausente, 401/403/404 e timeout tiveram mensagens sem o detalhe simulado. Arquivo inválido ou acima de 5 MiB foi rejeitado. A aplicação preservou vínculo indisponível e recusou substituição cujo arquivo falhou. | Abrir uma referência com acesso removido e salvar outro campo mantendo o vínculo. | Local aprovado |
| CA5 | CSV local conservou as nove colunas e detectou conflito no vínculo. Importação e edição preservaram valores legados. A suíte de exportação passou e o CSV de aprovados incluiu a referência sem listar ou ler anexos. | Confirmar download e envio de aprovados com referências legadas e Drive. | Local aprovado |
| CA6 | Simular seleção, cancelamento e retorno de ID inválido ou sem acesso pelo componente. | Selecionar no Picker um CSV ausente na listagem inicial e conferir a prévia. | Pendente |
| CA7 | Simular respostas de duas sessões para o mesmo ID e ausência de cache entre contas. | Comprovar acesso negado, compartilhamento e leitura pela segunda conta, registrando se o Picker foi necessário. | Pendente |
| CA8 | Agrupar registros com projetos distintos e um arquivo associado a mais de um projeto. | Filtrar dois projetos e conferir os arquivos listados. | Pendente |

Registrar revisão testada, cenário e resultado para cada critério, sem incluir credenciais ou dados pessoais. Manter as evidências e pendências da exportação no [documento anterior](../2026-11-25_google-drive/validation.md).
