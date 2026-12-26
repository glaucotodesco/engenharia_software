# Exemplo integrado de preenchimento — inventário de sementes (EDU-008)

**EXCLUSIVAMENTE SINTÉTICO E ILUSTRATIVO.** Este exemplo não é o sistema de reservas avaliado nem uma solução de software. Nenhuma Issue/PR, ambiente, SHA, decisão humana, aprovação, teste ou execução de produto existe neste cenário. Os IDs numéricos da faixa 900 são locais ao exemplo; B0, S1, H1 e H2 são revisões **simbólicas, não SHAs**. Referências de Issue/PR estão pendentes; nunca criar links falsos. Os trechos abaixo mostram como preencher campos essenciais e se conectar; não são artefatos aprovados nem gabarito. Em trabalho real substituir símbolos por links/SHAs e registrar resultados efetivos.

## 1. Visão, equipe e intenção

**VISION-901 — [visão](../templates/product-vision.md):** um inventário fictício de sementes deseja saber se uma retirada unitária foi aceita e manter saldo consistente. Stakeholder simulado: responsável pelo estoque. Objetivo observável: uma retirada válida diminui saldo uma vez, e uma inválida não muda saldo. Escopo: retirada unitária; não escopo: vendas, reposição, integrações e concorrência distribuída (a delimitação é deste exemplo, não do projeto real). Hipótese: evento de sucesso deve ser consultável; decisão a confirmar. Fonte: cenário sintético, revisão simbólica S1, validação G1 pendente.

**[Acordo de equipe](../templates/team-agreement.md):** papéis fictícios A (requisitos), B (arquitetura), C (implementação), D (qualidade/revisão independente). Integrador: D somente se autorização real e não coautoria. Rotação no próximo intervalo; acesso autorizado ainda não existe. Repositório, Issue, instruções, main inicial B0 e decisão de bootstrap são campos pendentes; fluxo não permite trabalhar direto na main após bootstrap.

**SPEC-901 @S1 — [especificação](../templates/specification.md):** referência VISION-901; intenção proposta, sem G1 real.

| REQ | Tipo | Fonte | Resultado e limite |
|---|---|---|---|
| REQ-901 | RF | VISION-901 | Aceitar retirada unitária somente com saldo suficiente, registrar evento no sucesso. |
| REQ-902 | RNF de integridade | VISION-901 | Em execução sequencial isolada de duas retiradas com saldo inicial 1, saldo jamais negativo e exatamente um evento de sucesso; condição e medida sintéticas. |

| AC | REQ | Condição / ação | Resultado esperado |
|---|---|---|---|
| AC-901 | REQ-901 | saldo 1, retirar uma unidade | aceita, saldo 0, evento +1 |
| AC-902 | REQ-901 | saldo 0, retirar uma unidade | recusada, saldo 0, evento +0 |
| AC-903 | REQ-902 | saldo 1, duas retiradas sequenciais | uma aceita e uma recusada, saldo 0, evento total +1 |

Histórico: S1 inicial; decisões pendentes: como consultar o evento e o ambiente de teste. G1 pendente, PR documental e main sem integração; não autorizar implementação. Em caso real confirmar critérios com stakeholder antes de construir.

## 2. Modelo, arquitetura, decisão e contrato

- **MODEL-901 — [modelo](../templates/model.md):** BPMN conceitual proposto para discutir o caminho de retirada/recusa; elementos hipotéticos "pedido", "decisão de disponibilidade" e "resultado" ligados a REQ-901, AC-901/902. Visões UML estrutural, comportamental e interação seriam modelos distintos; representação e inspeção reais pendentes. Este trecho textual não é diagrama BPMN/UML concluído.
- **ARCH-901 — [arquitetura](../templates/architecture.md):** questão de design: onde reside a regra de integridade? Comparar responsabilidade de uma operação única com validações fragmentadas. Requisitos REQ-901/902, modelo MODEL-901, CTR-901 e ADR-901. Ambiente, representação e viabilidade pendentes.
- **ADR-901 — [decisão](../templates/adr.md):** opção A concentrar regra numa operação de domínio (facilita inspeção, exige interface coerente); opção B distribuir checagens (possível reaproveitamento, risco de divergência). Proposta A para discutir, não aceita; justificativa é consistência com AC-902/903, testes TEST-902/903 planejados. Consequência e aprovação/PR documental pendentes.
- **CTR-901 — [contrato](../templates/contract.md):** operação conceitual de retirada; entrada: solicitação unitária e contexto de saldo sintético; saída de sucesso ou recusa conforme AC-901/902, sem efeito indevido na recusa. Compatibilidade, autorização, representação de mensagens e verificação pendentes. Não define tecnologia ou API.

## 3. Tarefa, prontidão, testes e matriz

**TASK-901 — [tarefa](../templates/task.md):** intenção S1 ainda não aprovada; responsável fictício C, revisor D; base simbólica B0; Issue pendente; escopo AC-901/902/903, não escopo venda/integrações. Dependências MODEL-901, ARCH-901, ADR-901, CTR-901 e decisão G1; estratégia de teste abaixo. Estado **BACKLOG**, G2 pendente. Plano: confirmar intenção/contrato, planejar revisão, executar tarefa quando G2 válida, inspecionar testes e PR. Não há branch autorizada, commit ou PR real.

**[Casos e execuções](../templates/test-case.md)** (planejados; nível de teste a decidir conforme design):

| TEST | AC | Procedimento manual planejado com dados sintéticos | Esperado |
|---|---|---|---|
| TEST-901 | AC-901 | iniciar saldo 1 isolado; solicitar retirada; inspecionar saldo e evento | aceita, 0, +1 |
| TEST-902 | AC-902 | iniciar saldo 0 isolado; solicitar retirada; inspecionar estado | recusada, 0, +0 |
| TEST-903 | AC-903 | iniciar saldo 1, fazer duas solicitações sequenciais e inspecionar ambas e estado | uma aceita, saldo 0, +1 total |

| TEST / RUN | SHA testado | Ambiente/procedimento efetivo | Executor/data | Observado | Estado | Evidência |
|---|---|---|---|---|---|---|
| TEST-901 / — | — | não executado | — | não observado | NAO_EXECUTADO | pendente |
| TEST-902 / — | — | não executado | — | não observado | NAO_EXECUTADO | pendente |
| TEST-903 / — | — | não executado | — | não observado | NAO_EXECUTADO | pendente |

RUN-901 é apenas identificador **ilustrativo de eventual execução futura de TEST-901**, não execução registrada. Não há evidência de sucesso do produto, e os demais RUN só existiriam em execução real.

**[Matriz](../templates/traceability.md):**

| Fonte | SPEC/REQ | AC | MODEL/ARCH/ADR/CTR | TASK/Issue | PR/SHA | TEST | Estado | INC/decisão |
|---|---|---|---|---|---|---|---|---|
| VISION-901 | SPEC-901@S1 / REQ-901 | AC-901 | MODEL-901/ARCH-901/ADR-901/CTR-901 | TASK-901 / pendente | pendente | TEST-901 | NAO_EXECUTADO | INC-901 planejado/G1 pendente |
| VISION-901 | SPEC-901@S1 / REQ-901 | AC-902 | MODEL-901/ARCH-901/ADR-901/CTR-901 | TASK-901 / pendente | pendente | TEST-902 | NAO_EXECUTADO | INC-901 planejado/G1 pendente |
| VISION-901 | SPEC-901@S1 / REQ-902 | AC-903 | MODEL-901/ARCH-901/ADR-901/CTR-901 | TASK-901 / pendente | pendente | TEST-903 | NAO_EXECUTADO | INC-901 planejado/G1 pendente |

Busca inversa: TEST-902 → AC-902 → REQ-901 @S1 → TASK-901 → VISION-901. Pode-se recuperar o que está planejado e o que falta; **não** é possível recuperar PR ou execução porque ainda não existem. Qualidade registra lacunas e não declara requisito validado.

## 4. PR, transferência e evolução

**[Pull Request de equipe](../templates/pull-request.md):** rascunho de descrição para TASK-901, referência à intenção S1. Head H1 hipotético e base B0 hipotética; números/links reais e diff pendentes. Revisor D fictício não coautor, evidências da tabela acima, G3 NÃO aprovado, merge e pós-merge pendentes. Se, num cenário futuro, H1 aprovado fosse alterado para H2, aprovação anterior não valeria. Não encerrar Issue ou marcar CONCLUIDA.

**[Transferência](../templates/handoff.md):** de C para B, contexto: B0, S1, TASK-901/BACKLOG, AC-901/902/903, decisões de MODEL-901/ARCH-901/ADR-901/CTR-901, TEST-901/902/903 não executados, ausência de G1/G2, sem alterações ou PR real, próximo passo confirmar intenção e ambiente. B (ou pessoa sem IA) identifica que não está autorizado a implementar. A ressalva persistiria mesmo se um agente declarasse que "passou".

**CHG-901 — [mudança](../templates/change-request.md):** num cenário futuro hipotético com S1 já aprovada, stakeholder propõe registrar motivo de retirada; antes não estava no escopo. Impacto: SPEC-901, REQ-901/AC-901, MODEL-901/CTR-901, ADR-901 e testes; alternativa não mudar. Nova intenção só após decisão humana G1 e PR documental, novo AC e TEST planejados em nova revisão; TASK afetada revalida G2. Estado proposta, sem execução, sem definir novos IDs até decisão.

**BUG-901 — [defeito](../templates/bug-report.md):** cenário independente hipotético em que tentativa de retirada com saldo zero registra evento indevido, esperado AC-902. Resultado narrado é **hipótese**, não observado em software; reprodução TEST-902 ainda não executada. Se confirmado, manter intenção S1, abrir correção, evidenciar antes/depois e regressão TEST-901/902/903; se mudar intenção, usar CHG. Issue e correção pendentes.

**EXC-901 — [exceção](../templates/exception.md):** hipótese de pessoa/agente sem acesso Git. TASK-901 depende de prontidão e acesso; não compartilhar credenciais. Preparar proposta local autorizada e pedir ação de pessoa com acesso, ou trabalhar manualmente. Autoridade, prazo e evidência de retomada pendentes. Não iniciar código nem remover gate.

## 5. Risco, entrega, marco, auditoria e retrospectiva

- **RISK-901 — [registro de risco](../templates/risk-register.md):** duplicidade de evento em recusa; AC-902/903; impacto alto para integridade, probabilidade desconhecida sem implementação. Resposta: planejar TEST-902/903, atribuir D para revisão; evidência pendente e risco aberto.
- **INC-901 — [entrega](../templates/release.md):** candidato futuro; CAP não existe neste domínio fictício; REQ-901/902 a verificar. Setup, autorização de ambiente, pipeline, versão, passos de reversão, resultados e decisão ainda pendentes. Não há release nem ensaio; não promover versão.
- **[Marco](../templates/milestone.md):** simulação de acompanhamento, não M1–M5 do projeto avaliado. Critério de exemplo: intenção e contexto revisados. Evidência VISION-901/SPEC-901 ainda proposta, decisão G1 pendente. Estado pendente; decisão docente não registrada. Em aplicação real, usar IDs e critérios canônicos M#-##, Issue e SHA reais.
- **AUD-901 — [auditoria](../templates/audit.md):** inspeção didática do texto: há vínculos planejados, mas não há G1, G2, PR, SHA ou execução. Achado AUD-901-01: falta base aprovada e evidência de teste, impacto impeditivo para entrega; ação confirmar intenção e autorizar tarefa, executar e registrar testes. Revalidação pendente. Não audita software real.
- **RET-901 — [retrospectiva](../templates/retrospective.md):** reflexão sobre o preenchimento: matriz facilita localizar o critério, mas resultado ainda não verificado. Ação: obter G1 e registrar condições/resultado de TEST-902 quando TASK-901 autorizada, responsável fictício A/D; evidência futura e limite. Não afirmar produtividade ou aprendizagem validada.
- **[Roteiro editorial](../templates/lesson.md):** uso ilustrativo no encontro 08 já previsto no cronograma, B-06/OA-05, 2 sala + 3 laboratório. Objetivos: derivar casos de AC e interpretar resultado. Demonstração de outro domínio: esta matriz sintética; laboratório real mantém projeto aprovado, sem reproduzir solução de sementes como trabalho avaliado. Não criar encontro adicional, rubrica ou gabarito.

## 6. Verificação do exemplo

Este conjunto **não passa G1/G2/G3**: não contém aprovações reais, revisão integrada nem resultados de execução. Serve para verificar preenchimento e relações, inclusive como uma pessoa identifica lacunas sem chat privado. Ver [catálogo](../templates/README.md), [gates](../methodology/definition-of-done.md) e [exemplo narrativo EDU-005](incremental-workflow.md). Teste de mesa das referências e campos não substitui teste de produto, auditoria técnica ou análise docente.
