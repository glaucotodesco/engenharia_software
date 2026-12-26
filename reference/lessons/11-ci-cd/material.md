# Encontro 11 — Integração e entrega contínua — material de aula

[Voltar ao roteiro e à alocação por aula](README.md). **Leitura prévia e retomada:** [08-delivery](../../theory/08-delivery.md) (T08). Os resultados de aprendizagem, vínculo curricular, carga e sequência são canônicos no roteiro; este material ocupa as aulas já previstas. Sem atividade extra obrigatória.

## Demonstração guiada

**Preparação:** quadro ou editor Markdown, dados inventados, sem conta de IA obrigatória. Se usar ferramenta, ambiente autorizado; declarar execução real ou simulação antes de iniciar.

Para conversor fictício de unidades, desenhe checkout → versão → teste → artefato → decisão de implantação. Mostre registro de falha e permissões mínimas; caso haja ambiente autorizado, execute verificação simples e mostre saída real, senão rotule como simulação.

**Discussão:** que evidência permitiria confirmar a conclusão? Qual afirmação depende de uma decisão humana ou de execução realmente observada? Relacionar ao resultado de aprendizagem do roteiro.

## Laboratório do mesmo projeto

Use [enunciado](../../project/brief.md), entrada e controles do [roteiro](README.md). A equipe escolhe e defende a solução; não há implementação pronta.

No repo da equipe, escolha comandos de setup/build/teste reproduzíveis, configure pipeline autorizado com escopo mínimo e dados sintéticos. Rode check em SHA candidato; registre logs sanitizados, status e limitações. Planeje implantação isolada, configuração e rollback, sem produção real.

**Apoio:** [modelo preenchível](../../templates/release.md), [procedimento portável](../../skills/test/SKILL.md). Execução manual é equivalente; se houver IA, restringir contexto e registrar contribuição, revisão e limitações. Não duplicar fatos canônicos em novos documentos.

## Atividade de aprendizagem

Cada integrante interpreta um status/check e explica distinção entre CI, entrega e implantação contínua. Identifique condição que impede liberação.

## Entrega e critérios observáveis

- Critério(s): M4-01; consulte [rubrica coletiva](../../assessment/milestone-rubric.md) e [individual](../../assessment/individual-rubric.md). Nos encontros sem marco, usar devolutiva formativa, não criar nota adicional.
- Evidência: Pipeline/execução real ou impedimento, revisão vinculada e plano de implantação. Não confundir arquivo de workflow com execução.
- Professor verifica caminho/link, revisão e resultado real; utiliza níveis da [escala comum](../../assessment/README.md#escala-comum-aplicação-e-recomposição). Se incompleto, indique parte demonstrada, lacuna e próxima ação de recomposição, sem flexibilizar gate.
- Estudante explica uma decisão sustentada por artefato e uma limitação. Nenhuma resposta de avaliação reservada ou dado pessoal deve ser incluído no repo público.

**Próximo passo:** use continuidade do roteiro, preserve os artefatos e registre eventuais impedimentos.
