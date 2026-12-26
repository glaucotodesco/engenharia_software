---
name: plan
description: Decompor intenção aprovada em fatias verificáveis e preparar tarefas.
---

# Decompor intenção aprovada em fatias verificáveis e preparar tarefas.

## Entrada

G1 vigente integrado, SPEC/AC, modelos, ADR/contratos, riscos e capacidade da equipe. A execução pode ser humana ou assistida. Leia AGENTS.md, políticas referenciadas, metodologia/definition-of-done.md e templates/README.md a partir da raiz do projeto. Confirme revisão, tarefa e limites.

## Procedimento

1. Confirmar baseline e G1; sem intenção aprovada, retornar à especificação.
2. Selecionar fatia com resultado demonstrável; analisar alternativas de arquitetura e contratos, impactos e riscos.
3. Criar TASK/Issue com escopo, dependências, responsável, revisor elegível, AC e casos de teste planejados.
4. Identificar ambiente, setup, estratégia de regressão e impedimentos; preencher rastreabilidade sem marcar testes como executados.
5. Conferir DoR e submeter G2 à autoridade humana; só iniciar código após integração documental autorizada.

## Saída

Plano, TASKs, riscos, matriz, G2 proposto e impedimentos.

## Verificação

Se tarefa depende de contrato não aprovado, permanece BACKLOG; se pronta documentalmente, solicitar G2.

## Limites

Não ampliar permissões, enviar material reservado a serviços externos, modificar regras sem decisão, inventar evidência ou efetuar merge/release sem autoridade. A pessoa responsável confere saídas; resolver conflitos pelo protocolo canônico. Registre revisão do procedimento, ambiente, verificações efetuadas e não efetuadas.
