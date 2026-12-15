# Tarefas do fluxo editorial multiprojeto

## Planejamento

- [x] Registrar os requisitos de 14/12 e mapear o código atual.
- [x] Preparar proposta de modelo, migração, roteiro beta e critérios de validação.
- [x] Aprovar a especificação e o plano como base incremental, com os formatos atuais, Google Sheets e Picker no CA6.
- [ ] Decidir a política definitiva de acesso entre projetos antes da liberação beta.
- [x] Criar a branch da especificação e incorporar a base da associação Drive.

## Implementação após aprovação

- [x] Implementar catálogos e vínculos no repositório, com paridade no CSV local.
- [ ] Preparar inventário, mapa e procedimento reexecutável de migração. Ensaiar cópia, reconciliação e retorno.
- [x] Ensaiar mapa explícito, reexecução e retorno em CSV fictício e validar localmente importação, revisão, aprovação e exportação contextual.
- [x] Implementar cadastro e seleção de contexto, navegação e paridade na demo.
- [x] Aplicar o contexto às páginas existentes de cadastro, consulta, edição, importação JSON, revisão e exportação.
- [ ] Validar em HML a troca de contexto em formulários e a importação por JSON, incluindo interrupção e retomada.
- [ ] Reusar a integração Drive. Completar CA4, CA5 e CA7, integrar CA6 conforme escopo aprovado e revalidar CA8 com o catálogo persistido.
- [ ] Executar os testes planejados, revisar segurança, atualizar a documentação de uso e conduzir a homologação e o piloto com Léo.

## Continuidade em 15/12/2026 no IPP

- [x] Preparar a base vazia, confirmar o compartilhamento por relato da responsável e publicar `c377033` na branch de HML.
- [x] Ajustar identidade, contexto e navegação no app e na demo.
- [ ] Confirmar configuração, revisão em execução e acesso efetivo na rodada integrada descrita em validation.md.

1. Retomar no ambiente Conda `gestao_conteudo` e sincronizar a branch desta especificação por fast-forward. Usar configuração local isolada caso seja necessário mostrar a interface novamente.
2. Obter acesso administrativo ao app e aos logs da HML. Preparar uma cópia de testes no Sheets com permissão de edição para a conta de serviço e habilitar o modo multiprojeto somente na HML autorizada. Conferir a revisão executada.
3. Seguir o [roteiro de homologação](validation.md#roteiro-de-homologação). Priorizar o ensaio no Sheets com retorno e reconciliação e a importação interrompida com retomada. Usar as evidências locais já aprovadas como base.
4. Antes do beta, resolver a política entre projetos e confirmar o encaminhamento dos critérios Drive ainda pendentes. Reservar o cadastro do projeto piloto para Léo na interface.
