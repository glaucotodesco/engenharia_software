# BUG-[nnn] — [defeito observável]

> Modelo preenchível. Substitua os campos entre colchetes; use referências à revisão canônica da disciplina e ao repositório da equipe. Não marque como realizado o que foi apenas planejado. Consulte o [guia de templates](README.md) e os [gates EDU-005](../methodology/definition-of-done.md). Não inclua dados reservados.

- ID: `BUG-[nnn]`
- Revisão/commit: [SHA, versão ou pendente até integração]
- Issue/TASK associada: [link real]
- Responsável humano: [papel/identificador autorizado]
- Intenção vigente: [SPEC@rev/REQ/AC e G1]
- Revisão afetada: [SHA/ambiente]
- Prioridade, impacto e risco: [justificativa]
- Tarefa original/incremento: [link; se falha pós-merge, manter/reabrir BLOQUEADA conforme processo]

## Reprodução
- Condição e dados sintéticos: [precondições].
- Procedimento: [passos/comando autorizado].
- Esperado pela intenção aprovada: [AC e resultado].
- Observado: [resultado real, evidência sanitizada; se não reproduzido, declarar limite].
- Classificação: [violação da intenção; se intenção errada/ambígua, bloquear e tratar CHG/G1].

## Plano corretivo
- TASK e G2: [links, revisão e decisão].
- Teste que detecta defeito: [TEST, RUN antes/revisão/evidência].
- Correção e regressão: [escopo; TEST impactados; não modificar AC para mascarar falha].
- PR/G3: [head/base, aprovação e evidências ou pendente].

## Verificação e fechamento
- [ ] Reprodução registrada (ou limitação); esperado mantém intenção válida.
- [ ] Evidências antes/depois por revisão e regressão, revisão independente e pós-merge.
- [ ] Matriz/Issue original reconciliadas; falha conserva BLOQUEADA; mudança de intenção redirecionada a CHG.
- Resultado final na main: [SHA, verificações, links, estado real e decisão].
