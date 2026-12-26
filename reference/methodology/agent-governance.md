# Governança de agentes — base consolidada (EDU-002)

A metodologia é independente de agente e modelo. Instruções persistentes orientam o comportamento; não são barreiras de segurança. A validação depende de testes, revisão humana, permissões e controles do repositório.

| Elemento | Responsabilidade |
|---|---|
| Especificação | Requisitos e critérios verificáveis |
| Instruções canônicas | Contexto permanente, restrições e procedimento |
| Skill ou procedimento | Fluxo operacional portável |
| Contexto de tarefa | Issue, requisitos, contratos, dependências, arquivos relevantes |
| Controles externos | Permissões, revisão, validações de CI e política de integração |

Os agentes podem ajudar a escrever especificações, propor planos, implementar e revisar. Mudanças de requisito, arquitetura, política de segurança, avaliação ou entrega são decisões humanas. A equipe deve restringir escopo e acesso, revisar comandos/integrações e evitar acesso a dados reservados. MCP ou outro mecanismo de integração pode ser usado se autorizado, mas não é obrigatório.

Se um agente não reconhecer um arquivo automaticamente, instruí-lo a ler diretamente as políticas e Skills. Uma troca de agente deve exigir apenas o contexto versionado necessário e permitido, mais as permissões autorizadas para o novo ambiente; documentar falhas de portabilidade e procedimento alternativo.

## Responsabilidades de execução

Esta base orienta o [processo obrigatório EDU-005](development-lifecycle.md) após aprovação docente; preserve as autoridades e gates do processo. A [política de uso de IA](../course/ai-usage-policy.md) é canônica para uso acadêmico; [governança de instruções](../governance/instruction-governance.md) define precedência, conflitos e limites. Instruções a agentes neste repositório partem de [AGENTS.md](../AGENTS.md); o procedimento para seus adaptadores está em [manutenção de adaptadores](../governance/adapter-maintenance.md).

| Nível de autonomia proposto | Exemplos | Condição |
|---|---|---|
| Assistência e proposta | Especificar, planejar, analisar alternativas | Decisões relevantes aguardam revisão humana |
| Execução dentro do escopo | Implementar tarefa aprovada, gerar testes, abrir PR, revisar | Escopo, permissões e critérios verificados; resultados sujeitos a revisão |
| Decisão ou ação reservada | Alterar requisito, arquitetura, política, permissões, integração ou publicação | Autorização explícita conforme governança; não delegada ao agente |
| Proibida | Expor material reservado, burlar controles, inventar evidências | Bloquear e registrar de forma sanitizada |

A equipe mantém contexto de tarefa e evidências versionados. O validador dos adaptadores EDU-002 não verifica aderência comportamental de um agente, autorização de ações ou segurança da execução.

## Protocolo operacional de tarefa, retomada e opção manual (EDU-005)

A [DoR](definition-of-done.md) e o estado da Issue antecedem a execução por humano ou agente. A equipe não coloca ferramenta como autoridade de workflow. A pessoa responsável prepara e confere os seguintes elementos antes de iniciar ou transferir uma tarefa:

| Passo | Ação humana e contexto |
|---|---|
| 1. Identificar escopo | Repositório, revisão-base/branch, Issue/TASK, SPEC/REQ/AC aprovados, decisões G1/G2, áreas autorizadas e não escopo. |
| 2. Fornecer instruções | Ler AGENTS.md ou instruções canônicas e políticas referenciadas; identificar Skills/procedimentos pertinentes e seus limites. Adaptadores de fornecedor apenas apontam à fonte comum. Se não houver descoberta, leitura explícita ou execução humana. |
| 3. Confirmar entendimento e plano | Solicitar ao agente resumo de objetivo, limites, dúvidas, passos e verificações e comparar à Issue. Pessoa sem IA faz a mesma leitura e revisa seu plano. Se informação divergir, bloquear e solicitar decisão. |
| 4. Executar com limites | Somente permissões e ferramentas autorizadas para a tarefa; inspecionar comandos e efeitos; não dar credenciais ou dados reservados. Sem terminal/Git, produzir proposta ou diff e permitir que humano autorizado execute/registre. |
| 5. Verificar e entregar | Revisar diff, executar os testes/inspeções e registrar evidências reais, participação humana/uso de IA e limitações. Abrir PR com evidências, solicitar revisão humana independente, seguir G3 e verificação pós-merge. |
| 6. Transferir | Registrar revisão e estado atual, arquivos, mudanças, decisões, pendências, TEST/AC, saídas sanitizadas e próximo passo na Issue/PR. Pessoa/agente receptor recupera o contexto e confirma autorização e prontidão novamente antes de agir. |

Não exigir prompt de um fornecedor, chat privado, memória persistente comercial, cadastro em serviço de IA ou assinatura paga. O procedimento também funciona quando toda a execução é manual; evidências e avaliação não são reduzidas nem atribuídas à ferramenta. As saídas produzidas por agente são propostas até revisão, não prova de teste, aceitação ou competência. Se houver falta de permissão, contradição de contexto ou indisponibilidade, seguir [exceções](change-management.md). Não transferir logs integrais e não delegar ao agente a decisão de merge/release.

As práticas de interoperabilidade da EDU-004 são conceituais e seus cenários serão ensaiados com adaptadores/Skills e template em EDU-009/013; esta etapa não altera adaptadores, comandos de fornecedor ou instruções do repositório acadêmico.
