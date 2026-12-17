# Tarefas do fluxo editorial multiprojeto

## Planejamento

- [x] Registrar os requisitos de 14/12 e mapear o código atual.
- [x] Preparar proposta de modelo, migração, roteiro beta e critérios de validação.
- [x] Aprovar a especificação e o plano como base incremental, com os formatos atuais, Google Sheets e Picker no CA6.
- [x] Decisão de 17/12/2026. Usuários autorizados podem consultar e editar todos os projetos, respeitando as permissões individuais do Drive.
- [x] Google Picker (CA6) adiado para depois do beta.
- [x] Criar a branch da especificação e incorporar a base da associação Drive.

## Implementação após aprovação

- [x] Implementar e validar localmente a revisão editorial individual de MP3 no app e na demo.
- [x] Publicar o incremento de Revisões na HML e conferir a referência remota (`6217813`).

- [x] Implementar catálogos e vínculos no repositório, com paridade no CSV local.
- [x] Ensaiar mapa explícito, reexecução e retorno em CSV fictício e validar localmente importação, revisão, aprovação e exportação contextual.
- [x] Implementar cadastro e seleção de contexto, navegação e paridade na demo.
- [x] Aplicar o contexto às páginas existentes de cadastro, consulta, edição, importação JSON, revisão e exportação.
- [x] Simular submissão antiga na troca de planilha e edição com fonte Drive indisponível em 16/12 (MP3 e CA4).
- [x] Validar localmente a troca de planilha com confirmação aberta e a retomada do JSON após falha parcial em 16/12.

## Continuidade em 15/12/2026 no IPP

- [x] Preparar a base vazia, confirmar o compartilhamento por relato da responsável e publicar `c377033` na branch de HML.
- [x] Ajustar identidade, contexto e navegação no app e na demo.
- [x] Recuperar o acesso administrativo ao Streamlit Cloud, configurar os Secrets da HML e confirmar a conexão com a nova base, conforme relato da responsável.
- [x] Publicar a identidade institucional em `8d974b2` na branch de trabalho e `4700a99` na HML.

## Roteiro anterior à liberação

1. Consultar o [resultado da rodada](validation.md#parecer-final-do-beta).
2. Reservar MP7 para Léo. Manter o ensaio de retorno e reconciliação de MP6 separado da rodada na base nova.

## Reconexão ao Drive em 16/12

- [x] Tratar autorização, permissão e lista vazia, evitar avisos duplicados e atualizar a largura das tabelas nas duas interfaces.
- [x] Validar com APIs simuladas e publicar d9e16ba na branch de HML.

## Importação em lote em 16/12/2026

- [x] Reutilizar o importador e o repositório para modelo, entrada dupla, classificação por item, seleção, status e retomada.
- [x] Limpar cadastros concluídos, selecionar a nova planilha e validar a integração com CSV temporário.
- [x] Publicar 42ab54b na branch da HML.

## Usabilidade do beta de 17/12/2026

- [x] Ajustar navegação, formulários, importação, revisão e exportação nas duas interfaces.
- [x] Validar regressões relacionadas e publicar a branch de trabalho e a HML.

## Autorização antes do beta em 17/12/2026

- [x] AC1–AC3. Aplicar a emenda 4.3, atualizar o modelo e o guia, revisar segurança e validar localmente.
- [x] Lista com três usuários confirmada pela responsável antes da publicação.
- [x] Publicar 74a9f9f na HML e registrar a edição com vínculo preservado pela segunda conta (CA4).

## Acompanhamento do beta

- [x] Registrar a aprovação de 17/12 com limitação temporária de CA7 e publicar as [notas do beta](notas-beta.md).
- [ ] Durante o piloto, registrar a revisão ativa se comprovada, a apresentação visual e os acessos restantes. Após conferir as contas, retirar a chave temporária obsoleta na administração da HML.
- [ ] Registrar persistência e troca de projeto e planilha, filtro do mesmo CSV em dois projetos (CA8), descarte de formulários antigos, importação seletiva, revisão e exportação por contexto (MP1–MP5).
- [ ] Se ocorrer falha de autorização, verificar download antes de reconectar e recuperação da leitura e do envio (CA5). A negativa de acesso a um arquivo não comprova esse cenário.
- [ ] MP7 com Léo. Reservar a ele a criação do projeto e das planilhas da Fundação João Pinheiro.
- [ ] Após o beta, retomar CA6 e concluir CA7 com autorização por arquivo e leitura pela segunda conta.
- [ ] Antes de migrar uma base existente, concluir inventário, mapa, reconciliação e retorno em cópia (MP6).
