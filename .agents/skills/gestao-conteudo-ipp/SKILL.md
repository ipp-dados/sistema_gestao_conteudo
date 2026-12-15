---
name: gestao-conteudo-ipp
description: Retome, investigue, planeje ou valide mudanças no Sistema de Gestão de Conteúdo do IPP com base no SDD. Use para recuperar o estado de uma entrega, diagnosticar diferenças entre desenvolvimento local e homologação ou revisar alterações nos fluxos de conteúdo e CSV com Google Sheets e Drive.
metadata:
  author: "Waleska Pereira Marques"
  version: "1.0.0"
---

# Sistema de Gestão de Conteúdo do IPP

Use esta Skill em conjunto com o `AGENTS.md`. Os caminhos abaixo são relativos à raiz do repositório. Consulte o SDD para identificar as decisões e os critérios que se aplicam à entrega solicitada.

## Retomar o trabalho

- Confira a branch, o SHA e as alterações locais. Preserve o trabalho existente. Quando houver mudanças locais em documentos SDD, consulte a versão na árvore de trabalho.
- Localize a especificação pela branch, pelo pedido e, se necessário, por `specs/roadmap.md`. Leia `spec.md`, `plan.md`, `tasks.md` e `validation.md` da entrega relevante. Identifique o escopo autorizado, o último resultado verificável e o que falta comprovar.
- Carregue contexto sob demanda. Use `specs/README.md` para o fluxo SDD e a governança Git, `specs/constitution.md` para as regras do projeto, `specs/tech-stack.md` para o inventário técnico e `SETUP_LOCAL.md` para configuração. Consulte somente os módulos, testes e documentos pertinentes ao pedido. Reaproveite verificações da sessão enquanto a revisão, o ambiente e o cenário continuarem aplicáveis.

## Trabalhar na fase solicitada

- **Investigação.** Compare documentação, código, testes, metadados do ambiente e logs sanitizados disponíveis. Identifique a origem de cada evidência e distinga observação, relato, inferência e lacuna. Esgote as verificações razoáveis dentro do escopo autorizado. Ao escalar um impedimento, informe o sintoma, as evidências, o que já tentou, por que a lacuna importa e a ação específica que pode resolvê-la.
- **Planejamento.** Consulte a constituição e o inventário técnico. Use os critérios aprovados para definir abordagem, escopo e verificações. Para mudanças em dependências ou implantação, inclua riscos e condições de retorno. Siga o fluxo de aprovação do SDD e aguarde quando o pedido limitar a execução ao planejamento.
- **Implementação.** Confirme a autorização e, quando o SDD exigir, a aprovação de `spec.md` e `plan.md`. Trabalhe nas tarefas da entrega autorizada. Em mudanças na interface, verifique o comportamento compartilhado com `app_visual_demo.py` conforme a constituição.
- **Validação.** Antes de propor ou repetir testes, consulte obrigatoriamente os critérios em `spec.md`, os resultados em `validation.md` e as pendências em `tasks.md`. Reaproveite evidências para a revisão, o ambiente e o cenário pertinentes. Execute verificações adicionais quando houver lacuna, mudança relevante ou pedido explícito. Registre em `validation.md` o critério, o cenário, a revisão, o ambiente, a origem e o resultado. Atualize `tasks.md` conforme as evidências e mantenha explícitas as pendências. Siga o SDD para registrar mudanças em decisões já aprovadas.

## Investigar o caminho afetado

- **Conteúdos e armazenamento.** Comece em `app.py` e siga `repositorio_sheets.py` até `conexao_sheets.py` ou `armazenamento_local.py`. Confira o contrato do repositório e as regras de integridade no `AGENTS.md` e na constituição. Em alterações de gravação, verifique a ordem das colunas, a chave composta e a proteção contra edição concorrente.
- **Login e integrações Google.** Use `SETUP_LOCAL.md` para distinguir login Google no Streamlit, identidade de acesso ao Sheets e acesso ao Drive pela sessão autenticada, conforme a configuração documentada. Em falhas do Drive, confira a conta da sessão e a elegibilidade do arquivo antes de propor alterações de código ou permissões. Use modelos versionados e evidências sanitizadas. Mantenha Secrets, credenciais e tokens fora da investigação baseada em leitura, de saídas, de diffs e de documentos. Reserve a configuração `[dev]` ao ambiente local e siga a revisão de segurança prevista na constituição.
- **Associação e exportação de CSV.** Consulte a especificação da associação e `conexao_drive.py` na revisão em análise. Preserve nomes locais e listas legadas conforme o contrato aprovado. Trate `drive:<id>` como referência por ID, inclusive após renomear o arquivo. Prévia e leitura são operações sem gravação. Preserve a associação indisponível ao salvar outros campos e exija uma seleção válida e salvamento explícito para substituí-la.
- **Python e dependências.** Identifique o interpretador usado e o tipo de ambiente, como Conda ou venv. Compare `requirements.txt` e `specs/tech-stack.md` com as versões instaladas e use `pip check` quando pertinente. Para avaliar reprodutibilidade, registre sistema operacional, versão completa de Python, manifesto, versões resolvidas e ajustes aplicados pelo provedor.
- **Implantação.** Distinga desenvolvimento local, HML e PROD. Compare HEAD, referência remota, coordenadas de implantação e evidências do runtime. Use logs sanitizados para identificar o evento, a versão do Python, o manifesto, o instalador e as versões efetivas disponíveis. Registre como desconhecido o SHA que os logs não comprovarem. Associe cada evidência à sua data e ao ambiente correspondente.

## Recuperar acesso administrativo ao Streamlit Cloud

Se o painel ou as configurações da HML não aparecerem para uma conta com permissão de escrita, confira a conta GitHub vinculada e o workspace. Em 15/12/2026, a limpeza dos dados de navegação do Streamlit permitiu recuperar o acesso no IPP.

1. Salve o trabalho em andamento e feche as abas do Streamlit. A limpeza encerra sessões locais.
2. Nas configurações de privacidade do navegador, procure os dados dos sites do Streamlit usados pelo painel e pela HML. Limpe apenas os cookies, o armazenamento local e o cache desses sites. Preserve os dados dos demais sites e as senhas salvas.
3. Entre novamente no Streamlit Cloud com a conta autorizada. No workspace `waleskamarques-eng`, identifique o app da branch `deploy/hml-google-drive` com entrada `app.py`. Confirme que consegue abrir as configurações e os logs sem expor Secrets.
4. Se o acesso continuar indisponível, solicite ao proprietário a conferência das permissões da conta no repositório da HML. A limpeza da sessão não concede permissões.

## Validar e encerrar

- Prefira os testes existentes com `unittest`, `AppTest`, APIs simuladas e CSV temporário quando cobrirem o cenário. Reserve a homologação manual para os critérios que exigem navegador ou integrações reais. Use dados fictícios e o ambiente autorizado. Trate comandos de gravação em planilha como operações com efeito externo.
- Antes de alterar dados compartilhados, permissões ou ambientes implantados, ou de publicar alterações Git, confirme que a autorização abrange a ação e o destino. A aprovação de uma fase do SDD vale para o escopo dessa fase.
- Revise `git status`, o diff e `git diff --check` após alterações. Preserve o trabalho local, siga a política de branches de `specs/README.md` e informe o que foi alterado, o que foi verificado e o que permanece pendente.
