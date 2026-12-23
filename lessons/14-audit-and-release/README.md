# Encontro 14 — Auditoria e entrega de software

**Planejamento EDU-007:** 2 aulas de sala + 3 de laboratório = 5 aulas; etapa M5. Aulas são unidades da carga de referência, não horas-relógio nem datas fixadas. Fundamentação ampliada, materiais completos e instrumentos avaliativos específicos serão desenvolvidos em EDU-011, EDU-012 e EDU-010, respectivamente.

**Vínculo curricular:** B-04, B-07 | OA-06, OA-07. Consulte [matriz curricular EDU-003](../../course/curriculum-mapping.md) e [plano de ensino](../../course/teaching-plan.md).

## Resultados de aprendizagem

- Auditar rastreabilidade direta e inversa entre requisitos, modelos, tarefas, testes e revisões; apontar lacunas impeditivas.
- Preparar e demonstrar operação e reversão em ambiente autorizado, sem tratar publicação como autorização automática.

## Fundamentação e leitura orientada

B-07, SWEBOK tópicos operação/configuração/qualidade, DoD pós-merge, colaboração e gestão de exceções; M5-01 e M5-02.

Referências: R04-01, R04-05, R04-11 no [catálogo EDU-004](../../references/edu-004.md); [fundamentação canônica](../../theory/README.md). Usar as fontes segundo natureza, nível de acesso e limitações registradas. Não confundir proposta didática com norma ou pesquisa de eficácia.

## Demonstração do professor

Professor apresenta um pacote fictício de evidências de biblioteca com vínculo ausente e ensaia instruções de execução/reversão em ambiente local descartável autorizado; não publica artefato externo.

## Plano de sala e laboratório

As aulas abaixo são alocações pedagógicas; adaptar sua execução ao calendário autorizado sem reduzir carga ou omitir critérios. A demonstração está incluída na sala, não constitui aula adicional.

| Aula no ambiente | Ambiente | Atividade |
|---:|---|---|
| 1 | Sala | Auditoria de rastreabilidade, versão e evidências; amostragem não substitui prova de todos os critérios obrigatórios. |
| 2 | Sala | Implantação, operação, dados sintéticos, recuperação e rollback; demonstração em ambiente seguro, explicar diferença entre plano e execução. |
| 1 | Laboratório | Realizar auditoria por pares autorizados, preferencialmente cruzada quando permitido, conferir cobertura CAP/REQ/AC, modelos, tarefas, PRs, TEST e resultados na revisão; registrar achados e responsáveis. |
| 2 | Laboratório | Preparar instruções reproduzíveis de setup, dados, execução, teste, retorno seguro e autorização; ensaiar implantação/demonstração e reversão somente em ambiente autorizado, registrar o que não foi exercitado. |
| 3 | Laboratório | Resolver impeditivos no fluxo normal com regressão e revisão, atualizar matriz e pacote de entrega, conferir revisão e planejar demonstração do 15; não criar novo recurso grande. |

## Laboratório — incremento do projeto

**Entrada e dependências:** Release candidate de M4 identificado, plano de implantação e acessos de demonstração autorizados.

**Saída incremental:** Relatório de auditoria, rastreabilidade conferida, instruções operacionais e reversão, evidência de ensaio autorizado e release final preparada, com pendências.

**Controle:** G2/G3 e pós-merge nas correções, deploy/rollback só com autorização; não declarar release final antes de M5. Aplicar [ciclo EDU-005](../../methodology/development-lifecycle.md), [gates e DoD](../../methodology/definition-of-done.md) e [gestão de mudanças](../../methodology/change-management.md).

A equipe desenvolve sua própria solução para o [enunciado de reservas de salas de estudo](../../project/brief.md), exclusivamente com dados sintéticos e no repositório autorizado da equipe. IA é opcional: o mesmo trabalho pode ser realizado por leitura explícita, modelagem, edição, execução e revisão humanas, sem mudar os critérios. Registrar assistência, evidências reais e limites conforme [política de IA](../../course/ai-usage-policy.md). Não publicar dados pessoais, segredos, gabaritos ou mudanças-surpresa.

## Entrega e verificação de aprendizagem

Os artefatos da saída incremental acima constituem a entrega deste encontro; preservar suas versões no repositório autorizado da equipe.

**Critérios de verificação:** M5-01 e M5-02: trilhas rastreáveis, revisão testada, execução reproduzível, resultado real e limitações do rollback, tratamento de lacunas; G3 e DoD verificáveis para qualquer correção. Conferir [critérios públicos dos marcos](../../project/milestones.md); registrar revisão/caminho ou link, responsável, resultado observado, limitações e feedback. Evidência planejada não é executada.

**Verificação individual formativa:** Encontrar um teste partindo de requisito e retornar do PR ao critério; explicar como recuperar ambiente sem usar segredo ou chat privado. Registrar evidência individual apenas em ambiente autorizado; pesos, notas, rubricas e instrumentos específicos ficam na EDU-010 ([diretrizes](../../assessment/README.md)).

## Continuidade

Retomar artefatos do [encontro anterior](../13-security/README.md). Pacote auditado e revisão candidata sustentam demonstração e defesa do 15. Ver [encontro seguinte](../15-final-presentation/README.md). Se dependência ou gate estiver bloqueado, registrar o motivo e solicitar decisão competente; atividade independente autorizada pode prosseguir, sem inventar resultado ou flexibilizar marco.
