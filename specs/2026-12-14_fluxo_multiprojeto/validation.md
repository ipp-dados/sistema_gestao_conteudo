# Validação do fluxo editorial multiprojeto

**Situação:** primeiro incremento validado localmente. Migração de uma base existente, homologação e piloto pendentes.

| Critério | Cenário e evidência a registrar | Estado |
|---|---|---|
| MP1 | Dois projetos fictícios criados pela interface da demo e recuperados no CSV temporário. Regressão de bloqueio de conta não autorizada passou. | Parcial. Falta o percurso com login Google e persistência em HML. |
| MP2 | Repositório com dois projetos e três planilhas. AppTest confirmou Indicadores antes de Conteúdos, cadastro associado e limpeza da planilha na troca de projeto. | Evidência local. Falta HML. |
| MP3 | Repositório recusou duplicata no mesmo projeto e planilha de outro projeto, detectou edição concorrente e preservou a referência. AppTest confirmou cadastro contextual e bloqueio sem planilha. | Parcial. Falta testar submissão antiga e revisão em HML. |
| MP4 | Testar JSON legado compatível, projeto divergente, duplicidade e cancelamento. Simular falha após escrita parcial e verificar retomada sem duplicatas. | Pendente |
| MP5 | AppTest do app principal exportou apenas o aprovado da planilha selecionada entre aprovados e rascunhos de duas planilhas. Conferiu nove colunas e envio simulado com os mesmos bytes após clique. | Evidência local. Falta HML no esquema migrado. |
| MP6 | Teste com CSV temporário confirmou recusa de gravação contextual sobre cabeçalho legado e preservação do registro com lista de referências. | Parcial. Faltam ensaio de migração, reexecução e retorno em cópia. |
| MP7 | Sessão beta com Léo. Conferir ausência dos cadastros do piloto no início. Observar criação do projeto, cadastro das planilhas, entrada manual e JSON, revisão e exportação. Registrar bloqueios e resultado. | Pendente |

Registrar data, revisão, ambiente, origem e resultado. Usar CSV temporário ou planilha isolada em ensaios de escrita. Manter credenciais e dados pessoais fora do registro.

## Primeiro incremento em 14/12/2026

Na revisão deste registro, a suíte de 30 testes passou em 11,735 s no Conda `gestao_conteudo` (Python 3.11.15 e Streamlit 1.66.0). Depois de ampliar o teste de exportação para exercitar o envio no app principal com Drive simulado, os quatro testes direcionados passaram em 2,895 s. Os cenários novos usaram CSV temporário e Secrets simulados. O Google Sheets real, o Drive real e a produção ficaram fora desta rodada.

## Evidência anterior reutilizável

Na revisão `b939a2d` da associação Drive, o SDD registra 25 testes aprovados na correção de autorização, HML parcial em CA4 e CA5 e testes locais do CA8. A exportação em HML confirmou cópias idênticas, nove colunas, filtragem dos aprovados e preservação das referências legada e Drive. Esses resultados são a base de regressão. As evidências de MP1–MP7 serão coletadas na revisão multiprojeto.
