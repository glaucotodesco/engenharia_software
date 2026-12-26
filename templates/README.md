# Catálogo de templates acadêmicos — EDU-008

Proposta para aprovação docente. Os modelos operacionalizam o [processo EDU-005](../methodology/development-lifecycle.md), os [gates](../methodology/definition-of-done.md) e o [cronograma detalhado EDU-007](../course/schedule.md) para o mesmo [projeto semestral](../project/brief.md). Markdown legível por pessoa e agente, sem ferramenta proprietária obrigatória. Os formatos não constituem uma nova metodologia, rubrica, configuração de proteção ou solução do projeto.

## Como preencher, revisar e versionar

1. Fixar a revisão aprovada da disciplina e os caminhos canônicos; copiar só o modelo necessário para a Issue/PR ou repositório da equipe, preservando instruções e identificadores. **Ao copiar para outro repositório, substituir links relativos à disciplina por URLs fixadas ao SHA aprovado** ou referência equivalente verificável; links entre artefatos da própria equipe apontam para seus caminhos/revisões reais. Não copiar a fonte de verdade como nova regra divergente.
2. Substituir cada campo entre colchetes por conteúdo real; quando pendente, dizer "pendente", "não executado" ou "não aplicável" com justificativa, impacto e responsável. Campos orientativos descrevem o que registrar, não resposta pronta. Não apagar pendência nem aprovar retroativamente.
3. Usar um registro canônico por fato: a SPEC possui intenção, Issue possui estado de TASK, PR possui revisão/aprovação e matriz liga os registros; não manter cópias de requisitos. Registro de execução aponta para evidência sanitizada e SHA efetivamente testado. Quando a referência ainda não existir, identificar como planejada, nunca inventar número de PR ou execução.
4. G1 aprova intenção (stakeholder/autoridade), G2 autoriza tarefa (planejamento, executor e revisão competente), G3 aprova candidata por revisão independente e integrador autorizado, DoD pós-merge confirma main antes de encerrar a Issue. Referenciar os checklists canônicos, não copiar/rebaixar cláusulas. Em descoberta/documentação inicial, usar objetivo documental autorizado e inspeção. Alteração material passa por autoridade docente.
5. IA é opcional: ler contexto e políticas explicitamente, registrar uso ou execução manual, verificar resultados reais, respeitar acesso mínimo e transferir por artefatos. Não copiar prompts privados, dados pessoais, credenciais ou material reservado; ver [política](../course/ai-usage-policy.md).
6. Não exigir arquivo novo para cada registro: uma Issue pode conter TASK, BUG e links; PR contém decisão/revisão; RUN pode ser linha em relatório. Manter IDs, campos essenciais e vínculos pesquisáveis. Para itens não pertinentes, justificar; nunca suprimir gate obrigatório. EDU-013 definirá a árvore inicial e automação do repositório de equipe.

## Convenções de IDs e estados

IDs são únicos por tipo no repositório da equipe e estáveis entre revisões; use sequência de pelo menos três dígitos, por exemplo REQ-001, AC-001. AC e CA são o mesmo conceito; usar AC nos registros. CAP e M1–M5 são IDs do enunciado e dos marcos da disciplina, não renumerar. TASK não equivale a número de Issue; PR usa número real de GitHub, commit usa SHA real.

| Tipo | Identificador | Finalidade |
|---|---|---|
| Intenção | VISION-nnn / SPEC-nnn / REQ-nnn / AC-nnn | Visão, especificação, requisito e critério |
| Design | MODEL-nnn / ARCH-nnn / ADR-nnn / CTR-nnn | Modelos, arquitetura, decisão e contrato |
| Trabalho | TASK-nnn / CHG-nnn / BUG-nnn / EXC-nnn / CONF-nnn | Tarefa, mudança funcional, defeito, exceção, conflito |
| Verificação | TEST-nnn / RUN-nnn / RISK-nnn / AUD-nnn | Caso, execução individual, risco e auditoria (achado AUD-nnn-seq) |
| Entrega e melhoria | INC-nnn ou versão/commit / M1–M5 / RET-nnn | Incremento, marco e retrospectiva |

Os prefixos complementares são convenções de identificação propostas na EDU-008; os já estabelecidos pela EDU-005 não mudam. Conservar história e revisões; novo requisito distinto recebe novo ID; alteração do mesmo requisito conserva ID e explicita versão/decisão. Um teste pode cobrir vários AC e vice-versa; RUN diferente a cada execução. Para matriz, acordo, transferência e PR, usar referência do registro existente sem criar ID redundante.

A Issue mantém o estado vigente das tarefas, conforme EDU-005: BACKLOG, PRONTA, EM_EXECUCAO, EM_REVISAO, INTEGRADA, CONCLUIDA, BLOQUEADA ou CANCELADA. Estados de proposta/decisão documental não substituem estes estados. Estado de teste: PASSOU, FALHOU, NAO_EXECUTADO ou NAO_APLICAVEL (justificado e revisado). Resultado planejado não vale como execução. Aprovador de PR não é autor/coautor; novo head exige nova aprovação, base alterada exige análise e revalidação. Não fechar Issue automaticamente no merge; aplicar pós-merge.

## Catálogo e uso por encontro

Responsáveis abaixo são papéis humanos, com rotação aprovada no processo. A primeira utilização é indicativa; atualizar artefatos ao longo de todos os ciclos pertinentes. Entrada/saída e dependências estão nos [roteiros existentes](../lessons/README.md); os 24 critérios permanecem em [marcos](../project/milestones.md).

| Modelo | Autor/responsável primário | Primeira aplicação / condição | Verificação ou decisão |
|---|---|---|---|
| [Visão do produto](product-vision.md) | Requisitos | 01–03, M1 | Stakeholder e evidência documental |
| [Acordo de equipe](team-agreement.md) | Equipe/planejamento | 02, M1; rotacionar | Revisor humano e autorização |
| [Especificação e requisitos](specification.md) | Requisitos | 03, M1; refinar 04–06 | G1 e PR documental |
| [Modelo BPMN/UML](model.md) | Requisitos/arquitetura | 03–04, M1/M2 | Consistência com intenção |
| [Arquitetura](architecture.md) | Arquitetura | 05, M2 | Alternativas, risco, revisor |
| [ADR](adr.md) | Arquitetura | 05, M2 | Decisor competente |
| [Contrato](contract.md) | Arquitetura/implementação | 05, M2, quando pertinente | Contrapartes, revisão humana |
| [Tarefa/Issue](task.md) | Planejamento e executor | 02 descoberta, 06 M2; todo ciclo | G2 e pós-merge |
| [Caso e execução de teste](test-case.md) | Qualidade/implementação | 06 planejar, 07–08 executar | Revisor verifica SHA/AC |
| [Matriz de rastreabilidade](traceability.md) | Qualidade/requisitos | 03 iniciar, 06 M2; atualizar | Cobertura e busca inversa |
| [Pull Request da equipe](pull-request.md) | Autor da alteração / revisor / integrador | 02 documental, 07–10 código | G3 e DoD pós-merge |
| [Transferência de contexto](handoff.md) | Responsável humano da tarefa | 02 preparar, 09 retomar; sempre que transferir | Receptor revalida contexto |
| [Solicitação de mudança](change-request.md) | Requisitos/arquitetura | 12, M4; quando muda intenção | Stakeholder/autoridade e G1 |
| [Registro de defeito](bug-report.md) | Qualidade/implementação | 08 se achado, 12 M4 | Reprodução, regressão, G3/pós-merge |
| [Exceção/conflito](exception.md) | Responsável afetado | Quando impedir/requerer decisão, desde 01 | Autoridade e revalidação |
| [Registro de riscos](risk-register.md) | Arquitetura/qualidade | 05 planejar, 13 M4 revisar | Impacto, mitigação e evidência |
| [Plano/registro de entrega](release.md) | Integrador autorizado | 11 planejar, 13–15 verificar | Autorização e revisão, operação/reversão |
| [Marco M1–M5](milestone.md) | Equipe, qualidade | 03, 06, 10, 13, 15 | Professor/avaliador autorizado; critérios canônicos |
| [Auditoria](audit.md) | Auditor autorizado | 14, M5 | Achados e revisão exata |
| [Retrospectiva](retrospective.md) | Equipe | 15, M5; feedback nos marcos | Ações verificáveis e limites |
| [Roteiro de encontro (editorial)](lesson.md) | Professor/colaborador | Manutenção dos 15 roteiros, EDU-012 | Aprovação docente editorial |

O template de PR da equipe é distinto do [template de PR acadêmico/editorial](../.github/PULL_REQUEST_TEMPLATE.md). Não alterar adaptadores, AGENTS.md, rubricas ou automações nesta etapa.

## Aplicação ao cronograma aprovado

| Encontro | Registros principais para produzir/refinar (referência, não novas entregas) |
|---:|---|
| 01 | VISION, perguntas/hipóteses, comparação de processos |
| 02 | Acordo de equipe, TASK documental, PR, governança e DoD |
| 03 | VISION, SPEC/REQ/AC, MODEL BPMN, matriz, M1 |
| 04 | MODEL BPMN/UML nas três visões, SPEC e matriz |
| 05 | ARCH, ADR, CTR quando pertinente, RISK |
| 06 | SPEC e modelos refinados, TASK/backlog, TEST planejado, matriz, M2 |
| 07 | TASK/G2, PR/G3, TEST/RUN inicial, matriz |
| 08 | TEST/RUN positivo/negativo/limites, BUG se encontrado, PR |
| 09 | TASK, transferência, PRs, TEST/RUN e matriz atualizada |
| 10 | PR, TEST/RUN, matriz e M3 |
| 11 | TASK de pipeline, PR, TEST/RUN, plano INC |
| 12 | CHG e BUG distintos, SPEC/AC/ADR/CTR afetados, TASK, TEST/RUN, matriz |
| 13 | RISK, PR, TEST/RUN regressão, INC candidato, M4 |
| 14 | AUD, matriz, INC/operação e reversão, TASK corretiva quando necessária |
| 15 | INC final, M5, RET, evidências para defesa individual em canal autorizado |

EXC/CONF quando necessário em qualquer encontro. O roteiro editorial orienta a preparação de todos os 15 encontros, não é artefato de desenvolvimento da equipe. Não confundir a tabela com rubrica ou aumentar o piso público de avaliação.

## Exemplos e passagem de contexto

- [Exemplo integrado preenchido](../examples/template-pack.md): domínio fictício de inventário de sementes; demonstra as relações, lacunas e decisões pendentes, sem execução de produto ou dados reais.
- [Execução incremental sintética EDU-005](../examples/incremental-workflow.md): fluxo narrativo, mudanças, defeitos e mesa de decisão.
- Para testar completude, recuperar REQ/AC, revisão-base, TASK/Issue, decisões, diff, TEST/RUN, estado, pendências e próximo passo somente por referências. Se informação insuficiente, bloquear parte dependente e consultar autoridade. Aderência de agentes reais e automação serão ensaiadas em EDU-009/013; preencher um template não equivale a validar o produto.
