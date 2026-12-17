# Roadmap

**17/12/2026 — Beta aprovado para piloto na HML.** A publicação de referência é `74a9f9f`. A entrega em produção e a migração de uma base existente ficam fora desta decisão.

## Marcos

- **Piloto na base nova.** Um editor por vez. Léo cria Fundação João Pinheiro — Déficit Habitacional e suas planilhas pela interface e registra o percurso MP7. Acompanhar as verificações de HML ainda sem evidência.
- **Depois do beta.** Manter `drive.file`. Retomar Google Picker (CA6) e validar a leitura pela segunda conta (CA7). Até lá, consultar o original no Drive quando a prévia estiver indisponível.
- **Antes de migrar uma base existente.** Concluir o ensaio de migração, reconciliação e retorno (MP6).

## Como será gerado

1. Agrupar os requisitos funcionais e não funcionais em especificações pequenas, que possam ser entregues de forma independente.
2. Ordenar as especificações por prioridade e por dependência.
3. Para cada especificação, indicar os requisitos atendidos (RF/RNF) e as regras da constituição envolvidas.

## Especificações

| Ordem | Especificação (pasta / branch) | Requisitos atendidos | Depende de | Situação |
|---|---|---|---|---|
| 1 | [Fluxo editorial multiprojeto](2026-12-14_fluxo_multiprojeto/spec.md) | RF-01, RF-02, RNF-01. Constituição §§ 4, 6–8. | Base da associação Drive e ensaio de migração conforme o [plano](2026-12-14_fluxo_multiprojeto/plan.md). | Em validação · beta liberado na HML |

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
- Evolução da integração com o Google Drive após o piloto.
- Validação institucional do MVP com a equipe do IPP.
