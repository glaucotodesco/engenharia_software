# Encontro 14 — Auditoria e entrega de software — material de aula

[Voltar ao roteiro e à alocação por aula](README.md). **Leitura prévia e retomada:** [08-delivery](../../theory/08-delivery.md); [10-assurance](../../theory/10-assurance.md) (T08 e T10). Os resultados de aprendizagem, vínculo curricular, carga e sequência são canônicos no roteiro; este material ocupa as aulas já previstas. Sem atividade extra obrigatória.

## Demonstração guiada

**Preparação:** quadro ou editor Markdown, dados inventados, sem conta de IA obrigatória. Se usar ferramenta, ambiente autorizado; declarar execução real ou simulação antes de iniciar.

Dado catálogo fictício com REQ ligado a TASK mas TEST sem execução, simule auditoria direta e inversa. Mostre versão anterior e operação de restauração apenas em dados inventados; diferença entre procedimento planejado e execução real.

**Discussão:** que evidência permitiria confirmar a conclusão? Qual afirmação depende de uma decisão humana ou de execução realmente observada? Relacionar ao resultado de aprendizagem do roteiro.

## Laboratório do mesmo projeto

Use [enunciado](../../project/brief.md), entrada e controles do [roteiro](README.md). A equipe escolhe e defende a solução; não há implementação pronta.

Audite main, rastreie CAP/REQ/AC→TASK→PR→TEST→INC e inverso; anote lacunas, criticidade, ação e responsável. Ensaiem setup e procedimento operacional/rollback em ambiente autorizado; corrijam impeditivos por fluxo normal. Prepare release identificado e roteiro de demonstração.

**Apoio:** [modelo preenchível](../../templates/audit.md), [procedimento portável](../../skills/audit/SKILL.md). Execução manual é equivalente; se houver IA, restringir contexto e registrar contribuição, revisão e limitações. Não duplicar fatos canônicos em novos documentos.

## Atividade de aprendizagem

Revisor de outra função tenta reproduzir uma evidência usando apenas README/matriz. Relate achado sem publicar dados reservados.

## Entrega e critérios observáveis

- Critério(s): M5-01, M5-02; consulte [rubrica coletiva](../../assessment/milestone-rubric.md) e [individual](../../assessment/individual-rubric.md). Nos encontros sem marco, usar devolutiva formativa, não criar nota adicional.
- Evidência: AUD, matriz, instruções reproduzíveis e evidências reais de ensaio ou limitação. Release só com autorização.
- Professor verifica caminho/link, revisão e resultado real; utiliza níveis da [escala comum](../../assessment/README.md#escala-comum-aplicação-e-recomposição). Se incompleto, indique parte demonstrada, lacuna e próxima ação de recomposição, sem flexibilizar gate.
- Estudante explica uma decisão sustentada por artefato e uma limitação. Nenhuma resposta de avaliação reservada ou dado pessoal deve ser incluído no repo público.

**Próximo passo:** use continuidade do roteiro, preserve os artefatos e registre eventuais impedimentos.
