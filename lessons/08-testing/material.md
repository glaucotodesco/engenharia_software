# Encontro 08 — Verificação, validação e testes — material de aula

[Voltar ao roteiro e à alocação por aula](README.md). **Leitura prévia e retomada:** [06-testing](../../theory/06-testing.md) (T06). Os resultados de aprendizagem, vínculo curricular, carga e sequência são canônicos no roteiro; este material ocupa as aulas já previstas. Sem atividade extra obrigatória.

## Demonstração guiada

**Preparação:** quadro ou editor Markdown, dados inventados, sem conta de IA obrigatória. Se usar ferramenta, ambiente autorizado; declarar execução real ou simulação antes de iniciar.

Material fictício aceita quantidade 1–20. Monte cartões 0,1,20,21 e valores inválidos, declare esperado antes de qualquer execução. Mostre um caso FALHOU e outro NAO_EXECUTADO, registre ambiente, passo e saída observada se executar; exemplo é apenas simulação se não executado.

**Discussão:** que evidência permitiria confirmar a conclusão? Qual afirmação depende de uma decisão humana ou de execução realmente observada? Relacionar ao resultado de aprendizagem do roteiro.

## Laboratório do mesmo projeto

Use [enunciado](../../project/brief.md), entrada e controles do [roteiro](README.md). A equipe escolhe e defende a solução; não há implementação pronta.

Selecione AC da primeira fatia, derive casos positivos, negativos, limites e competição conforme intenção da equipe. Execute em ambiente sintético permitido; registre esperado/observado, SHA, comandos e estados. Abra BUG para falhas genuínas; revalide matriz e PR, não mude AC para passar.

**Apoio:** [modelo preenchível](../../templates/test-case.md), [procedimento portável](../../skills/test/SKILL.md). Execução manual é equivalente; se houver IA, restringir contexto e registrar contribuição, revisão e limitações. Não duplicar fatos canônicos em novos documentos.

## Atividade de aprendizagem

Cada estudante elabora caso negativo com oráculo independente e explica o que o conjunto não prova. Pares revisam teste e evidência.

## Entrega e critérios observáveis

- Critério(s): M3-01, M3-03; consulte [rubrica coletiva](../../assessment/milestone-rubric.md) e [individual](../../assessment/individual-rubric.md). Nos encontros sem marco, usar devolutiva formativa, não criar nota adicional.
- Evidência: TEST/RUN com revisão, ambiente, dados e estados; cobertura e lacunas visíveis. Sem resultado não marcar PASSOU.
- Professor verifica caminho/link, revisão e resultado real; utiliza níveis da [escala comum](../../assessment/README.md#escala-comum-aplicação-e-recomposição). Se incompleto, indique parte demonstrada, lacuna e próxima ação de recomposição, sem flexibilizar gate.
- Estudante explica uma decisão sustentada por artefato e uma limitação. Nenhuma resposta de avaliação reservada ou dado pessoal deve ser incluído no repo público.

**Próximo passo:** use continuidade do roteiro, preserve os artefatos e registre eventuais impedimentos.
