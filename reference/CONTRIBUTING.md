# Como contribuir

1. Consulte o [roadmap](governance/roadmap.md), a Issue EDU autorizada e a [política editorial](governance/editorial-policy.md). Confirme as dependências já aprovadas e integradas, e o SHA da main.
2. Defina escopo e critérios verificáveis; registre impedimentos sanitizados conforme [protocolo de conflitos](governance/instruction-governance.md). Crie branch `edu-NNN/descricao-curta` a partir da revisão vigente da main; a inicialização da main foi exceção registrada na EDU-001.
3. Produza alteração pequena e rastreável. Mensagens de commit claras com ID EDU (ex.: `docs: revisar objetivos (EDU-007)`). Preserve histórico; não faça push direto na main nem modifique revisão aprovada.
4. Revise diff, links, fontes, consistência, dependências e privacidade conforme política editorial. Para mudanças em instruções/adaptadores, siga [manutenção e verificação](governance/adapter-maintenance.md). Registre o que foi e o que não foi validado.
5. Abra PR para main com referência à Issue (ex.: `Refs #1` quando a conclusão ainda depender de aprovação), escopo, critérios, evidências, uso de IA quando aplicável e limitações. Não marque critérios dependentes de revisão docente como cumpridos antes dela. Registre a existência do PR na Issue.
6. Professor revisa o conteúdo, evidências e SHA do head. Aprovação docente deve ser explícita e atribuível à revisão exata; se obtida fora do GitHub, registrar a referência à aprovação no PR sem compartilhar conversa privada. Alterações subsequentes invalidam a aprovação anterior para integração.
7. Somente após aprovação da revisão exata e verificações aplicáveis, integrar pelo fluxo normal do GitHub sem bypass ou alterações de proteção; verificar a revisão resultante e atualizar a Issue com evidências. Encerrar somente após critérios cumpridos, inclusive aprovação docente.

## Versionamento editorial

Commits e PRs preservam rastreabilidade. A main é canônica; releases acadêmicas futuras devem identificar semestre e revisão aprovada, histórico de mudanças e condições de publicação, sem sobrescrever versões utilizadas. A política completa está em [governança editorial](governance/editorial-policy.md#versionamento-e-revisão).

Não inserir conteúdo reservado em branches, commits, Issues, PRs, mensagens ou evidências; seguir a classificação da política editorial. Não declarar conformidade oficial não confirmada. A proteção técnica da main e a automação em CI serão tratadas em tarefas próprias; estas regras documentais não configuram enforcement no GitHub.
