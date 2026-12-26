# T05 — Planejamento incremental, SDD e agentes

**Objetivos:** decompor intenção em tarefas autorizadas, identificar limites de agentes e avaliar especificação como hipótese de trabalho (OA-04, OA-05, OA-07).

## Conceitos consolidados

Planejar é escolher fatias de valor e estimar recursos sob incerteza. Uma fatia vertical integra comportamento verificável; um backlog expressa ordem, dependências e riscos, não cronograma imutável. Definition of Ready (DoR, neste curso) é regra local de prontidão; Definition of Done (DoD) descreve qualidade e condições de conclusão compartilhadas. Uma tarefa documental tem critérios de consistência mesmo sem código. Testar e revisar acontecem durante cada incremento.

## Prática emergente

SDD (desenvolvimento orientado por especificações) organiza a intenção escrita, decisões e testes como referências persistentes para implementação humana ou assistida. O termo não equivale a uma norma consensual ou prova de produtividade. Agentes interpretam contexto, propõem alterações e, quando autorizados, usam ferramentas; podem produzir resultado plausível porém incorreto, omitir casos ou seguir instruções conflitantes. Instruções e Skills melhoram a repetibilidade do contexto, mas não são segurança nem autorização. Controles externos, revisão e teste independente permanecem necessários.

O modelo local G1 (intenção), G2 (prontidão), G3 (revisão da revisão exata) e verificação pós-merge é escolha didática. Comece com o mínimo de artefatos úteis; use feedback para refinar. Estudos observacionais, benchmarks e preprints de R04-08/09/10/15 têm escopos distintos: não sustentam afirmar que SDD ou IA melhora notas, velocidade ou defeitos em qualquer equipe. A comparação com trabalho manual deve controlar tarefa, contexto e qualidade, não só tempo.

## Exemplo original

Catálogo de sementes: intenção aprovada de pesquisa, TASK para uma fatia, dois AC e TESTs planejados. Um agente propõe busca aproximada não solicitada; equipe registra CHG em vez de aceitar alteração silenciosa. Outro implementador recupera SPEC/TASK/evidência do repo e revisa sem chat.

## Exercício

Dado um pedido ambíguo de pesquisa, proponha uma instrução de tarefa portável, critérios G1/G2/G3 e uma situação em que agente não deve agir. Compare revisão manual e assistida sem declarar qual é superior.

**Fontes:** [R04-04, 05, 08–15](../references/edu-004.md); [Skills](../skills/README.md).
