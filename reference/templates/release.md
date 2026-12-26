# INC-[nnn] — Plano e registro de entrega [versão]

> Modelo preenchível. Substitua os campos entre colchetes; use referências à revisão canônica da disciplina e ao repositório da equipe. Não marque como realizado o que foi apenas planejado. Consulte o [guia de templates](README.md) e os [gates EDU-005](../methodology/definition-of-done.md). Não inclua dados reservados.

- Revisão candidata e integrada: [head/base, PR, SHA main]
- Marco e responsável de entrega: [M, papel/integrador]
- Autorização de operação: [ambiente, escopo, decisor, data e link; pendente se não existe]

## Conteúdo e pré-requisitos
- CAP/REQ/AC incluídos, CHG/BUG e pendências: [links matriz, critérios e decisões].
- Ambiente autorizado: [versões, recursos, configuração sem valores secretos].
- Setup/dados sintéticos: [procedimento reproduzível, dependências e condições].
- Build/teste/pipeline: [comandos e link; status real e SHA].

## Implantação e reversão
| Etapa | Procedimento seguro | Critério de sucesso/falha | Responsável |
|---|---|---|---|
| Preparação | [conferir ambiente e autorização] | [condições] | [papel] |
| Operação/implantação | [passos] | [verificação] | [papel] |
| Reversão/restauração | [gatilho, revisão e dados de recuperação, ação autorizada] | [estado restaurado verificável] | [papel] |

## Execução e aceite
| Ação | Data/executor | Revisão/ambiente | Esperado / observado | Evidência e limite |
|---|---|---|---|---|
| [planejada ou executada] | [data/papel] | [SHA] | [resultado observado ou NÃO EXECUTADO] | [link ou pendente] |

- [ ] G3 e pós-merge satisfeitos, critérios e regressão conferidos; pendências obrigatórias bloqueiam entrega.
- [ ] Operação/reversão autorizadas e repetíveis; declaração distingue plano de execução real.
- Decisão de entrega: [autoridade, data, versão, limitações, link; pendente até aprovação]. Não executar produção real.
