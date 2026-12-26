# T02 — Engenharia de requisitos e rastreabilidade

**Objetivos:** elicitar, classificar, especificar e relacionar critérios verificáveis a evidências (OA-02, OA-03, OA-04).

## Conceitos

Necessidade descreve problema e valor para uma parte interessada; requisito define comportamento, propriedade ou restrição acordada. Requisito funcional descreve o que o sistema faz; requisito de qualidade delimita condições mensuráveis, como capacidade de resposta ou integridade; restrição limita alternativa permitida. Uma hipótese ainda não validada não deve ser tratada como regra. Elicitação combina entrevista, observação, oficina, documentos e feedback de protótipo; registre fonte, ambiguidades e conflito.

Um requisito bem formado é identificável e testável. Critério de aceitação descreve condição, ação e resultado observável; por exemplo, dado um catálogo com duas espécies distintas, quando se filtra por espécie A, então somente registros correspondentes aparecem. O critério não determina linguagem, componente ou algoritmo. Uma especificação é versionada: o ID estável mantém identidade do requisito, a revisão mostra seu significado em certo momento. "O sistema deve ser rápido" é ambíguo; para torná-lo verificável negocie contexto, volume, métrica e limiar, sem escolher número arbitrário.

Rastreabilidade bidirecional responde tanto "que teste sustenta este requisito?" quanto "por que este código existe?". Uma matriz registra relações muitos-para-muitos. Use estado planejado e evidência executada separadamente: a existência de TEST-001 não prova execução.

## Exemplo original

Inventário de sementes: REQ-001 localizar lote por espécie; AC-001 resultado com correspondência; AC-002 nenhuma correspondência retorna lista vazia. Dois TESTs planejados; uma TASK pode implementar ambos. Se a pesquisa deve passar a ignorar caixa, é nova interpretação a negociar, não correção automática.

## Aplicação e limites

Use [SPEC](../templates/specification.md) e [matriz](../templates/traceability.md); G1 registra intenção aprovada. Especificar não significa prever tudo; reavaliar por mudança controlada. A norma de requisitos tem escopo consultado, não é certificação.

## Exercício

Transforme “a biblioteca precisa de relatórios fáceis” em perguntas de elicitação, dois requisitos candidatos e critérios com dados sintéticos. Assinale o que precisa de decisão antes de planejar e desenhe a cadeia inversa de rastreio.

**Fontes:** [R04-01, 02](../references/edu-004.md); [R11-02](../references/edu-011.md).
