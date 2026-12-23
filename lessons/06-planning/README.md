# Encontro 06 — Planejamento e decomposição de tarefas

**Planejamento EDU-007:** 3 aulas de sala + 3 de laboratório = 6 aulas; etapa M2. Aulas são unidades da carga de referência, não horas-relógio nem datas fixadas. Fundamentação ampliada, materiais completos e instrumentos avaliativos específicos serão desenvolvidos em EDU-011, EDU-012 e EDU-010, respectivamente.

**Vínculo curricular:** B-04, B-09 | OA-04. Consulte [matriz curricular EDU-003](../../course/curriculum-mapping.md) e [plano de ensino](../../course/teaching-plan.md).

## Resultados de aprendizagem

- Decompor especificações em tarefas verificáveis com dependências, estimativa e estratégia de teste.
- Construir matriz de rastreabilidade e aplicar G2 às primeiras tarefas executáveis, explicando o que não está pronto.

## Fundamentação e leitura orientada

Ciclo EDU-005, estados e artefatos; DoR/DoD; [templates de tarefa e rastreabilidade](../../templates/README.md); viabilidade do projeto, limite de 10 aulas de laboratório do MVP.

Referências: R04-01, R04-04, R04-05 no [catálogo EDU-004](../../references/edu-004.md); [fundamentação canônica](../../theory/README.md). Usar as fontes segundo natureza, nível de acesso e limitações registradas. Não confundir proposta didática com norma ou pesquisa de eficácia.

## Demonstração do professor

Professor decompõe um objetivo de empréstimo fictício em fatias verificáveis e mostra uma tarefa bloqueada por critério ambíguo; compara evidência planejada e executada sem simular sucesso.

## Plano de sala e laboratório

As aulas abaixo são alocações pedagógicas; adaptar sua execução ao calendário autorizado sem reduzir carga ou omitir critérios. A demonstração está incluída na sala, não constitui aula adicional.

| Aula no ambiente | Ambiente | Atividade |
|---:|---|---|
| 1 | Sala | Backlog, priorização, dependências, risco, estimativa e capacidade disponível. |
| 2 | Sala | Rastreabilidade e estratégia de teste: caso positivo, negativo, limites e regressão; distinguir critérios de aceitação de DoD. |
| 3 | Sala | G2, pronto versus bloqueado; demonstrar plano e inspeção de rastreabilidade em outro domínio. |
| 1 | Laboratório | Finalizar SPEC/decisões bloqueantes das CAP com G1 e conferir instalação/execução do ambiente; estimar trabalho e reservar margem para revisão. |
| 2 | Laboratório | Dividir MVP em fatias (consulta/reserva primeiro), vincular REQ/AC, modelos/ADR, TASK/Issue e TEST planejado; ordenar dependências e atribuir revisor elegível. |
| 3 | Laboratório | Inspecionar viabilidade do plano e autorizar G2 das primeiras tarefas quando todos os requisitos forem atendidos; revisar/integrar baseline de M2, apresentar artefatos e registrar pendências. |

## Laboratório — incremento do projeto

**Entrada e dependências:** M1 e modelos/ADR dos 04–05; capacidade do laboratório, ambiente e restrições confirmáveis.

**Saída incremental:** M2: SPEC refinada, modelos, ADR/contratos, backlog, estimativas, matriz, estratégia de teste e G2 de tarefas iniciais.

**Controle:** G1 válido, G2 explícito para cada tarefa inicial, G3 documental/pós-merge; M2 não autoriza automaticamente tarefas futuras. Aplicar [ciclo EDU-005](../../methodology/development-lifecycle.md), [gates e DoD](../../methodology/definition-of-done.md) e [gestão de mudanças](../../methodology/change-management.md).

A equipe desenvolve sua própria solução para o [enunciado de reservas de salas de estudo](../../project/brief.md), exclusivamente com dados sintéticos e no repositório autorizado da equipe. IA é opcional: o mesmo trabalho pode ser realizado por leitura explícita, modelagem, edição, execução e revisão humanas, sem mudar os critérios. Registrar assistência, evidências reais e limites conforme [política de IA](../../course/ai-usage-policy.md). Não publicar dados pessoais, segredos, gabaritos ou mudanças-surpresa.

## Entrega e verificação de aprendizagem

Os artefatos da saída incremental acima constituem a entrega deste encontro; preservar suas versões no repositório autorizado da equipe.

**Critérios de verificação:** M2-01 a M2-05: verificar todos no documento canônico; 4 CAP cobertas; dependências e decisões bloqueantes tratadas; primeira fatia autorizada somente após documentação integrada; testes futuros explicitamente planejados. Conferir [critérios públicos dos marcos](../../project/milestones.md); registrar revisão/caminho ou link, responsável, resultado observado, limitações e feedback. Evidência planejada não é executada.

**Verificação individual formativa:** Rastrear uma tarefa até necessidade e critério, explicar dependência e distinguir teste planejado de evidência real. Registrar evidência individual apenas em ambiente autorizado; pesos, notas, rubricas e instrumentos específicos ficam na EDU-010 ([diretrizes](../../assessment/README.md)).

## Continuidade

Retomar artefatos do [encontro anterior](../05-architecture/README.md). G2 das primeiras tarefas, revisão-base e ambiente prontos para construção do 07; rotação M2–M3. Ver [encontro seguinte](../07-spec-driven-development/README.md). Se dependência ou gate estiver bloqueado, registrar o motivo e solicitar decisão competente; atividade independente autorizada pode prosseguir, sem inventar resultado ou flexibilizar marco.
