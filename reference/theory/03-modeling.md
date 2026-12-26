# T03 — Modelagem de processos e software

**Objetivos:** distinguir BPMN de UML, representar estrutura, comportamento e interação, e conferir consistência (OA-03).

## Conceitos

Um modelo abstrai aspectos do problema para responder a perguntas; omite detalhes deliberadamente. BPMN representa processos de negócio: eventos indicam ocorrências relevantes, atividades trabalho e gateways decisões/ramificações; participantes e fluxos explicitam responsabilidades. Não confundir sequência dentro do participante com comunicação entre participantes. BPMN pode mostrar processo atual e processo proposto sem prescrever implementação.

UML é uma linguagem de modelagem de software, não um processo. Uma visão estrutural (classes e relações) descreve conceitos, atributos, multiplicidade e dependências. A visão comportamental (casos de uso, atividades ou estados) esclarece responsabilidades, condições e mudanças de estado. A interação (sequência, por exemplo) descreve colaboração entre participantes ao longo de mensagens; não é uma lista de telas. Um mesmo requisito deve ter semântica compatível nas visões: a multiplicidade não contradiz a transição de estado nem o contrato. Use estereótipos e convenções identificados, evitando falsa precisão.

## Exemplo original

Processo de devolução de ferramentas em oficina: início pela entrega, conferência, decisão sobre dano, encaminhamento ou baixa. Uma visão estrutural mostra Ferramenta e Empréstimo; uma comportamental define estados em uso/devolvida/em avaliação; uma sequência relaciona operador, serviço e registro. Se a avaliação de dano é pendente, o modelo não deve mostrar ferramenta disponível imediatamente sem regra negociada.

## Aplicação e limites

Modele o necessário para esclarecer decisão e encontrar inconsistências, não todos os detalhes possíveis. Revise com stakeholder, relacione a REQ/AC e mantenha versão. Um diagrama sintaticamente correto não prova regra adequada ou comportamento de software; requer validação e testes. Use o [modelo](../templates/model.md).

## Exercício

Esboce BPMN e três visões UML para coleta de material reciclável em oficina fictícia. Indique uma situação de exceção, uma multiplicidade e uma mensagem. Troque os modelos com colega e identifique uma lacuna sem resolver o domínio avaliado.

**Fontes:** [R07-01, 02](../references/edu-007.md); [R04-01](../references/edu-004.md).
