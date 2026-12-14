# Validação da exportação CSV para o Google Drive

**Situação em 14/12/2026.** HML implantada e validação manual parcial. Os resultados recentes de exportação e reautenticação estão vinculados abaixo.

Em 01/12/2026, os 11 testes passaram no commit `c19bdc0`, com Python 3.12.10, Streamlit 1.67.0 e leitura dos arquivos de Secrets desabilitada. As referências locais `origin/feature/google-drive` e `upstream/deploy/hml-google-drive` apontavam para o mesmo commit.

Em 25/11/2026, `python -m unittest discover -s tests -v` executou seis testes com sucesso no Streamlit 1.58.0. A execução foi repetida após isolar a lista de acesso nos testes com endereços fictícios do domínio `example.com`. Os testes de interface usaram `AppTest`, registros sintéticos e cliente Drive simulado. Nenhum arquivo real foi criado e nenhuma planilha foi alterada.

| Critério | Evidência local | Pendência no Community Cloud |
|---|---|---|
| CA1 | Bytes enviados iguais aos do download, com aprovados e sem rascunhos. | Igualdade e filtragem confirmadas na [rodada de 14/12](#comparação-dos-arquivos-da-hml). |
| CA2 | Abrir a página, reexecutá-la e navegar com uma lista sem aprovados não chamou a criação. | Verificar pelo navegador que clicar no download não cria um arquivo. |
| CA3 | A requisição omitiu a pasta pai e a interface exibiu o link retornado. Outro teste verificou o link alternativo quando a API devolve apenas o ID. | Destino em Meu Drive e abertura pelo link confirmados na [rodada de 14/12](#comparação-dos-arquivos-da-hml). |
| CA4 | Sessão sem token, falhas de permissão e timeout mantiveram o download. HTTP 401 e `RefreshError` também foram cobertos na [regressão de 14/12](../2026-12-01_associacao_csv_drive/validation.md#correção-da-recuperação-de-autorização-do-drive). | Saída e novo login validados em 01/12. Falta comprovar o download após falha de autorização na HML. |
| CA5 | Uma conta fora da lista foi bloqueada antes da navegação, da leitura dos registros e do envio. | Confirmar o bloqueio com uma conta de teste fora da lista. |
| CA6 | Dois cliques em envios sucessivos causaram duas chamadas de criação. O teste verificou o formato do nome com data e hora. Uma reexecução sem clique não causou outra chamada. | Observar o botão desabilitado durante uma resposta atrasada e conferir que a tentativa durante a espera não gera outro arquivo. |

## Comparação dos arquivos da HML

Em 14/12/2026, a equipe reportou igualdade byte a byte entre o download local e a cópia baixada do Drive. Ambos tinham 530 bytes. A mesma rodada confirmou o destino em Meu Drive e a abertura pelo link retornado. A evidência, incluindo o SHA-256, está no [registro de CA5](../2026-12-01_associacao_csv_drive/validation.md#ca5-em-14122026). O download após falha de autorização e a comprovação específica de que o download isolado não cria arquivo no Drive continuam pendentes em HML.

Em 01/12/2026, foi localizado somente `conteudos_aprovados.csv` em Downloads. O arquivo tem 250 bytes e SHA-256 `8620099f0b14ce17f2a546710bb02944b0f80194588d17992641dce0b56ceb0c`. A segunda cópia, baixada do Drive, não foi localizada nessa pasta. A igualdade dos hashes permanece sem confirmação. A abertura do arquivo via link em janela anônima já havia sido confirmada no ensaio da HML.

## Revisão de código e segurança

Em 26/11/2026, `python -m unittest discover -s tests -v` passou com **9 testes** em Python 3.12.10 e Streamlit 1.67.0. Os seis testes de regressão do Drive passaram e os três testes da configuração demonstraram que:

- O modo CSV local abre um arquivo temporário sem exigir ID nem autenticar no Google.
- Com ID configurado, o cliente simulado abre a planilha correspondente e seleciona a aba `CONTEUDOS`.
- Se a configuração estiver ausente ou o ID for vazio ou de tipo inválido, a conexão falha com uma mensagem de configuração antes da autenticação.

O modelo de Secrets foi validado como TOML. Os testes não acessaram serviços reais nem alteraram configurações de PROD.

- A verificação de acesso precede a tela de exportação. O token permanece no cliente autenticado e a interface exibe mensagens fixas para falhas.
- A criação usa `drive.file`, sem chamadas para modificar permissões de compartilhamento. A operação ocorre em memória e não altera a planilha.
- `git diff --check` passou. Os arquivos de credenciais locais permaneceram fora do índice Git.

## Ambiente para a validação final

Em 30/11/2026, foi aprovada a publicação da HML temporária no repositório pessoal `waleskamarques-eng/sistema_gestao_conteudo`, na branch `deploy/hml-google-drive`, como exceção ao destino previsto no plano. A branch foi criada no commit `f514b41`, com o código e o histórico originais. A consulta anônima ao repositório institucional confirmou que esse SHA, a lista de acesso do aplicativo e o ID histórico da planilha já estavam públicos. A HML foi implantada no Streamlit Community Cloud. Os resultados e as pendências constam na tabela acima.

Usar uma implantação de teste no Streamlit Community Cloud direcionada à branch autorizada, com OAuth de conta de teste, URI de callback da implantação e dados fictícios em uma planilha de teste. As credenciais devem ser configuradas no painel de Secrets do Cloud. Registrar o resultado de cada pendência na tabela, sem copiar credenciais para o repositório.

## Regressão da saída pela interface

Em 30/11/2026, os 11 testes locais passaram com Streamlit 1.58.0, com os arquivos de Secrets desabilitados e o Drive simulado. Após uma resposta 401 simulada, o download continuou disponível, o botão **Sair** chamou `st.logout()` e a nova sessão simulada ofereceu o login Google, sem repetir o envio. No bypass local, o download continuou disponível e o botão **Sair** ficou oculto. Em 01/12/2026, a saída e o novo login foram validados no navegador normal da HML, conforme relato do ensaio.
