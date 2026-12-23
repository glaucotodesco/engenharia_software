# Encontro 08 — Verificação, validação e testes

**Planejamento EDU-007:** 2 aulas de sala + 3 de laboratório = 5 aulas; etapa M3. Aulas são unidades da carga de referência, não horas-relógio nem datas fixadas. Fundamentação ampliada, materiais completos e instrumentos avaliativos específicos serão desenvolvidos em EDU-011, EDU-012 e EDU-010, respectivamente.

**Vínculo curricular:** B-06 | OA-05. Consulte [matriz curricular EDU-003](../../course/curriculum-mapping.md) e [plano de ensino](../../course/teaching-plan.md).

## Resultados de aprendizagem

- Derivar casos positivos, negativos e limites dos AC e distinguir propósitos dos níveis de teste.
- Executar e interpretar evidências da primeira fatia, verificando comportamento e estado persistente, inclusive competição controlada por horário.

## Fundamentação e leitura orientada

SWEBOK, tópico testes (R04-01); [fluxo de colaboração EDU-005](../../methodology/collaboration-workflow.md), seção 5, e [exemplo sintético de execução](../../examples/incremental-workflow.md); B-06.

Referências: R04-01, R04-02 no [catálogo EDU-004](../../references/edu-004.md); [fundamentação canônica](../../theory/README.md). Usar as fontes segundo natureza, nível de acesso e limitações registradas. Não confundir proposta didática com norma ou pesquisa de eficácia.

## Demonstração do professor

Em estoque de sementes, professor demonstra por que teste que só verifica texto não comprova efeito de negócio; relaciona cenários a requisitos e resultados reais de ambiente de demonstração, sem entregar testes das reservas.

## Plano de sala e laboratório

As aulas abaixo são alocações pedagógicas; adaptar sua execução ao calendário autorizado sem reduzir carga ou omitir critérios. A demonstração está incluída na sala, não constitui aula adicional.

| Aula no ambiente | Ambiente | Atividade |
|---:|---|---|
| 1 | Sala | Verificação e validação; testes unitários, integração/contrato, sistema e aceitação; limites da cobertura. |
| 2 | Sala | Derivação de casos, fixtures sintéticas isoladas, esperado/observado, regressão e concorrência controlada; demonstração em sementes. |
| 1 | Laboratório | Completar a fatia consulta/reserva com base nos AC e planejar/selecionar os casos realmente necessários, sem introduzir regra unilateral. |
| 2 | Laboratório | Executar verificações positiva, negativa, limite e competição controlada em ambiente autorizado; inspecionar estado efetivo, persistência e consequências da recusa; registrar SHA e resultados reais. |
| 3 | Laboratório | Corrigir falhas no escopo autorizado, testar novamente, revisar PR e confirmar revisão integrada; registrar limitações e pendência de autorização quando aplicável. |

## Laboratório — incremento do projeto

**Entrada e dependências:** Fatia e PR do 07, AC aprovados e estratégia de testes de M2.

**Saída incremental:** CAP-01/CAP-02 verificadas no incremento integrado quando DoD atendida, testes relacionados, registros de ambiente/execução e regressão inicial.

**Controle:** Manter G1/G2 válidos; G3 independente e pós-merge; novo requisito volta à intenção. Aplicar [ciclo EDU-005](../../methodology/development-lifecycle.md), [gates e DoD](../../methodology/definition-of-done.md) e [gestão de mudanças](../../methodology/change-management.md).

A equipe desenvolve sua própria solução para o [enunciado de reservas de salas de estudo](../../project/brief.md), exclusivamente com dados sintéticos e no repositório autorizado da equipe. IA é opcional: o mesmo trabalho pode ser realizado por leitura explícita, modelagem, edição, execução e revisão humanas, sem mudar os critérios. Registrar assistência, evidências reais e limites conforme [política de IA](../../course/ai-usage-policy.md). Não publicar dados pessoais, segredos, gabaritos ou mudanças-surpresa.

## Entrega e verificação de aprendizagem

Os artefatos da saída incremental acima constituem a entrega deste encontro; preservar suas versões no repositório autorizado da equipe.

**Critérios de verificação:** M3-01 e M3-03: observar distinção de horários, confirmação válida, negação sem efeito indevido, exclusividade sob competição e persistência; resultado ligado ao SHA e AC. Se não executado, não declarar sucesso. Conferir [critérios públicos dos marcos](../../project/milestones.md); registrar revisão/caminho ou link, responsável, resultado observado, limitações e feedback. Evidência planejada não é executada.

**Verificação individual formativa:** Explicar por que um caso negativo detecta defeito que o positivo não detecta e interpretar o resultado real de uma execução. Registrar evidência individual apenas em ambiente autorizado; pesos, notas, rubricas e instrumentos específicos ficam na EDU-010 ([diretrizes](../../assessment/README.md)).

## Continuidade

Retomar artefatos do [encontro anterior](../07-spec-driven-development/README.md). Estado e contratos verificados da primeira fatia orientam CAP-03/CAP-04 e integração no 09. Ver [encontro seguinte](../09-collaboration/README.md). Se dependência ou gate estiver bloqueado, registrar o motivo e solicitar decisão competente; atividade independente autorizada pode prosseguir, sem inventar resultado ou flexibilizar marco.
