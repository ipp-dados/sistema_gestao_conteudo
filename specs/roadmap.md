# Roadmap

**Situação:** fluxo multiprojeto aprovado para implementação incremental a partir dos requisitos registrados em [`stakeholders_description.md`](stakeholders_description.md). Demais temas seguem como candidatos.

## Como será gerado

1. Agrupar os requisitos funcionais e não funcionais em especificações pequenas, que possam ser entregues de forma independente.
2. Ordenar as especificações por prioridade e por dependência.
3. Para cada especificação, indicar os requisitos atendidos (RF/RNF) e as regras da constituição envolvidas.

## Especificações

| Ordem | Especificação (pasta / branch) | Requisitos atendidos | Depende de | Situação |
|---|---|---|---|---|
| 1 | [Fluxo editorial multiprojeto](2026-12-14_fluxo_multiprojeto/spec.md) | RF-01, RF-02, RNF-01. Constituição §§ 4, 6–8. | Base da associação Drive e ensaio de migração conforme o [plano](2026-12-14_fluxo_multiprojeto/plan.md). | Em implementação |

Situações possíveis: Planejada, Em especificação, Em implementação, Em validação, Concluída.

## Candidatos já identificados

Temas listados nas seções 12 e 13 do [`README.md`](../README.md) ("Limitações atuais" e "Próximas etapas"). Servem apenas como ponto de partida: só entram no roadmap se forem confirmados pelos requisitos.

- Gestão de revisões e aprovações (responsáveis, decisões, regras de transição de status).
- Histórico de alterações (autoria, datas e versões anteriores).
- Testes automatizados (cadastro, edição, importação JSON, indicadores, exportação).
- Catálogo estruturado de indicadores, com fontes e validação das referências.
- Autenticação centralizada e permissões por perfil.
- Armazenamento institucional no lugar do Google Sheets.
- Usabilidade de formulários, filtros e consultas.
- Integração com o Google Drive para envio de CSVs (em andamento na branch `feature/google-drive`).
- Validação institucional do MVP com a equipe do IPP.
