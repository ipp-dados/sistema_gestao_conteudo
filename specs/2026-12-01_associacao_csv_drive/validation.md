# Validação da associação de CSVs do Drive

**Situação em 14/12/2026.** CA1–CA3 aprovados. CA4 e CA5 aprovados localmente e parcialmente homologados. CA6 e CA7 pendentes. CA8 implementado e validado localmente, com homologação pendente.

## Testes automatizados

Em 01/12/2026, a suíte completa de `unittest` executou **25 testes com sucesso**, incluindo 14 novos e 11 de regressão, em Python 3.12.10 e Streamlit 1.67.0. Foram usados `AppTest`, API simulada e persistência em CSV temporário. A leitura dos arquivos de Secrets foi desabilitada. A execução com avisos habilitados indicou uso existente de `use_container_width` e avisos de `ScriptRunContext` no modo de teste.

- **IPP, 07/12/2026 (resultado reportado)** — 25 testes aprovados em 9,893 segundos no ambiente Conda `gestao_conteudo`, com Python 3.11.15 e Streamlit 1.66.0. Leitura de Secrets bloqueada. O registro local identifica a execução via `conda run` na revisão `a6b9d76`, a recorrência dos avisos de `use_container_width` e `ScriptRunContext`, a importação bem-sucedida das dez dependências declaradas e o resultado de `pip check` sem conflitos.
- **Computador pessoal, 08/12/2026 (execução verificada nesta sessão)** — No commit `a6b9d76`, 25 testes aprovados em 10,588 segundos no ambiente `.venv`, com Python 3.12.10 e Streamlit 1.67.0. `pip check` sem conflitos. Leitura de Secrets bloqueada, APIs simuladas e CSV temporário.

## Estado dos critérios em 14/12/2026

Conforme o relato da sessão no IPP, a autenticação Google e a conexão com Google Sheets funcionaram. A conta de serviço começou com permissão de Leitor. Após receber permissão de gravação, foi cadastrado o conteúdo fictício 104, do projeto 1, com status Rascunho. O SHA executado e o runtime da sessão de 07/12 ainda precisam ser confirmados. O inventário abaixo se refere à inicialização de 09/12 UTC.

| Critério | Evidência automatizada ou teste previsto | Evidência reportada e pendências em HML | Estado |
|---|---|---|---|
| CA1 | Duas páginas simuladas retornaram dois CSVs homônimos com IDs distintos e excluíram a lixeira e um arquivo de imagem. Uma resposta vazia retornou zero opções. Sem token, a interface manteve a opção local e não chamou a listagem. | A lista apresentou dois CSVs anteriormente exportados. | Local e HML manual aprovados |
| CA2 | Prévia de cadastro e edição sem gravação, persistência de `drive:<id>` ao salvar e leitura pelo mesmo ID com metadados de arquivo renomeado. Sair da edição sem salvar preservou o vínculo anterior. | Em 07/12, seleção, leitura e prévia no cadastro, persistência de `drive:<id>` em `csv_associado`, recuperação automática do vínculo na edição e leitura após renomear o arquivo. Em 08/12, confirmação do nome original, da troca de vínculo na edição e das referências persistidas após a troca e a restauração da associação original. | Local e HML manual aprovados |
| CA3 | Consulta sob demanda e seleção em Indicadores acionaram a leitura pelo ID sem gravação. Indicadores também manteve a leitura local. | Pesquisa pelo ID 104 aprovada. Os dois botões de visualização e prévia funcionaram e o CSV foi lido em Indicadores. | Local e HML manual aprovados |
| CA4 | Token ausente, 401/403/404 e timeout tiveram mensagens sem o detalhe simulado. Arquivo inválido ou acima de 5 MiB foi rejeitado. A aplicação preservou vínculo indisponível e recusou substituição cujo arquivo falhou. | Após mover o arquivo para a lixeira, a interface mostrou “O arquivo não é um CSV disponível no Drive.” Após restaurá-lo, a leitura voltou a exibir os dois registros esperados. Falta testar a perda de acesso por permissão e confirmar que salvar outro campo preserva o vínculo indisponível. | Local aprovado. HML parcial |
| CA5 | CSV local conservou as nove colunas e detectou conflito no vínculo. Importação e edição preservaram valores legados. A exportação preservou a referência sem ler anexos e manteve o download após falha de autorização. | Download, envio e preservação das referências comprovados nos [ensaios de 14/12](#ca5-em-14122026). Falta confirmar o download após falha de autorização. | Local aprovado. HML parcial |
| CA6 | Simular seleção, cancelamento e retorno de ID inválido ou sem acesso pelo componente. | Selecionar no Picker um CSV ausente na listagem inicial e conferir a prévia. | Pendente |
| CA7 | Simular respostas de duas sessões para o mesmo ID e ausência de cache entre contas. | Comprovar acesso negado, compartilhamento e leitura pela segunda conta, registrando se o Picker foi necessário. | Pendente |
| CA8 | AppTest aprovado com dois projetos que compartilham um CSV, referências exclusivas e um terceiro projeto com vínculo indisponível. | Filtrar os projetos em Indicadores e conferir que cada lista apresenta as associações acessíveis do projeto. | Local aprovado. HML pendente |

Registrar revisão testada, cenário e resultado para cada critério, sem incluir credenciais ou dados pessoais. Manter as evidências e pendências da exportação no [documento anterior](../2026-11-25_google-drive/validation.md).

## Ocorrências da homologação presencial

- Erro temporário 1ST do Streamlit.
- Falha de carregamento do módulo JavaScript DataFrame no navegador normal, sem recorrência após a limpeza dos dados do site.
- Acionamento equivocado do botão de prévia de outro formulário, esclarecido durante os testes.

Nenhum defeito no código Python foi comprovado nessas ocorrências.

## Homologação de 08/12/2026

Houve indisponibilidade temporária do Google Drive. O acesso foi restabelecido após o alinhamento da conta Google utilizada, sem alteração de código ou permissões.

O conteúdo 104 foi recuperado corretamente. O nome original do CSV foi confirmado, sem extensão duplicada, e a visualização do arquivo associado exibiu dois registros.

- A troca do CSV associado foi salva com sucesso. A coluna `csv_associado` no Google Sheets registrou `drive:1LIxWVimEs1PpgKKp_LfcaCoJO4-R-idd`.
- A associação original foi restaurada. A mesma coluna voltou a registrar `drive:1Lso0l-zpt5NIDp1K91Zre8GzHBIPe-xV`.

**CA2 aprovado na homologação manual.**

## Consolidação de 09/12/2026

O registro desta data reúne as evidências anteriores do ambiente Conda no IPP, da homologação no navegador e da inicialização da HML descrita abaixo. As pendências atuais constam em [tasks.md](tasks.md).

## Retomada de 14/12/2026

### Correção da recuperação de autorização do Drive

O login do Streamlit pode continuar válido enquanto a credencial de acesso ao Drive expira ou é revogada. O cliente Drive recebia apenas o token de acesso. Em Conda, com transporte simulado, um HTTP 401 levou o cliente a tentar renová-lo e gerar `RefreshError` antes de chegar ao tratamento de `HttpError`. Um HTTP 503 também reproduziu o aviso genérico. A causa da ocorrência real na HML permanece indeterminada. [Sessão do Streamlit](https://docs.streamlit.io/develop/concepts/connections/authentication) · [Erros da API Drive](https://developers.google.com/workspace/drive/api/guides/handle-errors)

A correção classifica `RefreshError` e HTTP 401 como falhas de autorização em listagem, leitura e envio. Distingue autorização, permissão, limites e indisponibilidade. Os logs registram operação, categoria, classe da exceção e status HTTP, quando disponível. O botão de reautenticação encerra a sessão atual. O download continua disponível durante a falha e um novo envio exige clique explícito. Escopos OAuth e arquitetura de autenticação foram preservados.

Na revisão deste registro, os 25 testes passaram em 9,628 s no Conda `gestao_conteudo` (Python 3.11.15 e Streamlit 1.66.0), com APIs simuladas e Secrets bloqueados. A validação cobre `RefreshError` e HTTP 401 nas três operações, o botão de reautenticação, os limites HTTP 403 e 429, a preservação do download e a sanitização de mensagens e logs. A validação autenticada na HML permanece pendente.

### Acesso temporário e revisão implantada

O patch `5630c9d5c517d015e6fe06ab26f0715c89f88b0d` permite uma segunda conta apenas quando `[hml].email_temporario` está definido nos Secrets. O teste direcionado confirmou o comportamento original sem a configuração, a exigência de login Google e a ausência da exceção no bypass local. A ativação aguarda acesso administrativo aos Secrets da HML. Login real da conta temporária e colaboração no Drive continuam pendentes.

Após CA4 e CA7, remover `email_temporario` dos Secrets da HML, reverter `5630c9d` em `deploy/hml-google-drive` e verificar que a conta temporária voltou a ser bloqueada. A correção de autorização permanece na branch.

| Revisão | Destino e evidência |
|---|---|
| `cf10431cb12626d6d31a35e8df29c148669a5e8e` | Correção e testes na branch de trabalho em `origin`. |
| `ba3335b9e75c179b27dab970fc5e90f0980392d0` | Correção publicada sobre `5630c9d` em `waleskamarques-eng/sistema_gestao_conteudo:deploy/hml-google-drive`, com entrada `app.py`. |
| `b644c56` e `681a1c7` | Registros de homologação e da referência legada publicados na branch de trabalho em `origin`. |
| `fbbe22a` e `4dd2038ac6bb67c3af7c8190a22b464fabcad6ad` | CA8 na branch de trabalho e na branch de implantação, respectivamente. Ponta remota da HML confirmada em `4dd2038`, sobre a correção do Drive e o patch temporário. SHA do runtime ainda sem evidência. |

### CA5 em 14/12/2026

**Resultado reportado na HML.** O CSV baixado pelo app e a cópia do Drive eram idênticos byte a byte. Ambos tinham 530 bytes e SHA-256 `f66ca84ff912958a9f89b16176ff8f13522f026c36626e91e92caa7382188e13`. As nove colunas foram preservadas. O CSV incluiu os aprovados 101, 102 e 104, preservou a referência `drive:<id>` do 104 e excluiu o 103. O arquivo foi criado em Meu Drive às 11h07 e aberto pelo link retornado.

**Referência legada confirmada na HML em 14/12 (resultado reportado).** O download `conteudos_aprovados (6).csv` continha três registros aprovados e nove colunas. Em `csv_associado`, preservou `ca5_teste.csv` no 101, o valor vazio no 102 e `drive:1Lso0l-zpt5NIDp1K91Zre8GzHBIPe-xV` no 104.

**Download após falha de autorização.** Aprovado nos testes automatizados com HTTP 401 e `RefreshError`. A confirmação manual na mesma sessão da HML, antes de reautenticar, permanece pendente.

### Entrega 2 em 14/12/2026

- **CA8.** Na revisão deste registro, dois testes de Indicadores passaram no Conda `gestao_conteudo` em 1,971 s, com APIs simuladas e leitura de Secrets bloqueada. O filtro opcional usa os registros já carregados, inclui um arquivo em cada projeto ao qual está associado e só oferece arquivos disponíveis à sessão. Um AppTest isolado também confirmou o filtro de CSVs locais na demo.
- **CA4 e CA7.** A ativação pelo administrador continua sendo a menor mudança, usando a configuração já publicada. Com a segunda conta autorizada, abrir um registro fictício vinculado, observar a negativa e salvar outro campo para verificar a preservação da referência. O proprietário então compartilha o arquivo no Drive e a segunda conta repete a leitura. Registrar se o compartilhamento bastou ou se falta autorização por arquivo. Cenários reais ainda pendentes.
- **Acesso a Secrets pelo GitHub.** O Community Cloud herda a permissão de escrita no repositório que hospeda o app. Vincular ao Streamlit a conta GitHub que tem escrita em `waleskamarques-eng/sistema_gestao_conteudo`, selecionar o workspace `waleskamarques-eng` e abrir **My apps → ⋮ → Settings → Secrets** no app da branch `deploy/hml-google-drive`. Se faltar escrita, o proprietário pode concedê-la nesse repositório ou aplicar a configuração temporária diretamente. Uma permissão recém-concedida pode levar até 15 minutos para propagar. A permissão da conta vinculada ao Streamlit ainda precisa ser conferida. [Permissões do workspace](https://docs.streamlit.io/deploy/streamlit-community-cloud/get-started/explore-your-workspace) · [Configurações do app](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app/app-settings)
- **CA6.** O Picker continua previsto para CSVs fora da lista, mantendo `drive.file`. Um ID colado ou o compartilhamento no Drive pode servir para arquivos já autorizados ao app. O Picker cobre a seleção de novos arquivos, com custo de manutenção do componente web, token no navegador, chave restrita à origem e validação no servidor. A API Drive no plano Standard dispensa cobrança dentro das cotas. A configuração e o fluxo do token ainda precisam da revisão prevista no plano. Qualquer redução do CA6 exige aprovação no SDD. [Escopos](https://developers.google.com/workspace/drive/api/guides/api-specific-auth) · [Picker web](https://developers.google.com/workspace/drive/picker/guides/web-picker) · [Cotas do Drive](https://developers.google.com/workspace/drive/api/guides/quotas)

## Inicialização da HML em 09/12/2026 UTC

Os logs administrativos do Streamlit Community Cloud, consultados pela equipe, registram a inicialização de 09/12/2026 às 00h00 UTC (08/12/2026 às 21h00 em Brasília). O repositório é `sistema_gestao_conteudo`, a branch é `deploy/hml-google-drive` e o módulo principal é `app.py`. Os logs registram clonagem e sincronização com o GitHub, instalação via uv a partir de `requirements.txt` e inicialização bem-sucedida do servidor.

A consulta anterior ao GitHub confirmou a ponta da branch de implantação em `a6b9d761ef3013f674ca3c5012473f5e7ea6c440`. Os logs não exibem o SHA efetivamente executado. As versões abaixo correspondem a essa inicialização. O runtime da sessão presencial de 07/12 continua sem confirmação.

| Ambiente | Python | Streamlit | Evidência |
|---|---|---|---|
| IPP, 07/12 | 3.11.15 | 1.66.0 | Conda `gestao_conteudo`. 25 testes aprovados, conforme relato. |
| Computador pessoal, 08/12 | 3.12.10 | 1.67.0 | `.venv`. 25 testes aprovados e `pip check` sem conflitos, conforme execução anterior. |
| HML, inicialização de 09/12 UTC | 3.12.16 | 1.68.0 | Community Cloud. Servidor inicializado após instalação via uv. |

### Dependências identificadas

O inventário pessoal abaixo foi consultado nos metadados do `.venv` durante esta investigação. Para o IPP, a evidência disponível identifica Python e Streamlit. A lista da HML contém as versões identificadas nos logs.

| Dependência direta | Computador pessoal | HML |
|---|---|---|
| streamlit | 1.67.0 | 1.68.0 |
| pandas | 3.1.1 | 3.1.2 |
| gspread | 6.2.1 | 6.2.1 |
| google-auth | 2.63.1 | 2.63.4 |
| google-auth-oauthlib | 1.5.0 | 1.5.0 |
| google-auth-httplib2 | 0.4.4 | 0.4.4 |
| requests | 2.34.2 | 2.34.2 |
| authlib | 1.9.10 | 1.9.11 |
| httpx | 0.29.0 | 0.29.0 |
| google-api-python-client | 2.202.0 | 2.204.0 |

Na HML também foram identificados `numpy==2.5.5`, `protobuf==7.36.2`, `altair==6.4.0`, `certifi==2026.11.20`, `pip==26.3` e `rich==15.0.0`. No `.venv`, NumPy, protobuf e certifi coincidem com essas versões. Altair está em 6.3.0, pip em 25.0.1 e Rich não apareceu entre as distribuições consultadas.

### PyArrow e a ocorrência do DataFrame

O Community Cloud sinalizou risco de segfault em `pyarrow==26.0.1`, referenciou `apache/arrow#50471` e substituiu automaticamente a versão por `pyarrow==24.0.0`. O `.venv` apresentou PyArrow 26.0.1. O ajuste do provedor demonstra que o ambiente efetivo pode divergir tanto entre instalações com o mesmo manifesto quanto da resolução inicial.

O relatório original do Apache Arrow descreve uma falha nativa com PyArrow 25.0.0 na inicialização do alocador em condições específicas de execução com threads. Isso fornece uma hipótese de falha no servidor a investigar caso haja interrupção do processo durante a renderização de tabelas. A ocorrência de 07/12 foi registrada como falha de carregamento do módulo JavaScript DataFrame e não voltou após a limpeza dos dados do site. Sem a versão de PyArrow usada em 07/12, os registros do navegador e logs do servidor no mesmo horário, a relação permanece indeterminada. Em caso de recorrência, correlacionar a requisição do módulo e o horário com erros de rede no navegador e sinais de queda ou reinicialização do servidor. [Apache Arrow #50471](https://github.com/apache/arrow/issues/50471)
