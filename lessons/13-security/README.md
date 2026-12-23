# Encontro 13 — Segurança e governança de agentes

**Planejamento EDU-007:** 3 aulas de sala + 2 de laboratório = 5 aulas; etapa M4. Aulas são unidades da carga de referência, não horas-relógio nem datas fixadas. Fundamentação ampliada, materiais completos e instrumentos avaliativos específicos serão desenvolvidos em EDU-011, EDU-012 e EDU-010, respectivamente.

**Vínculo curricular:** B-04, B-06, B-08 | OA-05, OA-06, OA-07. Consulte [matriz curricular EDU-003](../../course/curriculum-mapping.md) e [plano de ensino](../../course/teaching-plan.md).

## Resultados de aprendizagem

- Identificar e priorizar riscos proporcionais de integridade, autorização, dependências e contexto de agentes, explicando limites dos controles.
- Verificar preservação do piso, regressão da evolução e evidências para um release candidate identificado.

## Fundamentação e leitura orientada

NIST R04-11 (guia voluntário de riscos, não certificação), governança de agentes e mudanças EDU-005, política de IA e critérios M4.

Referências: R04-01, R04-11, R04-13, R04-14 no [catálogo EDU-004](../../references/edu-004.md); [fundamentação canônica](../../theory/README.md). Usar as fontes segundo natureza, nível de acesso e limitações registradas. Não confundir proposta didática com norma ou pesquisa de eficácia.

## Demonstração do professor

Professor inspeciona exemplo fictício de inventário e demonstra a distinção entre instrução ao agente, permissão técnica e revisão humana; examina uma dependência e dados sintéticos, sem acessar produção ou expor segredos.

## Plano de sala e laboratório

As aulas abaixo são alocações pedagógicas; adaptar sua execução ao calendário autorizado sem reduzir carga ou omitir critérios. A demonstração está incluída na sala, não constitui aula adicional.

| Aula no ambiente | Ambiente | Atividade |
|---:|---|---|
| 1 | Sala | Qualidade, riscos de software, integridade e autorização; distinguir controle pretendido e comprovado. |
| 2 | Sala | Riscos de dependências, segredos, contexto, permissões e resultados inventados de IA; demonstração em domínio distinto. |
| 3 | Sala | Critérios de release candidate e revisão de regressão, preparar análise de risco e decisão de entrega. |
| 1 | Laboratório | Revisar riscos do próprio projeto em ambiente autorizado, vínculo requisitos–evidências, acesso efetivo por papel, dependências, CI e contexto de agentes; priorizar correções reais; completar pendências CHG/BUG e checks sem ampliar escopo. |
| 2 | Laboratório | Conferir piso e regressão, merge autorizado e DoD pós-merge; apresentar M4 com SHA, evidências de CI, evolução, correção e risco; bloquear declaração de candidato se faltar critério obrigatório. |

## Laboratório — incremento do projeto

**Entrada e dependências:** Baseline M3, pipeline e plano 11, evidências CHG/BUG do 12 e decisões aplicáveis.

**Saída incremental:** M4: candidato integrado verificável, registro de risco e tratamento, evolução, correção, CI e matriz atualizada, ou impedimento explícito.

**Controle:** G3 e pós-merge, checks técnicos aplicáveis, autorização específica de entrega; M4 depende de todos os critérios. Aplicar [ciclo EDU-005](../../methodology/development-lifecycle.md), [gates e DoD](../../methodology/definition-of-done.md) e [gestão de mudanças](../../methodology/change-management.md).

A equipe desenvolve sua própria solução para o [enunciado de reservas de salas de estudo](../../project/brief.md), exclusivamente com dados sintéticos e no repositório autorizado da equipe. IA é opcional: o mesmo trabalho pode ser realizado por leitura explícita, modelagem, edição, execução e revisão humanas, sem mudar os critérios. Registrar assistência, evidências reais e limites conforme [política de IA](../../course/ai-usage-policy.md). Não publicar dados pessoais, segredos, gabaritos ou mudanças-surpresa.

## Entrega e verificação de aprendizagem

Os artefatos da saída incremental acima constituem a entrega deste encontro; preservar suas versões no repositório autorizado da equipe.

**Critérios de verificação:** M4-01 a M4-05: aplicar critérios completos, conferir acesso/autorização, segurança proporcional, resultados reais de CI e regressão, SHA e aprovação. Não declarar segurança de produção ou conformidade. Conferir [critérios públicos dos marcos](../../project/milestones.md); registrar revisão/caminho ou link, responsável, resultado observado, limitações e feedback. Evidência planejada não é executada.

**Verificação individual formativa:** Explicar um risco, o controle e os limites do resultado observado, e justificar a decisão de aceitar/devolver a revisão. Registrar evidência individual apenas em ambiente autorizado; pesos, notas, rubricas e instrumentos específicos ficam na EDU-010 ([diretrizes](../../assessment/README.md)).

## Continuidade

Retomar artefatos do [encontro anterior](../12-software-evolution/README.md). Candidato M4 e pendências tratáveis orientam auditoria e operação do 14; rotação M4–M5. Ver [encontro seguinte](../14-audit-and-release/README.md). Se dependência ou gate estiver bloqueado, registrar o motivo e solicitar decisão competente; atividade independente autorizada pode prosseguir, sem inventar resultado ou flexibilizar marco.
