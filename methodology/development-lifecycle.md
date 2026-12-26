# Processo de desenvolvimento obrigatório — ciclo incremental (EDU-005)

**Escopo:** repositórios dos projetos das equipes de Engenharia de Software II, após aprovação docente desta revisão. O repositório da disciplina continua sujeito a [CONTRIBUTING.md](../CONTRIBUTING.md) e à governança editorial; uma Issue EDU não é uma tarefa do produto dos estudantes. A base conceitual aprovada é o [modelo EDU-004](reference-model.md), com fontes R04 no [catálogo](../references/edu-004.md).

## 1. Acordos de operação

- Um produto por equipe ao longo dos 15 encontros. Evoluir em incrementos verificáveis; especificar o suficiente para o incremento, não todo o semestre antecipadamente. O professor define problema, condições acadêmicas e decisões reservadas; o [enunciado](../project/brief.md) e as [condições de execução](../project/feasibility.md) são propostos na EDU-006, preservando o controle docente e decisões técnicas das equipes dentro dos limites aprovados.
- A revisão aprovada da main de cada repositório de equipe é fonte de verdade do produto: documentação de intenção e decisões, código e evidências relacionadas. Issue/PR registram proposta, execução e aprovação; chat de IA não substitui nenhum desses registros.
- Adotar Git/GitHub como meio comum de colaboração. IA é opcional; agente/modelo/IDE, integração e ferramentas auxiliares são substituíveis. O [protocolo de agentes](agent-governance.md) e a opção manual usam os mesmos requisitos, gates e evidências.
- Nenhuma entrega de implementação sem intenção revisada, tarefa autorizada, teste/inspeção, revisão humana independente e integração permitida. O nível de detalhe é proporcional à complexidade e ao risco. Não usar integração frequente como justificativa para contornar controles.
- As regras obrigatórias são as deste processo após aprovação, não normas oficiais de uma instituição de ensino, certificação, política de notas ou exigência de um fornecedor de IA. Validação do currículo aplicável, calendário físico e avaliação continuam antes da aplicação à turma.

## 2. Preparação do repositório da equipe

Antes de executar tarefas do produto, equipe e professor/monitor autorizado conferem: repositório próprio com main e README, acesso individual autorizado (não compartilhar contas), revisão inicial identificada, instruções canônicas para agentes ou equivalente via AGENTS.md, backlog inicial, responsáveis e revisor independente, política de dados e ambiente de testes autorizado. Registrar na primeira Issue de organização o link da revisão da disciplina e o acordo de trabalho, inclusive método de revisão, merge, rotação e comandos de setup/teste quando conhecidos. Não armazenar dados reservados.

O bootstrap mínimo de um repositório ainda inexistente ou uso de template autorizado é exceção à criação prévia do PR, apenas para inicialização registrada pelo responsável autorizado; a seguir, **toda alteração da main passa por PR**, inclusive documentos. Não criar repositórios de equipe, configurações de proteção ou automações neste EDU. Requisitos de template/enforcement e alternativas se o plano GitHub não suportar regras serão detalhados na EDU-013; a regra procedimental vale independentemente da configuração técnica.

## 3. Papéis rotativos

| Papel humano | Responsabilidade | Limites/entregas |
|---|---|---|
| Pessoa responsável por requisitos | Elicitar e negociar com stakeholder, manter SPEC/REQ/AC e rastreabilidade | Confirma interpretação com stakeholder; não decide mudança acadêmica ou material unilateralmente |
| Pessoa responsável por arquitetura e planejamento | Modelos BPMN/UML, contratos, ADR, análise de risco, dependências, decomposição | Justifica decisões e valida viabilidade; encaminha mudanças materiais à autoridade competente |
| Pessoa responsável por implementação | Trabalhar em TASK autorizado, código/modelos, testes e documentação, PR | Não aprova o próprio PR; explica todos os resultados, inclusive contribuição de IA |
| Pessoa responsável por qualidade e integração | Revisar evidências, criticidade, testes negativos/regressão, rastreabilidade e DoD; integrar se autorizada | Revisor humano distinto de autor/coautor do trabalho analisado; se também autor, outro revisor competente é necessário |
| Stakeholder autorizado (real ou simulado pelo professor) | Confirmar necessidade, regras de negócio e critérios de sucesso, ratificar mudança de intenção | Não define política acadêmica |
| Professor | Aprovar condições acadêmicas, exceções, mudança material de escopo/arquitetura/políticas, calendário, avaliação e materiais da disciplina | Não precisa aprovar cada PR ordinário das equipes se delegou autorização em escopo; autoridade de integração no produto deve ser identificada |

A cada intervalo entre os [marcos M1–M5](../project/milestones.md), registrar a distribuição e a rotação de funções na Issue de marco (antes do primeiro intervalo, na organização inicial); pode haver mais rotações, preservando transferências. Nas equipes menores, acumular papéis é permitido, mas nunca eliminar revisão independente; se todos contribuíram para o PR e não houver revisor elegível, solicitar professor/monitor ou revisão cruzada autorizada. Nas maiores, distribuir tarefas e manter responsável humano por cada uma. Registre responsabilidades e evidências nos repositórios autorizados das equipes, não nomes/avaliações individuais no repositório público da disciplina. Agentes não são papéis de autoridade.

## 4. Fluxo de cada incremento

Os gates G1–G3 mantêm a semântica do modelo acadêmico. Uma mesma versão de intenção pode sustentar várias tarefas; um novo incremento não exige reescrever especificação inalterada. Cada etapa registra resultado e versão. Consulte os [checklists de prontidão e conclusão](definition-of-done.md), o [fluxo GitHub e evidências](collaboration-workflow.md) e [gestão de mudanças e exceções](change-management.md).

| Etapa | Entrada mínima | Trabalho e saída verificável | Responsável por conduzir | Controle e retorno |
|---|---|---|---|---|
| 1. Concepção | Problema, contexto, feedback anterior | Visão, stakeholders, escopo e não escopo, hipóteses e objetivo do incremento | Requisitos | Validar com stakeholder; registrar riscos/questões em Issue |
| 2. Especificação e modelagem | Visão, hipóteses, regras e modelos existentes | SPEC versionada, REQ funcionais/não funcionais, AC verificáveis, modelos pertinentes, dúvidas resolvidas ou delimitadas | Requisitos com arquitetura | G1 — intenção revisada/autorizada; se houver ambiguidade material, retornar 1/2 |
| 3. Projeto e planejamento | Intenção G1 válida, versão de referência, restrições | Modelos/contratos/ADR quando aplicáveis, riscos e decisões, plano, TASK/Issue com responsáveis, dependências e estratégia de teste | Arquitetura e planejamento | G2 — DoR e autorização da tarefa; se não pronta, retornar 2/3 |
| 4. Construção | TASK pronta, revisão-base registrada, permissão | Branch isolada, commits rastreáveis, código/modelos pertinentes, testes, documentação e evidências preliminares | Implementação | Manter escopo; desvio de intenção retorna a 2/G1, falha de prontidão a 3/G2; protótipos exploratórios identificados e não integrados como produto sem os gates |
| 5. Verificação, validação e PR | Diff candidato, SPEC/AC, plano, critérios de DoD | Testes executados e resultados por revisão, testes positivos/negativos, regressão/integração proporcionais, revisão humana, validação de significado e documento atualizado | Qualidade e revisor independente | G3 — aceitação, DoD pré-merge e aprovação da revisão exata. Defeito retorna a 4, intenção incerta a 2, planejamento impraticável a 3 |
| 6. Integração e evolução | PR aprovado, checks aplicáveis, autorização, base compatível | Merge, confirmação da main e verificação pós-merge, registro de evidências, avanço do incremento, demonstração e feedback | Integrador autorizado e equipe | Conclusão somente após DoD pós-merge; se falha, bloquear conclusão, abrir correção/reversão autorizada e revalidar. Feedback inicia novo ciclo |

G1 e G2 podem ser registrados numa única revisão documental, desde que aprovadores, decisões e critérios sejam identificados de forma independente e a autorização de implementação só produza efeito após a integração aprovada dos artefatos. Antes de iniciar implementação, intenção e decisões necessárias devem estar versionadas na main da equipe, aprovadas por PR documental; não misturar alteração silenciosa da intenção com correção de código. Um PR **só de documentação/organização** também tem Issue, objetivo, critérios verificáveis, revisão e aprovação G3, mas não exige código/testes funcionais inexistentes: validar consistência, links, modelos, escopo, privacidade e rastreabilidade aplicáveis. O bootstrap e as primeiras tarefas de descoberta/modelagem têm DoR adaptada ao tipo documental, sem dependência circular de uma SPEC ainda a produzir: registrar visão/objetivo/critério documental e aprovar o resultado antes de autorizar desenvolvimento do produto. Tarefas independentes e seguras podem continuar enquanto outra está bloqueada.

## 5. Estados das tarefas

A Issue é o registro operacional. Os estados abaixo podem ser representados por label, campo de Project ou texto explícito; manter um só estado vigente e preservar histórico em comentários/revisões. A verificação de processo não depende de serviço pago nem de board específico.

| Estado | Condição de entrada | Transição normal |
|---|---|---|
| BACKLOG | Tarefa/necessidade identificada, ainda não autorizada | PRONTA após G2 (G1 precedente, quando aplicável) |
| PRONTA | DoR satisfeita, responsável e revisão aprovados | EM_EXECUCAO ao iniciar branch; BACKLOG se contexto perder validade |
| EM_EXECUCAO | Trabalho autorizado em branch | EM_REVISAO ao abrir PR com DoD pré-revisão; BACKLOG se retorna à prontidão |
| EM_REVISAO | PR e evidências candidatos | INTEGRADA após G3 e merge autorizado; EM_EXECUCAO para correções; BACKLOG para nova intenção/planejamento |
| INTEGRADA | Merge registrado, main ainda em conferência | CONCLUIDA se DoD pós-merge; BLOQUEADA se falha/pendência |
| CONCLUIDA | Todas as condições de conclusão pós-merge atendidas e Issue encerrada | Nova Issue para mudança posterior; reabrir se encerramento indevido for constatado |
| BLOQUEADA | Impedimento documentado, responsável, autoridade e estado anterior | Retomar em estado válido após resolução e revalidação; nunca pular gate |
| CANCELADA | Decisão humana justificada de não executar/abandonar | Sem entrega, preservar histórico e vínculos (não registrar como CONCLUIDA) |

Uma tarefa não se torna concluída porque há commit, PR aberto, status verde ou declaração do agente. Não marcar prontidão ou aprovação retroativamente. O responsável atualiza o estado e registra transições, impedimentos, replanejamento e referências. Avanços que exigem gate devem ter evidência identificada, mesmo se o GitHub não bloquear tecnicamente.

## 6. Artefatos e rastreabilidade

| Artefato | Identificador/registro | Conteúdo essencial |
|---|---|---|
| Visão e escopo | documento versionado e Issue | problema, stakeholders, metas, limites, hipóteses e aprovação |
| Especificação | SPEC-nnn com revisão/commit e REQ-nnn | requisitos verificáveis, fonte e prioridade; AC-nnn com condição, ação e resultado observável, incluídos não funcionais mensuráveis quando pertinentes |
| Modelos e design | modelo nomeado/versionado, ADR-nnn quando decisão significativa | BPMN, UML nas visões pertinentes, arquitetura, dependências, justificativas de padrões, contratos e risco |
| Plano e tarefa | TASK-nnn e número/link real da Issue | resultado, escopo/não escopo, responsável, dependências, critérios, impacto, casos de teste, revisão-base e aprovação G2 |
| Testes e evidências | TEST-nnn, execução/documento identificado | condição, dados sintéticos, resultado esperado/observado, ambiente, revisão testada, comando ou procedimento, status e limitações |
| Alterações | CHG-nnn para mudança de intenção; BUG-nnn para defeito; Issue | motivo, análise de impacto, revisão da intenção, decisão e vínculos a tarefas/testes |
| Integração | PR com número real, SHA candidato e SHA integrado | diff, responsáveis, links, G3, checks, aprovação, merge e verificação da main |
| Incremento | INC-nnn ou referência de versão/commit, relato de marco | resultado observável, requisitos satisfeitos, pendências, demonstração e feedback |

Usar IDs estáveis no repositório da equipe, sem reciclar números; não confundir TASK-001 com o número de Issue #1. AC (acceptance criterion) é o prefixo dos [templates existentes](../templates/README.md) para o mesmo conceito denominado CA no modelo acadêmico. Não criar dois IDs para o mesmo critério. Vincular REQ → AC → modelos/ADR/contratos quando pertinentes → TASK/Issue → PR/commits → TEST/evidência → decisão e incremento; permitir muitos-para-muitos e busca inversa. Referenciar caminhos/versões, não copiar requisitos para múltiplas fontes divergentes. Formatos e diretórios definitivos: EDU-008/013; até lá os [templates existentes](../templates/README.md) podem servir de base, incluindo [especificação](../templates/specification.md), [tarefa](../templates/task.md), [visão](../templates/product-vision.md) e [rastreabilidade](../templates/traceability.md).

## 7. Aplicação nos marcos e 15 encontros

| Encontros existentes | Ênfase no ciclo | Evidência de marco (sem criar entregas avaliativas adicionais) |
|---|---|---|
| 01–03 | Organização, concepção, contexto do processo, G1 e BPMN inicial | M1 (03): visão, escopo, governança e requisitos verificáveis |
| 04–06 | BPMN/UML, arquitetura/contratos, planejamento e G2 | M2 (06): modelos, arquitetura, plano, backlog e rastreabilidade |
| 07–10 | Implementação incremental, testes, colaboração, revisão e G3 | M3 (10): MVP, evidências, revisão e DoD |
| 11–13 | CI/CD, implantação planejada, manutenção funcional/corretiva e riscos | M4 (13): release candidate, mudança controlada, regressão e evidências CI quando aplicável |
| 14–15 | Auditoria, entrega autorizada, defesa técnica e retrospectiva | M5 (15): entrega, auditoria, demonstração, defesa e evolução |

Os gates começam nas tarefas documentais dos primeiros encontros e aplicam-se ao código à medida que o projeto evolui. A automação de CI está prevista no encontro 11, não é condição artificial para M1–M3; testes/revisões manuais verificáveis e automação disponível são usados antes disso. Após introdução do pipeline, executar checks pertinentes e nunca contornar gates técnicos existentes. Implantação só em ambiente autorizado. O [cronograma](../course/schedule.md), [matriz curricular](../course/curriculum-mapping.md) e [marcos](../project/milestones.md) mantêm-se canônicos. EDU-007 detalhará atividades e calendário físico, sem alterar os 15 blocos nem reduzir a carga de referência de 80 aulas. EDU-010 fixará rubricas/pesos.

## 8. Retomada, demonstração e evidência de aprendizagem

No fim de cada tarefa, incremento e marco, atualizar matriz de rastreabilidade, backlog e pendências; demonstrar comportamento e justificativa à equipe/stakeholder, registrar feedback e verificar o que cada participante compreendeu por explicação/defesa, não pela quantidade de commits, uso de IA ou linhas. Ao trocar responsável/agente, a pessoa que recebe deve conseguir identificar revisão-base, intenção aprovada, tarefa, restrições, mudanças, evidências (incluindo falhas/não executado) e próximo passo apenas por artefatos autorizados. Se não conseguir, corrigir documentação ou bloquear parte afetada.

O [exemplo sintético de execução](../examples/incremental-workflow.md) ilustra o procedimento completo, inclusive mudança, defeito, bloqueios e retomada, sem determinar o domínio real do semestre. Este processo será base de EDU-006 a EDU-013; aprovação do professor é necessária antes da sua adoção.
