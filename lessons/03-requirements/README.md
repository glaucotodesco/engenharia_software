# Encontro 03 — Engenharia de requisitos

**Planejamento EDU-007:** 3 aulas de sala + 3 de laboratório = 6 aulas; etapa M1. Aulas são unidades da carga de referência, não horas-relógio nem datas fixadas. Fundamentação ampliada, materiais completos e instrumentos avaliativos específicos serão desenvolvidos em EDU-011, EDU-012 e EDU-010, respectivamente.

**Vínculo curricular:** B-03, B-04 | OA-02, OA-03. Consulte [matriz curricular EDU-003](../../course/curriculum-mapping.md) e [plano de ensino](../../course/teaching-plan.md).

## Resultados de aprendizagem

- Classificar necessidades em requisitos funcionais, não funcionais e regras de negócio, produzindo critérios observáveis.
- Representar processo de negócio em BPMN inicial e obter decisão humana G1 sobre a intenção delimitada.

## Fundamentação e leitura orientada

[Modelo EDU-004](../../methodology/reference-model.md), seções 1, 3 e 4; [bibliografia de requisitos do PPC](../../course/syllabus.md#bibliografia-indicada-nos-ppcs) e B-03 (BPMN). R04-02 foi consultada pelo escopo público, não usar cláusulas não lidas. Também consultar [R07-01 — BPMN 2.0.2](../../references/edu-007.md).

Referências: R04-01, R04-02 no [catálogo EDU-004](../../references/edu-004.md); [fundamentação canônica](../../theory/README.md). Usar as fontes segundo natureza, nível de acesso e limitações registradas. Não confundir proposta didática com norma ou pesquisa de eficácia.

## Demonstração do professor

Professor faz entrevista simulada sobre empréstimos, identifica uma ambiguidade e demonstra um pequeno processo BPMN não relacionado a salas; estudantes distinguem necessidade e design.

## Plano de sala e laboratório

As aulas abaixo são alocações pedagógicas; adaptar sua execução ao calendário autorizado sem reduzir carga ou omitir critérios. A demonstração está incluída na sala, não constitui aula adicional.

| Aula no ambiente | Ambiente | Atividade |
|---:|---|---|
| 1 | Sala | Elicitação, stakeholders, fontes, conflitos e classificação de requisitos. |
| 2 | Sala | Qualidade de requisitos e critérios observáveis; verificação de entendimento e qualidade não funcional mensurável. |
| 3 | Sala | Noções de BPMN: participantes, eventos, atividades e decisões; demonstração e crítica de processo em outro domínio. |
| 1 | Laboratório | Simular elicitação com stakeholder autorizado; mapear necessidades das quatro CAP e dúvidas sem criar regra silenciosamente. |
| 2 | Laboratório | Redigir SPEC e REQ/AC iniciais da equipe; construir BPMN do processo selecionado e ligar necessidades ao modelo; registrar hipóteses não resolvidas. |
| 3 | Laboratório | Inspecionar visão, modelo, SPEC e critérios; obter validação do stakeholder e G1 do escopo definido, revisar/integrar documentos por PR e apresentar a Issue M1. |

## Laboratório — incremento do projeto

**Entrada e dependências:** Visão, governança e backlog do 02; professor ou stakeholder simulado disponível.

**Saída incremental:** Baseline documental M1: visão, governança, SPEC/REQ/AC iniciais, BPMN e decisão G1 registrada.

**Controle:** G1 inicial para escopo definido; G3 e pós-merge dos documentos; M1 é checkpoint, não licença automática para código. Aplicar [ciclo EDU-005](../../methodology/development-lifecycle.md), [gates e DoD](../../methodology/definition-of-done.md) e [gestão de mudanças](../../methodology/change-management.md).

A equipe desenvolve sua própria solução para o [enunciado de reservas de salas de estudo](../../project/brief.md), exclusivamente com dados sintéticos e no repositório autorizado da equipe. IA é opcional: o mesmo trabalho pode ser realizado por leitura explícita, modelagem, edição, execução e revisão humanas, sem mudar os critérios. Registrar assistência, evidências reais e limites conforme [política de IA](../../course/ai-usage-policy.md). Não publicar dados pessoais, segredos, gabaritos ou mudanças-surpresa.

## Entrega e verificação de aprendizagem

Os artefatos da saída incremental acima constituem a entrega deste encontro; preservar suas versões no repositório autorizado da equipe.

**Critérios de verificação:** M1-01 a M1-04: aplicar critérios canônicos completos. Em particular, verificar cobertura das quatro CAP, classificação, evidência de elicitação e ligação BPMN–necessidade; pendência material impede código dependente. Conferir [critérios públicos dos marcos](../../project/milestones.md); registrar revisão/caminho ou link, responsável, resultado observado, limitações e feedback. Evidência planejada não é executada.

**Verificação individual formativa:** Explicar fonte de um requisito e um AC, e percorrer decisão do BPMN; apontar uma ambiguidade que ainda bloqueia trabalho, se existir. Registrar evidência individual apenas em ambiente autorizado; pesos, notas, rubricas e instrumentos específicos ficam na EDU-010 ([diretrizes](../../assessment/README.md)).

## Continuidade

Retomar artefatos do [encontro anterior](../02-process-and-governance/README.md). Baseline M1 e dúvidas priorizadas entram na modelagem do 04; registrar rotação de papéis para o intervalo M1–M2. Ver [encontro seguinte](../04-modeling/README.md). Se dependência ou gate estiver bloqueado, registrar o motivo e solicitar decisão competente; atividade independente autorizada pode prosseguir, sem inventar resultado ou flexibilizar marco.
