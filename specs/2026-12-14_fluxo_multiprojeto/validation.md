# Validação do fluxo editorial multiprojeto

**Situação em 17/12/2026.** Beta liberado para piloto na HML com limitação de CA7. Ver [parecer final](#parecer-final-do-beta) e [notas de lançamento](notas-beta.md).

| Critério | Cenário e evidência a registrar | Estado |
|---|---|---|
| MP1 | Dois projetos fictícios criados pela interface da demo e recuperados no CSV temporário. Regressão de bloqueio de conta não autorizada passou. | Parcial. Falta o percurso com login Google e persistência em HML. |
| MP2 | Repositório com dois projetos e três planilhas. AppTest confirmou Indicadores antes de Conteúdos, cadastro associado e limpeza da planilha na troca de projeto. | Evidência local. Falta HML. |
| MP3 | Repositório recusou duplicata no mesmo projeto e planilha de outro projeto, detectou edição concorrente e preservou a referência. AppTest confirmou cadastro contextual e bloqueio sem planilha. | Parcial. Falta testar submissão antiga e revisão em HML. |
| MP4 | AppTest com JSON fictício confirmou recusa de outro projeto, prévia sem gravação, confirmação explícita e vínculo à planilha ativa. O conteúdo apareceu em Revisões apenas no contexto correto e entrou na exportação após aprovação. | Parcial. Falha parcial e retomada aprovadas localmente em 16/12. Falta HML. |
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
4. Reservar o projeto Fundação João Pinheiro — Déficit Habitacional para criação pelo Léo durante o beta. Política aprovada em 17/12.

## Validação visual de 14/12/2026

Conforme relato da equipe, Léo visualizou a demonstração local da nova interface multiprojeto no IPP, com dados fictícios isolados, e manifestou satisfação com a reorganização apresentada. O resultado é um retorno visual positivo sobre a interface. A homologação técnica em HML e o piloto completo de MP7 continuam pendentes.

## Preparação da HML em 15/12/2026

MP1–MP5 aguardam uma rodada integrada. A API Sheets confirmou os três cabeçalhos na base nova e vazia. A responsável confirmou o compartilhamento como Editor com a conta de serviço da HML. O Git confirmou a publicação de `c377033` em `upstream/deploy/hml-google-drive`, com o incremento de `f8cbcd0` sobre `4dd2038`.

Na mesma sessão de homologação, seguir o item 3 do roteiro com dados fictícios, recarregar os projetos, verificar formulário obsoleto e retomar um lote interrompido sem duplicatas. Registrar o resultado antes do piloto. MP6 permanece separado para a migração de uma base existente. MP7 começa sem o projeto piloto.

MP1 e MP2, ajuste visual desta revisão sobre `f8cbcd0`. Em 15/12, no Conda `gestao_conteudo`, o AppTest `test_identidade_e_navegacao_multiprojeto` passou em 1,691 s com CSV temporário. Conferiu título, IPP, nome ativo na troca de dois projetos, ordem dos controles e fluxo no app e na demo. Conferir a implantação na rodada integrada.

## Encerramento de 15/12/2026 no IPP

Segundo a responsável, a limpeza dos dados de navegação do Streamlit recuperou o acesso administrativo ao Streamlit Cloud. Na HML, os Secrets foram configurados para apontar `[sheets].spreadsheet_id` para a nova base isolada e habilitar `[multiprojeto].habilitado`. A responsável confirmou a conexão com a planilha. O procedimento de recuperação consta na [skill do projeto](../../.agents/skills/gestao-conteudo-ipp/SKILL.md).

O Git confirmou a publicação da identidade institucional do IPP na branch de trabalho (`8d974b2`) e na HML (`4700a99`). O SHA em execução no Streamlit permanece sem comprovação por logs. A HML fica disponível para a rodada integrada de MP1–MP5. O projeto piloto permanece reservado para criação por Léo. Produção preservada.

## Retomada de 16/12/2026

Git local confirmou `7c2472c` na branch de trabalho e `4700a99` em `upstream/deploy/hml-google-drive`. A diferença em app.py é a exceção de acesso temporário da HML. O SHA em execução continua desconhecido. Sem sessão Google interativa nesta rodada, MP1–MP5 permanecem parciais.

MP4 aprovado localmente no AppTest com app.py de `4700a99`, login e upload simulados, CSV temporário e Conda gestao_conteudo (Python 3.11.15). Trocar de A para B desmarcou a confirmação sem gravar. De volta a A, a falha simulada antes da segunda gravação informou uma gravação confirmada. A nova confirmação do mesmo lote resultou em três IDs distintos, todos em A.

Para a base nova, executar o item 3 do roteiro e registrar o resultado por contexto. Incluir perda de acesso à fonte sem perda do vínculo, download após falha de autorização e reentrada, compartilhamento entre contas e filtro pelo catálogo persistido (CA4, CA5, CA7 e CA8). A política entre projetos e o escopo do Picker exigem decisão da equipe. MP6 continua obrigatório antes da migração de base existente. MP7 ocorre com Léo durante o piloto.

MP3 e CA4, AppTest local de 16/12 no mesmo Conda com app.py de `4700a99`, CSV temporário, login e Drive simulados. Ao submeter a edição de A e selecionar B na mesma execução, os dois registros permaneceram intactos e o formulário exibiu B. Com a fonte de B ausente da lista e leitura recusada, a prévia exibiu aviso. Salvar o novo título preservou a referência Drive de B e o registro A.

## Parecer de 16/12/2026

**Liberação pendente.** Os ensaios locais adicionais passaram. Faltam evidências na sessão Google da HML e decisões da equipe.

1. Registrar data, conta por papel e revisão se comprovada. Conferir identidade do IPP, criar dois projetos fictícios, recarregar e cadastrar duas planilhas em A e uma em B. Conferir o filtro por projeto e a limpeza da seleção.
2. Em dois contextos, cadastrar, editar e revisar. Trocar de contexto com edição e confirmação JSON abertas e conferir ausência de escrita indevida. Importar por prévia e confirmação. Em ambiente isolado, registrar a contagem após interrupção e conferir uma ocorrência por chave após retomada.
3. Com duas contas autorizadas, conferir leitura antes e depois de compartilhar e autorizar o CSV. Sem acesso, editar o título e conferir o vínculo. Exportar apenas aprovados do contexto e comparar download e envio. Em falha de autorização, conferir download e reentrada.
4. Registrar a política aprovada entre projetos. CA6 continua no escopo até aprovação explícita de adiamento. Manter um editor por vez no piloto.

## Revisão editorial de 16/12/2026

MP3 e regressão de MP5. Três testes direcionados passaram no Conda `gestao_conteudo`, Python 3.11.15, com AppTest e CSV temporário. Na árvore de trabalho sobre `7c2472c`, a demo confirmou pesquisa, seleção, totais, prévia local simulada sem escrita, edição dos três campos, notas de sessão isoladas, preservação de fonte e vínculo, três transições e exportação com nove colunas. Na cópia da HML sobre `4700a99`, o app com login e Drive simulados consultou a referência correta, recusou aprovação concorrente e descartou o envio antigo ao trocar de planilha. A regressão de importação, revisão e exportação contextual passou na demo.

Git confirmou `6217813` em `upstream/deploy/hml-google-drive`. O incremento mantém a autorização própria da HML. A revisão do processo Streamlit ainda não foi comprovada. Na rodada manual, abrir Revisões com itens fictícios em revisão, consultar o CSV real, salvar e recarregar, aprovar um item e devolver outro. Conferir totais e exportação no contexto ativo. Observações não persistem após o fim da sessão.

## Incidente do Drive após a publicação de 16/12

CA4, CA5 e MP5. A responsável relatou login ativo e falha de acesso ao Drive após a publicação. O diff de `4700a99` a `6217813` preservou autenticação, cliente Drive, Indicadores e dependências. A última versão documentada do Streamlit na HML é 1.68.0 em 09/12. Sem logs do incidente, atualização de versão, reinicialização e motivo da rejeição do acesso seguem sem confirmação.

AppTest no Conda gestao_conteudo, com conta, catálogo e Drive simulados, planilha Drive ativa e sem CSV local. Nas duas revisões, injetar ReautenticacaoDrive em Indicadores produziu uma listagem e uma leitura, dois avisos de reautenticação e um falso aviso de ausência de CSV. A listagem converte erro em dicionário vazio e a prévia tenta ler mesmo após falha de autorização. Esse ensaio identifica o defeito de apresentação, sem determinar a origem da falha real.

### Complemento de 16/12/2026 — autorização e permissão (MP5 e Indicadores)

Logs reais da HML fornecidos pela responsável, sem SHA do processo. Às 12:18:21 terminou o processamento de dependências e às 12:18:23 iniciou o Uvicorn. A listagem registrou RefreshError sem status HTTP, depois HttpError 403 classificado como permissão e novamente RefreshError antes de 14:02:23. O provedor Google não informou end_session_endpoint às 12:50:48 e 12:54:05. Os eventos não comprovam a causa da perda de autorização nem o resultado de novo login com a mesma conta. Avisos de descontinuação de Authlib/httpx e use_container_width foram registrados separadamente.

Correção autorizada pela responsável em 16/12. Em caso de falha na listagem, verificar um aviso, nenhuma leitura automática e nenhuma indicação de lista vazia. Oferecer reconexão para autorização, orientar a conferir o acesso em caso de permissão e preservar vínculos e download. Manter drive.file e o manifesto atual.

## Evidência anterior reutilizável

Na revisão `b939a2d` da associação Drive, o SDD registra 25 testes aprovados na correção de autorização, HML parcial em CA4 e CA5 e testes locais do CA8. A exportação em HML confirmou cópias idênticas, nove colunas, filtragem dos aprovados e preservação das referências legada e Drive. Esses resultados são a base de regressão.

## Resultado da correção de 16/12/2026

Base HML 6217813, incremento d9e16ba confirmado por git ls-remote em upstream/deploy/hml-google-drive. Foram publicados apenas app.py, app_visual_demo.py e conexao_drive.py. A autorização temporária da HML foi preservada. Não houve mudança em Secrets, escopo, dependências ou produção. Para retorno, reverter apenas o incremento na HML.

Windows, Conda gestao_conteudo, árvore local da spec com a correção, CSV temporário e APIs simuladas. Cinco testes direcionados passaram. O teste falhas_de_api verificou mensagens sanitizadas para listagem e leitura. Após bloqueio da pasta temporária pelo Windows, quatro AppTests passaram fora do isolamento. Em estado_drive_indicadores, RefreshError e 403 geraram uma listagem, zero leituras e um aviso por execução, sem falso vazio e com o vínculo intacto. Apenas a falha de autorização ofereceu reconexão. A listagem vazia bem-sucedida permitiu a prévia do vínculo existente. Em MP5, falhas_preservam_download, sem_token_preserva_download e sair_apos_falha cobriram download, mensagens, saída e novo login sem reenvio automático.

Revisão de segurança local sem armazenamento de novos tokens, exposição de erros brutos ou alteração da lista de acesso. O botão usa st.logout e exige nova entrada. Pendente confirmar o processo no Cloud e o resultado com Google real.

## Importação em lote em 16/12/2026

MP4 e usabilidade. Em 16/12, cinco testes direcionados passaram no Windows com Conda gestao_conteudo, unittest, CSV temporário e AppTest. A aplicação principal usou login simulado. Não houve gravação na base compartilhada.

| Teste | Evidência local |
|---|---|
| test_lote_misto | Modelo com IDs e CSV do destino, um válido, cinco inválidos, três duplicados e rejeição de planilha divergente. |
| test_colagem_selecao_e_retomada | JSON malformado identificado, seleção parcial e confirmação renovada. Falha no segundo registro, retomada somente do pendente e dois IDs distintos com o CSV ativo. Aprovado no arquivo entrou como Rascunho. |
| test_app_lote_concorrente | Seleção em lote e limpeza, mudança de status e cadastro concorrente invalidaram a confirmação anterior. O registro existente foi preservado. |
| test_importacao_json_e_revisao_respeitam_o_contexto | Upload simulado, recusa de projeto divergente, prévia, entrada em revisão, isolamento e exportação após aprovação. O teste passou após direcionar a navegação ao rádio da barra lateral. |
| test_interface_cria_catalogos_e_limpa_planilha_ao_trocar_projeto | Limpeza dos campos de projeto e planilha, seleção automática do novo ID e cadastro contextual. |

O código da exportação permaneceu intacto. Reutilizada a evidência anterior de nove colunas. A gravação continua individual, sem transação atômica no Sheets. A seleção usa a chave do projeto e conteúdo e a confirmação depende do lote, destino, IDs e status. JSON sem ID da planilha permanece compatível. Lista de arquivos vazia herda o CSV ativo.

Git confirmou 42ab54b em upstream/deploy/hml-google-drive, filho de d9e16ba e descendente de 6217813. Seis arquivos de execução publicados, sem mudanças em Secrets, dependências ou produção. Preservados o acesso temporário da HML e os módulos de Revisões e Drive. Para retorno, reverter apenas 42ab54b na HML. Falta comprovar o processo no Cloud, baixar o modelo e validar o fluxo com dados fictícios em HML.

## Usabilidade do beta de 17/12/2026

Em 16/12, árvore da spec sobre 7c2472c com os incrementos locais correspondentes à HML 42ab54b. Windows, Conda gestao_conteudo, unittest e AppTest com CSV temporário, conta e integrações simuladas. Vinte testes distintos aprovados nas execuções direcionadas, sem acesso a dados compartilhados.

| Critério | Evidências |
|---|---|
| MP1 e MP2 | Identidade e navegação nas duas interfaces, cadastro de catálogos, seleção automática e limpeza ao trocar o projeto, homônimos no Drive e tratamento de autorização, permissão e lista vazia. |
| MP3 | Cadastro, consulta e edição com prévia, preservação de vínculo indisponível e lista legada. Busca única abriu diretamente a revisão. Botões individuais, consulta ao CSV, notas temporárias, decisões editoriais e conflito de edição verificados. |
| MP4 | Colagem com retomada, seleção em lote com cadastro concorrente, upload com rejeição de projeto divergente e passagem para Revisões e exportação. |
| MP5 | Seleção parcial e total, ausência de aprovados, seleção vazia e nova confirmação. Ordem dos nove campos e igualdade dos bytes de download e envio, preservação da referência sem ler anexo, link, falhas sanitizadas e novo login. |

Na primeira execução, 14 de 16 passaram. As duas revisões passaram isoladamente. A importação direta de atualizar_conteudo conservava uma função simulada de outro teste. Após resolver a função no módulo do repositório no momento da gravação, as duas passaram em conjunto com outras quatro regressões. Revisão de segurança local confirmou que o envio exige confirmação ligada aos bytes e à planilha, sem mudança de escopo, token, lista de acesso ou permissões.

Limitação de tradução nos controles internos do Streamlit, incluindo upload, mensagens automáticas e barra de ferramentas das tabelas. Usados rótulos e orientações em português, sem manipulação do DOM. AppTest não verifica cortes em tamanhos reais de tela. Falta conferir larguras, idioma nativo e fluxo completo na HML com conta autorizada. MP7 é exclusivo do Léo.

Publicação confirmada por git ls-remote em upstream/deploy/hml-google-drive, 78713a4 filho direto de 42ab54b. Seis arquivos de execução, com regra de acesso própria da HML mantida. O commit da branch spec/2026-12-14_fluxo_multiprojeto que inclui este registro consolida as alterações anteriores de Revisões, Drive e importação, além das telas do beta. O SHA ativo no processo Streamlit continua sem confirmação.

## Liberação do beta em 17/12/2026

As [decisões aprovadas](spec.md#histórico-de-decisões) resolvem as duas questões de escopo de 16/12. Git confirmado em a35f9af na spec e 78713a4 na branch HML. SHA do processo ainda desconhecido.

Reaproveitar CA1–CA3, [exportação e referências de 14/12](../2026-12-01_associacao_csv_drive/validation.md#ca5-em-14122026), conexão à base isolada de 15/12 e testes locais de 16/12, inclusive retomada sem duplicação. Sem nova comparação de bytes ou falha induzida no lote.

Roteiro original da rodada na HML com dados fictícios e um editor por vez. Registrar data, papel da conta, contexto, revisão se comprovada e resultado. Conferir idioma e cortes durante o percurso.

1. [ ] Verificar implantação no Cloud, telas atualizadas e disponibilidade de duas contas Google autorizadas.
2. [ ] Criar projetos A e B, recarregar e cadastrar duas planilhas em A e uma em B. Conferir filtro e limpeza da seleção na troca. Associar um CSV aos dois projetos e conferir o filtro de Indicadores (MP1, MP2, CA8).
3. [ ] Cadastrar conteúdo manual. Trocar de contexto com edição aberta e depois com confirmação JSON aberta, sem gravação indevida. Usar o modelo baixado e confirmar apenas os itens escolhidos no destino correto (MP3, MP4).
4. [ ] Na segunda conta, consultar e editar nos dois projetos. Sem acesso ao CSV, conferir aviso, salvar outro campo e verificar o vínculo intacto no Sheets. Compartilhar o CSV fictício e confirmar leitura. Se faltar autorização por arquivo, manter CA7 pendente (CA4, CA7).
5. [ ] Abrir revisão pela busca, editar e aprovar. Selecionar parte dos aprovados e conferir que a prévia exclui os demais e os de outro contexto (MP3, MP5).
6. [ ] Na falha de autorização do Drive, baixar a seleção antes de reconectar. Reentrar com a mesma conta, conferir leitura, confirmar envio da seleção e abrir o link (CA5, MP5). Sem falha observada, manter a recuperação pendente.

MP6 fica para a migração de base existente. Reservar MP7 e o cadastro da Fundação João Pinheiro — Déficit Habitacional ao Léo.

## Autorização em 17/12/2026

AC1–AC3. Windows, .venv Python 3.12.10, árvore sobre a35f9af. AppTest com usuário, Secrets, repositório e Drive simulados. Quatro testes test_acesso_ em test_exportacao_drive.py passaram após corrigir o quantificador do domínio que rejeitava endereço válido na primeira execução. Cobertura de login obrigatório, normalização, remoção na execução seguinte, identidade ausente, bypass fora da lista, configuração ausente, vazia, malformada ou mista e rejeição da antiga exceção.

Revisão de segurança local. A lista inteira é validada antes do acesso aos dados, sem cache, credenciais no modelo ou divulgação da lista. Login Google e permissões do Drive preservados. A única diferença de execução em relação a 78713a4 está na autorização de app.py. AC3 na HML aguarda confirmação da configuração completa, publicação e verificação das contas na etapa 1. Produção fora do escopo.

## Segunda conta na HML em 17/12/2026

AC3. A responsável confirmou a lista com três usuários e o Git confirmou a publicação de 74a9f9f. A segunda conta entrou e editou conteúdo. O SHA do processo e o acesso das três contas não foram verificados independentemente.

CA4 atendido no cenário relatado. A edição preservou o vínculo original sem acesso ao CSV. CA7 pendente. Mesmo após compartilhar, localizar em Compartilhados comigo e entrar novamente, a segunda conta não conseguiu ler o CSV pelo app.

Inspeção de 74a9f9f, sem repetir testes. A leitura por ID independe da presença na lista e usa o token da sessão, sem cache de arquivos entre execuções. O aviso de arquivo inacessível corresponde a 404. O modelo usa drive.file, que exige autorização por arquivo para o app. Hipótese provável, sem confirmação do escopo efetivo ou do motivo da API. Comparar o ID original com o compartilhado e consultar o log sanitizado já gerado na operação de leitura. Conferir também a origem caso esteja em drive compartilhado. [Escopos](https://developers.google.com/workspace/drive/api/guides/api-specific-auth) e [erros da API](https://developers.google.com/workspace/drive/api/guides/handle-errors).

CA6 segue adiado. Consultar o original diretamente no Drive preserva o vínculo, conforme decisão registrada a seguir.

## Parecer final do beta

Em 17/12/2026, a responsável autorizou o piloto na base nova da HML com limitação temporária de CA7. Nenhum impedimento confirmado para esse uso. A aprovação não encerra a validação integral, a migração ou a promoção a produção.

| Evidência | Resultado e limite |
|---|---|
| Git e configuração | Branch de trabalho em `eeb0c22` antes da consolidação documental. HML remota confirmada em `74a9f9f`. A responsável confirmou três contas configuradas. O SHA do processo Cloud não foi comprovado por logs. |
| Sessão Google da segunda conta, relato da responsável | Entrada e edição confirmadas. O vínculo original foi preservado sem acesso à prévia (CA4). Acesso das três contas ainda não demonstrado integralmente. |
| Compartilhamento, relato da responsável | CSV visível em “Compartilhados comigo”. A prévia permaneceu inacessível após novo login. CA7 não atendido, com exceção aceita para o piloto. Consultar o original no Drive. |
| Evidências reaproveitadas | Homologação de exportação de 14/12, conexão à base de 15/12, 20 testes locais de 16/12 e quatro testes de autorização de 17/12. Sem nova execução nesta consolidação. |

Durante o piloto, registrar apenas o que ainda não foi demonstrado na HML conforme a [lista de acompanhamento](tasks.md#acompanhamento-do-beta). Não provocar falha de autorização nem repetir o compartilhamento já relatado. MP7 começa com o cadastro feito por Léo. MP6 só condiciona a migração de base existente.
