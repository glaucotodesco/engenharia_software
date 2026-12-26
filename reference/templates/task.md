# TASK-[nnn] — [título]

> Modelo preenchível. Substitua os campos entre colchetes; use referências à revisão canônica da disciplina e ao repositório da equipe. Não marque como realizado o que foi apenas planejado. Consulte o [guia de templates](README.md) e os [gates EDU-005](../methodology/definition-of-done.md). Não inclua dados reservados.

- Issue: [link real; TASK não é número de Issue]
- Tipo: [documentação/feat/fix/test/refactor/chore; CHG/BUG quando pertinente]
- Estado inicial: BACKLOG (atualize na Issue; preservar histórico).
- Responsável humano e revisor independente elegível: [papéis autorizados]
- Prioridade, marco, estimativa e dependências: [dados do plano]
- Revisão-base da main: [SHA real]; branch após G2: [nome ou pendente]

## Objetivo e limites
- Resultado: [incremento observável].
- Intenção aprovada: [SPEC/revisão, CAP/REQ/AC, G1; ou objetivo documental e critérios autorizados].
- Escopo / não escopo: [arquivos/áreas, interfaces, restrições, o que não mudar].
- Ambiente, comandos, permissões mínimas e riscos: [setup, plano de verificação, acesso autorizado; alternativa segura].
- Decisões/dependências: [MODEL/ARCH/ADR/CTR, CHG/BUG/EXC quando pertinentes; pendências bloqueantes].

## Plano e verificação
| Passo | Resultado / AC | TEST ou inspeção | Dependência |
|---|---|---|---|
| [passo] | [AC-ID ou critério documental] | [positivo/negativo/limite/regressão; procedimento planejado] | [IDs] |

## Prontidão G2
Aplicar a [DoR canônica](../methodology/definition-of-done.md#g2--definition-of-ready-dor), sem substituir o checklist.
- Decisão G2: [autoridade humana, responsável, data, revisão-base, link e limites/pendente].
- Se não pronta, [bloqueio/retorno a BACKLOG e condição de retomada]. Não iniciar implementação.

- [ ] Prontidão canônica conferida com evidências e decisão humana antes de mudar para PRONTA.

## Evidências e encerramento
- Commits/PR (Refs #n), [registro de testes](test-case.md), [matriz](traceability.md): [links, resultados reais, não executados].
- IA ou execução manual: [responsável, agente/modelo se conhecido, função, escopo, validações e limitações; sem conversa privada].
- Revisão G3: [referência a PR e aprovação exata]; merge: [SHA integrado ou pendente].
- Pós-merge: [verificações na main, resultados, rastreabilidade e decisão]. Encerrar somente com DoD; se falhar, BLOQUEADA/BUG. Não usar palavra de fechamento automático.
- [ ] G3 e DoD pós-merge efetivamente satisfeitas, com links e revisão integrada, antes de fechar a Issue.
