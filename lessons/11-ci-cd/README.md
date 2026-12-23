# Encontro 11 — Integração e entrega contínua

**Planejamento EDU-007:** 2 aulas de sala + 3 de laboratório = 5 aulas; etapa M4. Aulas são unidades da carga de referência, não horas-relógio nem datas fixadas. Fundamentação ampliada, materiais completos e instrumentos avaliativos específicos serão desenvolvidos em EDU-011, EDU-012 e EDU-010, respectivamente.

**Vínculo curricular:** B-06, B-07 | OA-05, OA-06. Consulte [matriz curricular EDU-003](../../course/curriculum-mapping.md) e [plano de ensino](../../course/teaching-plan.md).

## Resultados de aprendizagem

- Distinguir integração contínua, entrega e implantação, explicando condições de quality gates.
- Configurar e demonstrar automação de build/teste do produto em ambiente autorizado, vinculando resultado real a uma revisão e planejando implantação/reversão.

## Fundamentação e leitura orientada

B-07 no registro curricular; SWEBOK tópicos de operação/configuração, processo e qualidade; fluxo de colaboração, seção 5; plano de ambiente da EDU-006.

Referências: R04-01, R04-04, R04-05 no [catálogo EDU-004](../../references/edu-004.md); [fundamentação canônica](../../theory/README.md). Usar as fontes segundo natureza, nível de acesso e limitações registradas. Não confundir proposta didática com norma ou pesquisa de eficácia.

## Demonstração do professor

Professor demonstra pipeline mínimo em exemplo fictício de catálogo bibliotecário, interpreta execução bem-sucedida e falha observada e explica diferenças entre CI e deploy; material executável completo será preparado na EDU-012.

## Plano de sala e laboratório

As aulas abaixo são alocações pedagógicas; adaptar sua execução ao calendário autorizado sem reduzir carga ou omitir critérios. A demonstração está incluída na sala, não constitui aula adicional.

| Aula no ambiente | Ambiente | Atividade |
|---:|---|---|
| 1 | Sala | CI, entrega contínua, implantação, ambientes e artefatos versionados; configurar checks conforme acesso autorizado. |
| 2 | Sala | Demonstração em exemplo distinto de execução, falha e rastreabilidade do SHA; discutir autorização, rollback e segredos. |
| 1 | Laboratório | Revisar baseline M3, comandos reproduzíveis de build/teste e dependências, autorização de ambiente e credenciais; abrir tarefa de automação com G2. |
| 2 | Laboratório | Configurar pipeline proporcional e executar verificações em ambiente autorizado; conferir saída real e revisão, corrigir falhas mediante PR, sem burlar controles. |
| 3 | Laboratório | Documentar plano de implantação/reversão (ambiente, configuração sanitizada, verificação e responsáveis), revisar e integrar automação se DoD satisfeita; registrar incidente/limitação e alternativa autorizada. |

## Laboratório — incremento do projeto

**Entrada e dependências:** MVP M3 identificado, setup e comandos de teste, recurso autorizado de CI e revisor independente.

**Saída incremental:** Pipeline versionado, execução real de build/teste e evidências vinculadas ao SHA, plano de implantação/reversão; ambiente de produção não utilizado.

**Controle:** G2, G3, checks aplicáveis e pós-merge; deploy exige autorização específica. Aplicar [ciclo EDU-005](../../methodology/development-lifecycle.md), [gates e DoD](../../methodology/definition-of-done.md) e [gestão de mudanças](../../methodology/change-management.md).

A equipe desenvolve sua própria solução para o [enunciado de reservas de salas de estudo](../../project/brief.md), exclusivamente com dados sintéticos e no repositório autorizado da equipe. IA é opcional: o mesmo trabalho pode ser realizado por leitura explícita, modelagem, edição, execução e revisão humanas, sem mudar os critérios. Registrar assistência, evidências reais e limites conforme [política de IA](../../course/ai-usage-policy.md). Não publicar dados pessoais, segredos, gabaritos ou mudanças-surpresa.

## Entrega e verificação de aprendizagem

Os artefatos da saída incremental acima constituem a entrega deste encontro; preservar suas versões no repositório autorizado da equipe.

**Critérios de verificação:** M4-01: verificar comandos reproduzíveis, resultado real, reação a falha e plano de implantação; não marcar check ausente como satisfatório; revalidar mudanças posteriores. Conferir [critérios públicos dos marcos](../../project/milestones.md); registrar revisão/caminho ou link, responsável, resultado observado, limitações e feedback. Evidência planejada não é executada.

**Verificação individual formativa:** Interpretar uma execução ou falha real e explicar diferença entre integrar, entregar e implantar; localizar SHA. Registrar evidência individual apenas em ambiente autorizado; pesos, notas, rubricas e instrumentos específicos ficam na EDU-010 ([diretrizes](../../assessment/README.md)).

## Continuidade

Retomar artefatos do [encontro anterior](../10-code-review/README.md). Pipeline e baseline do MVP sustentam CHG e BUG no 12. Ver [encontro seguinte](../12-software-evolution/README.md). Se dependência ou gate estiver bloqueado, registrar o motivo e solicitar decisão competente; atividade independente autorizada pode prosseguir, sem inventar resultado ou flexibilizar marco.
