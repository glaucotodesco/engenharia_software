# Roadmap de construção da disciplina

Cada EDU é uma unidade de trabalho com dependências e critérios de aceitação. As Issues registram a execução; não são tarefas do projeto dos estudantes. EDU-001 foi aprovada e integrada pelo [PR #15](https://github.com/glaucotodesco/engenharia_software/pull/15); EDU-002 foi aprovada e integrada pelo [PR #16](https://github.com/glaucotodesco/engenharia_software/pull/16). EDU-003 foi aprovada e integrada pelo [PR #17](https://github.com/glaucotodesco/engenharia_software/pull/17), com uma referência curricular de origem, posteriormente generalizada na EDU-016. EDU-004 foi aprovada e integrada pelo [PR #18](https://github.com/glaucotodesco/engenharia_software/pull/18). EDU-005 foi aprovada e integrada pelo [PR #19](https://github.com/glaucotodesco/engenharia_software/pull/19). EDU-006 foi aprovada e integrada pelo [PR #20](https://github.com/glaucotodesco/engenharia_software/pull/20). EDU-007 foi aprovada e integrada pelo [PR #21](https://github.com/glaucotodesco/engenharia_software/pull/21). EDU-008 a EDU-014 foram integradas após aprovação/autorização e validações registradas nos PRs #22–#27 e #29 (o #28 é piloto fora da main). A [auditoria da baseline](edu-015-audit.md) e as [notas de versão](releases/v1.0.0.md) registram EDU-015; o estado da publicação é conferido na Issue #14. O estado operacional e a aprovação são registrados nas Issues e PRs; não iniciar uma etapa antes de todas as dependências aprovadas e integradas.

| ID | Entrega | Dependências | Issue |
|---|---|---|---|
| EDU-002 | Consolidar governança editorial e instruções para agentes | EDU-001 | [Issue 1](https://github.com/glaucotodesco/engenharia_software/issues/1) |
| EDU-003 | Validar ementa e elaborar plano de ensino | EDU-002 | [Issue 2](https://github.com/glaucotodesco/engenharia_software/issues/2) |
| EDU-004 | Definir modelo de referência acadêmico para SDD e agentes | EDU-003 | [Issue 3](https://github.com/glaucotodesco/engenharia_software/issues/3) |
| EDU-005 | Especificar o processo de desenvolvimento obrigatório | EDU-004 | [Issue 4](https://github.com/glaucotodesco/engenharia_software/issues/4) |
| EDU-006 | Definir projeto semestral e marcos | EDU-005 | [Issue 5](https://github.com/glaucotodesco/engenharia_software/issues/5) |
| EDU-007 | Consolidar cronograma dos 15 encontros | EDU-003, EDU-005, EDU-006 | [Issue 6](https://github.com/glaucotodesco/engenharia_software/issues/6) |
| EDU-008 | Desenvolver templates dos artefatos acadêmicos | EDU-005, EDU-007 | [Issue 7](https://github.com/glaucotodesco/engenharia_software/issues/7) |
| EDU-009 | Desenvolver Agent Skills e adaptadores portáveis | EDU-005, EDU-008 | [Issue 8](https://github.com/glaucotodesco/engenharia_software/issues/8) |
| EDU-010 | Definir modelo de avaliação e rubricas | EDU-003, EDU-007, EDU-008 | [Issue 9](https://github.com/glaucotodesco/engenharia_software/issues/9) |
| EDU-011 | Produzir fundamentação teórica e bibliografia | EDU-004, EDU-007 | [Issue 10](https://github.com/glaucotodesco/engenharia_software/issues/10) |
| EDU-012 | Produzir material didático dos 15 encontros | EDU-007, EDU-008, EDU-009, EDU-010, EDU-011 | [Issue 11](https://github.com/glaucotodesco/engenharia_software/issues/11) |
| EDU-013 | Construir repositório template para as equipes | EDU-005, EDU-008, EDU-009, EDU-010 | [Issue 12](https://github.com/glaucotodesco/engenharia_software/issues/12) |
| EDU-014 | Publicar portal acadêmico e validar automação | EDU-012, EDU-013 | [Issue 13](https://github.com/glaucotodesco/engenharia_software/issues/13) |
| EDU-015 | Auditar e versionar a disciplina | EDU-010, EDU-012, EDU-013, EDU-014 | [Issue 14](https://github.com/glaucotodesco/engenharia_software/issues/14) |
| EDU-016 | Tornar o conteúdo comum independente de instituição | EDU-015 | [Issue 33](https://github.com/glaucotodesco/engenharia_software/issues/33) |

Fluxo: proposta → implementação em branch → PR com evidências → aprovação docente → integração autorizada. Replanejamento deve ser registrado nas Issues e refletido aqui. Nenhuma tarefa se considera concluída apenas por ter sido cadastrada.

## Decisão excepcional de integração — 26/12/2026

No [PR #22](https://github.com/glaucotodesco/engenharia_software/pull/22), foi registrada a aprovação explícita de EDU-008 e autorização docente para integrar EDU-009 a EDU-015 **após validação de cada uma**. Para este lote somente, registrar critério, revisão candidata, evidências efetivas, limitações, autorização e verificação pós-merge em cada PR/Issue. Essa decisão não equivale a revisão humana independente de cada revisão futura, nem a homologação institucional, dispensa de gates técnicos ou autorização permanente para merges. Não autoriza publicar material reservado ou alterar regras de proteção. Decisões distintas (configuração/publicação externa e condições locais de oferta) permanecem sujeitas à autorização competente.
