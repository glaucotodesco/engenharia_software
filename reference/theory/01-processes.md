# T01 — Engenharia de software, ciclo de vida e processos

**Objetivos:** comparar estratégias de construção, reconhecer o papel do risco e justificar um processo incremental (OA-01, OA-02).

## Conceitos

Engenharia de software trata da produção e evolução de software com decisões verificáveis ao longo do ciclo de vida; não se limita a escrever código. Um processo organiza responsabilidades, artefatos, comunicação e pontos de decisão. O ciclo de vida inclui concepção, construção, operação e manutenção; diferentes projetos organizam tais atividades de modo diferente. Uma iteração revisita decisões; um incremento acrescenta capacidade utilizável. Uma equipe pode iterar sobre um modelo sem ainda entregar incremento executável.

Um processo sequencial torna entregas e dependências previsíveis quando a intenção é estável, porém mudanças tardias podem ser custosas. O modelo espiral de Boehm enfatiza análise de alternativas e risco a cada ciclo; reduzir incerteza pode justificar experimento antes de investir em construção. Prototipagem explora hipótese de interação, integração ou viabilidade: protótipo descartável não é versão de produção. Agilidade enfatiza feedback e software utilizável, colaboração e adaptação; não é ausência de planejamento, testes ou documentação. Scrum é um framework particular; aplicar DoD não implica adoção integral.

## Exemplo original

Em um catálogo de sementes fictício, o usuário precisa pesquisar espécies. Um protótipo de papel testa a compreensão da busca, enquanto um experimento com dados inventados verifica latência. A primeira entrega pode permitir consultar apenas um catálogo pequeno; a equipe registra limitações e valida a necessidade antes de ampliar. Se a incerteza central for a classificação das espécies, investigar isso antes de otimizar a interface.

## Aplicação e limites

Escolher abordagem com base em incerteza, custo de reversão, risco e feedback; registrar decisão e evidência. O [ciclo da disciplina](../methodology/development-lifecycle.md) combina incrementalidade com gates de intenção, prontidão e revisão. Não é um novo modelo industrial validado empiricamente; caminhos e aprovações são decisões pedagógicas.

## Exercício

Compare duas abordagens para um serviço fictício de retirada de livros: requisitos estáveis versus usuários ainda incertos. Proponha piloto, incremento observável, risco e informação necessária para decidir. Explique quando descartar um protótipo.

**Fontes:** [R04-01, 03, 04, 05](../references/edu-004.md); [R11-01](../references/edu-011.md).
