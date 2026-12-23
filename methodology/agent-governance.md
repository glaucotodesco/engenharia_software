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

Se um agente não reconhecer um arquivo automaticamente, instruí-lo a ler diretamente as políticas e Skills. Uma troca de agente deve exigir apenas o contexto versionado; documentar falhas de portabilidade e procedimento alternativo.


## Responsabilidades de execução

Esta base orienta a metodologia, que será detalhada na EDU-005. A [política de uso de IA](../course/ai-usage-policy.md) é canônica para uso acadêmico; [governança de instruções](../governance/instruction-governance.md) define precedência, conflitos e limites. Instruções a agentes neste repositório partem de [AGENTS.md](../AGENTS.md); o procedimento para seus adaptadores está em [manutenção de adaptadores](../governance/adapter-maintenance.md).

| Nível de autonomia proposto | Exemplos | Condição |
|---|---|---|
| Assistência e proposta | Especificar, planejar, analisar alternativas | Decisões relevantes aguardam revisão humana |
| Execução dentro do escopo | Implementar tarefa aprovada, gerar testes, abrir PR, revisar | Escopo, permissões e critérios verificados; resultados sujeitos a revisão |
| Decisão ou ação reservada | Alterar requisito, arquitetura, política, permissões, integração ou publicação | Autorização explícita conforme governança; não delegada ao agente |
| Proibida | Expor material reservado, burlar controles, inventar evidências | Bloquear e registrar de forma sanitizada |

A equipe mantém contexto de tarefa e evidências versionados. O validador dos adaptadores EDU-002 não verifica aderência comportamental de um agente, autorização de ações ou segurança da execução.
