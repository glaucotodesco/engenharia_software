# T06 — Verificação, validação, testes e qualidade

**Objetivos:** distinguir V&V, selecionar níveis e casos de teste e avaliar evidências reais (OA-05).

## Conceitos

Verificação pergunta se artefato ou produto atende à especificação; validação investiga se satisfaz a necessidade pretendida. Revisar requisitos/modelos também é verificação; demonstração com stakeholder ajuda na validação. Teste observa comportamento sob condições controladas, não prova ausência de defeitos. Use oráculo explícito independente do código: resultado esperado derivado de critério e dados. Sem oráculo não se sabe se uma saída é correta.

Teste unitário verifica unidade isolável; integração verifica interação/contrato; sistema observa o conjunto e aceitação avalia critérios relevantes. Não são caixas perfeitas ou substitutos: quantidade de testes não mede cobertura sem considerar comportamento. Caso positivo exercita caminho válido, negativo comportamento inválido/não autorizado e limites exploram valores/fronteiras. Regressão verifica que mudança não quebrou comportamento aprovado. Qualidades como segurança, integridade e desempenho exigem condições mensuráveis e observação apropriada.

## Exemplo original

Um catálogo de materiais aceita código com 4 a 8 caracteres, decisão hipotética aprovada nesse exemplo. Planejar 3, 4, 8, 9 caracteres, código inexistente, repetição, e integração de consulta com persistência. Se execução de 3 caracteres for aceita indevidamente, resultado FALHOU; não ajustar o esperado para copiar comportamento. Se ambiente indisponível, NAO_EXECUTADO.

## Aplicação e limites

Vincule AC, caso, dados, esperado, observado, comando, ambiente e SHA. Registre status conforme [modelo de TEST/RUN](../templates/test-case.md). A cobertura de linhas pode apoiar análise, mas não substitui cobertura de requisitos, caminhos negativos e riscos. Check verde em alteração não garante validação de negócio nem qualidade integral.

## Exercício

Crie três casos de classes e limites para quantidade inventada de material, com oráculos explícitos. Identifique teste de integração e aceitação e quais lacunas permanecem após todos passarem.

**Fontes:** [R04-01](../references/edu-004.md); [R11-02](../references/edu-011.md).
