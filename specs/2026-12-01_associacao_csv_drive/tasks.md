# Tarefas da associação de CSVs do Drive

- [x] Aprovar especificação e plano e preparar a branch local `spec/2026-12-01_associacao_csv_drive`.
- [ ] Registrar a especificação e o plano aprovados em `planning` quando houver autorização para publicação.

## Entrega 1

- [x] Implementar listagem paginada e leitura em memória pelo cliente Drive atual.
- [x] Integrar referências, seleção e prévia ao cadastro, edição, consulta e Indicadores.
- [x] Tratar indisponibilidade e preservar vínculos, modo local e exportação.
- [x] Executar a suíte completa e registrar os resultados locais.
- [x] Homologar CA1 e CA3 com dados fictícios e registrar as evidências reportadas da sessão presencial de 07/12/2026 em [validation.md](validation.md).
- [x] Concluir CA2 em HML em 08/12/2026. Confirmar o nome original do CSV e o salvamento da troca de vínculo na edição, com conferência das referências na planilha após a troca e a restauração da associação original.
- [x] Consolidar em 09/12/2026 as evidências existentes de testes locais, homologação e inicialização da HML em [validation.md](validation.md).

### Pendências essenciais em 14/12/2026

- [ ] **CA4** — Confirmar em HML o comportamento após perda de acesso por permissão e verificar na planilha se a referência `drive:<id>` permanece ao salvar outro campo do conteúdo.
- [ ] **CA5 e recuperação do Drive** — Em uma sessão com falha de autorização, confirmar o download antes da reautenticação e conferir a recuperação da consulta após novo login. Reaproveitar os [resultados de 14/12](validation.md#retomada-de-14122026).
- [ ] **Ambiente HML** — Confirmar o SHA efetivamente executado no Streamlit para vincular a homologação à revisão publicada.

## Entrega 2

- [ ] **CA7, próxima ação** — Obter acesso administrativo aos Secrets da HML, ativar a segunda conta e testar um CSV fictício antes e depois do compartilhamento. Registrar se a segunda conta precisa de autorização adicional por arquivo. Reverter o acesso temporário após CA4 e CA7, conforme [validation.md](validation.md#acesso-temporário-e-revisão-implantada).
- [x] **CA6** — Registrar o plano técnico mínimo do Picker com `drive.file`.
- [ ] **CA6** — Revisar a passagem do token ao componente, configurar o projeto Google Cloud da HML e implementar e homologar a seleção fora da lista inicial conforme o [plano](plan.md#entrega-2).
- [x] **CA8** — Implementar filtro de CSVs por projeto em Indicadores e validar agrupamento localmente.
- [ ] **CA8** — Homologar o filtro em HML com dois projetos e um CSV associado a ambos. Completar as evidências dos critérios aprovados e a revisão de segurança.

## Melhorias futuras e decisões pendentes

- [ ] Avaliar o limite de 5 MiB para leitura de CSVs do Drive.
- [ ] Diferenciar os botões de prévia e melhorar a apresentação dos nomes dos arquivos.
- [ ] Avaliar a fixação das dependências e a definição de um ambiente reproduzível de referência.
- [ ] Revisar o requisito mínimo de Python.
- [ ] Registrar a depreciação de `use_container_width` observada nos testes locais.
- [ ] Recuperar, se disponível, o registro histórico do runtime da sessão de 07/12. O inventário atual da HML corresponde à inicialização de 09/12 UTC.

## Verificação do ambiente da HML

- [x] Registrar as coordenadas da implantação, o Python, o Streamlit, as dependências identificadas e o ajuste automático de PyArrow da inicialização de 09/12/2026 UTC em [validation.md](validation.md).

## Proposta de implementação da padronização

1. Submeter a proposta ao fluxo SDD e aprovar os ambientes de referência. Usar Python 3.12 como candidato comum para Windows, Linux e Community Cloud, registrar a versão de manutenção efetiva em cada execução e decidir se o suporte a 3.11 será mantido. Revalidar o mínimo documentado de 3.10 antes de alterá-lo. Preservar Conda e venv como opções para provisionar o interpretador e usar o mesmo manifesto resolvido para instalar as bibliotecas Python em ambientes limpos.
2. Avaliar as versões observadas na HML como ponto de partida, incluindo PyArrow 24.0.0 como candidato sujeito a validação. Manter uma lista de dependências diretas como entrada e gerar um `requirements.txt` com versões diretas e transitivas fixadas, usando marcadores de plataforma quando exigidos. Validar a resolução com uv e com pip em Windows e Linux. Se a resolução comum falhar, gerar arquivos específicos por plataforma a partir da mesma entrada e manter o `requirements.txt` Linux como manifesto de implantação.
3. Validar, após aprovação, em ambientes isolados no Windows e no Linux, com Conda e venv na matriz de desenvolvimento. Conferir o inventário instalado, executar `pip check` e a suíte com APIs simuladas e leitura de Secrets bloqueada. Exercitar prévias e tabelas em sessões de navegador e verificar cadastro, edição, Indicadores e exportação. Em HML autorizada, conferir o log da instalação efetiva, eventuais ajustes do provedor e os cenários manuais da Entrega 1 com dados fictícios. Registrar plataforma, SHA, Python, manifesto, versões efetivas e resultados.
4. Planejar atualizações controladas. Fixar só as dependências diretas reduz diferenças imediatas, deixando as transitivas sujeitas a nova resolução. Constraints são adequadas para limitar versões problemáticas e orientar a geração do manifesto fixado. Um `uv.lock` com `pyproject.toml` é alternativa para centralizar a resolução multiplataforma, com maior mudança no fluxo atual e precedência sobre `requirements.txt` no Community Cloud. Confirmar o manifesto selecionado e comparar o ambiente instalado com o aprovado. [Resolução do uv](https://docs.astral.sh/uv/concepts/resolution/) · [Dependências no Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies)
5. Tratar falta de wheels para uma plataforma, conflitos de versões, regressões de autenticação ou exibição e ajustes do provedor como impedimentos à promoção. Preservar o ambiente anterior e um par de revisão e manifesto previamente validado. Se o candidato falhar, descartar o ambiente isolado e voltar ao anterior. Se houver implantação autorizada, restaurar a revisão e o manifesto aprovados e verificar as versões efetivas e os fluxos básicos após a restauração. Qualquer mudança de Python no Community Cloud deve ter plano próprio de implantação e retorno, pois a seleção do interpretador ocorre na criação do app. [Versão de Python no Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app/upgrade-python)
