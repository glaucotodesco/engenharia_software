# PR — [título e TASK]

Modelo a copiar para a descrição do PR **da equipe**, não para substituir o template editorial da disciplina. Substitua campos; mantenha o registro operacional na Issue/PR, sem duplicar fontes. Consulte o [fluxo Git/GitHub](../methodology/collaboration-workflow.md) e [DoD](../methodology/definition-of-done.md).

## Contexto
- Refs #[número real da Issue] — [TASK, links, SPEC/REQ/AC @ revisão ou objetivo documental, G1/G2].
- Base/head candidato: [SHA main considerado / SHA head].
- Autor/coautores humanos e contribuição: [registro autorizado].
- Escopo/não escopo, alteração e riscos: [resumo e diff].

## Evidências para revisão
| AC/critério | TEST/RUN ou inspeção | SHA e ambiente | Resultado real / evidência | Pendência |
|---|---|---|---|---|
| [ID] | [link] | [SHA] | [estado, resultado e link] | [impacto] |

- Checks requeridos: [link e estado real; não executados e limitações].
- Segurança, dependências e privacidade: [inspeção proporcional e achados].
- IA: [sem IA ou agente/modelo quando conhecido, papel, limites, validações e responsável humano; não anexar chat].
- [ ] Conferida DoD pré-revisão na versão canônica, com evidências. Não marcar se algum item obrigatório falhar.

## Revisão e decisão (preenchimento humano)
- Revisor independente não autor/coautor: [papel, parecer e evidências, data].
- Achados/resolução: [bloqueantes, não impeditivos justificados ou pendentes].
- G3 e autorização: [decisão explícita, head/base exatos e referência; pendente antes de aprovação].
- [ ] Critérios obrigatórios e checks exigidos satisfeitos; base compatível e head aprovado. Novo head invalida aprovação; base alterada exige análise/revalidação.

## Pós-merge (integrador autorizado e responsável)
- Merge: [PR/SHA integrado, método, responsável, data; pendente].
- Main conferida: [correspondência ao candidato, TEST/RUN pós-merge ou inspeção, SHA/resultado].
- Matriz e incremento: [links atualizados; estado da Issue].
- [ ] DoD pós-merge satisfeita, somente então encerrar Issue como CONCLUIDA; se falhar, BLOQUEADA/BUG.
- Não usar palavras-chave que fechem automaticamente a Issue; usar referência não encerradora. Release/deploy exige autorização própria.
