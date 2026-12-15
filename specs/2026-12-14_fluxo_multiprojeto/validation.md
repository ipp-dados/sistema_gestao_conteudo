# Validação do fluxo editorial multiprojeto

**Situação:** primeiro incremento validado localmente. Migração de uma base existente, homologação e piloto pendentes.

| Critério | Cenário e evidência a registrar | Estado |
|---|---|---|
| MP1 | Dois projetos fictícios criados pela interface da demo e recuperados no CSV temporário. Regressão de bloqueio de conta não autorizada passou. | Parcial. Falta o percurso com login Google e persistência em HML. |
| MP2 | Repositório com dois projetos e três planilhas. AppTest confirmou Indicadores antes de Conteúdos, cadastro associado e limpeza da planilha na troca de projeto. | Evidência local. Falta HML. |
| MP3 | Repositório recusou duplicata no mesmo projeto e planilha de outro projeto, detectou edição concorrente e preservou a referência. AppTest confirmou cadastro contextual e bloqueio sem planilha. | Parcial. Falta testar submissão antiga e revisão em HML. |
| MP4 | AppTest com JSON fictício confirmou recusa de outro projeto, prévia sem gravação, confirmação explícita e vínculo à planilha ativa. O conteúdo apareceu em Revisões apenas no contexto correto e entrou na exportação após aprovação. | Parcial. Faltam falha parcial, retomada e HML. |
| MP5 | AppTest do app principal exportou apenas o aprovado da planilha selecionada entre aprovados e rascunhos de duas planilhas. Conferiu nove colunas e envio simulado com os mesmos bytes após clique. | Evidência local. Falta HML no esquema migrado. |
| MP6 | Ensaio local em CSV temporário com quatro conteúdos fictícios. Um mapa incompleto bloqueou a escrita de referências vazia e múltipla. Com destinos explícitos, a coluna J recebeu os vínculos e A:I preservou todos os valores, incluindo as duas referências Drive. A reaplicação manteve os mesmos bytes e o retorno restaurou a cópia original. | Parcial. Falta ensaiar no Sheets e reconciliar alterações posteriores à virada. |
| MP7 | Sessão beta com Léo. Conferir ausência dos cadastros do piloto no início. Observar criação do projeto, cadastro das planilhas, entrada manual e JSON, revisão e exportação. Registrar bloqueios e resultado. | Pendente |

Registrar data, revisão, ambiente, origem e resultado. Usar CSV temporário ou planilha isolada em ensaios de escrita. Manter credenciais e dados pessoais fora do registro.

## Primeiro incremento em 14/12/2026

Na revisão deste registro, a suíte de 30 testes passou em 11,735 s no Conda `gestao_conteudo` (Python 3.11.15 e Streamlit 1.66.0). Depois de ampliar o teste de exportação para exercitar o envio no app principal com Drive simulado, os quatro testes direcionados passaram em 2,895 s. Os cenários novos usaram CSV temporário e Secrets simulados. O Google Sheets real, o Drive real e a produção ficaram fora desta rodada.

## Ensaio local de migração e fluxo editorial

Em 14/12/2026, na revisão que acompanha este registro, **32 testes passaram** em 14,423 s no Conda `gestao_conteudo` (Python 3.11.15 e Streamlit 1.66.0). Após ampliar o percurso para incluir aprovação e exportação do conteúdo importado, os seis testes de multiprojeto passaram em 4,725 s. A migração foi ensaiada por aplicação controlada de um mapa apenas no CSV temporário do teste.

## Roteiro de homologação

1. Usar uma implantação HML autorizada apontando para uma planilha isolada. Preparar abas e cabeçalhos conforme [SETUP_LOCAL.md](../../SETUP_LOCAL.md) e habilitar o modo multiprojeto somente nesse ambiente. Registrar a revisão em execução.
2. Em cópia fictícia, inventariar A:I e aprovar o mapa por chave composta. Acrescentar J, registrar os vínculos e comparar contagens e valores antes e depois. Ensaiar a restauração da cópia e reconciliar por chave qualquer escrita posterior à virada.
3. Com login Google, criar dois projetos fictícios e cadastrar duas planilhas no primeiro e uma no segundo. Cadastrar um conteúdo manualmente, importar outro com confirmação, revisar, aprovar e exportar somente o contexto ativo. Comparar download e envio e verificar que trocas de contexto limpam edição e importação anteriores.
4. Reservar o projeto Fundação João Pinheiro — Déficit Habitacional para criação pelo Léo durante o beta. A política definitiva de acesso entre projetos continua pendente antes da liberação.

## Validação visual de 14/12/2026

Conforme relato da equipe, Léo visualizou a demonstração local da nova interface multiprojeto no IPP, com dados fictícios isolados, e manifestou satisfação com a reorganização apresentada. O resultado é um retorno visual positivo sobre a interface. A homologação técnica em HML e o piloto completo de MP7 continuam pendentes.

## Preparação da HML em 15/12/2026

MP1–MP5 aguardam uma rodada integrada. A API Sheets confirmou os três cabeçalhos na base nova e vazia. A responsável confirmou o compartilhamento como Editor com a conta de serviço da HML. O Git confirmou a publicação de `c377033` em `upstream/deploy/hml-google-drive`, com o incremento de `f8cbcd0` sobre `4dd2038`.

Na mesma sessão de homologação, seguir o item 3 do roteiro com dados fictícios, recarregar os projetos, verificar formulário obsoleto e retomar um lote interrompido sem duplicatas. Registrar o resultado antes do piloto. MP6 permanece separado para a migração de uma base existente. MP7 começa sem o projeto piloto.

MP1 e MP2, ajuste visual desta revisão sobre `f8cbcd0`. Em 15/12, no Conda `gestao_conteudo`, o AppTest `test_identidade_e_navegacao_multiprojeto` passou em 1,691 s com CSV temporário. Conferiu título, IPP, nome ativo na troca de dois projetos, ordem dos controles e fluxo no app e na demo. Conferir a implantação na rodada integrada.

## Encerramento de 15/12/2026 no IPP

Segundo a responsável, a limpeza dos dados de navegação do Streamlit recuperou o acesso administrativo ao Streamlit Cloud. Na HML, os Secrets foram configurados para apontar `[sheets].spreadsheet_id` para a nova base isolada e habilitar `[multiprojeto].habilitado`. A responsável confirmou a conexão com a planilha. O procedimento de recuperação consta na [skill do projeto](../../.agents/skills/gestao-conteudo-ipp/SKILL.md).

O Git confirmou a publicação da identidade institucional do IPP na branch de trabalho (`8d974b2`) e na HML (`4700a99`). O SHA em execução no Streamlit permanece sem comprovação por logs. A HML fica disponível para a rodada integrada de MP1–MP5. O projeto piloto permanece reservado para criação por Léo. Produção preservada.

## Evidência anterior reutilizável

Na revisão `b939a2d` da associação Drive, o SDD registra 25 testes aprovados na correção de autorização, HML parcial em CA4 e CA5 e testes locais do CA8. A exportação em HML confirmou cópias idênticas, nove colunas, filtragem dos aprovados e preservação das referências legada e Drive. Esses resultados são a base de regressão.
