---
name: specify
description: Especificar necessidade e critérios de aceitação sem decidir pela autoridade humana.
---

# Especificar necessidade e critérios de aceitação sem decidir pela autoridade humana.

## Entrada

Visão, fonte da necessidade, SPEC vigente, CAP, dúvidas e escopo autorizado. A execução pode ser humana ou assistida. Leia AGENTS.md, políticas referenciadas, metodologia/definition-of-done.md e templates/README.md a partir da raiz do projeto. Confirme revisão, tarefa e limites.

## Procedimento

1. Ler AGENTS.md, políticas, visão e baseline; identificar fonte, revisão e pessoas responsáveis.
2. Elicitar necessidades, distinguir requisito funcional, qualidade, restrição e hipótese; separar escopo e não escopo.
3. Redigir REQ/AC estáveis, observáveis e rastreáveis (condição, ação, resultado); incorporar modelo pertinente e cenários negativos sem inventar regras.
4. Identificar ambiguidades materiais e alternativas; bloquear requisitos dependentes até decisão.
5. Propor SPEC e matriz em PR documental; stakeholder e autoridade competente validam G1 antes de integração.

## Saída

SPEC, REQ/AC, dúvidas, matriz, proposta de G1 com evidência; não declarar G1 aprovado.

## Verificação

Ambiguidade altera comportamento: registrar dúvida e BLOQUEADA; uma condição verificável sem aprovação permanece proposta.

## Limites

Não ampliar permissões, enviar material reservado a serviços externos, modificar regras sem decisão, inventar evidência ou efetuar merge/release sem autoridade. A pessoa responsável confere saídas; resolver conflitos pelo protocolo canônico. Registre revisão do procedimento, ambiente, verificações efetuadas e não efetuadas.
