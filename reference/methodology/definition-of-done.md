# Gates, Definition of Ready e Definition of Done — EDU-005

Checklists canônicos para tarefas do [ciclo incremental](development-lifecycle.md), aplicáveis após aprovação docente. Gate é decisão humana registrada, não evidência automática de autorização. Os controles G1, G2 e G3 correspondem ao [modelo de referência EDU-004](reference-model.md). O responsável só marca item atendido se indicar evidência; opção "não aplicável" exige justificativa revisada, nunca oculta falha.

## G1 — Intenção revisada

**Entrada:** visão/escopo e conhecimento disponível. **Decisão:** responsável de requisitos com stakeholder autorizado; decisão material reservada ao professor conforme [gestão de mudanças](change-management.md). **Saída:** versão identificável e aprovada da intenção; se reprovada, retornar à especificação.

- [ ] SPEC/REQ e AC com IDs, fonte, escopo/não escopo e resultado verificável, incluindo qualidade mensurável/limites relevantes.
- [ ] Principais ambiguidades, hipóteses, divergências e riscos resolvidos no escopo a implementar; itens fora dele explicitamente registrados.
- [ ] Modelos pertinentes consistentes com a intenção e vínculos básicos estabelecidos; alterações propostas comparadas à revisão anterior.
- [ ] Stakeholder/autoridade humana competente confirma interpretação e critérios; registrar decisão, responsável, data e referência da revisão aprovada. Código ainda não substitui esta validação.

Para tarefa de descoberta/documentação que produz a própria intenção, usar objetivo documental previamente autorizado e critérios de inspeção; G1 vale para aprovar o resultado antes de liberar código dependente. Para alteração funcional, verificar novamente G1 na intenção alterada; correção que restaura comportamento já aprovado mantém a referência G1, sem dispensar análise.

## G2 — Definition of Ready (DoR)

**Entrada:** intenção G1 válida (ou objetivo documental autorizado), TASK/Issue e plano. **Decisão:** responsável de planejamento com responsável por execução e revisão de prontidão por pessoa competente da equipe; professor em decisão reservada. **Saída:** tarefa PRONTA e autorizada com versão-base; caso contrário, BACKLOG/BLOQUEADA.

- [ ] Issue identificada (TASK e link), responsável humano, tipo, resultado, escopo/não escopo e prioridade.
- [ ] Revisão de intenção aprovada e REQ/AC rastreáveis; para trabalho documental inicial, objetivo e critérios de inspeção autorizados.
- [ ] Dependências e decisões necessárias (BPMN/UML/contratos/ADR quando pertinentes) concluídas ou delimitadas sem bloquear a tarefa; análise de impacto/risco e caminho alternativo.
- [ ] Critérios observáveis, casos positivos, negativos e limites pertinentes planejados; estratégia de regressão/integração proporcional, ou inspeção documental justificada.
- [ ] Revisão-base da main, arquivos/contexto autorizado, ambiente e permissões mínimas, comandos de verificação conhecidos ou plano explícito para defini-los.
- [ ] Aprovação de prontidão registrada com responsável, revisão, data e eventuais limites; revisor humano elegível identificado; se mudou intenção, retornar a G1.

## G3 — Definition of Done antes de integrar

**Entrada:** PR candidato, tarefa pronta, diff e evidências. **Decisão:** revisor humano independente do autor/coautores; integrador autorizado confere gate e permissões. **Saída:** PR aprovado para revisão exata, não a tarefa concluída; se reprovação, retornar à construção, prontidão ou intenção conforme causa.

### Pronta para revisão

- [ ] PR referencia Issue/TASK, SPEC/REQ/AC e revisão-base; commits identificáveis; diff restrito ao escopo e documentos/modelos/testes coerentes.
- [ ] Evidência de execução real no SHA candidato: condições, procedimento/comando, resultados positivos, negativos e regressão/integração pertinentes; testes ligados aos critérios; para documentação, inspeções e validações específicas.
- [ ] Falhas ou verificações não executadas descritas, com impacto e decisão necessária; nenhum critério obrigatório ocultado ou marcado como atendido sem evidência.
- [ ] Dependências, segurança, acesso, privacidade e material reservado revisados proporcionalmente; nunca incluir credenciais, dados reais não autorizados ou material avaliativo reservado.
- [ ] Uso de IA registrado conforme [política acadêmica](../course/ai-usage-policy.md), inclusive ausência de IA quando aplicável; responsável compreende solução e evidência.

### Aprovada para integração

- [ ] Revisor humano distinto do autor/coautores examinou diff, sentido dos critérios, evidências e riscos; observações impeditivas resolvidas, observações não impeditivas justificadas e registradas.
- [ ] Todos os AC obrigatórios planejados para esta tarefa satisfeitos com evidências, DoD e checks técnicos requeridos atendidos; pendências opcionais formalmente tratadas sem baixar gate.
- [ ] Aprovação humana e autorização para integrar identificam SHA do head, base/revisão considerada, revisor, data e evidências. Alteração do head invalida a aprovação, alteração de base exige análise e revalidação; não fazer merge com conflito, review pendente ou check exigido falho/ausente.
- [ ] Se alteração do escopo ou intenção ocorreu, G1/G2 reconfirmados; NÃO editar testes/CA para mascarar erro. Release/deploy e ações fora do escopo exigem autorização específica.

O estado "PR aprovado" não significa "concluído". Para fechar a tarefa, aplicar a seção seguinte.

## DoD pós-merge — conclusão da tarefa

- [ ] Merge autorizado efetivamente executado por fluxo de PR; registro do SHA integrado na main, PR e correspondência à revisão aprovada. Não mover main diretamente.
- [ ] Confirmar código e artefatos na main, repetir verificações necessárias conforme natureza/risco e registrar resultado na revisão integrada; se falhar, manter Issue aberta/marcar BLOQUEADA, corrigir ou reverter via novo PR autorizado, revalidar.
- [ ] Matriz de rastreabilidade atualizada com links, estado real dos critérios, evidências (incluindo limitações) e resultado da tarefa; responsáveis e decisões preservados.
- [ ] Issue encerra-se como CONCLUIDA somente quando todos os critérios da tarefa e os gates aplicáveis atendidos; registro do incremento/marco e feedback quando pertinente. Se foi abandonada, cancelar sem contar como entregue.

Em marcos, confirmar DoD de todas as tarefas incluídas, situação das pendências, evidências do incremento e demonstração/defesa; não tratar volume de PRs como resultado acadêmico. Não criar peso ou penalidade: EDU-010 aprovará instrumentos. Para editar materiais da disciplina, aplicar [CONTRIBUTING.md](../CONTRIBUTING.md) e validações editoriais no lugar dos testes de produto; mantém-se exigência de aprovação docente **da revisão exata** antes da integração.

## Regra de falha, exceção e evidência

Se item obrigatório/gate falhar, não integrar/declarar conclusão; registrar impeditivo e procedimento [de mudança/exceção](change-management.md). Uma declaração do agente, resultado sintético, check não executado ou ausência de avaliação não é aprovação. A automação é complementar e será desenvolvida posteriormente; ninguém pode desativar a proteção ou dispensar exigência institucional, de segurança ou aprovação para resolver bloqueio.
