# Ciclo de desenvolvimento incremental — proposta

| Etapa | Entrada | Saída verificável | Controle humano |
|---|---|---|---|
| Concepção | Problema e stakeholders | Visão e escopo | Validar problema |
| Especificação | Visão, regras e feedback | Requisitos numerados e critérios de aceitação | Aprovar interpretação |
| Planejamento | Especificação aprovada | Arquitetura, decisões e tarefas dependentes | Avaliar viabilidade e riscos |
| Implementação | Tarefa pronta | Código e testes em branch | Manter limite de escopo |
| Verificação e revisão | PR e critérios | Evidências, revisão de pares, falhas registradas | Aprovar ou devolver |
| Integração e evolução | PR aprovado e verificações válidas | Incremento integrado; mudança controlada quando necessária | Autorizar conforme política |

Em cada incremento, vincular REQ → critério de aceitação → TASK/Issue → PR → teste e evidência. Mudanças de negócio alteram primeiro a especificação, com análise de impacto e revisão. Refinamento iterativo é permitido: a especificação não é congelada para todo o semestre.

Papéis propostos (rotativos): requisitos, arquitetura, desenvolvimento e qualidade. Todos devem compreender as decisões e contribuir; agentes não assumem responsabilidade acadêmica. As equipes devem preservar o histórico do Git e evidenciar colaboração. O processo definitivo será aprovado na EDU-005.
