# Encontro 07 — Desenvolvimento orientado por especificações

**Planejamento EDU-007:** 3 aulas de sala + 2 de laboratório = 5 aulas; etapa M3. Aulas são unidades da carga de referência, não horas-relógio nem datas fixadas. Fundamentação ampliada, materiais completos e instrumentos avaliativos específicos serão desenvolvidos em EDU-011, EDU-012 e EDU-010, respectivamente.

**Vínculo curricular:** B-01, B-04 | OA-04, OA-05. Consulte [matriz curricular EDU-003](../../course/curriculum-mapping.md) e [plano de ensino](../../course/teaching-plan.md).

## Resultados de aprendizagem

- Executar tarefa autorizada a partir da SPEC e da revisão-base, com assistência opcional de IA ou manualmente.
- Demonstrar uma fatia executável e explicar a distinção entre protótipo exploratório e incremento integrado.

## Fundamentação e leitura orientada

[Modelo EDU-004](../../methodology/reference-model.md), seções 1, 4 e 5; ciclo e protocolo de agentes EDU-005; R04-08/09 têm recortes e resultados não generalizáveis, R04-12 é documentação técnica opcional.

Referências: R04-01, R04-03, R04-08, R04-09, R04-12 no [catálogo EDU-004](../../references/edu-004.md); [fundamentação canônica](../../theory/README.md). Usar as fontes segundo natureza, nível de acesso e limitações registradas. Não confundir proposta didática com norma ou pesquisa de eficácia.

## Demonstração do professor

Em inventário de sementes, professor percorre contexto/TASK, plano, alteração pequena, teste e revisão; demonstra a leitura explícita dos artefatos sem depender de ferramenta comercial. Protótipo é identificado como exploratório.

## Plano de sala e laboratório

As aulas abaixo são alocações pedagógicas; adaptar sua execução ao calendário autorizado sem reduzir carga ou omitir critérios. A demonstração está incluída na sala, não constitui aula adicional.

| Aula no ambiente | Ambiente | Atividade |
|---:|---|---|
| 1 | Sala | Prototipagem, feedback, intenção aprovada e diferenças entre SDD, TDD e BDD. |
| 2 | Sala | Demonstrar execução de uma tarefa em domínio distinto; comparar caminho manual e assistência opcional. |
| 3 | Sala | Inspecionar limites da evidência, dependência de contexto e autorização; discutir mudanças que exigem retornar a G1/G2. |
| 1 | Laboratório | Conferir G2 e base integrada de M2, contexto e escopo; desenvolver a primeira parte executável da fatia de consulta/reserva, com teste inicial real e dados sintéticos; limitar complexidade e não inferir regra ausente. |
| 2 | Laboratório | Inspecionar diff/testes, documentar demonstração e feedback, abrir PR com evidências (rascunho se incompleto); solicitar revisão e integrar somente após satisfazer os critérios pré-merge; conferir a DoD pós-merge. |

## Laboratório — incremento do projeto

**Entrada e dependências:** M2 e primeiras TASK prontas, setup conferido e revisor disponível. Sem G1/G2 válidos, trabalhar apenas em documentação ou exploração autorizada, não código do produto dependente.

**Saída incremental:** Primeira fatia executável em revisão candidata, TASK, commits, PR e teste inicial, feedback e próximos passos; main só muda por PR aprovado.

**Controle:** G2 antes de executar, G3 antes de integrar, confirmação pós-merge se integrada. Aplicar [ciclo EDU-005](../../methodology/development-lifecycle.md), [gates e DoD](../../methodology/definition-of-done.md) e [gestão de mudanças](../../methodology/change-management.md).

A equipe desenvolve sua própria solução para o [enunciado de reservas de salas de estudo](../../project/brief.md), exclusivamente com dados sintéticos e no repositório autorizado da equipe. IA é opcional: o mesmo trabalho pode ser realizado por leitura explícita, modelagem, edição, execução e revisão humanas, sem mudar os critérios. Registrar assistência, evidências reais e limites conforme [política de IA](../../course/ai-usage-policy.md). Não publicar dados pessoais, segredos, gabaritos ou mudanças-surpresa.

## Entrega e verificação de aprendizagem

Os artefatos da saída incremental acima constituem a entrega deste encontro; preservar suas versões no repositório autorizado da equipe.

**Critérios de verificação:** Contribui para M3-01, M3-04 e M3-05: rastreabilidade entre tarefa, critério e alteração, execução real na revisão registrada, escopo restrito e distinção explícita de protótipo/incremento. A fatia será completada no 08. Conferir [critérios públicos dos marcos](../../project/milestones.md); registrar revisão/caminho ou link, responsável, resultado observado, limitações e feedback. Evidência planejada não é executada.

**Verificação individual formativa:** Localizar SPEC e TASK e explicar uma alteração que atende ao critério, o teste executado e o limite da demonstração. Registrar evidência individual apenas em ambiente autorizado; pesos, notas, rubricas e instrumentos específicos ficam na EDU-010 ([diretrizes](../../assessment/README.md)).

## Continuidade

Retomar artefatos do [encontro anterior](../06-planning/README.md). Fatia e casos pendentes sustentam verificação do 08. Ver [encontro seguinte](../08-testing/README.md). Se dependência ou gate estiver bloqueado, registrar o motivo e solicitar decisão competente; atividade independente autorizada pode prosseguir, sem inventar resultado ou flexibilizar marco.
