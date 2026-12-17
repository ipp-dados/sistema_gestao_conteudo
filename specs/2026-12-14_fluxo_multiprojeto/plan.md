# Plano do fluxo editorial multiprojeto

**Situação:** aprovado como base para implementação incremental, conforme as decisões do [spec.md](spec.md).

## Base e arquitetura

A revisão de referência da associação Drive é `b939a2d` na branch `spec/2026-12-01_associacao_csv_drive`. Ela mantém nove colunas em `CONTEUDOS`, usa `(id_projeto, id_conteudo)` para identificar linhas e guarda a referência em `csv_associado`. Projetos hoje são valores de linhas ou do JSON. O CA8 deriva projetos e vínculos dos conteúdos existentes, portanto um projeto ou uma planilha vazios ainda não aparecem nesse catálogo. A página Revisões lista registros, e a exportação filtra aprovados de um conjunto global. A HML teve o código do CA8 publicado em `4dd2038`, com runtime ainda sem confirmação.

Propor duas abas no mesmo arquivo de armazenamento e uma coluna adicional em `CONTEUDOS`. A **planilha de indicadores** é a entidade que referencia a fonte consultada. O arquivo Google Sheets que persiste o sistema contém as abas de dados.

| Estrutura | Campos mínimos e regras |
|---|---|
| `PROJETOS` | `id_projeto` estável, `nome`. Preservar IDs históricos e gerar IDs para os novos cadastros. |
| `PLANILHAS_INDICADORES` | `id_planilha_indicadores` estável, `id_projeto`, `nome`, `referencia_fonte`. A fonte pode ser reutilizada em outro projeto por vínculo próprio. |
| `CONTEUDOS` | Preservar A:I e acrescentar `id_planilha_indicadores` em J. Manter a chave constitucional `(id_projeto, id_conteudo)`, inclusive entre planilhas do mesmo projeto. Confirmar que a planilha pertence ao projeto em todas as escritas. |

## Sequência de implementação proposta

Incremento MP3 de 16/12 solicitado na homologação. Compartilhar a página entre app e demo, usando a lista já filtrada, as prévias existentes e `atualizar_conteudo` com a versão aberta. Isolar formulário e notas por conta, contexto e conteúdo. Verificar transições, concorrência, prévia sem gravação e exportação no AppTest antes de publicar apenas o incremento na HML. Retorno por reversão do commit da HML, sem migração.

Reusar Streamlit, Google Sheets, CSV local e o cliente Drive já adotados. Introduzir somente persistência, validações e controles de interface necessários ao fluxo aprovado.

O primeiro bloco reutiliza as páginas e os formulários existentes com o contexto selecionado na barra lateral. A configuração `[multiprojeto].habilitado` permite ensaiar o novo esquema em uma base separada antes da migração, mantendo o caminho anterior disponível. O cadastro utiliza as fontes já acessíveis à sessão. A implementação do Picker continua regida pelo CA6.

1. Criar `spec/2026-12-14_fluxo_multiprojeto` a partir de `planning` e integrar a revisão `b939a2d` da associação Drive para preservar autenticação, exportação, associação de CSV e CA8. As validações anteriores servem de referência e os testes serão direcionados aos contratos afetados.
2. Generalizar o acesso às abas por `conexao_sheets.py` e centralizar cadastro, leitura e validação dos relacionamentos em `repositorio_sheets.py`. No modo local, reutilizar `AbaCSV` com um arquivo e cabeçalho por entidade, preservando o caminho configurado de conteúdos. Atualizar a escrita posicional para incluir J sem sobrescrever a referência original. Incluir o vínculo da planilha na comparação de edição e revalidar o registro e o contexto imediatamente antes de gravar.
3. Manter os seletores em estado de sessão por conta e IDs. Revalidar o contexto contra o catálogo persistido e descartar instantâneos, prévias e resultados vinculados ao contexto antigo. Usar cadastro de Indicadores como entrada do novo relacionamento. Reutilizar leitura e prévia CSV, seleção dos arquivos acessíveis com `drive.file`, login, reautenticação e avisos sanitizados. Aplicar os mesmos fluxos locais na demo.
4. Restringir consulta, edição, revisão e exportação por ambos os IDs. Reusar a validação e o mapeamento JSON, confrontar o projeto do arquivo com o projeto ativo e gravar o lote na planilha selecionada. A prévia identifica o destino. Revalidar duplicidades no momento da confirmação e informar resultados por registro quando houver gravação parcial. Para novos conteúdos, derivar a referência exportada da fonte cadastrada. Preservar literalmente `csv_associado` historicamente gravado. Exportar por uma lista explícita de nove colunas e reutilizar os mesmos bytes no download e no envio.
5. Validar em cópia isolada e depois na HML autorizada. Usar uma janela de escrita exclusiva para migração e virada. A comparação otimista atual reduz conflitos, mas o Sheets não garante atomicidade entre verificação e gravação. Para o beta, operar com um editor por vez até validar a estratégia de concorrência em cenários simultâneos. Atualizar documentação funcional e revisar acesso, permissões e privacidade antes do PR.

## Migração e retorno

1. Gerar inventário e cópia de segurança da aba original, com valores, cabeçalho, chave composta e contagens por projeto e status. Revisar IDs vazios, chaves duplicadas, referências vazias e listas legadas. Usar a chave composta no mapa de migração, com aprovação humana para exceções.
2. Propor um projeto para cada ID histórico. No mesmo projeto, reutilizar a entidade de indicadores para referências únicas que apontem à mesma fonte. Referências iguais em projetos diferentes ficam em entidades próprias. Mapear vazio, lista múltipla e referências indisponíveis com decisão registrada por conteúdo ou grupo. Preservar o valor literal em A:I, inclusive delimitadores e links por ID. Manter casos sem destino inequívoco na lista de exceções e bloquear a virada enquanto houver vínculos obrigatórios sem destino aprovado.
3. Executar em cópia com modo de conferência sem gravação e mapa determinístico de IDs. Reexecução deve reconhecer registros já mapeados. Verificar 100% das chaves, valores A:I, vínculos, contagens e exportações equivalentes por contexto. Testar interrupção e retomada. Arquivar cópia e relatório em ambiente autorizado.
4. Com escrita suspensa, repetir a conferência a partir da cópia final, ativar o novo app na HML e validar leitura, gravação e exportação. Para retorno, suspender escritas, guardar a versão nova, reconciliar por chave quaisquer alterações posteriores à virada e restaurar o par revisão/armazenamento anterior. Ensaiar o procedimento em cópia antes de autorizar qualquer promoção.

## Reaproveitamento da Entrega 2

- CA1–CA3 da associação Drive têm evidências aprovadas. Reusar cliente e cenários e repetir somente o que o novo contexto ou a migração afetar.
- CA4 e CA5 têm evidência parcial em HML. Reusar testes e arquivos já conferidos. Completar a preservação do vínculo após perda de permissão e o download após falha de autorização. O novo aceite cobre ainda isolamento da exportação por contexto.
- CA8 já tem filtro e testes direcionados. Reusar a apresentação e a cobertura de fontes compartilhadas, substituindo a descoberta de projetos pelos cadastros persistidos. A ausência do seletor na HML ainda requer confirmação da revisão executada.
- A segunda conta editou conteúdo, mas o compartilhamento não liberou a prévia. No piloto, consultar o arquivo original no Drive e preservar a referência. Retomar CA7 após o beta. O CA6 mantém seu plano de Picker com `drive.file`. Decisão de 17/12/2026. Google Picker (CA6) adiado para depois do beta. Usuários autorizados podem consultar e editar todos os projetos, respeitando as permissões individuais do Drive. A migração, o cadastro de projetos e o fluxo com fontes já acessíveis podem avançar em paralelo.

## Importação em lote em 16/12/2026

Reutilizar o esquema e as funções de importador_json, o catálogo e a gravação individual pelo repositório. Compartilhar a tela nos dois apps. Validar projeto, planilha quando declarada e CSV. Separar duplicidades internas e persistidas. Vincular a confirmação ao destino, conteúdo, seleção e status. Reler a base antes de gravar e recalcular a prévia após interrupção. Validar em CSV temporário e publicar apenas o incremento sobre d9e16ba.

## Usabilidade do beta de 17/12/2026

Reutilizar contexto_projeto e os módulos de tela, mantendo contratos de dados e autenticação. Compartilhar rótulos e montagem da exportação entre app e demo. Associar confirmação ao CSV e ao destino. Usar controles nativos e mensagens em português, sem manipular o DOM. Testar caminhos alterados em AppTest com CSV temporário e Drive simulado. Publicar a branch de trabalho em origin e somente arquivos de execução na HML a partir de 42ab54b. Reverter o incremento da HML se necessário.

## Autorização aprovada em 17/12/2026

Aplicar a emenda 4.3 em app.py antes do acesso a dados. Validar a lista completa em cada execução, sem cache ou divulgação da configuração. Usar Secrets simulados nos testes. Preservar login, Drive e demo sem login. Publicar somente após confirmação da lista completa na HML, mantendo a chave anterior até validar os acessos. Em bloqueio, corrigir a lista ou reverter o incremento da HML para 78713a4 com a configuração anterior.
