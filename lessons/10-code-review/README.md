# Encontro 10 — Revisão de código e garantia da qualidade

**Planejamento EDU-007:** 3 aulas de sala + 2 de laboratório = 5 aulas; etapa M3. Aulas são unidades da carga de referência, não horas-relógio nem datas fixadas. Fundamentação ampliada, materiais completos e instrumentos avaliativos específicos serão desenvolvidos em EDU-011, EDU-012 e EDU-010, respectivamente.

**Vínculo curricular:** B-04, B-06 | OA-05, OA-07. Consulte [matriz curricular EDU-003](../../course/curriculum-mapping.md) e [plano de ensino](../../course/teaching-plan.md).

## Resultados de aprendizagem

- Inspecionar diff, critérios e evidências, classificar achados por impacto e distinguir dívida de defeito.
- Demonstrar um MVP integrado com as quatro CAP e comprovar os critérios do marco, sem confundir check verde com validação de negócio.

## Fundamentação e leitura orientada

Checklists G1–G3/DoD e testes do fluxo EDU-005; M3 em project/milestones.md; R04-10 é benchmark, não evidência de aprendizagem.

Referências: R04-01, R04-05, R04-10, R04-11 no [catálogo EDU-004](../../references/edu-004.md); [fundamentação canônica](../../theory/README.md). Usar as fontes segundo natureza, nível de acesso e limitações registradas. Não confundir proposta didática com norma ou pesquisa de eficácia.

## Demonstração do professor

Professor revisa mudança em inventário fictício com teste insuficiente e mostra como pedir ajuste e nova revisão; discutir que aprovação de IA não é revisão humana.

## Plano de sala e laboratório

As aulas abaixo são alocações pedagógicas; adaptar sua execução ao calendário autorizado sem reduzir carga ou omitir critérios. A demonstração está incluída na sala, não constitui aula adicional.

| Aula no ambiente | Ambiente | Atividade |
|---:|---|---|
| 1 | Sala | Inspeção e revisão: escopo, contrato, legibilidade, riscos, qualidade e evidências. |
| 2 | Sala | Regressão, aceitação e DoD; distinguir protótipo e produto integrado. |
| 3 | Sala | Demonstrar análise de PR em outro domínio; preparar apresentação M3 e limites. |
| 1 | Laboratório | Revisar MVP e evidências das quatro CAP, executar verificações pendentes/regressão, inclusive persistência após reinício, competição e autorização real; corrigir achados prioritários em tarefas autorizadas. |
| 2 | Laboratório | Obter revisão G3 das alterações restantes, integrar e verificar main, demonstrar MVP e conferir M3, registrar feedback e riscos para M4; não declarar entregue se algum piso falhar. |

## Laboratório — incremento do projeto

**Entrada e dependências:** Incremento do 09, PRs candidatos, evidências da primeira fatia, backlog e requisitos aprovados.

**Saída incremental:** M3: MVP das quatro capacidades na main, testes, PRs, matriz atualizada, instruções de execução e feedback; pendências impeditivas explicitadas.

**Controle:** G3 e DoD pós-merge por tarefa, M3 condicionado aos critérios públicos. Aplicar [ciclo EDU-005](../../methodology/development-lifecycle.md), [gates e DoD](../../methodology/definition-of-done.md) e [gestão de mudanças](../../methodology/change-management.md).

A equipe desenvolve sua própria solução para o [enunciado de reservas de salas de estudo](../../project/brief.md), exclusivamente com dados sintéticos e no repositório autorizado da equipe. IA é opcional: o mesmo trabalho pode ser realizado por leitura explícita, modelagem, edição, execução e revisão humanas, sem mudar os critérios. Registrar assistência, evidências reais e limites conforme [política de IA](../../course/ai-usage-policy.md). Não publicar dados pessoais, segredos, gabaritos ou mudanças-surpresa.

## Entrega e verificação de aprendizagem

Os artefatos da saída incremental acima constituem a entrega deste encontro; preservar suas versões no repositório autorizado da equipe.

**Critérios de verificação:** M3-01 a M3-05: usar os cinco critérios canônicos completos; observar comportamento das quatro CAP, resultados positivos/negativos, regressão, independência da revisão, SHA integrado e feedback. Não exigir pipeline antes do 11. Conferir [critérios públicos dos marcos](../../project/milestones.md); registrar revisão/caminho ou link, responsável, resultado observado, limitações e feedback. Evidência planejada não é executada.

**Verificação individual formativa:** Demonstrar um critério por estado observável e explicar revisão/achado e limitação do teste associado. Registrar evidência individual apenas em ambiente autorizado; pesos, notas, rubricas e instrumentos específicos ficam na EDU-010 ([diretrizes](../../assessment/README.md)).

## Continuidade

Retomar artefatos do [encontro anterior](../09-collaboration/README.md). MVP e feedback servem de baseline para CI e evolução; rotação M3–M4. Ver [encontro seguinte](../11-ci-cd/README.md). Se dependência ou gate estiver bloqueado, registrar o motivo e solicitar decisão competente; atividade independente autorizada pode prosseguir, sem inventar resultado ou flexibilizar marco.
