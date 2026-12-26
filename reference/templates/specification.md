# SPEC-[nnn] — [título]

> Modelo preenchível. Substitua os campos entre colchetes; use referências à revisão canônica da disciplina e ao repositório da equipe. Não marque como realizado o que foi apenas planejado. Consulte o [guia de templates](README.md) e os [gates EDU-005](../methodology/definition-of-done.md). Não inclua dados reservados.

- ID: `SPEC-[nnn]`
- Revisão/commit: [SHA, versão ou pendente até integração]
- Issue/TASK associada: [link real]
- Responsável humano: [papel/identificador autorizado]
- Visão e origem: [VISION, CAP, stakeholder, revisão]
- Revisão anterior: [referência ou inicial]
- Estado da intenção: [proposta / G1 pendente / G1 aprovado / substituída]

## Intenção, fronteira e hipóteses
[Comportamento desejado, objetivos, escopo/não escopo, restrições, perguntas e decisões pendentes. Separe regra confirmada de hipótese. Não descrever tecnologia como requisito sem justificativa.]

## Requisitos
Uma linha por requisito estável. Para não funcional, definir métrica, limiar, condição e modo de medir.

| ID | Tipo | Necessidade/resultado | Origem/CAP | Prioridade | Regra, restrição ou métrica | Dependências |
|---|---|---|---|---|---|---|
| REQ-[nnn] | [RF/RNF] | [verbo + resultado verificável] | [fonte/revisão] | [prioridade] | [regra ou condição mensurável] | [IDs/nenhuma] |

## Critérios de aceitação (AC)
Uma linha por condição verificável. Cobrir caminho positivo, negativo e limites pertinentes; indicar não aplicável com justificativa revisada. CA, no modelo acadêmico, é o mesmo conceito que AC.

| ID | REQ | Condição inicial / dados sintéticos | Ação | Resultado esperado observável | Tipo / limite |
|---|---|---|---|---|---|
| AC-[nnn] | REQ-[nnn] | [precondições] | [ação] | [estado/resposta/medida esperada] | [positivo/negativo/limite/RNF] |

## Modelos, contratos e riscos
- [MODEL/ARCH/ADR/CTR pertinentes, links e revisão; justificativa se não aplicável.]
- [Ambiguidade, impacto, autoridade e resolução; bloquear parte dependente.]

## Histórico de intenção e G1
| Revisão | Motivo / CHG se aplicável | REQ/AC alterados, substituídos ou preservados | Decisão e referência |
|---|---|---|---|
| [revisão] | [origem] | [IDs e história; não reciclar] | [referência ou pendente] |

- [ ] REQ/AC têm fonte, intenção verificável e vínculos; RNF mensuráveis quando pertinentes.
- [ ] Modelos pertinentes e decisões coerentes; ambiguidades bloqueantes resolvidas ou fora do escopo.
- G1: [decisor humano competente, decisão, data, revisão exata e link; pendente se não aprovada].
- Integração documental: [PR/SHA main ou pendente]. Código dependente só com intenção integrada e G2 válida.
- Relacionar tarefas/testes na [matriz](traceability.md) quando planejados, sem inventar execução.
