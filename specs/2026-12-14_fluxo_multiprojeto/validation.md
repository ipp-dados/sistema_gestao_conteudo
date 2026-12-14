# Validação do fluxo editorial multiprojeto

**Situação:** plano de validação. Implementação, testes e piloto pendentes.

| Critério | Cenário e evidência a registrar | Estado |
|---|---|---|
| MP1 | AppTest com login simulado, dois projetos criados, recuperação em nova sessão e bloqueio de conta fora da lista. Confirmar login Google e persistência em HML. | Pendente |
| MP2 | AppTest e HML com duas planilhas de um projeto e uma de outro. Conferir navegação, listas e ausência de contexto. | Pendente |
| MP3 | Testar chave repetida entre planilhas, vínculo inválido, edição concorrente, troca de contexto, tentativa com formulário antigo e revisão no contexto correto. | Pendente |
| MP4 | Testar JSON legado compatível, projeto divergente, duplicidade e cancelamento. Simular falha após escrita parcial e verificar retomada sem duplicatas. | Pendente |
| MP5 | Comparar exportações de dois contextos com aprovados e rascunhos. Verificar nove colunas, bytes iguais no download e envio e isolamento por contexto. Reusar provas do Drive para cenários equivalentes. | Pendente |
| MP6 | Ensaiar em cópia isolada com vínculos vazios, listas legadas, referências Drive disponíveis e indisponíveis, duplicatas e destinos ambíguos. Registrar contagens, chaves, valores A:I, vínculos, reexecução e retorno com reconciliação. | Pendente |
| MP7 | Sessão beta com Léo. Conferir ausência dos cadastros do piloto no início. Observar criação do projeto, cadastro das planilhas, entrada manual e JSON, revisão e exportação. Registrar bloqueios e resultado. | Pendente |

Registrar data, revisão, ambiente, origem e resultado. Usar CSV temporário ou planilha isolada em ensaios de escrita. Manter credenciais e dados pessoais fora do registro.

## Evidência anterior reutilizável

Na revisão `b939a2d` da associação Drive, o SDD registra 25 testes aprovados na correção de autorização, HML parcial em CA4 e CA5 e testes locais do CA8. A exportação em HML confirmou cópias idênticas, nove colunas, filtragem dos aprovados e preservação das referências legada e Drive. Esses resultados são a base de regressão. As evidências de MP1–MP7 serão coletadas na revisão multiprojeto.
