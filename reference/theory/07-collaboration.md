# T07 — Configuração, colaboração e revisão

**Objetivos:** trabalhar com versões e integração concorrente e avaliar diff rastreável (OA-04, OA-05, OA-07).

## Conceitos

Git representa versões de conteúdo e histórico; commit identifica uma revisão, branch referencia uma linha de trabalho. Uma branch não isola sistemas externos ou credenciais. Merge combina históricos/alterações; conflito textual exige resolução consciente, mas ausência de conflito não garante compatibilidade semântica. Squash integra conteúdo por novo commit: o SHA resultante difere do head revisado, por isso conferir resultado. GitHub hospeda colaboração; Issue e PR registram trabalho e revisão, não equivalem a mecanismos nativos de Git.

Revisão por pares examina objetivo, diff, invariantes, contratos, testes, segurança e documentação. Um comentário deve citar evidência e ação, não julgar colega. Revisor independente evita autoaprovação; checks automatizados são evidências complementares, não autoridade de negócio. Alteração de head pode invalidar evidências anteriores. Depois de merge verificar a main e registrar o vínculo à tarefa.

## Exemplo original

Dois mantenedores de catálogo fictício alteram separadamente formato do código e filtro. O Git pode integrar sem conflito textual, mas filtro assume formato antigo. Caso de integração revela incompatibilidade. Resolver com contrato aprovado, teste de regressão e revisão da combinação, não apenas marcar conflito como resolvido.

## Aplicação e limites

O [fluxo de colaboração](../methodology/collaboration-workflow.md) incorpora Issue, branch, commit, PR, revisão por SHA, merge e pós-merge. Configuração de branch protegida ajuda, porém políticas humanas, competência e revisão independente são indispensáveis. Não alegar que existência de PR prove revisão.

## Exercício

Desenhe grafo de três commits concorrentes e explique a diferença entre conflito textual e semântico. Proponha checklist de revisão de mudança de filtro, achado verificável e passo de pós-merge.

**Fontes:** [R04-01, 05](../references/edu-004.md); [R11-05](../references/edu-011.md).
