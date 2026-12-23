# Encontro 09 — Desenvolvimento colaborativo

**Planejamento EDU-007:** 3 aulas de sala + 3 de laboratório = 6 aulas; etapa M3. Aulas são unidades da carga de referência, não horas-relógio nem datas fixadas. Fundamentação ampliada, materiais completos e instrumentos avaliativos específicos serão desenvolvidos em EDU-011, EDU-012 e EDU-010, respectivamente.

**Vínculo curricular:** B-04, B-09 | OA-04, OA-05, OA-07. Consulte [matriz curricular EDU-003](../../course/curriculum-mapping.md) e [plano de ensino](../../course/teaching-plan.md).

## Resultados de aprendizagem

- Coordenar tarefas independentes e dependentes usando o backlog e controlar concorrência de alterações no Git.
- Revisar e transferir trabalho com contexto versionado, preservando autoria, rastreabilidade e integridade do produto.

## Fundamentação e leitura orientada

[Fluxo Git/GitHub](../../methodology/collaboration-workflow.md) e [protocolo de agentes EDU-005](../../methodology/agent-governance.md); referências técnicas oficiais registradas no fluxo; exemplo de retomada sintético.

Referências: R04-01, R04-04, R04-05, R04-13, R04-14 no [catálogo EDU-004](../../references/edu-004.md); [fundamentação canônica](../../theory/README.md). Usar as fontes segundo natureza, nível de acesso e limitações registradas. Não confundir proposta didática com norma ou pesquisa de eficácia.

## Demonstração do professor

Em repositório de demonstração de biblioteca, professor apresenta dois PRs relacionados, uma divergência controlada e transferência de contexto; revisão por outro estudante ou manual, sem forçar ref ou apagar trabalho.

## Plano de sala e laboratório

As aulas abaixo são alocações pedagógicas; adaptar sua execução ao calendário autorizado sem reduzir carga ou omitir critérios. A demonstração está incluída na sala, não constitui aula adicional.

| Aula no ambiente | Ambiente | Atividade |
|---:|---|---|
| 1 | Sala | Colaboração ágil: dependências, fatias, revisão independente e responsabilidade real. |
| 2 | Sala | Branches, integração concorrente, mudanças na base/head e resolução segura de conflitos; demonstração em biblioteca. |
| 3 | Sala | Retomada por outro integrante/agente ou caminho manual; preservar evidências e não confundir autoria com quantidade de commits. |
| 1 | Laboratório | Conferir dependências e G2 das tarefas para CAP-03/CAP-04; dividir trabalho conforme a arquitetura própria e rotação; organizar subtarefas e revisor independente. |
| 2 | Laboratório | Desenvolver fatias restantes com testes de autorização e comportamento definidos pela equipe; conferir integração com CAP-01/CAP-02, sem funcionalidades extras. |
| 3 | Laboratório | Transferir uma tarefa/contexto entre integrantes (IA opcional), revisar diffs, resolver conflitos com segurança, revalidar se base/head mudar e atualizar matriz após merges autorizados. |

## Laboratório — incremento do projeto

**Entrada e dependências:** Fatia inicial verificada, plano de M2, riscos e revisão-base atual; CAP-03/CAP-04 somente sob G2 válida.

**Saída incremental:** Incremento acumulado com consulta/cancelamento e acompanhamento autorizado em revisão ou integrado, evidências de contribuição real e transferência, PRs e pendências.

**Controle:** G2 por tarefa, G3 da revisão exata, DoD pós-merge; sem autoaprovação. Aplicar [ciclo EDU-005](../../methodology/development-lifecycle.md), [gates e DoD](../../methodology/definition-of-done.md) e [gestão de mudanças](../../methodology/change-management.md).

A equipe desenvolve sua própria solução para o [enunciado de reservas de salas de estudo](../../project/brief.md), exclusivamente com dados sintéticos e no repositório autorizado da equipe. IA é opcional: o mesmo trabalho pode ser realizado por leitura explícita, modelagem, edição, execução e revisão humanas, sem mudar os critérios. Registrar assistência, evidências reais e limites conforme [política de IA](../../course/ai-usage-policy.md). Não publicar dados pessoais, segredos, gabaritos ou mudanças-surpresa.

## Entrega e verificação de aprendizagem

Os artefatos da saída incremental acima constituem a entrega deste encontro; preservar suas versões no repositório autorizado da equipe.

**Critérios de verificação:** M3-02, M3-04 e M3-05: critérios de autorização/estado ligados a testes; PRs e responsabilidades identificáveis, retomada por artefatos suficientes, verificação de integração conforme DoD. Finalizar critérios do MVP no 10. Conferir [critérios públicos dos marcos](../../project/milestones.md); registrar revisão/caminho ou link, responsável, resultado observado, limitações e feedback. Evidência planejada não é executada.

**Verificação individual formativa:** Retomar contexto de uma tarefa de colega apenas pelos artefatos autorizados e identificar a revisão, requisito, teste e próximo passo. Registrar evidência individual apenas em ambiente autorizado; pesos, notas, rubricas e instrumentos específicos ficam na EDU-010 ([diretrizes](../../assessment/README.md)).

## Continuidade

Retomar artefatos do [encontro anterior](../08-testing/README.md). MVP candidato, matriz e pendências entram na revisão do 10. Ver [encontro seguinte](../10-code-review/README.md). Se dependência ou gate estiver bloqueado, registrar o motivo e solicitar decisão competente; atividade independente autorizada pode prosseguir, sem inventar resultado ou flexibilizar marco.
