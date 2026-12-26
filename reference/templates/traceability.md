# Matriz de rastreabilidade — [produto/incremento]

> Modelo preenchível. Substitua os campos entre colchetes; use referências à revisão canônica da disciplina e ao repositório da equipe. Não marque como realizado o que foi apenas planejado. Consulte o [guia de templates](README.md) e os [gates EDU-005](../methodology/definition-of-done.md). Não inclua dados reservados.

- Versão da matriz e baseline: [SHA/revisão SPEC e main]
- Marco/INC: [ID ou versão]; responsável humano: [papel]; Issue/PR: [link]

Uma linha por vínculo REQ–AC–TASK–TEST (repetir linhas para múltiplas relações); manter identidade dos IDs, caminho/link resolvível e revisão. Não confundir cobertura planejada com execução ou aprovação.

| CAP / fonte | SPEC@rev / REQ | AC | MODEL/ARCH/ADR/CTR quando pertinente | TASK / Issue | PR / SHA candidato/integrado | TEST / RUN / SHA testado | Estado do teste / evidência | Decisão / INC / marco |
|---|---|---|---|---|---|---|---|---|
| [CAP-ID ou fonte] | [SPEC@rev / REQ-ID] | [AC-ID] | [IDs/rev/NA justificada] | [TASK-ID/link] | [link/SHA ou pendente] | [TEST-ID/RUN-ID ou planejado] | NAO_EXECUTADO / [link ou pendente] | [decisão ou pendente] |

## Lacunas e manutenção
| Lacuna / ID afetado | Tipo | Impacto | Responsável / ação | Decisão e referência |
|---|---|---|---|---|
| [ID] | [sem cobertura/sem origem/falha/revisão inválida] | [impacto] | [ação] | [pendente ou link] |

- [ ] Busca direta e inversa possíveis: CAP → REQ/AC → tarefa/PR → TEST/execução → decisão/incremento e volta.
- [ ] Cada AC tem TEST ou inspeção planejada; resultados reais por SHA; nenhuma evidência antiga prova automaticamente revisão nova.
- [ ] CHG/BUG e critérios substituídos conservam histórico; atualizar matriz após integração, antes do fechamento.
- Revisão e decisão: [autoridade humana, data, SHA examinado, limitações e referência]. Contagem de vínculos não comprova qualidade.
