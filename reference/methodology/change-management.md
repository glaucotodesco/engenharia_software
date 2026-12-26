# Gestão de mudanças, defeitos e exceções — EDU-005

Aplicável ao produto das equipes; integra o [ciclo incremental](development-lifecycle.md), os [gates G1–G3](definition-of-done.md) e a [governança de agentes](agent-governance.md). Não altera a autoridade institucional ou editorial. A intenção aprovada é versionada, não congelada. Se o trabalho revelar uma lacuna, não transformar a implementação existente em requisito por conveniência.

## 1. Classificar antes de agir

| Classe | Pergunta de decisão | Registro e fluxo |
|---|---|---|
| Evolução funcional / regra nova | O esperado aprovado muda (incluindo AC ou contrato)? | CHG-nnn, análise de impacto, decisão humana, nova revisão de especificação G1, planejamento/G2, implementação/G3 |
| Defeito / manutenção corretiva | O produto não atende à intenção já aprovada? | BUG-nnn vinculado a REQ/AC, reproduzir ou descrever condições, impacto, G2 e correção com teste de regressão/G3; manter G1 válida |
| Dívida técnica/refatoração | Esperado permanece, mas design/qualidade precisa evoluir? | TASK ou BUG conforme problema, decisão/ADR quando pertinente, impacto, AC de preservação e regressão; se muda intenção, classificar CHG |
| Ambiguidade ou conflito | Não é possível saber qual requisito, decisão ou autoridade vale? | BLOQUEADA; consultar fonte canônica, registrar conflito e decisão pendente. Caso seja mudança material, iniciar CHG |
| Exceção operacional | Ferramenta, acesso, dependência ou ambiente impedem passo? | EXC-nnn vinculado à TASK, limite, alternativa, aprovador e prazo/condição de revalidação. Não baixar critérios |
| Incidente de segurança/privacidade | Há risco de exposição, segredo ou ação não autorizada? | Interromper, proteger sem ampliar acesso; seguir [política editorial](../governance/editorial-policy.md) e comunicação restrita autorizada; não reproduzir dado sensível |

O responsável por requisitos classifica intenção/defeito com stakeholder; arquitetura analisa efeito e alternativas; qualidade verifica risco, cobertura e impacto. O professor decide conflitos, escopo/arquitetura material, políticas, avaliação ou exceções que afetem o curso. Decisões ordinárias de produto dentro de limites delegados podem ser tomadas pelos responsáveis humanos competentes, com registro. Se a fronteira de autoridade não estiver clara, solicitar confirmação.

## 2. Fluxo da mudança de intenção

1. Registrar Issue CHG-nnn, motivação e comportamento antigo/novo proposto; origem/parte interessada, REQ/AC e versão afetados, sem conteúdo reservado. Não alterar código dependente ainda.
2. Analisar impacto em modelos, interfaces/contratos, ADR, segurança, dados e migração, testes/regressão, backlog, dependências, prazo, riscos e marcos. Identificar alternativas, impacto da não mudança e decisão requerida.
3. Stakeholder e responsável competente aprovam, rejeitam ou adiam a proposta; decisão material do curso passa pelo professor. Registrar quem decidiu, data, justificativa, revisão candidata e efeitos. Se rejeitada/cancelada, preservar histórico, não implementar; se adiada, manter pendente.
4. Se aprovada, atualizar primeiro a fonte de intenção (SPEC/REQ/AC, modelos/ADR/contratos e matrizes afetadas), mediante PR documental revisado. Preservar revisão anterior e vínculos; um critério substituído recebe histórico explícito (manter ID se identidade do critério continua, criar novo ID se distinto, marcar substituição). G1 identifica revisão resultante.
5. Replanejar ISSUE/TASK, dependências, dados sintéticos, testes e responsáveis; tarefas já prontas/em execução/em revisão afetadas retornam à prontidão ou bloqueadas até G2 válida; aprovações anteriores dependentes são invalidadas. Tarefas comprovadamente independentes continuam.
6. Executar tarefas autorizadas e verificações conforme ciclo; revisão G3/merge; pós-merge atualizar matriz, incremento, feedback e fechamento. Não chamar mudança entregue enquanto critério aprovado não for comprovado.

## 3. Fluxo corretivo (defeito)

Registrar BUG, comportamento esperado referenciado a AC/revisão aprovada, observado e passos/ambiente para reprodução (ou limitação de reprodução), risco e prioridade. Planejar tarefa de correção com teste que detecte o defeito e reexecução dos cenários impactados. Se descoberta indicar que a especificação está errada ou incompleta, bloquear parte afetada e tratar CHG/G1; não editar expectativa só para o teste passar.

Correção de defeito pós-merge não autoriza push direto ou autointegração. Se revisão integrada não cumprir DoD, manter a Issue original aberta ou reabri-la e marcar BLOQUEADA, registrar BUG/PR de correção ou reversão autorizada, validar main e só então concluir. Se não for possível restaurar comportamento/revisão de forma segura, solicitar decisão competente e não declarar entrega bem-sucedida. Não realizar operação de produção como experimento acadêmico.

## 4. Exceções e continuidade sem fornecedor

| Situação | Ação e condição para retomar |
|---|---|
| Agente indisponível, sem suporte a instruções automáticas ou sem terminal | Usar leitura explícita e operação manual por pessoa autorizada ou outro agente; registrar troca, contexto transferido e verificações reais; nenhum gate removido |
| Falta acesso ao repositório ou não há revisor independente | Não compartilhar credenciais nem aumentar permissões; preparar proposta local autorizada e solicitar pessoa com acesso/revisor (professor, monitor ou colega autorizado) |
| Divergência entre especificação, teste, código, Issue ou instruções | Bloquear escopo afetado, registrar fonte/revisão e impacto, pedir decisão; se intenção muda, CHG/G1; se código difere da intenção, BUG |
| Teste/check falha, não executa ou CI indisponível | Registrar saída sanitizada, impacto e responsável. Repetir/corrigir ambiente; antes do pipeline ou quando verificação alternativa estiver permitida, executar procedimento equivalente aprovado. Nunca marcar sucesso de check não executado ou contornar check obrigatório; se obrigatório, aguardar solução |
| Dependência de tarefa ou serviço bloqueia | Repriorizar trabalho independente, criar plano de contingência explicitamente autorizado e atualizar dependências; não simular integração como real |
| Base/head mudou ou conflito de merge | Reavaliar revisão-base, escopo, diff, teste e reaprovação; não forçar, remover controle, sobrescrever trabalho alheio nem confiar em aprovação vencida |
| Mudança urgente | Priorizar Issue/PR pequeno, revisão independente e checks aplicáveis; solicitar autoridade competente. Pressa não suspende política, proteção ou avaliação |

Registro mínimo EXC/CONF: ID, TASK/REQ/AC, revisão, ocorrência e escopo afetado, estado anterior, risco, alternativas permitidas, responsável, decisão humana/autoridade, prazo ou condição de retorno, evidência e revalidação. Para exceção que altera método/condições do curso, professor deve aprovar; quando apenas troca de ferramenta preserva integralmente critérios, responsável da equipe registra e comprova retomada. Nenhuma exceção autoriza divulgar reservado, modificar notas, burlar gates técnicos, aprovar próprio PR ou dizer que trabalho não testado foi validado. Se não houver alternativa permitida, manter BLOQUEADA.

Quando houver conflito editorial ou de instruções, referenciar [protocolo canônico](../governance/instruction-governance.md#protocolo-de-conflitos); não duplicar autoridade. Registre material sanitizado apenas no repositório apropriado e use canal restrito autorizado para detalhes reservados. O [exemplo sintético](../examples/incremental-workflow.md) demonstra separação de mudança funcional e defeito.
