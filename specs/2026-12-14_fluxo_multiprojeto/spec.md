# Fluxo editorial por projeto e planilha de indicadores

**Situação:** beta aprovado em 17/12/2026 para piloto na HML. Origem: reunião com Léo em 14/12/2026.

## Objetivo

Permitir que um usuário autenticado organize e execute o fluxo editorial completo em projetos cadastrados pela interface. Cada projeto pode ter várias planilhas de indicadores. Cada planilha pertence a um projeto e pode ter vários conteúdos. Cada conteúdo pertence a uma única planilha de indicadores e ao projeto dessa planilha.

**Diretriz de Léo para o beta.** Entregar um sistema simples e funcional, que permita criar e gerir um projeto com autonomia. Priorizar a experiência da interface e a manutenção, reutilizando a arquitetura e as dependências existentes. Adotar a menor solução que satisfaça cada critério, com controles de segurança, integridade e rastreabilidade preservados.

## Fluxo e requisitos

1. Autenticar com Google, conforme o controle de acesso vigente.
2. Selecionar ou criar um projeto. Selecionar ou cadastrar, em **Indicadores**, uma planilha de indicadores do projeto ativo.
3. Em **Conteúdos**, cadastrar, consultar e editar conteúdos no contexto selecionado. **Importação JSON**, **Revisões** e **Exportação CSV** usam o mesmo contexto. Indicadores aparece antes de Conteúdos na navegação.
4. Mostrar projeto e planilha ativos. Ao mudar de projeto, limpar a planilha selecionada. Ao mudar de contexto, invalidar prévias, confirmações e resultados de ações do contexto anterior. Na ausência de contexto válido, indicar o próximo passo e impedir ações fora de contexto.
5. Manter prévia e confirmação na importação, concorrência na edição, status editoriais, download e envio explícito de aprovados ao Drive.
6. Permitir que Léo, usuário beta, crie pela interface o projeto **Fundação João Pinheiro — Déficit Habitacional**, cadastre suas planilhas e insira os próprios conteúdos. O roteiro do beta começa sem esses cadastros. Projetos e planilhas são dados cadastráveis.

## Critérios de aceitação

| ID | Evidência esperada |
|---|---|
| MP1 | Após autenticar, criar dois projetos vazios pela interface, recarregar a sessão, encontrá-los na lista e selecionar cada um. Conta fora da lista continua bloqueada. |
| MP2 | Em Indicadores, cadastrar duas planilhas no primeiro projeto e uma no segundo. Cada lista mostra apenas as planilhas do projeto ativo. Os rótulos e a ordem de navegação orientam o fluxo. |
| MP3 | Criar, consultar, editar e revisar conteúdos em dois contextos. Uma troca de projeto ou planilha impede gravação a partir do formulário anterior. Uma edição concorrente é recusada. |
| MP4 | Importar JSON compatível com o contexto por prévia e confirmação. Arquivo de outro projeto, registro duplicado ou confirmação aberta em contexto anterior não gera gravação indevida. Um lote interrompido informa o que gravou e pode ser retomado sem duplicar conteúdos. |
| MP5 | Exportar apenas aprovados da combinação selecionada, com as nove colunas no formato legado. Download e envio usam os mesmos bytes. Falha de autorização do Drive preserva o download e permite reautenticação. |
| MP6 | Ensaiar migração, reexecução e retorno em cópia com registros vazios, legados múltiplos e referências Drive válidas e indisponíveis. As nove colunas de cada registro original, seus identificadores e seus vínculos são preservados. Divergências e associações ambíguas ficam explícitas, com aprovação antes da virada. |
| MP7 | Léo percorre criação do projeto e das planilhas, cadastro manual, importação, revisão e exportação pela interface, sem preparação desses cadastros pela equipe. Registrar a revisão testada e os resultados com dados autorizados. |

## Decisões aprovadas

- Manter CSV via Drive, cadastro manual, importação JSON e as opções CSV locais existentes. Manter Google Sheets como armazenamento. A leitura direta de Google Sheets nativo permanece fora desta etapa.
- Preservar os vínculos históricos. Casos vazios, múltiplos ou indisponíveis que não tenham destino inequívoco exigem tratamento explícito antes da virada.
- Usuários autorizados podem consultar e editar todos os projetos, respeitando as permissões individuais do Drive.
- Google Picker (CA6) adiado para depois do beta.

## Histórico de decisões

Em 17/12/2026, após a homologação com duas contas, a responsável aprovou a liberação do beta na HML com limitação temporária de CA7. A consulta externa do CSV original no Drive é aceita no piloto quando a prévia falhar. Preservar o vínculo e as permissões individuais. Manter `drive.file` e o adiamento de CA6. A leitura dentro do app continua pendente para concluir CA7.

Em 17/12/2026, a responsável aprovou a emenda 4.3 e a substituição da lista fixa e da exceção temporária da HML antes do beta.

- AC1. Exigir login Google e comparar e-mails sem espaços externos e sem distinção de caixa. Manter as permissões individuais do Drive.
- AC2. Negar acesso antes de consultar dados se faltar identidade, se a conta estiver fora da lista ou se a lista estiver ausente, vazia ou contiver qualquer entrada inválida. Aplicar também ao bypass local.
- AC3. Permitir inclusão e remoção em Secrets sem editar código. Migrar todas as contas antes da publicação, sem exceção temporária no novo app.

Decisões aprovadas pela responsável em 17/12/2026. Usuários autorizados podem consultar e editar todos os projetos, respeitando as permissões individuais do Drive. Google Picker (CA6) adiado para depois do beta. CA7 segue como critério de colaboração, com a exceção temporária abaixo.

Em 16/12/2026, por solicitação da responsável durante a HML, detalhar MP3 na página Revisões. Contar os três status no contexto ativo, pesquisar e selecionar individualmente itens em revisão, consultar o CSV e editar título, descrição e texto analítico. Salvar em revisão, aprovar ou devolver a rascunho com proteção contra edição concorrente. Sem campo de observações no esquema atual, oferecer anotações apenas na sessão, com aviso explícito. Preservar MP5.

Em 15/12/2026, por solicitação da responsável, MP1 e MP2 passam a explicitar a identidade institucional do IPP no app e na demo. Usar “Sistema de Gestão de Conteúdo”, mostrar o nome do projeto ativo, posicionar seleção e criação antes da navegação e apresentar em “Como funciona” o fluxo Projeto → Indicadores → Conteúdos → Revisão → Exportação. Remover referências fixas a um projeto da interface multiprojeto.

## Importação em lote em 16/12/2026

MP4 ampliado a pedido da responsável em 16/12. Importação de conteúdos aceita arquivo ou texto, oferece modelo contextual, classifica cada item, permite selecionar válidos e escolher Rascunho ou Em revisão, mostra prévia e resultado por lote. Preservar retomada e nove colunas da exportação. Após cadastro bem-sucedido limpar campos e ativar a nova planilha.

## Usabilidade do beta de 17/12/2026

Ampliação de MP1–MP5 autorizada pela responsável para 17/12/2026. Usar português do Brasil, datas de São Paulo, números locais e nomes legíveis. Orientar criação, seleção e próximos passos. Distinguir cadastro, consulta e edição. Identificar CSVs sem alterar referências. Simplificar a importação. Abrir resultados de revisão diretamente, com ações explícitas e notas temporárias. Em Exportação de conteúdos permitir todos ou parte dos aprovados do contexto, mostrar quantidade e prévia amigável, baixar e confirmar o envio ao Drive com link. Manter as nove colunas, permissões, concorrência e isolamento. MP7 permanece reservado ao Léo.
