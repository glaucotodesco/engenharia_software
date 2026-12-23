# Encontro 04 — Modelagem e especificação de software

**Planejamento EDU-007:** 3 aulas de sala + 2 de laboratório = 5 aulas; etapa M2. Aulas são unidades da carga de referência, não horas-relógio nem datas fixadas. Fundamentação ampliada, materiais completos e instrumentos avaliativos específicos serão desenvolvidos em EDU-011, EDU-012 e EDU-010, respectivamente.

**Vínculo curricular:** B-02, B-03 | OA-03. Consulte [matriz curricular EDU-003](../../course/curriculum-mapping.md) e [plano de ensino](../../course/teaching-plan.md).

## Resultados de aprendizagem

- Produzir representações UML nas visões estrutural, comportamental e de interação, conectadas aos requisitos.
- Revisar BPMN e demonstrar consistência entre modelos distintos, identificando lacunas de intenção.

## Fundamentação e leitura orientada

B-02 e B-03 no registro EDU-003; Bezerra, Princípios de análise e projeto de sistema com UML, na [bibliografia indicada no PPC](../../course/syllabus.md#bibliografia-indicada-nos-ppcs); [modelo EDU-004](../../methodology/reference-model.md) seção 1. A referência bibliográfica não implica leitura integral. Consultar [R07-01 e R07-02 — BPMN 2.0.2 e UML 2.5.1](../../references/edu-007.md).

Referências: R04-01, R04-02 no [catálogo EDU-004](../../references/edu-004.md); [fundamentação canônica](../../theory/README.md). Usar as fontes segundo natureza, nível de acesso e limitações registradas. Não confundir proposta didática com norma ou pesquisa de eficácia.

## Demonstração do professor

Em catálogo de livros fictício, demonstrar como estrutura, comportamento e sequência oferecem perspectivas complementares; comparar com processo BPMN sem entregar diagrama do projeto avaliado.

## Plano de sala e laboratório

As aulas abaixo são alocações pedagógicas; adaptar sua execução ao calendário autorizado sem reduzir carga ou omitir critérios. A demonstração está incluída na sala, não constitui aula adicional.

| Aula no ambiente | Ambiente | Atividade |
|---:|---|---|
| 1 | Sala | BPMN: fronteira do processo, atores e eventos; diferenciar processo de negócio de implementação. |
| 2 | Sala | UML estrutural (classes e relações) e comportamental (casos de uso/atividade/estado pertinentes). |
| 3 | Sala | UML de interação (sequência), correspondência entre visões e inspeção de consistência; demonstração em biblioteca. |
| 1 | Laboratório | Revisar BPMN e produzir/refinar modelos UML das três visões para as CAP, vincular elementos aos REQ/AC; dividir trabalho sem fragmentar o produto. |
| 2 | Laboratório | Inspecionar consistência de fluxo, conceitos e mensagens com as regras negociadas; registrar discrepâncias, revisar intenção por G1 se necessário e abrir/revisar PR documental. |

## Laboratório — incremento do projeto

**Entrada e dependências:** M1 registrado, REQ/AC e BPMN iniciais, questões de negócio e rotatividade registrada.

**Saída incremental:** BPMN revisado, três representações UML próprias, vínculos requisito–modelo e registro de dúvidas/resolução.

**Controle:** G1 revalidado se intenção mudar; G2/G3 documentais e pós-merge. Aplicar [ciclo EDU-005](../../methodology/development-lifecycle.md), [gates e DoD](../../methodology/definition-of-done.md) e [gestão de mudanças](../../methodology/change-management.md).

A equipe desenvolve sua própria solução para o [enunciado de reservas de salas de estudo](../../project/brief.md), exclusivamente com dados sintéticos e no repositório autorizado da equipe. IA é opcional: o mesmo trabalho pode ser realizado por leitura explícita, modelagem, edição, execução e revisão humanas, sem mudar os critérios. Registrar assistência, evidências reais e limites conforme [política de IA](../../course/ai-usage-policy.md). Não publicar dados pessoais, segredos, gabaritos ou mudanças-surpresa.

## Entrega e verificação de aprendizagem

Os artefatos da saída incremental acima constituem a entrega deste encontro; preservar suas versões no repositório autorizado da equipe.

**Critérios de verificação:** M2-01 e M2-02: três visões distinguíveis, ao menos um vínculo examinável de cada visão a requisito e coerência entre elas; modelos refletem regras aprovadas, não código ou algoritmo imposto. Conferir [critérios públicos dos marcos](../../project/milestones.md); registrar revisão/caminho ou link, responsável, resultado observado, limitações e feedback. Evidência planejada não é executada.

**Verificação individual formativa:** Escolher um elemento de cada visão e justificar o que expressa; apontar impacto de uma discrepância sem modificar requisito unilateralmente. Registrar evidência individual apenas em ambiente autorizado; pesos, notas, rubricas e instrumentos específicos ficam na EDU-010 ([diretrizes](../../assessment/README.md)).

## Continuidade

Retomar artefatos do [encontro anterior](../03-requirements/README.md). Modelos e riscos orientam decisões de arquitetura no 05. Ver [encontro seguinte](../05-architecture/README.md). Se dependência ou gate estiver bloqueado, registrar o motivo e solicitar decisão competente; atividade independente autorizada pode prosseguir, sem inventar resultado ou flexibilizar marco.
