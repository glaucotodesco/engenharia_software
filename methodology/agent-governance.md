# Governança de agentes — proposta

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
