# Encontro 05 — Arquitetura de software e contratos

**Planejamento EDU-007:** 2 aulas de sala + 3 de laboratório = 5 aulas; etapa M2. Aulas são unidades da carga de referência, não horas-relógio nem datas fixadas. Fundamentação ampliada, materiais completos e instrumentos avaliativos específicos serão desenvolvidos em EDU-011, EDU-012 e EDU-010, respectivamente.

**Vínculo curricular:** B-05, B-04 | OA-03, OA-04. Consulte [matriz curricular EDU-003](../../course/curriculum-mapping.md) e [plano de ensino](../../course/teaching-plan.md).

## Resultados de aprendizagem

- Comparar alternativas arquiteturais considerando riscos, qualidade, custo e limitações; registrar ADR justificável.
- Definir interfaces/contratos pertinentes e justificar um padrão de projeto adequado ou sua rejeição fundamentada.

## Fundamentação e leitura orientada

SWEBOK (R04-01), tópicos arquitetura e design; [bibliografia de Engenharia de Software do PPC B1/B2](../../course/syllabus.md#bibliografia-indicada-nos-ppcs) e [modelo EDU-004](../../methodology/reference-model.md) seção 3; B-05.

Referências: R04-01, R04-02 no [catálogo EDU-004](../../references/edu-004.md); [fundamentação canônica](../../theory/README.md). Usar as fontes segundo natureza, nível de acesso e limitações registradas. Não confundir proposta didática com norma ou pesquisa de eficácia.

## Demonstração do professor

Professor compara duas opções arquiteturais para inventário fictício e discute responsabilidades e dependências; apresenta estrutura de uma decisão ADR e a justificativa de aceitar ou rejeitar um padrão, sem impor o padrão às equipes.

## Plano de sala e laboratório

As aulas abaixo são alocações pedagógicas; adaptar sua execução ao calendário autorizado sem reduzir carga ou omitir critérios. A demonstração está incluída na sala, não constitui aula adicional.

| Aula no ambiente | Ambiente | Atividade |
|---:|---|---|
| 1 | Sala | Arquitetura, responsabilidades, coesão, acoplamento, atributos de qualidade e contratos. |
| 2 | Sala | Padrões como decisões contextualizadas, alternativas, consequências e riscos; demonstrar ADR e contrato em domínio distinto. |
| 1 | Laboratório | Analisar alternativas proporcionais ao projeto, concorrência, autorização, identidade fictícia e persistência; identificar riscos e testar viabilidade de ambiente em exercício exploratório separado. |
| 2 | Laboratório | Desenhar arquitetura própria e contratos aplicáveis, registrar ADR e justificar padrão ou rejeição; explicitar restrições de stack e setup reproduzível. |
| 3 | Laboratório | Revisar decisões frente aos modelos, CAP e riscos; consultar professor em mudança material, integrar documentação autorizada e preparar plano. |

## Laboratório — incremento do projeto

**Entrada e dependências:** Modelos do 04 e especificação revisada; recursos de laboratório autorizados.

**Saída incremental:** Arquitetura, contratos aplicáveis, ADR, riscos, evidência exploratória de ambiente e decisões pendentes.

**Controle:** G1 para intenção alterada; G2/G3 documentais, sem implementar produto antes de prontidão. Aplicar [ciclo EDU-005](../../methodology/development-lifecycle.md), [gates e DoD](../../methodology/definition-of-done.md) e [gestão de mudanças](../../methodology/change-management.md).

A equipe desenvolve sua própria solução para o [enunciado de reservas de salas de estudo](../../project/brief.md), exclusivamente com dados sintéticos e no repositório autorizado da equipe. IA é opcional: o mesmo trabalho pode ser realizado por leitura explícita, modelagem, edição, execução e revisão humanas, sem mudar os critérios. Registrar assistência, evidências reais e limites conforme [política de IA](../../course/ai-usage-policy.md). Não publicar dados pessoais, segredos, gabaritos ou mudanças-surpresa.

## Entrega e verificação de aprendizagem

Os artefatos da saída incremental acima constituem a entrega deste encontro; preservar suas versões no repositório autorizado da equipe.

**Critérios de verificação:** M2-03: alternativa e consequência justificadas, decisão de padrão não ornamental, riscos do domínio e persistência/autorização abordados; ambiente demonstrável sem exigir código de produto. Conferir [critérios públicos dos marcos](../../project/milestones.md); registrar revisão/caminho ou link, responsável, resultado observado, limitações e feedback. Evidência planejada não é executada.

**Verificação individual formativa:** Explicar trade-off de uma decisão e o que mudaria se uma premissa falhasse; mostrar vínculo com requisito. Registrar evidência individual apenas em ambiente autorizado; pesos, notas, rubricas e instrumentos específicos ficam na EDU-010 ([diretrizes](../../assessment/README.md)).

## Continuidade

Retomar artefatos do [encontro anterior](../04-modeling/README.md). Arquitetura, riscos e ambiente alimentam decomposição e G2 no 06. Ver [encontro seguinte](../06-planning/README.md). Se dependência ou gate estiver bloqueado, registrar o motivo e solicitar decisão competente; atividade independente autorizada pode prosseguir, sem inventar resultado ou flexibilizar marco.
