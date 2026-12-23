# Encontro 12 — Manutenção e evolução de software

**Planejamento EDU-007:** 3 aulas de sala + 3 de laboratório = 6 aulas; etapa M4. Aulas são unidades da carga de referência, não horas-relógio nem datas fixadas. Fundamentação ampliada, materiais completos e instrumentos avaliativos específicos serão desenvolvidos em EDU-011, EDU-012 e EDU-010, respectivamente.

**Vínculo curricular:** B-08, B-06 | OA-02, OA-06. Consulte [matriz curricular EDU-003](../../course/curriculum-mapping.md) e [plano de ensino](../../course/teaching-plan.md).

## Resultados de aprendizagem

- Diferenciar evolução funcional que muda intenção de manutenção corretiva que restaura comportamento aprovado.
- Conduzir CHG e BUG separadamente, com impacto, revisão de intenção quando aplicável, evidências antes/depois e regressão.

## Fundamentação e leitura orientada

Gestão de mudanças EDU-005; [modelo EDU-004](../../methodology/reference-model.md), seções 3 e 4; SWEBOK tópico manutenção; B-08.

Referências: R04-01, R04-02, R04-04 no [catálogo EDU-004](../../references/edu-004.md); [fundamentação canônica](../../theory/README.md). Usar as fontes segundo natureza, nível de acesso e limitações registradas. Não confundir proposta didática com norma ou pesquisa de eficácia.

## Demonstração do professor

Usar [exemplo sintético de sementes já existente](../../examples/incremental-workflow.md): comparar uma solicitação de nova regra com uma violação de regra aprovada; identificar a diferença nas evidências e aprovações sem revelar mudança-surpresa do projeto.

## Plano de sala e laboratório

As aulas abaixo são alocações pedagógicas; adaptar sua execução ao calendário autorizado sem reduzir carga ou omitir critérios. A demonstração está incluída na sala, não constitui aula adicional.

| Aula no ambiente | Ambiente | Atividade |
|---:|---|---|
| 1 | Sala | Manutenção evolutiva e corretiva; decisão de classificação, impacto e riscos. |
| 2 | Sala | Mudança versionada: CHG, revisão SPEC/modelos/AC, G1/G2, teste e regressão; demonstrar em outro domínio. |
| 3 | Sala | Correção de defeito, reprodução e evidência antes/depois; distinguir ajuste de expectativa indevido e revisão de intenção. |
| 1 | Laboratório | Receber apenas a alteração funcional autorizada e comunicada pelo professor quando apropriado; registrar CHG, analisar impacto e atualizar intenção/documentos por PR antes de implementar. Em paralelo, identificar e reproduzir defeito no cenário autorizado, registrar BUG; se inexistente, solicitar atividade corretiva sintética controlada. |
| 2 | Laboratório | Executar pequenas tarefas autorizadas separando evolução de correção; registrar resultado observável novo e reprodução antes/depois; preservar o piso do MVP e não alterar AC para mascarar falhas. |
| 3 | Laboratório | Executar regressão e checks pertinentes, revisar PRs e verificar integração quando autorizada; registrar rastreabilidade revisada, pendências e riscos a tratar no 13. |

## Laboratório — incremento do projeto

**Entrada e dependências:** MVP M3 e pipeline/plano do 11; mudança funcional liberada pelo professor e defeito identificado ou exercício autorizado, sem presumir conteúdo reservado.

**Saída incremental:** CHG e BUG distintos com decisões, SPEC/AC revisados quando necessário, revisão, evidências reais antes/depois e regressão; integração ou pendências rastreadas.

**Controle:** CHG exige G1 antes de código; BUG mantém G1 válida salvo descoberta de ambiguidade; ambos passam G2/G3, checks e pós-merge. Aplicar [ciclo EDU-005](../../methodology/development-lifecycle.md), [gates e DoD](../../methodology/definition-of-done.md) e [gestão de mudanças](../../methodology/change-management.md).

A equipe desenvolve sua própria solução para o [enunciado de reservas de salas de estudo](../../project/brief.md), exclusivamente com dados sintéticos e no repositório autorizado da equipe. IA é opcional: o mesmo trabalho pode ser realizado por leitura explícita, modelagem, edição, execução e revisão humanas, sem mudar os critérios. Registrar assistência, evidências reais e limites conforme [política de IA](../../course/ai-usage-policy.md). Não publicar dados pessoais, segredos, gabaritos ou mudanças-surpresa.

## Entrega e verificação de aprendizagem

Os artefatos da saída incremental acima constituem a entrega deste encontro; preservar suas versões no repositório autorizado da equipe.

**Critérios de verificação:** M4-02 e M4-03: diferença de comportamento autorizada para CHG, esperado aprovado preservado para BUG, G1 quando muda intenção, G2/G3 e pós-merge, matriz e regressão; concluir pendências até M4. Conferir [critérios públicos dos marcos](../../project/milestones.md); registrar revisão/caminho ou link, responsável, resultado observado, limitações e feedback. Evidência planejada não é executada.

**Verificação individual formativa:** Classificar duas ocorrências e justificar por evidência e intenção; localizar decisão e teste sem divulgar conteúdo reservado. Registrar evidência individual apenas em ambiente autorizado; pesos, notas, rubricas e instrumentos específicos ficam na EDU-010 ([diretrizes](../../assessment/README.md)).

## Continuidade

Retomar artefatos do [encontro anterior](../11-ci-cd/README.md). Resultados e riscos CHG/BUG entram na revisão de segurança e release candidate do 13. Ver [encontro seguinte](../13-security/README.md). Se dependência ou gate estiver bloqueado, registrar o motivo e solicitar decisão competente; atividade independente autorizada pode prosseguir, sem inventar resultado ou flexibilizar marco.
