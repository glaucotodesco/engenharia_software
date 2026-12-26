# Marcos do projeto — critérios públicos de acompanhamento (EDU-006)

Os cinco marcos abaixo especializam os checkpoints já aprovados no [cronograma de 15 encontros](../course/schedule.md) para o projeto de [reservas de salas de estudo](brief.md). Não são novos encontros, uma fórmula de nota ou cinco projetos distintos. Cada equipe mantém o mesmo produto e repositório, preserva histórico e reaproveita os artefatos aprovados. Os pesos e instrumentos de referência estão na [EDU-010](../assessment/README.md); sua aplicação depende da oferta.

## Regras comuns de passagem

- Registrar uma Issue de marco M1–M5 no repositório da equipe com revisão da disciplina, SHA da main, contribuições reais, responsáveis em rotação, referências a artefatos, evidências, demonstração/inspeção e feedback. Não confundir Issue de marco com tarefa ou Issue EDU da disciplina.
- Para tarefas documentais e de implementação, seguir [ciclo incremental](../methodology/development-lifecycle.md), [G1/G2/G3 e DoD pós-merge](../methodology/definition-of-done.md). O checkpoint não substitui os gates; só contar como concluídas tarefas verificadas na main. A aprovação de M1/M2 não autoriza execução de tarefa que ainda não passou G2.
- Professor/avaliador autorizado verifica resultados públicos; stakeholders simulados confirmam intenção e feedback; revisor humano independente verifica PRs e evidências. A avaliação de aprendizagem individual não depende do uso de IA, fornecedor, número de commits ou volume de código.
- Evidência é observável e recuperável: link/path e versão, revisão-base, responsável, critérios aplicáveis, resultado real (inclusive falha/não executado), estado e decisão. Em software, registrar dados fictícios/precondições, procedimento, esperado e observado, ambiente, revisão testada e vínculo a REQ/AC. O professor pode solicitar repetição ou explicação de qualquer demonstração.
- Se falhar um critério do marco, documentar diferença, causa, responsáveis, dependências, impacto, ação e decisão do professor; não afirmar marco atendido nem dispensar gate técnico. Priorizar recuperação do piso de escopo; trabalho independente autorizado pode continuar. Não criar encontro adicional nem mover marcos silenciosamente.

## Visão cumulativa

| Marco | Encontro | Entrega cumulativa | Dependência |
|---|---:|---|---|
| M1 — Concepção | 3 | Contexto, visão, governança, intenção inicial e BPMN inicial | Enunciado aprovado |
| M2 — Planejamento | 6 | M1 revisado, modelos, arquitetura, contratos, backlog, SPEC e matriz de rastreabilidade | M1 e G1 pertinentes |
| M3 — MVP | 10 | Produto funcional com CAP-01 a CAP-04, integrado, verificações e revisões | M2; G2 por tarefa |
| M4 — Release candidate | 13 | MVP preservado/evoluído, mudança funcional, correção, pipeline, análise de risco e regressão | M3 e intenção da evolução aprovada |
| M5 — Release final | 15 | Release verificável, operação, auditoria, demonstração, defesa e retrospectiva | M4 validado e pendências tratadas |

### M1 — Concepção (encontros 01–03)

**Entrada:** problema e fronteira públicos (CAP-01 a CAP-04), políticas e procedimentos aprovados. Não se exige aplicativo executável.

| Critério público | Evidência/verificação |
|---|---|
| M1-01 — Contexto e processo | Visão com problema, objetivos, stakeholders, hipóteses e não escopo; comparar espiral, prototipagem e agilidade e justificar abordagem incremental; verificar coerência com o enunciado. |
| M1-02 — Governança e colaboração | Repo de equipe inicializado autorizado, versionamento, backlog inicial, papéis/revisor elegível, instruções, regras de PR/privacidade e DoD; evidenciar registro inicial e pelo menos revisão documental pertinente. |
| M1-03 — Intenção e requisitos iniciais | Elicitação/simulação registrada, necessidades das CAP-01 a CAP-04 relacionadas a REQ/AC iniciais, requisitos funcionais/não funcionais e ambiguidades registradas; verificar interpretação e decisão G1 para o escopo definido. Não autorizar funcionalidade dependente de hipótese não resolvida. |
| M1-04 — Processo de negócio | BPMN inicial de processo relevante, validado com stakeholder; participantes, eventos/decisões e vínculo com necessidades explicados, sem exigir diagrama completo da solução. |

**Saída:** baseline documental integrada, decisão inicial G1 e backlog de investigação/planejamento. Próximo ciclo pode refinar requisitos sem apagar histórico. Objetivos: OA-01, OA-02, OA-03, OA-04.

### M2 — Planejamento (encontros 04–06)

**Entrada:** artefatos M1 e dúvidas priorizadas; priorizar decisões necessárias ao primeiro incremento.

| Critério público | Evidência/verificação |
|---|---|
| M2-01 — Especificação refinada | SPEC/REQ/AC cobrindo as quatro capacidades, requisitos de integridade, autorização, persistência e critérios de qualidade pertinentes; decisões abertas que bloqueiam implementação resolvidas, G1 registrado, versões para rastrear mudanças. |
| M2-02 — Modelos consistentes | BPMN revisado; UML nas visões estrutural, comportamental e de interação, com representação e vínculos às decisões/requisitos relevantes; explicar consistência e diferenças entre modelos. |
| M2-03 — Design | Arquitetura proporcional, interfaces/contratos quando aplicáveis, ADR com alternativas, justificativa de um padrão apropriado ou rejeição fundamentada, decisões sobre riscos de concorrência, identidade fictícia, autorização e persistência. Demonstrar viabilidade do ambiente sem exigir código de produto neste marco. |
| M2-04 — Plano verificável | TASK/Issues, dependências, estimativa e ordem de incrementos, estratégia de teste positivo/negativo/limites e regressão, matriz REQ–AC–modelo/ADR–TASK–TEST planejado; registrar o que ainda não tem execução, sem inventar PR/TEST. |
| M2-05 — Prontidão | G2 e revisão-base identificados para as primeiras tarefas executáveis, responsáveis e revisão independente, ambiente de demonstração escolhido, setup verificado e estratégia para repetir verificações definida; trabalho subsequente passa G2 quando pronto. |

**Saída:** plano aprovado e artefatos documentais integrados, capacidade de iniciar as tarefas G2 autorizadas no encontro 07. Objetivos: OA-02, OA-03, OA-04.

### M3 — MVP (encontros 07–10)

**Entrada:** intenção e tarefas autorizadas de M2. Concluir fatias executáveis do mesmo produto, em vez de subprojetos isolados. A ordem fina é decisão da equipe; a consulta e reserva constituem a primeira fatia planejada.

| Critério público | Evidência/verificação |
|---|---|
| M3-01 — CAP-01 e CAP-02 | Em ambiente sintético reproduzível, consultar disponibilidade, reservar horário livre e conferir resultado persistente; verificar pedido inválido e competição pelo mesmo horário sem duas reservas confirmadas. |
| M3-02 — CAP-03 e CAP-04 | Consultar/cancelar reserva elegível do próprio solicitante, inspecionar alteração da disponibilidade; consultar ocupação com papel responsável; verificar tentativa de consulta/operação não autorizada sem revelar informações ou alterar estado. |
| M3-03 — Qualidade do produto | Evidência de persistência após reinício, identidade fictícia e controle efetivo de papéis; testes de aceitação e regressão, níveis de teste proporcionais, casos positivos/negativos e limites reais ligados aos AC; descrever ambiente e limitações. |
| M3-04 — Integração colaborativa | PRs e diffs vinculados à SPEC/TASK/TEST, aprovação da revisão exata por revisor independente, G3 e conferência pós-merge dos itens incluídos. Se houve uso de IA, registrar papel, verificações e limites, ou declarar execução manual. |
| M3-05 — Feedback e rastreabilidade | Demonstração executável da main, roteiro de execução com dados fictícios, matriz atualizada com resultados, dívida/risco priorizado e feedback do stakeholder. Distinguir protótipo exploratório do MVP integrado. |

**Saída:** MVP completo no piso público, para ser evoluído sem trocar de produto. CI automatizada pode ser utilizada antes, mas a atividade de pipeline está programada no encontro 11. Objetivos: OA-04, OA-05, OA-07.

### M4 — Release candidate (encontros 11–13)

**Entrada:** M3 e feedback. A natureza exata de eventual mudança-surpresa não é pública; a atividade de evolução não exige antecipá-la.

| Critério público | Evidência/verificação |
|---|---|
| M4-01 — Integração contínua | Pipeline do produto em ambiente autorizado com resultado real e vinculado a SHA, procedimento reproduzível de build/teste e plano de implantação; falhas e correções/limitações registradas, sem bypass. |
| M4-02 — Evolução funcional | Uma mudança funcional delimitada, negociada e autorizada; CHG, impacto em requisitos/modelos/testes/backlog, G1, G2, implementação, revisão G3, pós-merge e regressão. Verificar diferença observável de comportamento e preservação do piso. |
| M4-03 — Manutenção corretiva | Um defeito do produto reproduzido em cenário autorizado e corrigido com BUG, referência ao esperado já aprovado, evidência antes/depois, revisão e teste de regressão; não trocar regra para mascarar falha. Na ausência de defeito identificado, solicitar ao professor atividade corretiva sintética controlada, sem divulgar gabarito ou mudança-surpresa. |
| M4-04 — Risco e segurança | Revisão proporcional de integridade, autorização, privacidade, dependências e permissões de agentes/CI; priorização e tratamento documentados de riscos/impeditivos, testes aplicáveis e registro sanitizado. Não usar dados reais nem acesso de produção. |
| M4-05 — Candidato integrado | SHA/versão identificável de release candidate, CAP-01 a CAP-04 preservadas conforme intenção aprovada, resultados da mudança/correção e regressão, PRs/revisões, DoD pós-merge e rastreabilidade atualizada. |

**Saída:** candidato à entrega em ambiente autorizado; se requisito obrigatório ou check exigido falhar, não declarar release candidate válido. Objetivos: OA-02, OA-05, OA-06, OA-07.

### M5 — Release final (encontros 14–15)

**Entrada:** candidato M4, riscos e feedback; foco em auditoria/entrega, não em novas funcionalidades grandes.

| Critério público | Evidência/verificação |
|---|---|
| M5-01 — Auditoria | Conferir cobertura de CAP, REQ/AC, modelos/ADR, tarefas, PRs e TEST por revisão, com busca inversa, resultados e limitações; registrar e tratar lacunas impeditivas via processo aprovado. |
| M5-02 — Operação e reversão | Instruções reproduzíveis de setup, preparação de dados sintéticos, execução, verificação e rollback/restauração; demonstração em ambiente autorizado sem produção real, registro da revisão e configuração sem segredos; confirmar retorno seguro planejado e exercitar quando autorizado. |
| M5-03 — Release final | Revisão integrada identificada e aprovada para entrega, verificações pertinentes executadas, comportamento demonstrável do MVP e evolução autorizada, regressão e pendências não impeditivas justificadas. |
| M5-04 — Defesa individual | Cada participante explica requisito, modelo, decisão, tarefa/teste e contribuição real que consegue rastrear; identifica limitações, decisões de risco e como retomar sem depender de chat ou agente. Registrar apenas evidência apropriada no ambiente autorizado, sem notas/identidades no repo público da disciplina. |
| M5-05 — Aprendizado | Retrospectiva com feedback, escolhas, falhas e proposta de próxima evolução; comparar processo planejado/observado e registrar ações. Não prometer eficácia causal de SDD ou IA. |

**Saída:** release final do mesmo produto, evidências, documentação e defesa técnica. Objetivos: OA-06, OA-07.

## Relação com o cronograma

O quadro abaixo é mapeamento de execução do produto, não mudança de tema, duração ou conteúdo curricular. O [cronograma EDU-003](../course/schedule.md) segue canônico; EDU-007 detalha roteiros e planejamento da distribuição física, condicionada à oferta.

| Encontro | Foco aplicado ao mesmo projeto | Evidência principal |
|---:|---|---|
| 01 | Entender problema e comparar processos | Visão preliminar e justificativas |
| 02 | Constituição, setup documental, fluxo e backlog | Acordos, papéis, DoD e Issues |
| 03 | Elicitar regras de reserva e modelar processo inicial | SPEC inicial, AC, BPMN e M1 |
| 04 | Refinar BPMN e três visões UML | Modelos coerentes e vínculos |
| 05 | Decidir arquitetura, contratos e padrão | ADR, decisões e riscos |
| 06 | Planejar fatias do MVP, rastreabilidade e testes | Backlog, G2 das primeiras tarefas e M2 |
| 07 | Construir primeira fatia consulta/reserva | Incremento executável revisável |
| 08 | Verificar regras, negativas e limites | Testes e evidências da fatia; validar decisões |
| 09 | Evoluir as demais capacidades e integrar colaboração | PRs/revisões, incremento acumulado |
| 10 | Completar e conferir MVP | CAP-01 a CAP-04, regressão e M3 |
| 11 | Automatizar integração e planejar implantação | Pipeline e plano de ambiente autorizado |
| 12 | Executar evolução e correção distintas | CHG/BUG, aprovações, revisões e regressão |
| 13 | Revisar risco, segurança e release candidate | Testes, risco e M4 |
| 14 | Auditar, ensaiar entrega e reversão | Matriz e instruções operacionais |
| 15 | Demonstrar e defender trabalho | Release final, defesa, retrospectiva e M5 |

Os critérios detalham entregas públicas; não disponibilizam solução de arquitetura, modelos completos, regras-surpresa, respostas de defesa ou instrumentos avaliativos reservados.
