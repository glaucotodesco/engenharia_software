# Encontro 10 — Revisão de código e garantia da qualidade — material de aula

[Voltar ao roteiro e à alocação por aula](README.md). **Leitura prévia e retomada:** [06-testing](../../theory/06-testing.md); [07-collaboration](../../theory/07-collaboration.md) (T06 e T07). Os resultados de aprendizagem, vínculo curricular, carga e sequência são canônicos no roteiro; este material ocupa as aulas já previstas. Sem atividade extra obrigatória.

## Demonstração guiada

**Preparação:** quadro ou editor Markdown, dados inventados, sem conta de IA obrigatória. Se usar ferramenta, ambiente autorizado; declarar execução real ou simulação antes de iniciar.

Em catálogo fictício, apresente PR de alteração de filtro com teste positivo mas sem negativo. Mostre checklist DoD e peça encontrar lacuna; discuta alteração de SHA após comentário. Simule registro de revisão, sem afirmar merge real.

**Discussão:** que evidência permitiria confirmar a conclusão? Qual afirmação depende de uma decisão humana ou de execução realmente observada? Relacionar ao resultado de aprendizagem do roteiro.

## Laboratório do mesmo projeto

Use [enunciado](../../project/brief.md), entrada e controles do [roteiro](README.md). A equipe escolhe e defende a solução; não há implementação pronta.

Complete piso CAP-01–04, execute demonstração integrada, negativos de acesso, concorrência e persistência conforme ambiente/AC, regressão e DoD. Revise PRs pendentes com SHA exato e confira main. Registre resultados, riscos e feedback em M3; lacunas impeditivas ficam explícitas.

**Apoio:** [modelo preenchível](../../templates/milestone.md), [procedimento portável](../../skills/review/SKILL.md). Execução manual é equivalente; se houver IA, restringir contexto e registrar contribuição, revisão e limitações. Não duplicar fatos canônicos em novos documentos.

## Atividade de aprendizagem

Cada pessoa explica um teste e um achado de revisão do incremento; outro integrante tenta reproduzir a evidência, sem avaliar por volume.

## Entrega e critérios observáveis

- Critério(s): M3-01 a M3-05; consulte [rubrica coletiva](../../assessment/milestone-rubric.md) e [individual](../../assessment/individual-rubric.md). Nos encontros sem marco, usar devolutiva formativa, não criar nota adicional.
- Evidência: MVP cumulativo, matriz, regressão e revisão; aplicar rubrica M3 coletiva/individual. Não declarar completo se piso falhar.
- Professor verifica caminho/link, revisão e resultado real; utiliza níveis da [escala comum](../../assessment/README.md#escala-comum-aplicação-e-recomposição). Se incompleto, indique parte demonstrada, lacuna e próxima ação de recomposição, sem flexibilizar gate.
- Estudante explica uma decisão sustentada por artefato e uma limitação. Nenhuma resposta de avaliação reservada ou dado pessoal deve ser incluído no repo público.

**Próximo passo:** use continuidade do roteiro, preserve os artefatos e registre eventuais impedimentos.
